---
source: https://webrisk.googleapis.com/$discovery/rest?version=v1
---

# Web Risk API REST API (webrisk)

## Signature / Usage

Base URL: `https://webrisk.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `webrisk.hashes.search`

- Versions: v1
- `GET https://webrisk.googleapis.com/v1/hashes:search`
- Gets the full hashes that match the requested hash prefix. This is used after a hash prefix is looked up in a threatList and there is a match. The client side threatList only holds partial hashes so the client must query this method to determine if there is a full hash match of a threat.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudWebriskV1SearchHashesResponse`

### `webrisk.projects.operations.cancel`

- Versions: v1
- `POST https://webrisk.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Request: `GoogleLongrunningCancelOperationRequest`; Response: `GoogleProtobufEmpty`

### `webrisk.projects.operations.delete`

- Versions: v1
- `DELETE https://webrisk.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Request: —; Response: `GoogleProtobufEmpty`

### `webrisk.projects.operations.get`

- Versions: v1
- `GET https://webrisk.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `webrisk.projects.operations.list`

- Versions: v1
- `GET https://webrisk.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `webrisk.projects.submissions.create`

- Versions: v1
- `POST https://webrisk.googleapis.com/v1/{+parent}/submissions`
- Creates a Submission of a URI suspected of containing phishing content for review. If the review confirms malicious phishing content, Google adds the site to Google's Social Engineering lists (https://support.google.com/webmasters/answer/6350487/) to help protect users. Only allowlisted projects can use this method during Early Access. To obtain access, contact Sales or your customer engineer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudWebriskV1Submission`; Response: `GoogleCloudWebriskV1Submission`

### `webrisk.threatLists.computeDiff`

- Versions: v1
- `GET https://webrisk.googleapis.com/v1/threatLists:computeDiff`
- Gets the most recent threat list diffs. These diffs should be applied to a local database of hashes to keep it up-to-date. If the local database is empty or excessively out-of-date, a complete snapshot of the database will be returned. This Method only updates a single ThreatList at a time. To update multiple ThreatList databases, this method needs to be called once for each list.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudWebriskV1ComputeThreatListDiffResponse`

### `webrisk.uris.search`

- Versions: v1
- `GET https://webrisk.googleapis.com/v1/uris:search`
- This method is used to check whether a URI is on a given threatList. Multiple threatLists may be searched in a single query. The response will list all requested threatLists the URI was found to match. If the URI is not found on any of the requested ThreatList an empty response will be returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudWebriskV1SearchUrisResponse`

### Example request

Generated from the Discovery entry of `webrisk.hashes.search` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`, and required query parameters; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/hashes:search?threatTypes=THREAT_TYPES HTTP/1.1
Host: webrisk.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `webrisk.hashes.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `hashPrefix` | query | string (byte) | no | A hash prefix, consisting of the most significant 4-32 bytes of a SHA256 hash. For JSON requests, this field is base64-encoded. Note that if this parameter is provided by a URI, it must be encoded using the web safe base64 variant (RFC 4648). |
| `threatTypes` | query | repeated string enum | yes | Required. The ThreatLists to search in. Multiple ThreatLists may be specified. Values: `THREAT_TYPE_UNSPECIFIED`, `MALWARE`, `SOCIAL_ENGINEERING`, `UNWANTED_SOFTWARE`, `SOCIAL_ENGINEERING_EXTENDED_COVERAGE`. |

### `webrisk.projects.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `webrisk.projects.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `webrisk.projects.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `webrisk.projects.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `webrisk.projects.submissions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project that is making the submission. This string is in the format "projects/{project_number}". |

### `webrisk.threatLists.computeDiff` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `constraints.maxDatabaseEntries` | query | integer (int32) | no | Sets the maximum number of entries that the client is willing to have in the local database. This should be a power of 2 between 2\*\*10 and 2\*\*20. If zero, no database size limit is set. |
| `constraints.maxDiffEntries` | query | integer (int32) | no | The maximum size in number of entries. The diff will not contain more entries than this value. This should be a power of 2 between 2\*\*10 and 2\*\*20. If zero, no diff size limit is set. |
| `constraints.supportedCompressions` | query | repeated string enum | no | The compression types supported by the client. Values: `COMPRESSION_TYPE_UNSPECIFIED`, `RAW`, `RICE`. |
| `threatType` | query | string enum | yes | Required. The threat list to update. Only a single ThreatType should be specified per request. If you want to handle multiple ThreatTypes, you must make one request per ThreatType. Values: `THREAT_TYPE_UNSPECIFIED`, `MALWARE`, `SOCIAL_ENGINEERING`, `UNWANTED_SOFTWARE`, `SOCIAL_ENGINEERING_EXTENDED_COVERAGE`. |
| `versionToken` | query | string (byte) | no | The current version token of the client for the requested list (the client version that was received from the last successful diff). If the client does not have a version token (this is the first time calling ComputeThreatListDiff), this may be left empty and a full database snapshot will be returned. |

### `webrisk.uris.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `threatTypes` | query | repeated string enum | yes | Required. The ThreatLists to search in. Multiple ThreatLists may be specified. Values: `THREAT_TYPE_UNSPECIFIED`, `MALWARE`, `SOCIAL_ENGINEERING`, `UNWANTED_SOFTWARE`, `SOCIAL_ENGINEERING_EXTENDED_COVERAGE`. |
| `uri` | query | string | yes | Required. The URI to be checked for matches. |

## Notes

- Generated from the Discovery document(s) v1 of `webrisk` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/webrisk.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260517) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/webrisk.v1.json). Resources on this page: hashes, projects, threatLists, uris.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/webrisk/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated (not in the Discovery document): the Submission API (`webrisk.projects.submissions.create`) is in a formal feature freeze and closed to new orders ahead of full deprecation no later than December 31, 2027; existing services stay operational until the end of the active contract (`web-risk/submission-api.md`, https://docs.cloud.google.com/web-risk/docs/submission-api). Do not use it for new integrations, despite the method description's pointer to Sales.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Source: https://webrisk.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

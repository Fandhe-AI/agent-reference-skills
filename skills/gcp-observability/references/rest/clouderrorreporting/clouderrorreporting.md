---
source: https://clouderrorreporting.googleapis.com/$discovery/rest?version=v1beta1
---

# Error Reporting API REST API (clouderrorreporting)

## Signature / Usage

Base URL: `https://clouderrorreporting.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1beta1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `clouderrorreporting.projects.deleteEvents`

- Versions: v1beta1
- `DELETE https://clouderrorreporting.googleapis.com/v1beta1/{+projectName}/events`
- Route of this method (from its `flatPath`; another method shares the URL template above): `DELETE https://clouderrorreporting.googleapis.com/v1beta1/projects/{projectsId}/events`
- Deletes all error events of a given project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `DeleteEventsResponse`

### `clouderrorreporting.projects.events.list`

- Versions: v1beta1
- `GET https://clouderrorreporting.googleapis.com/v1beta1/{+projectName}/events`
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://clouderrorreporting.googleapis.com/v1beta1/projects/{projectsId}/events`
- Lists the specified events.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListEventsResponse`

### `clouderrorreporting.projects.events.report`

- Versions: v1beta1
- `POST https://clouderrorreporting.googleapis.com/v1beta1/{+projectName}/events:report`
- Report an individual error event and record the event to a log. This endpoint accepts \*\*either\*\* an OAuth token, \*\*or\*\* an API key (https://support.google.com/cloud/answer/6158862) for authentication. To use an API key, append it to the URL as the value of a `key` parameter. For example: `POST https://clouderrorreporting.googleapis.com/v1beta1/{projectName}/events:report?key=123ABC456` \*\*Note:\*\* Error Reporting (https://cloud.google.com/error-reporting) is a service built on Cloud Logging and can analyze log entries when all of the following are true: \* Customer-managed encryption keys (CMEK) are disabled on the log bucket. \* The log bucket satisfies one of the following: \* The log bucket is stored in the same project where the logs originated. \* The logs were routed to a project, and then that project stored those logs in a log bucket that it owns.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ReportedErrorEvent`; Response: `ReportErrorEventResponse`

### `clouderrorreporting.projects.groupStats.list`

- Versions: v1beta1
- `GET https://clouderrorreporting.googleapis.com/v1beta1/{+projectName}/groupStats`
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://clouderrorreporting.googleapis.com/v1beta1/projects/{projectsId}/groupStats`
- Lists the specified groups.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGroupStatsResponse`

### `clouderrorreporting.projects.groups.get`

- Versions: v1beta1
- `GET https://clouderrorreporting.googleapis.com/v1beta1/{+groupName}`
- Get the specified group.
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://clouderrorreporting.googleapis.com/v1beta1/projects/{projectsId}/groups/{groupsId}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ErrorGroup`

### `clouderrorreporting.projects.groups.update`

- Versions: v1beta1
- `PUT https://clouderrorreporting.googleapis.com/v1beta1/{+name}`
- Route of this method (from its `flatPath`; another method shares the URL template above): `PUT https://clouderrorreporting.googleapis.com/v1beta1/projects/{projectsId}/groups/{groupsId}`
- Replace the data for the specified group. Fails if the group does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ErrorGroup`; Response: `ErrorGroup`

### `clouderrorreporting.projects.locations.deleteEvents`

- Versions: v1beta1
- `DELETE https://clouderrorreporting.googleapis.com/v1beta1/{+projectName}/events`
- Route of this method (from its `flatPath`; another method shares the URL template above): `DELETE https://clouderrorreporting.googleapis.com/v1beta1/projects/{projectsId}/locations/{locationsId}/events`
- Deletes all error events of a given project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `DeleteEventsResponse`

### `clouderrorreporting.projects.locations.events.list`

- Versions: v1beta1
- `GET https://clouderrorreporting.googleapis.com/v1beta1/{+projectName}/events`
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://clouderrorreporting.googleapis.com/v1beta1/projects/{projectsId}/locations/{locationsId}/events`
- Lists the specified events.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListEventsResponse`

### `clouderrorreporting.projects.locations.groupStats.list`

- Versions: v1beta1
- `GET https://clouderrorreporting.googleapis.com/v1beta1/{+projectName}/groupStats`
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://clouderrorreporting.googleapis.com/v1beta1/projects/{projectsId}/locations/{locationsId}/groupStats`
- Lists the specified groups.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGroupStatsResponse`

### `clouderrorreporting.projects.locations.groups.get`

- Versions: v1beta1
- `GET https://clouderrorreporting.googleapis.com/v1beta1/{+groupName}`
- Get the specified group.
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://clouderrorreporting.googleapis.com/v1beta1/projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ErrorGroup`

### `clouderrorreporting.projects.locations.groups.update`

- Versions: v1beta1
- `PUT https://clouderrorreporting.googleapis.com/v1beta1/{+name}`
- Route of this method (from its `flatPath`; another method shares the URL template above): `PUT https://clouderrorreporting.googleapis.com/v1beta1/projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`
- Replace the data for the specified group. Fails if the group does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ErrorGroup`; Response: `ErrorGroup`

### Example request

Generated from the Discovery entry of `clouderrorreporting.projects.events.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`, and required query parameters; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1beta1/projects/PROJECT/events?groupId=GROUP_ID HTTP/1.1
Host: clouderrorreporting.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `clouderrorreporting.projects.deleteEvents` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectName` | path | string | yes | Required. The resource name of the Google Cloud Platform project. Examples: `projects/my-project-123`, `projects/my-project-123/locations/global`. For a list of supported locations, see Supported Regions (https://cloud.google.com/logging/docs/region-support). `global` is the default when unspecified. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `clouderrorreporting.projects.locations.deleteEvents`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `clouderrorreporting.projects.events.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectName` | path | string | yes | Required. The resource name of the Google Cloud Platform project. Examples: `projects/my-project-123`, `projects/my-project-123/locations/global`. For a list of supported locations, see Supported Regions (https://cloud.google.com/logging/docs/region-support). `global` is the default when unspecified. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `clouderrorreporting.projects.locations.events.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `groupId` | query | string | yes | Required. The group for which events shall be returned. The `group_id` is a unique identifier for a particular error group. The identifier is derived from key parts of the error-log content and is treated as Service Data. For information about how Service Data is handled, see Google Cloud Privacy Notice (https://cloud.google.com/terms/cloud-privacy-notice). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return per response. |
| `pageToken` | query | string | no | Optional. A `next_page_token` provided by a previous response. In the REST JSON response the field is `nextPageToken` (`ListEventsResponse`); pass its value as `pageToken`. |
| `serviceFilter.resourceType` | query | string | no | Optional. The exact value to match against `ServiceContext.resource_type` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.resource_type). |
| `serviceFilter.service` | query | string | no | Optional. The exact value to match against `ServiceContext.service` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.service). |
| `serviceFilter.version` | query | string | no | Optional. The exact value to match against `ServiceContext.version` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.version). |
| `timeRange.period` | query | string enum | no | Restricts the query to the specified time range. Values: `PERIOD_UNSPECIFIED`, `PERIOD_1_HOUR`, `PERIOD_6_HOURS`, `PERIOD_1_DAY`, `PERIOD_1_WEEK`, `PERIOD_30_DAYS`. |

### `clouderrorreporting.projects.events.report` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectName` | path | string | yes | Required. The resource name of the Google Cloud Platform project. Written as `projects/{projectId}`, where `{projectId}` is the Google Cloud Platform project ID (https://support.google.com/cloud/answer/6158840). Example: // `projects/my-project-123`. |

### `clouderrorreporting.projects.groupStats.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectName` | path | string | yes | Required. The resource name of the Google Cloud Platform project. Examples: `projects/my-project-123`, `projects/5551234`, `projects/my-project-123/locations/us-central1`, `projects/5551234/locations/us-central1`. For a list of supported locations, see Supported Regions (https://cloud.google.com/logging/docs/region-support). `global` is the default when unspecified. Use `-` as a wildcard to request group stats from all regions. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `clouderrorreporting.projects.locations.groupStats.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `alignment` | query | string enum | no | Optional. The alignment of the timed counts to be returned. Default is `ALIGNMENT_EQUAL_AT_END`. Values: `ERROR_COUNT_ALIGNMENT_UNSPECIFIED`, `ALIGNMENT_EQUAL_ROUNDED`, `ALIGNMENT_EQUAL_AT_END`. |
| `alignmentTime` | query | string (google-datetime) | no | Optional. Time where the timed counts shall be aligned if rounded alignment is chosen. Default is 00:00 UTC. |
| `groupId` | query | repeated string | no | Optional. List all ErrorGroupStats with these IDs. The `group_id` is a unique identifier for a particular error group. The identifier is derived from key parts of the error-log content and is treated as Service Data. For information about how Service Data is handled, see Google Cloud Privacy Notice (https://cloud.google.com/terms/cloud-privacy-notice). |
| `order` | query | string enum | no | Optional. The sort order in which the results are returned. Default is `COUNT_DESC`. Values: `GROUP_ORDER_UNSPECIFIED`, `COUNT_DESC`, `LAST_SEEN_DESC`, `CREATED_DESC`, `AFFECTED_USERS_DESC`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return per response. Default is 20. |
| `pageToken` | query | string | no | Optional. A next_page_token provided by a previous response. To view additional results, pass this token along with the identical query parameters as the first request. In the REST JSON response the field is `nextPageToken` (`ListGroupStatsResponse`); pass its value as `pageToken`. |
| `serviceFilter.resourceType` | query | string | no | Optional. The exact value to match against `ServiceContext.resource_type` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.resource_type). |
| `serviceFilter.service` | query | string | no | Optional. The exact value to match against `ServiceContext.service` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.service). |
| `serviceFilter.version` | query | string | no | Optional. The exact value to match against `ServiceContext.version` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.version). |
| `timeRange.period` | query | string enum | no | Restricts the query to the specified time range. Values: `PERIOD_UNSPECIFIED`, `PERIOD_1_HOUR`, `PERIOD_6_HOURS`, `PERIOD_1_DAY`, `PERIOD_1_WEEK`, `PERIOD_30_DAYS`. |
| `timedCountDuration` | query | string (google-duration) | no | Optional. The preferred duration for a single returned TimedCount. If not set, no timed counts are returned. |

### `clouderrorreporting.projects.groups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupName` | path | string | yes | Required. The group resource name. Call groupStats.list to return a list of groups belonging to this project. Examples: `projects/my-project-123/groups/my-group`, `projects/my-project-123/locations/global/groups/my-group` In the group resource name, the `group_id` is a unique identifier for a particular error group. The identifier is derived from key parts of the error-log content and is treated as Service Data. For information about how Service Data is handled, see Google Cloud Privacy Notice (https://cloud.google.com/terms/cloud-privacy-notice). For a list of supported locations, see Supported Regions (https://cloud.google.com/logging/docs/region-support). `global` is the default when unspecified. This route takes `projects/{projectsId}/groups/{groupsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`, use `clouderrorreporting.projects.locations.groups.get`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `clouderrorreporting.projects.groups.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The group resource name. In the group resource name, the `group_id` is a unique identifier for a particular error group. The identifier is derived from key parts of the error-log content and is treated as Service Data. For information about how Service Data is handled, see Google Cloud Privacy Notice (https://cloud.google.com/terms/cloud-privacy-notice). For a list of supported locations, see Supported Regions (https://cloud.google.com/logging/docs/region-support). `global` is the default when unspecified. This route takes `projects/{projectsId}/groups/{groupsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`, use `clouderrorreporting.projects.locations.groups.update`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `clouderrorreporting.projects.locations.deleteEvents` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectName` | path | string | yes | Required. The resource name of the Google Cloud Platform project. Examples: `projects/my-project-123`, `projects/my-project-123/locations/global`. For a list of supported locations, see Supported Regions (https://cloud.google.com/logging/docs/region-support). `global` is the default when unspecified. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `clouderrorreporting.projects.deleteEvents`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `clouderrorreporting.projects.locations.events.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectName` | path | string | yes | Required. The resource name of the Google Cloud Platform project. Examples: `projects/my-project-123`, `projects/my-project-123/locations/global`. For a list of supported locations, see Supported Regions (https://cloud.google.com/logging/docs/region-support). `global` is the default when unspecified. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `clouderrorreporting.projects.events.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `groupId` | query | string | yes | Required. The group for which events shall be returned. The `group_id` is a unique identifier for a particular error group. The identifier is derived from key parts of the error-log content and is treated as Service Data. For information about how Service Data is handled, see Google Cloud Privacy Notice (https://cloud.google.com/terms/cloud-privacy-notice). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return per response. |
| `pageToken` | query | string | no | Optional. A `next_page_token` provided by a previous response. In the REST JSON response the field is `nextPageToken` (`ListEventsResponse`); pass its value as `pageToken`. |
| `serviceFilter.resourceType` | query | string | no | Optional. The exact value to match against `ServiceContext.resource_type` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.resource_type). |
| `serviceFilter.service` | query | string | no | Optional. The exact value to match against `ServiceContext.service` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.service). |
| `serviceFilter.version` | query | string | no | Optional. The exact value to match against `ServiceContext.version` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.version). |
| `timeRange.period` | query | string enum | no | Restricts the query to the specified time range. Values: `PERIOD_UNSPECIFIED`, `PERIOD_1_HOUR`, `PERIOD_6_HOURS`, `PERIOD_1_DAY`, `PERIOD_1_WEEK`, `PERIOD_30_DAYS`. |

### `clouderrorreporting.projects.locations.groupStats.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectName` | path | string | yes | Required. The resource name of the Google Cloud Platform project. Examples: `projects/my-project-123`, `projects/5551234`, `projects/my-project-123/locations/us-central1`, `projects/5551234/locations/us-central1`. For a list of supported locations, see Supported Regions (https://cloud.google.com/logging/docs/region-support). `global` is the default when unspecified. Use `-` as a wildcard to request group stats from all regions. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `clouderrorreporting.projects.groupStats.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `alignment` | query | string enum | no | Optional. The alignment of the timed counts to be returned. Default is `ALIGNMENT_EQUAL_AT_END`. Values: `ERROR_COUNT_ALIGNMENT_UNSPECIFIED`, `ALIGNMENT_EQUAL_ROUNDED`, `ALIGNMENT_EQUAL_AT_END`. |
| `alignmentTime` | query | string (google-datetime) | no | Optional. Time where the timed counts shall be aligned if rounded alignment is chosen. Default is 00:00 UTC. |
| `groupId` | query | repeated string | no | Optional. List all ErrorGroupStats with these IDs. The `group_id` is a unique identifier for a particular error group. The identifier is derived from key parts of the error-log content and is treated as Service Data. For information about how Service Data is handled, see Google Cloud Privacy Notice (https://cloud.google.com/terms/cloud-privacy-notice). |
| `order` | query | string enum | no | Optional. The sort order in which the results are returned. Default is `COUNT_DESC`. Values: `GROUP_ORDER_UNSPECIFIED`, `COUNT_DESC`, `LAST_SEEN_DESC`, `CREATED_DESC`, `AFFECTED_USERS_DESC`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return per response. Default is 20. |
| `pageToken` | query | string | no | Optional. A next_page_token provided by a previous response. To view additional results, pass this token along with the identical query parameters as the first request. In the REST JSON response the field is `nextPageToken` (`ListGroupStatsResponse`); pass its value as `pageToken`. |
| `serviceFilter.resourceType` | query | string | no | Optional. The exact value to match against `ServiceContext.resource_type` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.resource_type). |
| `serviceFilter.service` | query | string | no | Optional. The exact value to match against `ServiceContext.service` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.service). |
| `serviceFilter.version` | query | string | no | Optional. The exact value to match against `ServiceContext.version` (https://cloud.google.com/error-reporting/reference/rest/v1beta1/ServiceContext#FIELDS.version). |
| `timeRange.period` | query | string enum | no | Restricts the query to the specified time range. Values: `PERIOD_UNSPECIFIED`, `PERIOD_1_HOUR`, `PERIOD_6_HOURS`, `PERIOD_1_DAY`, `PERIOD_1_WEEK`, `PERIOD_30_DAYS`. |
| `timedCountDuration` | query | string (google-duration) | no | Optional. The preferred duration for a single returned TimedCount. If not set, no timed counts are returned. |

### `clouderrorreporting.projects.locations.groups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupName` | path | string | yes | Required. The group resource name. Call groupStats.list to return a list of groups belonging to this project. Examples: `projects/my-project-123/groups/my-group`, `projects/my-project-123/locations/global/groups/my-group` In the group resource name, the `group_id` is a unique identifier for a particular error group. The identifier is derived from key parts of the error-log content and is treated as Service Data. For information about how Service Data is handled, see Google Cloud Privacy Notice (https://cloud.google.com/terms/cloud-privacy-notice). For a list of supported locations, see Supported Regions (https://cloud.google.com/logging/docs/region-support). `global` is the default when unspecified. This route takes `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}` (from its `flatPath`); for `projects/{projectsId}/groups/{groupsId}`, use `clouderrorreporting.projects.groups.get`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `clouderrorreporting.projects.locations.groups.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The group resource name. In the group resource name, the `group_id` is a unique identifier for a particular error group. The identifier is derived from key parts of the error-log content and is treated as Service Data. For information about how Service Data is handled, see Google Cloud Privacy Notice (https://cloud.google.com/terms/cloud-privacy-notice). For a list of supported locations, see Supported Regions (https://cloud.google.com/logging/docs/region-support). `global` is the default when unspecified. This route takes `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}` (from its `flatPath`); for `projects/{projectsId}/groups/{groupsId}`, use `clouderrorreporting.projects.groups.update`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

## Notes

- Generated from the Discovery document(s) v1beta1 of `clouderrorreporting` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/clouderrorreporting.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1beta1 (revision 20260814) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/clouderrorreporting.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/clouderrorreporting/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery document (`clouderrorreporting` v1beta1, revision 20260814) also lists 44 endpoints of the form `https://clouderrorreporting.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://clouderrorreporting.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://clouderrorreporting.us.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the methods marked "Shortened from the Discovery description, which lists the forms of both routes" share their URL template with another route, and their path-variable descriptions list the resource-name forms of both routes (for example "Must be in the format projects/{project_id}/locations/{location_id} or projects/{project_id}." or "If you are using the regionless method ... If you are using the regionalized method ..."); the table removes those sentences and gives only the form of the route in the method's `flatPath`, with the method to use for the other form.
- Source: https://clouderrorreporting.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

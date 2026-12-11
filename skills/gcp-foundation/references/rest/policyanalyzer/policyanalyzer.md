---
source:
  - https://policyanalyzer.googleapis.com/$discovery/rest?version=v1
  - https://policyanalyzer.googleapis.com/$discovery/rest?version=v1beta1
---

# Policy Analyzer API REST API (policyanalyzer)

## Signature / Usage

Base URL: `https://policyanalyzer.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `policyanalyzer.folders.locations.activityTypes.activities.query`

- Versions: v1, v1beta1
- `GET https://policyanalyzer.googleapis.com/v1/{+parent}/activities:query`
- Queries policy activities on Google Cloud resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicyanalyzerV1QueryActivityResponse` (v1)](../../rest-schemas/policyanalyzer/policyanalyzer.md#googlecloudpolicyanalyzerv1queryactivityresponse), [`GoogleCloudPolicyanalyzerV1beta1QueryActivityResponse` (v1beta1)](../../rest-schemas/policyanalyzer/policyanalyzer.md#googlecloudpolicyanalyzerv1beta1queryactivityresponse)

### `policyanalyzer.organizations.locations.activityTypes.activities.query`

- Versions: v1, v1beta1
- `GET https://policyanalyzer.googleapis.com/v1/{+parent}/activities:query`
- Queries policy activities on Google Cloud resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicyanalyzerV1QueryActivityResponse` (v1)](../../rest-schemas/policyanalyzer/policyanalyzer.md#googlecloudpolicyanalyzerv1queryactivityresponse), [`GoogleCloudPolicyanalyzerV1beta1QueryActivityResponse` (v1beta1)](../../rest-schemas/policyanalyzer/policyanalyzer.md#googlecloudpolicyanalyzerv1beta1queryactivityresponse)

### `policyanalyzer.projects.locations.activityTypes.activities.query`

- Versions: v1, v1beta1
- `GET https://policyanalyzer.googleapis.com/v1/{+parent}/activities:query`
- Queries policy activities on Google Cloud resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicyanalyzerV1QueryActivityResponse` (v1)](../../rest-schemas/policyanalyzer/policyanalyzer.md#googlecloudpolicyanalyzerv1queryactivityresponse), [`GoogleCloudPolicyanalyzerV1beta1QueryActivityResponse` (v1beta1)](../../rest-schemas/policyanalyzer/policyanalyzer.md#googlecloudpolicyanalyzerv1beta1queryactivityresponse)

### Example request

Generated from the Discovery entry of `policyanalyzer.folders.locations.activityTypes.activities.query` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/folders/FOLDER/locations/LOCATION/activityTypes/ACTIVITY_TYPE/activities:query HTTP/1.1
Host: policyanalyzer.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `policyanalyzer.folders.locations.activityTypes.activities.query` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The container resource on which to execute the request. Acceptable formats LOCATION here refers to Google Cloud Locations: https://cloud.google.com/about/locations/. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/activityTypes/{activityTypesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. Filter expression to restrict the activities returned. For serviceAccountLastAuthentication activities, supported filters are: - `activities.full_resource_name {=} [STRING]` - `activities.fullResourceName {=} [STRING]` where `[STRING]` is the full resource name of the service account. For serviceAccountKeyLastAuthentication activities, supported filters are: - `activities.full_resource_name {=} [STRING]` - `activities.fullResourceName {=} [STRING]` where `[STRING]` is the full resource name of the service account key. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Max limit is 1000. Non-positive values are ignored. The presence of `nextPageToken` in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. `pageToken` must be the value of `nextPageToken` from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `policyanalyzer.organizations.locations.activityTypes.activities.query` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The container resource on which to execute the request. Acceptable formats LOCATION here refers to Google Cloud Locations: https://cloud.google.com/about/locations/. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/activityTypes/{activityTypesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. Filter expression to restrict the activities returned. For serviceAccountLastAuthentication activities, supported filters are: - `activities.full_resource_name {=} [STRING]` - `activities.fullResourceName {=} [STRING]` where `[STRING]` is the full resource name of the service account. For serviceAccountKeyLastAuthentication activities, supported filters are: - `activities.full_resource_name {=} [STRING]` - `activities.fullResourceName {=} [STRING]` where `[STRING]` is the full resource name of the service account key. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Max limit is 1000. Non-positive values are ignored. The presence of `nextPageToken` in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. `pageToken` must be the value of `nextPageToken` from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `policyanalyzer.projects.locations.activityTypes.activities.query` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The container resource on which to execute the request. Acceptable formats: `projects/[PROJECT_ID\|PROJECT_NUMBER]/locations/[LOCATION]/activityTypes/[ACTIVITY_TYPE]` LOCATION here refers to Google Cloud Locations: https://cloud.google.com/about/locations/ Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/activityTypes/{activityTypesId}`. |
| `filter` | query | string | no | Optional. Filter expression to restrict the activities returned. For serviceAccountLastAuthentication activities, supported filters are: - `activities.full_resource_name {=} [STRING]` - `activities.fullResourceName {=} [STRING]` where `[STRING]` is the full resource name of the service account. For serviceAccountKeyLastAuthentication activities, supported filters are: - `activities.full_resource_name {=} [STRING]` - `activities.fullResourceName {=} [STRING]` where `[STRING]` is the full resource name of the service account key. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Max limit is 1000. Non-positive values are ignored. The presence of `nextPageToken` in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. `pageToken` must be the value of `nextPageToken` from the previous response. The values of other method parameters should be identical to those in the previous call. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `policyanalyzer` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/policyanalyzer.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260910) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/policyanalyzer.v1.json, v1beta1 (revision 20260910) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/policyanalyzer.v1beta1.json). Resources on this page: folders, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/policyanalyzer/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Source: https://policyanalyzer.googleapis.com/$discovery/rest?version=v1, https://policyanalyzer.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

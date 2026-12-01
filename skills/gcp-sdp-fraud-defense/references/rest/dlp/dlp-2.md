---
source: https://dlp.googleapis.com/$discovery/rest?version=v2
---

# Sensitive Data Protection (DLP) REST API (dlp) (part 2/2)

## Signature / Usage

Base URL: `https://dlp.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `dlp.projects.locations.inspectTemplates.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets an InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.projects.locations.inspectTemplates.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/inspectTemplates`
- Lists InspectTemplates. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListInspectTemplatesResponse`

### `dlp.projects.locations.inspectTemplates.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateInspectTemplateRequest`; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.projects.locations.jobTriggers.activate`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+name}:activate`
- Activate a job trigger. Causes the immediate execute of a trigger instead of waiting on the trigger event to occur.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2ActivateJobTriggerRequest`; Response: `GooglePrivacyDlpV2DlpJob`

### `dlp.projects.locations.jobTriggers.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/jobTriggers`
- Creates a job trigger to run DLP actions such as scanning storage for sensitive information on a set schedule. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateJobTriggerRequest`; Response: `GooglePrivacyDlpV2JobTrigger`

### `dlp.projects.locations.jobTriggers.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a job trigger. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.locations.jobTriggers.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a job trigger. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2JobTrigger`

### `dlp.projects.locations.jobTriggers.hybridInspect`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+name}:hybridInspect`
- Inspect hybrid content and store findings to a trigger. The inspection will be processed asynchronously. To review the findings monitor the jobs within the trigger.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2HybridInspectJobTriggerRequest`; Response: `GooglePrivacyDlpV2HybridInspectResponse`

### `dlp.projects.locations.jobTriggers.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/jobTriggers`
- Lists job triggers. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListJobTriggersResponse`

### `dlp.projects.locations.jobTriggers.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates a job trigger. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateJobTriggerRequest`; Response: `GooglePrivacyDlpV2JobTrigger`

### `dlp.projects.locations.projectDataProfiles.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a project data profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ProjectDataProfile`

### `dlp.projects.locations.projectDataProfiles.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/projectDataProfiles`
- Lists project data profiles for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListProjectDataProfilesResponse`

### `dlp.projects.locations.storedInfoTypes.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/storedInfoTypes`
- Creates a pre-built stored infoType to be used for inspection. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateStoredInfoTypeRequest`; Response: `GooglePrivacyDlpV2StoredInfoType`

### `dlp.projects.locations.storedInfoTypes.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a stored infoType. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.locations.storedInfoTypes.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a stored infoType. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2StoredInfoType`

### `dlp.projects.locations.storedInfoTypes.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/storedInfoTypes`
- Lists stored infoTypes. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListStoredInfoTypesResponse`

### `dlp.projects.locations.storedInfoTypes.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the stored infoType by creating a new version. The existing version will continue to be used until the new version is ready. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateStoredInfoTypeRequest`; Response: `GooglePrivacyDlpV2StoredInfoType`

### `dlp.projects.locations.tableDataProfiles.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Delete a TableDataProfile. Will not prevent the profile from being regenerated if the table is still included in a discovery configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.locations.tableDataProfiles.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a table data profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2TableDataProfile`

### `dlp.projects.locations.tableDataProfiles.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/tableDataProfiles`
- Lists table data profiles for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListTableDataProfilesResponse`

### `dlp.projects.storedInfoTypes.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/storedInfoTypes`
- Creates a pre-built stored infoType to be used for inspection. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateStoredInfoTypeRequest`; Response: `GooglePrivacyDlpV2StoredInfoType`

### `dlp.projects.storedInfoTypes.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a stored infoType. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.storedInfoTypes.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a stored infoType. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2StoredInfoType`

### `dlp.projects.storedInfoTypes.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/storedInfoTypes`
- Lists stored infoTypes. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListStoredInfoTypesResponse`

### `dlp.projects.storedInfoTypes.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the stored infoType by creating a new version. The existing version will continue to be used until the new version is ready. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateStoredInfoTypeRequest`; Response: `GooglePrivacyDlpV2StoredInfoType`

### Example request

Generated from the Discovery entry of `dlp.projects.locations.inspectTemplates.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v2/projects/PROJECT/locations/LOCATION/inspectTemplates/INSPECT_TEMPLATE HTTP/1.1
Host: dlp.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `dlp.projects.locations.inspectTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/inspectTemplates/{inspectTemplatesId}`. The Discovery description reads "Resource name of the organization and inspectTemplate to be read, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342."; in it, `organizations/433245324/inspectTemplates/432452342` (route of `dlp.organizations.inspectTemplates.get`) names another route, not this method (see Notes). |

### `dlp.projects.locations.inspectTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.inspectTemplates.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `create_time`: corresponds to the time the template was created. - `update_time`: corresponds to the time the template was last updated. - `name`: corresponds to the template's name. - `display_name`: corresponds to the template's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListInspectTemplates`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListInspectTemplatesResponse`); pass its value as `pageToken`. |

### `dlp.projects.locations.inspectTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/inspectTemplates/{inspectTemplatesId}`. The Discovery description reads "Resource name of organization and inspectTemplate to be updated, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342."; in it, `organizations/433245324/inspectTemplates/432452342` (route of `dlp.organizations.inspectTemplates.patch`) names another route, not this method (see Notes). |

### `dlp.projects.locations.jobTriggers.activate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobTriggers/{jobTriggersId}`. The Discovery description reads "Resource name of the trigger to activate, for example `projects/dlp-test-project/jobTriggers/53234423`."; in it, `projects/dlp-test-project/jobTriggers/53234423` (route of `dlp.projects.jobTriggers.activate`) names another route, not this method (see Notes). |

### `dlp.projects.locations.jobTriggers.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.jobTriggers.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.locations.jobTriggers.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobTriggers/{jobTriggersId}`. The Discovery description reads "Resource name of the project and the triggeredJob, for example `projects/dlp-test-project/jobTriggers/53234423`."; in it, `projects/dlp-test-project/jobTriggers/53234423` (route of `dlp.projects.jobTriggers.delete`) names another route, not this method (see Notes). |

### `dlp.projects.locations.jobTriggers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobTriggers/{jobTriggersId}`. The Discovery description reads "Resource name of the project and the triggeredJob, for example `projects/dlp-test-project/jobTriggers/53234423`."; in it, `projects/dlp-test-project/jobTriggers/53234423` (route of `dlp.projects.jobTriggers.get`) names another route, not this method (see Notes). |

### `dlp.projects.locations.jobTriggers.hybridInspect` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the trigger to execute a hybrid inspect on, for example `projects/dlp-test-project/jobTriggers/53234423`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobTriggers/{jobTriggersId}`. |

### `dlp.projects.locations.jobTriggers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.jobTriggers.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields/values for inspect triggers: - `status` - HEALTHY\|PAUSED\|CANCELLED - `inspected_storage` - DATASTORE\|CLOUD_STORAGE\|BIGQUERY - 'last_run_time` - RFC 3339 formatted timestamp, surrounded by quotation marks. Nanoseconds are ignored. - 'error_count' - Number of errors that have occurred while running. * The operator must be `=` or `!=\` for status and inspected_storage. The syntax is based on https://google.aip.dev/160. Examples: \* inspected_storage = cloud_storage AND status = HEALTHY \* inspected_storage = cloud_storage OR inspected_storage = bigquery \* inspected_storage = cloud_storage AND (state = PAUSED OR state = HEALTHY) \* last_run_time > \\"2017-12-12T00:00:00+00:00\\" The length of this field should be no more than 500 characters. |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of triggeredJob fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `create_time`: corresponds to the time the JobTrigger was created. - `update_time`: corresponds to the time the JobTrigger was last updated. - `last_run_time`: corresponds to the last time the JobTrigger ran. - `name`: corresponds to the JobTrigger's name. - `display_name`: corresponds to the JobTrigger's display name. - `status`: corresponds to JobTrigger's status. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by a server. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to ListJobTriggers. `order_by` field must not change for subsequent calls. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListJobTriggersResponse`); pass its value as `pageToken`. |
| `type` | query | string enum | no | The type of jobs. Will use `DlpJobType.INSPECT` if not set. Values: `DLP_JOB_TYPE_UNSPECIFIED`, `INSPECT_JOB`, `RISK_ANALYSIS_JOB`. `DLP_JOB_TYPE_UNSPECIFIED` defaults to `INSPECT_JOB`. |

### `dlp.projects.locations.jobTriggers.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobTriggers/{jobTriggersId}`. The Discovery description reads "Resource name of the project and the triggeredJob, for example `projects/dlp-test-project/jobTriggers/53234423`."; in it, `projects/dlp-test-project/jobTriggers/53234423` (route of `dlp.projects.jobTriggers.patch`) names another route, not this method (see Notes). |

### `dlp.projects.locations.projectDataProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/projectDataProfiles/{projectDataProfilesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `dlp.projects.locations.projectDataProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. organizations/{org_id}/locations/{loc_id} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields: - `project_id`: the Google Cloud project ID - `sensitivity_level`: HIGH\|MODERATE\|LOW - `data_risk_level`: HIGH\|MODERATE\|LOW - `status_code`: an RPC status code as defined in https://github.com/googleapis/googleapis/blob/master/google/rpc/code.proto - `profile_last_generated`: Date and time the profile was last generated \* The operator must be `=` or `!=`. The `profile_last_generated` filter also supports `<` and `>`. The syntax is based on https://google.aip.dev/160. Examples: \* `project_id = 12345 AND status_code = 1` \* `project_id = 12345 AND sensitivity_level = HIGH` \* `profile_last_generated < "2025-01-01T00:00:00.000Z"` The length of this field should be no more than 500 characters. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Only one order field at a time is allowed. Examples: \* `project_id` \* `sensitivity_level desc` Supported fields: - `project_id`: Google Cloud project ID - `sensitivity_level`: How sensitive the data in a project is, at most - `data_risk_level`: How much risk is associated with this data - `profile_last_generated`: Date and time (in epoch seconds) the profile was last generated |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero, server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListProjectDataProfilesResponse`); pass its value as `pageToken`. |

### `dlp.projects.locations.storedInfoTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.storedInfoTypes.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.locations.storedInfoTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/storedInfoTypes/{storedInfoTypesId}`. The Discovery description reads "Resource name of the organization and storedInfoType to be deleted, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342."; in it, `organizations/433245324/storedInfoTypes/432452342` (route of `dlp.organizations.storedInfoTypes.delete`) names another route, not this method (see Notes). |

### `dlp.projects.locations.storedInfoTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/storedInfoTypes/{storedInfoTypesId}`. The Discovery description reads "Resource name of the organization and storedInfoType to be read, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342."; in it, `organizations/433245324/storedInfoTypes/432452342` (route of `dlp.organizations.storedInfoTypes.get`) names another route, not this method (see Notes). |

### `dlp.projects.locations.storedInfoTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.storedInfoTypes.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc, display_name, create_time desc` Supported fields are: - `create_time`: corresponds to the time the most recent version of the resource was created. - `state`: corresponds to the state of the resource. - `name`: corresponds to resource name. - `display_name`: corresponds to info type's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListStoredInfoTypes`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListStoredInfoTypesResponse`); pass its value as `pageToken`. |

### `dlp.projects.locations.storedInfoTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/storedInfoTypes/{storedInfoTypesId}`. The Discovery description reads "Resource name of organization and storedInfoType to be updated, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342."; in it, `organizations/433245324/storedInfoTypes/432452342` (route of `dlp.organizations.storedInfoTypes.patch`) names another route, not this method (see Notes). |

### `dlp.projects.locations.tableDataProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the table data profile. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tableDataProfiles/{tableDataProfilesId}`. |

### `dlp.projects.locations.tableDataProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tableDataProfiles/{tableDataProfilesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `dlp.projects.locations.tableDataProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the organization or project, for example `organizations/433245324/locations/europe` or `projects/project-id/locations/asia`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/433245324/locations/europe` (route of `dlp.organizations.locations.tableDataProfiles.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields: - `project_id`: The Google Cloud project ID - `dataset_id`: The BigQuery dataset ID - `table_id`: The ID of the BigQuery table - `sensitivity_level`: HIGH\|MODERATE\|LOW - `data_risk_level`: HIGH\|MODERATE\|LOW - `resource_visibility`: PUBLIC\|RESTRICTED - `status_code`: an RPC status code as defined in https://github.com/googleapis/googleapis/blob/master/google/rpc/code.proto - `profile_last_generated`: Date and time the profile was last generated \* The operator must be `=` or `!=`. The `profile_last_generated` filter also supports `<` and `>`. The syntax is based on https://google.aip.dev/160. Examples: \* `project_id = 12345 AND status_code = 1` \* `project_id = 12345 AND sensitivity_level = HIGH` \* `project_id = 12345 AND resource_visibility = PUBLIC` \* `profile_last_generated < "2025-01-01T00:00:00.000Z"` The length of this field should be no more than 500 characters. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Only one order field at a time is allowed. Examples: \* `project_id asc` \* `table_id` \* `sensitivity_level desc` Supported fields are: - `project_id`: The Google Cloud project ID. - `dataset_id`: The ID of a BigQuery dataset. - `table_id`: The ID of a BigQuery table. - `sensitivity_level`: How sensitive the data in a table is, at most. - `data_risk_level`: How much risk is associated with this data. - `profile_last_generated`: When the profile was last updated in epoch seconds. - `last_modified`: The last time the resource was modified. - `resource_visibility`: Visibility restriction for this resource. - `row_count`: Number of rows in this resource. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero, server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListTableDataProfilesResponse`); pass its value as `pageToken`. |

### `dlp.projects.storedInfoTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.storedInfoTypes.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.storedInfoTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/storedInfoTypes/{storedInfoTypesId}`. The Discovery description reads "Resource name of the organization and storedInfoType to be deleted, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342."; in it, `organizations/433245324/storedInfoTypes/432452342` (route of `dlp.organizations.storedInfoTypes.delete`) names another route, not this method (see Notes). |

### `dlp.projects.storedInfoTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/storedInfoTypes/{storedInfoTypesId}`. The Discovery description reads "Resource name of the organization and storedInfoType to be read, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342."; in it, `organizations/433245324/storedInfoTypes/432452342` (route of `dlp.organizations.storedInfoTypes.get`) names another route, not this method (see Notes). |

### `dlp.projects.storedInfoTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.storedInfoTypes.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc, display_name, create_time desc` Supported fields are: - `create_time`: corresponds to the time the most recent version of the resource was created. - `state`: corresponds to the state of the resource. - `name`: corresponds to resource name. - `display_name`: corresponds to info type's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListStoredInfoTypes`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListStoredInfoTypesResponse`); pass its value as `pageToken`. |

### `dlp.projects.storedInfoTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/storedInfoTypes/{storedInfoTypesId}`. The Discovery description reads "Resource name of organization and storedInfoType to be updated, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342."; in it, `organizations/433245324/storedInfoTypes/432452342` (route of `dlp.organizations.storedInfoTypes.patch`) names another route, not this method (see Notes). |

## Notes

- Generated from the Discovery document(s) v2 of `dlp` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/dlp.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261031) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dlp.v2.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/dlp/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery document (`dlp` v2, revision 20261031) also lists 48 endpoints of the form `https://dlp.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `in`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://dlp.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://dlp.africa-south1.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the methods marked "Shortened from the Discovery description, which lists the forms of both routes" share their URL template with another route, and their path-variable descriptions list the resource-name forms of both routes (for example "Must be in the format projects/{project_id}/locations/{location_id} or projects/{project_id}." or "If you are using the regionless method ... If you are using the regionalized method ..."); the table removes those sentences and gives only the form of the route in the method's `flatPath`, with the method to use for the other form.
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://dlp.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

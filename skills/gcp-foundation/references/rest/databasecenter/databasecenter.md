---
source: https://databasecenter.googleapis.com/$discovery/rest?version=v1beta
---

# Database Center API REST API (databasecenter)

## Signature / Usage

Base URL: `https://databasecenter.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1beta). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `databasecenter.folders.aggregateQueryStats`

- Versions: v1beta
- `POST https://databasecenter.googleapis.com/v1beta/{+parent}:aggregateQueryStats`
- AggregateQueryStats provides database resource query execution statistics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AggregateQueryStatsRequest`; Response: `AggregateQueryStatsResponse`

### `databasecenter.organizations.aggregateQueryStats`

- Versions: v1beta
- `POST https://databasecenter.googleapis.com/v1beta/{+parent}:aggregateQueryStats`
- AggregateQueryStats provides database resource query execution statistics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AggregateQueryStatsRequest`; Response: `AggregateQueryStatsResponse`

### `databasecenter.projects.aggregateQueryStats`

- Versions: v1beta
- `POST https://databasecenter.googleapis.com/v1beta/{+parent}:aggregateQueryStats`
- AggregateQueryStats provides database resource query execution statistics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AggregateQueryStatsRequest`; Response: `AggregateQueryStatsResponse`

### `databasecenter.aggregateFleet`

- Versions: v1beta
- `GET https://databasecenter.googleapis.com/v1beta:aggregateFleet`
- AggregateFleet provides statistics about the fleet grouped by various fields.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AggregateFleetResponse`

### `databasecenter.aggregateIssueStats`

- Versions: v1beta
- `POST https://databasecenter.googleapis.com/v1beta:aggregateIssueStats`
- AggregateIssueStats provides database resource issues statistics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AggregateIssueStatsRequest`; Response: `AggregateIssueStatsResponse`

### `databasecenter.queryDatabaseResourceGroups`

- Versions: v1beta
- `POST https://databasecenter.googleapis.com/v1beta:queryDatabaseResourceGroups`
- QueryDatabaseResourceGroups returns paginated results of database groups.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `QueryDatabaseResourceGroupsRequest`; Response: `QueryDatabaseResourceGroupsResponse`

### `databasecenter.queryIssues`

- Versions: v1beta
- `POST https://databasecenter.googleapis.com/v1beta:queryIssues`
- QueryIssues provides a list of issues and recommendations that a user has access to and that are within the requested scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `QueryIssuesRequest`; Response: `QueryIssuesResponse`

### `databasecenter.queryProducts`

- Versions: v1beta
- `GET https://databasecenter.googleapis.com/v1beta:queryProducts`
- QueryProducts provides a list of all possible products which can be used to filter database resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `QueryProductsResponse`

### Example request

Generated from the Discovery entry of `databasecenter.aggregateFleet` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`, and required query parameters; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1beta:aggregateFleet?parent=PARENT HTTP/1.1
Host: databasecenter.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `databasecenter.folders.aggregateQueryStats` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent can be a project, a folder, or an organization. The search is limited to the resources within the `parent`. The allowed values are: \* projects/{PROJECT_ID} (e.g., "projects/foo-bar") \* projects/{PROJECT_NUMBER} (e.g., "projects/12345678") \* folders/{FOLDER_NUMBER} (e.g., "folders/1234567") \* organizations/{ORGANIZATION_NUMBER} (e.g., "organizations/123456"). Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `projects/{PROJECT_ID}` (route of `databasecenter.projects.aggregateQueryStats`), `projects/{PROJECT_NUMBER}` (route of `databasecenter.projects.aggregateQueryStats`), `organizations/{ORGANIZATION_NUMBER}` (route of `databasecenter.organizations.aggregateQueryStats`) name other routes, not this method (see Notes). |

### `databasecenter.organizations.aggregateQueryStats` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent can be a project, a folder, or an organization. The search is limited to the resources within the `parent`. The allowed values are: \* projects/{PROJECT_ID} (e.g., "projects/foo-bar") \* projects/{PROJECT_NUMBER} (e.g., "projects/12345678") \* folders/{FOLDER_NUMBER} (e.g., "folders/1234567") \* organizations/{ORGANIZATION_NUMBER} (e.g., "organizations/123456"). Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `projects/{PROJECT_ID}` (route of `databasecenter.projects.aggregateQueryStats`), `projects/{PROJECT_NUMBER}` (route of `databasecenter.projects.aggregateQueryStats`), `folders/{FOLDER_NUMBER}` (route of `databasecenter.folders.aggregateQueryStats`) name other routes, not this method (see Notes). |

### `databasecenter.projects.aggregateQueryStats` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent can be a project, a folder, or an organization. The search is limited to the resources within the `parent`. The allowed values are: \* projects/{PROJECT_ID} (e.g., "projects/foo-bar") \* projects/{PROJECT_NUMBER} (e.g., "projects/12345678") \* folders/{FOLDER_NUMBER} (e.g., "folders/1234567") \* organizations/{ORGANIZATION_NUMBER} (e.g., "organizations/123456"). Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `folders/{FOLDER_NUMBER}` (route of `databasecenter.folders.aggregateQueryStats`), `organizations/{ORGANIZATION_NUMBER}` (route of `databasecenter.organizations.aggregateQueryStats`) name other routes, not this method (see Notes). |

### `databasecenter.aggregateFleet` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `baselineDate.day` | query | integer (int32) | no | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `baselineDate.month` | query | integer (int32) | no | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `baselineDate.year` | query | integer (int32) | no | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |
| `filter` | query | string | no | Optional. The expression to filter resources. Supported fields are: `full_resource_name`, `resource_type`, `container`, `product.type`, `product.engine`, `product.version`, `location`, `labels`, `issues`, fields of availability_info, data_protection_info, 'resource_name', etc. The expression is a list of zero or more restrictions combined via logical operators `AND` and `OR`. When `AND` and `OR` are both used in the expression, parentheses must be appropriately used to group the combinations. Example: `location="us-east1"` Example: `container="projects/123" OR container="projects/456"` Example: `(container="projects/123" OR container="projects/456") AND location="us-east1"` |
| `groupBy` | query | string | no | Optional. A field that statistics are grouped by. Valid values are any combination of the following: \* container \* product.type \* product.engine \* product.version \* location \* sub_resource_type \* management_type \* tag.key \* tag.value \* tag.source \* tag.inherited \* label.key \* label.value \* label.source \* has_maintenance_schedule \* has_deny_maintenance_schedules Comma separated list. |
| `orderBy` | query | string | no | Optional. Valid values to order by are: \* resource_groups_count \* resources_count \* and all fields supported by `group_by` The default order is ascending. Add "DESC" after the field name to indicate descending order. Add "ASC" after the field name to indicate ascending order. It supports ordering using multiple fields. For example: `order_by = "resource_groups_count"` sorts response in ascending order `order_by = "resource_groups_count DESC"` sorts response in descending order `order_by = "product.type, product.version DESC, location"` orders by type in ascending order, version in descending order and location in ascending order |
| `pageSize` | query | integer (int32) | no | Optional. If unspecified, at most 50 items will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `AggregateFleet` call. Provide this to retrieve the subsequent page. All other parameters should match the parameters in the call that provided the page token except for page_size which can be different. In the REST JSON response the field is `nextPageToken` (`AggregateFleetResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |
| `parent` | query | string | yes | Required. Parent can be a project, a folder, or an organization. The search is limited to the resources within the `scope`. The allowed values are: \* projects/{PROJECT_ID} (e.g., "projects/foo-bar") \* projects/{PROJECT_NUMBER} (e.g., "projects/12345678") \* folders/{FOLDER_NUMBER} (e.g., "folders/1234567") \* organizations/{ORGANIZATION_NUMBER} (e.g., "organizations/123456") |

### `databasecenter.queryProducts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. If unspecified, at most 50 products will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListLocations` call. Provide this to retrieve the subsequent page. All other parameters except page size should match the call that provided the page page token. In the REST JSON response the field is `nextPageToken` (`QueryProductsResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent can be a project, a folder, or an organization. The allowed values are: \* projects/{PROJECT_ID}/locations/{LOCATION} (e.g.,"projects/foo-bar/locations/us-central1") \* projects/{PROJECT_NUMBER}/locations/{LOCATION} (e.g.,"projects/12345678/locations/us-central1") \* folders/{FOLDER_NUMBER}/locations/{LOCATION} (e.g.,"folders/1234567/locations/us-central1") \* organizations/{ORGANIZATION_NUMBER}/locations/{LOCATION} (e.g.,"organizations/123456/locations/us-central1") \* projects/{PROJECT_ID} (e.g., "projects/foo-bar") \* projects/{PROJECT_NUMBER} (e.g., "projects/12345678") \* folders/{FOLDER_NUMBER} (e.g., "folders/1234567") \* organizations/{ORGANIZATION_NUMBER} (e.g., "organizations/123456") |

## Notes

- Generated from the Discovery document(s) v1beta of `databasecenter` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/databasecenter.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1beta (revision 20261102) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/databasecenter.v1beta.json). Resources on this page: folders, organizations, projects, v1beta.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/databasecenter/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery document (`databasecenter` v1beta, revision 20261102) also lists 1 endpoint of the form `https://databasecenter.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us`. The method URLs above use the global host `https://databasecenter.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://databasecenter.us.rep.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of `databasecenter.aggregateFleet` and `databasecenter.queryProducts` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://databasecenter.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

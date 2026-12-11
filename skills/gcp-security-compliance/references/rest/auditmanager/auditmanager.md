---
source: https://auditmanager.googleapis.com/$discovery/rest?version=v1
---

# Audit Manager API REST API (auditmanager)

## Signature / Usage

Base URL: `https://auditmanager.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `auditmanager.folders.locations.auditReports.generate`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+scope}/auditReports:generate`
- Registers audit report generation requests. This method returns the operation identifier that you can use to track the report generation progress.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateAuditReportRequest`; Response: `Operation`

### `auditmanager.folders.locations.auditReports.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets the full metadata and findings for an audit report.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AuditReport`

### `auditmanager.folders.locations.auditReports.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+parent}/auditReports`
- Lists the audit reports for the organization, folder, or project that you specify as the parent scope.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAuditReportsResponse`

### `auditmanager.folders.locations.auditSchedules.create`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+parent}/auditSchedules`
- Creates a new audit schedule in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuditSchedule`; Response: `AuditSchedule`

### `auditmanager.folders.locations.auditSchedules.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets details of a single audit schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AuditSchedule`

### `auditmanager.folders.locations.auditSchedules.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+parent}/auditSchedules`
- Lists audit schedules in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAuditSchedulesResponse`

### `auditmanager.folders.locations.auditSchedules.patch`

- Versions: v1
- `PATCH https://auditmanager.googleapis.com/v1/{+name}`
- Updates an existing audit schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuditSchedule`; Response: `AuditSchedule`

### `auditmanager.folders.locations.auditScopeReports.generate`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+scope}/auditScopeReports:generate`
- Generates an audit scope report for the given standard. The report includes the following: \* The technical attributes and constraints that Audit Manager uses to verify your compliance with a framework. \* A list of Google Cloud services and resources that are within the scope of the framework.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateAuditScopeReportRequest`; Response: `AuditScopeReport`

### `auditmanager.folders.locations.enrollResource`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+scope}:enrollResource`
- Adds your project, folder, or organization to Audit Manager. This method creates the Audit Manager service agent in your workload and grants required permissions to the service agent. If you make this request on a workload that's already enrolled, then this method overrides the existing set of destinations.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnrollResourceRequest`; Response: `Enrollment`

### `auditmanager.folders.locations.operationDetails.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets details about the long-running operation to generate audit reports.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `auditmanager.folders.locations.operationIds.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets details about the long-running operation to generate audit reports.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `auditmanager.folders.locations.resourceEnrollmentStatuses.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets a resource and its enrollment status.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ResourceEnrollmentStatus`

### `auditmanager.folders.locations.resourceEnrollmentStatuses.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+parent}/resourceEnrollmentStatuses`
- Lists all the folders and projects in an organization or folder, along with their enrollments.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListResourceEnrollmentStatusesResponse`

### `auditmanager.folders.locations.standards.controls.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+parent}/controls`
- Lists the controls that you must implement to become compliant to a regulatory standard.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListControlsResponse`

### `auditmanager.organizations.locations.auditReports.generate`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+scope}/auditReports:generate`
- Registers audit report generation requests. This method returns the operation identifier that you can use to track the report generation progress.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateAuditReportRequest`; Response: `Operation`

### `auditmanager.organizations.locations.auditReports.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets the full metadata and findings for an audit report.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AuditReport`

### `auditmanager.organizations.locations.auditReports.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+parent}/auditReports`
- Lists the audit reports for the organization, folder, or project that you specify as the parent scope.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAuditReportsResponse`

### `auditmanager.organizations.locations.auditSchedules.create`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+parent}/auditSchedules`
- Creates a new audit schedule in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuditSchedule`; Response: `AuditSchedule`

### `auditmanager.organizations.locations.auditSchedules.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets details of a single audit schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AuditSchedule`

### `auditmanager.organizations.locations.auditSchedules.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+parent}/auditSchedules`
- Lists audit schedules in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAuditSchedulesResponse`

### `auditmanager.organizations.locations.auditSchedules.patch`

- Versions: v1
- `PATCH https://auditmanager.googleapis.com/v1/{+name}`
- Updates an existing audit schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuditSchedule`; Response: `AuditSchedule`

### `auditmanager.organizations.locations.auditScopeReports.generate`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+scope}/auditScopeReports:generate`
- Generates an audit scope report for the given standard. The report includes the following: \* The technical attributes and constraints that Audit Manager uses to verify your compliance with a framework. \* A list of Google Cloud services and resources that are within the scope of the framework.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateAuditScopeReportRequest`; Response: `AuditScopeReport`

### `auditmanager.organizations.locations.enrollResource`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+scope}:enrollResource`
- Adds your project, folder, or organization to Audit Manager. This method creates the Audit Manager service agent in your workload and grants required permissions to the service agent. If you make this request on a workload that's already enrolled, then this method overrides the existing set of destinations.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnrollResourceRequest`; Response: `Enrollment`

### `auditmanager.organizations.locations.operationDetails.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets details about the long-running operation to generate audit reports.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `auditmanager.organizations.locations.operationIds.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets details about the long-running operation to generate audit reports.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `auditmanager.organizations.locations.operations.cancel`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `auditmanager.organizations.locations.operations.delete`

- Versions: v1
- `DELETE https://auditmanager.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `auditmanager.organizations.locations.operations.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `auditmanager.organizations.locations.operations.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `auditmanager.organizations.locations.resourceEnrollmentStatuses.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets a resource and its enrollment status.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ResourceEnrollmentStatus`

### `auditmanager.organizations.locations.resourceEnrollmentStatuses.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+parent}/resourceEnrollmentStatuses`
- Lists all the folders and projects in an organization or folder, along with their enrollments.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListResourceEnrollmentStatusesResponse`

### `auditmanager.organizations.locations.standards.controls.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+parent}/controls`
- Lists the controls that you must implement to become compliant to a regulatory standard.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListControlsResponse`

### `auditmanager.projects.locations.auditReports.generate`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+scope}/auditReports:generate`
- Registers audit report generation requests. This method returns the operation identifier that you can use to track the report generation progress.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateAuditReportRequest`; Response: `Operation`

### `auditmanager.projects.locations.auditReports.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets the full metadata and findings for an audit report.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AuditReport`

### `auditmanager.projects.locations.auditReports.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+parent}/auditReports`
- Lists the audit reports for the organization, folder, or project that you specify as the parent scope.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAuditReportsResponse`

### `auditmanager.projects.locations.auditSchedules.create`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+parent}/auditSchedules`
- Creates a new audit schedule in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuditSchedule`; Response: `AuditSchedule`

### `auditmanager.projects.locations.auditSchedules.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets details of a single audit schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AuditSchedule`

### `auditmanager.projects.locations.auditSchedules.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+parent}/auditSchedules`
- Lists audit schedules in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAuditSchedulesResponse`

### `auditmanager.projects.locations.auditSchedules.patch`

- Versions: v1
- `PATCH https://auditmanager.googleapis.com/v1/{+name}`
- Updates an existing audit schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuditSchedule`; Response: `AuditSchedule`

### `auditmanager.projects.locations.auditScopeReports.generate`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+scope}/auditScopeReports:generate`
- Generates an audit scope report for the given standard. The report includes the following: \* The technical attributes and constraints that Audit Manager uses to verify your compliance with a framework. \* A list of Google Cloud services and resources that are within the scope of the framework.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateAuditScopeReportRequest`; Response: `AuditScopeReport`

### `auditmanager.projects.locations.enrollResource`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+scope}:enrollResource`
- Adds your project, folder, or organization to Audit Manager. This method creates the Audit Manager service agent in your workload and grants required permissions to the service agent. If you make this request on a workload that's already enrolled, then this method overrides the existing set of destinations.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnrollResourceRequest`; Response: `Enrollment`

### `auditmanager.projects.locations.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `auditmanager.projects.locations.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `auditmanager.projects.locations.operationDetails.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets details about the long-running operation to generate audit reports.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `auditmanager.projects.locations.operationIds.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets details about the long-running operation to generate audit reports.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `auditmanager.projects.locations.operations.cancel`

- Versions: v1
- `POST https://auditmanager.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `auditmanager.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://auditmanager.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `auditmanager.projects.locations.operations.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `auditmanager.projects.locations.operations.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `auditmanager.projects.locations.resourceEnrollmentStatuses.get`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+name}`
- Gets a resource and its enrollment status.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ResourceEnrollmentStatus`

### `auditmanager.projects.locations.standards.controls.list`

- Versions: v1
- `GET https://auditmanager.googleapis.com/v1/{+parent}/controls`
- Lists the controls that you must implement to become compliant to a regulatory standard.
- Scopes: `https://www.googleapis.com/auth/cloud-auditmanager`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListControlsResponse`

### Example request

Generated from the Discovery entry of `auditmanager.folders.locations.auditReports.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/folders/FOLDER/locations/LOCATION/auditReports/AUDIT_REPORT HTTP/1.1
Host: auditmanager.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `auditmanager.folders.locations.auditReports.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `scope` | path | string | yes | Required. Organization, folder, or project that the audit applies to, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.auditReports.generate`), `organizations/{organization}/locations/{location}` (route of `auditmanager.organizations.locations.auditReports.generate`) name other routes, not this method (see Notes). |

### `auditmanager.folders.locations.auditReports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the audit report, in one of the following formats: \* `projects/{project}/locations/{location}/auditReports/{audit_report}` \* `folders/{folder}/locations/{location}/auditReports/{audit_report}` \* `organizations/{organization}/locations/{location}/auditReports/{audit_report}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/auditReports/{auditReportsId}`. In the text, `projects/{project}/locations/{location}/auditReports/{audit_report}` (route of `auditmanager.projects.locations.auditReports.get`), `organizations/{organization}/locations/{location}/auditReports/{audit_report}` (route of `auditmanager.organizations.locations.auditReports.get`) name other routes, not this method (see Notes). |

### `auditmanager.folders.locations.auditReports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent organization, folder, or project to list reports for, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.auditReports.list`), `organizations/{organization}/locations/{location}` (route of `auditmanager.organizations.locations.auditReports.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return in a single page. The service might return fewer items than this value. If unspecified, the service picks an appropriate default. The maximum value is 100; values above 100 are reduced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call, to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListAuditReportsResponse`); pass its value as `pageToken`. |

### `auditmanager.folders.locations.auditSchedules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project or folder that this audit schedule is for, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.auditSchedules.create`) names another route, not this method (see Notes). |
| `auditScheduleId` | query | string | yes | Required. ID to use for the audit schedule, which becomes the final component of the audit schedule's resource name. |
| `validateOnly` | query | boolean | no | Optional. If `true`, only validates the request and does not create the audit schedule. This executes standard request validation (such as schema, framework existence, scope, and IAM checks) and skips the apply phase. Use this field for the following purposes: \* \*\*Infrastructure as Code (IaC)\*\*: Allow tools like Terraform to run dry-run mutations (e.g., `terraform plan`) without creating real resources or incurring costs. \* \*\*User Interface Validation\*\*: Enable real-time form and permission validation in custom UIs before submitting requests. \* \*\*CI/CD & Automation\*\*: Test your scripts, permissions, and parameters safely without consuming resource quotas. |

### `auditmanager.folders.locations.auditSchedules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the audit schedule to retrieve, in one of the following formats: \* `projects/{project}/locations/{location}/auditSchedules/{audit_schedule}` \* `folders/{folder}/locations/{location}/auditSchedules/{audit_schedule}` \* `organizations/{organization}/locations/{location}/auditSchedules/{audit_schedule}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/auditSchedules/{auditSchedulesId}`. In the text, `projects/{project}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.projects.locations.auditSchedules.get`), `organizations/{organization}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.organizations.locations.auditSchedules.get`) name other routes, not this method (see Notes). |

### `auditmanager.folders.locations.auditSchedules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent for the audit schedule, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.auditSchedules.list`), `organizations/{organization}/locations/{location}` (route of `auditmanager.organizations.locations.auditSchedules.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return in a single page. The service might return fewer items than this value. If unspecified, the service picks an appropriate default. The maximum value is 100; values above 100 are reduced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call, to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListAuditSchedulesResponse`); pass its value as `pageToken`. |

### `auditmanager.folders.locations.auditSchedules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Unique identifier for the audit schedule. Format: projects/{project}/locations/{location}/auditSchedules/{audit_schedule} folders/{folder}/locations/{location}/auditSchedules/{audit_schedule} organizations/{organization}/locations/{location}/auditSchedules/{audit_schedule} Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/auditSchedules/{auditSchedulesId}`. In the text, `projects/{project}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.projects.locations.auditSchedules.patch`), `organizations/{organization}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.organizations.locations.auditSchedules.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. List of fields to update. |
| `validateOnly` | query | boolean | no | Optional. If `true`, only validates the request and does not update the audit schedule. This executes standard request validation (such as schema, framework existence, scope, and IAM checks) and skips the apply phase. Use this field for the following purposes: \* \*\*Infrastructure as Code (IaC)\*\*: Allow tools like Terraform to run dry-run mutations (e.g., `terraform plan`) without creating real resources or incurring costs. \* \*\*User Interface Validation\*\*: Enable real-time form and permission validation in custom UIs before submitting requests. \* \*\*CI/CD & Automation\*\*: Test your scripts, permissions, and parameters safely without consuming resource quotas. |

### `auditmanager.folders.locations.auditScopeReports.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `scope` | path | string | yes | Required. Project or folder that the audit scope report is generated for, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.auditScopeReports.generate`), `organizations/{organization}/locations/{location}` (route of `auditmanager.organizations.locations.auditScopeReports.generate`) name other routes, not this method (see Notes). |

### `auditmanager.folders.locations.enrollResource` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `scope` | path | string | yes | Required. Organization, folder, or project to enroll in Audit Manager, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.enrollResource`), `organizations/{organization}/locations/{location}` (route of `auditmanager.organizations.locations.enrollResource`) name other routes, not this method (see Notes). |

### `auditmanager.folders.locations.operationDetails.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/operationDetails/{operationDetailsId}`. |

### `auditmanager.folders.locations.operationIds.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/operationIds/{operationIdsId}`. |

### `auditmanager.folders.locations.resourceEnrollmentStatuses.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource enrollment status, in one of the following formats: \* `folders/{folder}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` \* `projects/{project}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` \* `organizations/{organization}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/resourceEnrollmentStatuses/{resourceEnrollmentStatusesId}`. In the text, `projects/{project}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` (route of `auditmanager.projects.locations.resourceEnrollmentStatuses.get`), `organizations/{organization}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` (route of `auditmanager.organizations.locations.resourceEnrollmentStatuses.get`) name other routes, not this method (see Notes). |

### `auditmanager.folders.locations.resourceEnrollmentStatuses.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent organization or folder to list enrollment statuses for, in one of the following formats: \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. In the text, `organizations/{organization}/locations/{location}` (route of `auditmanager.organizations.locations.resourceEnrollmentStatuses.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return in a single page. The service might return fewer items than this value. If unspecified, the service picks an appropriate default. The maximum value is 100; values above 100 are reduced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call, to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListResourceEnrollmentStatusesResponse`); pass its value as `pageToken`. |

### `auditmanager.folders.locations.standards.controls.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Standard to list controls for, in one of the following formats: \* `projects/{project}/locations/{location}/standards/{standard}` \* `folders/{folder}/locations/{location}/standards/{standard}` \* `organizations/{organization}/locations/{location}/standards/{standard}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/standards/{standardsId}`. In the text, `projects/{project}/locations/{location}/standards/{standard}` (route of `auditmanager.projects.locations.standards.controls.list`), `organizations/{organization}/locations/{location}/standards/{standard}` (route of `auditmanager.organizations.locations.standards.controls.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return in a single page. The service might return fewer items than this value. If unspecified, the service picks an appropriate default. The maximum value is 100; values above 100 are reduced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call, to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListControlsResponse`); pass its value as `pageToken`. |

### `auditmanager.organizations.locations.auditReports.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `scope` | path | string | yes | Required. Organization, folder, or project that the audit applies to, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.auditReports.generate`), `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.auditReports.generate`) name other routes, not this method (see Notes). |

### `auditmanager.organizations.locations.auditReports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the audit report, in one of the following formats: \* `projects/{project}/locations/{location}/auditReports/{audit_report}` \* `folders/{folder}/locations/{location}/auditReports/{audit_report}` \* `organizations/{organization}/locations/{location}/auditReports/{audit_report}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/auditReports/{auditReportsId}`. In the text, `projects/{project}/locations/{location}/auditReports/{audit_report}` (route of `auditmanager.projects.locations.auditReports.get`), `folders/{folder}/locations/{location}/auditReports/{audit_report}` (route of `auditmanager.folders.locations.auditReports.get`) name other routes, not this method (see Notes). |

### `auditmanager.organizations.locations.auditReports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent organization, folder, or project to list reports for, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.auditReports.list`), `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.auditReports.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return in a single page. The service might return fewer items than this value. If unspecified, the service picks an appropriate default. The maximum value is 100; values above 100 are reduced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call, to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListAuditReportsResponse`); pass its value as `pageToken`. |

### `auditmanager.organizations.locations.auditSchedules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. The Discovery description reads "Project or folder that this audit schedule is for, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}`"; in it, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.auditSchedules.create`), `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.auditSchedules.create`) name other routes, not this method (see Notes). |
| `auditScheduleId` | query | string | yes | Required. ID to use for the audit schedule, which becomes the final component of the audit schedule's resource name. |
| `validateOnly` | query | boolean | no | Optional. If `true`, only validates the request and does not create the audit schedule. This executes standard request validation (such as schema, framework existence, scope, and IAM checks) and skips the apply phase. Use this field for the following purposes: \* \*\*Infrastructure as Code (IaC)\*\*: Allow tools like Terraform to run dry-run mutations (e.g., `terraform plan`) without creating real resources or incurring costs. \* \*\*User Interface Validation\*\*: Enable real-time form and permission validation in custom UIs before submitting requests. \* \*\*CI/CD & Automation\*\*: Test your scripts, permissions, and parameters safely without consuming resource quotas. |

### `auditmanager.organizations.locations.auditSchedules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the audit schedule to retrieve, in one of the following formats: \* `projects/{project}/locations/{location}/auditSchedules/{audit_schedule}` \* `folders/{folder}/locations/{location}/auditSchedules/{audit_schedule}` \* `organizations/{organization}/locations/{location}/auditSchedules/{audit_schedule}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/auditSchedules/{auditSchedulesId}`. In the text, `projects/{project}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.projects.locations.auditSchedules.get`), `folders/{folder}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.folders.locations.auditSchedules.get`) name other routes, not this method (see Notes). |

### `auditmanager.organizations.locations.auditSchedules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent for the audit schedule, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.auditSchedules.list`), `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.auditSchedules.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return in a single page. The service might return fewer items than this value. If unspecified, the service picks an appropriate default. The maximum value is 100; values above 100 are reduced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call, to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListAuditSchedulesResponse`); pass its value as `pageToken`. |

### `auditmanager.organizations.locations.auditSchedules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Unique identifier for the audit schedule. Format: projects/{project}/locations/{location}/auditSchedules/{audit_schedule} folders/{folder}/locations/{location}/auditSchedules/{audit_schedule} organizations/{organization}/locations/{location}/auditSchedules/{audit_schedule} Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/auditSchedules/{auditSchedulesId}`. In the text, `projects/{project}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.projects.locations.auditSchedules.patch`), `folders/{folder}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.folders.locations.auditSchedules.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. List of fields to update. |
| `validateOnly` | query | boolean | no | Optional. If `true`, only validates the request and does not update the audit schedule. This executes standard request validation (such as schema, framework existence, scope, and IAM checks) and skips the apply phase. Use this field for the following purposes: \* \*\*Infrastructure as Code (IaC)\*\*: Allow tools like Terraform to run dry-run mutations (e.g., `terraform plan`) without creating real resources or incurring costs. \* \*\*User Interface Validation\*\*: Enable real-time form and permission validation in custom UIs before submitting requests. \* \*\*CI/CD & Automation\*\*: Test your scripts, permissions, and parameters safely without consuming resource quotas. |

### `auditmanager.organizations.locations.auditScopeReports.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `scope` | path | string | yes | Required. Project or folder that the audit scope report is generated for, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.auditScopeReports.generate`), `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.auditScopeReports.generate`) name other routes, not this method (see Notes). |

### `auditmanager.organizations.locations.enrollResource` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `scope` | path | string | yes | Required. Organization, folder, or project to enroll in Audit Manager, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `auditmanager.projects.locations.enrollResource`), `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.enrollResource`) name other routes, not this method (see Notes). |

### `auditmanager.organizations.locations.operationDetails.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operationDetails/{operationDetailsId}`. |

### `auditmanager.organizations.locations.operationIds.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operationIds/{operationIdsId}`. |

### `auditmanager.organizations.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `auditmanager.organizations.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `auditmanager.organizations.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `auditmanager.organizations.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `auditmanager.organizations.locations.resourceEnrollmentStatuses.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource enrollment status, in one of the following formats: \* `folders/{folder}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` \* `projects/{project}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` \* `organizations/{organization}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/resourceEnrollmentStatuses/{resourceEnrollmentStatusesId}`. In the text, `folders/{folder}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` (route of `auditmanager.folders.locations.resourceEnrollmentStatuses.get`), `projects/{project}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` (route of `auditmanager.projects.locations.resourceEnrollmentStatuses.get`) name other routes, not this method (see Notes). |

### `auditmanager.organizations.locations.resourceEnrollmentStatuses.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent organization or folder to list enrollment statuses for, in one of the following formats: \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.resourceEnrollmentStatuses.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return in a single page. The service might return fewer items than this value. If unspecified, the service picks an appropriate default. The maximum value is 100; values above 100 are reduced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call, to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListResourceEnrollmentStatusesResponse`); pass its value as `pageToken`. |

### `auditmanager.organizations.locations.standards.controls.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Standard to list controls for, in one of the following formats: \* `projects/{project}/locations/{location}/standards/{standard}` \* `folders/{folder}/locations/{location}/standards/{standard}` \* `organizations/{organization}/locations/{location}/standards/{standard}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/standards/{standardsId}`. In the text, `projects/{project}/locations/{location}/standards/{standard}` (route of `auditmanager.projects.locations.standards.controls.list`), `folders/{folder}/locations/{location}/standards/{standard}` (route of `auditmanager.folders.locations.standards.controls.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return in a single page. The service might return fewer items than this value. If unspecified, the service picks an appropriate default. The maximum value is 100; values above 100 are reduced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call, to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListControlsResponse`); pass its value as `pageToken`. |

### `auditmanager.projects.locations.auditReports.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `scope` | path | string | yes | Required. Organization, folder, or project that the audit applies to, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.auditReports.generate`), `organizations/{organization}/locations/{location}` (route of `auditmanager.organizations.locations.auditReports.generate`) name other routes, not this method (see Notes). |

### `auditmanager.projects.locations.auditReports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the audit report, in one of the following formats: \* `projects/{project}/locations/{location}/auditReports/{audit_report}` \* `folders/{folder}/locations/{location}/auditReports/{audit_report}` \* `organizations/{organization}/locations/{location}/auditReports/{audit_report}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/auditReports/{auditReportsId}`. In the text, `folders/{folder}/locations/{location}/auditReports/{audit_report}` (route of `auditmanager.folders.locations.auditReports.get`), `organizations/{organization}/locations/{location}/auditReports/{audit_report}` (route of `auditmanager.organizations.locations.auditReports.get`) name other routes, not this method (see Notes). |

### `auditmanager.projects.locations.auditReports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent organization, folder, or project to list reports for, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.auditReports.list`), `organizations/{organization}/locations/{location}` (route of `auditmanager.organizations.locations.auditReports.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return in a single page. The service might return fewer items than this value. If unspecified, the service picks an appropriate default. The maximum value is 100; values above 100 are reduced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call, to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListAuditReportsResponse`); pass its value as `pageToken`. |

### `auditmanager.projects.locations.auditSchedules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project or folder that this audit schedule is for, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.auditSchedules.create`) names another route, not this method (see Notes). |
| `auditScheduleId` | query | string | yes | Required. ID to use for the audit schedule, which becomes the final component of the audit schedule's resource name. |
| `validateOnly` | query | boolean | no | Optional. If `true`, only validates the request and does not create the audit schedule. This executes standard request validation (such as schema, framework existence, scope, and IAM checks) and skips the apply phase. Use this field for the following purposes: \* \*\*Infrastructure as Code (IaC)\*\*: Allow tools like Terraform to run dry-run mutations (e.g., `terraform plan`) without creating real resources or incurring costs. \* \*\*User Interface Validation\*\*: Enable real-time form and permission validation in custom UIs before submitting requests. \* \*\*CI/CD & Automation\*\*: Test your scripts, permissions, and parameters safely without consuming resource quotas. |

### `auditmanager.projects.locations.auditSchedules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the audit schedule to retrieve, in one of the following formats: \* `projects/{project}/locations/{location}/auditSchedules/{audit_schedule}` \* `folders/{folder}/locations/{location}/auditSchedules/{audit_schedule}` \* `organizations/{organization}/locations/{location}/auditSchedules/{audit_schedule}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/auditSchedules/{auditSchedulesId}`. In the text, `folders/{folder}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.folders.locations.auditSchedules.get`), `organizations/{organization}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.organizations.locations.auditSchedules.get`) name other routes, not this method (see Notes). |

### `auditmanager.projects.locations.auditSchedules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent for the audit schedule, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.auditSchedules.list`), `organizations/{organization}/locations/{location}` (route of `auditmanager.organizations.locations.auditSchedules.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return in a single page. The service might return fewer items than this value. If unspecified, the service picks an appropriate default. The maximum value is 100; values above 100 are reduced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call, to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListAuditSchedulesResponse`); pass its value as `pageToken`. |

### `auditmanager.projects.locations.auditSchedules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Unique identifier for the audit schedule. Format: projects/{project}/locations/{location}/auditSchedules/{audit_schedule} folders/{folder}/locations/{location}/auditSchedules/{audit_schedule} organizations/{organization}/locations/{location}/auditSchedules/{audit_schedule} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/auditSchedules/{auditSchedulesId}`. In the text, `folders/{folder}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.folders.locations.auditSchedules.patch`), `organizations/{organization}/locations/{location}/auditSchedules/{audit_schedule}` (route of `auditmanager.organizations.locations.auditSchedules.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. List of fields to update. |
| `validateOnly` | query | boolean | no | Optional. If `true`, only validates the request and does not update the audit schedule. This executes standard request validation (such as schema, framework existence, scope, and IAM checks) and skips the apply phase. Use this field for the following purposes: \* \*\*Infrastructure as Code (IaC)\*\*: Allow tools like Terraform to run dry-run mutations (e.g., `terraform plan`) without creating real resources or incurring costs. \* \*\*User Interface Validation\*\*: Enable real-time form and permission validation in custom UIs before submitting requests. \* \*\*CI/CD & Automation\*\*: Test your scripts, permissions, and parameters safely without consuming resource quotas. |

### `auditmanager.projects.locations.auditScopeReports.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `scope` | path | string | yes | Required. Project or folder that the audit scope report is generated for, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.auditScopeReports.generate`), `organizations/{organization}/locations/{location}` (route of `auditmanager.organizations.locations.auditScopeReports.generate`) name other routes, not this method (see Notes). |

### `auditmanager.projects.locations.enrollResource` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `scope` | path | string | yes | Required. Organization, folder, or project to enroll in Audit Manager, in one of the following formats: \* `projects/{project}/locations/{location}` \* `folders/{folder}/locations/{location}` \* `organizations/{organization}/locations/{location}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `folders/{folder}/locations/{location}` (route of `auditmanager.folders.locations.enrollResource`), `organizations/{organization}/locations/{location}` (route of `auditmanager.organizations.locations.enrollResource`) name other routes, not this method (see Notes). |

### `auditmanager.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `auditmanager.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `auditmanager.projects.locations.operationDetails.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operationDetails/{operationDetailsId}`. |

### `auditmanager.projects.locations.operationIds.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operationIds/{operationIdsId}`. |

### `auditmanager.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `auditmanager.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `auditmanager.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `auditmanager.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `auditmanager.projects.locations.resourceEnrollmentStatuses.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource enrollment status, in one of the following formats: \* `folders/{folder}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` \* `projects/{project}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` \* `organizations/{organization}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/resourceEnrollmentStatuses/{resourceEnrollmentStatusesId}`. In the text, `folders/{folder}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` (route of `auditmanager.folders.locations.resourceEnrollmentStatuses.get`), `organizations/{organization}/locations/{location}/resourceEnrollmentStatuses/{resource_enrollment_status}` (route of `auditmanager.organizations.locations.resourceEnrollmentStatuses.get`) name other routes, not this method (see Notes). |

### `auditmanager.projects.locations.standards.controls.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Standard to list controls for, in one of the following formats: \* `projects/{project}/locations/{location}/standards/{standard}` \* `folders/{folder}/locations/{location}/standards/{standard}` \* `organizations/{organization}/locations/{location}/standards/{standard}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/standards/{standardsId}`. In the text, `folders/{folder}/locations/{location}/standards/{standard}` (route of `auditmanager.folders.locations.standards.controls.list`), `organizations/{organization}/locations/{location}/standards/{standard}` (route of `auditmanager.organizations.locations.standards.controls.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return in a single page. The service might return fewer items than this value. If unspecified, the service picks an appropriate default. The maximum value is 100; values above 100 are reduced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call, to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListControlsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1 of `auditmanager` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/auditmanager.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261028) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/auditmanager.v1.json). Resources on this page: folders, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/auditmanager/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery document (`auditmanager` v1, revision 20261028) also lists 4 endpoints of the form `https://auditmanager.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `asia-south1`, `europe-west1`, `me-central2`, `us-central1`. The method URLs above use the global host `https://auditmanager.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://auditmanager.us-central1.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://auditmanager.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

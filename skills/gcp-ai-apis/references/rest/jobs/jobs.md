---
source:
  - https://jobs.googleapis.com/$discovery/rest?version=v4
  - https://jobs.googleapis.com/$discovery/rest?version=v3
  - https://jobs.googleapis.com/$discovery/rest?version=v3p1beta1
---

# Cloud Talent Solution API REST API (jobs)

## Signature / Usage

Base URL: `https://jobs.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v4). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `jobs.projects.clientEvents.create`

- Versions: v3, v3p1beta1
- `POST https://jobs.googleapis.com/v3/{+parent}/clientEvents`
- Report events issued when end user interacts with customer's application that uses Cloud Talent Solution. You may inspect the created events in self service tools (https://console.cloud.google.com/talent-solution/overview). Learn more (https://cloud.google.com/talent-solution/docs/management-tools) about self service tools.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `CreateClientEventRequest`; Response: [`ClientEvent` (v3, v3p1beta1)](../../rest-schemas/jobs/jobs.md#clientevent-v3)

### `jobs.projects.companies.create`

- Versions: v3, v3p1beta1
- `POST https://jobs.googleapis.com/v3/{+parent}/companies`
- Creates a new company entity.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `CreateCompanyRequest`; Response: `Company`

### `jobs.projects.companies.delete`

- Versions: v3, v3p1beta1
- `DELETE https://jobs.googleapis.com/v3/{+name}`
- Deletes specified company. Prerequisite: The company has no jobs associated with it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `Empty`

### `jobs.projects.companies.get`

- Versions: v3, v3p1beta1
- `GET https://jobs.googleapis.com/v3/{+name}`
- Retrieves specified company.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `Company`

### `jobs.projects.companies.list`

- Versions: v3, v3p1beta1
- `GET https://jobs.googleapis.com/v3/{+parent}/companies`
- Lists all companies associated with the service account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `ListCompaniesResponse`

### `jobs.projects.companies.patch`

- Versions: v3, v3p1beta1
- `PATCH https://jobs.googleapis.com/v3/{+name}`
- Updates specified company. Company names can't be updated. To update a company name, delete the company and all jobs associated with it, and only then re-create them.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `UpdateCompanyRequest`; Response: `Company`

### `jobs.projects.complete`

- Versions: v3, v3p1beta1
- `GET https://jobs.googleapis.com/v3/{+name}:complete`
- Completes the specified prefix with keyword suggestions. Intended for use by a job search auto-complete search box.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `CompleteQueryResponse`

### `jobs.projects.jobs.batchDelete`

- Versions: v3, v3p1beta1
- `POST https://jobs.googleapis.com/v3/{+parent}/jobs:batchDelete`
- Deletes a list of Jobs by filter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: [`BatchDeleteJobsRequest` (v3, v3p1beta1)](../../rest-schemas/jobs/jobs.md#batchdeletejobsrequest-v3); Response: `Empty`

### `jobs.projects.jobs.create`

- Versions: v3, v3p1beta1
- `POST https://jobs.googleapis.com/v3/{+parent}/jobs`
- Creates a new job. Typically, the job becomes searchable within 10 seconds, but it may take up to 5 minutes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `CreateJobRequest`; Response: [`Job` (v3, v3p1beta1)](../../rest-schemas/jobs/jobs.md#job-v3)

### `jobs.projects.jobs.delete`

- Versions: v3, v3p1beta1
- `DELETE https://jobs.googleapis.com/v3/{+name}`
- Deletes the specified job. Typically, the job becomes unsearchable within 10 seconds, but it may take up to 5 minutes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `Empty`

### `jobs.projects.jobs.get`

- Versions: v3, v3p1beta1
- `GET https://jobs.googleapis.com/v3/{+name}`
- Retrieves the specified job, whose status is OPEN or recently EXPIRED within the last 90 days.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: [`Job` (v3, v3p1beta1)](../../rest-schemas/jobs/jobs.md#job-v3)

### `jobs.projects.jobs.list`

- Versions: v3, v3p1beta1
- `GET https://jobs.googleapis.com/v3/{+parent}/jobs`
- Lists jobs by filter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `ListJobsResponse`

### `jobs.projects.jobs.patch`

- Versions: v3, v3p1beta1
- `PATCH https://jobs.googleapis.com/v3/{+name}`
- Updates specified job. Typically, updated contents become visible in search results within 10 seconds, but it may take up to 5 minutes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `UpdateJobRequest`; Response: [`Job` (v3, v3p1beta1)](../../rest-schemas/jobs/jobs.md#job-v3)

### `jobs.projects.jobs.search`

- Versions: v3, v3p1beta1
- `POST https://jobs.googleapis.com/v3/{+parent}/jobs:search`
- Searches for jobs using the provided SearchJobsRequest. This call constrains the visibility of jobs present in the database, and only returns jobs that the caller has permission to search against.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: [`SearchJobsRequest` (v3)](../../rest-schemas/jobs/jobs.md#searchjobsrequest-v3), [`SearchJobsRequest` (v3p1beta1)](../../rest-schemas/jobs/jobs.md#searchjobsrequest-v3p1beta1); Response: [`SearchJobsResponse` (v3)](../../rest-schemas/jobs/jobs.md#searchjobsresponse-v3), [`SearchJobsResponse` (v3p1beta1)](../../rest-schemas/jobs/jobs.md#searchjobsresponse-v3p1beta1)
- Request body fields that not every version has (Discovery documents): `customRankingInfo`, `histogramQueries` (v3p1beta1 only). Send only the fields of the version you call.

### `jobs.projects.jobs.searchForAlert`

- Versions: v3, v3p1beta1
- `POST https://jobs.googleapis.com/v3/{+parent}/jobs:searchForAlert`
- Searches for jobs using the provided SearchJobsRequest. This API call is intended for the use case of targeting passive job seekers (for example, job seekers who have signed up to receive email alerts about potential job opportunities), and has different algorithmic adjustments that are targeted to passive job seekers. This call constrains the visibility of jobs present in the database, and only returns jobs the caller has permission to search against.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: [`SearchJobsRequest` (v3)](../../rest-schemas/jobs/jobs.md#searchjobsrequest-v3), [`SearchJobsRequest` (v3p1beta1)](../../rest-schemas/jobs/jobs.md#searchjobsrequest-v3p1beta1); Response: [`SearchJobsResponse` (v3)](../../rest-schemas/jobs/jobs.md#searchjobsresponse-v3), [`SearchJobsResponse` (v3p1beta1)](../../rest-schemas/jobs/jobs.md#searchjobsresponse-v3p1beta1)
- Request body fields that not every version has (Discovery documents): `customRankingInfo`, `histogramQueries` (v3p1beta1 only). Send only the fields of the version you call.

### `jobs.projects.operations.get`

- Versions: v4, v3p1beta1
- `GET https://jobs.googleapis.com/v4/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `Operation`

### `jobs.projects.tenants.clientEvents.create`

- Versions: v4
- `POST https://jobs.googleapis.com/v4/{+parent}/clientEvents`
- Report events issued when end user interacts with customer's application that uses Cloud Talent Solution. You may inspect the created events in self service tools (https://console.cloud.google.com/talent-solution/overview). Learn more (https://cloud.google.com/talent-solution/docs/management-tools) about self service tools.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `ClientEvent`; Response: `ClientEvent`

### `jobs.projects.tenants.companies.create`

- Versions: v4
- `POST https://jobs.googleapis.com/v4/{+parent}/companies`
- Creates a new company entity.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `Company`; Response: `Company`

### `jobs.projects.tenants.companies.delete`

- Versions: v4
- `DELETE https://jobs.googleapis.com/v4/{+name}`
- Deletes specified company. Prerequisite: The company has no jobs associated with it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `Empty`

### `jobs.projects.tenants.companies.get`

- Versions: v4
- `GET https://jobs.googleapis.com/v4/{+name}`
- Retrieves specified company.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `Company`

### `jobs.projects.tenants.companies.list`

- Versions: v4
- `GET https://jobs.googleapis.com/v4/{+parent}/companies`
- Lists all companies associated with the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `ListCompaniesResponse`

### `jobs.projects.tenants.companies.patch`

- Versions: v4
- `PATCH https://jobs.googleapis.com/v4/{+name}`
- Updates specified company.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `Company`; Response: `Company`

### `jobs.projects.tenants.completeQuery`

- Versions: v4
- `GET https://jobs.googleapis.com/v4/{+tenant}:completeQuery`
- Completes the specified prefix with keyword suggestions. Intended for use by a job search auto-complete search box.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `CompleteQueryResponse`

### `jobs.projects.tenants.create`

- Versions: v4
- `POST https://jobs.googleapis.com/v4/{+parent}/tenants`
- Creates a new tenant entity.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `Tenant`; Response: `Tenant`

### `jobs.projects.tenants.delete`

- Versions: v4
- `DELETE https://jobs.googleapis.com/v4/{+name}`
- Deletes specified tenant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `Empty`

### `jobs.projects.tenants.get`

- Versions: v4
- `GET https://jobs.googleapis.com/v4/{+name}`
- Retrieves specified tenant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `Tenant`

### `jobs.projects.tenants.jobs.batchCreate`

- Versions: v4
- `POST https://jobs.googleapis.com/v4/{+parent}/jobs:batchCreate`
- Begins executing a batch create jobs operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `BatchCreateJobsRequest`; Response: `Operation`

### `jobs.projects.tenants.jobs.batchDelete`

- Versions: v4
- `POST https://jobs.googleapis.com/v4/{+parent}/jobs:batchDelete`
- Begins executing a batch delete jobs operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `BatchDeleteJobsRequest`; Response: `Operation`

### `jobs.projects.tenants.jobs.batchUpdate`

- Versions: v4
- `POST https://jobs.googleapis.com/v4/{+parent}/jobs:batchUpdate`
- Begins executing a batch update jobs operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `BatchUpdateJobsRequest`; Response: `Operation`

### `jobs.projects.tenants.jobs.create`

- Versions: v4
- `POST https://jobs.googleapis.com/v4/{+parent}/jobs`
- Creates a new job. Typically, the job becomes searchable within 10 seconds, but it may take up to 5 minutes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `Job`; Response: `Job`

### `jobs.projects.tenants.jobs.delete`

- Versions: v4
- `DELETE https://jobs.googleapis.com/v4/{+name}`
- Deletes the specified job. Typically, the job becomes unsearchable within 10 seconds, but it may take up to 5 minutes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `Empty`

### `jobs.projects.tenants.jobs.get`

- Versions: v4
- `GET https://jobs.googleapis.com/v4/{+name}`
- Retrieves the specified job, whose status is OPEN or recently EXPIRED within the last 90 days.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `Job`

### `jobs.projects.tenants.jobs.list`

- Versions: v4
- `GET https://jobs.googleapis.com/v4/{+parent}/jobs`
- Lists jobs by filter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `ListJobsResponse`

### `jobs.projects.tenants.jobs.patch`

- Versions: v4
- `PATCH https://jobs.googleapis.com/v4/{+name}`
- Updates specified job. Typically, updated contents become visible in search results within 10 seconds, but it may take up to 5 minutes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `Job`; Response: `Job`

### `jobs.projects.tenants.jobs.search`

- Versions: v4
- `POST https://jobs.googleapis.com/v4/{+parent}/jobs:search`
- Searches for jobs using the provided SearchJobsRequest. This call constrains the visibility of jobs present in the database, and only returns jobs that the caller has permission to search against.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `SearchJobsRequest`; Response: `SearchJobsResponse`

### `jobs.projects.tenants.jobs.searchForAlert`

- Versions: v4
- `POST https://jobs.googleapis.com/v4/{+parent}/jobs:searchForAlert`
- Searches for jobs using the provided SearchJobsRequest. This API call is intended for the use case of targeting passive job seekers (for example, job seekers who have signed up to receive email alerts about potential job opportunities), it has different algorithmic adjustments that are designed to specifically target passive job seekers. This call constrains the visibility of jobs present in the database, and only returns jobs the caller has permission to search against.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `SearchJobsRequest`; Response: `SearchJobsResponse`

### `jobs.projects.tenants.list`

- Versions: v4
- `GET https://jobs.googleapis.com/v4/{+parent}/tenants`
- Lists all tenants associated with the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: —; Response: `ListTenantsResponse`

### `jobs.projects.tenants.patch`

- Versions: v4
- `PATCH https://jobs.googleapis.com/v4/{+name}`
- Updates specified tenant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/jobs`
- Request: `Tenant`; Response: `Tenant`

### Example request

Generated from the Discovery entry of `jobs.projects.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v4/projects/PROJECT/operations/OPERATION HTTP/1.1
Host: jobs.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `jobs.projects.clientEvents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent project name. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `jobs.projects.companies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the project under which the company is created. The format is "projects/{project_id}", for example, "projects/api-test-project". |

### `jobs.projects.companies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the company to be deleted. The format is "projects/{project_id}/companies/{company_id}", for example, "projects/api-test-project/companies/foo". Format for this method (from its `flatPath`): `projects/{projectsId}/companies/{companiesId}`. |

### `jobs.projects.companies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the company to be retrieved. The format is "projects/{project_id}/companies/{company_id}", for example, "projects/api-test-project/companies/foo". Format for this method (from its `flatPath`): `projects/{projectsId}/companies/{companiesId}`. |

### `jobs.projects.companies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the project under which the company is created. The format is "projects/{project_id}", for example, "projects/api-test-project". |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of companies to be returned, at most 100. Default is 100 if a non-positive number is provided. |
| `pageToken` | query | string | no | Optional. The starting indicator from which to return results. In the REST JSON response the field is `nextPageToken` (`ListCompaniesResponse`); pass its value as `pageToken`. |
| `requireOpenJobs` | query | boolean | no | Optional. Set to true if the companies requested must have open jobs. Defaults to false. If true, at most page_size of companies are fetched, among which only those with open jobs are returned. |

### `jobs.projects.companies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required during company update. The resource name for a company. This is generated by the service when a company is created. The format is "projects/{project_id}/companies/{company_id}", for example, "projects/api-test-project/companies/foo". Format for this method (from its `flatPath`): `projects/{projectsId}/companies/{companiesId}`. |

### `jobs.projects.complete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of project the completion is performed within. The format is "projects/{project_id}", for example, "projects/api-test-project". |
| `companyName` | query | string | no | Optional. If provided, restricts completion to specified company. The format is "projects/{project_id}/companies/{company_id}", for example, "projects/api-test-project/companies/foo". |
| `languageCode` | query | string | no | Deprecated. Use language_codes instead. Optional. The language of the query. This is the BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47). For CompletionType.JOB_TITLE type, only open jobs with the same language_code are returned. For CompletionType.COMPANY_NAME type, only companies having open jobs with the same language_code are returned. For CompletionType.COMBINED type, only open jobs with the same language_code or companies having open jobs with the same language_code are returned. The maximum number of allowed characters is 255. |
| `languageCodes` | query | repeated string | no | Optional. The list of languages of the query. This is the BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47). For CompletionType.JOB_TITLE type, only open jobs with the same language_codes are returned. For CompletionType.COMPANY_NAME type, only companies having open jobs with the same language_codes are returned. For CompletionType.COMBINED type, only open jobs with the same language_codes or companies having open jobs with the same language_codes are returned. The maximum number of allowed characters is 255. |
| `pageSize` | query | integer (int32) | yes | Required. Completion result count. The maximum allowed page size is 10. |
| `query` | query | string | yes | Required. The query used to generate suggestions. The maximum number of allowed characters is 255. |
| `scope` | query | string enum | no | Optional. The scope of the completion. The defaults is CompletionScope.PUBLIC. Values: `COMPLETION_SCOPE_UNSPECIFIED`, `TENANT`, `PUBLIC`. |
| `type` | query | string enum | no | Optional. The completion topic. The default is CompletionType.COMBINED. Values: `COMPLETION_TYPE_UNSPECIFIED`, `JOB_TITLE`, `COMPANY_NAME`, `COMBINED`. |

### `jobs.projects.jobs.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project under which the job is created. The format is "projects/{project_id}", for example, "projects/api-test-project". |

### `jobs.projects.jobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project under which the job is created. The format is "projects/{project_id}", for example, "projects/api-test-project". |

### `jobs.projects.jobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the job to be deleted. The format is "projects/{project_id}/jobs/{job_id}", for example, "projects/api-test-project/jobs/1234". Format for this method (from its `flatPath`): `projects/{projectsId}/jobs/{jobsId}`. |

### `jobs.projects.jobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the job to retrieve. The format is "projects/{project_id}/jobs/{job_id}", for example, "projects/api-test-project/jobs/1234". Format for this method (from its `flatPath`): `projects/{projectsId}/jobs/{jobsId}`. |

### `jobs.projects.jobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project under which the job is created. The format is "projects/{project_id}", for example, "projects/api-test-project". |
| `filter` | query | string | yes | Required. The filter string specifies the jobs to be enumerated. Supported operator: =, AND The fields eligible for filtering are: \* `companyName` \* `requisitionId` \* `status` Available values: OPEN, EXPIRED, ALL. Defaults to OPEN if no value is specified. At least one of `companyName` and `requisitionId` must present or an INVALID_ARGUMENT error is thrown. Sample Query: \* companyName = "projects/api-test-project/companies/123" \* companyName = "projects/api-test-project/companies/123" AND requisitionId = "req-1" \* companyName = "projects/api-test-project/companies/123" AND status = "EXPIRED" \* requisitionId = "req-1" \* requisitionId = "req-1" AND status = "EXPIRED" |
| `jobView` | query | string enum | no | Optional. The desired job attributes returned for jobs in the search response. Defaults to JobView.JOB_VIEW_FULL if no value is specified. Values: `JOB_VIEW_UNSPECIFIED`, `JOB_VIEW_ID_ONLY`, `JOB_VIEW_MINIMAL`, `JOB_VIEW_SMALL`, `JOB_VIEW_FULL`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of jobs to be returned per page of results. If job_view is set to JobView.JOB_VIEW_ID_ONLY, the maximum allowed page size is 1000. Otherwise, the maximum allowed page size is 100. Default is 100 if empty or a number < 1 is specified. |
| `pageToken` | query | string | no | Optional. The starting point of a query result. In the REST JSON response the field is `nextPageToken` (`ListJobsResponse`); pass its value as `pageToken`. |

### `jobs.projects.jobs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required during job update. The resource name for the job. This is generated by the service when a job is created. The format is "projects/{project_id}/jobs/{job_id}", for example, "projects/api-test-project/jobs/1234". Use of this field in job queries and API calls is preferred over the use of requisition_id since this value is unique. Format for this method (from its `flatPath`): `projects/{projectsId}/jobs/{jobsId}`. |

### `jobs.projects.jobs.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project to search within. The format is "projects/{project_id}", for example, "projects/api-test-project". |

### `jobs.projects.jobs.searchForAlert` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project to search within. The format is "projects/{project_id}", for example, "projects/api-test-project". |

### `jobs.projects.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `jobs.projects.tenants.clientEvents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the tenant under which the event is created. The format is "projects/{project_id}/tenants/{tenant_id}", for example, "projects/foo/tenants/bar". |

### `jobs.projects.tenants.companies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the tenant under which the company is created. The format is "projects/{project_id}/tenants/{tenant_id}", for example, "projects/foo/tenants/bar". |

### `jobs.projects.tenants.companies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the company to be deleted. The format is "projects/{project_id}/tenants/{tenant_id}/companies/{company_id}", for example, "projects/foo/tenants/bar/companies/baz". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/companies/{companiesId}`. |

### `jobs.projects.tenants.companies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the company to be retrieved. The format is "projects/{project_id}/tenants/{tenant_id}/companies/{company_id}", for example, "projects/api-test-project/tenants/foo/companies/bar". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/companies/{companiesId}`. |

### `jobs.projects.tenants.companies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the tenant under which the company is created. The format is "projects/{project_id}/tenants/{tenant_id}", for example, "projects/foo/tenants/bar". |
| `pageSize` | query | integer (int32) | no | The maximum number of companies to be returned, at most 100. Default is 100 if a non-positive number is provided. |
| `pageToken` | query | string | no | The starting indicator from which to return results. In the REST JSON response the field is `nextPageToken` (`ListCompaniesResponse`); pass its value as `pageToken`. |
| `requireOpenJobs` | query | boolean | no | Set to true if the companies requested must have open jobs. Defaults to false. If true, at most page_size of companies are fetched, among which only those with open jobs are returned. |

### `jobs.projects.tenants.companies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required during company update. The resource name for a company. This is generated by the service when a company is created. The format is "projects/{project_id}/tenants/{tenant_id}/companies/{company_id}", for example, "projects/foo/tenants/bar/companies/baz". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/companies/{companiesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Strongly recommended for the best service experience. If update_mask is provided, only the specified fields in company are updated. Otherwise all the fields are updated. A field mask to specify the company fields to be updated. Only top level fields of Company are supported. |

### `jobs.projects.tenants.completeQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | Required. Resource name of tenant the completion is performed within. The format is "projects/{project_id}/tenants/{tenant_id}", for example, "projects/foo/tenants/bar". |
| `company` | query | string | no | If provided, restricts completion to specified company. The format is "projects/{project_id}/tenants/{tenant_id}/companies/{company_id}", for example, "projects/foo/tenants/bar/companies/baz". |
| `languageCodes` | query | repeated string | no | The list of languages of the query. This is the BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47). The maximum number of allowed characters is 255. |
| `pageSize` | query | integer (int32) | yes | Required. Completion result count. The maximum allowed page size is 10. |
| `query` | query | string | yes | Required. The query used to generate suggestions. The maximum number of allowed characters is 255. |
| `scope` | query | string enum | no | The scope of the completion. The defaults is CompletionScope.PUBLIC. Values: `COMPLETION_SCOPE_UNSPECIFIED`, `TENANT`, `PUBLIC`. |
| `type` | query | string enum | no | The completion topic. The default is CompletionType.COMBINED. Values: `COMPLETION_TYPE_UNSPECIFIED`, `JOB_TITLE`, `COMPANY_NAME`, `COMBINED`. |

### `jobs.projects.tenants.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the project under which the tenant is created. The format is "projects/{project_id}", for example, "projects/foo". |

### `jobs.projects.tenants.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the tenant to be deleted. The format is "projects/{project_id}/tenants/{tenant_id}", for example, "projects/foo/tenants/bar". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |

### `jobs.projects.tenants.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the tenant to be retrieved. The format is "projects/{project_id}/tenants/{tenant_id}", for example, "projects/foo/tenants/bar". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |

### `jobs.projects.tenants.jobs.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the tenant under which the job is created. The format is "projects/{project_id}/tenants/{tenant_id}". For example, "projects/foo/tenants/bar". |

### `jobs.projects.tenants.jobs.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the tenant under which the job is created. The format is "projects/{project_id}/tenants/{tenant_id}". For example, "projects/foo/tenants/bar". The parent of all of the jobs specified in `names` must match this field. |

### `jobs.projects.tenants.jobs.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the tenant under which the job is created. The format is "projects/{project_id}/tenants/{tenant_id}". For example, "projects/foo/tenants/bar". |

### `jobs.projects.tenants.jobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the tenant under which the job is created. The format is "projects/{project_id}/tenants/{tenant_id}". For example, "projects/foo/tenants/bar". |

### `jobs.projects.tenants.jobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the job to be deleted. The format is "projects/{project_id}/tenants/{tenant_id}/jobs/{job_id}". For example, "projects/foo/tenants/bar/jobs/baz". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/jobs/{jobsId}`. |

### `jobs.projects.tenants.jobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the job to retrieve. The format is "projects/{project_id}/tenants/{tenant_id}/jobs/{job_id}". For example, "projects/foo/tenants/bar/jobs/baz". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/jobs/{jobsId}`. |

### `jobs.projects.tenants.jobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the tenant under which the job is created. The format is "projects/{project_id}/tenants/{tenant_id}". For example, "projects/foo/tenants/bar". |
| `filter` | query | string | yes | Required. The filter string specifies the jobs to be enumerated. Supported operator: =, AND The fields eligible for filtering are: \* `companyName` \* `requisitionId` \* `status` Available values: OPEN, EXPIRED, ALL. Defaults to OPEN if no value is specified. At least one of `companyName` and `requisitionId` must present or an INVALID_ARGUMENT error is thrown. Sample Query: \* companyName = "projects/foo/tenants/bar/companies/baz" \* companyName = "projects/foo/tenants/bar/companies/baz" AND requisitionId = "req-1" \* companyName = "projects/foo/tenants/bar/companies/baz" AND status = "EXPIRED" \* requisitionId = "req-1" \* requisitionId = "req-1" AND status = "EXPIRED" |
| `jobView` | query | string enum | no | The desired job attributes returned for jobs in the search response. Defaults to JobView.JOB_VIEW_FULL if no value is specified. Values: `JOB_VIEW_UNSPECIFIED`, `JOB_VIEW_ID_ONLY`, `JOB_VIEW_MINIMAL`, `JOB_VIEW_SMALL`, `JOB_VIEW_FULL`. |
| `pageSize` | query | integer (int32) | no | The maximum number of jobs to be returned per page of results. If job_view is set to JobView.JOB_VIEW_ID_ONLY, the maximum allowed page size is 1000. Otherwise, the maximum allowed page size is 100. Default is 100 if empty or a number < 1 is specified. |
| `pageToken` | query | string | no | The starting point of a query result. In the REST JSON response the field is `nextPageToken` (`ListJobsResponse`); pass its value as `pageToken`. |

### `jobs.projects.tenants.jobs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required during job update. The resource name for the job. This is generated by the service when a job is created. The format is "projects/{project_id}/tenants/{tenant_id}/jobs/{job_id}". For example, "projects/foo/tenants/bar/jobs/baz". Use of this field in job queries and API calls is preferred over the use of requisition_id since this value is unique. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/jobs/{jobsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Strongly recommended for the best service experience. If update_mask is provided, only the specified fields in job are updated. Otherwise all the fields are updated. A field mask to restrict the fields that are updated. Only top level fields of Job are supported. |

### `jobs.projects.tenants.jobs.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the tenant to search within. The format is "projects/{project_id}/tenants/{tenant_id}". For example, "projects/foo/tenants/bar". |

### `jobs.projects.tenants.jobs.searchForAlert` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the tenant to search within. The format is "projects/{project_id}/tenants/{tenant_id}". For example, "projects/foo/tenants/bar". |

### `jobs.projects.tenants.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the project under which the tenant is created. The format is "projects/{project_id}", for example, "projects/foo". |
| `pageSize` | query | integer (int32) | no | The maximum number of tenants to be returned, at most 100. Default is 100 if a non-positive number is provided. |
| `pageToken` | query | string | no | The starting indicator from which to return results. In the REST JSON response the field is `nextPageToken` (`ListTenantsResponse`); pass its value as `pageToken`. |

### `jobs.projects.tenants.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required during tenant update. The resource name for a tenant. This is generated by the service when a tenant is created. The format is "projects/{project_id}/tenants/{tenant_id}", for example, "projects/foo/tenants/bar". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Strongly recommended for the best service experience. If update_mask is provided, only the specified fields in tenant are updated. Otherwise all the fields are updated. A field mask to specify the tenant fields to be updated. Only top level fields of Tenant are supported. |

## Notes

- Generated from the Discovery document(s) v4, v3, v3p1beta1 of `jobs` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/jobs.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v4 (revision 20251014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/jobs.v4.json, v3 (revision 20251014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/jobs.v3.json, v3p1beta1 (revision 20251014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/jobs.v3p1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/jobs/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Lifecycle (the `v3` and `v3p1beta1` Discovery documents only, not the whole service; `v4` is the current version): the Cloud Talent Solution release notes say "Deprecated means that these versions will continue to work until October 13, 2021, at which time these versions will be shut down." (https://docs.cloud.google.com/talent-solution/docs/release-notes), and the migration page says "Calls to deprecated versions (v3p1beta1, v4beta1, and v3) will be unsuccessful starting October 14, 2021." (https://docs.cloud.google.com/talent-solution/job-search/docs/migrate; both retrieved 2026-11-28; the two pages give different dates, and both use the future tense). The `v3` and `v3p1beta1` methods and types are listed because the pinned Discovery documents are still published; use `v4`.
- Source: https://jobs.googleapis.com/$discovery/rest?version=v4, https://jobs.googleapis.com/$discovery/rest?version=v3, https://jobs.googleapis.com/$discovery/rest?version=v3p1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

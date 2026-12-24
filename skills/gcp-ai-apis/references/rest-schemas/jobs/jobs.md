---
source:
  - https://jobs.googleapis.com/$discovery/rest?version=v4
  - https://jobs.googleapis.com/$discovery/rest?version=v3
  - https://jobs.googleapis.com/$discovery/rest?version=v3p1beta1
---

# Cloud Talent Solution API message schemas (jobs)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/jobs/`.

### `ApplicationInfo`

- Application related details of a job posting.
- Version: v4 (same fields in v3, v3p1beta1)

### `BatchCreateJobsRequest`

- Request to create a batch of jobs.
- Version: v4

### `BatchCreateJobsResponse`

- The result of JobService.BatchCreateJobs. It's used to replace google.longrunning.Operation.response in case of success.
- Version: v4

### `BatchDeleteJobsRequest`

- Request to delete a batch of jobs.
- Version: v4

### `BatchDeleteJobsRequest` (v3)

- Input only. Batch delete jobs request.
- Version: v3 (same fields in v3p1beta1)

### `BatchDeleteJobsResponse`

- The result of JobService.BatchDeleteJobs. It's used to replace google.longrunning.Operation.response in case of success.
- Version: v4

### `BatchOperationMetadata`

- Metadata used for long running operations returned by CTS batch APIs. It's used to replace google.longrunning.Operation.metadata.
- Version: v4

### `BatchUpdateJobsRequest`

- Request to update a batch of jobs.
- Version: v4

### `BatchUpdateJobsResponse`

- The result of JobService.BatchUpdateJobs. It's used to replace google.longrunning.Operation.response in case of success.
- Version: v4

### `BucketRange`

- Represents starting and ending value of a range in double.
- Version: v3 (same fields in v3p1beta1)

### `BucketizedCount`

- Represents count of jobs within one bucket.
- Version: v3 (same fields in v3p1beta1)

### `ClientEvent`

- An event issued when an end user interacts with the application that implements Cloud Talent Solution. Providing this information improves the quality of results for the API clients, enabling the service to perform optimally. The number of events sent must be consistent with other calls, such as job searches, issued to the service by the client.
- Version: v4

### `ClientEvent` (v3)

- An event issued when an end user interacts with the application that implements Cloud Talent Solution. Providing this information improves the quality of search and recommendation for the API clients, enabling the service to perform optimally. The number of events sent must be consistent with other calls, such as job searches, issued to the service by the client.
- Version: v3 (same fields in v3p1beta1)

### `CommuteFilter`

- Parameters needed for commute search.
- Version: v4

### `CommuteFilter` (v3)

- Input only. Parameters needed for commute search.
- Version: v3

### `CommuteFilter` (v3p1beta1)

- Input only. Parameters needed for commute search.
- Version: v3p1beta1

### `CommuteInfo`

- Commute details related to this job.
- Version: v4 (same fields in v3, v3p1beta1)

### `Company`

- A Company resource represents a company in the service. A company is the entity that owns job postings, that is, the hiring entity responsible for employing applicants for the job position.
- Version: v4 (same fields in v3, v3p1beta1)

### `CompanyDerivedInfo`

- Derived details about the company.
- Version: v4 (same fields in v3, v3p1beta1)

### `CompensationEntry`

- A compensation entry that represents one component of compensation, such as base pay, bonus, or other compensation type. Annualization: One compensation entry can be annualized if - it contains valid amount or range. - and its expected_units_per_year is set or can be derived. Its annualized range is determined as (amount or range) times expected_units_per_year.
- Version: v4 (same fields in v3, v3p1beta1)

### `CompensationFilter`

- Filter on job compensation type and amount.
- Version: v4 (same fields in v3, v3p1beta1)

### `CompensationHistogramRequest`

- Input only. Compensation based histogram request.
- Version: v3 (same fields in v3p1beta1)

### `CompensationHistogramResult`

- Output only. Compensation based histogram result.
- Version: v3 (same fields in v3p1beta1)

### `CompensationInfo`

- Job compensation details.
- Version: v4 (same fields in v3, v3p1beta1)

### `CompensationRange`

- Compensation range.
- Version: v4 (same fields in v3, v3p1beta1)

### `CompleteQueryResponse`

- Response of auto-complete query.
- Version: v4 (same fields in v3, v3p1beta1)

### `CompletionResult`

- Resource that represents completion results.
- Version: v4 (same fields in v3, v3p1beta1)

### `CreateClientEventRequest`

- The report event request.
- Version: v3 (same fields in v3p1beta1)

### `CreateCompanyRequest`

- Input only. The Request of the CreateCompany method.
- Version: v3 (same fields in v3p1beta1)

### `CreateJobRequest`

- Input only. Create job request.
- Version: v3 (same fields in v3p1beta1)

### `CustomAttribute`

- Custom attribute values that are either filterable or non-filterable.
- Version: v4

### `CustomAttribute` (v3)

- Custom attribute values that are either filterable or non-filterable.
- Version: v3 (same fields in v3p1beta1)

### `CustomAttributeHistogramRequest`

- Custom attributes histogram request. An error is thrown if neither string_value_histogram or long_value_histogram_bucketing_option has been defined.
- Version: v3 (same fields in v3p1beta1)

### `CustomAttributeHistogramResult`

- Output only. Custom attribute histogram result.
- Version: v3 (same fields in v3p1beta1)

### `CustomRankingInfo`

- Custom ranking information for SearchJobsRequest.
- Version: v4 (same fields in v3p1beta1)

### `DeviceInfo`

- Device information collected from the job seeker, candidate, or other entity conducting the job search. Providing this information improves the quality of the search results across devices.
- Version: v4 (same fields in v3, v3p1beta1)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v4 (same fields in v3, v3p1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `HistogramFacets`

- Input only. Histogram facets to be specified in SearchJobsRequest.
- Version: v3 (same fields in v3p1beta1)

### `HistogramQuery`

- The histogram request.
- Version: v4 (same fields in v3p1beta1)

### `HistogramQueryResult`

- Histogram result that matches HistogramQuery specified in searches.
- Version: v4 (same fields in v3p1beta1)

### `HistogramResult`

- Output only. Result of a histogram call. The response contains the histogram map for the search type specified by HistogramResult.field. The response is a map of each filter value to the corresponding count of jobs for that filter.
- Version: v3 (same fields in v3p1beta1)

### `HistogramResults`

- Output only. Histogram results that match HistogramFacets specified in SearchJobsRequest.
- Version: v3 (same fields in v3p1beta1)

### `Job`

- A Job resource represents a job posting (also referred to as a "job listing" or "job requisition"). A job belongs to a Company, which is the hiring entity responsible for the job.
- Version: v4

### `Job` (v3)

- A Job resource represents a job posting (also referred to as a "job listing" or "job requisition"). A job belongs to a Company, which is the hiring entity responsible for the job.
- Version: v3 (same fields in v3p1beta1)

### `JobDerivedInfo`

- Derived details about the job posting.
- Version: v4 (same fields in v3, v3p1beta1)

### `JobEvent`

- An event issued when a job seeker interacts with the application that implements Cloud Talent Solution.
- Version: v4

### `JobEvent` (v3)

- An event issued when a job seeker interacts with the application that implements Cloud Talent Solution.
- Version: v3 (same fields in v3p1beta1)

### `JobQuery`

- The query required to perform a search query.
- Version: v4

### `JobQuery` (v3)

- Input only. The query required to perform a search query.
- Version: v3

### `JobQuery` (v3p1beta1)

- Input only. The query required to perform a search query.
- Version: v3p1beta1

### `JobResult`

- Mutation result of a job from a batch operation.
- Version: v4

### `LatLng`

- An object that represents a latitude/longitude pair. This is expressed as a pair of doubles to represent degrees latitude and degrees longitude. Unless specified otherwise, this object must conform to the WGS84 standard. Values must be within normalized ranges.
- Version: v4 (same fields in v3, v3p1beta1)

### `ListCompaniesResponse`

- The List companies response object.
- Version: v4 (same fields in v3, v3p1beta1)

### `ListJobsResponse`

- List jobs response.
- Version: v4 (same fields in v3, v3p1beta1)

### `ListTenantsResponse`

- The List tenants response object.
- Version: v4

### `Location`

- A resource that represents a location with full geographic information.
- Version: v4

### `Location` (v3)

- Output only. A resource that represents a location with full geographic information.
- Version: v3 (same fields in v3p1beta1)

### `LocationFilter`

- Geographic region of the search.
- Version: v4 (same fields in v3, v3p1beta1)

### `MatchingJob`

- Job entry with metadata inside SearchJobsResponse.
- Version: v4 (same fields in v3, v3p1beta1)

### `Money`

- Represents an amount of money with its currency type.
- Version: v4 (same fields in v3, v3p1beta1)

### `NumericBucketingOption`

- Input only. Use this field to specify bucketing option for the histogram search response.
- Version: v3 (same fields in v3p1beta1)

### `NumericBucketingResult`

- Output only. Custom numeric bucketing result.
- Version: v3 (same fields in v3p1beta1)

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v4 (same fields in v3p1beta1)

### `PostalAddress`

- Represents a postal address, such as for postal delivery or payments addresses. With a postal address, a postal service can deliver items to a premise, P.O. box, or similar. A postal address is not intended to model geographical locations like roads, towns, or mountains. In typical usage, an address would be created by user input or from importing existing data, depending on the type of process. Advice on address input or editing: - Use an internationalization-ready address widget such as https://github.com/google/libaddressinput. - Users should not be presented with UI elements for input or editing of fields outside countries where that field is used. For more guidance on how to use this schema, see: https://support.google.com/business/answer/6397478.
- Version: v4 (same fields in v3, v3p1beta1)

### `ProcessingOptions`

- Options for job processing.
- Version: v4 (same fields in v3, v3p1beta1)

### `RequestMetadata`

- Meta information related to the job searcher or entity conducting the job search. This information is used to improve the performance of the service.
- Version: v4

### `RequestMetadata` (v3)

- Input only. Meta information related to the job searcher or entity conducting the job search. This information is used to improve the performance of the service.
- Version: v3 (same fields in v3p1beta1)

### `ResponseMetadata`

- Additional information returned to client, such as debugging information.
- Version: v4 (same fields in v3, v3p1beta1)

### `SearchJobsRequest`

- The Request body of the `SearchJobs` call.
- Version: v4

### `SearchJobsRequest` (v3)

- Input only. The Request body of the `SearchJobs` call.
- Version: v3

### `SearchJobsRequest` (v3p1beta1)

- Input only. The Request body of the `SearchJobs` call.
- Version: v3p1beta1

### `SearchJobsResponse`

- Response for SearchJob method.
- Version: v4

### `SearchJobsResponse` (v3)

- Output only. Response for SearchJob method.
- Version: v3

### `SearchJobsResponse` (v3p1beta1)

- Output only. Response for SearchJob method.
- Version: v3p1beta1

### `SpellingCorrection`

- Spell check result.
- Version: v4

### `SpellingCorrection` (v3)

- Output only. Spell check result.
- Version: v3 (same fields in v3p1beta1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v4 (same fields in v3p1beta1)

### `Tenant`

- A Tenant resource represents a tenant in the service. A tenant is a group or entity that shares common access with specific privileges for resources like jobs. Customer may create multiple tenants to provide data isolation for different groups.
- Version: v4

### `TimeOfDay`

- Represents a time of day. The date and time zone are either not significant or are specified elsewhere. An API may choose to allow leap seconds. Related types are google.type.Date and `google.protobuf.Timestamp`.
- Version: v4 (same fields in v3, v3p1beta1)

### `TimestampRange`

- Message representing a period of time between two timestamps.
- Version: v4 (same fields in v3, v3p1beta1)

### `UpdateCompanyRequest`

- Input only. Request for updating a specified company.
- Version: v3 (same fields in v3p1beta1)

### `UpdateJobRequest`

- Input only. Update job request.
- Version: v3 (same fields in v3p1beta1)

### Shape of `ApplicationInfo`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "emails": "array<string>",
  "instruction": "string",
  "uris": "array<string>"
}
```

### Example `ApplicationInfo` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "emails": [],
  "instruction": "",
  "uris": []
}
```

## Options / Props

### `ApplicationInfo` fields

| Field | Type | Description |
|---|---|---|
| `emails` | `array<string>` | Use this field to specify email address(es) to which resumes or applications can be sent. The maximum number of allowed characters for each entry is 255. |
| `instruction` | string | Use this field to provide instructions, such as "Mail your application to ...", that a candidate can follow to apply for the job. This field accepts and sanitizes HTML input, and also accepts bold, italic, ordered list, and unordered list markup tags. The maximum number of allowed characters is 3,000. |
| `uris` | `array<string>` | Use this URI field to direct an applicant to a website, for example to link to an online application form. The maximum number of allowed characters for each entry is 2,000. |

### `BatchCreateJobsRequest` fields

| Field | Type | Description |
|---|---|---|
| `jobs` | `array<Job>` (definition for this version: [`Job` (v4)](#job)) | Required. The jobs to be created. A maximum of 200 jobs can be created in a batch. |

### `BatchCreateJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobResults` | `array<JobResult>` | List of job mutation results from a batch create operation. It can change until operation status is FINISHED, FAILED or CANCELLED. |

### `BatchDeleteJobsRequest` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | The names of the jobs to delete. The format is "projects/{project_id}/tenants/{tenant_id}/jobs/{job_id}". For example, "projects/foo/tenants/bar/jobs/baz". A maximum of 200 jobs can be deleted in a batch. |

### `BatchDeleteJobsRequest` (v3) fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. The filter string specifies the jobs to be deleted. Supported operator: =, AND The fields eligible for filtering are: \* `companyName` (Required) \* `requisitionId` (Required) Sample Query: companyName = "projects/api-test-project/companies/123" AND requisitionId = "req-1" |

### `BatchDeleteJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobResults` | `array<JobResult>` | List of job mutation results from a batch delete operation. It can change until operation status is FINISHED, FAILED or CANCELLED. |

### `BatchOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time when the batch operation is created. |
| `endTime` | string (google-datetime) | The time when the batch operation is finished and google.longrunning.Operation.done is set to `true`. |
| `failureCount` | integer (int32) | Count of failed item(s) inside an operation. |
| `state` | string enum | The state of a long running operation. Values: `STATE_UNSPECIFIED`, `INITIALIZING`, `PROCESSING`, `SUCCEEDED`, `FAILED`, `CANCELLING`, `CANCELLED`. |
| `stateDescription` | string | More detailed information about operation state. |
| `successCount` | integer (int32) | Count of successful item(s) inside an operation. |
| `totalCount` | integer (int32) | Count of total item(s) inside an operation. |
| `updateTime` | string (google-datetime) | The time when the batch operation status is updated. The metadata and the update_time is refreshed every minute otherwise cached data is returned. |

### `BatchUpdateJobsRequest` fields

| Field | Type | Description |
|---|---|---|
| `jobs` | `array<Job>` (definition for this version: [`Job` (v4)](#job)) | Required. The jobs to be updated. A maximum of 200 jobs can be updated in a batch. |
| `updateMask` | string (google-fieldmask) | Strongly recommended for the best service experience. Be aware that it will also increase latency when checking the status of a batch operation. If update_mask is provided, only the specified fields in Job are updated. Otherwise all the fields are updated. A field mask to restrict the fields that are updated. Only top level fields of Job are supported. If update_mask is provided, The Job inside JobResult will only contains fields that is updated, plus the Id of the Job. Otherwise, Job will include all fields, which can yield a very large response. |

### `BatchUpdateJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobResults` | `array<JobResult>` | List of job mutation results from a batch update operation. It can change until operation status is FINISHED, FAILED or CANCELLED. |

### `BucketRange` fields

| Field | Type | Description |
|---|---|---|
| `from` | number (double) | Starting value of the bucket range. |
| `to` | number (double) | Ending value of the bucket range. |

### `BucketizedCount` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | Number of jobs whose numeric field value fall into `range`. |
| `range` | BucketRange | Bucket range on which histogram was performed for the numeric field, that is, the count represents number of jobs in this range. |

### `ClientEvent` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Required. The timestamp of the event. |
| `eventId` | string | Required. A unique identifier, generated by the client application. |
| `eventNotes` | string | Notes about the event provided by recruiters or other users, for example, feedback on why a job was bookmarked. |
| `jobEvent` | JobEvent (definition for this version: [`JobEvent` (v4)](#jobevent)) | An event issued when a job seeker interacts with the application that implements Cloud Talent Solution. |
| `requestId` | string | Strongly recommended for the best service experience. A unique ID generated in the API responses. It can be found in ResponseMetadata.request_id. |

### `ClientEvent` (v3) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Required. The timestamp of the event. |
| `eventId` | string | Required. A unique identifier, generated by the client application. This `event_id` is used to establish the relationship between different events (see parent_event_id). |
| `extraInfo` | `map<string, string>` | Optional. Extra information about this event. Used for storing information with no matching field in event payload, for example, user application specific context or details. At most 20 keys are supported. The maximum total size of all keys and values is 2 KB. |
| `jobEvent` | JobEvent (definition for this version: [`JobEvent` (v3, v3p1beta1)](#jobevent-v3)) | A event issued when a job seeker interacts with the application that implements Cloud Talent Solution. |
| `parentEventId` | string | Optional. The event_id of an event that resulted in the current event. For example, a Job view event usually follows a parent impression event: A job seeker first does a search where a list of jobs appears (impression). The job seeker then selects a result and views the description of a particular job (Job view). |
| `requestId` | string | Required. A unique ID generated in the API responses. It can be found in ResponseMetadata.request_id. |

### `CommuteFilter` fields

| Field | Type | Description |
|---|---|---|
| `allowImpreciseAddresses` | boolean | If `true`, jobs without street level addresses may also be returned. For city level addresses, the city center is used. For state and coarser level addresses, text matching is used. If this field is set to `false` or isn't specified, only jobs that include street level addresses will be returned by commute search. |
| `commuteMethod` | string enum | Required. The method of transportation to calculate the commute time for. Values: `COMMUTE_METHOD_UNSPECIFIED`, `DRIVING`, `TRANSIT`, `WALKING`, `CYCLING`, `TRANSIT_ACCESSIBLE`. |
| `departureTime` | TimeOfDay | The departure time used to calculate traffic impact, represented as google.type.TimeOfDay in local time zone. Currently traffic model is restricted to hour level resolution. |
| `roadTraffic` | string enum | Specifies the traffic density to use when calculating commute time. Values: `ROAD_TRAFFIC_UNSPECIFIED`, `TRAFFIC_FREE`, `BUSY_HOUR`. |
| `startCoordinates` | LatLng | Required. The latitude and longitude of the location to calculate the commute time from. |
| `travelDuration` | string (google-duration) | Required. The maximum travel time in seconds. The maximum allowed value is `3600s` (one hour). Format is `123s`. |

### `CommuteFilter` (v3) fields

| Field | Type | Description |
|---|---|---|
| `allowImpreciseAddresses` | boolean | Optional. If true, jobs without "precise" addresses (street level addresses or GPS coordinates) might also be returned. For city and coarser level addresses, text matching is used. If this field is set to false or is not specified, only jobs that include precise addresses are returned by Commute Search. Note: If `allow_imprecise_addresses` is set to true, Commute Search is not able to calculate accurate commute times to jobs with city level and coarser address information. Jobs with imprecise addresses will return a `travel_duration` time of 0 regardless of distance from the job seeker. |
| `commuteMethod` | string enum | Required. The method of transportation for which to calculate the commute time. Values: `COMMUTE_METHOD_UNSPECIFIED`, `DRIVING`, `TRANSIT`. |
| `departureTime` | TimeOfDay | Optional. The departure time used to calculate traffic impact, represented as google.type.TimeOfDay in local time zone. Currently traffic model is restricted to hour level resolution. |
| `roadTraffic` | string enum | Optional. Specifies the traffic density to use when calculating commute time. Values: `ROAD_TRAFFIC_UNSPECIFIED`, `TRAFFIC_FREE`, `BUSY_HOUR`. |
| `startCoordinates` | LatLng | Required. The latitude and longitude of the location from which to calculate the commute time. |
| `travelDuration` | string (google-duration) | Required. The maximum travel time in seconds. The maximum allowed value is `3600s` (one hour). Format is `123s`. |

### `CommuteFilter` (v3p1beta1) fields

| Field | Type | Description |
|---|---|---|
| `allowImpreciseAddresses` | boolean | Optional. If true, jobs without "precise" addresses (street level addresses or GPS coordinates) might also be returned. For city and coarser level addresses, text matching is used. If this field is set to false or is not specified, only jobs that include precise addresses are returned by Commute Search. Note: If `allow_imprecise_addresses` is set to true, Commute Search is not able to calculate accurate commute times to jobs with city level and coarser address information. Jobs with imprecise addresses will return a `travel_duration` time of 0 regardless of distance from the job seeker. |
| `commuteMethod` | string enum | Required. The method of transportation for which to calculate the commute time. Values: `COMMUTE_METHOD_UNSPECIFIED`, `DRIVING`, `TRANSIT`, `WALKING`, `CYCLING`. |
| `departureTime` | TimeOfDay | Optional. The departure time used to calculate traffic impact, represented as google.type.TimeOfDay in local time zone. Currently traffic model is restricted to hour level resolution. |
| `roadTraffic` | string enum | Optional. Specifies the traffic density to use when calculating commute time. Values: `ROAD_TRAFFIC_UNSPECIFIED`, `TRAFFIC_FREE`, `BUSY_HOUR`. |
| `startCoordinates` | LatLng | Required. The latitude and longitude of the location from which to calculate the commute time. |
| `travelDuration` | string (google-duration) | Required. The maximum travel time in seconds. The maximum allowed value is `3600s` (one hour). Format is `123s`. |

### `CommuteInfo` fields

| Field | Type | Description |
|---|---|---|
| `jobLocation` | Location (definitions by version: [`Location` (v4)](#location), [`Location` (v3, v3p1beta1)](#location-v3)) | Location used as the destination in the commute calculation. |
| `travelDuration` | string (google-duration) | The number of seconds required to travel to the job location from the query location. A duration of 0 seconds indicates that the job isn't reachable within the requested duration, but was returned as part of an expanded query. |

### `Company` fields

| Field | Type | Description |
|---|---|---|
| `careerSiteUri` | string | The URI to employer's career site or careers page on the employer's web site, for example, "https://careers.google.com". |
| `derivedInfo` | CompanyDerivedInfo | Output only. Derived details about the company. |
| `displayName` | string | Required. The display name of the company, for example, "Google LLC". |
| `eeoText` | string | Equal Employment Opportunity legal disclaimer text to be associated with all jobs, and typically to be displayed in all roles. The maximum number of allowed characters is 500. |
| `externalId` | string | Required. Client side company identifier, used to uniquely identify the company. The maximum number of allowed characters is 255. |
| `headquartersAddress` | string | The street address of the company's main headquarters, which may be different from the job location. The service attempts to geolocate the provided address, and populates a more specific location wherever possible in DerivedInfo.headquarters_location. |
| `hiringAgency` | boolean | Set to true if it is the hiring agency that post jobs for other employers. Defaults to false if not provided. |
| `imageUri` | string | A URI that hosts the employer's company logo. |
| `keywordSearchableJobCustomAttributes` | `array<string>` | This field is deprecated. Please set the searchability of the custom attribute in the Job.custom_attributes going forward. A list of keys of filterable Job.custom_attributes, whose corresponding `string_values` are used in keyword searches. Jobs with `string_values` under these specified field keys are returned if any of the values match the search keyword. Custom field values with parenthesis, brackets and special symbols are not searchable as-is, and those keyword queries must be surrounded by quotes. |
| `name` | string | Required during company update. The resource name for a company. This is generated by the service when a company is created. The format is "projects/{project_id}/tenants/{tenant_id}/companies/{company_id}", for example, "projects/foo/tenants/bar/companies/baz". |
| `size` | string enum | The employer's company size. Values: `COMPANY_SIZE_UNSPECIFIED`, `MINI`, `SMALL`, `SMEDIUM`, `MEDIUM`, `BIG`, `BIGGER`, `GIANT`. |
| `suspended` | boolean | Output only. Indicates whether a company is flagged to be suspended from public availability by the service when job content appears suspicious, abusive, or spammy. |
| `websiteUri` | string | The URI representing the company's primary web site or home page, for example, "https://www.google.com". The maximum number of allowed characters is 255. |

### `CompanyDerivedInfo` fields

| Field | Type | Description |
|---|---|---|
| `headquartersLocation` | Location (definitions by version: [`Location` (v4)](#location), [`Location` (v3, v3p1beta1)](#location-v3)) | A structured headquarters location of the company, resolved from Company.headquarters_address if provided. |

### `CompensationEntry` fields

| Field | Type | Description |
|---|---|---|
| `amount` | Money | Compensation amount. |
| `description` | string | Compensation description. For example, could indicate equity terms or provide additional context to an estimated bonus. |
| `expectedUnitsPerYear` | number (double) | Expected number of units paid each year. If not specified, when Job.employment_types is FULLTIME, a default value is inferred based on unit. Default values: - HOURLY: 2080 - DAILY: 260 - WEEKLY: 52 - MONTHLY: 12 - ANNUAL: 1 |
| `range` | CompensationRange | Compensation range. |
| `type` | string enum | Compensation type. Default is CompensationType.COMPENSATION_TYPE_UNSPECIFIED. Values: `COMPENSATION_TYPE_UNSPECIFIED`, `BASE`, `BONUS`, `SIGNING_BONUS`, `EQUITY`, `PROFIT_SHARING`, `COMMISSIONS`, `TIPS`, `OTHER_COMPENSATION_TYPE`. |
| `unit` | string enum | Frequency of the specified amount. Default is CompensationUnit.COMPENSATION_UNIT_UNSPECIFIED. Values: `COMPENSATION_UNIT_UNSPECIFIED`, `HOURLY`, `DAILY`, `WEEKLY`, `MONTHLY`, `YEARLY`, `ONE_TIME`, `OTHER_COMPENSATION_UNIT`. |

### `CompensationFilter` fields

| Field | Type | Description |
|---|---|---|
| `includeJobsWithUnspecifiedCompensationRange` | boolean | If set to true, jobs with unspecified compensation range fields are included. |
| `range` | CompensationRange | Compensation range. |
| `type` | string enum | Required. Type of filter. Values: `FILTER_TYPE_UNSPECIFIED`, `UNIT_ONLY`, `UNIT_AND_AMOUNT`, `ANNUALIZED_BASE_AMOUNT`, `ANNUALIZED_TOTAL_AMOUNT`. |
| `units` | `array<string enum>` | Required. Specify desired `base compensation entry's` CompensationInfo.CompensationUnit. Values: `COMPENSATION_UNIT_UNSPECIFIED`, `HOURLY`, `DAILY`, `WEEKLY`, `MONTHLY`, `YEARLY`, `ONE_TIME`, `OTHER_COMPENSATION_UNIT`. |

### `CompensationHistogramRequest` fields

| Field | Type | Description |
|---|---|---|
| `bucketingOption` | NumericBucketingOption | Required. Numeric histogram options, like buckets, whether include min or max value. |
| `type` | string enum | Required. Type of the request, representing which field the histogramming should be performed over. A single request can only specify one histogram of each `CompensationHistogramRequestType`. Values: `COMPENSATION_HISTOGRAM_REQUEST_TYPE_UNSPECIFIED`, `BASE`, `ANNUALIZED_BASE`, `ANNUALIZED_TOTAL`. |

### `CompensationHistogramResult` fields

| Field | Type | Description |
|---|---|---|
| `result` | NumericBucketingResult | Histogram result. |
| `type` | string enum | Type of the request, corresponding to CompensationHistogramRequest.type. Values: `COMPENSATION_HISTOGRAM_REQUEST_TYPE_UNSPECIFIED`, `BASE`, `ANNUALIZED_BASE`, `ANNUALIZED_TOTAL`. |

### `CompensationInfo` fields

| Field | Type | Description |
|---|---|---|
| `annualizedBaseCompensationRange` | CompensationRange | Output only. Annualized base compensation range. Computed as base compensation entry's CompensationEntry.amount times CompensationEntry.expected_units_per_year. See CompensationEntry for explanation on compensation annualization. |
| `annualizedTotalCompensationRange` | CompensationRange | Output only. Annualized total compensation range. Computed as all compensation entries' CompensationEntry.amount times CompensationEntry.expected_units_per_year. See CompensationEntry for explanation on compensation annualization. |
| `entries` | `array<CompensationEntry>` | Job compensation information. At most one entry can be of type CompensationInfo.CompensationType.BASE, which is referred as \*\*base compensation entry\*\* for the job. |

### `CompensationRange` fields

| Field | Type | Description |
|---|---|---|
| `maxCompensation` | Money | The maximum amount of compensation. If left empty, the value is set to a maximal compensation value and the currency code is set to match the currency code of min_compensation. |
| `minCompensation` | Money | The minimum amount of compensation. If left empty, the value is set to zero and the currency code is set to match the currency code of max_compensation. |

### `CompleteQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `completionResults` | `array<CompletionResult>` | Results of the matching job/company candidates. |
| `metadata` | ResponseMetadata | Additional information for the API invocation, such as the request tracking id. |

### `CompletionResult` fields

| Field | Type | Description |
|---|---|---|
| `imageUri` | string | The URI of the company image for COMPANY_NAME. |
| `suggestion` | string | The suggestion for the query. |
| `type` | string enum | The completion topic. Values: `COMPLETION_TYPE_UNSPECIFIED`, `JOB_TITLE`, `COMPANY_NAME`, `COMBINED`. |

### `CreateClientEventRequest` fields

| Field | Type | Description |
|---|---|---|
| `clientEvent` | ClientEvent (definition for this version: [`ClientEvent` (v3, v3p1beta1)](#clientevent-v3)) | Required. Events issued when end user interacts with customer's application that uses Cloud Talent Solution. |

### `CreateCompanyRequest` fields

| Field | Type | Description |
|---|---|---|
| `company` | Company | Required. The company to be created. |

### `CreateJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `job` | Job (definition for this version: [`Job` (v3, v3p1beta1)](#job-v3)) | Required. The Job to be created. |

### `CustomAttribute` fields

| Field | Type | Description |
|---|---|---|
| `filterable` | boolean | If the `filterable` flag is true, the custom field values may be used for custom attribute filters JobQuery.custom_attribute_filter. If false, these values may not be used for custom attribute filters. Default is false. |
| `keywordSearchable` | boolean | If the `keyword_searchable` flag is true, the keywords in custom fields are searchable by keyword match. If false, the values are not searchable by keyword match. Default is false. |
| `longValues` | `array<string (int64)>` | Exactly one of string_values or long_values must be specified. This field is used to perform number range search. (`EQ`, `GT`, `GE`, `LE`, `LT`) over filterable `long_value`. Currently at most 1 long_values is supported. |
| `stringValues` | `array<string>` | Exactly one of string_values or long_values must be specified. This field is used to perform a string match (`CASE_SENSITIVE_MATCH` or `CASE_INSENSITIVE_MATCH`) search. For filterable `string_value`s, a maximum total number of 200 values is allowed, with each `string_value` has a byte size of no more than 500B. For unfilterable `string_values`, the maximum total byte size of unfilterable `string_values` is 50KB. Empty string isn't allowed. |

### `CustomAttribute` (v3) fields

| Field | Type | Description |
|---|---|---|
| `filterable` | boolean | Optional. If the `filterable` flag is true, the custom field values may be used for custom attribute filters JobQuery.custom_attribute_filter. If false, these values may not be used for custom attribute filters. Default is false. |
| `longValues` | `array<string (int64)>` | Optional but exactly one of string_values or long_values must be specified. This field is used to perform number range search. (`EQ`, `GT`, `GE`, `LE`, `LT`) over filterable `long_value`. Currently at most 1 long_values is supported. |
| `stringValues` | `array<string>` | Optional but exactly one of string_values or long_values must be specified. This field is used to perform a string match (`CASE_SENSITIVE_MATCH` or `CASE_INSENSITIVE_MATCH`) search. For filterable `string_value`s, a maximum total number of 200 values is allowed, with each `string_value` has a byte size of no more than 500B. For unfilterable `string_values`, the maximum total byte size of unfilterable `string_values` is 50KB. Empty string is not allowed. |

### `CustomAttributeHistogramRequest` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. Specifies the custom field key to perform a histogram on. If specified without `long_value_histogram_bucketing_option`, histogram on string values of the given `key` is triggered, otherwise histogram is performed on long values. |
| `longValueHistogramBucketingOption` | NumericBucketingOption | Optional. Specifies buckets used to perform a range histogram on Job's filterable long custom field values, or min/max value requirements. |
| `stringValueHistogram` | boolean | Optional. If set to true, the response includes the histogram value for each key as a string. |

### `CustomAttributeHistogramResult` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Stores the key of custom attribute the histogram is performed on. |
| `longValueHistogramResult` | NumericBucketingResult | Stores bucketed histogram counting result or min/max values for custom attribute long values associated with `key`. |
| `stringValueHistogramResult` | `map<string, integer (int32)>` | Stores a map from the values of string custom field associated with `key` to the number of jobs with that value in this histogram result. |

### `CustomRankingInfo` fields

| Field | Type | Description |
|---|---|---|
| `importanceLevel` | string enum | Required. Controls over how important the score of CustomRankingInfo.ranking_expression gets applied to job's final ranking position. An error is thrown if not specified. Values: `IMPORTANCE_LEVEL_UNSPECIFIED`, `NONE`, `LOW`, `MILD`, `MEDIUM`, `HIGH`, `EXTREME`. |
| `rankingExpression` | string | Required. Controls over how job documents get ranked on top of existing relevance score (determined by API algorithm). A combination of the ranking expression and relevance score is used to determine job's final ranking position. The syntax for this expression is a subset of Google SQL syntax. Supported operators are: +, -, \*, /, where the left and right side of the operator is either a numeric Job.custom_attributes key, integer/double value or an expression that can be evaluated to a number. Parenthesis are supported to adjust calculation precedence. The expression must be < 200 characters in length. The expression is considered invalid for a job if the expression references custom attributes that are not populated on the job or if the expression results in a divide by zero. If an expression is invalid for a job, that job is demoted to the end of the results. Sample ranking expression (year + 25) \* 0.25 - (freshness / 0.5) |

### `DeviceInfo` fields

| Field | Type | Description |
|---|---|---|
| `deviceType` | string enum | Type of the device. Values: `DEVICE_TYPE_UNSPECIFIED`, `WEB`, `MOBILE_WEB`, `ANDROID`, `IOS`, `BOT`, `OTHER`. |
| `id` | string | A device-specific ID. The ID must be a unique identifier that distinguishes the device from other devices. |

### `HistogramFacets` fields

| Field | Type | Description |
|---|---|---|
| `compensationHistogramFacets` | `array<CompensationHistogramRequest>` | Optional. Specifies compensation field-based histogram requests. Duplicate values of CompensationHistogramRequest.type are not allowed. |
| `customAttributeHistogramFacets` | `array<CustomAttributeHistogramRequest>` | Optional. Specifies the custom attributes histogram requests. Duplicate values of CustomAttributeHistogramRequest.key are not allowed. |
| `simpleHistogramFacets` | `array<string enum>` | Optional. Specifies the simple type of histogram facets, for example, `COMPANY_SIZE`, `EMPLOYMENT_TYPE` etc. Values: `SEARCH_TYPE_UNSPECIFIED`, `COMPANY_ID`, `EMPLOYMENT_TYPE`, `COMPANY_SIZE`, `DATE_PUBLISHED`, `EDUCATION_LEVEL`, `EXPERIENCE_LEVEL`, `ADMIN_1`, `COUNTRY`, `CITY`, `LOCALE`, `LANGUAGE`, `CATEGORY`, `CITY_COORDINATE`, `ADMIN_1_COUNTRY`, `COMPANY_DISPLAY_NAME`, `BASE_COMPENSATION_UNIT`. |

### `HistogramQuery` fields

| Field | Type | Description |
|---|---|---|
| `histogramQuery` | string | An expression specifies a histogram request against matching jobs for searches. See SearchJobsRequest.histogram_queries for details about syntax. |

### `HistogramQueryResult` fields

| Field | Type | Description |
|---|---|---|
| `histogram` | `map<string, string (int64)>` | A map from the values of the facet associated with distinct values to the number of matching entries with corresponding value. The key format is: \* (for string histogram) string values stored in the field. \* (for named numeric bucket) name specified in `bucket()` function, like for `bucket(0, MAX, "non-negative")`, the key will be `non-negative`. \* (for anonymous numeric bucket) range formatted as `-`, for example, `0-1000`, `MIN-0`, and `0-MAX`. |
| `histogramQuery` | string | Requested histogram expression. |

### `HistogramResult` fields

| Field | Type | Description |
|---|---|---|
| `searchType` | string enum | The Histogram search filters. Values: `SEARCH_TYPE_UNSPECIFIED`, `COMPANY_ID`, `EMPLOYMENT_TYPE`, `COMPANY_SIZE`, `DATE_PUBLISHED`, `EDUCATION_LEVEL`, `EXPERIENCE_LEVEL`, `ADMIN_1`, `COUNTRY`, `CITY`, `LOCALE`, `LANGUAGE`, `CATEGORY`, `CITY_COORDINATE`, `ADMIN_1_COUNTRY`, `COMPANY_DISPLAY_NAME`, `BASE_COMPENSATION_UNIT`. |
| `values` | `map<string, integer (int32)>` | A map from the values of field to the number of jobs with that value in this search result. Key: search type (filter names, such as the companyName). Values: the count of jobs that match the filter for this search. |

### `HistogramResults` fields

| Field | Type | Description |
|---|---|---|
| `compensationHistogramResults` | `array<CompensationHistogramResult>` | Specifies compensation field-based histogram results that match HistogramFacets.compensation_histogram_requests. |
| `customAttributeHistogramResults` | `array<CustomAttributeHistogramResult>` | Specifies histogram results for custom attributes that match HistogramFacets.custom_attribute_histogram_facets. |
| `simpleHistogramResults` | `array<HistogramResult>` | Specifies histogram results that matches HistogramFacets.simple_histogram_facets. |

### `Job` fields

| Field | Type | Description |
|---|---|---|
| `addresses` | `array<string>` | Strongly recommended for the best service experience. Location(s) where the employer is looking to hire for this job posting. Specifying the full street address(es) of the hiring location enables better API results, especially job searches by commute time. At most 50 locations are allowed for best search performance. If a job has more locations, it is suggested to split it into multiple jobs with unique requisition_ids (e.g. 'ReqA' becomes 'ReqA-1', 'ReqA-2', and so on.) as multiple jobs with the same company, language_code and requisition_id are not allowed. If the original requisition_id must be preserved, a custom field should be used for storage. It is also suggested to group the locations that close to each other in the same job for better search experience. Jobs with multiple addresses must have their addresses with the same LocationType to allow location filtering to work properly. (For example, a Job with addresses "1600 Amphitheatre Parkway, Mountain View, CA, USA" and "London, UK" may not have location filters applied correctly at search time since the first is a LocationType.STREET_ADDRESS and the second is a LocationType.LOCALITY.) If a job needs to have multiple addresses, it is suggested to split it into multiple jobs with same LocationTypes. The maximum number of allowed characters is 500. |
| `applicationInfo` | ApplicationInfo | Job application information. |
| `company` | string | Required. The resource name of the company listing the job. The format is "projects/{project_id}/tenants/{tenant_id}/companies/{company_id}". For example, "projects/foo/tenants/bar/companies/baz". |
| `companyDisplayName` | string | Output only. Display name of the company listing the job. |
| `compensationInfo` | CompensationInfo | Job compensation information (a.k.a. "pay rate") i.e., the compensation that will paid to the employee. |
| `customAttributes` | `map<string, CustomAttribute>` (definition for this version: [`CustomAttribute` (v4)](#customattribute)) | A map of fields to hold both filterable and non-filterable custom job attributes that are not covered by the provided structured fields. The keys of the map are strings up to 64 bytes and must match the pattern: `a-zA-Z*`. For example, key0LikeThis or KEY_1_LIKE_THIS. At most 100 filterable and at most 100 unfilterable keys are supported. For filterable `string_values`, across all keys at most 200 values are allowed, with each string no more than 255 characters. For unfilterable `string_values`, the maximum total size of `string_values` across all keys is 50KB. |
| `degreeTypes` | `array<string enum>` | The desired education degrees for the job, such as Bachelors, Masters. Values: `DEGREE_TYPE_UNSPECIFIED`, `PRIMARY_EDUCATION`, `LOWER_SECONDARY_EDUCATION`, `UPPER_SECONDARY_EDUCATION`, `ADULT_REMEDIAL_EDUCATION`, `ASSOCIATES_OR_EQUIVALENT`, `BACHELORS_OR_EQUIVALENT`, `MASTERS_OR_EQUIVALENT`, `DOCTORAL_OR_EQUIVALENT`. |
| `department` | string | The department or functional area within the company with the open position. The maximum number of allowed characters is 255. |
| `derivedInfo` | JobDerivedInfo | Output only. Derived details about the job posting. |
| `description` | string | Required. The description of the job, which typically includes a multi-paragraph description of the company and related information. Separate fields are provided on the job object for responsibilities, qualifications, and other job characteristics. Use of these separate job fields is recommended. This field accepts and sanitizes HTML input, and also accepts bold, italic, ordered list, and unordered list markup tags. The maximum number of allowed characters is 100,000. |
| `employmentTypes` | `array<string enum>` | The employment type(s) of a job, for example, full time or part time. Values: `EMPLOYMENT_TYPE_UNSPECIFIED`, `FULL_TIME`, `PART_TIME`, `CONTRACTOR`, `CONTRACT_TO_HIRE`, `TEMPORARY`, `INTERN`, `VOLUNTEER`, `PER_DIEM`, `FLY_IN_FLY_OUT`, `OTHER_EMPLOYMENT_TYPE`. |
| `incentives` | string | A description of bonus, commission, and other compensation incentives associated with the job not including salary or pay. The maximum number of allowed characters is 10,000. |
| `jobBenefits` | `array<string enum>` | The benefits included with the job. Values: `JOB_BENEFIT_UNSPECIFIED`, `CHILD_CARE`, `DENTAL`, `DOMESTIC_PARTNER`, `FLEXIBLE_HOURS`, `MEDICAL`, `LIFE_INSURANCE`, `PARENTAL_LEAVE`, `RETIREMENT_PLAN`, `SICK_DAYS`, `VACATION`, `VISION`. |
| `jobEndTime` | string (google-datetime) | The end timestamp of the job. Typically this field is used for contracting engagements. Invalid timestamps are ignored. |
| `jobLevel` | string enum | The experience level associated with the job, such as "Entry Level". Values: `JOB_LEVEL_UNSPECIFIED`, `ENTRY_LEVEL`, `EXPERIENCED`, `MANAGER`, `DIRECTOR`, `EXECUTIVE`. |
| `jobStartTime` | string (google-datetime) | The start timestamp of the job in UTC time zone. Typically this field is used for contracting engagements. Invalid timestamps are ignored. |
| `languageCode` | string | The language of the posting. This field is distinct from any requirements for fluency that are associated with the job. Language codes must be in BCP-47 format, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47){: class="external" target="\_blank" }. If this field is unspecified and Job.description is present, detected language code based on Job.description is assigned, otherwise defaults to 'en_US'. |
| `name` | string | Required during job update. The resource name for the job. This is generated by the service when a job is created. The format is "projects/{project_id}/tenants/{tenant_id}/jobs/{job_id}". For example, "projects/foo/tenants/bar/jobs/baz". Use of this field in job queries and API calls is preferred over the use of requisition_id since this value is unique. |
| `postingCreateTime` | string (google-datetime) | Output only. The timestamp when this job posting was created. |
| `postingExpireTime` | string (google-datetime) | Strongly recommended for the best service experience. The expiration timestamp of the job. After this timestamp, the job is marked as expired, and it no longer appears in search results. The expired job can't be listed by the ListJobs API, but it can be retrieved with the GetJob API or updated with the UpdateJob API or deleted with the DeleteJob API. An expired job can be updated and opened again by using a future expiration timestamp. Updating an expired job fails if there is another existing open job with same company, language_code and requisition_id. The expired jobs are retained in our system for 90 days. However, the overall expired job count cannot exceed 3 times the maximum number of open jobs over previous 7 days. If this threshold is exceeded, expired jobs are cleaned out in order of earliest expire time. Expired jobs are no longer accessible after they are cleaned out. Invalid timestamps are ignored, and treated as expire time not provided. If the timestamp is before the instant request is made, the job is treated as expired immediately on creation. This kind of job can not be updated. And when creating a job with past timestamp, the posting_publish_time must be set before posting_expire_time. The purpose of this feature is to allow other objects, such as ApplicationInfo, to refer a job that didn't exist in the system prior to becoming expired. If you want to modify a job that was expired on creation, delete it and create a new one. If this value isn't provided at the time of job creation or is invalid, the job posting expires after 30 days from the job's creation time. For example, if the job was created on 2017/01/01 13:00AM UTC with an unspecified expiration date, the job expires after 2017/01/31 13:00AM UTC. If this value isn't provided on job update, it depends on the field masks set by UpdateJobRequest.update_mask. If the field masks include job_end_time, or the masks are empty meaning that every field is updated, the job posting expires after 30 days from the job's last update time. Otherwise the expiration date isn't updated. |
| `postingPublishTime` | string (google-datetime) | The timestamp this job posting was most recently published. The default value is the time the request arrives at the server. Invalid timestamps are ignored. |
| `postingRegion` | string enum | The job PostingRegion (for example, state, country) throughout which the job is available. If this field is set, a LocationFilter in a search query within the job region finds this job posting if an exact location match isn't specified. If this field is set to PostingRegion.NATION or PostingRegion.ADMINISTRATIVE_AREA, setting job Job.addresses to the same location level as this field is strongly recommended. Values: `POSTING_REGION_UNSPECIFIED`, `ADMINISTRATIVE_AREA`, `NATION`, `TELECOMMUTE`. |
| `postingUpdateTime` | string (google-datetime) | Output only. The timestamp when this job posting was last updated. |
| `processingOptions` | ProcessingOptions | Options for job processing. |
| `promotionValue` | integer (int32) | A promotion value of the job, as determined by the client. The value determines the sort order of the jobs returned when searching for jobs using the featured jobs search call, with higher promotional values being returned first and ties being resolved by relevance sort. Only the jobs with a promotionValue >0 are returned in a FEATURED_JOB_SEARCH. Default value is 0, and negative values are treated as 0. |
| `qualifications` | string | A description of the qualifications required to perform the job. The use of this field is recommended as an alternative to using the more general description field. This field accepts and sanitizes HTML input, and also accepts bold, italic, ordered list, and unordered list markup tags. The maximum number of allowed characters is 10,000. |
| `requisitionId` | string | Required. The requisition ID, also referred to as the posting ID, is assigned by the client to identify a job. This field is intended to be used by clients for client identification and tracking of postings. A job isn't allowed to be created if there is another job with the same company, language_code and requisition_id. The maximum number of allowed characters is 255. |
| `responsibilities` | string | A description of job responsibilities. The use of this field is recommended as an alternative to using the more general description field. This field accepts and sanitizes HTML input, and also accepts bold, italic, ordered list, and unordered list markup tags. The maximum number of allowed characters is 10,000. |
| `title` | string | Required. The title of the job, such as "Software Engineer" The maximum number of allowed characters is 500. |
| `visibility` | string enum | Deprecated. The job is only visible to the owner. The visibility of the job. Defaults to Visibility.ACCOUNT_ONLY if not specified. Values: `VISIBILITY_UNSPECIFIED`, `ACCOUNT_ONLY`, `SHARED_WITH_GOOGLE`, `SHARED_WITH_PUBLIC`. |

### `Job` (v3) fields

| Field | Type | Description |
|---|---|---|
| `addresses` | `array<string>` | Optional but strongly recommended for the best service experience. Location(s) where the employer is looking to hire for this job posting. Specifying the full street address(es) of the hiring location enables better API results, especially job searches by commute time. At most 50 locations are allowed for best search performance. If a job has more locations, it is suggested to split it into multiple jobs with unique requisition_ids (e.g. 'ReqA' becomes 'ReqA-1', 'ReqA-2', etc.) as multiple jobs with the same company_name, language_code and requisition_id are not allowed. If the original requisition_id must be preserved, a custom field should be used for storage. It is also suggested to group the locations that close to each other in the same job for better search experience. Jobs with multiple addresses must have their addresses with the same LocationType to allow location filtering to work properly. (For example, a Job with addresses "1600 Amphitheatre Parkway, Mountain View, CA, USA" and "London, UK" may not have location filters applied correctly at search time since the first is a LocationType.STREET_ADDRESS and the second is a LocationType.LOCALITY.) If a job needs to have multiple addresses, it is suggested to split it into multiple jobs with same LocationTypes. The maximum number of allowed characters is 500. |
| `applicationInfo` | ApplicationInfo | Required. At least one field within ApplicationInfo must be specified. Job application information. |
| `companyDisplayName` | string | Output only. Display name of the company listing the job. |
| `companyName` | string | Required. The resource name of the company listing the job, such as "projects/api-test-project/companies/foo". |
| `compensationInfo` | CompensationInfo | Optional. Job compensation information. |
| `customAttributes` | `map<string, CustomAttribute>` (definition for this version: [`CustomAttribute` (v3, v3p1beta1)](#customattribute-v3)) | Optional. A map of fields to hold both filterable and non-filterable custom job attributes that are not covered by the provided structured fields. The keys of the map are strings up to 64 bytes and must match the pattern: a-zA-Z\*. For example, key0LikeThis or KEY_1_LIKE_THIS. At most 100 filterable and at most 100 unfilterable keys are supported. For filterable `string_values`, across all keys at most 200 values are allowed, with each string no more than 255 characters. For unfilterable `string_values`, the maximum total size of `string_values` across all keys is 50KB. |
| `degreeTypes` | `array<string enum>` | Optional. The desired education degrees for the job, such as Bachelors, Masters. Values: `DEGREE_TYPE_UNSPECIFIED`, `PRIMARY_EDUCATION`, `LOWER_SECONDARY_EDUCATION`, `UPPER_SECONDARY_EDUCATION`, `ADULT_REMEDIAL_EDUCATION`, `ASSOCIATES_OR_EQUIVALENT`, `BACHELORS_OR_EQUIVALENT`, `MASTERS_OR_EQUIVALENT`, `DOCTORAL_OR_EQUIVALENT`. |
| `department` | string | Optional. The department or functional area within the company with the open position. The maximum number of allowed characters is 255. |
| `derivedInfo` | JobDerivedInfo | Output only. Derived details about the job posting. |
| `description` | string | Required. The description of the job, which typically includes a multi-paragraph description of the company and related information. Separate fields are provided on the job object for responsibilities, qualifications, and other job characteristics. Use of these separate job fields is recommended. This field accepts and sanitizes HTML input, and also accepts bold, italic, ordered list, and unordered list markup tags. The maximum number of allowed characters is 100,000. |
| `employmentTypes` | `array<string enum>` | Optional. The employment type(s) of a job, for example, full time or part time. Values: `EMPLOYMENT_TYPE_UNSPECIFIED`, `FULL_TIME`, `PART_TIME`, `CONTRACTOR`, `CONTRACT_TO_HIRE`, `TEMPORARY`, `INTERN`, `VOLUNTEER`, `PER_DIEM`, `FLY_IN_FLY_OUT`, `OTHER_EMPLOYMENT_TYPE`. |
| `incentives` | string | Optional. A description of bonus, commission, and other compensation incentives associated with the job not including salary or pay. The maximum number of allowed characters is 10,000. |
| `jobBenefits` | `array<string enum>` | Optional. The benefits included with the job. Values: `JOB_BENEFIT_UNSPECIFIED`, `CHILD_CARE`, `DENTAL`, `DOMESTIC_PARTNER`, `FLEXIBLE_HOURS`, `MEDICAL`, `LIFE_INSURANCE`, `PARENTAL_LEAVE`, `RETIREMENT_PLAN`, `SICK_DAYS`, `VACATION`, `VISION`. |
| `jobEndTime` | string (google-datetime) | Optional. The end timestamp of the job. Typically this field is used for contracting engagements. Invalid timestamps are ignored. |
| `jobLevel` | string enum | Optional. The experience level associated with the job, such as "Entry Level". Values: `JOB_LEVEL_UNSPECIFIED`, `ENTRY_LEVEL`, `EXPERIENCED`, `MANAGER`, `DIRECTOR`, `EXECUTIVE`. |
| `jobStartTime` | string (google-datetime) | Optional. The start timestamp of the job in UTC time zone. Typically this field is used for contracting engagements. Invalid timestamps are ignored. |
| `languageCode` | string | Optional. The language of the posting. This field is distinct from any requirements for fluency that are associated with the job. Language codes must be in BCP-47 format, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47){: class="external" target="\_blank" }. If this field is unspecified and Job.description is present, detected language code based on Job.description is assigned, otherwise defaults to 'en_US'. |
| `name` | string | Required during job update. The resource name for the job. This is generated by the service when a job is created. The format is "projects/{project_id}/jobs/{job_id}", for example, "projects/api-test-project/jobs/1234". Use of this field in job queries and API calls is preferred over the use of requisition_id since this value is unique. |
| `postingCreateTime` | string (google-datetime) | Output only. The timestamp when this job posting was created. |
| `postingExpireTime` | string (google-datetime) | Optional but strongly recommended for the best service experience. The expiration timestamp of the job. After this timestamp, the job is marked as expired, and it no longer appears in search results. The expired job can't be deleted or listed by the DeleteJob and ListJobs APIs, but it can be retrieved with the GetJob API or updated with the UpdateJob API. An expired job can be updated and opened again by using a future expiration timestamp. Updating an expired job fails if there is another existing open job with same company_name, language_code and requisition_id. The expired jobs are retained in our system for 90 days. However, the overall expired job count cannot exceed 3 times the maximum of open jobs count over the past week, otherwise jobs with earlier expire time are cleaned first. Expired jobs are no longer accessible after they are cleaned out. Invalid timestamps are ignored, and treated as expire time not provided. Timestamp before the instant request is made is considered valid, the job will be treated as expired immediately. If this value is not provided at the time of job creation or is invalid, the job posting expires after 30 days from the job's creation time. For example, if the job was created on 2017/01/01 13:00AM UTC with an unspecified expiration date, the job expires after 2017/01/31 13:00AM UTC. If this value is not provided on job update, it depends on the field masks set by UpdateJobRequest.update_mask. If the field masks include expiry_time, or the masks are empty meaning that every field is updated, the job posting expires after 30 days from the job's last update time. Otherwise the expiration date isn't updated. |
| `postingPublishTime` | string (google-datetime) | Optional. The timestamp this job posting was most recently published. The default value is the time the request arrives at the server. Invalid timestamps are ignored. |
| `postingRegion` | string enum | Optional. The job PostingRegion (for example, state, country) throughout which the job is available. If this field is set, a LocationFilter in a search query within the job region finds this job posting if an exact location match isn't specified. If this field is set to PostingRegion.NATION or PostingRegion.ADMINISTRATIVE_AREA, setting job Job.addresses to the same location level as this field is strongly recommended. Values: `POSTING_REGION_UNSPECIFIED`, `ADMINISTRATIVE_AREA`, `NATION`, `TELECOMMUTE`. |
| `postingUpdateTime` | string (google-datetime) | Output only. The timestamp when this job posting was last updated. |
| `processingOptions` | ProcessingOptions | Optional. Options for job processing. |
| `promotionValue` | integer (int32) | Optional. A promotion value of the job, as determined by the client. The value determines the sort order of the jobs returned when searching for jobs using the featured jobs search call, with higher promotional values being returned first and ties being resolved by relevance sort. Only the jobs with a promotionValue >0 are returned in a FEATURED_JOB_SEARCH. Default value is 0, and negative values are treated as 0. |
| `qualifications` | string | Optional. A description of the qualifications required to perform the job. The use of this field is recommended as an alternative to using the more general description field. This field accepts and sanitizes HTML input, and also accepts bold, italic, ordered list, and unordered list markup tags. The maximum number of allowed characters is 10,000. |
| `requisitionId` | string | Required. The requisition ID, also referred to as the posting ID, assigned by the client to identify a job. This field is intended to be used by clients for client identification and tracking of postings. A job is not allowed to be created if there is another job with the same \[company_name\], language_code and requisition_id. The maximum number of allowed characters is 255. |
| `responsibilities` | string | Optional. A description of job responsibilities. The use of this field is recommended as an alternative to using the more general description field. This field accepts and sanitizes HTML input, and also accepts bold, italic, ordered list, and unordered list markup tags. The maximum number of allowed characters is 10,000. |
| `title` | string | Required. The title of the job, such as "Software Engineer" The maximum number of allowed characters is 500. |
| `visibility` | string enum | Deprecated. The job is only visible to the owner. The visibility of the job. Defaults to Visibility.ACCOUNT_ONLY if not specified. Values: `VISIBILITY_UNSPECIFIED`, `ACCOUNT_ONLY`, `SHARED_WITH_GOOGLE`, `SHARED_WITH_PUBLIC`. |

### `JobDerivedInfo` fields

| Field | Type | Description |
|---|---|---|
| `jobCategories` | `array<string enum>` | Job categories derived from Job.title and Job.description. Values: `JOB_CATEGORY_UNSPECIFIED`, `ACCOUNTING_AND_FINANCE`, `ADMINISTRATIVE_AND_OFFICE`, `ADVERTISING_AND_MARKETING`, `ANIMAL_CARE`, `ART_FASHION_AND_DESIGN`, `BUSINESS_OPERATIONS`, `CLEANING_AND_FACILITIES`, `COMPUTER_AND_IT`, `CONSTRUCTION`, `CUSTOMER_SERVICE`, `EDUCATION`, `ENTERTAINMENT_AND_TRAVEL`, `FARMING_AND_OUTDOORS`, `HEALTHCARE`, `HUMAN_RESOURCES`, `INSTALLATION_MAINTENANCE_AND_REPAIR`, `LEGAL`, `MANAGEMENT`, `MANUFACTURING_AND_WAREHOUSE`, `MEDIA_COMMUNICATIONS_AND_WRITING`, `OIL_GAS_AND_MINING`, `PERSONAL_CARE_AND_SERVICES`, `PROTECTIVE_SERVICES`, `REAL_ESTATE`, `RESTAURANT_AND_HOSPITALITY`, `SALES_AND_RETAIL`, `SCIENCE_AND_ENGINEERING`, `SOCIAL_SERVICES_AND_NON_PROFIT`, `SPORTS_FITNESS_AND_RECREATION`, `TRANSPORTATION_AND_LOGISTICS`. |
| `locations` | `array<Location>` (definitions by version: [`Location` (v4)](#location), [`Location` (v3, v3p1beta1)](#location-v3)) | Structured locations of the job, resolved from Job.addresses. locations are exactly matched to Job.addresses in the same order. |

### `JobEvent` fields

| Field | Type | Description |
|---|---|---|
| `jobs` | `array<string>` | Required. The job name(s) associated with this event. For example, if this is an impression event, this field contains the identifiers of all jobs shown to the job seeker. If this was a view event, this field contains the identifier of the viewed job. The format is "projects/{project_id}/tenants/{tenant_id}/jobs/{job_id}", for example, "projects/foo/tenants/bar/jobs/baz". |
| `type` | string enum | Required. The type of the event (see JobEventType). Values: `JOB_EVENT_TYPE_UNSPECIFIED`, `IMPRESSION`, `VIEW`, `VIEW_REDIRECT`, `APPLICATION_START`, `APPLICATION_FINISH`, `APPLICATION_QUICK_SUBMISSION`, `APPLICATION_REDIRECT`, `APPLICATION_START_FROM_SEARCH`, `APPLICATION_REDIRECT_FROM_SEARCH`, `APPLICATION_COMPANY_SUBMIT`, `BOOKMARK`, `NOTIFICATION`, `HIRED`, `SENT_CV`, `INTERVIEW_GRANTED`. |

### `JobEvent` (v3) fields

| Field | Type | Description |
|---|---|---|
| `jobs` | `array<string>` | Required. The job name(s) associated with this event. For example, if this is an impression event, this field contains the identifiers of all jobs shown to the job seeker. If this was a view event, this field contains the identifier of the viewed job. |
| `type` | string enum | Required. The type of the event (see JobEventType). Values: `JOB_EVENT_TYPE_UNSPECIFIED`, `IMPRESSION`, `VIEW`, `VIEW_REDIRECT`, `APPLICATION_START`, `APPLICATION_FINISH`, `APPLICATION_QUICK_SUBMISSION`, `APPLICATION_REDIRECT`, `APPLICATION_START_FROM_SEARCH`, `APPLICATION_REDIRECT_FROM_SEARCH`, `APPLICATION_COMPANY_SUBMIT`, `BOOKMARK`, `NOTIFICATION`, `HIRED`, `SENT_CV`, `INTERVIEW_GRANTED`, `NOT_INTERESTED`. |

### `JobQuery` fields

| Field | Type | Description |
|---|---|---|
| `commuteFilter` | CommuteFilter (definition for this version: [`CommuteFilter` (v4)](#commutefilter)) | Allows filtering jobs by commute time with different travel methods (for example, driving or public transit). Note: This only works when you specify a CommuteMethod. In this case, location_filters is ignored. Currently we don't support sorting by commute time. |
| `companies` | `array<string>` | This filter specifies the company entities to search against. If a value isn't specified, jobs are searched for against all companies. If multiple values are specified, jobs are searched against the companies specified. The format is "projects/{project_id}/tenants/{tenant_id}/companies/{company_id}". For example, "projects/foo/tenants/bar/companies/baz". At most 20 company filters are allowed. |
| `companyDisplayNames` | `array<string>` | This filter specifies the company Company.display_name of the jobs to search against. The company name must match the value exactly. Alternatively, the value being searched for can be wrapped in different match operators. `SUBSTRING_MATCH([value])` The company name must contain a case insensitive substring match of the value. Using this function may increase latency. Sample Value: `SUBSTRING_MATCH(google)` `MULTI_WORD_TOKEN_MATCH([value])` The value will be treated as a multi word token and the company name must contain a case insensitive match of the value. Using this function may increase latency. Sample Value: `MULTI_WORD_TOKEN_MATCH(google)` If a value isn't specified, jobs within the search results are associated with any company. If multiple values are specified, jobs within the search results may be associated with any of the specified companies. At most 20 company display name filters are allowed. |
| `compensationFilter` | CompensationFilter | This search filter is applied only to Job.compensation_info. For example, if the filter is specified as "Hourly job with per-hour compensation > $15", only jobs meeting these criteria are searched. If a filter isn't defined, all open jobs are searched. |
| `customAttributeFilter` | string | This filter specifies a structured syntax to match against the Job.custom_attributes marked as `filterable`. The syntax for this expression is a subset of SQL syntax. Supported operators are: `=`, `!=`, `<`, `<=`, `>`, and `>=` where the left of the operator is a custom field key and the right of the operator is a number or a quoted string. You must escape backslash (\\\\) and quote (\\") characters. Supported functions are `LOWER([field_name])` to perform a case insensitive match and `EMPTY([field_name])` to filter on the existence of a key. Boolean expressions (AND/OR/NOT) are supported up to 3 levels of nesting (for example, "((A AND B AND C) OR NOT D) AND E"), a maximum of 100 comparisons or functions are allowed in the expression. The expression must be < 10000 bytes in length. Sample Query: `(LOWER(driving_license)="class \"a\"" OR EMPTY(driving_license)) AND driving_years > 10` |
| `disableSpellCheck` | boolean | This flag controls the spell-check feature. If false, the service attempts to correct a misspelled query, for example, "enginee" is corrected to "engineer". Defaults to false: a spell check is performed. |
| `employmentTypes` | `array<string enum>` | The employment type filter specifies the employment type of jobs to search against, such as EmploymentType.FULL_TIME. If a value isn't specified, jobs in the search results includes any employment type. If multiple values are specified, jobs in the search results include any of the specified employment types. Values: `EMPLOYMENT_TYPE_UNSPECIFIED`, `FULL_TIME`, `PART_TIME`, `CONTRACTOR`, `CONTRACT_TO_HIRE`, `TEMPORARY`, `INTERN`, `VOLUNTEER`, `PER_DIEM`, `FLY_IN_FLY_OUT`, `OTHER_EMPLOYMENT_TYPE`. |
| `excludedJobs` | `array<string>` | This filter specifies a list of job names to be excluded during search. At most 400 excluded job names are allowed. |
| `jobCategories` | `array<string enum>` | The category filter specifies the categories of jobs to search against. See JobCategory for more information. If a value isn't specified, jobs from any category are searched against. If multiple values are specified, jobs from any of the specified categories are searched against. Values: `JOB_CATEGORY_UNSPECIFIED`, `ACCOUNTING_AND_FINANCE`, `ADMINISTRATIVE_AND_OFFICE`, `ADVERTISING_AND_MARKETING`, `ANIMAL_CARE`, `ART_FASHION_AND_DESIGN`, `BUSINESS_OPERATIONS`, `CLEANING_AND_FACILITIES`, `COMPUTER_AND_IT`, `CONSTRUCTION`, `CUSTOMER_SERVICE`, `EDUCATION`, `ENTERTAINMENT_AND_TRAVEL`, `FARMING_AND_OUTDOORS`, `HEALTHCARE`, `HUMAN_RESOURCES`, `INSTALLATION_MAINTENANCE_AND_REPAIR`, `LEGAL`, `MANAGEMENT`, `MANUFACTURING_AND_WAREHOUSE`, `MEDIA_COMMUNICATIONS_AND_WRITING`, `OIL_GAS_AND_MINING`, `PERSONAL_CARE_AND_SERVICES`, `PROTECTIVE_SERVICES`, `REAL_ESTATE`, `RESTAURANT_AND_HOSPITALITY`, `SALES_AND_RETAIL`, `SCIENCE_AND_ENGINEERING`, `SOCIAL_SERVICES_AND_NON_PROFIT`, `SPORTS_FITNESS_AND_RECREATION`, `TRANSPORTATION_AND_LOGISTICS`. |
| `languageCodes` | `array<string>` | This filter specifies the locale of jobs to search against, for example, "en-US". If a value isn't specified, the search results can contain jobs in any locale. Language codes should be in BCP-47 format, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47). At most 10 language code filters are allowed. |
| `locationFilters` | `array<LocationFilter>` | The location filter specifies geo-regions containing the jobs to search against. See LocationFilter for more information. If a location value isn't specified, jobs fitting the other search criteria are retrieved regardless of where they're located. If multiple values are specified, jobs are retrieved from any of the specified locations. If different values are specified for the LocationFilter.distance_in_miles parameter, the maximum provided distance is used for all locations. At most 5 location filters are allowed. |
| `publishTimeRange` | TimestampRange | Jobs published within a range specified by this filter are searched against. |
| `query` | string | The query string that matches against the job title, description, and location fields. The maximum number of allowed characters is 255. |
| `queryLanguageCode` | string | The language code of query. For example, "en-US". This field helps to better interpret the query. If a value isn't specified, the query language code is automatically detected, which may not be accurate. Language code should be in BCP-47 format, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47). |

### `JobQuery` (v3) fields

| Field | Type | Description |
|---|---|---|
| `commuteFilter` | CommuteFilter (definition for this version: [`CommuteFilter` (v3)](#commutefilter-v3)) | Optional. Allows filtering jobs by commute time with different travel methods (for example, driving or public transit). Note: This only works with COMMUTE MODE. When specified, \[JobQuery.location_filters\] is ignored. Currently we don't support sorting by commute time. |
| `companyDisplayNames` | `array<string>` | Optional. This filter specifies the company Company.display_name of the jobs to search against. The company name must match the value exactly. Alternatively, the value being searched for can be wrapped in different match operators. `SUBSTRING_MATCH([value])` The company name must contain a case insensitive substring match of the value. Using this function may increase latency. Sample Value: `SUBSTRING_MATCH(google)` `MULTI_WORD_TOKEN_MATCH([value])` The value will be treated as a multi word token and the company name must contain a case insensitive match of the value. Using this function may increase latency. Sample Value: `MULTI_WORD_TOKEN_MATCH(google)` If a value isn't specified, jobs within the search results are associated with any company. If multiple values are specified, jobs within the search results may be associated with any of the specified companies. At most 20 company display name filters are allowed. |
| `companyNames` | `array<string>` | Optional. This filter specifies the company entities to search against. If a value isn't specified, jobs are searched for against all companies. If multiple values are specified, jobs are searched against the companies specified. The format is "projects/{project_id}/companies/{company_id}", for example, "projects/api-test-project/companies/foo". At most 20 company filters are allowed. |
| `compensationFilter` | CompensationFilter | Optional. This search filter is applied only to Job.compensation_info. For example, if the filter is specified as "Hourly job with per-hour compensation > $15", only jobs meeting these criteria are searched. If a filter isn't defined, all open jobs are searched. |
| `customAttributeFilter` | string | Optional. This filter specifies a structured syntax to match against the Job.custom_attributes marked as `filterable`. The syntax for this expression is a subset of SQL syntax. Supported operators are: `=`, `!=`, `<`, `<=`, `>`, and `>=` where the left of the operator is a custom field key and the right of the operator is a number or a quoted string. You must escape backslash (\\\\) and quote (\\") characters. Supported functions are `LOWER([field_name])` to perform a case insensitive match and `EMPTY([field_name])` to filter on the existence of a key. Boolean expressions (AND/OR/NOT) are supported up to 3 levels of nesting (for example, "((A AND B AND C) OR NOT D) AND E"), a maximum of 100 comparisons or functions are allowed in the expression. The expression must be < 10000 bytes in length. Sample Query: `(LOWER(driving_license)="class \"a\"" OR EMPTY(driving_license)) AND driving_years > 10` |
| `disableSpellCheck` | boolean | Optional. This flag controls the spell-check feature. If false, the service attempts to correct a misspelled query, for example, "enginee" is corrected to "engineer". Defaults to false: a spell check is performed. |
| `employmentTypes` | `array<string enum>` | Optional. The employment type filter specifies the employment type of jobs to search against, such as EmploymentType.FULL_TIME. If a value is not specified, jobs in the search results includes any employment type. If multiple values are specified, jobs in the search results include any of the specified employment types. Values: `EMPLOYMENT_TYPE_UNSPECIFIED`, `FULL_TIME`, `PART_TIME`, `CONTRACTOR`, `CONTRACT_TO_HIRE`, `TEMPORARY`, `INTERN`, `VOLUNTEER`, `PER_DIEM`, `FLY_IN_FLY_OUT`, `OTHER_EMPLOYMENT_TYPE`. |
| `jobCategories` | `array<string enum>` | Optional. The category filter specifies the categories of jobs to search against. See Category for more information. If a value is not specified, jobs from any category are searched against. If multiple values are specified, jobs from any of the specified categories are searched against. Values: `JOB_CATEGORY_UNSPECIFIED`, `ACCOUNTING_AND_FINANCE`, `ADMINISTRATIVE_AND_OFFICE`, `ADVERTISING_AND_MARKETING`, `ANIMAL_CARE`, `ART_FASHION_AND_DESIGN`, `BUSINESS_OPERATIONS`, `CLEANING_AND_FACILITIES`, `COMPUTER_AND_IT`, `CONSTRUCTION`, `CUSTOMER_SERVICE`, `EDUCATION`, `ENTERTAINMENT_AND_TRAVEL`, `FARMING_AND_OUTDOORS`, `HEALTHCARE`, `HUMAN_RESOURCES`, `INSTALLATION_MAINTENANCE_AND_REPAIR`, `LEGAL`, `MANAGEMENT`, `MANUFACTURING_AND_WAREHOUSE`, `MEDIA_COMMUNICATIONS_AND_WRITING`, `OIL_GAS_AND_MINING`, `PERSONAL_CARE_AND_SERVICES`, `PROTECTIVE_SERVICES`, `REAL_ESTATE`, `RESTAURANT_AND_HOSPITALITY`, `SALES_AND_RETAIL`, `SCIENCE_AND_ENGINEERING`, `SOCIAL_SERVICES_AND_NON_PROFIT`, `SPORTS_FITNESS_AND_RECREATION`, `TRANSPORTATION_AND_LOGISTICS`. |
| `languageCodes` | `array<string>` | Optional. This filter specifies the locale of jobs to search against, for example, "en-US". If a value isn't specified, the search results can contain jobs in any locale. Language codes should be in BCP-47 format, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47). At most 10 language code filters are allowed. |
| `locationFilters` | `array<LocationFilter>` | Optional. The location filter specifies geo-regions containing the jobs to search against. See LocationFilter for more information. If a location value isn't specified, jobs fitting the other search criteria are retrieved regardless of where they're located. If multiple values are specified, jobs are retrieved from any of the specified locations. If different values are specified for the LocationFilter.distance_in_miles parameter, the maximum provided distance is used for all locations. At most 5 location filters are allowed. |
| `publishTimeRange` | TimestampRange | Optional. Jobs published within a range specified by this filter are searched against. |
| `query` | string | Optional. The query string that matches against the job title, description, and location fields. The maximum number of allowed characters is 255. |
| `queryLanguageCode` | string | The language code of query. For example, "en-US". This field helps to better interpret the query. If a value isn't specified, the query language code is automatically detected, which may not be accurate. Language code should be in BCP-47 format, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47). |

### `JobQuery` (v3p1beta1) fields

| Field | Type | Description |
|---|---|---|
| `commuteFilter` | CommuteFilter (definition for this version: [`CommuteFilter` (v3p1beta1)](#commutefilter-v3p1beta1)) | Optional. Allows filtering jobs by commute time with different travel methods (for example, driving or public transit). Note: This only works with COMMUTE MODE. When specified, \[JobQuery.location_filters\] is ignored. Currently we don't support sorting by commute time. |
| `companyDisplayNames` | `array<string>` | Optional. This filter specifies the company Company.display_name of the jobs to search against. The company name must match the value exactly. Alternatively, the value being searched for can be wrapped in different match operators. `SUBSTRING_MATCH([value])` The company name must contain a case insensitive substring match of the value. Using this function may increase latency. Sample Value: `SUBSTRING_MATCH(google)` `MULTI_WORD_TOKEN_MATCH([value])` The value will be treated as a multi word token and the company name must contain a case insensitive match of the value. Using this function may increase latency. Sample Value: `MULTI_WORD_TOKEN_MATCH(google)` If a value isn't specified, jobs within the search results are associated with any company. If multiple values are specified, jobs within the search results may be associated with any of the specified companies. At most 20 company display name filters are allowed. |
| `companyNames` | `array<string>` | Optional. This filter specifies the company entities to search against. If a value isn't specified, jobs are searched for against all companies. If multiple values are specified, jobs are searched against the companies specified. The format is "projects/{project_id}/companies/{company_id}", for example, "projects/api-test-project/companies/foo". At most 20 company filters are allowed. |
| `compensationFilter` | CompensationFilter | Optional. This search filter is applied only to Job.compensation_info. For example, if the filter is specified as "Hourly job with per-hour compensation > $15", only jobs meeting these criteria are searched. If a filter isn't defined, all open jobs are searched. |
| `customAttributeFilter` | string | Optional. This filter specifies a structured syntax to match against the Job.custom_attributes marked as `filterable`. The syntax for this expression is a subset of SQL syntax. Supported operators are: `=`, `!=`, `<`, `<=`, `>`, and `>=` where the left of the operator is a custom field key and the right of the operator is a number or a quoted string. You must escape backslash (\\\\) and quote (\\") characters. Supported functions are `LOWER([field_name])` to perform a case insensitive match and `EMPTY([field_name])` to filter on the existence of a key. Boolean expressions (AND/OR/NOT) are supported up to 3 levels of nesting (for example, "((A AND B AND C) OR NOT D) AND E"), a maximum of 100 comparisons or functions are allowed in the expression. The expression must be < 10000 bytes in length. Sample Query: `(LOWER(driving_license)="class \"a\"" OR EMPTY(driving_license)) AND driving_years > 10` |
| `disableSpellCheck` | boolean | Optional. This flag controls the spell-check feature. If false, the service attempts to correct a misspelled query, for example, "enginee" is corrected to "engineer". Defaults to false: a spell check is performed. |
| `employmentTypes` | `array<string enum>` | Optional. The employment type filter specifies the employment type of jobs to search against, such as EmploymentType.FULL_TIME. If a value is not specified, jobs in the search results includes any employment type. If multiple values are specified, jobs in the search results include any of the specified employment types. Values: `EMPLOYMENT_TYPE_UNSPECIFIED`, `FULL_TIME`, `PART_TIME`, `CONTRACTOR`, `CONTRACT_TO_HIRE`, `TEMPORARY`, `INTERN`, `VOLUNTEER`, `PER_DIEM`, `FLY_IN_FLY_OUT`, `OTHER_EMPLOYMENT_TYPE`. |
| `excludedJobs` | `array<string>` | Optional. This filter specifies a list of job names to be excluded during search. At most 400 excluded job names are allowed. |
| `jobCategories` | `array<string enum>` | Optional. The category filter specifies the categories of jobs to search against. See Category for more information. If a value is not specified, jobs from any category are searched against. If multiple values are specified, jobs from any of the specified categories are searched against. Values: `JOB_CATEGORY_UNSPECIFIED`, `ACCOUNTING_AND_FINANCE`, `ADMINISTRATIVE_AND_OFFICE`, `ADVERTISING_AND_MARKETING`, `ANIMAL_CARE`, `ART_FASHION_AND_DESIGN`, `BUSINESS_OPERATIONS`, `CLEANING_AND_FACILITIES`, `COMPUTER_AND_IT`, `CONSTRUCTION`, `CUSTOMER_SERVICE`, `EDUCATION`, `ENTERTAINMENT_AND_TRAVEL`, `FARMING_AND_OUTDOORS`, `HEALTHCARE`, `HUMAN_RESOURCES`, `INSTALLATION_MAINTENANCE_AND_REPAIR`, `LEGAL`, `MANAGEMENT`, `MANUFACTURING_AND_WAREHOUSE`, `MEDIA_COMMUNICATIONS_AND_WRITING`, `OIL_GAS_AND_MINING`, `PERSONAL_CARE_AND_SERVICES`, `PROTECTIVE_SERVICES`, `REAL_ESTATE`, `RESTAURANT_AND_HOSPITALITY`, `SALES_AND_RETAIL`, `SCIENCE_AND_ENGINEERING`, `SOCIAL_SERVICES_AND_NON_PROFIT`, `SPORTS_FITNESS_AND_RECREATION`, `TRANSPORTATION_AND_LOGISTICS`. |
| `languageCodes` | `array<string>` | Optional. This filter specifies the locale of jobs to search against, for example, "en-US". If a value isn't specified, the search results can contain jobs in any locale. Language codes should be in BCP-47 format, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47). At most 10 language code filters are allowed. |
| `locationFilters` | `array<LocationFilter>` | Optional. The location filter specifies geo-regions containing the jobs to search against. See LocationFilter for more information. If a location value isn't specified, jobs fitting the other search criteria are retrieved regardless of where they're located. If multiple values are specified, jobs are retrieved from any of the specified locations. If different values are specified for the LocationFilter.distance_in_miles parameter, the maximum provided distance is used for all locations. At most 5 location filters are allowed. |
| `publishTimeRange` | TimestampRange | Optional. Jobs published within a range specified by this filter are searched against. |
| `query` | string | Optional. The query string that matches against the job title, description, and location fields. The maximum number of allowed characters is 255. |
| `queryLanguageCode` | string | The language code of query. For example, "en-US". This field helps to better interpret the query. If a value isn't specified, the query language code is automatically detected, which may not be accurate. Language code should be in BCP-47 format, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47). |

### `JobResult` fields

| Field | Type | Description |
|---|---|---|
| `job` | Job (definition for this version: [`Job` (v4)](#job)) | Here Job only contains basic information including name, company, language_code and requisition_id, use getJob method to retrieve detailed information of the created/updated job. |
| `status` | Status | The status of the job processed. This field is populated if the processing of the job fails. |

### `LatLng` fields

| Field | Type | Description |
|---|---|---|
| `latitude` | number (double) | The latitude in degrees. It must be in the range \[-90.0, +90.0\]. |
| `longitude` | number (double) | The longitude in degrees. It must be in the range \[-180.0, +180.0\]. |

### `ListCompaniesResponse` fields

| Field | Type | Description |
|---|---|---|
| `companies` | `array<Company>` | Companies for the current client. |
| `metadata` | ResponseMetadata | Additional information for the API invocation, such as the request tracking id. |
| `nextPageToken` | string | A token to retrieve the next page of results. |

### `ListJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobs` | `array<Job>` (definitions by version: [`Job` (v4)](#job), [`Job` (v3, v3p1beta1)](#job-v3)) | The Jobs for a given company. The maximum number of items returned is based on the limit field provided in the request. |
| `metadata` | ResponseMetadata | Additional information for the API invocation, such as the request tracking id. |
| `nextPageToken` | string | A token to retrieve the next page of results. |

### `ListTenantsResponse` fields

| Field | Type | Description |
|---|---|---|
| `metadata` | ResponseMetadata | Additional information for the API invocation, such as the request tracking id. |
| `nextPageToken` | string | A token to retrieve the next page of results. |
| `tenants` | `array<Tenant>` | Tenants for the current client. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `latLng` | LatLng | An object representing a latitude/longitude pair. |
| `locationType` | string enum | The type of a location, which corresponds to the address lines field of google.type.PostalAddress. For example, "Downtown, Atlanta, GA, USA" has a type of LocationType.NEIGHBORHOOD, and "Kansas City, KS, USA" has a type of LocationType.LOCALITY. Values: `LOCATION_TYPE_UNSPECIFIED`, `COUNTRY`, `ADMINISTRATIVE_AREA`, `SUB_ADMINISTRATIVE_AREA`, `LOCALITY`, `POSTAL_CODE`, `SUB_LOCALITY`, `SUB_LOCALITY_1`, `SUB_LOCALITY_2`, `NEIGHBORHOOD`, `STREET_ADDRESS`. |
| `postalAddress` | PostalAddress | Postal address of the location that includes human readable information, such as postal delivery and payments addresses. Given a postal address, a postal service can deliver items to a premises, P.O. Box, or other delivery location. |
| `radiusMiles` | number (double) | Radius in miles of the job location. This value is derived from the location bounding box in which a circle with the specified radius centered from google.type.LatLng covers the area associated with the job location. For example, currently, "Mountain View, CA, USA" has a radius of 6.17 miles. |

### `Location` (v3) fields

| Field | Type | Description |
|---|---|---|
| `latLng` | LatLng | An object representing a latitude/longitude pair. |
| `locationType` | string enum | The type of a location, which corresponds to the address lines field of PostalAddress. For example, "Downtown, Atlanta, GA, USA" has a type of LocationType#NEIGHBORHOOD, and "Kansas City, KS, USA" has a type of LocationType#LOCALITY. Values: `LOCATION_TYPE_UNSPECIFIED`, `COUNTRY`, `ADMINISTRATIVE_AREA`, `SUB_ADMINISTRATIVE_AREA`, `LOCALITY`, `POSTAL_CODE`, `SUB_LOCALITY`, `SUB_LOCALITY_1`, `SUB_LOCALITY_2`, `NEIGHBORHOOD`, `STREET_ADDRESS`. |
| `postalAddress` | PostalAddress | Postal address of the location that includes human readable information, such as postal delivery and payments addresses. Given a postal address, a postal service can deliver items to a premises, P.O. Box, or other delivery location. |
| `radiusInMiles` | number (double) | Radius in miles of the job location. This value is derived from the location bounding box in which a circle with the specified radius centered from LatLng covers the area associated with the job location. For example, currently, "Mountain View, CA, USA" has a radius of 6.17 miles. |

### `LocationFilter` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | The address name, such as "Mountain View" or "Bay Area". |
| `distanceInMiles` | number (double) | The distance_in_miles is applied when the location being searched for is identified as a city or smaller. This field is ignored if the location being searched for is a state or larger. |
| `latLng` | LatLng | The latitude and longitude of the geographic center to search from. This field is ignored if `address` is provided. |
| `regionCode` | string | CLDR region code of the country/region. This field may be used in two ways: 1) If telecommute preference is not set, this field is used address ambiguity of the user-input address. For example, "Liverpool" may refer to "Liverpool, NY, US" or "Liverpool, UK". This region code biases the address resolution toward a specific country or territory. If this field is not set, address resolution is biased toward the United States by default. 2) If telecommute preference is set to TELECOMMUTE_ALLOWED, the telecommute location filter will be limited to the region specified in this field. If this field is not set, the telecommute job locations will not be See https://unicode-org.github.io/cldr-staging/charts/latest/supplemental/territory_information.html for details. Example: "CH" for Switzerland. |
| `telecommutePreference` | string enum | Allows the client to return jobs without a set location, specifically, telecommuting jobs (telecommuting is considered by the service as a special location). Job.posting_region indicates if a job permits telecommuting. If this field is set to TelecommutePreference.TELECOMMUTE_ALLOWED, telecommuting jobs are searched, and address and lat_lng are ignored. If not set or set to TelecommutePreference.TELECOMMUTE_EXCLUDED, the telecommute status of the jobs is ignored. Jobs that have PostingRegion.TELECOMMUTE and have additional Job.addresses may still be matched based on other location filters using address or lat_lng. This filter can be used by itself to search exclusively for telecommuting jobs, or it can be combined with another location filter to search for a combination of job locations, such as "Mountain View" or "telecommuting" jobs. However, when used in combination with other location filters, telecommuting jobs can be treated as less relevant than other jobs in the search response. This field is only used for job search requests. Values: `TELECOMMUTE_PREFERENCE_UNSPECIFIED`, `TELECOMMUTE_EXCLUDED` (deprecated, see Notes), `TELECOMMUTE_ALLOWED`, `TELECOMMUTE_JOBS_EXCLUDED`. |

### `MatchingJob` fields

| Field | Type | Description |
|---|---|---|
| `commuteInfo` | CommuteInfo | Commute information which is generated based on specified CommuteFilter. |
| `job` | Job (definitions by version: [`Job` (v4)](#job), [`Job` (v3, v3p1beta1)](#job-v3)) | Job resource that matches the specified SearchJobsRequest. |
| `jobSummary` | string | A summary of the job with core information that's displayed on the search results listing page. |
| `jobTitleSnippet` | string | Contains snippets of text from the Job.title field most closely matching a search query's keywords, if available. The matching query keywords are enclosed in HTML bold tags. |
| `searchTextSnippet` | string | Contains snippets of text from the Job.description and similar fields that most closely match a search query's keywords, if available. All HTML tags in the original fields are stripped when returned in this field, and matching query keywords are enclosed in HTML bold tags. |

### `Money` fields

| Field | Type | Description |
|---|---|---|
| `currencyCode` | string | The three-letter currency code defined in ISO 4217. |
| `nanos` | integer (int32) | Number of nano (10^-9) units of the amount. The value must be between -999,999,999 and +999,999,999 inclusive. If `units` is positive, `nanos` must be positive or zero. If `units` is zero, `nanos` can be positive, zero, or negative. If `units` is negative, `nanos` must be negative or zero. For example $-1.75 is represented as `units`=-1 and `nanos`=-750,000,000. |
| `units` | string (int64) | The whole units of the amount. For example if `currencyCode` is `"USD"`, then 1 unit is one US dollar. |

### `NumericBucketingOption` fields

| Field | Type | Description |
|---|---|---|
| `bucketBounds` | `array<number (double)>` | Required. Two adjacent values form a histogram bucket. Values should be in ascending order. For example, if \[5, 10, 15\] are provided, four buckets are created: (-inf, 5), 5, 10), \[10, 15), \[15, inf). At most 20 \[buckets_bound is supported. |
| `requiresMinMax` | boolean | Optional. If set to true, the histogram result includes minimum/maximum value of the numeric field. |

### `NumericBucketingResult` fields

| Field | Type | Description |
|---|---|---|
| `counts` | `array<BucketizedCount>` | Count within each bucket. Its size is the length of NumericBucketingOption.bucket_bounds plus 1. |
| `maxValue` | number (double) | Stores the maximum value of the numeric field. Is populated only if \[NumericBucketingOption.requires_min_max\] is set to true. |
| `minValue` | number (double) | Stores the minimum value of the numeric field. Will be populated only if \[NumericBucketingOption.requires_min_max\] is set to true. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `PostalAddress` fields

| Field | Type | Description |
|---|---|---|
| `addressLines` | `array<string>` | Unstructured address lines describing the lower levels of an address. Because values in `address_lines` do not have type information and may sometimes contain multiple values in a single field (for example, "Austin, TX"), it is important that the line order is clear. The order of address lines should be "envelope order" for the country or region of the address. In places where this can vary (for example, Japan), `address_language` is used to make it explicit (for example, "ja" for large-to-small ordering and "ja-Latn" or "en" for small-to-large). In this way, the most specific line of an address can be selected based on the language. The minimum permitted structural representation of an address consists of a `region_code` with all remaining information placed in the `address_lines`. It would be possible to format such an address very approximately without geocoding, but no semantic reasoning could be made about any of the address components until it was at least partially resolved. Creating an address only containing a `region_code` and `address_lines` and then geocoding is the recommended way to handle completely unstructured addresses (as opposed to guessing which parts of the address should be localities or administrative areas). |
| `administrativeArea` | string | Optional. Highest administrative subdivision which is used for postal addresses of a country or region. For example, this can be a state, a province, an oblast, or a prefecture. For Spain, this is the province and not the autonomous community (for example, "Barcelona" and not "Catalonia"). Many countries don't use an administrative area in postal addresses. For example, in Switzerland, this should be left unpopulated. |
| `languageCode` | string | Optional. BCP-47 language code of the contents of this address (if known). This is often the UI language of the input form or is expected to match one of the languages used in the address' country/region, or their transliterated equivalents. This can affect formatting in certain countries, but is not critical to the correctness of the data and will never affect any validation or other non-formatting related operations. If this value is not known, it should be omitted (rather than specifying a possibly incorrect default). Examples: "zh-Hant", "ja", "ja-Latn", "en". |
| `locality` | string | Optional. Generally refers to the city or town portion of the address. Examples: US city, IT comune, UK post town. In regions of the world where localities are not well defined or do not fit into this structure well, leave `locality` empty and use `address_lines`. |
| `organization` | string | Optional. The name of the organization at the address. |
| `postalCode` | string | Optional. Postal code of the address. Not all countries use or require postal codes to be present, but where they are used, they may trigger additional validation with other parts of the address (for example, state or zip code validation in the United States). |
| `recipients` | `array<string>` | Optional. The recipient at the address. This field may, under certain circumstances, contain multiline information. For example, it might contain "care of" information. |
| `regionCode` | string | Required. CLDR region code of the country/region of the address. This is never inferred and it is up to the user to ensure the value is correct. See https://cldr.unicode.org/ and https://www.unicode.org/cldr/charts/30/supplemental/territory_information.html for details. Example: "CH" for Switzerland. |
| `revision` | integer (int32) | The schema revision of the `PostalAddress`. This must be set to 0, which is the latest revision. All new revisions \*\*must\*\* be backward compatible with old revisions. |
| `sortingCode` | string | Optional. Additional, country-specific, sorting code. This is not used in most regions. Where it is used, the value is either a string like "CEDEX", optionally followed by a number (for example, "CEDEX 7"), or just a number alone, representing the "sector code" (Jamaica), "delivery area indicator" (Malawi) or "post office indicator" (Côte d'Ivoire). |
| `sublocality` | string | Optional. Sublocality of the address. For example, this can be a neighborhood, borough, or district. |

### `ProcessingOptions` fields

| Field | Type | Description |
|---|---|---|
| `disableStreetAddressResolution` | boolean | If set to `true`, the service does not attempt to resolve a more precise address for the job. |
| `htmlSanitization` | string enum | Option for job HTML content sanitization. Applied fields are: \* description \* applicationInfo.instruction \* incentives \* qualifications \* responsibilities HTML tags in these fields may be stripped if sanitiazation isn't disabled. Defaults to HtmlSanitization.SIMPLE_FORMATTING_ONLY. Values: `HTML_SANITIZATION_UNSPECIFIED`, `HTML_SANITIZATION_DISABLED`, `SIMPLE_FORMATTING_ONLY`. |

### `RequestMetadata` fields

| Field | Type | Description |
|---|---|---|
| `allowMissingIds` | boolean | Only set when any of domain, session_id and user_id isn't available for some reason. It is highly recommended not to set this field and provide accurate domain, session_id and user_id for the best service experience. |
| `deviceInfo` | DeviceInfo | The type of device used by the job seeker at the time of the call to the service. |
| `domain` | string | Required if allow_missing_ids is unset or `false`. The client-defined scope or source of the service call, which typically is the domain on which the service has been implemented and is currently being run. For example, if the service is being run by client \*Foo, Inc.\*, on job board www.foo.com and career site www.bar.com, then this field is set to "foo.com" for use on the job board, and "bar.com" for use on the career site. Note that any improvements to the model for a particular tenant site rely on this field being set correctly to a unique domain. The maximum number of allowed characters is 255. |
| `sessionId` | string | Required if allow_missing_ids is unset or `false`. A unique session identification string. A session is defined as the duration of an end user's interaction with the service over a certain period. Obfuscate this field for privacy concerns before providing it to the service. Note that any improvements to the model for a particular tenant site rely on this field being set correctly to a unique session ID. The maximum number of allowed characters is 255. |
| `userId` | string | Required if allow_missing_ids is unset or `false`. A unique user identification string, as determined by the client. To have the strongest positive impact on search quality make sure the client-level is unique. Obfuscate this field for privacy concerns before providing it to the service. Note that any improvements to the model for a particular tenant site rely on this field being set correctly to a unique user ID. The maximum number of allowed characters is 255. |

### `RequestMetadata` (v3) fields

| Field | Type | Description |
|---|---|---|
| `deviceInfo` | DeviceInfo | Optional. The type of device used by the job seeker at the time of the call to the service. |
| `domain` | string | Required. The client-defined scope or source of the service call, which typically is the domain on which the service has been implemented and is currently being run. For example, if the service is being run by client \*Foo, Inc.\*, on job board www.foo.com and career site www.bar.com, then this field is set to "foo.com" for use on the job board, and "bar.com" for use on the career site. If this field isn't available for some reason, send "UNKNOWN". Any improvements to the model for a particular tenant site rely on this field being set correctly to a domain. The maximum number of allowed characters is 255. |
| `sessionId` | string | Required. A unique session identification string. A session is defined as the duration of an end user's interaction with the service over a certain period. Obfuscate this field for privacy concerns before providing it to the service. If this field is not available for some reason, send "UNKNOWN". Note that any improvements to the model for a particular tenant site, rely on this field being set correctly to some unique session_id. The maximum number of allowed characters is 255. |
| `userId` | string | Required. A unique user identification string, as determined by the client. To have the strongest positive impact on search quality make sure the client-level is unique. Obfuscate this field for privacy concerns before providing it to the service. If this field is not available for some reason, send "UNKNOWN". Note that any improvements to the model for a particular tenant site, rely on this field being set correctly to a unique user_id. The maximum number of allowed characters is 255. |

### `ResponseMetadata` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | A unique id associated with this call. This id is logged for tracking purposes. |

### `SearchJobsRequest` fields

| Field | Type | Description |
|---|---|---|
| `customRankingInfo` | CustomRankingInfo | Controls over how job documents get ranked on top of existing relevance score (determined by API algorithm). |
| `disableKeywordMatch` | boolean | This field is deprecated. Please use SearchJobsRequest.keyword_match_mode going forward. To migrate, disable_keyword_match set to false maps to KeywordMatchMode.KEYWORD_MATCH_ALL, and disable_keyword_match set to true maps to KeywordMatchMode.KEYWORD_MATCH_DISABLED. If SearchJobsRequest.keyword_match_mode is set, this field is ignored. Controls whether to disable exact keyword match on Job.title, Job.description, Job.company_display_name, Job.addresses, Job.qualifications. When disable keyword match is turned off, a keyword match returns jobs that do not match given category filters when there are matching keywords. For example, for the query "program manager," a result is returned even if the job posting has the title "software developer," which doesn't fall into "program manager" ontology, but does have "program manager" appearing in its description. For queries like "cloud" that don't contain title or location specific ontology, jobs with "cloud" keyword matches are returned regardless of this flag's value. Use Company.keyword_searchable_job_custom_attributes if company-specific globally matched custom field/attribute string values are needed. Enabling keyword match improves recall of subsequent search requests. Defaults to false. REST JSON field name of the replacement (a separate field with its own type; see its row): `keywordMatchMode` (`keyword_match_mode` in the description). |
| `diversificationLevel` | string enum | Controls whether highly similar jobs are returned next to each other in the search results. Jobs are identified as highly similar based on their titles, job categories, and locations. Highly similar results are clustered so that only one representative job of the cluster is displayed to the job seeker higher up in the results, with the other jobs being displayed lower down in the results. Defaults to DiversificationLevel.SIMPLE if no value is specified. Values: `DIVERSIFICATION_LEVEL_UNSPECIFIED`, `DISABLED`, `SIMPLE`, `ONE_PER_COMPANY`, `TWO_PER_COMPANY`, `MAX_THREE_PER_COMPANY`, `DIVERSIFY_BY_LOOSER_SIMILARITY`. |
| `enableBroadening` | boolean | Controls whether to broaden the search when it produces sparse results. Broadened queries append results to the end of the matching results list. Defaults to false. |
| `histogramQueries` | `array<HistogramQuery>` | An expression specifies a histogram request against matching jobs. Expression syntax is an aggregation function call with histogram facets and other options. Available aggregation function calls are: \* `count(string_histogram_facet)`: Count the number of matching entities, for each distinct attribute value. \* `count(numeric_histogram_facet, list of buckets)`: Count the number of matching entities within each bucket. A maximum of 200 histogram buckets are supported. Data types: \* Histogram facet: facet names with format `a-zA-Z+`. \* String: string like "any string with backslash escape for quote(\\")." \* Number: whole number and floating point number like 10, -1 and -0.01. \* List: list of elements with comma(,) separator surrounded by square brackets, for example, \[1, 2, 3\] and \["one", "two", "three"\]. Built-in constants: \* MIN (minimum number similar to java Double.MIN_VALUE) \* MAX (maximum number similar to java Double.MAX_VALUE) Built-in functions: \* bucket(start, end\[, label\]): bucket built-in function creates a bucket with range of start, end). Note that the end is exclusive, for example, bucket(1, MAX, "positive number") or bucket(1, 10). Job histogram facets: \* company_display_name: histogram by \[Job.company_display_name. \* employment_type: histogram by Job.employment_types, for example, "FULL_TIME", "PART_TIME". \* company_size (DEPRECATED): histogram by CompanySize, for example, "SMALL", "MEDIUM", "BIG". \* publish_time_in_day: histogram by the Job.posting_publish_time in days. Must specify list of numeric buckets in spec. \* publish_time_in_month: histogram by the Job.posting_publish_time in months. Must specify list of numeric buckets in spec. \* publish_time_in_year: histogram by the Job.posting_publish_time in years. Must specify list of numeric buckets in spec. \* degree_types: histogram by the Job.degree_types, for example, "Bachelors", "Masters". \* job_level: histogram by the Job.job_level, for example, "Entry Level". \* country: histogram by the country code of jobs, for example, "US", "FR". \* admin1: histogram by the admin1 code of jobs, which is a global placeholder referring to the state, province, or the particular term a country uses to define the geographic structure below the country level, for example, "CA", "IL". \* city: histogram by a combination of the "city name, admin1 code". For example, "Mountain View, CA", "New York, NY". \* admin1_country: histogram by a combination of the "admin1 code, country", for example, "CA, US", "IL, US". \* city_coordinate: histogram by the city center's GPS coordinates (latitude and longitude), for example, 37.4038522,-122.0987765. Since the coordinates of a city center can change, customers may need to refresh them periodically. \* locale: histogram by the Job.language_code, for example, "en-US", "fr-FR". \* language: histogram by the language subtag of the Job.language_code, for example, "en", "fr". \* category: histogram by the JobCategory, for example, "COMPUTER_AND_IT", "HEALTHCARE". \* base_compensation_unit: histogram by the CompensationInfo.CompensationUnit of base salary, for example, "WEEKLY", "MONTHLY". \* base_compensation: histogram by the base salary. Must specify list of numeric buckets to group results by. \* annualized_base_compensation: histogram by the base annualized salary. Must specify list of numeric buckets to group results by. \* annualized_total_compensation: histogram by the total annualized salary. Must specify list of numeric buckets to group results by. \* string_custom_attribute: histogram by string Job.custom_attributes. Values can be accessed via square bracket notations like string_custom_attribute\["key1"\]. \* numeric_custom_attribute: histogram by numeric Job.custom_attributes. Values can be accessed via square bracket notations like numeric_custom_attribute\["key1"\]. Must specify list of numeric buckets to group results by. Example expressions: \* `count(admin1)` \* `count(base_compensation, [bucket(1000, 10000), bucket(10000, 100000), bucket(100000, MAX)])` \* `count(string_custom_attribute["some-string-custom-attribute"])` \* `count(numeric_custom_attribute["some-numeric-custom-attribute"], [bucket(MIN, 0, "negative"), bucket(0, MAX, "non-negative")])` |
| `jobQuery` | JobQuery (definition for this version: [`JobQuery` (v4)](#jobquery)) | Query used to search against jobs, such as keyword, location filters, etc. |
| `jobView` | string enum | The desired job attributes returned for jobs in the search response. Defaults to JobView.JOB_VIEW_SMALL if no value is specified. Values: `JOB_VIEW_UNSPECIFIED`, `JOB_VIEW_ID_ONLY`, `JOB_VIEW_MINIMAL`, `JOB_VIEW_SMALL`, `JOB_VIEW_FULL`. |
| `keywordMatchMode` | string enum | Controls what keyword match options to use. If both keyword_match_mode and disable_keyword_match are set, keyword_match_mode will take precedence. Defaults to KeywordMatchMode.KEYWORD_MATCH_ALL if no value is specified. Values: `KEYWORD_MATCH_MODE_UNSPECIFIED`, `KEYWORD_MATCH_DISABLED`, `KEYWORD_MATCH_ALL`, `KEYWORD_MATCH_TITLE_ONLY`. |
| `maxPageSize` | integer (int32) | A limit on the number of jobs returned in the search results. Increasing this value above the default value of 10 can increase search response time. The value can be between 1 and 100. |
| `offset` | integer (int32) | An integer that specifies the current offset (that is, starting result location, amongst the jobs deemed by the API as relevant) in search results. This field is only considered if page_token is unset. The maximum allowed value is 5000. Otherwise an error is thrown. For example, 0 means to return results starting from the first matching job, and 10 means to return from the 11th job. This can be used for pagination, (for example, pageSize = 10 and offset = 10 means to return from the second page). |
| `orderBy` | string | The criteria determining how search results are sorted. Default is `"relevance desc"`. Supported options are: \* `"relevance desc"`: By relevance descending, as determined by the API algorithms. Relevance thresholding of query results is only available with this ordering. \* `"posting_publish_time desc"`: By Job.posting_publish_time descending. \* `"posting_update_time desc"`: By Job.posting_update_time descending. \* `"title"`: By Job.title ascending. \* `"title desc"`: By Job.title descending. \* `"annualized_base_compensation"`: By job's CompensationInfo.annualized_base_compensation_range ascending. Jobs whose annualized base compensation is unspecified are put at the end of search results. \* `"annualized_base_compensation desc"`: By job's CompensationInfo.annualized_base_compensation_range descending. Jobs whose annualized base compensation is unspecified are put at the end of search results. \* `"annualized_total_compensation"`: By job's CompensationInfo.annualized_total_compensation_range ascending. Jobs whose annualized base compensation is unspecified are put at the end of search results. \* `"annualized_total_compensation desc"`: By job's CompensationInfo.annualized_total_compensation_range descending. Jobs whose annualized base compensation is unspecified are put at the end of search results. \* `"custom_ranking desc"`: By the relevance score adjusted to the SearchJobsRequest.CustomRankingInfo.ranking_expression with weight factor assigned by SearchJobsRequest.CustomRankingInfo.importance_level in descending order. \* Location sorting: Use the special syntax to order jobs by distance: `"distance_from('Hawaii')"`: Order by distance from Hawaii. `"distance_from(19.89, 155.5)"`: Order by distance from a coordinate. `"distance_from('Hawaii'), distance_from('Puerto Rico')"`: Order by multiple locations. See details below. `"distance_from('Hawaii'), distance_from(19.89, 155.5)"`: Order by multiple locations. See details below. The string can have a maximum of 256 characters. When multiple distance centers are provided, a job that is close to any of the distance centers would have a high rank. When a job has multiple locations, the job location closest to one of the distance centers will be used. Jobs that don't have locations will be ranked at the bottom. Distance is calculated with a precision of 11.3 meters (37.4 feet). Diversification strategy is still applied unless explicitly disabled in diversification_level. |
| `pageToken` | string | The token specifying the current offset within search results. See SearchJobsResponse.next_page_token for an explanation of how to obtain the next set of query results. |
| `relevanceThreshold` | string enum | Optional. The relevance threshold of the search results. Default to Google defined threshold, leveraging a balance of precision and recall to deliver both highly accurate results and comprehensive coverage of relevant information. Values: `RELEVANCE_THRESHOLD_UNSPECIFIED`, `LOWEST`, `LOW`, `MEDIUM`, `HIGH`. |
| `requestMetadata` | RequestMetadata (definition for this version: [`RequestMetadata` (v4)](#requestmetadata)) | Required. The meta information collected about the job searcher, used to improve the search quality of the service. The identifiers (such as `user_id`) are provided by users, and must be unique and consistent. |
| `searchMode` | string enum | Mode of a search. Defaults to SearchMode.JOB_SEARCH. Values: `SEARCH_MODE_UNSPECIFIED`, `JOB_SEARCH`, `FEATURED_JOB_SEARCH`. |

### `SearchJobsRequest` (v3) fields

| Field | Type | Description |
|---|---|---|
| `disableKeywordMatch` | boolean | Optional. Controls whether to disable exact keyword match on Job.job_title, Job.description, Job.company_display_name, Job.locations, Job.qualifications. When disable keyword match is turned off, a keyword match returns jobs that do not match given category filters when there are matching keywords. For example, the query "program manager," a result is returned even if the job posting has the title "software developer," which does not fall into "program manager" ontology, but does have "program manager" appearing in its description. For queries like "cloud" that does not contain title or location specific ontology, jobs with "cloud" keyword matches are returned regardless of this flag's value. Please use Company.keyword_searchable_custom_fields or Company.keyword_searchable_custom_attributes if company specific globally matched custom field/attribute string values is needed. Enabling keyword match improves recall of subsequent search requests. Defaults to false. |
| `diversificationLevel` | string enum | Optional. Controls whether highly similar jobs are returned next to each other in the search results. Jobs are identified as highly similar based on their titles, job categories, and locations. Highly similar results are clustered so that only one representative job of the cluster is displayed to the job seeker higher up in the results, with the other jobs being displayed lower down in the results. Defaults to DiversificationLevel.SIMPLE if no value is specified. Values: `DIVERSIFICATION_LEVEL_UNSPECIFIED`, `DISABLED`, `SIMPLE`. |
| `enableBroadening` | boolean | Optional. Controls whether to broaden the search when it produces sparse results. Broadened queries append results to the end of the matching results list. Defaults to false. |
| `histogramFacets` | HistogramFacets | Optional. Histogram requests for jobs matching JobQuery. |
| `jobQuery` | JobQuery (definition for this version: [`JobQuery` (v3)](#jobquery-v3)) | Optional. Query used to search against jobs, such as keyword, location filters, etc. |
| `jobView` | string enum | Optional. The desired job attributes returned for jobs in the search response. Defaults to JobView.SMALL if no value is specified. Values: `JOB_VIEW_UNSPECIFIED`, `JOB_VIEW_ID_ONLY`, `JOB_VIEW_MINIMAL`, `JOB_VIEW_SMALL`, `JOB_VIEW_FULL`. |
| `offset` | integer (int32) | Optional. An integer that specifies the current offset (that is, starting result location, amongst the jobs deemed by the API as relevant) in search results. This field is only considered if page_token is unset. The maximum allowed value is 5000. Otherwise an error is thrown. For example, 0 means to return results starting from the first matching job, and 10 means to return from the 11th job. This can be used for pagination, (for example, pageSize = 10 and offset = 10 means to return from the second page). |
| `orderBy` | string | Optional. The criteria determining how search results are sorted. Default is "relevance desc". Supported options are: \* `"relevance desc"`: By relevance descending, as determined by the API algorithms. Relevance thresholding of query results is only available with this ordering. \* `"posting_publish_time desc"`: By Job.posting_publish_time descending. \* `"posting_update_time desc"`: By Job.posting_update_time descending. \* `"title"`: By Job.title ascending. \* `"title desc"`: By Job.title descending. \* `"annualized_base_compensation"`: By job's CompensationInfo.annualized_base_compensation_range ascending. Jobs whose annualized base compensation is unspecified are put at the end of search results. \* `"annualized_base_compensation desc"`: By job's CompensationInfo.annualized_base_compensation_range descending. Jobs whose annualized base compensation is unspecified are put at the end of search results. \* `"annualized_total_compensation"`: By job's CompensationInfo.annualized_total_compensation_range ascending. Jobs whose annualized base compensation is unspecified are put at the end of search results. \* `"annualized_total_compensation desc"`: By job's CompensationInfo.annualized_total_compensation_range descending. Jobs whose annualized base compensation is unspecified are put at the end of search results. |
| `pageSize` | integer (int32) | Optional. A limit on the number of jobs returned in the search results. Increasing this value above the default value of 10 can increase search response time. The value can be between 1 and 100. |
| `pageToken` | string | Optional. The token specifying the current offset within search results. See SearchJobsResponse.next_page_token for an explanation of how to obtain the next set of query results. |
| `requestMetadata` | RequestMetadata (definition for this version: [`RequestMetadata` (v3, v3p1beta1)](#requestmetadata-v3)) | Required. The meta information collected about the job searcher, used to improve the search quality of the service. The identifiers (such as `user_id`) are provided by users, and must be unique and consistent. |
| `requirePreciseResultSize` | boolean | This field is deprecated. |
| `searchMode` | string enum | Optional. Mode of a search. Defaults to SearchMode.JOB_SEARCH. Values: `SEARCH_MODE_UNSPECIFIED`, `JOB_SEARCH`, `FEATURED_JOB_SEARCH`. |

### `SearchJobsRequest` (v3p1beta1) fields

| Field | Type | Description |
|---|---|---|
| `customRankingInfo` | CustomRankingInfo | Optional. Controls over how job documents get ranked on top of existing relevance score (determined by API algorithm). |
| `disableKeywordMatch` | boolean | Optional. Controls whether to disable exact keyword match on Job.job_title, Job.description, Job.company_display_name, Job.locations, Job.qualifications. When disable keyword match is turned off, a keyword match returns jobs that do not match given category filters when there are matching keywords. For example, the query "program manager," a result is returned even if the job posting has the title "software developer," which does not fall into "program manager" ontology, but does have "program manager" appearing in its description. For queries like "cloud" that does not contain title or location specific ontology, jobs with "cloud" keyword matches are returned regardless of this flag's value. Please use Company.keyword_searchable_custom_fields or Company.keyword_searchable_custom_attributes if company specific globally matched custom field/attribute string values is needed. Enabling keyword match improves recall of subsequent search requests. Defaults to false. |
| `diversificationLevel` | string enum | Optional. Controls whether highly similar jobs are returned next to each other in the search results. Jobs are identified as highly similar based on their titles, job categories, and locations. Highly similar results are clustered so that only one representative job of the cluster is displayed to the job seeker higher up in the results, with the other jobs being displayed lower down in the results. Defaults to DiversificationLevel.SIMPLE if no value is specified. Values: `DIVERSIFICATION_LEVEL_UNSPECIFIED`, `DISABLED`, `SIMPLE`. |
| `enableBroadening` | boolean | Optional. Controls whether to broaden the search when it produces sparse results. Broadened queries append results to the end of the matching results list. Defaults to false. |
| `histogramFacets` | HistogramFacets | Optional. Histogram requests for jobs matching JobQuery. |
| `histogramQueries` | `array<HistogramQuery>` | Optional. Expression based histogram requests for jobs matching JobQuery. |
| `jobQuery` | JobQuery (definition for this version: [`JobQuery` (v3p1beta1)](#jobquery-v3p1beta1)) | Optional. Query used to search against jobs, such as keyword, location filters, etc. |
| `jobView` | string enum | Optional. The desired job attributes returned for jobs in the search response. Defaults to JobView.SMALL if no value is specified. Values: `JOB_VIEW_UNSPECIFIED`, `JOB_VIEW_ID_ONLY`, `JOB_VIEW_MINIMAL`, `JOB_VIEW_SMALL`, `JOB_VIEW_FULL`. |
| `offset` | integer (int32) | Optional. An integer that specifies the current offset (that is, starting result location, amongst the jobs deemed by the API as relevant) in search results. This field is only considered if page_token is unset. The maximum allowed value is 5000. Otherwise an error is thrown. For example, 0 means to return results starting from the first matching job, and 10 means to return from the 11th job. This can be used for pagination, (for example, pageSize = 10 and offset = 10 means to return from the second page). |
| `orderBy` | string | Optional. The criteria determining how search results are sorted. Default is "relevance desc". Supported options are: \* `"relevance desc"`: By relevance descending, as determined by the API algorithms. Relevance thresholding of query results is only available with this ordering. \* `"posting_publish_time desc"`: By Job.posting_publish_time descending. \* `"posting_update_time desc"`: By Job.posting_update_time descending. \* `"title"`: By Job.title ascending. \* `"title desc"`: By Job.title descending. \* `"annualized_base_compensation"`: By job's CompensationInfo.annualized_base_compensation_range ascending. Jobs whose annualized base compensation is unspecified are put at the end of search results. \* `"annualized_base_compensation desc"`: By job's CompensationInfo.annualized_base_compensation_range descending. Jobs whose annualized base compensation is unspecified are put at the end of search results. \* `"annualized_total_compensation"`: By job's CompensationInfo.annualized_total_compensation_range ascending. Jobs whose annualized base compensation is unspecified are put at the end of search results. \* `"annualized_total_compensation desc"`: By job's CompensationInfo.annualized_total_compensation_range descending. Jobs whose annualized base compensation is unspecified are put at the end of search results. \* `"custom_ranking desc"`: By the relevance score adjusted to the SearchJobsRequest.custom_ranking_info.ranking_expression with weight factor assigned by SearchJobsRequest.custom_ranking_info.importance_level in descending order. \* Location sorting: Use the special syntax to order jobs by distance: "`distance_from('Hawaii')`": Order by distance from Hawaii. "`distance_from(19.89, 155.5)`": Order by distance from a coordinate. "`distance_from('Hawaii'), distance_from('Puerto Rico')`": Order by multiple locations. See details below. "`distance_from('Hawaii'), distance_from(19.89, 155.5)`": Order by multiple locations. See details below. The string can have a maximum of 256 characters. When multiple distance centers are provided, a job that is close to any of the distance centers would have a high rank. When a job has multiple locations, the job location closest to one of the distance centers will be used. Jobs that don't have locations will be ranked at the bottom. Distance is calculated with a precision of 11.3 meters (37.4 feet). Diversification strategy is still applied unless explicitly disabled in diversification_level. |
| `pageSize` | integer (int32) | Optional. A limit on the number of jobs returned in the search results. Increasing this value above the default value of 10 can increase search response time. The value can be between 1 and 100. |
| `pageToken` | string | Optional. The token specifying the current offset within search results. See SearchJobsResponse.next_page_token for an explanation of how to obtain the next set of query results. |
| `requestMetadata` | RequestMetadata (definition for this version: [`RequestMetadata` (v3, v3p1beta1)](#requestmetadata-v3)) | Required. The meta information collected about the job searcher, used to improve the search quality of the service. The identifiers (such as `user_id`) are provided by users, and must be unique and consistent. |
| `requirePreciseResultSize` | boolean | This field is deprecated. |
| `searchMode` | string enum | Optional. Mode of a search. Defaults to SearchMode.JOB_SEARCH. Values: `SEARCH_MODE_UNSPECIFIED`, `JOB_SEARCH`, `FEATURED_JOB_SEARCH`. |

### `SearchJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `broadenedQueryJobsCount` | integer (int32) | If query broadening is enabled, we may append additional results from the broadened query. This number indicates how many of the jobs returned in the jobs field are from the broadened query. These results are always at the end of the jobs list. In particular, a value of 0, or if the field isn't set, all the jobs in the jobs list are from the original (without broadening) query. If this field is non-zero, subsequent requests with offset after this result set should contain all broadened results. |
| `histogramQueryResults` | `array<HistogramQueryResult>` | The histogram results that match with specified SearchJobsRequest.histogram_queries. |
| `locationFilters` | `array<Location>` (definition for this version: [`Location` (v4)](#location)) | The location filters that the service applied to the specified query. If any filters are lat-lng based, the Location.location_type is Location.LocationType.LOCATION_TYPE_UNSPECIFIED. |
| `matchingJobs` | `array<MatchingJob>` | The Job entities that match the specified SearchJobsRequest. |
| `metadata` | ResponseMetadata | Additional information for the API invocation, such as the request tracking id. |
| `nextPageToken` | string | The token that specifies the starting position of the next page of results. This field is empty if there are no more results. |
| `spellCorrection` | SpellingCorrection (definition for this version: [`SpellingCorrection` (v4)](#spellingcorrection)) | The spell checking result, and correction. |
| `totalSize` | integer (int32) | Number of jobs that match the specified query. Note: This size is precise only if the total is less than 100,000. |

### `SearchJobsResponse` (v3) fields

| Field | Type | Description |
|---|---|---|
| `broadenedQueryJobsCount` | integer (int32) | If query broadening is enabled, we may append additional results from the broadened query. This number indicates how many of the jobs returned in the jobs field are from the broadened query. These results are always at the end of the jobs list. In particular, a value of 0, or if the field isn't set, all the jobs in the jobs list are from the original (without broadening) query. If this field is non-zero, subsequent requests with offset after this result set should contain all broadened results. |
| `estimatedTotalSize` | integer (int32) | An estimation of the number of jobs that match the specified query. This number is not guaranteed to be accurate. For accurate results, see SearchJobsResponse.total_size. |
| `histogramResults` | HistogramResults | The histogram results that match specified SearchJobsRequest.histogram_facets. |
| `locationFilters` | `array<Location>` (definition for this version: [`Location` (v3, v3p1beta1)](#location-v3)) | The location filters that the service applied to the specified query. If any filters are lat-lng based, the JobLocation.location_type is JobLocation.LocationType#LOCATION_TYPE_UNSPECIFIED. |
| `matchingJobs` | `array<MatchingJob>` | The Job entities that match the specified SearchJobsRequest. |
| `metadata` | ResponseMetadata | Additional information for the API invocation, such as the request tracking id. |
| `nextPageToken` | string | The token that specifies the starting position of the next page of results. This field is empty if there are no more results. |
| `spellCorrection` | SpellingCorrection (definition for this version: [`SpellingCorrection` (v3, v3p1beta1)](#spellingcorrection-v3)) | The spell checking result, and correction. |
| `totalSize` | integer (int32) | The precise result count with limit 100,000. |

### `SearchJobsResponse` (v3p1beta1) fields

| Field | Type | Description |
|---|---|---|
| `broadenedQueryJobsCount` | integer (int32) | If query broadening is enabled, we may append additional results from the broadened query. This number indicates how many of the jobs returned in the jobs field are from the broadened query. These results are always at the end of the jobs list. In particular, a value of 0, or if the field isn't set, all the jobs in the jobs list are from the original (without broadening) query. If this field is non-zero, subsequent requests with offset after this result set should contain all broadened results. |
| `estimatedTotalSize` | integer (int32) | An estimation of the number of jobs that match the specified query. This number is not guaranteed to be accurate. For accurate results, see SearchJobsResponse.total_size. |
| `histogramQueryResults` | `array<HistogramQueryResult>` | The histogram results that match with specified SearchJobsRequest.histogram_queries. |
| `histogramResults` | HistogramResults | The histogram results that match specified SearchJobsRequest.histogram_facets. |
| `locationFilters` | `array<Location>` (definition for this version: [`Location` (v3, v3p1beta1)](#location-v3)) | The location filters that the service applied to the specified query. If any filters are lat-lng based, the JobLocation.location_type is JobLocation.LocationType#LOCATION_TYPE_UNSPECIFIED. |
| `matchingJobs` | `array<MatchingJob>` | The Job entities that match the specified SearchJobsRequest. |
| `metadata` | ResponseMetadata | Additional information for the API invocation, such as the request tracking id. |
| `nextPageToken` | string | The token that specifies the starting position of the next page of results. This field is empty if there are no more results. |
| `spellCorrection` | SpellingCorrection (definition for this version: [`SpellingCorrection` (v3, v3p1beta1)](#spellingcorrection-v3)) | The spell checking result, and correction. |
| `totalSize` | integer (int32) | The precise result count with limit 100,000. |

### `SpellingCorrection` fields

| Field | Type | Description |
|---|---|---|
| `corrected` | boolean | Indicates if the query was corrected by the spell checker. |
| `correctedHtml` | string | Corrected output with html tags to highlight the corrected words. Corrected words are called out with the "\*...\*" html tags. For example, the user input query is "software enginear", where the second word, "enginear," is incorrect. It should be "engineer". When spelling correction is enabled, this value is "software \*engineer\*". |
| `correctedText` | string | Correction output consisting of the corrected keyword string. |

### `SpellingCorrection` (v3) fields

| Field | Type | Description |
|---|---|---|
| `corrected` | boolean | Indicates if the query was corrected by the spell checker. |
| `correctedText` | string | Correction output consisting of the corrected keyword string. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `Tenant` fields

| Field | Type | Description |
|---|---|---|
| `externalId` | string | Required. Client side tenant identifier, used to uniquely identify the tenant. The maximum number of allowed characters is 255. |
| `name` | string | Required during tenant update. The resource name for a tenant. This is generated by the service when a tenant is created. The format is "projects/{project_id}/tenants/{tenant_id}", for example, "projects/foo/tenants/bar". |

### `TimeOfDay` fields

| Field | Type | Description |
|---|---|---|
| `hours` | integer (int32) | Hours of a day in 24 hour format. Must be greater than or equal to 0 and typically must be less than or equal to 23. An API may choose to allow the value "24:00:00" for scenarios like business closing time. |
| `minutes` | integer (int32) | Minutes of an hour. Must be greater than or equal to 0 and less than or equal to 59. |
| `nanos` | integer (int32) | Fractions of seconds, in nanoseconds. Must be greater than or equal to 0 and less than or equal to 999,999,999. |
| `seconds` | integer (int32) | Seconds of a minute. Must be greater than or equal to 0 and typically must be less than or equal to 59. An API may allow the value 60 if it allows leap-seconds. |

### `TimestampRange` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | End of the period (exclusive). |
| `startTime` | string (google-datetime) | Begin of the period (inclusive). |

### `UpdateCompanyRequest` fields

| Field | Type | Description |
|---|---|---|
| `company` | Company | Required. The company resource to replace the current resource in the system. |
| `updateMask` | string (google-fieldmask) | Optional but strongly recommended for the best service experience. If update_mask is provided, only the specified fields in company are updated. Otherwise all the fields are updated. A field mask to specify the company fields to be updated. Only top level fields of Company are supported. |

### `UpdateJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `job` | Job (definition for this version: [`Job` (v3, v3p1beta1)](#job-v3)) | Required. The Job to be updated. |
| `updateMask` | string (google-fieldmask) | Optional but strongly recommended to be provided for the best service experience. If update_mask is provided, only the specified fields in job are updated. Otherwise all the fields are updated. A field mask to restrict the fields that are updated. Only top level fields of Job are supported. |

## Notes

- Generated from the Discovery document(s) v4, v3, v3p1beta1 of `jobs` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/jobs.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v4 (revision 20251014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/jobs.v4.json, v3 (revision 20251014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/jobs.v3.json, v3p1beta1 (revision 20251014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/jobs.v3p1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Lifecycle (the `v3` and `v3p1beta1` Discovery documents only, not the whole service; `v4` is the current version): the Cloud Talent Solution release notes say "Deprecated means that these versions will continue to work until October 13, 2021, at which time these versions will be shut down." (https://docs.cloud.google.com/talent-solution/docs/release-notes), and the migration page says "Calls to deprecated versions (v3p1beta1, v4beta1, and v3) will be unsuccessful starting October 14, 2021." (https://docs.cloud.google.com/talent-solution/job-search/docs/migrate; both retrieved 2026-11-28; the two pages give different dates, and both use the future tense). The `v3` and `v3p1beta1` methods and types are listed because the pinned Discovery documents are still published; use `v4`.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `Company.keywordSearchableJobCustomAttributes` (v4, v3, v3p1beta1) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `Job.visibility` (v4) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `Job.visibility` (v3, v3p1beta1) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `SearchJobsRequest.disableKeywordMatch` (v4) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Please use SearchJobsRequest.keyword_match_mode going forward." "Use Company.keyword_searchable_job_custom_attributes if company-specific globally matched custom field/attribute string values are needed." REST JSON field name of the replacement (a separate field with its own type; see its row): `keywordMatchMode` (`keyword_match_mode` in the description).
- Deprecated: `SearchJobsRequest.requirePreciseResultSize` (v3) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `SearchJobsRequest.requirePreciseResultSize` (v3p1beta1) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Source: https://jobs.googleapis.com/$discovery/rest?version=v4, https://jobs.googleapis.com/$discovery/rest?version=v3, https://jobs.googleapis.com/$discovery/rest?version=v3p1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

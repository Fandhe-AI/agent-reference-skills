---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service operations (sagemaker) (part 7/9)

## Signature / Usage

Operations of `sagemaker` (sdkId `SageMaker`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListInferenceRouters`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SageMaker.ListInferenceRouters
```

## Options / Props

### `ListInferenceRouters`

- Lists the inference routers in your account in the current Amazon Web Services Region. A router that you just created might not appear in the list right away.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListInferenceRouters`
- CLI: `aws sagemaker list-inference-routers`
- boto3: `list_inference_routers` (client `sagemaker`)
- IAM actions: `sagemaker:ListInferenceRouters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InferenceRouters`, pageSize `MaxResults`
- Read-only

Request (`ListInferenceRoutersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of inference routers to return in the response. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you receive this token. To get the next set of inference routers, use it in your next request. |

Response (`ListInferenceRoutersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceRouters` | list<[InferenceRouterSummary](shapes-5.md#inferenceroutersummary)> |  | A list of summaries of the inference routers. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker AI returns this token. To get the next set of inference routers, use it in your next request. |

### `ListJobSchemaVersions`

- Lists available configuration schema versions for a specified job category. Use the schema versions with `DescribeJobSchemaVersion` to retrieve the full schema document.<br>The following operations are related to `ListJobSchemaVersions`:<br>- `DescribeJobSchemaVersion`<br>- `CreateJob`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListJobSchemaVersions`
- CLI: `aws sagemaker list-job-schema-versions`
- boto3: `list_job_schema_versions` (client `sagemaker`)
- IAM actions: `sagemaker:ListJobSchemaVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `JobConfigSchemas`, pageSize `MaxResults`
- Read-only

Request (`ListJobSchemaVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobCategory` | [JobCategory](shapes-5.md#jobcategory) | yes |  | The category of job schemas to list. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, this token retrieves the next set of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of schema versions to return in the response. The default value is 5. |

Response (`ListJobSchemaVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, this token retrieves the next set of results. |
| `JobConfigSchemas` | list<[JobConfigSchemaVersionSummary](shapes-5.md#jobconfigschemaversionsummary)> | length 0..100 | An array of `JobConfigSchemaVersionSummary` objects listing the available schema versions. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListJobs`

- Lists jobs in a specified category. You can filter results by creation time, last modified time, name, and status. Results are sorted by the field you specify in `SortBy`. Use pagination to retrieve large result sets efficiently.<br>The following operations are related to `ListJobs`:<br>- `CreateJob`<br>- `DescribeJob`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListJobs`
- CLI: `aws sagemaker list-jobs`
- boto3: `list_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `JobSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobCategory` | [JobCategory](shapes-5.md#jobcategory) | yes |  | The category of jobs to list. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, this token retrieves the next set of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of jobs to return in the response. The default value is 50. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only jobs created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only jobs created before the specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only jobs modified after the specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only jobs modified before the specified time. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the job name to filter results. Only jobs whose name contains the specified string are returned. |
| `SortBy` | [SortBy](shapes-9.md#sortby) | no |  | The field to sort results by. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. Valid values are `Ascending` and `Descending`. |
| `StatusEquals` | [JobStatus](shapes-5.md#jobstatus) | no |  | A filter that returns only jobs with the specified status. |

Response (`ListJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, this token retrieves the next set of results. |
| `JobSummaries` | list<[JobSummary](shapes-5.md#jobsummary)> | length 0..100 | An array of `JobSummary` objects that provide summary information about the jobs. |

### `ListLabelingJobs`

- Gets a list of labeling jobs.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListLabelingJobs`
- CLI: `aws sagemaker list-labeling-jobs`
- boto3: `list_labeling_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListLabelingJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LabelingJobSummaryList`, pageSize `MaxResults`

Request (`ListLabelingJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only labeling jobs created after the specified time (timestamp). |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only labeling jobs created before the specified time (timestamp). |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only labeling jobs modified after the specified time (timestamp). |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only labeling jobs modified before the specified time (timestamp). |
| `MaxResults` | integer | no | range 1..100 | The maximum number of labeling jobs to return in each page of the response. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListLabelingJobs` request was truncated, the response includes a `NextToken`. To retrieve the next set of labeling jobs, use the token in the next request. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the labeling job name. This filter returns only labeling jobs whose name contains the specified string. |
| `SortBy` | [SortBy](shapes-9.md#sortby) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Ascending`. |
| `StatusEquals` | [LabelingJobStatus](shapes-5.md#labelingjobstatus) | no |  | A filter that retrieves only labeling jobs with a specific status. |

Response (`ListLabelingJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LabelingJobSummaryList` | list<[LabelingJobSummary](shapes-5.md#labelingjobsummary)> |  | An array of `LabelingJobSummary` objects, each describing a labeling job. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of labeling jobs, use it in the subsequent request. |

### `ListLabelingJobsForWorkteam`

- Gets a list of labeling jobs assigned to a specified work team.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListLabelingJobsForWorkteam`
- CLI: `aws sagemaker list-labeling-jobs-for-workteam`
- boto3: `list_labeling_jobs_for_workteam` (client `sagemaker`)
- IAM actions: `sagemaker:ListLabelingJobsForWorkteam`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LabelingJobSummaryList`, pageSize `MaxResults`

Request (`ListLabelingJobsForWorkteamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkteamArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:workteam/` | The Amazon Resource Name (ARN) of the work team for which you want to see labeling jobs for. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of labeling jobs to return in each page of the response. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListLabelingJobsForWorkteam` request was truncated, the response includes a `NextToken`. To retrieve the next set of labeling jobs, use the token in the next request. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only labeling jobs created after the specified time (timestamp). |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only labeling jobs created before the specified time (timestamp). |
| `JobReferenceCodeContains` | string | no | length 1..255; pattern `^.+$` | A filter the limits jobs to only the ones whose job reference code contains the specified string. |
| `SortBy` | [ListLabelingJobsForWorkteamSortByOptions](shapes-5.md#listlabelingjobsforworkteamsortbyoptions) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Ascending`. |

Response (`ListLabelingJobsForWorkteamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LabelingJobSummaryList` | list<[LabelingJobForWorkteamSummary](shapes-5.md#labelingjobforworkteamsummary)> |  | An array of `LabelingJobSummary` objects, each describing a labeling job. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of labeling jobs, use it in the subsequent request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListLeaderboards`

- Lists the leaderboards in the caller's account and Region.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListLeaderboards`
- CLI: `aws sagemaker list-leaderboards`
- boto3: `list_leaderboards` (client `sagemaker`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListLeaderboardsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of leaderboards to return in the response. The default is 20. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListLeaderboards` request was truncated, the response includes a `NextToken`. To retrieve the next set of leaderboards, use the token in the next request. |

Response (`ListLeaderboardsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[LeaderboardSummary](shapes-5.md#leaderboardsummary)> | length 0..100 | The leaderboards in your account in the current Region. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of leaderboards, use it in the next request. |

### `ListLineageGroups`

- A list of lineage groups shared with your Amazon Web Services account. For more information, see [Cross-Account Lineage Tracking](https://docs.aws.amazon.com/sagemaker/latest/dg/xaccount-lineage-tracking.html) in the Amazon SageMaker Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListLineageGroups`
- CLI: `aws sagemaker list-lineage-groups`
- boto3: `list_lineage_groups` (client `sagemaker`)
- IAM actions: `sagemaker:ListLineageGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LineageGroupSummaries`, pageSize `MaxResults`

Request (`ListLineageGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAfter` | timestamp | no |  | A timestamp to filter against lineage groups created after a certain point in time. |
| `CreatedBefore` | timestamp | no |  | A timestamp to filter against lineage groups created before a certain point in time. |
| `SortBy` | [SortLineageGroupsBy](shapes-9.md#sortlineagegroupsby) | no |  | The parameter by which to sort the results. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for the results. The default is `Ascending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of algorithms, use it in the subsequent request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of endpoints to return in the response. This value defaults to 10. |

Response (`ListLineageGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LineageGroupSummaries` | list<[LineageGroupSummary](shapes-5.md#lineagegroupsummary)> |  | A list of lineage groups and their properties. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of algorithms, use it in the subsequent request. |

### `ListMlflowApps`

- Lists all MLflow Apps
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListMlflowApps`
- CLI: `aws sagemaker list-mlflow-apps`
- boto3: `list_mlflow_apps` (client `sagemaker`)
- IAM actions: `sagemaker:ListMlflowApps`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Summaries`, pageSize `MaxResults`

Request (`ListMlflowAppsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAfter` | timestamp | no |  | Use the `CreatedAfter` filter to only list MLflow Apps created after a specific date and time. Listed MLflow Apps are shown with a date and time such as `"2024-03-16T01:46:56+00:00"`. The `CreatedAfter` parameter takes in a Unix timestamp. |
| `CreatedBefore` | timestamp | no |  | Use the `CreatedBefore` filter to only list MLflow Apps created before a specific date and time. Listed MLflow Apps are shown with a date and time such as `"2024-03-16T01:46:56+00:00"`. The `CreatedAfter` parameter takes in a Unix timestamp. |
| `Status` | [MlflowAppStatus](shapes-6.md#mlflowappstatus) | no |  | Filter for Mlflow apps with a specific creation status. |
| `MlflowVersion` | string | no | length 0..16; pattern `^[0-9]*.[0-9]*.[0-9]*$` | Filter for Mlflow Apps with the specified version. |
| `DefaultForDomainId` | string | no |  | Filter for MLflow Apps with the specified default SageMaker Domain ID. |
| `AccountDefaultStatus` | [AccountDefaultStatus](shapes-1.md#accountdefaultstatus) | no |  | Filter for MLflow Apps with the specified `AccountDefaultStatus`. |
| `SortBy` | [SortMlflowAppBy](shapes-9.md#sortmlflowappby) | no |  | Filter for MLflow Apps sorting by name, creation time, or creation status. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Change the order of the listed MLflow Apps. By default, MLflow Apps are listed in `Descending` order by creation time. To change the list order, specify `SortOrder` to be `Ascending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, use this token in your next request to receive the next set of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of MLflow Apps to list. |

Response (`ListMlflowAppsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summaries` | list<[MlflowAppSummary](shapes-6.md#mlflowappsummary)> | length 0..100 | A list of MLflow Apps according to chosen filters. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |

### `ListMlflowTrackingServers`

- Lists all MLflow Tracking Servers.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListMlflowTrackingServers`
- CLI: `aws sagemaker list-mlflow-tracking-servers`
- boto3: `list_mlflow_tracking_servers` (client `sagemaker`)
- IAM actions: `sagemaker:ListMlflowTrackingServers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrackingServerSummaries`, pageSize `MaxResults`

Request (`ListMlflowTrackingServersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAfter` | timestamp | no |  | Use the `CreatedAfter` filter to only list tracking servers created after a specific date and time. Listed tracking servers are shown with a date and time such as `"2024-03-16T01:46:56+00:00"`. The `CreatedAfter` parameter takes in a Unix timestamp. To convert a date and time into a Unix timestamp, see [EpochConverter](https://www.epochconverter.com/). |
| `CreatedBefore` | timestamp | no |  | Use the `CreatedBefore` filter to only list tracking servers created before a specific date and time. Listed tracking servers are shown with a date and time such as `"2024-03-16T01:46:56+00:00"`. The `CreatedBefore` parameter takes in a Unix timestamp. To convert a date and time into a Unix timestamp, see [EpochConverter](https://www.epochconverter.com/). |
| `TrackingServerStatus` | [TrackingServerStatus](shapes-10.md#trackingserverstatus) | no |  | Filter for tracking servers with a specified creation status. |
| `MlflowVersion` | string | no | length 0..16; pattern `^[0-9]*.[0-9]*.[0-9]*$` | Filter for tracking servers using the specified MLflow version. |
| `SortBy` | [SortTrackingServerBy](shapes-9.md#sorttrackingserverby) | no |  | Filter for trackings servers sorting by name, creation time, or creation status. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Change the order of the listed tracking servers. By default, tracking servers are listed in `Descending` order by creation time. To change the list order, you can specify `SortOrder` to be `Ascending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of tracking servers to list. |

Response (`ListMlflowTrackingServersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrackingServerSummaries` | list<[TrackingServerSummary](shapes-10.md#trackingserversummary)> | length 0..100 | A list of tracking servers according to chosen filters. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |

### `ListModelBiasJobDefinitions`

- Lists model bias jobs definitions that satisfy various filters.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModelBiasJobDefinitions`
- CLI: `aws sagemaker list-model-bias-job-definitions`
- boto3: `list_model_bias_job_definitions` (client `sagemaker`)
- IAM actions: `sagemaker:ListModelBiasJobDefinitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `JobDefinitionSummaries`, pageSize `MaxResults`

Request (`ListModelBiasJobDefinitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of the endpoint to monitor for model bias. |
| `SortBy` | [MonitoringJobDefinitionSortKey](shapes-6.md#monitoringjobdefinitionsortkey) | no |  | Whether to sort results by the `Name` or `CreationTime` field. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Whether to sort the results in `Ascending` or `Descending` order. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | The token returned if the response is truncated. To retrieve the next set of job executions, use it in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of model bias jobs to return in the response. The default value is 10. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Filter for model bias jobs whose name contains a specified string. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only model bias jobs created before a specified time. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only model bias jobs created after a specified time. |

Response (`ListModelBiasJobDefinitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionSummaries` | list<[MonitoringJobDefinitionSummary](shapes-6.md#monitoringjobdefinitionsummary)> |  | A JSON array in which each element is a summary for a model bias jobs. |
| `NextToken` | string | length 0..8192; pattern `.*` | The token returned if the response is truncated. To retrieve the next set of job executions, use it in the next request. |

### `ListModelCardExportJobs`

- List the export jobs for the Amazon SageMaker Model Card.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModelCardExportJobs`
- CLI: `aws sagemaker list-model-card-export-jobs`
- boto3: `list_model_card_export_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListModelCardExportJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ModelCardExportJobSummaries`, pageSize `MaxResults`

Request (`ListModelCardExportJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | List export jobs for the model card with the specified name. |
| `ModelCardVersion` | integer | no |  | List export jobs for the model card with the specified version. |
| `CreationTimeAfter` | timestamp | no |  | Only list model card export jobs that were created after the time specified. |
| `CreationTimeBefore` | timestamp | no |  | Only list model card export jobs that were created before the time specified. |
| `ModelCardExportJobNameContains` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Only list model card export jobs with names that contain the specified string. |
| `StatusEquals` | [ModelCardExportJobStatus](shapes-6.md#modelcardexportjobstatus) | no |  | Only list model card export jobs with the specified status. |
| `SortBy` | [ModelCardExportJobSortBy](shapes-6.md#modelcardexportjobsortby) | no |  | Sort model card export jobs by either name or creation time. Sorts by creation time by default. |
| `SortOrder` | [ModelCardExportJobSortOrder](shapes-6.md#modelcardexportjobsortorder) | no |  | Sort model card export jobs by ascending or descending order. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to a previous `ListModelCardExportJobs` request was truncated, the response includes a `NextToken`. To retrieve the next set of model card export jobs, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of model card export jobs to list. |

Response (`ListModelCardExportJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelCardExportJobSummaries` | list<[ModelCardExportJobSummary](shapes-6.md#modelcardexportjobsummary)> |  | The summaries of the listed model card export jobs. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of model card export jobs, use it in the subsequent request. |

### `ListModelCardVersions`

- List existing versions of an Amazon SageMaker Model Card.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModelCardVersions`
- CLI: `aws sagemaker list-model-card-versions`
- boto3: `list_model_card_versions` (client `sagemaker`)
- IAM actions: `sagemaker:ListModelCardVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ModelCardVersionSummaryList`, pageSize `MaxResults`

Request (`ListModelCardVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | Only list model card versions that were created after the time specified. |
| `CreationTimeBefore` | timestamp | no |  | Only list model card versions that were created before the time specified. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of model card versions to list. |
| `ModelCardName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-card/.*)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62})$` | List model card versions for the model card with the specified name or Amazon Resource Name (ARN). |
| `ModelCardStatus` | [ModelCardStatus](shapes-6.md#modelcardstatus) | no |  | Only list model card versions with the specified approval status. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to a previous `ListModelCardVersions` request was truncated, the response includes a `NextToken`. To retrieve the next set of model card versions, use the token in the next request. |
| `SortBy` | [ModelCardVersionSortBy](shapes-6.md#modelcardversionsortby) | no |  | Sort listed model card versions by version. Sorts by version by default. |
| `SortOrder` | [ModelCardSortOrder](shapes-6.md#modelcardsortorder) | no |  | Sort model card versions by ascending or descending order. |

Response (`ListModelCardVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelCardVersionSummaryList` | list<[ModelCardVersionSummary](shapes-6.md#modelcardversionsummary)> |  | The summaries of the listed versions of the model card. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of model card versions, use it in the subsequent request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListModelCards`

- List existing model cards.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModelCards`
- CLI: `aws sagemaker list-model-cards`
- boto3: `list_model_cards` (client `sagemaker`)
- IAM actions: `sagemaker:ListModelCards`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ModelCardSummaries`, pageSize `MaxResults`

Request (`ListModelCardsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | Only list model cards that were created after the time specified. |
| `CreationTimeBefore` | timestamp | no |  | Only list model cards that were created before the time specified. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of model cards to list. |
| `NameContains` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Only list model cards with names that contain the specified string. |
| `ModelCardStatus` | [ModelCardStatus](shapes-6.md#modelcardstatus) | no |  | Only list model cards with the specified approval status. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to a previous `ListModelCards` request was truncated, the response includes a `NextToken`. To retrieve the next set of model cards, use the token in the next request. |
| `SortBy` | [ModelCardSortBy](shapes-6.md#modelcardsortby) | no |  | Sort model cards by either name or creation time. Sorts by creation time by default. |
| `SortOrder` | [ModelCardSortOrder](shapes-6.md#modelcardsortorder) | no |  | Sort model cards by ascending or descending order. |

Response (`ListModelCardsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelCardSummaries` | list<[ModelCardSummary](shapes-6.md#modelcardsummary)> |  | The summaries of the listed model cards. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of model cards, use it in the subsequent request. |

### `ListModelExplainabilityJobDefinitions`

- Lists model explainability job definitions that satisfy various filters.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModelExplainabilityJobDefinitions`
- CLI: `aws sagemaker list-model-explainability-job-definitions`
- boto3: `list_model_explainability_job_definitions` (client `sagemaker`)
- IAM actions: `sagemaker:ListModelExplainabilityJobDefinitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `JobDefinitionSummaries`, pageSize `MaxResults`

Request (`ListModelExplainabilityJobDefinitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of the endpoint to monitor for model explainability. |
| `SortBy` | [MonitoringJobDefinitionSortKey](shapes-6.md#monitoringjobdefinitionsortkey) | no |  | Whether to sort results by the `Name` or `CreationTime` field. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Whether to sort the results in `Ascending` or `Descending` order. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | The token returned if the response is truncated. To retrieve the next set of job executions, use it in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of jobs to return in the response. The default value is 10. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Filter for model explainability jobs whose name contains a specified string. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only model explainability jobs created before a specified time. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only model explainability jobs created after a specified time. |

Response (`ListModelExplainabilityJobDefinitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionSummaries` | list<[MonitoringJobDefinitionSummary](shapes-6.md#monitoringjobdefinitionsummary)> |  | A JSON array in which each element is a summary for a explainability bias jobs. |
| `NextToken` | string | length 0..8192; pattern `.*` | The token returned if the response is truncated. To retrieve the next set of job executions, use it in the next request. |

### `ListModelMetadata`

- Lists the domain, framework, task, and model name of standard machine learning models found in common model zoos.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModelMetadata`
- CLI: `aws sagemaker list-model-metadata`
- boto3: `list_model_metadata` (client `sagemaker`)
- IAM actions: `sagemaker:ListModelMetadata`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ModelMetadataSummaries`, pageSize `MaxResults`

Request (`ListModelMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchExpression` | [ModelMetadataSearchExpression](shapes-6.md#modelmetadatasearchexpression) | no |  | One or more filters that searches for the specified resource or resources in a search. All resource objects that satisfy the expression's condition are included in the search results. Specify the Framework, FrameworkVersion, Domain or Task to filter supported. Filter names and values are case-sensitive. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to a previous `ListModelMetadataResponse` request was truncated, the response includes a NextToken. To retrieve the next set of model metadata, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of models to return in the response. |

Response (`ListModelMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelMetadataSummaries` | list<[ModelMetadataSummary](shapes-6.md#modelmetadatasummary)> |  | A structure that holds model metadata. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of recommendations, if there are any. |

### `ListModelMonitorConfigs`

- Lists the model monitor configurations that are attached to a single target, a SageMaker AI endpoint or an Amazon Bedrock model, in your account. SageMaker AI lists the configurations newest first. Results are paginated. To get the next page, use `NextToken`. A target can have more than one configuration, so the response includes every configuration that is attached to the target that you specify.<br>Note:<br>This operation is in public preview release for Amazon SageMaker AI and is subject to change. This feature is not recommended for production environments.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModelMonitorConfigs`
- CLI: `aws sagemaker list-model-monitor-configs`
- boto3: `list_model_monitor_configs` (client `sagemaker`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ModelMonitorConfigSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListModelMonitorConfigsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetType` | [ModelMonitorTargetType](shapes-6.md#modelmonitortargettype) | yes |  | The type of the target whose model monitor configurations you want to list. |
| `TargetName` | string | yes | length 1..1024 | The name of the target whose model monitor configurations you want to list: the endpoint name or the Amazon Bedrock model ID, depending on `TargetType`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you receive this token. To get the next set of results, use it in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |

Response (`ListModelMonitorConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelMonitorConfigSummaries` | list<[ModelMonitorConfigSummary](shapes-6.md#modelmonitorconfigsummary)> |  | A list of summaries of the model monitor configurations. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker AI returns this token. To get the next set of results, use it in your next request. |

### `ListModelMonitorExecutions`

- Lists the executions of a model monitor configuration, newest first. Results are paginated. To get the next page, use `NextToken`.<br>Note:<br>This operation is in public preview release for Amazon SageMaker AI and is subject to change. This feature is not recommended for production environments.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModelMonitorExecutions`
- CLI: `aws sagemaker list-model-monitor-executions`
- boto3: `list_model_monitor_executions` (client `sagemaker`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ModelMonitorExecutionSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListModelMonitorExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelMonitorConfigNameOrArn` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-monitor-config/\S+\|[a-zA-Z][a-zA-Z0-9-_]{0,127})$` | The name or Amazon Resource Name (ARN) of the model monitor configuration. Specify one of the following:<br>- The name of the model monitor configuration.<br>- The Amazon Resource Name (ARN) of the model monitor configuration. |
| `StatusEquals` | [ModelMonitorExecutionStatus](shapes-6.md#modelmonitorexecutionstatus) | no |  | A filter that returns only executions with the specified status. |
| `ScheduledAfter` | timestamp | no |  | A filter that returns only executions that were scheduled to run after the specified time. |
| `ScheduledBefore` | timestamp | no |  | A filter that returns only executions that were scheduled to run before the specified time. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you receive this token. To get the next set of results, use it in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |

Response (`ListModelMonitorExecutionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelMonitorExecutionSummaries` | list<[ModelMonitorExecutionSummary](shapes-6.md#modelmonitorexecutionsummary)> |  | A list of summaries of the executions. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker AI returns this token. To get the next set of results, use it in your next request. |

### `ListModelPackageGroups`

- Gets a list of the model groups in your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModelPackageGroups`
- CLI: `aws sagemaker list-model-package-groups`
- boto3: `list_model_package_groups` (client `sagemaker`)
- IAM actions: `sagemaker:ListModelPackageGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ModelPackageGroupSummaryList`, pageSize `MaxResults`

Request (`ListModelPackageGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only model groups created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only model groups created before the specified time. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the model group name. This filter returns only model groups whose name contains the specified string. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListModelPackageGroups` request was truncated, the response includes a `NextToken`. To retrieve the next set of model groups, use the token in the next request. |
| `SortBy` | [ModelPackageGroupSortBy](shapes-6.md#modelpackagegroupsortby) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Ascending`. |
| `CrossAccountFilterOption` | [CrossAccountFilterOption](shapes-3.md#crossaccountfilteroption) | no |  | A filter that returns either model groups shared with you or model groups in your own account. When the value is `CrossAccount`, the results show the resources made discoverable to you from other accounts. When the value is `SameAccount` or `null`, the results show resources from your account. The default is `SameAccount`. |

Response (`ListModelPackageGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelPackageGroupSummaryList` | list<[ModelPackageGroupSummary](shapes-6.md#modelpackagegroupsummary)> |  | A list of summaries of the model groups in your Amazon Web Services account. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of model groups, use it in the subsequent request. |

### `ListModelPackages`

- Lists the model packages that have been created.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModelPackages`
- CLI: `aws sagemaker list-model-packages`
- boto3: `list_model_packages` (client `sagemaker`)
- IAM actions: `sagemaker:ListModelPackages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ModelPackageSummaryList`, pageSize `MaxResults`

Request (`ListModelPackagesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only model packages created after the specified time (timestamp). |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only model packages created before the specified time (timestamp). |
| `MaxResults` | integer | no | range 1..100 | The maximum number of model packages to return in the response. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the model package name. This filter returns only model packages whose name contains the specified string. |
| `ModelApprovalStatus` | [ModelApprovalStatus](shapes-6.md#modelapprovalstatus) | no |  | A filter that returns only the model packages with the specified approval status. |
| `ModelPackageGroupName` | string | no | length 1..170; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*\/)?([a-zA-Z0-9]([a-zA-Z0-9-]){0,62})(?<!-)$` | A filter that returns only model versions that belong to the specified model group. |
| `ModelPackageType` | [ModelPackageType](shapes-6.md#modelpackagetype) | no |  | A filter that returns only the model packages of the specified type. This can be one of the following values.<br>- `UNVERSIONED` - List only unversioined models. This is the default value if no `ModelPackageType` is specified.<br>- `VERSIONED` - List only versioned models.<br>- `BOTH` - List both versioned and unversioned models. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to a previous `ListModelPackages` request was truncated, the response includes a `NextToken`. To retrieve the next set of model packages, use the token in the next request. |
| `SortBy` | [ModelPackageSortBy](shapes-6.md#modelpackagesortby) | no |  | The parameter by which to sort the results. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for the results. The default is `Ascending`. |

Response (`ListModelPackagesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelPackageSummaryList` | list<[ModelPackageSummary](shapes-6.md#modelpackagesummary)> |  | An array of `ModelPackageSummary` objects, each of which lists a model package. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of model packages, use it in the subsequent request. |

### `ListModelQualityJobDefinitions`

- Gets a list of model quality monitoring job definitions in your account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModelQualityJobDefinitions`
- CLI: `aws sagemaker list-model-quality-job-definitions`
- boto3: `list_model_quality_job_definitions` (client `sagemaker`)
- IAM actions: `sagemaker:ListModelQualityJobDefinitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `JobDefinitionSummaries`, pageSize `MaxResults`

Request (`ListModelQualityJobDefinitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A filter that returns only model quality monitoring job definitions that are associated with the specified endpoint. |
| `SortBy` | [MonitoringJobDefinitionSortKey](shapes-6.md#monitoringjobdefinitionsortkey) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Whether to sort the results in `Ascending` or `Descending` order. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListModelQualityJobDefinitions` request was truncated, the response includes a `NextToken`. To retrieve the next set of model quality monitoring job definitions, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in a call to `ListModelQualityJobDefinitions`. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the transform job name. This filter returns only model quality monitoring job definitions whose name contains the specified string. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only model quality monitoring job definitions created before the specified time. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only model quality monitoring job definitions created after the specified time. |

Response (`ListModelQualityJobDefinitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionSummaries` | list<[MonitoringJobDefinitionSummary](shapes-6.md#monitoringjobdefinitionsummary)> |  | A list of summaries of model quality monitoring job definitions. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, Amazon SageMaker AI returns this token. To retrieve the next set of model quality monitoring job definitions, use it in the next request. |

### `ListModels`

- Lists models created with the `CreateModel` API.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListModels`
- CLI: `aws sagemaker list-models`
- boto3: `list_models` (client `sagemaker`)
- IAM actions: `sagemaker:ListModels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Models`, pageSize `MaxResults`

Request (`ListModelsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SortBy` | [ModelSortKey](shapes-6.md#modelsortkey) | no |  | Sorts the list of results. The default is `CreationTime`. |
| `SortOrder` | [OrderKey](shapes-7.md#orderkey) | no |  | The sort order for results. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to a previous `ListModels` request was truncated, the response includes a `NextToken`. To retrieve the next set of models, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of models to return in the response. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9-]+$` | A string in the model name. This filter returns only models whose name contains the specified string. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only models created before the specified time (timestamp). |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only models with a creation time greater than or equal to the specified time (timestamp). |

Response (`ListModelsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Models` | list<[ModelSummary](shapes-6.md#modelsummary)> |  | An array of `ModelSummary` objects, each of which lists a model. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of models, use it in the subsequent request. |

### `ListMonitoringAlertHistory`

- Gets a list of past alerts in a model monitoring schedule.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListMonitoringAlertHistory`
- CLI: `aws sagemaker list-monitoring-alert-history`
- boto3: `list_monitoring_alert_history` (client `sagemaker`)
- IAM actions: `sagemaker:ListMonitoringAlertHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MonitoringAlertHistory`, pageSize `MaxResults`

Request (`ListMonitoringAlertHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a monitoring schedule. |
| `MonitoringAlertName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a monitoring alert. |
| `SortBy` | [MonitoringAlertHistorySortKey](shapes-6.md#monitoringalerthistorysortkey) | no |  | The field used to sort results. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order, whether `Ascending` or `Descending`, of the alert history. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListMonitoringAlertHistory` request was truncated, the response includes a `NextToken`. To retrieve the next set of alerts in the history, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display. The default is 100. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only alerts created on or before the specified time. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only alerts created on or after the specified time. |
| `StatusEquals` | [MonitoringAlertStatus](shapes-6.md#monitoringalertstatus) | no |  | A filter that retrieves only alerts with a specific status. |

Response (`ListMonitoringAlertHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitoringAlertHistory` | list<[MonitoringAlertHistorySummary](shapes-6.md#monitoringalerthistorysummary)> |  | An alert history for a model monitoring schedule. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of alerts, use it in the subsequent request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListMonitoringAlerts`

- Gets the alerts for a single monitoring schedule.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListMonitoringAlerts`
- CLI: `aws sagemaker list-monitoring-alerts`
- boto3: `list_monitoring_alerts` (client `sagemaker`)
- IAM actions: `sagemaker:ListMonitoringAlerts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MonitoringAlertSummaries`, pageSize `MaxResults`

Request (`ListMonitoringAlertsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a monitoring schedule. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListMonitoringAlerts` request was truncated, the response includes a `NextToken`. To retrieve the next set of alerts in the history, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display. The default is 100. |

Response (`ListMonitoringAlertsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitoringAlertSummaries` | list<[MonitoringAlertSummary](shapes-6.md#monitoringalertsummary)> | length 1..100 | A JSON array where each element is a summary for a monitoring alert. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of alerts, use it in the subsequent request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListMonitoringExecutions`

- Returns list of all monitoring job executions.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListMonitoringExecutions`
- CLI: `aws sagemaker list-monitoring-executions`
- boto3: `list_monitoring_executions` (client `sagemaker`)
- IAM actions: `sagemaker:ListMonitoringExecutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MonitoringExecutionSummaries`, pageSize `MaxResults`

Request (`ListMonitoringExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of a specific schedule to fetch jobs for. |
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of a specific endpoint to fetch jobs for. |
| `SortBy` | [MonitoringExecutionSortKey](shapes-6.md#monitoringexecutionsortkey) | no |  | Whether to sort the results by the `Status`, `CreationTime`, or `ScheduledTime` field. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Whether to sort the results in `Ascending` or `Descending` order. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | The token returned if the response is truncated. To retrieve the next set of job executions, use it in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of jobs to return in the response. The default value is 10. |
| `ScheduledTimeBefore` | timestamp | no |  | Filter for jobs scheduled before a specified time. |
| `ScheduledTimeAfter` | timestamp | no |  | Filter for jobs scheduled after a specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only jobs created before a specified time. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only jobs created after a specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only jobs modified after a specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only jobs modified before a specified time. |
| `StatusEquals` | [ExecutionStatus](shapes-4.md#executionstatus) | no |  | A filter that retrieves only jobs with a specific status. |
| `MonitoringJobDefinitionName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Gets a list of the monitoring job runs of the specified monitoring job definitions. |
| `MonitoringTypeEquals` | [MonitoringType](shapes-6.md#monitoringtype) | no |  | A filter that returns only the monitoring job runs of the specified monitoring type. |

Response (`ListMonitoringExecutionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitoringExecutionSummaries` | list<[MonitoringExecutionSummary](shapes-6.md#monitoringexecutionsummary)> |  | A JSON array in which each element is a summary for a monitoring execution. |
| `NextToken` | string | length 0..8192; pattern `.*` | The token returned if the response is truncated. To retrieve the next set of job executions, use it in the next request. |

### `ListMonitoringSchedules`

- Returns list of all monitoring schedules.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListMonitoringSchedules`
- CLI: `aws sagemaker list-monitoring-schedules`
- boto3: `list_monitoring_schedules` (client `sagemaker`)
- IAM actions: `sagemaker:ListMonitoringSchedules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MonitoringScheduleSummaries`, pageSize `MaxResults`

Request (`ListMonitoringSchedulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of a specific endpoint to fetch schedules for. |
| `SortBy` | [MonitoringScheduleSortKey](shapes-6.md#monitoringschedulesortkey) | no |  | Whether to sort the results by the `Status`, `CreationTime`, or `ScheduledTime` field. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Whether to sort the results in `Ascending` or `Descending` order. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | The token returned if the response is truncated. To retrieve the next set of job executions, use it in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of jobs to return in the response. The default value is 10. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Filter for monitoring schedules whose name contains a specified string. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only monitoring schedules created before a specified time. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only monitoring schedules created after a specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only monitoring schedules modified before a specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only monitoring schedules modified after a specified time. |
| `StatusEquals` | [ScheduleStatus](shapes-9.md#schedulestatus) | no |  | A filter that returns only monitoring schedules modified before a specified time. |
| `MonitoringJobDefinitionName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Gets a list of the monitoring schedules for the specified monitoring job definition. |
| `MonitoringTypeEquals` | [MonitoringType](shapes-6.md#monitoringtype) | no |  | A filter that returns only the monitoring schedules for the specified monitoring type. |

Response (`ListMonitoringSchedulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitoringScheduleSummaries` | list<[MonitoringScheduleSummary](shapes-9.md#monitoringschedulesummary)> |  | A JSON array in which each element is a summary for a monitoring schedule. |
| `NextToken` | string | length 0..8192; pattern `.*` | The token returned if the response is truncated. To retrieve the next set of job executions, use it in the next request. |

### `ListNotebookInstanceLifecycleConfigs`

- Lists notebook instance lifestyle configurations created with the [CreateNotebookInstanceLifecycleConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateNotebookInstanceLifecycleConfig.html) API.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListNotebookInstanceLifecycleConfigs`
- CLI: `aws sagemaker list-notebook-instance-lifecycle-configs`
- boto3: `list_notebook_instance_lifecycle_configs` (client `sagemaker`)
- IAM actions: `sagemaker:ListNotebookInstanceLifecycleConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NotebookInstanceLifecycleConfigs`, pageSize `MaxResults`

Request (`ListNotebookInstanceLifecycleConfigsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of a `ListNotebookInstanceLifecycleConfigs` request was truncated, the response includes a `NextToken`. To get the next set of lifecycle configurations, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of lifecycle configurations to return in the response. |
| `SortBy` | [NotebookInstanceLifecycleConfigSortKey](shapes-7.md#notebookinstancelifecycleconfigsortkey) | no |  | Sorts the list of results. The default is `CreationTime`. |
| `SortOrder` | [NotebookInstanceLifecycleConfigSortOrder](shapes-7.md#notebookinstancelifecycleconfigsortorder) | no |  | The sort order for results. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9-]+$` | A string in the lifecycle configuration name. This filter returns only lifecycle configurations whose name contains the specified string. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only lifecycle configurations that were created before the specified time (timestamp). |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only lifecycle configurations that were created after the specified time (timestamp). |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only lifecycle configurations that were modified before the specified time (timestamp). |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only lifecycle configurations that were modified after the specified time (timestamp). |

Response (`ListNotebookInstanceLifecycleConfigsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker AI returns this token. To get the next set of lifecycle configurations, use it in the next request. |
| `NotebookInstanceLifecycleConfigs` | list<[NotebookInstanceLifecycleConfigSummary](shapes-7.md#notebookinstancelifecycleconfigsummary)> |  | An array of `NotebookInstanceLifecycleConfiguration` objects, each listing a lifecycle configuration. |

### `ListNotebookInstances`

- Returns a list of the SageMaker AI notebook instances in the requester's account in an Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListNotebookInstances`
- CLI: `aws sagemaker list-notebook-instances`
- boto3: `list_notebook_instances` (client `sagemaker`)
- IAM actions: `sagemaker:ListNotebookInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NotebookInstances`, pageSize `MaxResults`

Request (`ListNotebookInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to the `ListNotebookInstances` is truncated, the response includes a `NextToken`. You can use this token in your subsequent `ListNotebookInstances` request to fetch the next set of notebook instances.<br>Note:<br>You might specify a filter or a sort order in your request. When response is truncated, you must use the same values for the filer and sort order in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of notebook instances to return. |
| `SortBy` | [NotebookInstanceSortKey](shapes-7.md#notebookinstancesortkey) | no |  | The field to sort results by. The default is `Name`. |
| `SortOrder` | [NotebookInstanceSortOrder](shapes-7.md#notebookinstancesortorder) | no |  | The sort order for results. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9-]+$` | A string in the notebook instances' name. This filter returns only notebook instances whose name contains the specified string. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only notebook instances that were created before the specified time (timestamp). |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only notebook instances that were created after the specified time (timestamp). |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only notebook instances that were modified before the specified time (timestamp). |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only notebook instances that were modified after the specified time (timestamp). |
| `StatusEquals` | [NotebookInstanceStatus](shapes-7.md#notebookinstancestatus) | no |  | A filter that returns only notebook instances with the specified status. |
| `NotebookInstanceLifecycleConfigNameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | A string in the name of a notebook instances lifecycle configuration associated with this notebook instance. This filter returns only notebook instances associated with a lifecycle configuration with a name that contains the specified string. |
| `DefaultCodeRepositoryContains` | string | no | length 0..1024; pattern `^[a-zA-Z0-9-]+$` | A string in the name or URL of a Git repository associated with this notebook instance. This filter returns only notebook instances associated with a git repository with a name that contains the specified string. |
| `AdditionalCodeRepositoryEquals` | string | no | length 1..1024; pattern `^https://([^/]+)/?(.*)$\|^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | A filter that returns only notebook instances with associated with the specified git repository. |

Response (`ListNotebookInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | If the response to the previous `ListNotebookInstances` request was truncated, SageMaker AI returns this token. To retrieve the next set of notebook instances, use the token in the next request. |
| `NotebookInstances` | list<[NotebookInstanceSummary](shapes-7.md#notebookinstancesummary)> |  | An array of `NotebookInstanceSummary` objects, one for each notebook instance. |

### `ListOptimizationJobs`

- Lists the optimization jobs in your account and their properties.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListOptimizationJobs`
- CLI: `aws sagemaker list-optimization-jobs`
- boto3: `list_optimization_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListOptimizationJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OptimizationJobSummaries`, pageSize `MaxResults`

Request (`ListOptimizationJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token that you use to get the next set of results following a truncated response. If the response to the previous request was truncated, that response provides the value for this token. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of optimization jobs to return in the response. The default is 50. |
| `CreationTimeAfter` | timestamp | no |  | Filters the results to only those optimization jobs that were created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | Filters the results to only those optimization jobs that were created before the specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | Filters the results to only those optimization jobs that were updated after the specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | Filters the results to only those optimization jobs that were updated before the specified time. |
| `OptimizationContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Filters the results to only those optimization jobs that apply the specified optimization techniques. You can specify either `Quantization` or `Compilation`. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Filters the results to only those optimization jobs with a name that contains the specified string. |
| `StatusEquals` | [OptimizationJobStatus](shapes-7.md#optimizationjobstatus) | no |  | Filters the results to only those optimization jobs with the specified status. |
| `SortBy` | [ListOptimizationJobsSortBy](shapes-5.md#listoptimizationjobssortby) | no |  | The field by which to sort the optimization jobs in the response. The default is `CreationTime` |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Ascending` |

Response (`ListOptimizationJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OptimizationJobSummaries` | list<[OptimizationJobSummary](shapes-7.md#optimizationjobsummary)> |  | A list of optimization jobs and their properties that matches any of the filters you specified in the request. |
| `NextToken` | string | length 0..8192; pattern `.*` | The token to use in a subsequent request to get the next set of results following a truncated response. |

### `ListPartnerApps`

- Lists all of the SageMaker Partner AI Apps in an account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListPartnerApps`
- CLI: `aws sagemaker list-partner-apps`
- boto3: `list_partner_apps` (client `sagemaker`)
- IAM actions: `sagemaker:ListPartnerApps`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Summaries`, pageSize `MaxResults`

Request (`ListPartnerAppsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | This parameter defines the maximum number of results that can be returned in a single response. The `MaxResults` parameter is an upper bound, not a target. If there are more results available than the value specified, a `NextToken` is provided in the response. The `NextToken` indicates that the user should get the next set of results by providing this token as a part of a subsequent call. The default value for `MaxResults` is 10. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |

Response (`ListPartnerAppsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summaries` | list<[PartnerAppSummary](shapes-7.md#partnerappsummary)> |  | The information related to each of the SageMaker Partner AI Apps in an account. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |

### `ListPipelineExecutionSteps`

- Gets a list of `PipeLineExecutionStep` objects.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListPipelineExecutionSteps`
- CLI: `aws sagemaker list-pipeline-execution-steps`
- boto3: `list_pipeline_execution_steps` (client `sagemaker`)
- IAM actions: `sagemaker:ListPipelineExecutionSteps`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PipelineExecutionSteps`, pageSize `MaxResults`

Request (`ListPipelineExecutionStepsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineExecutionArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListPipelineExecutionSteps` request was truncated, the response includes a `NextToken`. To retrieve the next set of pipeline execution steps, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of pipeline execution steps to return in the response. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The field by which to sort results. The default is `CreatedTime`. |

Response (`ListPipelineExecutionStepsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineExecutionSteps` | list<[PipelineExecutionStep](shapes-11.md#pipelineexecutionstep)> | length 0..100 | A list of `PipeLineExecutionStep` objects. Each `PipeLineExecutionStep` consists of StepName, StartTime, EndTime, StepStatus, and Metadata. Metadata is an object with properties for each job that contains relevant information about the job created by the step. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of the previous `ListPipelineExecutionSteps` request was truncated, the response includes a `NextToken`. To retrieve the next set of pipeline execution steps, use the token in the next request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListPipelineExecutions`

- Gets a list of the pipeline executions.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListPipelineExecutions`
- CLI: `aws sagemaker list-pipeline-executions`
- boto3: `list_pipeline_executions` (client `sagemaker`)
- IAM actions: `sagemaker:ListPipelineExecutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PipelineExecutionSummaries`, pageSize `MaxResults`

Request (`ListPipelineExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineName` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/.*)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,255})$` | The name or Amazon Resource Name (ARN) of the pipeline. |
| `CreatedAfter` | timestamp | no |  | A filter that returns the pipeline executions that were created after a specified time. |
| `CreatedBefore` | timestamp | no |  | A filter that returns the pipeline executions that were created before a specified time. |
| `SortBy` | [SortPipelineExecutionsBy](shapes-9.md#sortpipelineexecutionsby) | no |  | The field by which to sort results. The default is `CreatedTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListPipelineExecutions` request was truncated, the response includes a `NextToken`. To retrieve the next set of pipeline executions, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of pipeline executions to return in the response. |
| `PipelineVersionAlias` | string | no | length 1..128; pattern `^[a-zA-Z0-9._\-]{1,128}$` | The alias of a pipeline version. The response includes only the executions of the version that has this alias when you make the request. If no version of the pipeline has this alias, the request fails with a `ResourceNotFound` error. |

Response (`ListPipelineExecutionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineExecutionSummaries` | list<[PipelineExecutionSummary](shapes-7.md#pipelineexecutionsummary)> | length 0..100 | Contains a sorted list of pipeline execution summary objects matching the specified filters. Each run summary includes the Amazon Resource Name (ARN) of the pipeline execution, the run date, and the status. This list can be empty. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of the previous `ListPipelineExecutions` request was truncated, the response includes a `NextToken`. To retrieve the next set of pipeline executions, use the token in the next request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListPipelineParametersForExecution`

- Gets a list of parameters for a pipeline execution.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListPipelineParametersForExecution`
- CLI: `aws sagemaker list-pipeline-parameters-for-execution`
- boto3: `list_pipeline_parameters_for_execution` (client `sagemaker`)
- IAM actions: `sagemaker:ListPipelineParametersForExecution`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PipelineParameters`, pageSize `MaxResults`

Request (`ListPipelineParametersForExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineExecutionArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListPipelineParametersForExecution` request was truncated, the response includes a `NextToken`. To retrieve the next set of parameters, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of parameters to return in the response. |

Response (`ListPipelineParametersForExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineParameters` | list<[Parameter](shapes-7.md#parameter)> | length 0..200 | Contains a list of pipeline parameters. This list can be empty. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of the previous `ListPipelineParametersForExecution` request was truncated, the response includes a `NextToken`. To retrieve the next set of parameters, use the token in the next request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListPipelineVersions`

- Gets a list of all versions of the pipeline.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListPipelineVersions`
- CLI: `aws sagemaker list-pipeline-versions`
- boto3: `list_pipeline_versions` (client `sagemaker`)
- IAM actions: `sagemaker:ListPipelineVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PipelineVersionSummaries`, pageSize `MaxResults`

Request (`ListPipelineVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineName` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/.*)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,255})$` | The Amazon Resource Name (ARN) of the pipeline. |
| `CreatedAfter` | timestamp | no |  | A filter that returns the pipeline versions that were created after a specified time. |
| `CreatedBefore` | timestamp | no |  | A filter that returns the pipeline versions that were created before a specified time. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for the results. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListPipelineVersions` request was truncated, the response includes a `NextToken`. To retrieve the next set of pipeline versions, use this token in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of pipeline versions to return in the response. |

Response (`ListPipelineVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineVersionSummaries` | list<[PipelineVersionSummary](shapes-7.md#pipelineversionsummary)> | length 0..100 | Contains a sorted list of pipeline version summary objects matching the specified filters. Each version summary includes the pipeline version ID, the creation date, and the last pipeline execution created from that version. This list can be empty. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of the previous `ListPipelineVersions` request was truncated, the response includes a `NextToken`. To retrieve the next set of pipeline versions, use this token in your next request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListPipelines`

- Gets a list of pipelines.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListPipelines`
- CLI: `aws sagemaker list-pipelines`
- boto3: `list_pipelines` (client `sagemaker`)
- IAM actions: `sagemaker:ListPipelines`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PipelineSummaries`, pageSize `MaxResults`

Request (`ListPipelinesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineNamePrefix` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The prefix of the pipeline name. |
| `CreatedAfter` | timestamp | no |  | A filter that returns the pipelines that were created after a specified time. |
| `CreatedBefore` | timestamp | no |  | A filter that returns the pipelines that were created before a specified time. |
| `SortBy` | [SortPipelinesBy](shapes-9.md#sortpipelinesby) | no |  | The field by which to sort results. The default is `CreatedTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListPipelines` request was truncated, the response includes a `NextToken`. To retrieve the next set of pipelines, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of pipelines to return in the response. |
| `ManagedBy` | [PipelineManagedBy](shapes-7.md#pipelinemanagedby) | no |  | Filters the pipelines by who manages them. Specify `AWS` to return pipelines that Amazon Web Services manages, or `CUSTOMER` to return pipelines that you created. If you don't specify a value, the response includes only pipelines that you created. |

Response (`ListPipelinesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineSummaries` | list<[PipelineSummary](shapes-7.md#pipelinesummary)> | length 0..100 | Contains a sorted list of `PipelineSummary` objects matching the specified filters. Each `PipelineSummary` consists of PipelineArn, PipelineName, ExperimentName, PipelineDescription, CreationTime, LastModifiedTime, LastRunTime, and RoleArn. This list can be empty. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of the previous `ListPipelines` request was truncated, the response includes a `NextToken`. To retrieve the next set of pipelines, use the token in the next request. |

### `ListProcessingJobs`

- Lists processing jobs that satisfy various filters.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListProcessingJobs`
- CLI: `aws sagemaker list-processing-jobs`
- boto3: `list_processing_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListProcessingJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProcessingJobSummaries`, pageSize `MaxResults`

Request (`ListProcessingJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only processing jobs created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only processing jobs created after the specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only processing jobs modified after the specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only processing jobs modified before the specified time. |
| `NameContains` | string | no |  | A string in the processing job name. This filter returns only processing jobs whose name contains the specified string. |
| `StatusEquals` | [ProcessingJobStatus](shapes-7.md#processingjobstatus) | no |  | A filter that retrieves only processing jobs with a specific status. |
| `SortBy` | [SortBy](shapes-9.md#sortby) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Ascending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListProcessingJobs` request was truncated, the response includes a `NextToken`. To retrieve the next set of processing jobs, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of processing jobs to return in the response. |

Response (`ListProcessingJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcessingJobSummaries` | list<[ProcessingJobSummary](shapes-7.md#processingjobsummary)> |  | An array of `ProcessingJobSummary` objects, each listing a processing job. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, Amazon SageMaker returns this token. To retrieve the next set of processing jobs, use it in the subsequent request. |

### `ListProjects`

- Gets a list of the projects in an Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListProjects`
- CLI: `aws sagemaker list-projects`
- boto3: `list_projects` (client `sagemaker`)
- IAM actions: `sagemaker:ListProjects`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProjectSummaryList`, pageSize `MaxResults`

Request (`ListProjectsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns the projects that were created after a specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns the projects that were created before a specified time. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of projects to return in the response. |
| `NameContains` | string | no | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | A filter that returns the projects whose name contains a specified string. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListProjects` request was truncated, the response includes a `NextToken`. To retrieve the next set of projects, use the token in the next request. |
| `SortBy` | [ProjectSortBy](shapes-8.md#projectsortby) | no |  | The field by which to sort results. The default is `CreationTime`. |
| `SortOrder` | [ProjectSortOrder](shapes-8.md#projectsortorder) | no |  | The sort order for results. The default is `Ascending`. |
| `ProjectType` | [ProjectType](shapes-8.md#projecttype) | no |  | A filter that returns only projects of the specified type. A `CLASSIC` filter also returns projects that have no project type. |

Response (`ListProjectsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectSummaryList` | list<[ProjectSummary](shapes-8.md#projectsummary)> |  | A list of summaries of projects. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of the previous `ListCompilationJobs` request was truncated, the response includes a `NextToken`. To retrieve the next set of model compilation jobs, use the token in the next request. |

### `ListResourceCatalogs`

- Lists Amazon SageMaker Catalogs based on given filters and orders. The maximum number of `ResourceCatalog`s viewable is 1000.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListResourceCatalogs`
- CLI: `aws sagemaker list-resource-catalogs`
- boto3: `list_resource_catalogs` (client `sagemaker`)
- IAM actions: `sagemaker:ListResourceCatalogs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceCatalogs`, pageSize `MaxResults`

Request (`ListResourceCatalogsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NameContains` | string | no | length 1..64 | A string that partially matches one or more `ResourceCatalog`s names. Filters `ResourceCatalog` by name. |
| `CreationTimeAfter` | timestamp | no |  | Use this parameter to search for `ResourceCatalog`s created after a specific date and time. |
| `CreationTimeBefore` | timestamp | no |  | Use this parameter to search for `ResourceCatalog`s created before a specific date and time. |
| `SortOrder` | [ResourceCatalogSortOrder](shapes-8.md#resourcecatalogsortorder) | no |  | The order in which the resource catalogs are listed. |
| `SortBy` | [ResourceCatalogSortBy](shapes-8.md#resourcecatalogsortby) | no |  | The value on which the resource catalog list is sorted. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results returned by `ListResourceCatalogs`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token to resume pagination of `ListResourceCatalogs` results. |

Response (`ListResourceCatalogsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceCatalogs` | list<[ResourceCatalog](shapes-8.md#resourcecatalog)> |  | A list of the requested `ResourceCatalog`s. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token to resume pagination of `ListResourceCatalogs` results. |

### `ListSpaces`

- Lists spaces.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListSpaces`
- CLI: `aws sagemaker list-spaces`
- boto3: `list_spaces` (client `sagemaker`)
- IAM actions: `sagemaker:ListSpaces`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Spaces`, pageSize `MaxResults`

Request (`ListSpacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |
| `MaxResults` | integer | no | range 1..100 | This parameter defines the maximum number of results that can be return in a single response. The `MaxResults` parameter is an upper bound, not a target. If there are more results available than the value specified, a `NextToken` is provided in the response. The `NextToken` indicates that the user should get the next set of results by providing this token as a part of a subsequent call. The default value for `MaxResults` is 10. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for the results. The default is `Ascending`. |
| `SortBy` | [SpaceSortKey](shapes-9.md#spacesortkey) | no |  | The parameter by which to sort the results. The default is `CreationTime`. |
| `DomainIdEquals` | string | no | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | A parameter to search for the domain ID. |
| `SpaceNameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A parameter by which to filter the results. |

Response (`ListSpacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Spaces` | list<[SpaceDetails](shapes-9.md#spacedetails)> |  | The list of spaces. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |

### `ListStageDevices`

- Lists devices allocated to the stage, containing detailed device information and deployment status.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListStageDevices`
- CLI: `aws sagemaker list-stage-devices`
- boto3: `list_stage_devices` (client `sagemaker`)
- IAM actions: `sagemaker:ListStageDevices`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DeviceDeploymentSummaries`, pageSize `MaxResults`

Request (`ListStageDevicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | The response from the last list when returning a list large enough to neeed tokening. |
| `MaxResults` | integer | no | range ..100 | The maximum number of requests to select. |
| `EdgeDeploymentPlanName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge deployment plan. |
| `ExcludeDevicesDeployedInOtherStage` | boolean | no |  | Toggle for excluding devices deployed in other stages. |
| `StageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the stage in the deployment. |

Response (`ListStageDevicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeviceDeploymentSummaries` | list<[DeviceDeploymentSummary](shapes-3.md#devicedeploymentsummary)> |  | List of summaries of devices allocated to the stage. |
| `NextToken` | string | length 0..8192; pattern `.*` | The token to use when calling the next page of results. |

### `ListStudioLifecycleConfigs`

- Lists the Amazon SageMaker AI Studio Lifecycle Configurations in your Amazon Web Services Account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListStudioLifecycleConfigs`
- CLI: `aws sagemaker list-studio-lifecycle-configs`
- boto3: `list_studio_lifecycle_configs` (client `sagemaker`)
- IAM actions: `sagemaker:ListStudioLifecycleConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StudioLifecycleConfigs`, pageSize `MaxResults`

Request (`ListStudioLifecycleConfigsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The total number of items to return in the response. If the total number of items available is more than the value specified, a `NextToken` is provided in the response. To resume pagination, provide the `NextToken` value in the as part of a subsequent call. The default value is 10. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to ListStudioLifecycleConfigs didn't return the full set of Lifecycle Configurations, the call returns a token for getting the next set of Lifecycle Configurations. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A string in the Lifecycle Configuration name. This filter returns only Lifecycle Configurations whose name contains the specified string. |
| `AppTypeEquals` | [StudioLifecycleConfigAppType](shapes-10.md#studiolifecycleconfigapptype) | no |  | A parameter to search for the App Type to which the Lifecycle Configuration is attached. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only Lifecycle Configurations created on or before the specified time. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only Lifecycle Configurations created on or after the specified time. |
| `ModifiedTimeBefore` | timestamp | no |  | A filter that returns only Lifecycle Configurations modified before the specified time. |
| `ModifiedTimeAfter` | timestamp | no |  | A filter that returns only Lifecycle Configurations modified after the specified time. |
| `SortBy` | [StudioLifecycleConfigSortKey](shapes-10.md#studiolifecycleconfigsortkey) | no |  | The property used to sort results. The default value is CreationTime. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order. The default value is Descending. |

Response (`ListStudioLifecycleConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |
| `StudioLifecycleConfigs` | list<[StudioLifecycleConfigDetails](shapes-10.md#studiolifecycleconfigdetails)> |  | A list of Lifecycle Configurations and their properties. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse)

### `ListSubscribedWorkteams`

- Gets a list of the work teams that you are subscribed to in the Amazon Web Services Marketplace. The list may be empty if no work team satisfies the filter specified in the `NameContains` parameter.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListSubscribedWorkteams`
- CLI: `aws sagemaker list-subscribed-workteams`
- boto3: `list_subscribed_workteams` (client `sagemaker`)
- IAM actions: `sagemaker:ListSubscribedWorkteams`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SubscribedWorkteams`, pageSize `MaxResults`

Request (`ListSubscribedWorkteamsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NameContains` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A string in the work team name. This filter returns only work teams whose name contains the specified string. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListSubscribedWorkteams` request was truncated, the response includes a `NextToken`. To retrieve the next set of labeling jobs, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of work teams to return in each page of the response. |

Response (`ListSubscribedWorkteamsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubscribedWorkteams` | list<[SubscribedWorkteam](shapes-10.md#subscribedworkteam)> |  | An array of `Workteam` objects, each describing a work team. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, Amazon SageMaker returns this token. To retrieve the next set of work teams, use it in the subsequent request. |

### `ListTags`

- Returns the tags for the specified SageMaker resource.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListTags`
- CLI: `aws sagemaker list-tags`
- boto3: `list_tags` (client `sagemaker`)
- IAM actions: `sagemaker:ListTags`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `MaxResults`

Request (`ListTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:aws[a-z-]*:sagemaker:[a-z0-9-]*:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource whose tags you want to retrieve. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to the previous `ListTags` request is truncated, SageMaker returns this token. To retrieve the next set of tags, use it in the subsequent request. |
| `MaxResults` | integer | no | range 50.. | Maximum number of tags to return. |

Response (`ListTagsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-10.md#tag)> | length 0..50 | An array of `Tag` objects, each with a tag key and a value. |
| `NextToken` | string | length 0..8192; pattern `.*` | If response is truncated, SageMaker includes a token in the response. You can use this token in your subsequent request to fetch next set of tokens. |

### `ListTrainingJobs`

- Lists training jobs.<br>Note:<br>When `StatusEquals` and `MaxResults` are set at the same time, the `MaxResults` number of training jobs are first retrieved ignoring the `StatusEquals` parameter and then they are filtered by the `StatusEquals` parameter, which is returned as a response.<br>For example, if `ListTrainingJobs` is invoked with the following parameters:<br>`{ ... MaxResults: 100, StatusEquals: InProgress ... }`<br>First, 100 trainings jobs with any status, including those other than `InProgress`, are selected (sorted according to the creation time, from the most current to the oldest). Next, those with a status of `InProgress` are returned.<br>You can quickly test the API using the following Amazon Web Services CLI code.<br>`aws sagemaker list-training-jobs --max-results 100 --status-equals InProgress`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListTrainingJobs`
- CLI: `aws sagemaker list-training-jobs`
- boto3: `list_training_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListTrainingJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrainingJobSummaries`, pageSize `MaxResults`

Request (`ListTrainingJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListTrainingJobs` request was truncated, the response includes a `NextToken`. To retrieve the next set of training jobs, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of training jobs to return in the response. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only training jobs created after the specified time (timestamp). |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only training jobs created before the specified time (timestamp). |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only training jobs modified after the specified time (timestamp). |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only training jobs modified before the specified time (timestamp). |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the training job name. This filter returns only training jobs whose name contains the specified string. |
| `StatusEquals` | [TrainingJobStatus](shapes-10.md#trainingjobstatus) | no |  | A filter that retrieves only training jobs with a specific status. |
| `SortBy` | [SortBy](shapes-9.md#sortby) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Ascending`. |
| `WarmPoolStatusEquals` | [WarmPoolResourceStatus](shapes-12.md#warmpoolresourcestatus) | no |  | A filter that retrieves only training jobs with a specific warm pool status. |
| `TrainingPlanArnEquals` | string | no | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the training plan to filter training jobs by. For more information about reserving GPU capacity for your SageMaker training jobs using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`. |

Response (`ListTrainingJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingJobSummaries` | list<[TrainingJobSummary](shapes-12.md#trainingjobsummary)> |  | An array of `TrainingJobSummary` objects, each listing a training job. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of training jobs, use it in the subsequent request. |

### `ListTrainingJobsForHyperParameterTuningJob`

- Gets a list of [TrainingJobSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TrainingJobSummary.html) objects that describe the training jobs that a hyperparameter tuning job launched.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListTrainingJobsForHyperParameterTuningJob`
- CLI: `aws sagemaker list-training-jobs-for-hyper-parameter-tuning-job`
- boto3: `list_training_jobs_for_hyper_parameter_tuning_job` (client `sagemaker`)
- IAM actions: `sagemaker:ListTrainingJobsForHyperParameterTuningJob`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrainingJobSummaries`, pageSize `MaxResults`

Request (`ListTrainingJobsForHyperParameterTuningJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HyperParameterTuningJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the tuning job whose training jobs you want to list. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListTrainingJobsForHyperParameterTuningJob` request was truncated, the response includes a `NextToken`. To retrieve the next set of training jobs, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of training jobs to return. The default value is 10. |
| `StatusEquals` | [TrainingJobStatus](shapes-10.md#trainingjobstatus) | no |  | A filter that returns only training jobs with the specified status. |
| `SortBy` | [TrainingJobSortByOptions](shapes-10.md#trainingjobsortbyoptions) | no |  | The field to sort results by. The default is `Name`.<br>If the value of this field is `FinalObjectiveMetricValue`, any training jobs that did not return an objective metric are not listed. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Ascending`. |

Response (`ListTrainingJobsForHyperParameterTuningJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingJobSummaries` | list<[HyperParameterTrainingJobSummary](shapes-10.md#hyperparametertrainingjobsummary)> |  | A list of [TrainingJobSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TrainingJobSummary.html) objects that describe the training jobs that the `ListTrainingJobsForHyperParameterTuningJob` request returned. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of this `ListTrainingJobsForHyperParameterTuningJob` request was truncated, the response includes a `NextToken`. To retrieve the next set of training jobs, use the token in the next request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListTrainingPlans`

- Retrieves a list of training plans for the current account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListTrainingPlans`
- CLI: `aws sagemaker list-training-plans`
- boto3: `list_training_plans` (client `sagemaker`)
- IAM actions: `sagemaker:ListTrainingPlans`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrainingPlanSummaries`, pageSize `MaxResults`

Request (`ListTrainingPlansRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token to continue pagination if more results are available. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |
| `StartTimeAfter` | timestamp | no |  | Filter to list only training plans with an actual start time after this date. |
| `StartTimeBefore` | timestamp | no |  | Filter to list only training plans with an actual start time before this date. |
| `SortBy` | [TrainingPlanSortBy](shapes-10.md#trainingplansortby) | no |  | The training plan field to sort the results by (e.g., StartTime, Status). |
| `SortOrder` | [TrainingPlanSortOrder](shapes-10.md#trainingplansortorder) | no |  | The order to sort the results (Ascending or Descending). |
| `Filters` | list<[TrainingPlanFilter](shapes-10.md#trainingplanfilter)> | no | length 1..5 | Additional filters to apply to the list of training plans. |

Response (`ListTrainingPlansResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | A token to continue pagination if more results are available. |
| `TrainingPlanSummaries` | list<[TrainingPlanSummary](shapes-10.md#trainingplansummary)> |  | A list of summary information for the training plans. |

### `ListTrainingSessions`

- Lists training sessions in your account. You can filter results by creation time, name, and status. The operation paginates results. To retrieve additional results, use the `NextToken` parameter.<br>The following operations are related to `ListTrainingSessions`:<br>- `CreateTrainingSession`<br>- `DescribeTrainingSession`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListTrainingSessions`
- CLI: `aws sagemaker list-training-sessions`
- boto3: `list_training_sessions` (client `sagemaker`)
- IAM actions: `sagemaker:ListTrainingSessions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrainingSessionSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListTrainingSessionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response was truncated, use the token returned in the previous response to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of training sessions to return in the response. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only training sessions created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only training sessions created before the specified time. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the training session name to filter results. Only sessions whose name contains the specified string are returned. |
| `StatusEquals` | [TrainingSessionStatus](shapes-11.md#trainingsessionstatus) | no |  | A filter that returns only training sessions with the specified status. |

Response (`ListTrainingSessionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, this token retrieves the next set of results. |
| `TrainingSessionSummaries` | list<[TrainingSessionSummary](shapes-11.md#trainingsessionsummary)> | length 0..100 | An array of `TrainingSessionSummary` objects that provide summary information about the training sessions. |

### `ListTransformJobs`

- Lists transform jobs.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListTransformJobs`
- CLI: `aws sagemaker list-transform-jobs`
- boto3: `list_transform_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListTransformJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransformJobSummaries`, pageSize `MaxResults`

Request (`ListTransformJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only transform jobs created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only transform jobs created before the specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only transform jobs modified after the specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only transform jobs modified before the specified time. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the transform job name. This filter returns only transform jobs whose name contains the specified string. |
| `StatusEquals` | [TransformJobStatus](shapes-11.md#transformjobstatus) | no |  | A filter that retrieves only transform jobs with a specific status. |
| `SortBy` | [SortBy](shapes-9.md#sortby) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListTransformJobs` request was truncated, the response includes a `NextToken`. To retrieve the next set of transform jobs, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of transform jobs to return in the response. The default value is `10`. |

Response (`ListTransformJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransformJobSummaries` | list<[TransformJobSummary](shapes-11.md#transformjobsummary)> |  | An array of `TransformJobSummary` objects. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, Amazon SageMaker returns this token. To retrieve the next set of transform jobs, use it in the next request. |

### `ListTrialComponents`

- Lists the trial components in your account. You can sort the list by trial component name or creation time. You can filter the list to show only components that were created in a specific time range. You can also filter on one of the following:<br>- `ExperimentName`<br>- `SourceArn`<br>- `TrialName`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListTrialComponents`
- CLI: `aws sagemaker list-trial-components`
- boto3: `list_trial_components` (client `sagemaker`)
- IAM actions: `sagemaker:ListTrialComponents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrialComponentSummaries`, pageSize `MaxResults`

Request (`ListTrialComponentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperimentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | A filter that returns only components that are part of the specified experiment. If you specify `ExperimentName`, you can't filter by `SourceArn` or `TrialName`. |
| `TrialName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | A filter that returns only components that are part of the specified trial. If you specify `TrialName`, you can't filter by `ExperimentName` or `SourceArn`. |
| `SourceArn` | string | no | length 0..256 | A filter that returns only components that have the specified source Amazon Resource Name (ARN). If you specify `SourceArn`, you can't filter by `ExperimentName` or `TrialName`. |
| `CreatedAfter` | timestamp | no |  | A filter that returns only components created after the specified time. |
| `CreatedBefore` | timestamp | no |  | A filter that returns only components created before the specified time. |
| `SortBy` | [SortTrialComponentsBy](shapes-9.md#sorttrialcomponentsby) | no |  | The property used to sort results. The default value is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order. The default value is `Descending`. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of components to return in the response. The default value is 10. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListTrialComponents` didn't return the full set of components, the call returns a token for getting the next set of components. |

Response (`ListTrialComponentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialComponentSummaries` | list<[TrialComponentSummary](shapes-11.md#trialcomponentsummary)> |  | A list of the summaries of your trial components. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of components, if there are any. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListTrials`

- Lists the trials in your account. Specify an experiment name to limit the list to the trials that are part of that experiment. Specify a trial component name to limit the list to the trials that associated with that trial component. The list can be filtered to show only trials that were created in a specific time range. The list can be sorted by trial name or creation time.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListTrials`
- CLI: `aws sagemaker list-trials`
- boto3: `list_trials` (client `sagemaker`)
- IAM actions: `sagemaker:ListTrials`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrialSummaries`, pageSize `MaxResults`

Request (`ListTrialsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperimentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | A filter that returns only trials that are part of the specified experiment. |
| `TrialComponentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | A filter that returns only trials that are associated with the specified trial component. |
| `CreatedAfter` | timestamp | no |  | A filter that returns only trials created after the specified time. |
| `CreatedBefore` | timestamp | no |  | A filter that returns only trials created before the specified time. |
| `SortBy` | [SortTrialsBy](shapes-9.md#sorttrialsby) | no |  | The property used to sort results. The default value is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order. The default value is `Descending`. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of trials to return in the response. The default value is 10. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListTrials` didn't return the full set of trials, the call returns a token for getting the next set of trials. |

Response (`ListTrialsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialSummaries` | list<[TrialSummary](shapes-11.md#trialsummary)> |  | A list of the summaries of your trials. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of trials, if there are any. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListUltraServersByReservedCapacity`

- Lists all UltraServers that are part of a specified reserved capacity.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListUltraServersByReservedCapacity`
- CLI: `aws sagemaker list-ultra-servers-by-reserved-capacity`
- boto3: `list_ultra_servers_by_reserved_capacity` (client `sagemaker`)
- IAM actions: `sagemaker:ListUltraServersByReservedCapacity`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `UltraServers`, pageSize `MaxResults`

Request (`ListUltraServersByReservedCapacityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedCapacityArn` | string | yes | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:reserved-capacity/` | The ARN of the reserved capacity to list UltraServers for. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of UltraServers to return in the response. The default value is 10. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |

Response (`ListUltraServersByReservedCapacityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. Use it in the next request to retrieve the next set of UltraServers. |
| `UltraServers` | list<[UltraServer](shapes-11.md#ultraserver)> | length 0..100 | A list of UltraServers that are part of the specified reserved capacity. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `ListStageDevices`: `sagemaker:ListStageDevices` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListStageDevices.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemaker/2017-07-24/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 14 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"); maps 1 operation(s) to a different set of actions (the documentation's set is shown). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service operations (sagemaker) (part 6/9)

## Signature / Usage

Operations of `sagemaker` (sdkId `SageMaker`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListAIBenchmarkJobs`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SageMaker.ListAIBenchmarkJobs
```

## Options / Props

### `ListAIBenchmarkJobs`

- Returns a list of AI benchmark jobs in your account. You can filter the results by name, status, and creation time, and sort the results. The response is paginated.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListAIBenchmarkJobs`
- CLI: `aws sagemaker list-ai-benchmark-jobs`
- boto3: `list_ai_benchmark_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListAIBenchmarkJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AIBenchmarkJobs`, pageSize `MaxResults`

Request (`ListAIBenchmarkJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of benchmark jobs to return in the response. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListAIBenchmarkJobs` didn't return the full set of jobs, the call returns a token for getting the next set. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the job name. This filter returns only jobs whose name contains the specified string. |
| `StatusEquals` | [AIBenchmarkJobStatus](shapes-1.md#aibenchmarkjobstatus) | no |  | A filter that returns only benchmark jobs with the specified status. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only jobs created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only jobs created before the specified time. |
| `SortBy` | [ListAIBenchmarkJobsSortBy](shapes-5.md#listaibenchmarkjobssortby) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Descending`. |

Response (`ListAIBenchmarkJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIBenchmarkJobs` | list<[AIBenchmarkJobSummary](shapes-1.md#aibenchmarkjobsummary)> |  | An array of `AIBenchmarkJobSummary` objects, one for each benchmark job that matches the specified filters. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, Amazon SageMaker AI returns this token. To retrieve the next set of jobs, use it in the subsequent request. |

### `ListAIRecommendationJobs`

- Returns a list of AI recommendation jobs in your account. You can filter the results by name, status, and creation time, and sort the results. The response is paginated.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListAIRecommendationJobs`
- CLI: `aws sagemaker list-ai-recommendation-jobs`
- boto3: `list_ai_recommendation_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListAIRecommendationJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AIRecommendationJobs`, pageSize `MaxResults`

Request (`ListAIRecommendationJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of recommendation jobs to return in the response. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListAIRecommendationJobs` didn't return the full set of jobs, the call returns a token for getting the next set. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the job name. This filter returns only jobs whose name contains the specified string. |
| `StatusEquals` | [AIRecommendationJobStatus](shapes-1.md#airecommendationjobstatus) | no |  | A filter that returns only recommendation jobs with the specified status. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only jobs created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only jobs created before the specified time. |
| `SortBy` | [ListAIRecommendationJobsSortBy](shapes-5.md#listairecommendationjobssortby) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Descending`. |

Response (`ListAIRecommendationJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIRecommendationJobs` | list<[AIRecommendationJobSummary](shapes-1.md#airecommendationjobsummary)> |  | An array of `AIRecommendationJobSummary` objects, one for each recommendation job that matches the specified filters. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, Amazon SageMaker AI returns this token. To retrieve the next set of jobs, use it in the subsequent request. |

### `ListAIWorkloadConfigs`

- Returns a list of AI workload configurations in your account. You can filter the results by name and creation time, and sort the results. The response is paginated.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListAIWorkloadConfigs`
- CLI: `aws sagemaker list-ai-workload-configs`
- boto3: `list_ai_workload_configs` (client `sagemaker`)
- IAM actions: `sagemaker:ListAIWorkloadConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AIWorkloadConfigs`, pageSize `MaxResults`

Request (`ListAIWorkloadConfigsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of AI workload configurations to return in the response. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListAIWorkloadConfigs` didn't return the full set of configurations, the call returns a token for getting the next set of configurations. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the configuration name. This filter returns only configurations whose name contains the specified string. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only configurations created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only configurations created before the specified time. |
| `SortBy` | [ListAIWorkloadConfigsSortBy](shapes-5.md#listaiworkloadconfigssortby) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Descending`. |

Response (`ListAIWorkloadConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIWorkloadConfigs` | list<[AIWorkloadConfigSummary](shapes-1.md#aiworkloadconfigsummary)> |  | An array of `AIWorkloadConfigSummary` objects, one for each AI workload configuration that matches the specified filters. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, Amazon SageMaker AI returns this token. To retrieve the next set of configurations, use it in the subsequent request. |

### `ListActions`

- Lists the actions in your account and their properties.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListActions`
- CLI: `aws sagemaker list-actions`
- boto3: `list_actions` (client `sagemaker`)
- IAM actions: `sagemaker:ListActions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ActionSummaries`, pageSize `MaxResults`

Request (`ListActionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceUri` | string | no | length 1..2048; pattern `.*` | A filter that returns only actions with the specified source URI. |
| `ActionType` | string | no | length 0..256 | A filter that returns only actions of the specified type. |
| `CreatedAfter` | timestamp | no |  | A filter that returns only actions created on or after the specified time. |
| `CreatedBefore` | timestamp | no |  | A filter that returns only actions created on or before the specified time. |
| `SortBy` | [SortActionsBy](shapes-9.md#sortactionsby) | no |  | The property used to sort results. The default value is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order. The default value is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListActions` didn't return the full set of actions, the call returns a token for getting the next set of actions. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of actions to return in the response. The default value is 10. |

Response (`ListActionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActionSummaries` | list<[ActionSummary](shapes-1.md#actionsummary)> |  | A list of actions and their properties. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of actions, if there are any. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListAlgorithms`

- Lists the machine learning algorithms that have been created.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListAlgorithms`
- CLI: `aws sagemaker list-algorithms`
- boto3: `list_algorithms` (client `sagemaker`)
- IAM actions: `sagemaker:ListAlgorithms`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AlgorithmSummaryList`, pageSize `MaxResults`

Request (`ListAlgorithmsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only algorithms created after the specified time (timestamp). |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only algorithms created before the specified time (timestamp). |
| `MaxResults` | integer | no | range 1..100 | The maximum number of algorithms to return in the response. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the algorithm name. This filter returns only algorithms whose name contains the specified string. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to a previous `ListAlgorithms` request was truncated, the response includes a `NextToken`. To retrieve the next set of algorithms, use the token in the next request. |
| `SortBy` | [AlgorithmSortBy](shapes-1.md#algorithmsortby) | no |  | The parameter by which to sort the results. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for the results. The default is `Ascending`. |

Response (`ListAlgorithmsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AlgorithmSummaryList` | list<[AlgorithmSummary](shapes-1.md#algorithmsummary)> |  | >An array of `AlgorithmSummary` objects, each of which lists an algorithm. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of algorithms, use it in the subsequent request. |

### `ListAliases`

- Lists the aliases of a specified image or image version.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListAliases`
- CLI: `aws sagemaker list-aliases`
- boto3: `list_aliases` (client `sagemaker`)
- IAM actions: `sagemaker:ListAliases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SageMakerImageVersionAliases`, pageSize `MaxResults`

Request (`ListAliasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the image. |
| `Alias` | string | no | length 1..128; pattern `^(?!^[.-])^([a-zA-Z0-9-_.]+)$` | The alias of the image version. |
| `Version` | integer | no | range 0.. | The version of the image. If image version is not specified, the aliases of all versions of the image are listed. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of aliases to return. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListAliases` didn't return the full set of aliases, the call returns a token for retrieving the next set of aliases. |

Response (`ListAliasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SageMakerImageVersionAliases` | list<string> |  | A list of SageMaker AI image version aliases. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of aliases, if more aliases exist. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListAppImageConfigs`

- Lists the AppImageConfigs in your account and their properties. The list can be filtered by creation time or modified time, and whether the AppImageConfig name contains a specified string.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListAppImageConfigs`
- CLI: `aws sagemaker list-app-image-configs`
- boto3: `list_app_image_configs` (client `sagemaker`)
- IAM actions: `sagemaker:ListAppImageConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AppImageConfigs`, pageSize `MaxResults`

Request (`ListAppImageConfigsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The total number of items to return in the response. If the total number of items available is more than the value specified, a `NextToken` is provided in the response. To resume pagination, provide the `NextToken` value in the as part of a subsequent call. The default value is 10. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListImages` didn't return the full set of AppImageConfigs, the call returns a token for getting the next set of AppImageConfigs. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A filter that returns only AppImageConfigs whose name contains the specified string. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only AppImageConfigs created on or before the specified time. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only AppImageConfigs created on or after the specified time. |
| `ModifiedTimeBefore` | timestamp | no |  | A filter that returns only AppImageConfigs modified on or before the specified time. |
| `ModifiedTimeAfter` | timestamp | no |  | A filter that returns only AppImageConfigs modified on or after the specified time. |
| `SortBy` | [AppImageConfigSortKey](shapes-1.md#appimageconfigsortkey) | no |  | The property used to sort results. The default value is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order. The default value is `Descending`. |

Response (`ListAppImageConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of AppImageConfigs, if there are any. |
| `AppImageConfigs` | list<[AppImageConfigDetails](shapes-5.md#appimageconfigdetails)> |  | A list of AppImageConfigs and their properties. |

### `ListApps`

- Lists apps.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListApps`
- CLI: `aws sagemaker list-apps`
- boto3: `list_apps` (client `sagemaker`)
- IAM actions: `sagemaker:ListApps`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Apps`, pageSize `MaxResults`

Request (`ListAppsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |
| `MaxResults` | integer | no | range 1..100 | This parameter defines the maximum number of results that can be return in a single response. The `MaxResults` parameter is an upper bound, not a target. If there are more results available than the value specified, a `NextToken` is provided in the response. The `NextToken` indicates that the user should get the next set of results by providing this token as a part of a subsequent call. The default value for `MaxResults` is 10. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for the results. The default is Ascending. |
| `SortBy` | [AppSortKey](shapes-1.md#appsortkey) | no |  | The parameter by which to sort the results. The default is CreationTime. |
| `DomainIdEquals` | string | no | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | A parameter to search for the domain ID. |
| `UserProfileNameEquals` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A parameter to search by user profile name. If `SpaceNameEquals` is set, then this value cannot be set. |
| `SpaceNameEquals` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A parameter to search by space name. If `UserProfileNameEquals` is set, then this value cannot be set. |

Response (`ListAppsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Apps` | list<[AppDetails](shapes-8.md#appdetails)> |  | The list of apps. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |

### `ListArtifacts`

- Lists the artifacts in your account and their properties.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListArtifacts`
- CLI: `aws sagemaker list-artifacts`
- boto3: `list_artifacts` (client `sagemaker`)
- IAM actions: `sagemaker:ListArtifacts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ArtifactSummaries`, pageSize `MaxResults`

Request (`ListArtifactsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceUri` | string | no | length 1..2048; pattern `.*` | A filter that returns only artifacts with the specified source URI. |
| `ArtifactType` | string | no | length 0..256 | A filter that returns only artifacts of the specified type. |
| `CreatedAfter` | timestamp | no |  | A filter that returns only artifacts created on or after the specified time. |
| `CreatedBefore` | timestamp | no |  | A filter that returns only artifacts created on or before the specified time. |
| `SortBy` | [SortArtifactsBy](shapes-9.md#sortartifactsby) | no |  | The property used to sort results. The default value is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order. The default value is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListArtifacts` didn't return the full set of artifacts, the call returns a token for getting the next set of artifacts. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of artifacts to return in the response. The default value is 10. |

Response (`ListArtifactsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArtifactSummaries` | list<[ArtifactSummary](shapes-1.md#artifactsummary)> |  | A list of artifacts and their properties. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of artifacts, if there are any. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListAssociations`

- Lists the associations in your account and their properties.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListAssociations`
- CLI: `aws sagemaker list-associations`
- boto3: `list_associations` (client `sagemaker`)
- IAM actions: `sagemaker:ListAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AssociationSummaries`, pageSize `MaxResults`

Request (`ListAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | A filter that returns only associations with the specified source ARN. |
| `DestinationArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | A filter that returns only associations with the specified destination Amazon Resource Name (ARN). |
| `SourceType` | string | no | length 0..256 | A filter that returns only associations with the specified source type. |
| `DestinationType` | string | no | length 0..256 | A filter that returns only associations with the specified destination type. |
| `AssociationType` | [AssociationEdgeType](shapes-1.md#associationedgetype) | no |  | A filter that returns only associations of the specified type. |
| `CreatedAfter` | timestamp | no |  | A filter that returns only associations created on or after the specified time. |
| `CreatedBefore` | timestamp | no |  | A filter that returns only associations created on or before the specified time. |
| `SortBy` | [SortAssociationsBy](shapes-9.md#sortassociationsby) | no |  | The property used to sort results. The default value is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order. The default value is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListAssociations` didn't return the full set of associations, the call returns a token for getting the next set of associations. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of associations to return in the response. The default value is 10. |

Response (`ListAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationSummaries` | list<[AssociationSummary](shapes-11.md#associationsummary)> |  | A list of associations and their properties. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of associations, if there are any. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListAutoMLJobs`

- Request a list of jobs.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListAutoMLJobs`
- CLI: `aws sagemaker list-auto-ml-jobs`
- boto3: `list_auto_ml_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListAutoMLJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AutoMLJobSummaries`, pageSize `MaxResults`

Request (`ListAutoMLJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | Request a list of jobs, using a filter for time. |
| `CreationTimeBefore` | timestamp | no |  | Request a list of jobs, using a filter for time. |
| `LastModifiedTimeAfter` | timestamp | no |  | Request a list of jobs, using a filter for time. |
| `LastModifiedTimeBefore` | timestamp | no |  | Request a list of jobs, using a filter for time. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Request a list of jobs, using a search filter for name. |
| `StatusEquals` | [AutoMLJobStatus](shapes-1.md#automljobstatus) | no |  | Request a list of jobs, using a filter for status. |
| `SortOrder` | [AutoMLSortOrder](shapes-2.md#automlsortorder) | no |  | The sort order for the results. The default is `Descending`. |
| `SortBy` | [AutoMLSortBy](shapes-2.md#automlsortby) | no |  | The parameter by which to sort the results. The default is `Name`. |
| `MaxResults` | integer | no | range 1..100 | Request a list of jobs up to a specified limit. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |

Response (`ListAutoMLJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoMLJobSummaries` | list<[AutoMLJobSummary](shapes-1.md#automljobsummary)> |  | Returns a summary list of jobs. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |

### `ListCandidates`

- Lists the candidates on a leaderboard. You can filter the candidates by dataset or by evaluation criteria, and sort them by creation time or by a metric.<br>For each evaluation criterion, `ListCandidates` returns the metrics from the candidate's most recent evaluation run. To get all of a candidate's evaluation metrics, use `GetCandidate`.<br>Changes that you make with `AddCandidate` or `DeleteCandidate` can take a short time to appear in `ListCandidates` results.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListCandidates`
- CLI: `aws sagemaker list-candidates`
- boto3: `list_candidates` (client `sagemaker`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListCandidatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LeaderboardArn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of the leaderboard. |
| `Filters` | [LeaderboardCandidateFilters](shapes-5.md#leaderboardcandidatefilters) | no |  | Filters that return only the candidates that match all of the filter values that you specify. |
| `SortBy` | [LeaderboardSortBy](shapes-5.md#leaderboardsortby) | no |  | The field to sort the candidates by. If you specify `METRIC`, you must also specify `SortMetric`. If you don't specify `SortBy`, the candidates are sorted by `CandidateId`. |
| `SortMetric` | [LeaderboardSortMetric](shapes-5.md#leaderboardsortmetric) | no |  | The metric to sort the candidates by. Required when `SortBy` is `METRIC`. The response includes only the candidates whose most recent evaluation run reports this metric. |
| `SortOrder` | [LeaderboardSortOrder](shapes-5.md#leaderboardsortorder) | no |  | The sort order. The default is `DESCENDING`. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of candidates to return in the response. The default is 20. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListCandidates` request was truncated, the response includes a `NextToken`. To retrieve the next set of candidates, use the token in the next request. Use the same `Filters`, `SortBy`, `SortMetric`, and `SortOrder` as in the previous request. Otherwise, `ListCandidates` returns a `ValidationException` error. |

Response (`ListCandidatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[LeaderboardCandidateSummary](shapes-5.md#leaderboardcandidatesummary)> | length 0..100 | The candidates on the leaderboard that match the request. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of candidates, use it in the next request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListCandidatesForAutoMLJob`

- List the candidates created for the job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListCandidatesForAutoMLJob`
- CLI: `aws sagemaker list-candidates-for-auto-ml-job`
- boto3: `list_candidates_for_auto_ml_job` (client `sagemaker`)
- IAM actions: `sagemaker:ListCandidatesForAutoMLJob`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Candidates`, pageSize `MaxResults`

Request (`ListCandidatesForAutoMLJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoMLJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | List the candidates created for the job by providing the job's name. |
| `StatusEquals` | [CandidateStatus](shapes-2.md#candidatestatus) | no |  | List the candidates for the job and filter by status. |
| `CandidateNameEquals` | string | no | length 1..64 | List the candidates for the job and filter by candidate name. |
| `SortOrder` | [AutoMLSortOrder](shapes-2.md#automlsortorder) | no |  | The sort order for the results. The default is `Ascending`. |
| `SortBy` | [CandidateSortBy](shapes-2.md#candidatesortby) | no |  | The parameter by which to sort the results. The default is `Descending`. |
| `MaxResults` | integer | no | range 1..300 | List the job's candidates up to a specified limit. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |

Response (`ListCandidatesForAutoMLJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Candidates` | list<[AutoMLCandidate](shapes-7.md#automlcandidate)> |  | Summaries about the `AutoMLCandidates`. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListCapacityReservations`

- Lists the SageMaker Capacity Reservations in your account.<br>An empty list is a valid response.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListCapacityReservations`
- CLI: `aws sagemaker list-capacity-reservations`
- boto3: `list_capacity_reservations` (client `sagemaker`)
- IAM actions: `sagemaker:ListCapacityReservations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityReservationSummaries`, pageSize `MaxResults`

Request (`ListCapacityReservationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. If more results are available, the response includes a `NextToken` value. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, the response includes a `NextToken` value. To retrieve the next set of results, use that token in your next request. |
| `Filters` | list<[CapacityReservationFilter](shapes-2.md#capacityreservationfilter)> | no | length 1..1 | A filter that returns only the reservations that match it. You can specify one filter. If you don't specify a filter, the response includes all reservations in your account. |

Response (`ListCapacityReservationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityReservationSummaries` | list<[CapacityReservationSummary](shapes-2.md#capacityreservationsummary)> |  | Summaries of the SageMaker Capacity Reservations in your account. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker AI returns this token. To retrieve the next set of results, use this token in your next request. |

### `ListClusterEvents`

- Retrieves a list of event summaries for a specified HyperPod cluster. The operation supports filtering, sorting, and pagination of results. This functionality is only supported when the `NodeProvisioningMode` is set to `Continuous`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListClusterEvents`
- CLI: `aws sagemaker list-cluster-events`
- boto3: `list_cluster_events` (client `sagemaker`)
- IAM actions: `sagemaker:ListClusterEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Events`, pageSize `MaxResults`

Request (`ListClusterEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The name or Amazon Resource Name (ARN) of the HyperPod cluster for which to list events. |
| `InstanceGroupName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the instance group to filter events. If specified, only events related to this instance group are returned. |
| `NodeId` | string | no | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The EC2 instance ID to filter events. If specified, only events related to this instance are returned. |
| `EventTimeAfter` | timestamp | no |  | The start of the time range for filtering events. Only events that occurred after this time are included in the results. |
| `EventTimeBefore` | timestamp | no |  | The end of the time range for filtering events. Only events that occurred before this time are included in the results. |
| `SortBy` | [EventSortBy](shapes-4.md#eventsortby) | no |  | The field to use for sorting the event list. Currently, the only supported value is `EventTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The order in which to sort the results. Valid values are `Ascending` or `Descending` (the default is `Descending`). |
| `ResourceType` | [ClusterEventResourceType](shapes-2.md#clustereventresourcetype) | no |  | The type of resource for which to filter events. Valid values are `Cluster`, `InstanceGroup`, or `Instance`. |
| `OperationId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier (UUID) of a cluster operation for which to filter events. If specified, only events associated with this operation are returned. This ID can be obtained from the `ListClusterOperations` operation. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of events to return in the response. Valid range is 1 to 100. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token to retrieve the next set of results. This token is obtained from the output of a previous `ListClusterEvents` call. |

Response (`ListClusterEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | A token to retrieve the next set of results. Include this token in subsequent `ListClusterEvents` calls to fetch more events. |
| `Events` | list<[ClusterEventSummary](shapes-2.md#clustereventsummary)> | length 0..100 | A list of event summaries matching the specified criteria. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListClusterExtensionVersions`

- Lists the versions of an extension that you can install on a SageMaker HyperPod cluster, from the highest version to the lowest. Use a version from this list as the `ExtensionVersion` in `CreateClusterExtension` or `UpdateClusterExtension`.<br>The list contains only versions that you can install. Versions that SageMaker HyperPod no longer offers for new installations don't appear. If SageMaker HyperPod doesn't offer an extension with the name that you specify, the response contains an empty list.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListClusterExtensionVersions`
- CLI: `aws sagemaker list-cluster-extension-versions`
- boto3: `list_cluster_extension_versions` (client `sagemaker`)
- IAM actions: `sagemaker:ListClusterExtensionVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ExtensionVersions`, pageSize `MaxResults`
- Read-only

Request (`ListClusterExtensionVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExtensionName` | string | yes | length 1..128; pattern `^[a-z]([a-z0-9]\|-[a-z0-9])*$` | The name of the extension whose versions you want to list, for example `sagemaker-observability`. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of versions to return in the response. If you don't specify a value, SageMaker HyperPod returns up to 100 versions. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListClusterExtensionVersions` request was truncated, the response includes a `NextToken`. To retrieve the next set of versions, use the token in the next request. |

Response (`ListClusterExtensionVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExtensionVersions` | list<[ExtensionVersionSummary](shapes-4.md#extensionversionsummary)> | length 0..100 | The versions of the extension that you can install, from the highest version to the lowest. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, a token that you can use in the next request to retrieve the next set of versions. |

### `ListClusterExtensions`

- Lists the extensions installed on a SageMaker HyperPod cluster.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListClusterExtensions`
- CLI: `aws sagemaker list-cluster-extensions`
- boto3: `list_cluster_extensions` (client `sagemaker`)
- IAM actions: `sagemaker:ListClusterExtensions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Extensions`, pageSize `MaxResults`
- Read-only

Request (`ListClusterExtensionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster whose extensions you want to list. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of extensions to return in the response. If you don't specify a value, SageMaker HyperPod returns up to 100 extensions. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListClusterExtensions` request was truncated, the response includes a `NextToken`. To retrieve the next set of extensions, use the token in the next request. When you use the `CreationTimeAfter` or `CreationTimeBefore` filters, a response can contain fewer extensions than `MaxResults`, or none, and still include a `NextToken`. Continue until the response doesn't include a `NextToken`. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns extensions created at or after the specified time. Timestamps are formatted according to the ISO 8601 standard. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns extensions created at or before the specified time. The acceptable formats are the same as the timestamp formats for `CreationTimeAfter`. |

Response (`ListClusterExtensionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Extensions` | list<[ExtensionSummary](shapes-4.md#extensionsummary)> | length 0..100 | The list of extensions installed on the cluster. |
| `NextToken` | string | length 0..8192; pattern `.*` | The next token specified for listing extensions on a SageMaker HyperPod cluster. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListClusterNodes`

- Retrieves the list of instances (also called nodes interchangeably) in a SageMaker HyperPod cluster.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListClusterNodes`
- CLI: `aws sagemaker list-cluster-nodes`
- boto3: `list_cluster_nodes` (client `sagemaker`)
- IAM actions: `sagemaker:ListClusterNodes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClusterNodeSummaries`, pageSize `MaxResults`

Request (`ListClusterNodesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The string name or the Amazon Resource Name (ARN) of the SageMaker HyperPod cluster in which you want to retrieve the list of nodes. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns nodes in a SageMaker HyperPod cluster created after the specified time. Timestamps are formatted according to the ISO 8601 standard.<br>Acceptable formats include:<br>- `YYYY-MM-DDThh:mm:ss.sssTZD` (UTC), for example, `2014-10-01T20:30:00.000Z`<br>- `YYYY-MM-DDThh:mm:ss.sssTZD` (with offset), for example, `2014-10-01T12:30:00.000-08:00`<br>- `YYYY-MM-DD`, for example, `2014-10-01`<br>- Unix time in seconds, for example, `1412195400`. This is also referred to as Unix Epoch time and represents the number of seconds since midnight, January 1, 1970 UTC.<br>For more information about the timestamp format, see [Timestamp](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp) in the Amazon Web Services Command Line Interface User Guide. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns nodes in a SageMaker HyperPod cluster created before the specified time. The acceptable formats are the same as the timestamp formats for `CreationTimeAfter`. For more information about the timestamp format, see [Timestamp](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp) in the Amazon Web Services Command Line Interface User Guide. |
| `InstanceGroupNameContains` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | A filter that returns the instance groups whose name contain a specified string. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of nodes to return in the response. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListClusterNodes` request was truncated, the response includes a `NextToken`. To retrieve the next set of cluster nodes, use the token in the next request. |
| `SortBy` | [ClusterSortBy](shapes-3.md#clustersortby) | no |  | The field by which to sort results. The default value is `CREATION_TIME`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default value is `Ascending`. |
| `IncludeNodeLogicalIds` | boolean | no |  | Specifies whether to include nodes that are still being provisioned in the response. When set to true, the response includes all nodes regardless of their provisioning status. When set to `False` (default), only nodes with assigned `InstanceIds` are returned. |

Response (`ListClusterNodesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | The next token specified for listing instances in a SageMaker HyperPod cluster. |
| `ClusterNodeSummaries` | list<[ClusterNodeSummary](shapes-11.md#clusternodesummary)> |  | The summaries of listed instances in a SageMaker HyperPod cluster |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListClusterOperations`

- Retrieves a list of operation summaries for a specified HyperPod cluster, such as scaling operations and deep health checks. The operation supports filtering, sorting, and pagination of results.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListClusterOperations`
- CLI: `aws sagemaker list-cluster-operations`
- boto3: `list_cluster_operations` (client `sagemaker`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClusterOperationSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListClusterOperationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The name or Amazon Resource Name (ARN) of the HyperPod cluster for which to list operations. |
| `Status` | [ClusterOperationStatus](shapes-3.md#clusteroperationstatus) | no |  | The operation status to filter by. If specified, only operations with this status are returned. Valid values are `InProgress`, `Superseded`, or `Done`. |
| `Type` | [ClusterOperationType](shapes-3.md#clusteroperationtype) | no |  | The operation type to filter by. If specified, only operations of this type are returned. Valid values are `Scaling` or `DeepHealthCheck`. |
| `CreationTimeAfter` | timestamp | no |  | The start of the time range for filtering operations. Only operations created after this time are included in the results. |
| `CreationTimeBefore` | timestamp | no |  | The end of the time range for filtering operations. Only operations created before this time are included in the results. |
| `SortBy` | [ClusterOperationSortBy](shapes-3.md#clusteroperationsortby) | no |  | The field to use for sorting the operation list. Currently, the only supported value is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The order in which to sort the results. Valid values are `Ascending` or `Descending` (the default is `Descending`). |
| `MaxResults` | integer | no | range 1..100 | The maximum number of operations to return in the response. Valid range is 1 to 100. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token to retrieve the next set of results. This token is obtained from the output of a previous `ListClusterOperations` call. |

Response (`ListClusterOperationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | A token to retrieve the next set of results. Include this token in subsequent `ListClusterOperations` calls to fetch more operations. |
| `ClusterOperationSummaries` | list<[ClusterOperationSummary](shapes-3.md#clusteroperationsummary)> |  | A list of operation summaries matching the specified criteria. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListClusterSchedulerConfigs`

- List the cluster policy configurations.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListClusterSchedulerConfigs`
- CLI: `aws sagemaker list-cluster-scheduler-configs`
- boto3: `list_cluster_scheduler_configs` (client `sagemaker`)
- IAM actions: `sagemaker:ListClusterSchedulerConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClusterSchedulerConfigSummaries`, pageSize `MaxResults`

Request (`ListClusterSchedulerConfigsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAfter` | timestamp | no |  | Filter for after this creation time. The input for this parameter is a Unix timestamp. To convert a date and time into a Unix timestamp, see [EpochConverter](https://www.epochconverter.com/). |
| `CreatedBefore` | timestamp | no |  | Filter for before this creation time. The input for this parameter is a Unix timestamp. To convert a date and time into a Unix timestamp, see [EpochConverter](https://www.epochconverter.com/). |
| `NameContains` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Filter for name containing this string. |
| `ClusterArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | Filter for ARN of the cluster. |
| `Status` | [SchedulerResourceStatus](shapes-9.md#schedulerresourcestatus) | no |  | Filter for status. |
| `SortBy` | [SortClusterSchedulerConfigBy](shapes-9.md#sortclusterschedulerconfigby) | no |  | Filter for sorting the list by a given value. For example, sort by name, creation time, or status. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The order of the list. By default, listed in `Descending` order according to by `SortBy`. To change the list order, you can specify `SortOrder` to be `Ascending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of cluster policies to list. |

Response (`ListClusterSchedulerConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterSchedulerConfigSummaries` | list<[ClusterSchedulerConfigSummary](shapes-9.md#clusterschedulerconfigsummary)> | length 0..100 | Summaries of the cluster policies. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |

### `ListClusters`

- Retrieves the list of SageMaker HyperPod clusters.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListClusters`
- CLI: `aws sagemaker list-clusters`
- boto3: `list_clusters` (client `sagemaker`)
- IAM actions: `sagemaker:ListClusters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClusterSummaries`, pageSize `MaxResults`

Request (`ListClustersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | Set a start time for the time range during which you want to list SageMaker HyperPod clusters. Timestamps are formatted according to the ISO 8601 standard.<br>Acceptable formats include:<br>- `YYYY-MM-DDThh:mm:ss.sssTZD` (UTC), for example, `2014-10-01T20:30:00.000Z`<br>- `YYYY-MM-DDThh:mm:ss.sssTZD` (with offset), for example, `2014-10-01T12:30:00.000-08:00`<br>- `YYYY-MM-DD`, for example, `2014-10-01`<br>- Unix time in seconds, for example, `1412195400`. This is also referred to as Unix Epoch time and represents the number of seconds since midnight, January 1, 1970 UTC.<br>For more information about the timestamp format, see [Timestamp](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp) in the Amazon Web Services Command Line Interface User Guide. |
| `CreationTimeBefore` | timestamp | no |  | Set an end time for the time range during which you want to list SageMaker HyperPod clusters. A filter that returns nodes in a SageMaker HyperPod cluster created before the specified time. The acceptable formats are the same as the timestamp formats for `CreationTimeAfter`. For more information about the timestamp format, see [Timestamp](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp) in the Amazon Web Services Command Line Interface User Guide. |
| `MaxResults` | integer | no | range 1..100 | Specifies the maximum number of clusters to evaluate for the operation (not necessarily the number of matching items). After SageMaker processes the number of clusters up to `MaxResults`, it stops the operation and returns the matching clusters up to that point. If all the matching clusters are desired, SageMaker will go through all the clusters until `NextToken` is empty. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Set the maximum number of instances to print in the list. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | Set the next token to retrieve the list of SageMaker HyperPod clusters. |
| `SortBy` | [ClusterSortBy](shapes-3.md#clustersortby) | no |  | The field by which to sort results. The default value is `CREATION_TIME`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default value is `Ascending`. |
| `TrainingPlanArn` | string | no | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the training plan to filter clusters by. For more information about reserving GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`. |

Response (`ListClustersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of the previous `ListClusters` request was truncated, the response includes a `NextToken`. To retrieve the next set of clusters, use the token in the next request. |
| `ClusterSummaries` | list<[ClusterSummary](shapes-3.md#clustersummary)> |  | The summaries of listed SageMaker HyperPod clusters. |

### `ListCodeRepositories`

- Gets a list of the Git repositories in your account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListCodeRepositories`
- CLI: `aws sagemaker list-code-repositories`
- boto3: `list_code_repositories` (client `sagemaker`)
- IAM actions: `sagemaker:ListCodeRepositories`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CodeRepositorySummaryList`, pageSize `MaxResults`

Request (`ListCodeRepositoriesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only Git repositories that were created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only Git repositories that were created before the specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only Git repositories that were last modified after the specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only Git repositories that were last modified before the specified time. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of Git repositories to return in the response. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9-]+$` | A string in the Git repositories name. This filter returns only repositories whose name contains the specified string. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of a `ListCodeRepositoriesOutput` request was truncated, the response includes a `NextToken`. To get the next set of Git repositories, use the token in the next request. |
| `SortBy` | [CodeRepositorySortBy](shapes-3.md#coderepositorysortby) | no |  | The field to sort results by. The default is `Name`. |
| `SortOrder` | [CodeRepositorySortOrder](shapes-3.md#coderepositorysortorder) | no |  | The sort order for results. The default is `Ascending`. |

Response (`ListCodeRepositoriesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CodeRepositorySummaryList` | list<[CodeRepositorySummary](shapes-4.md#coderepositorysummary)> |  | Gets a list of summaries of the Git repositories. Each summary specifies the following values for the repository:<br>- Name<br>- Amazon Resource Name (ARN)<br>- Creation time<br>- Last modified time<br>- Configuration information, including the URL location of the repository and the ARN of the Amazon Web Services Secrets Manager secret that contains the credentials used to access the repository. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of a `ListCodeRepositoriesOutput` request was truncated, the response includes a `NextToken`. To get the next set of Git repositories, use the token in the next request. |

### `ListCompilationJobs`

- Lists model compilation jobs that satisfy various filters.<br>To create a model compilation job, use [CreateCompilationJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateCompilationJob.html). To get information about a particular model compilation job you have created, use [DescribeCompilationJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeCompilationJob.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListCompilationJobs`
- CLI: `aws sagemaker list-compilation-jobs`
- boto3: `list_compilation_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListCompilationJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CompilationJobSummaries`, pageSize `MaxResults`

Request (`ListCompilationJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListCompilationJobs` request was truncated, the response includes a `NextToken`. To retrieve the next set of model compilation jobs, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of model compilation jobs to return in the response. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns the model compilation jobs that were created after a specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns the model compilation jobs that were created before a specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns the model compilation jobs that were modified after a specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns the model compilation jobs that were modified before a specified time. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A filter that returns the model compilation jobs whose name contains a specified string. |
| `StatusEquals` | [CompilationJobStatus](shapes-3.md#compilationjobstatus) | no |  | A filter that retrieves model compilation jobs with a specific `CompilationJobStatus` status. |
| `SortBy` | [ListCompilationJobsSortBy](shapes-5.md#listcompilationjobssortby) | no |  | The field by which to sort results. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Ascending`. |

Response (`ListCompilationJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CompilationJobSummaries` | list<[CompilationJobSummary](shapes-10.md#compilationjobsummary)> |  | An array of [CompilationJobSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CompilationJobSummary.html) objects, each describing a model compilation job. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, Amazon SageMaker AI returns this `NextToken`. To retrieve the next set of model compilation jobs, use this token in the next request. |

### `ListComputeQuotas`

- List the resource allocation definitions.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListComputeQuotas`
- CLI: `aws sagemaker list-compute-quotas`
- boto3: `list_compute_quotas` (client `sagemaker`)
- IAM actions: `sagemaker:ListComputeQuotas`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ComputeQuotaSummaries`, pageSize `MaxResults`

Request (`ListComputeQuotasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAfter` | timestamp | no |  | Filter for after this creation time. The input for this parameter is a Unix timestamp. To convert a date and time into a Unix timestamp, see [EpochConverter](https://www.epochconverter.com/). |
| `CreatedBefore` | timestamp | no |  | Filter for before this creation time. The input for this parameter is a Unix timestamp. To convert a date and time into a Unix timestamp, see [EpochConverter](https://www.epochconverter.com/). |
| `NameContains` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Filter for name containing this string. |
| `Status` | [SchedulerResourceStatus](shapes-9.md#schedulerresourcestatus) | no |  | Filter for status. |
| `ClusterArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | Filter for ARN of the cluster. |
| `SortBy` | [SortQuotaBy](shapes-9.md#sortquotaby) | no |  | Filter for sorting the list by a given value. For example, sort by name, creation time, or status. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The order of the list. By default, listed in `Descending` order according to by `SortBy`. To change the list order, you can specify `SortOrder` to be `Ascending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of compute allocation definitions to list. |

Response (`ListComputeQuotasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ComputeQuotaSummaries` | list<[ComputeQuotaSummary](shapes-9.md#computequotasummary)> | length 0..100 | Summaries of the compute allocation definitions. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |

### `ListContexts`

- Lists the contexts in your account and their properties.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListContexts`
- CLI: `aws sagemaker list-contexts`
- boto3: `list_contexts` (client `sagemaker`)
- IAM actions: `sagemaker:ListContexts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ContextSummaries`, pageSize `MaxResults`

Request (`ListContextsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceUri` | string | no | length 1..2048; pattern `.*` | A filter that returns only contexts with the specified source URI. |
| `ContextType` | string | no | length 0..256 | A filter that returns only contexts of the specified type. |
| `CreatedAfter` | timestamp | no |  | A filter that returns only contexts created on or after the specified time. |
| `CreatedBefore` | timestamp | no |  | A filter that returns only contexts created on or before the specified time. |
| `SortBy` | [SortContextsBy](shapes-9.md#sortcontextsby) | no |  | The property used to sort results. The default value is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order. The default value is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListContexts` didn't return the full set of contexts, the call returns a token for getting the next set of contexts. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of contexts to return in the response. The default value is 10. |

Response (`ListContextsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContextSummaries` | list<[ContextSummary](shapes-3.md#contextsummary)> |  | A list of contexts and their properties. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of contexts, if there are any. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListDataQualityJobDefinitions`

- Lists the data quality job definitions in your account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListDataQualityJobDefinitions`
- CLI: `aws sagemaker list-data-quality-job-definitions`
- boto3: `list_data_quality_job_definitions` (client `sagemaker`)
- IAM actions: `sagemaker:ListDataQualityJobDefinitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `JobDefinitionSummaries`, pageSize `MaxResults`

Request (`ListDataQualityJobDefinitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A filter that lists the data quality job definitions associated with the specified endpoint. |
| `SortBy` | [MonitoringJobDefinitionSortKey](shapes-6.md#monitoringjobdefinitionsortkey) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Whether to sort the results in `Ascending` or `Descending` order. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListDataQualityJobDefinitions` request was truncated, the response includes a `NextToken`. To retrieve the next set of transform jobs, use the token in the next request.> |
| `MaxResults` | integer | no | range 1..100 | The maximum number of data quality monitoring job definitions to return in the response. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the data quality monitoring job definition name. This filter returns only data quality monitoring job definitions whose name contains the specified string. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only data quality monitoring job definitions created before the specified time. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only data quality monitoring job definitions created after the specified time. |

Response (`ListDataQualityJobDefinitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionSummaries` | list<[MonitoringJobDefinitionSummary](shapes-6.md#monitoringjobdefinitionsummary)> |  | A list of data quality monitoring job definitions. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of the previous `ListDataQualityJobDefinitions` request was truncated, the response includes a `NextToken`. To retrieve the next set of data quality monitoring job definitions, use the token in the next request. |

### `ListDeviceFleets`

- Returns a list of devices in the fleet.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListDeviceFleets`
- CLI: `aws sagemaker list-device-fleets`
- boto3: `list_device_fleets` (client `sagemaker`)
- IAM actions: `sagemaker:ListDeviceFleets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DeviceFleetSummaries`, pageSize `MaxResults`

Request (`ListDeviceFleetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | The response from the last list when returning a list large enough to need tokening. |
| `MaxResults` | integer | no | range ..100 | The maximum number of results to select. |
| `CreationTimeAfter` | timestamp | no |  | Filter fleets where packaging job was created after specified time. |
| `CreationTimeBefore` | timestamp | no |  | Filter fleets where the edge packaging job was created before specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | Select fleets where the job was updated after X |
| `LastModifiedTimeBefore` | timestamp | no |  | Select fleets where the job was updated before X |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Filter for fleets containing this name in their fleet device name. |
| `SortBy` | [ListDeviceFleetsSortBy](shapes-5.md#listdevicefleetssortby) | no |  | The column to sort by. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | What direction to sort in. |

Response (`ListDeviceFleetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeviceFleetSummaries` | list<[DeviceFleetSummary](shapes-3.md#devicefleetsummary)> |  | Summary of the device fleet. |
| `NextToken` | string | length 0..8192; pattern `.*` | The response from the last list when returning a list large enough to need tokening. |

### `ListDevices`

- A list of devices.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListDevices`
- CLI: `aws sagemaker list-devices`
- boto3: `list_devices` (client `sagemaker`)
- IAM actions: `sagemaker:ListDevices`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DeviceSummaries`, pageSize `MaxResults`

Request (`ListDevicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | The response from the last list when returning a list large enough to need tokening. |
| `MaxResults` | integer | no | range ..100 | Maximum number of results to select. |
| `LatestHeartbeatAfter` | timestamp | no |  | Select fleets where the job was updated after X |
| `ModelName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A filter that searches devices that contains this name in any of their models. |
| `DeviceFleetName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Filter for fleets containing this name in their device fleet name. |

Response (`ListDevicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeviceSummaries` | list<[DeviceSummary](shapes-3.md#devicesummary)> |  | Summary of devices. |
| `NextToken` | string | length 0..8192; pattern `.*` | The response from the last list when returning a list large enough to need tokening. |

### `ListDomains`

- Lists the domains.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListDomains`
- CLI: `aws sagemaker list-domains`
- boto3: `list_domains` (client `sagemaker`)
- IAM actions: `sagemaker:ListDomains`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Domains`, pageSize `MaxResults`

Request (`ListDomainsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |
| `MaxResults` | integer | no | range 1..100 | This parameter defines the maximum number of results that can be return in a single response. The `MaxResults` parameter is an upper bound, not a target. If there are more results available than the value specified, a `NextToken` is provided in the response. The `NextToken` indicates that the user should get the next set of results by providing this token as a part of a subsequent call. The default value for `MaxResults` is 10. |

Response (`ListDomainsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Domains` | list<[DomainDetails](shapes-3.md#domaindetails)> |  | The list of domains. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |

### `ListEdgeDeploymentPlans`

- Lists all edge deployment plans.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListEdgeDeploymentPlans`
- CLI: `aws sagemaker list-edge-deployment-plans`
- boto3: `list_edge_deployment_plans` (client `sagemaker`)
- IAM actions: `sagemaker:ListEdgeDeploymentPlans`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EdgeDeploymentPlanSummaries`, pageSize `MaxResults`

Request (`ListEdgeDeploymentPlansRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | The response from the last list when returning a list large enough to need tokening. |
| `MaxResults` | integer | no | range ..100 | The maximum number of results to select (50 by default). |
| `CreationTimeAfter` | timestamp | no |  | Selects edge deployment plans created after this time. |
| `CreationTimeBefore` | timestamp | no |  | Selects edge deployment plans created before this time. |
| `LastModifiedTimeAfter` | timestamp | no |  | Selects edge deployment plans that were last updated after this time. |
| `LastModifiedTimeBefore` | timestamp | no |  | Selects edge deployment plans that were last updated before this time. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Selects edge deployment plans with names containing this name. |
| `DeviceFleetNameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Selects edge deployment plans with a device fleet name containing this name. |
| `SortBy` | [ListEdgeDeploymentPlansSortBy](shapes-5.md#listedgedeploymentplanssortby) | no |  | The column by which to sort the edge deployment plans. Can be one of `NAME`, `DEVICEFLEETNAME`, `CREATIONTIME`, `LASTMODIFIEDTIME`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The direction of the sorting (ascending or descending). |

Response (`ListEdgeDeploymentPlansResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EdgeDeploymentPlanSummaries` | list<[EdgeDeploymentPlanSummary](shapes-3.md#edgedeploymentplansummary)> |  | List of summaries of edge deployment plans. |
| `NextToken` | string | length 0..8192; pattern `.*` | The token to use when calling the next page of results. |

### `ListEdgePackagingJobs`

- Returns a list of edge packaging jobs.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListEdgePackagingJobs`
- CLI: `aws sagemaker list-edge-packaging-jobs`
- boto3: `list_edge_packaging_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListEdgePackagingJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EdgePackagingJobSummaries`, pageSize `MaxResults`

Request (`ListEdgePackagingJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | The response from the last list when returning a list large enough to need tokening. |
| `MaxResults` | integer | no | range ..100 | Maximum number of results to select. |
| `CreationTimeAfter` | timestamp | no |  | Select jobs where the job was created after specified time. |
| `CreationTimeBefore` | timestamp | no |  | Select jobs where the job was created before specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | Select jobs where the job was updated after specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | Select jobs where the job was updated before specified time. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Filter for jobs containing this name in their packaging job name. |
| `ModelNameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Filter for jobs where the model name contains this string. |
| `StatusEquals` | [EdgePackagingJobStatus](shapes-3.md#edgepackagingjobstatus) | no |  | The job status to filter for. |
| `SortBy` | [ListEdgePackagingJobsSortBy](shapes-5.md#listedgepackagingjobssortby) | no |  | Use to specify what column to sort by. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | What direction to sort by. |

Response (`ListEdgePackagingJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EdgePackagingJobSummaries` | list<[EdgePackagingJobSummary](shapes-3.md#edgepackagingjobsummary)> |  | Summaries of edge packaging jobs. |
| `NextToken` | string | length 0..8192; pattern `.*` | Token to use when calling the next page of results. |

### `ListEndpointConfigs`

- Lists endpoint configurations.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListEndpointConfigs`
- CLI: `aws sagemaker list-endpoint-configs`
- boto3: `list_endpoint_configs` (client `sagemaker`)
- IAM actions: `sagemaker:ListEndpointConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EndpointConfigs`, pageSize `MaxResults`

Request (`ListEndpointConfigsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SortBy` | [EndpointConfigSortKey](shapes-3.md#endpointconfigsortkey) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [OrderKey](shapes-7.md#orderkey) | no |  | The sort order for results. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListEndpointConfig` request was truncated, the response includes a `NextToken`. To retrieve the next set of endpoint configurations, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of training jobs to return in the response. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9-]+$` | A string in the endpoint configuration name. This filter returns only endpoint configurations whose name contains the specified string. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only endpoint configurations created before the specified time (timestamp). |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only endpoint configurations with a creation time greater than or equal to the specified time (timestamp). |

Response (`ListEndpointConfigsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointConfigs` | list<[EndpointConfigSummary](shapes-3.md#endpointconfigsummary)> |  | An array of endpoint configurations. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of endpoint configurations, use it in the subsequent request |

### `ListEndpoints`

- Lists endpoints.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListEndpoints`
- CLI: `aws sagemaker list-endpoints`
- boto3: `list_endpoints` (client `sagemaker`)
- IAM actions: `sagemaker:ListEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Endpoints`, pageSize `MaxResults`

Request (`ListEndpointsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SortBy` | [EndpointSortKey](shapes-3.md#endpointsortkey) | no |  | Sorts the list of results. The default is `CreationTime`. |
| `SortOrder` | [OrderKey](shapes-7.md#orderkey) | no |  | The sort order for results. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of a `ListEndpoints` request was truncated, the response includes a `NextToken`. To retrieve the next set of endpoints, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of endpoints to return in the response. This value defaults to 10. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9-]+$` | A string in endpoint names. This filter returns only endpoints whose name contains the specified string. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only endpoints that were created before the specified time (timestamp). |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only endpoints with a creation time greater than or equal to the specified time (timestamp). |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only endpoints that were modified before the specified timestamp. |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only endpoints that were modified after the specified timestamp. |
| `StatusEquals` | [EndpointStatus](shapes-3.md#endpointstatus) | no |  | A filter that returns only endpoints with the specified status. |

Response (`ListEndpointsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Endpoints` | list<[EndpointSummary](shapes-3.md#endpointsummary)> |  | An array or endpoint objects. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of training jobs, use it in the subsequent request. |

### `ListExperiments`

- Lists all the experiments in your account. The list can be filtered to show only experiments that were created in a specific time range. The list can be sorted by experiment name or creation time.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListExperiments`
- CLI: `aws sagemaker list-experiments`
- boto3: `list_experiments` (client `sagemaker`)
- IAM actions: `sagemaker:ListExperiments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ExperimentSummaries`, pageSize `MaxResults`

Request (`ListExperimentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAfter` | timestamp | no |  | A filter that returns only experiments created after the specified time. |
| `CreatedBefore` | timestamp | no |  | A filter that returns only experiments created before the specified time. |
| `SortBy` | [SortExperimentsBy](shapes-9.md#sortexperimentsby) | no |  | The property used to sort results. The default value is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order. The default value is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListExperiments` didn't return the full set of experiments, the call returns a token for getting the next set of experiments. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of experiments to return in the response. The default value is 10. |

Response (`ListExperimentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExperimentSummaries` | list<[ExperimentSummary](shapes-4.md#experimentsummary)> |  | A list of the summaries of your experiments. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of experiments, if there are any. |

### `ListFeatureGroups`

- List `FeatureGroup`s based on given filter and order.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListFeatureGroups`
- CLI: `aws sagemaker list-feature-groups`
- boto3: `list_feature_groups` (client `sagemaker`)
- IAM actions: `sagemaker:ListFeatureGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FeatureGroupSummaries`, pageSize `MaxResults`

Request (`ListFeatureGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NameContains` | string | no | length 1..64 | A string that partially matches one or more `FeatureGroup`s names. Filters `FeatureGroup`s by name. |
| `FeatureGroupStatusEquals` | [FeatureGroupStatus](shapes-4.md#featuregroupstatus) | no |  | A `FeatureGroup` status. Filters by `FeatureGroup` status. |
| `OfflineStoreStatusEquals` | [OfflineStoreStatusValue](shapes-7.md#offlinestorestatusvalue) | no |  | An `OfflineStore` status. Filters by `OfflineStore` status. |
| `CreationTimeAfter` | timestamp | no |  | Use this parameter to search for `FeatureGroups`s created after a specific date and time. |
| `CreationTimeBefore` | timestamp | no |  | Use this parameter to search for `FeatureGroups`s created before a specific date and time. |
| `SortOrder` | [FeatureGroupSortOrder](shapes-4.md#featuregroupsortorder) | no |  | The order in which feature groups are listed. |
| `SortBy` | [FeatureGroupSortBy](shapes-4.md#featuregroupsortby) | no |  | The value on which the feature group list is sorted. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results returned by `ListFeatureGroups`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token to resume pagination of `ListFeatureGroups` results. |

Response (`ListFeatureGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FeatureGroupSummaries` | list<[FeatureGroupSummary](shapes-7.md#featuregroupsummary)> |  | A summary of feature groups. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token to resume pagination of `ListFeatureGroups` results. |

### `ListFlowDefinitions`

- Returns information about the flow definitions in your account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListFlowDefinitions`
- CLI: `aws sagemaker list-flow-definitions`
- boto3: `list_flow_definitions` (client `sagemaker`)
- IAM actions: `sagemaker:ListFlowDefinitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FlowDefinitionSummaries`, pageSize `MaxResults`

Request (`ListFlowDefinitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only flow definitions with a creation time greater than or equal to the specified timestamp. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only flow definitions that were created before the specified timestamp. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | An optional value that specifies whether you want the results sorted in `Ascending` or `Descending` order. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token to resume pagination. |
| `MaxResults` | integer | no | range 1..100 | The total number of items to return. If the total number of available items is more than the value specified in `MaxResults`, then a `NextToken` will be provided in the output that you can use to resume pagination. |

Response (`ListFlowDefinitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlowDefinitionSummaries` | list<[FlowDefinitionSummary](shapes-4.md#flowdefinitionsummary)> |  | An array of objects describing the flow definitions. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token to resume pagination. |

### `ListGlobalInferenceGateways`

- Lists summaries of the global inference gateways in your account. You can filter the results by status.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListGlobalInferenceGateways`
- CLI: `aws sagemaker list-global-inference-gateways`
- boto3: `list_global_inference_gateways` (client `sagemaker`)
- IAM actions: `sagemaker:ListGlobalInferenceGateways`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `GlobalInferenceGatewaySummaries`, pageSize `MaxResults`
- Read-only

Request (`ListGlobalInferenceGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[GlobalInferenceGatewayFilter](shapes-4.md#globalinferencegatewayfilter)> | no | length 0..10 | The filters to apply to the results. You can filter by `Status`. Multiple filters are combined with a logical AND. |
| `NextToken` | string | no | length 1..8192 | If the result of the previous `ListGlobalInferenceGateways` request was truncated, the response includes a `NextToken`. To retrieve the next set of global inference gateways, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of global inference gateways to return in the response. |

Response (`ListGlobalInferenceGatewaysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalInferenceGatewaySummaries` | list<[GlobalInferenceGatewaySummary](shapes-4.md#globalinferencegatewaysummary)> | length 0..100 | The summaries of the global inference gateways. |
| `NextToken` | string | length 1..8192 | If the result of the previous `ListGlobalInferenceGateways` request was truncated, the response includes a `NextToken`. To retrieve the next set of global inference gateways, use the token in the next request. |

### `ListHubContentVersions`

- List hub content versions.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListHubContentVersions`
- CLI: `aws sagemaker list-hub-content-versions`
- boto3: `list_hub_content_versions` (client `sagemaker`)
- IAM actions: `sagemaker:ListHubContentVersions`

Request (`ListHubContentVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub to list the content versions of. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) | yes |  | The type of hub content to list versions of. |
| `HubContentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub content. |
| `MinVersion` | string | no | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The lower bound of the hub content versions to list. |
| `MaxSchemaVersion` | string | no | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The upper bound of the hub content schema version. |
| `CreationTimeBefore` | timestamp | no |  | Only list hub content versions that were created before the time specified. |
| `CreationTimeAfter` | timestamp | no |  | Only list hub content versions that were created after the time specified. |
| `SortBy` | [HubContentSortBy](shapes-4.md#hubcontentsortby) | no |  | Sort hub content versions by either name or creation time. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Sort hub content versions by ascending or descending order. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of hub content versions to list. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to a previous `ListHubContentVersions` request was truncated, the response includes a `NextToken`. To retrieve the next set of hub content versions, use the token in the next request. |

Response (`ListHubContentVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HubContentSummaries` | list<[HubContentInfo](shapes-4.md#hubcontentinfo)> |  | The summaries of the listed hub content versions. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of hub content versions, use it in the subsequent request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListHubContents`

- List the contents of a hub.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListHubContents`
- CLI: `aws sagemaker list-hub-contents`
- boto3: `list_hub_contents` (client `sagemaker`)
- IAM actions: `sagemaker:ListHubContents`

Request (`ListHubContentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub to list the contents of. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) | yes |  | The type of hub content to list. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Only list hub content if the name contains the specified string. |
| `MaxSchemaVersion` | string | no | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The upper bound of the hub content schema verion. |
| `CreationTimeBefore` | timestamp | no |  | Only list hub content that was created before the time specified. |
| `CreationTimeAfter` | timestamp | no |  | Only list hub content that was created after the time specified. |
| `SortBy` | [HubContentSortBy](shapes-4.md#hubcontentsortby) | no |  | Sort hub content versions by either name or creation time. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Sort hubs by ascending or descending order. |
| `MaxResults` | integer | no | range 1..100 | The maximum amount of hub content to list. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to a previous `ListHubContents` request was truncated, the response includes a `NextToken`. To retrieve the next set of hub content, use the token in the next request. |

Response (`ListHubContentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HubContentSummaries` | list<[HubContentInfo](shapes-4.md#hubcontentinfo)> |  | The summaries of the listed hub content. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of hub content, use it in the subsequent request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListHubs`

- List all existing hubs.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListHubs`
- CLI: `aws sagemaker list-hubs`
- boto3: `list_hubs` (client `sagemaker`)
- IAM actions: `sagemaker:ListHubs`

Request (`ListHubsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Only list hubs with names that contain the specified string. |
| `CreationTimeBefore` | timestamp | no |  | Only list hubs that were created before the time specified. |
| `CreationTimeAfter` | timestamp | no |  | Only list hubs that were created after the time specified. |
| `LastModifiedTimeBefore` | timestamp | no |  | Only list hubs that were last modified before the time specified. |
| `LastModifiedTimeAfter` | timestamp | no |  | Only list hubs that were last modified after the time specified. |
| `SortBy` | [HubSortBy](shapes-4.md#hubsortby) | no |  | Sort hubs by either name or creation time. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Sort hubs by ascending or descending order. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of hubs to list. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to a previous `ListHubs` request was truncated, the response includes a `NextToken`. To retrieve the next set of hubs, use the token in the next request. |

Response (`ListHubsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HubSummaries` | list<[HubInfo](shapes-4.md#hubinfo)> |  | The summaries of the listed hubs. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker returns this token. To retrieve the next set of hubs, use it in the subsequent request. |

### `ListHumanTaskUis`

- Returns information about the human task user interfaces in your account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListHumanTaskUis`
- CLI: `aws sagemaker list-human-task-uis`
- boto3: `list_human_task_uis` (client `sagemaker`)
- IAM actions: `sagemaker:ListHumanTaskUis`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `HumanTaskUiSummaries`, pageSize `MaxResults`

Request (`ListHumanTaskUisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only human task user interfaces with a creation time greater than or equal to the specified timestamp. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only human task user interfaces that were created before the specified timestamp. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | An optional value that specifies whether you want the results sorted in `Ascending` or `Descending` order. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token to resume pagination. |
| `MaxResults` | integer | no | range 1..100 | The total number of items to return. If the total number of available items is more than the value specified in `MaxResults`, then a `NextToken` will be provided in the output that you can use to resume pagination. |

Response (`ListHumanTaskUisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HumanTaskUiSummaries` | list<[HumanTaskUiSummary](shapes-4.md#humantaskuisummary)> |  | An array of objects describing the human task user interfaces. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token to resume pagination. |

### `ListHyperParameterTuningJobs`

- Gets a list of [HyperParameterTuningJobSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobSummary.html) objects that describe the hyperparameter tuning jobs launched in your account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListHyperParameterTuningJobs`
- CLI: `aws sagemaker list-hyper-parameter-tuning-jobs`
- boto3: `list_hyper_parameter_tuning_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListHyperParameterTuningJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `HyperParameterTuningJobSummaries`, pageSize `MaxResults`

Request (`ListHyperParameterTuningJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListHyperParameterTuningJobs` request was truncated, the response includes a `NextToken`. To retrieve the next set of tuning jobs, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of tuning jobs to return. The default value is 10. |
| `SortBy` | [HyperParameterTuningJobSortByOptions](shapes-4.md#hyperparametertuningjobsortbyoptions) | no |  | The field to sort results by. The default is `Name`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Ascending`. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the tuning job name. This filter returns only tuning jobs whose name contains the specified string. |
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only tuning jobs that were created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only tuning jobs that were created before the specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only tuning jobs that were modified after the specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only tuning jobs that were modified before the specified time. |
| `StatusEquals` | [HyperParameterTuningJobStatus](shapes-4.md#hyperparametertuningjobstatus) | no |  | A filter that returns only tuning jobs with the specified status. |

Response (`ListHyperParameterTuningJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HyperParameterTuningJobSummaries` | list<[HyperParameterTuningJobSummary](shapes-10.md#hyperparametertuningjobsummary)> |  | A list of [HyperParameterTuningJobSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobSummary.html) objects that describe the tuning jobs that the `ListHyperParameterTuningJobs` request returned. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of this `ListHyperParameterTuningJobs` request was truncated, the response includes a `NextToken`. To retrieve the next set of tuning jobs, use the token in the next request. |

### `ListImageVersions`

- Lists the versions of a specified image and their properties. The list can be filtered by creation time or modified time.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListImageVersions`
- CLI: `aws sagemaker list-image-versions`
- boto3: `list_image_versions` (client `sagemaker`)
- IAM actions: `sagemaker:ListImageVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ImageVersions`, pageSize `MaxResults`

Request (`ListImageVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only versions created on or after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only versions created on or before the specified time. |
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the image to list the versions of. |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only versions modified on or after the specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only versions modified on or before the specified time. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of versions to return in the response. The default value is 10. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListImageVersions` didn't return the full set of versions, the call returns a token for getting the next set of versions. |
| `SortBy` | [ImageVersionSortBy](shapes-4.md#imageversionsortby) | no |  | The property used to sort results. The default value is `CREATION_TIME`. |
| `SortOrder` | [ImageVersionSortOrder](shapes-4.md#imageversionsortorder) | no |  | The sort order. The default value is `DESCENDING`. |

Response (`ListImageVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageVersions` | list<[ImageVersion](shapes-4.md#imageversion)> |  | A list of versions and their properties. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of versions, if there are any. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListImages`

- Lists the images in your account and their properties. The list can be filtered by creation time or modified time, and whether the image name contains a specified string.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListImages`
- CLI: `aws sagemaker list-images`
- boto3: `list_images` (client `sagemaker`)
- IAM actions: `sagemaker:ListImages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Images`, pageSize `MaxResults`

Request (`ListImagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only images created on or after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only images created on or before the specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only images modified on or after the specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only images modified on or before the specified time. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of images to return in the response. The default value is 10. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-.]+$` | A filter that returns only images whose name contains the specified string. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous call to `ListImages` didn't return the full set of images, the call returns a token for getting the next set of images. |
| `SortBy` | [ImageSortBy](shapes-4.md#imagesortby) | no |  | The property used to sort results. The default value is `CREATION_TIME`. |
| `SortOrder` | [ImageSortOrder](shapes-4.md#imagesortorder) | no |  | The sort order. The default value is `DESCENDING`. |

Response (`ListImagesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Images` | list<[Image](shapes-4.md#image)> |  | A list of images and their properties. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of images, if there are any. |

### `ListInferenceComponents`

- Lists the inference components in your account and their properties.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListInferenceComponents`
- CLI: `aws sagemaker list-inference-components`
- boto3: `list_inference_components` (client `sagemaker`)
- IAM actions: `sagemaker:ListInferenceComponents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InferenceComponents`, pageSize `MaxResults`

Request (`ListInferenceComponentsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SortBy` | [InferenceComponentSortKey](shapes-5.md#inferencecomponentsortkey) | no |  | The field by which to sort the inference components in the response. The default is `CreationTime`. |
| `SortOrder` | [OrderKey](shapes-7.md#orderkey) | no |  | The sort order for results. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token that you use to get the next set of results following a truncated response. If the response to the previous request was truncated, that response provides the value for this token. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of inference components to return in the response. This value defaults to 10. |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9-]+$` | Filters the results to only those inference components with a name that contains the specified string. |
| `CreationTimeBefore` | timestamp | no |  | Filters the results to only those inference components that were created before the specified time. |
| `CreationTimeAfter` | timestamp | no |  | Filters the results to only those inference components that were created after the specified time. |
| `LastModifiedTimeBefore` | timestamp | no |  | Filters the results to only those inference components that were updated before the specified time. |
| `LastModifiedTimeAfter` | timestamp | no |  | Filters the results to only those inference components that were updated after the specified time. |
| `StatusEquals` | [InferenceComponentStatus](shapes-5.md#inferencecomponentstatus) | no |  | Filters the results to only those inference components with the specified status. |
| `EndpointNameEquals` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | An endpoint name to filter the listed inference components. The response includes only those inference components that are hosted at the specified endpoint. |
| `VariantNameEquals` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A production variant name to filter the listed inference components. The response includes only those inference components that are hosted at the specified variant. |

Response (`ListInferenceComponentsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceComponents` | list<[InferenceComponentSummary](shapes-5.md#inferencecomponentsummary)> |  | A list of inference components and their properties that matches any of the filters you specified in the request. |
| `NextToken` | string | length 0..8192; pattern `.*` | The token to use in a subsequent request to get the next set of results following a truncated response. |

### `ListInferenceExperiments`

- Returns the list of all inference experiments.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListInferenceExperiments`
- CLI: `aws sagemaker list-inference-experiments`
- boto3: `list_inference_experiments` (client `sagemaker`)
- IAM actions: `sagemaker:ListInferenceExperiments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InferenceExperiments`, pageSize `MaxResults`

Request (`ListInferenceExperimentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | Selects inference experiments whose names contain this name. |
| `Type` | [InferenceExperimentType](shapes-5.md#inferenceexperimenttype) | no |  | Selects inference experiments of this type. For the possible types of inference experiments, see [CreateInferenceExperiment](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateInferenceExperiment.html). |
| `StatusEquals` | [InferenceExperimentStatus](shapes-5.md#inferenceexperimentstatus) | no |  | Selects inference experiments which are in this status. For the possible statuses, see [DescribeInferenceExperiment](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeInferenceExperiment.html). |
| `CreationTimeAfter` | timestamp | no |  | Selects inference experiments which were created after this timestamp. |
| `CreationTimeBefore` | timestamp | no |  | Selects inference experiments which were created before this timestamp. |
| `LastModifiedTimeAfter` | timestamp | no |  | Selects inference experiments which were last modified after this timestamp. |
| `LastModifiedTimeBefore` | timestamp | no |  | Selects inference experiments which were last modified before this timestamp. |
| `SortBy` | [SortInferenceExperimentsBy](shapes-9.md#sortinferenceexperimentsby) | no |  | The column by which to sort the listed inference experiments. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The direction of sorting (ascending or descending). |
| `NextToken` | string | no | length 0..8192; pattern `.*` | The response from the last list when returning a list large enough to need tokening. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to select. |

Response (`ListInferenceExperimentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceExperiments` | list<[InferenceExperimentSummary](shapes-5.md#inferenceexperimentsummary)> |  | List of inference experiments. |
| `NextToken` | string | length 0..8192; pattern `.*` | The token to use when calling the next page of results. |

### `ListInferenceGateways`

- Lists the in-cluster inference gateways in a global inference gateway, in the order that they were added. Each summary includes the status of the in-cluster inference gateway and, if the status is `FAILED`, the reason for the failure. `DescribeGlobalInferenceGateway` doesn't return the in-cluster inference gateways; use this operation to list them.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListInferenceGateways`
- CLI: `aws sagemaker list-inference-gateways`
- boto3: `list_inference_gateways` (client `sagemaker`)
- IAM actions: `sagemaker:ListInferenceGateways`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InferenceGatewaySummaries`, pageSize `MaxResults`
- Read-only

Request (`ListInferenceGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..2048 | The name, Amazon Resource Name (ARN), or ID of the global inference gateway. |
| `Filters` | list<[GlobalInferenceGatewayMemberFilter](shapes-4.md#globalinferencegatewaymemberfilter)> | no | length 0..10 | The filters to apply to the results. You can filter by `Status` and `ClusterArn`. Multiple filters are combined with a logical AND. |
| `NextToken` | string | no | length 1..8192 | If the result of the previous `ListInferenceGateways` request was truncated, the response includes a `NextToken`. To retrieve the next set of in-cluster inference gateways, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of in-cluster inference gateways to return in the response. |

Response (`ListInferenceGatewaysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceGatewaySummaries` | list<[GlobalInferenceGatewayMemberSummary](shapes-4.md#globalinferencegatewaymembersummary)> | length 0..100 | The summaries of the in-cluster inference gateways, in the order that they were added. |
| `NextToken` | string | length 1..8192 | If the result of the previous `ListInferenceGateways` request was truncated, the response includes a `NextToken`. To retrieve the next set of in-cluster inference gateways, use the token in the next request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListInferenceRecommendationsJobSteps`

- Returns a list of the subtasks for an Inference Recommender job.<br>The supported subtasks are benchmarks, which evaluate the performance of your model on different instance types.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListInferenceRecommendationsJobSteps`
- CLI: `aws sagemaker list-inference-recommendations-job-steps`
- boto3: `list_inference_recommendations_job_steps` (client `sagemaker`)
- IAM actions: `sagemaker:ListInferenceRecommendationsJobSteps`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Steps`, pageSize `MaxResults`

Request (`ListInferenceRecommendationsJobStepsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name for the Inference Recommender job. |
| `Status` | [RecommendationJobStatus](shapes-8.md#recommendationjobstatus) | no |  | A filter to return benchmarks of a specified status. If this field is left empty, then all benchmarks are returned. |
| `StepType` | [RecommendationStepType](shapes-8.md#recommendationsteptype) | no |  | A filter to return details about the specified type of subtask.<br>`BENCHMARK`: Evaluate the performance of your model on different instance types. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token that you can specify to return more results from the list. Specify this field if you have a token that was returned from a previous request. |

Response (`ListInferenceRecommendationsJobStepsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Steps` | list<[InferenceRecommendationsJobStep](shapes-8.md#inferencerecommendationsjobstep)> |  | A list of all subtask details in Inference Recommender. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token that you can specify in your next request to return more results from the list. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `ListInferenceRecommendationsJobs`

- Lists recommendation jobs that satisfy various filters.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListInferenceRecommendationsJobs`
- CLI: `aws sagemaker list-inference-recommendations-jobs`
- boto3: `list_inference_recommendations_jobs` (client `sagemaker`)
- IAM actions: `sagemaker:ListInferenceRecommendationsJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InferenceRecommendationsJobs`, pageSize `MaxResults`

Request (`ListInferenceRecommendationsJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | A filter that returns only jobs created after the specified time (timestamp). |
| `CreationTimeBefore` | timestamp | no |  | A filter that returns only jobs created before the specified time (timestamp). |
| `LastModifiedTimeAfter` | timestamp | no |  | A filter that returns only jobs that were last modified after the specified time (timestamp). |
| `LastModifiedTimeBefore` | timestamp | no |  | A filter that returns only jobs that were last modified before the specified time (timestamp). |
| `NameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | A string in the job name. This filter returns only recommendations whose name contains the specified string. |
| `StatusEquals` | [RecommendationJobStatus](shapes-8.md#recommendationjobstatus) | no |  | A filter that retrieves only inference recommendations jobs with a specific status. |
| `SortBy` | [ListInferenceRecommendationsJobsSortBy](shapes-5.md#listinferencerecommendationsjobssortby) | no |  | The parameter by which to sort the results. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for the results. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the response to a previous `ListInferenceRecommendationsJobsRequest` request was truncated, the response includes a `NextToken`. To retrieve the next set of recommendations, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of recommendations to return in the response. |
| `ModelNameEquals` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | A filter that returns only jobs that were created for this model. |
| `ModelPackageVersionArnEquals` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | A filter that returns only jobs that were created for this versioned model package. |

Response (`ListInferenceRecommendationsJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceRecommendationsJobs` | list<[InferenceRecommendationsJob](shapes-8.md#inferencerecommendationsjob)> |  | The recommendations created from the Amazon SageMaker Inference Recommender job. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for getting the next set of recommendations, if there are any. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `ListDeviceFleets`: `sagemaker:ListDeviceFleets` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListDeviceFleets.html) | `ListDevices`: `sagemaker:ListDevices` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListDevices.html) | `ListEdgeDeploymentPlans`: `sagemaker:ListEdgeDeploymentPlans` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListEdgeDeploymentPlans.html) | `ListEdgePackagingJobs`: `sagemaker:ListEdgePackagingJobs` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListEdgePackagingJobs.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemaker/2017-07-24/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 14 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"); maps 1 operation(s) to a different set of actions (the documentation's set is shown). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

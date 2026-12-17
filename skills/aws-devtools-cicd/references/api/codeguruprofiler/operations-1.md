---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguruprofiler/service/2019-07-18/codeguruprofiler-2019-07-18.json
---

# Amazon CodeGuru Profiler operations (codeguruprofiler)

## Signature / Usage

Operations of `codeguruprofiler` (sdkId `CodeGuruProfiler`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddNotificationChannels`, built from the `smithy.api#http` trait; no values or body.

```http
POST /profilingGroups/{profilingGroupName}/notificationConfiguration HTTP/1.1
```

## Options / Props

### `AddNotificationChannels`

- Add up to 2 anomaly notifications channels for a profiling group.
- HTTP: `POST /profilingGroups/{profilingGroupName}/notificationConfiguration` (success 200)
- CLI: `aws codeguruprofiler add-notification-channels`
- boto3: `add_notification_channels` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:AddNotificationChannels`

Request (`AddNotificationChannelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group that we are setting up notifications for. |
| `channels` | list<[Channel](shapes-1.md#channel)> | body | yes | length 1..2 | One or 2 channels to report to when anomalies are detected. |

Response (`AddNotificationChannelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `notificationConfiguration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | body |  | The new notification configuration for this profiling group. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetFrameMetricData`

- Returns the time series of values for a requested list of frame metrics from a time period.
- HTTP: `POST /profilingGroups/{profilingGroupName}/frames/-/metrics` (success 200)
- CLI: `aws codeguruprofiler batch-get-frame-metric-data`
- boto3: `batch_get_frame_metric_data` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:BatchGetFrameMetricData`
- Read-only

Request (`BatchGetFrameMetricDataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group associated with the the frame metrics used to return the time series values. |
| `startTime` | timestamp | query `startTime` | no |  | The start time of the time period for the frame metrics used to return the time series values. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `endTime` | timestamp | query `endTime` | no |  | The end time of the time period for the returned time series values. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `period` | string | query `period` | no | length 1..64 | The duration of the frame metrics used to return the time series values. Specify using the ISO 8601 format. The maximum period duration is one day (`PT24H` or `P1D`). |
| `targetResolution` | string | query `targetResolution` | no |  | The requested resolution of time steps for the returned time series of values. If the requested target resolution is not available due to data not being retained we provide a best effort result by falling back to the most granular available resolution after the target resolution. There are 3 valid values.<br>- `P1D` — 1 day<br>- `PT1H` — 1 hour<br>- `PT5M` — 5 minutes |
| `frameMetrics` | list<[FrameMetric](shapes-1.md#framemetric)> | body | no |  | The details of the metrics that are used to request a time series of values. The metric includes the name of the frame, the aggregation type to calculate the metric value for the frame, and the thread states to use to get the count for the metric value of the frame. |

Response (`BatchGetFrameMetricDataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `startTime` | timestamp | body |  | The start time of the time period for the returned time series values. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `endTime` | timestamp | body |  | The end time of the time period for the returned time series values. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `resolution` | string | body |  | Resolution or granularity of the profile data used to generate the time series. This is the value used to jump through time steps in a time series. There are 3 valid values.<br>- `P1D` — 1 day<br>- `PT1H` — 1 hour<br>- `PT5M` — 5 minutes |
| `endTimes` | list<[TimestampStructure](shapes-1.md#timestampstructure)> | body |  | List of instances, or time steps, in the time series. For example, if the `period` is one day (`PT24H)`), and the `resolution` is five minutes (`PT5M`), then there are 288 `endTimes` in the list that are each five minutes appart. |
| `unprocessedEndTimes` | map<string, list<[TimestampStructure](shapes-1.md#timestampstructure)>> | body |  | List of instances which remained unprocessed. This will create a missing time step in the list of end times. |
| `frameMetricData` | list<[FrameMetricDatum](shapes-1.md#framemetricdatum)> | body |  | Details of the metrics to request a time series of values. The metric includes the name of the frame, the aggregation type to calculate the metric value for the frame, and the thread states to use to get the count for the metric value of the frame. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ConfigureAgent`

- Used by profiler agents to report their current state and to receive remote configuration updates. For example, `ConfigureAgent` can be used to tell an agent whether to profile or not and for how long to return profiling data.
- HTTP: `POST /profilingGroups/{profilingGroupName}/configureAgent` (success 200)
- CLI: `aws codeguruprofiler configure-agent`
- boto3: `configure_agent` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:ConfigureAgent`

Request (`ConfigureAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group for which the configured agent is collecting profiling data. |
| `fleetInstanceId` | string | body | no | length 1..255 | A universally unique identifier (UUID) for a profiling instance. For example, if the profiling instance is an Amazon EC2 instance, it is the instance ID. If it is an AWS Fargate container, it is the container's task ID. |
| `metadata` | map<string, string> | body | no |  | Metadata captured about the compute platform the agent is running on. It includes information about sampling and reporting. The valid fields are:<br>- `COMPUTE_PLATFORM` - The compute platform on which the agent is running<br>- `AGENT_ID` - The ID for an agent instance.<br>- `AWS_REQUEST_ID` - The AWS request ID of a Lambda invocation.<br>- `EXECUTION_ENVIRONMENT` - The execution environment a Lambda function is running on.<br>- `LAMBDA_FUNCTION_ARN` - The Amazon Resource Name (ARN) that is used to invoke a Lambda function.<br>- `LAMBDA_MEMORY_LIMIT_IN_MB` - The memory allocated to a Lambda function.<br>- `LAMBDA_REMAINING_TIME_IN_MILLISECONDS` - The time in milliseconds before execution of a Lambda function times out.<br>- `LAMBDA_TIME_GAP_BETWEEN_INVOKES_IN_MILLISECONDS` - The time in milliseconds between two invocations of a Lambda function.<br>- `LAMBDA_PREVIOUS_EXECUTION_TIME_IN_MILLISECONDS` - The time in milliseconds for the previous Lambda invocation. |

Response (`ConfigureAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [AgentConfiguration](shapes-1.md#agentconfiguration) | payload |  | An [`AgentConfiguration`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_AgentConfiguration.html) object that specifies if an agent profiles or not and for how long to return profiling data. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateProfilingGroup`

- Creates a profiling group.
- HTTP: `POST /profilingGroups` (success 201)
- CLI: `aws codeguruprofiler create-profiling-group`
- boto3: `create_profiling_group` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:CreateProfilingGroup`, `codeguru-profiler:TagResource`
- Idempotent

Request (`CreateProfilingGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | body | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group to create. |
| `computePlatform` | string | body | no |  | The compute platform of the profiling group. Use `AWSLambda` if your application runs on AWS Lambda. Use `Default` if your application runs on a compute platform that is not AWS Lambda, such an Amazon EC2 instance, an on-premises server, or a different platform. If not specified, `Default` is used. |
| `clientToken` | string | query `clientToken` | yes | length 1..64; pattern `^[\w-]+$` | Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the accidental creation of duplicate profiling groups if there are failures and retries. |
| `agentOrchestrationConfig` | [AgentOrchestrationConfig](shapes-1.md#agentorchestrationconfig) | body | no |  | Specifies whether profiling is enabled or disabled for the created profiling group. |
| `tags` | map<string, string> | body | no |  | A list of tags to add to the created profiling group. |

Response (`CreateProfilingGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profilingGroup` | [ProfilingGroupDescription](shapes-1.md#profilinggroupdescription) | payload |  | The returned [`ProfilingGroupDescription`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ProfilingGroupDescription.html) object that contains information about the created profiling group. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteProfilingGroup`

- Deletes a profiling group.
- HTTP: `DELETE /profilingGroups/{profilingGroupName}` (success 204)
- CLI: `aws codeguruprofiler delete-profiling-group`
- boto3: `delete_profiling_group` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:DeleteProfilingGroup`
- Idempotent

Request (`DeleteProfilingGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group to delete. |

Response (`DeleteProfilingGroupResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeProfilingGroup`

- Returns a [`ProfilingGroupDescription`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ProfilingGroupDescription.html) object that contains information about the requested profiling group.
- HTTP: `GET /profilingGroups/{profilingGroupName}` (success 200)
- CLI: `aws codeguruprofiler describe-profiling-group`
- boto3: `describe_profiling_group` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:DescribeProfilingGroup`
- Read-only

Request (`DescribeProfilingGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group to get information about. |

Response (`DescribeProfilingGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profilingGroup` | [ProfilingGroupDescription](shapes-1.md#profilinggroupdescription) | payload |  | The returned [`ProfilingGroupDescription`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ProfilingGroupDescription.html) object that contains information about the requested profiling group. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetFindingsReportAccountSummary`

- Returns a list of [`FindingsReportSummary`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_FindingsReportSummary.html) objects that contain analysis results for all profiling groups in your AWS account.
- HTTP: `GET /internal/findingsReports` (success 200)
- CLI: `aws codeguruprofiler get-findings-report-account-summary`
- boto3: `get_findings_report_account_summary` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:GetFindingsReportAccountSummary`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`GetFindingsReportAccountSummaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..64; pattern `^[\w-]+$` | The `nextToken` value returned from a previous paginated `GetFindingsReportAccountSummary` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results returned by `GetFindingsReportAccountSummary` in paginated output. When this parameter is used, `GetFindingsReportAccountSummary` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `GetFindingsReportAccountSummary` request with the returned `nextToken` value. |
| `dailyReportsOnly` | boolean | query `dailyReportsOnly` | no |  | A `Boolean` value indicating whether to only return reports from daily profiles. If set to `True`, only analysis data from daily profiles is returned. If set to `False`, analysis data is returned from smaller time windows (for example, one hour). |

Response (`GetFindingsReportAccountSummaryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportSummaries` | list<[FindingsReportSummary](shapes-1.md#findingsreportsummary)> | body |  | The return list of [`FindingsReportSummary`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_FindingsReportSummary.html) objects taht contain summaries of analysis results for all profiling groups in your AWS account. |
| `nextToken` | string | body | length 1..64; pattern `^[\w-]+$` | The `nextToken` value to include in a future `GetFindingsReportAccountSummary` request. When the results of a `GetFindingsReportAccountSummary` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetNotificationConfiguration`

- Get the current configuration for anomaly notifications for a profiling group.
- HTTP: `GET /profilingGroups/{profilingGroupName}/notificationConfiguration` (success 200)
- CLI: `aws codeguruprofiler get-notification-configuration`
- boto3: `get_notification_configuration` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:GetNotificationConfiguration`
- Read-only

Request (`GetNotificationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group we want to get the notification configuration for. |

Response (`GetNotificationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `notificationConfiguration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | body |  | The current notification configuration for this profiling group. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPolicy`

- Returns the JSON-formatted resource-based policy on a profiling group.
- HTTP: `GET /profilingGroups/{profilingGroupName}/policy` (success 200)
- CLI: `aws codeguruprofiler get-policy`
- boto3: `get_policy` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:GetPolicy`
- Read-only

Request (`GetPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group. |

Response (`GetPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body |  | The JSON-formatted resource-based policy attached to the `ProfilingGroup`. |
| `revisionId` | string | body | pattern `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}` | A unique identifier for the current revision of the returned policy. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetProfile`

- Gets the aggregated profile of a profiling group for a specified time range. Amazon CodeGuru Profiler collects posted agent profiles for a profiling group into aggregated profiles.<br>Note:<br>Because aggregated profiles expire over time `GetProfile` is not idempotent.<br>Specify the time range for the requested aggregated profile using 1 or 2 of the following parameters: `startTime`, `endTime`, `period`. The maximum time range allowed is 7 days. If you specify all 3 parameters, an exception is thrown. If you specify only `period`, the latest aggregated profile is returned.<br>Aggregated profiles are available with aggregation periods of 5 minutes, 1 hour, and 1 day, aligned to UTC. The aggregation period of an aggregated profile determines how long it is retained. For more information, see [`AggregatedProfileTime`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_AggregatedProfileTime.html). The aggregated profile's aggregation period determines how long it is retained by CodeGuru Profiler.<br>- If the aggregation period is 5 minutes, the aggregated profile is retained for 15 days.<br>- If the aggregation period is 1 hour, the aggregated profile is retained for 60 days.<br>- If the aggregation period is 1 day, the aggregated profile is retained for 3 years.<br>There are two use cases for calling `GetProfile`.<br>- If you want to return an aggregated profile that already exists, use [`ListProfileTimes`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ListProfileTimes.html) to view the time ranges of existing aggregated profiles. Use them in a `GetProfile` request to return a specific, existing aggregated profile.<br>- If you want to return an aggregated profile for a time range that doesn't align with an existing aggregated profile, then CodeGuru Profiler makes a best effort to combine existing aggregated profiles from the requested time range and return them as one aggregated profile.<br>If aggregated profiles do not exist for the full time range requested, then aggregated profiles for a smaller time range are returned. For example, if the requested time range is from 00:00 to 00:20, and the existing aggregated profiles are from 00:15 and 00:25, then the aggregated profiles from 00:15 to 00:20 are returned.
- HTTP: `GET /profilingGroups/{profilingGroupName}/profile` (success 200)
- CLI: `aws codeguruprofiler get-profile`
- boto3: `get_profile` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:GetProfile`
- Read-only

Request (`GetProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group to get. |
| `startTime` | timestamp | query `startTime` | no |  | The start time of the profile to get. Specify using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC.<br>If you specify `startTime`, then you must also specify `period` or `endTime`, but not both. |
| `period` | string | query `period` | no | length 1..64 | Used with `startTime` or `endTime` to specify the time range for the returned aggregated profile. Specify using the ISO 8601 format. For example, `P1DT1H1M1S`.<br>To get the latest aggregated profile, specify only `period`. |
| `endTime` | timestamp | query `endTime` | no |  | The end time of the requested profile. Specify using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC.<br>If you specify `endTime`, then you must also specify `period` or `startTime`, but not both. |
| `maxDepth` | integer | query `maxDepth` | no | range 1..10000 | The maximum depth of the stacks in the code that is represented in the aggregated profile. For example, if CodeGuru Profiler finds a method `A`, which calls method `B`, which calls method `C`, which calls method `D`, then the depth is 4. If the `maxDepth` is set to 2, then the aggregated profile contains representations of methods `A` and `B`. |
| `accept` | string | header `Accept` | no |  | The format of the returned profiling data. The format maps to the `Accept` and `Content-Type` headers of the HTTP request. You can specify one of the following: or the default .<br>- `application/json` — standard JSON format<br>- `application/x-amzn-ion` — the Amazon Ion data format. For more information, see [Amazon Ion](http://amzn.github.io/ion-docs/). |

Response (`GetProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profile` | blob | payload |  | Information about the profile. |
| `contentType` | string | header `Content-Type` |  | The content type of the profile in the payload. It is either `application/json` or the default `application/x-amzn-ion`. |
| `contentEncoding` | string | header `Content-Encoding` |  | The content encoding of the profile. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRecommendations`

- Returns a list of [`Recommendation`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_Recommendation.html) objects that contain recommendations for a profiling group for a given time period. A list of [`Anomaly`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_Anomaly.html) objects that contains details about anomalies detected in the profiling group for the same time period is also returned.
- HTTP: `GET /internal/profilingGroups/{profilingGroupName}/recommendations` (success 200)
- CLI: `aws codeguruprofiler get-recommendations`
- boto3: `get_recommendations` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:GetRecommendations`
- Read-only

Request (`GetRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group to get analysis data about. |
| `startTime` | timestamp | query `startTime` | yes |  | The end time of the profile to get analysis data about. You must specify `startTime` and `endTime`. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `endTime` | timestamp | query `endTime` | yes |  | The start time of the profile to get analysis data about. You must specify `startTime` and `endTime`. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `locale` | string | query `locale` | no |  | The language used to provide analysis. Specify using a string that is one of the following `BCP 47` language codes.<br>- `de-DE` - German, Germany<br>- `en-GB` - English, United Kingdom<br>- `en-US` - English, United States<br>- `es-ES` - Spanish, Spain<br>- `fr-FR` - French, France<br>- `it-IT` - Italian, Italy<br>- `ja-JP` - Japanese, Japan<br>- `ko-KR` - Korean, Republic of Korea<br>- `pt-BR` - Portugese, Brazil<br>- `zh-CN` - Chinese, China<br>- `zh-TW` - Chinese, Taiwan |

Response (`GetRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profilingGroupName` | string | body | length 1..255; pattern `^[\w-]+$` | The name of the profiling group the analysis data is about. |
| `profileStartTime` | timestamp | body |  | The start time of the profile the analysis data is about. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `profileEndTime` | timestamp | body |  | The end time of the profile the analysis data is about. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `recommendations` | list<[Recommendation](shapes-1.md#recommendation)> | body |  | The list of recommendations that the analysis found for this profile. |
| `anomalies` | list<[Anomaly](shapes-1.md#anomaly)> | body |  | The list of anomalies that the analysis has found for this profile. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFindingsReports`

- List the available reports for a given profiling group and time range.
- HTTP: `GET /internal/profilingGroups/{profilingGroupName}/findingsReports` (success 200)
- CLI: `aws codeguruprofiler list-findings-reports`
- boto3: `list_findings_reports` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:ListFindingsReports`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListFindingsReportsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group from which to search for analysis data. |
| `startTime` | timestamp | query `startTime` | yes |  | The start time of the profile to get analysis data about. You must specify `startTime` and `endTime`. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `endTime` | timestamp | query `endTime` | yes |  | The end time of the profile to get analysis data about. You must specify `startTime` and `endTime`. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `nextToken` | string | query `nextToken` | no | length 1..64; pattern `^[\w-]+$` | The `nextToken` value returned from a previous paginated `ListFindingsReportsRequest` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of report results returned by `ListFindingsReports` in paginated output. When this parameter is used, `ListFindingsReports` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListFindingsReports` request with the returned `nextToken` value. |
| `dailyReportsOnly` | boolean | query `dailyReportsOnly` | no |  | A `Boolean` value indicating whether to only return reports from daily profiles. If set to `True`, only analysis data from daily profiles is returned. If set to `False`, analysis data is returned from smaller time windows (for example, one hour). |

Response (`ListFindingsReportsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingsReportSummaries` | list<[FindingsReportSummary](shapes-1.md#findingsreportsummary)> | body |  | The list of analysis results summaries. |
| `nextToken` | string | body | length 1..64; pattern `^[\w-]+$` | The `nextToken` value to include in a future `ListFindingsReports` request. When the results of a `ListFindingsReports` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListProfileTimes`

- Lists the start times of the available aggregated profiles of a profiling group for an aggregation period within the specified time range.
- HTTP: `GET /profilingGroups/{profilingGroupName}/profileTimes` (success 200)
- CLI: `aws codeguruprofiler list-profile-times`
- boto3: `list_profile_times` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:ListProfileTimes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `profileTimes`, pageSize `maxResults`
- Read-only

Request (`ListProfileTimesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group. |
| `startTime` | timestamp | query `startTime` | yes |  | The start time of the time range from which to list the profiles. |
| `endTime` | timestamp | query `endTime` | yes |  | The end time of the time range from which to list the profiles. |
| `period` | string | query `period` | yes |  | The aggregation period. This specifies the period during which an aggregation profile collects posted agent profiles for a profiling group. There are 3 valid values.<br>- `P1D` — 1 day<br>- `PT1H` — 1 hour<br>- `PT5M` — 5 minutes |
| `orderBy` | string | query `orderBy` | no |  | The order (ascending or descending by start time of the profile) to use when listing profiles. Defaults to `TIMESTAMP_DESCENDING`. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of profile time results returned by `ListProfileTimes` in paginated output. When this parameter is used, `ListProfileTimes` only returns `maxResults` results in a single page with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListProfileTimes` request with the returned `nextToken` value. |
| `nextToken` | string | query `nextToken` | no | length 1..64; pattern `^[\w-]+$` | The `nextToken` value returned from a previous paginated `ListProfileTimes` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListProfileTimesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profileTimes` | list<[ProfileTime](shapes-1.md#profiletime)> | body |  | The list of start times of the available profiles for the aggregation period in the specified time range. |
| `nextToken` | string | body | length 1..64; pattern `^[\w-]+$` | The `nextToken` value to include in a future `ListProfileTimes` request. When the results of a `ListProfileTimes` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListProfilingGroups`

- Returns a list of profiling groups. The profiling groups are returned as [`ProfilingGroupDescription`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ProfilingGroupDescription.html) objects.
- HTTP: `GET /profilingGroups` (success 200)
- CLI: `aws codeguruprofiler list-profiling-groups`
- boto3: `list_profiling_groups` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:ListProfilingGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListProfilingGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..64; pattern `^[\w-]+$` | The `nextToken` value returned from a previous paginated `ListProfilingGroups` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of profiling groups results returned by `ListProfilingGroups` in paginated output. When this parameter is used, `ListProfilingGroups` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListProfilingGroups` request with the returned `nextToken` value. |
| `includeDescription` | boolean | query `includeDescription` | no |  | A `Boolean` value indicating whether to include a description. If `true`, then a list of [`ProfilingGroupDescription`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ProfilingGroupDescription.html) objects that contain detailed information about profiling groups is returned. If `false`, then a list of profiling group names is returned. |

Response (`ListProfilingGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profilingGroupNames` | list<string> | body |  | A returned list of profiling group names. A list of the names is returned only if `includeDescription` is `false`, otherwise a list of [`ProfilingGroupDescription`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ProfilingGroupDescription.html) objects is returned. |
| `profilingGroups` | list<[ProfilingGroupDescription](shapes-1.md#profilinggroupdescription)> | body |  | A returned list [`ProfilingGroupDescription`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ProfilingGroupDescription.html) objects. A list of [`ProfilingGroupDescription`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ProfilingGroupDescription.html) objects is returned only if `includeDescription` is `true`, otherwise a list of profiling group names is returned. |
| `nextToken` | string | body | length 1..64; pattern `^[\w-]+$` | The `nextToken` value to include in a future `ListProfilingGroups` request. When the results of a `ListProfilingGroups` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListTagsForResource`

- Returns a list of the tags that are assigned to a specified resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws codeguruprofiler list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource that contains the tags to return. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The list of tags assigned to the specified resource. This is the list of tags returned in the response. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PostAgentProfile`

- Submits profiling data to an aggregated profile of a profiling group. To get an aggregated profile that is created with this profiling data, use [`GetProfile`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_GetProfile.html).
- HTTP: `POST /profilingGroups/{profilingGroupName}/agentProfile` (success 204)
- CLI: `aws codeguruprofiler post-agent-profile`
- boto3: `post_agent_profile` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:PostAgentProfile`

Request (`PostAgentProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group with the aggregated profile that receives the submitted profiling data. |
| `agentProfile` | blob | payload | yes |  | The submitted profiling data. |
| `profileToken` | string | query `profileToken` | no | length 1..64; pattern `^[\w-]+$` | Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the accidental submission of duplicate profiling data if there are failures and retries. |
| `contentType` | string | header `Content-Type` | yes |  | The format of the submitted profiling data. The format maps to the `Accept` and `Content-Type` headers of the HTTP request. You can specify one of the following: or the default .<br>- `application/json` — standard JSON format<br>- `application/x-amzn-ion` — the Amazon Ion data format. For more information, see [Amazon Ion](http://amzn.github.io/ion-docs/). |

Response (`PostAgentProfileResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutPermission`

- Adds permissions to a profiling group's resource-based policy that are provided using an action group. If a profiling group doesn't have a resource-based policy, one is created for it using the permissions in the action group and the roles and users in the `principals` parameter.<br>The one supported action group that can be added is `agentPermission` which grants `ConfigureAgent` and `PostAgent` permissions. For more information, see [Resource-based policies in CodeGuru Profiler](https://docs.aws.amazon.com/codeguru/latest/profiler-ug/resource-based-policies.html) in the Amazon CodeGuru Profiler User Guide, [`ConfigureAgent`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ConfigureAgent.html), and [`PostAgentProfile`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_PostAgentProfile.html).<br>The first time you call `PutPermission` on a profiling group, do not specify a `revisionId` because it doesn't have a resource-based policy. Subsequent calls must provide a `revisionId` to specify which revision of the resource-based policy to add the permissions to.<br>The response contains the profiling group's JSON-formatted resource policy.
- HTTP: `PUT /profilingGroups/{profilingGroupName}/policy/{actionGroup}` (success 200)
- CLI: `aws codeguruprofiler put-permission`
- boto3: `put_permission` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:PutPermission`
- Idempotent

Request (`PutPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group to grant access to. |
| `actionGroup` | string | uri | yes |  | Specifies an action group that contains permissions to add to a profiling group resource. One action group is supported, `agentPermissions`, which grants permission to perform actions required by the profiling agent, `ConfigureAgent` and `PostAgentProfile` permissions. |
| `principals` | list<string> | body | yes | length 1..50 | A list ARNs for the roles and users you want to grant access to the profiling group. Wildcards are not are supported in the ARNs. |
| `revisionId` | string | body | no | pattern `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}` | A universally unique identifier (UUID) for the revision of the policy you are adding to the profiling group. Do not specify this when you add permissions to a profiling group for the first time. If a policy already exists on the profiling group, you must specify the `revisionId`. |

Response (`PutPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body |  | The JSON-formatted resource-based policy on the profiling group that includes the added permissions. |
| `revisionId` | string | body | pattern `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}` | A universally unique identifier (UUID) for the revision of the resource-based policy that includes the added permissions. The JSON-formatted policy is in the `policy` element of the response. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RemoveNotificationChannel`

- Remove one anomaly notifications channel for a profiling group.
- HTTP: `DELETE /profilingGroups/{profilingGroupName}/notificationConfiguration/{channelId}` (success 200)
- CLI: `aws codeguruprofiler remove-notification-channel`
- boto3: `remove_notification_channel` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:RemoveNotificationChannel`
- Idempotent

Request (`RemoveNotificationChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group we want to change notification configuration for. |
| `channelId` | string | uri | yes | pattern `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}` | The id of the channel that we want to stop receiving notifications. |

Response (`RemoveNotificationChannelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `notificationConfiguration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | body |  | The new notification configuration for this profiling group. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RemovePermission`

- Removes permissions from a profiling group's resource-based policy that are provided using an action group. The one supported action group that can be removed is `agentPermission` which grants `ConfigureAgent` and `PostAgent` permissions. For more information, see [Resource-based policies in CodeGuru Profiler](https://docs.aws.amazon.com/codeguru/latest/profiler-ug/resource-based-policies.html) in the Amazon CodeGuru Profiler User Guide, [`ConfigureAgent`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ConfigureAgent.html), and [`PostAgentProfile`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_PostAgentProfile.html).
- HTTP: `DELETE /profilingGroups/{profilingGroupName}/policy/{actionGroup}` (success 200)
- CLI: `aws codeguruprofiler remove-permission`
- boto3: `remove_permission` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:RemovePermission`

Request (`RemovePermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group. |
| `actionGroup` | string | uri | yes |  | Specifies an action group that contains the permissions to remove from a profiling group's resource-based policy. One action group is supported, `agentPermissions`, which grants `ConfigureAgent` and `PostAgentProfile` permissions. |
| `revisionId` | string | query `revisionId` | yes | pattern `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}` | A universally unique identifier (UUID) for the revision of the resource-based policy from which you want to remove permissions. |

Response (`RemovePermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body |  | The JSON-formatted resource-based policy on the profiling group after the specified permissions were removed. |
| `revisionId` | string | body | pattern `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}` | A universally unique identifier (UUID) for the revision of the resource-based policy after the specified permissions were removed. The updated JSON-formatted policy is in the `policy` element of the response. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SubmitFeedback`

- Sends feedback to CodeGuru Profiler about whether the anomaly detected by the analysis is useful or not.
- HTTP: `POST /internal/profilingGroups/{profilingGroupName}/anomalies/{anomalyInstanceId}/feedback` (success 204)
- CLI: `aws codeguruprofiler submit-feedback`
- boto3: `submit_feedback` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:SubmitFeedback`
- Read-only

Request (`SubmitFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group that is associated with the analysis data. |
| `anomalyInstanceId` | string | uri | yes | pattern `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}` | The universally unique identifier (UUID) of the [`AnomalyInstance`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_AnomalyInstance.html) object that is included in the analysis data. |
| `type` | string | body | yes |  | The feedback tpye. Thee are two valid values, `Positive` and `Negative`. |
| `comment` | string | body | no |  | Optional feedback about this anomaly. |

Response (`SubmitFeedbackResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Use to assign one or more tags to a resource.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws codeguruprofiler tag-resource`
- boto3: `tag_resource` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource that the tags are added to. |
| `tags` | map<string, string> | body | yes |  | The list of tags that are added to the specified resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Use to remove one or more tags from a resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws codeguruprofiler untag-resource`
- boto3: `untag_resource` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource that contains the tags to remove. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | A list of tag keys. Existing tags of resources with keys in this list are removed from the specified resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateProfilingGroup`

- Updates a profiling group.
- HTTP: `PUT /profilingGroups/{profilingGroupName}` (success 200)
- CLI: `aws codeguruprofiler update-profiling-group`
- boto3: `update_profiling_group` (client `codeguruprofiler`)
- IAM actions: `codeguru-profiler:UpdateProfilingGroup`
- Idempotent

Request (`UpdateProfilingGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profilingGroupName` | string | uri | yes | length 1..255; pattern `^[\w-]+$` | The name of the profiling group to update. |
| `agentOrchestrationConfig` | [AgentOrchestrationConfig](shapes-1.md#agentorchestrationconfig) | body | yes |  | Specifies whether profiling is enabled or disabled for a profiling group. |

Response (`UpdateProfilingGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profilingGroup` | [ProfilingGroupDescription](shapes-1.md#profilinggroupdescription) | payload |  | A [`ProfilingGroupDescription`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ProfilingGroupDescription.html) that contains information about the returned updated profiling group. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguruprofiler/service/2019-07-18/codeguruprofiler-2019-07-18.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguruprofiler.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/codeguruprofiler/2019-07-18/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codeguruprofiler/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

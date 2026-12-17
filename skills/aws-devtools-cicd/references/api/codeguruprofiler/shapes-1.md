---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguruprofiler/service/2019-07-18/codeguruprofiler-2019-07-18.json
---

# Amazon CodeGuru Profiler data types (codeguruprofiler)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codeguruprofiler`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguruprofiler/service/2019-07-18/codeguruprofiler-2019-07-18.json#L2808-L2821 (shape `NotificationConfiguration`, lines 2808-2821 of the model file, verbatim):

```json
    "com.amazonaws.codeguruprofiler#NotificationConfiguration": {
      "type": "structure",
      "members": {
        "channels": {
          "target": "com.amazonaws.codeguruprofiler#Channels",
          "traits": {
            "smithy.api#documentation": "<p>List of up to two channels to be used for sending notifications for events detected from\n         the application profile.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The configuration for notifications stored for each profiling group. This includes up to\n         to two channels and a list of event publishers associated with each channel.</p>"
      }
    },
```

## Options / Props

### AgentConfiguration

- Kind: structure
- The response of [`ConfigureAgent`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ConfigureAgent.html) that specifies if an agent profiles or not and for how long to return profiling data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `shouldProfile` | boolean | yes |  | A `Boolean` that specifies whether the profiling agent collects profiling data or not. Set to `true` to enable profiling. |
| `periodInSeconds` | integer | yes |  | How long a profiling agent should send profiling data using [`ConfigureAgent`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ConfigureAgent.html). For example, if this is set to 300, the profiling agent calls [`ConfigureAgent`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ConfigureAgent.html) every 5 minutes to submit the profiled data collected during that period. |
| `agentParameters` | map<string, string> | no |  | Parameters used by the profiler. The valid parameters are:<br>- `MaxStackDepth` - The maximum depth of the stacks in the code that is represented in the profile. For example, if CodeGuru Profiler finds a method `A`, which calls method `B`, which calls method `C`, which calls method `D`, then the depth is 4. If the `maxDepth` is set to 2, then the profiler evaluates `A` and `B`.<br>- `MemoryUsageLimitPercent` - The percentage of memory that is used by the profiler.<br>- `MinimumTimeForReportingInMilliseconds` - The minimum time in milliseconds between sending reports.<br>- `ReportingIntervalInMilliseconds` - The reporting interval in milliseconds used to report profiles.<br>- `SamplingIntervalInMilliseconds` - The sampling interval in milliseconds that is used to profile samples. |

### AgentOrchestrationConfig

- Kind: structure
- Specifies whether profiling is enabled or disabled for a profiling group. It is used by [`ConfigureAgent`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ConfigureAgent.html) to enable or disable profiling for a profiling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profilingEnabled` | boolean | yes |  | A `Boolean` that specifies whether the profiling agent collects profiling data or not. Set to `true` to enable profiling. |

### AggregatedProfileTime

- Kind: structure
- Specifies the aggregation period and aggregation start time for an aggregated profile. An aggregated profile is used to collect posted agent profiles during an aggregation period. There are three possible aggregation periods (1 day, 1 hour, or 5 minutes).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `start` | timestamp | no |  | The time that aggregation of posted agent profiles for a profiling group starts. The aggregation profile contains profiles posted by the agent starting at this time for an aggregation period specified by the `period` property of the `AggregatedProfileTime` object.<br>Specify `start` using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `period` | string | no |  | The aggregation period. This indicates the period during which an aggregation profile collects posted agent profiles for a profiling group. Use one of three valid durations that are specified using the ISO 8601 format.<br>- `P1D` — 1 day<br>- `PT1H` — 1 hour<br>- `PT5M` — 5 minutes |

### Anomaly

- Kind: structure
- Details about an anomaly in a specific metric of application profile. The anomaly is detected using analysis of the metric data over a period of time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metric` | [Metric](shapes-1.md#metric) | yes |  | Details about the metric that the analysis used when it detected the anomaly. The metric includes the name of the frame that was analyzed with the type and thread states used to derive the metric value for that frame. |
| `reason` | string | yes |  | The reason for which metric was flagged as anomalous. |
| `instances` | list<[AnomalyInstance](shapes-1.md#anomalyinstance)> | yes |  | A list of the instances of the detected anomalies during the requested period. |

### AnomalyInstance

- Kind: structure
- The specific duration in which the metric is flagged as anomalous.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The universally unique identifier (UUID) of an instance of an anomaly in a metric. |
| `startTime` | timestamp | yes |  | The start time of the period during which the metric is flagged as anomalous. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `endTime` | timestamp | no |  | The end time of the period during which the metric is flagged as anomalous. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `userFeedback` | [UserFeedback](shapes-1.md#userfeedback) | no |  | Feedback type on a specific instance of anomaly submitted by the user. |

### Channel

- Kind: structure
- Notification medium for users to get alerted for events that occur in application profile. We support SNS topic as a notification channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}` | Unique identifier for each `Channel` in the notification configuration of a Profiling Group. A random UUID for channelId is used when adding a channel to the notification configuration if not specified in the request. |
| `uri` | string | yes |  | Unique arn of the resource to be used for notifications. We support a valid SNS topic arn as a channel uri. |
| `eventPublishers` | list<string> | yes | length 1..1 | List of publishers for different type of events that may be detected in an application from the profile. Anomaly detection is the only event publisher in Profiler. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### FindingsReportSummary

- Kind: structure
- Information about potential recommendations that might be created from the analysis of profiling data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}` | The universally unique identifier (UUID) of the recommendation report. |
| `profilingGroupName` | string | no |  | The name of the profiling group that is associated with the analysis data. |
| `profileStartTime` | timestamp | no |  | The start time of the profile the analysis data is about. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `profileEndTime` | timestamp | no |  | The end time of the period during which the metric is flagged as anomalous. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `totalNumberOfFindings` | integer | no |  | The total number of different recommendations that were found by the analysis. |

### FrameMetric

- Kind: structure
- The frame name, metric type, and thread states. These are used to derive the value of the metric for the frame.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `frameName` | string | yes |  | Name of the method common across the multiple occurrences of a frame in an application profile. |
| `type` | string | yes |  | A type of aggregation that specifies how a metric for a frame is analyzed. The supported value `AggregatedRelativeTotalTime` is an aggregation of the metric value for one frame that is calculated across the occurrences of all frames in a profile. |
| `threadStates` | list<string> | yes |  | List of application runtime thread states used to get the counts for a frame a derive a metric value. |

### FrameMetricDatum

- Kind: structure
- Information about a frame metric and its values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `frameMetric` | [FrameMetric](shapes-1.md#framemetric) | yes |  |  |
| `values` | list<double> | yes |  | A list of values that are associated with a frame metric. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The server encountered an internal error and is unable to complete the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Match

- Kind: structure
- The part of a profile that contains a recommendation found during analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetFramesIndex` | integer | no |  | The target frame that triggered a match. |
| `frameAddress` | string | no |  | The location in the profiling graph that contains a recommendation found during analysis. |
| `thresholdBreachValue` | double | no |  | The value in the profile data that exceeded the recommendation threshold. |

### Metric

- Kind: structure
- Details about the metric that the analysis used when it detected the anomaly. The metric what is analyzed to create recommendations. It includes the name of the frame that was analyzed and the type and thread states used to derive the metric value for that frame.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `frameName` | string | yes |  | The name of the method that appears as a frame in any stack in a profile. |
| `type` | string | yes |  | A type that specifies how a metric for a frame is analyzed. The supported value `AggregatedRelativeTotalTime` is an aggregation of the metric value for one frame that is calculated across the occurences of all frames in a profile. |
| `threadStates` | list<string> | yes |  | The list of application runtime thread states that is used to calculate the metric value for the frame. |

### NotificationConfiguration

- Kind: structure
- The configuration for notifications stored for each profiling group. This includes up to to two channels and a list of event publishers associated with each channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `channels` | list<[Channel](shapes-1.md#channel)> | no | length 1..2 | List of up to two channels to be used for sending notifications for events detected from the application profile. |

### Pattern

- Kind: structure
- A set of rules used to make a recommendation during an analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The universally unique identifier (UUID) of this pattern. |
| `name` | string | no |  | The name for this pattern. |
| `description` | string | no |  | The description of the recommendation. This explains a potential inefficiency in a profiled application. |
| `resolutionSteps` | string | no |  | A string that contains the steps recommended to address the potential inefficiency. |
| `targetFrames` | list<list<string>> | no |  | A list of frame names that were searched during the analysis that generated a recommendation. |
| `thresholdPercent` | double | no | range 0..100; model default `0` | The percentage of time an application spends in one method that triggers a recommendation. The percentage of time is the same as the percentage of the total gathered sample counts during analysis. |
| `countersToAggregate` | list<string> | no |  | A list of the different counters used to determine if there is a match. |

### ProfileTime

- Kind: structure
- Contains the start time of a profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `start` | timestamp | no |  | The start time of a profile. It is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |

### ProfilingGroupDescription

- Kind: structure
- Contains information about a profiling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..255; pattern `^[\w-]+$` | The name of the profiling group. |
| `agentOrchestrationConfig` | [AgentOrchestrationConfig](shapes-1.md#agentorchestrationconfig) | no |  | An [`AgentOrchestrationConfig`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_AgentOrchestrationConfig.html) object that indicates if the profiling group is enabled for profiled or not. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) identifying the profiling group resource. |
| `createdAt` | timestamp | no |  | The time when the profiling group was created. Specify using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `updatedAt` | timestamp | no |  | The date and time when the profiling group was last updated. Specify using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `profilingStatus` | [ProfilingStatus](shapes-1.md#profilingstatus) | no |  | A [`ProfilingStatus`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_ProfilingStatus.html) object that includes information about the last time a profile agent pinged back, the last time a profile was received, and the aggregation period and start time for the most recent aggregated profile. |
| `computePlatform` | string | no |  | The compute platform of the profiling group. If it is set to `AWSLambda`, then the profiled application runs on AWS Lambda. If it is set to `Default`, then the profiled application runs on a compute platform that is not AWS Lambda, such an Amazon EC2 instance, an on-premises server, or a different platform. The default is `Default`. |
| `tags` | map<string, string> | no |  | A list of the tags that belong to this profiling group. |

### ProfilingStatus

- Kind: structure
- Profiling status includes information about the last time a profile agent pinged back, the last time a profile was received, and the aggregation period and start time for the most recent aggregated profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latestAgentProfileReportedAt` | timestamp | no |  | The date and time when the most recent profile was received. Specify using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `latestAggregatedProfile` | [AggregatedProfileTime](shapes-1.md#aggregatedprofiletime) | no |  | An [`AggregatedProfileTime`](https://docs.aws.amazon.com/codeguru/latest/profiler-api/API_AggregatedProfileTime.html) object that contains the aggregation period and start time for an aggregated profile. |
| `latestAgentOrchestratedAt` | timestamp | no |  | The date and time when the profiling agent most recently pinged back. Specify using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |

### Recommendation

- Kind: structure
- A potential improvement that was found from analyzing the profiling data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allMatchesCount` | integer | yes |  | How many different places in the profile graph triggered a match. |
| `allMatchesSum` | double | yes |  | How much of the total sample count is potentially affected. |
| `pattern` | [Pattern](shapes-1.md#pattern) | yes |  | The pattern that analysis recognized in the profile to make this recommendation. |
| `topMatches` | list<[Match](shapes-1.md#match)> | yes |  | List of the matches with most impact. |
| `startTime` | timestamp | yes |  | The start time of the profile that was used by this analysis. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| `endTime` | timestamp | yes |  | End time of the profile that was used by this analysis. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource specified in the request does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded your service quota. To perform the requested action, remove some of the relevant resources, or use [Service Quotas](https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html) to request a service quota increase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### TimestampStructure

- Kind: structure
- A data type that contains a `Timestamp` object. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | timestamp | yes |  | A `Timestamp`. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |

### UserFeedback

- Kind: structure
- Feedback that can be submitted for each instance of an anomaly by the user. Feedback is be used for improvements in generating recommendations for the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | Optional `Positive` or `Negative` feedback submitted by the user about whether the recommendation is useful or not. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The parameter is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguruprofiler/service/2019-07-18/codeguruprofiler-2019-07-18.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

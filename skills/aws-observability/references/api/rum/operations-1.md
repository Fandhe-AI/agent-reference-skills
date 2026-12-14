---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rum/service/2018-05-10/rum-2018-05-10.json
---

# CloudWatch RUM operations (rum)

## Signature / Usage

Operations of `rum` (sdkId `RUM`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchCreateRumMetricDefinitions`, built from the `smithy.api#http` trait; no values or body.

```http
POST /rummetrics/{AppMonitorName}/metrics HTTP/1.1
```

## Options / Props

### `BatchCreateRumMetricDefinitions`

- Specifies the extended metrics and custom metrics that you want a CloudWatch RUM app monitor to send to a destination. Valid destinations include CloudWatch and Evidently.<br>By default, RUM app monitors send some metrics to CloudWatch. These default metrics are listed in [CloudWatch metrics that you can collect with CloudWatch RUM](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-metrics.html).<br>In addition to these default metrics, you can choose to send extended metrics, custom metrics, or both.<br>- Extended metrics let you send metrics with additional dimensions that aren't included in the default metrics. You can also send extended metrics to both Evidently and CloudWatch. The valid dimension names for the additional dimensions for extended metrics are `BrowserName`, `CountryCode`, `DeviceType`, `FileType`, `OSName`, and `PageId`. For more information, see [Extended metrics that you can send to CloudWatch and CloudWatch Evidently](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-vended-metrics.html).<br>- Custom metrics are metrics that you define. You can send custom metrics to CloudWatch. CloudWatch Evidently, or both. With custom metrics, you can use any metric name and namespace. To derive the metrics, you can use any custom events, built-in events, custom attributes, or default attributes.<br>You can't send custom metrics to the `AWS/RUM` namespace. You must send custom metrics to a custom namespace that you define. The namespace that you use can't start with `AWS/`. CloudWatch RUM prepends `RUM/CustomMetrics/` to the custom namespace that you define, so the final namespace for your metrics in CloudWatch is `RUM/CustomMetrics/your-custom-namespace`.<br>The maximum number of metric definitions that you can specify in one `BatchCreateRumMetricDefinitions` operation is 200.<br>The maximum number of metric definitions that one destination can contain is 2000.<br>Extended metrics sent to CloudWatch and RUM custom metrics are charged as CloudWatch custom metrics. Each combination of additional dimension name and dimension value counts as a custom metric. For more information, see [Amazon CloudWatch Pricing](https://aws.amazon.com/cloudwatch/pricing/).<br>You must have already created a destination for the metrics before you send them. For more information, see [PutRumMetricsDestination](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_PutRumMetricsDestination.html).<br>If some metric definitions specified in a `BatchCreateRumMetricDefinitions` operations are not valid, those metric definitions fail and return errors, but all valid metric definitions in the same operation still succeed.
- HTTP: `POST /rummetrics/{AppMonitorName}/metrics` (success 200)
- CLI: `aws rum batch-create-rum-metric-definitions`
- boto3: `batch_create_rum_metric_definitions` (client `rum`)
- IAM actions: `rum:BatchCreateRumMetricDefinitions`
- Idempotent

Request (`BatchCreateRumMetricDefinitionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppMonitorName` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the CloudWatch RUM app monitor that is to send the metrics. |
| `Destination` | string | body | yes |  | The destination to send the metrics to. Valid values are `CloudWatch` and `Evidently`. If you specify `Evidently`, you must also specify the Amazon Resource Name (ARN) of the CloudWatchEvidently experiment that will receive the metrics and an IAM role that has permission to write to the experiment. |
| `DestinationArn` | string | body | no | length 0..2048; pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | This parameter is required if `Destination` is `Evidently`. If `Destination` is `CloudWatch`, do not use this parameter.<br>This parameter specifies the ARN of the Evidently experiment that is to receive the metrics. You must have already defined this experiment as a valid destination. For more information, see [PutRumMetricsDestination](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_PutRumMetricsDestination.html). |
| `MetricDefinitions` | list<[MetricDefinitionRequest](shapes-1.md#metricdefinitionrequest)> | body | yes |  | An array of structures which define the metrics that you want to send. |

Response (`BatchCreateRumMetricDefinitionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Errors` | list<[BatchCreateRumMetricDefinitionsError](shapes-1.md#batchcreaterummetricdefinitionserror)> | body |  | An array of error objects, if the operation caused any errors. |
| `MetricDefinitions` | list<[MetricDefinition](shapes-1.md#metricdefinition)> | body |  | An array of structures that define the extended metrics. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchDeleteRumMetricDefinitions`

- Removes the specified metrics from being sent to an extended metrics destination.<br>If some metric definition IDs specified in a `BatchDeleteRumMetricDefinitions` operations are not valid, those metric definitions fail and return errors, but all valid metric definition IDs in the same operation are still deleted.<br>The maximum number of metric definitions that you can specify in one `BatchDeleteRumMetricDefinitions` operation is 200.
- HTTP: `DELETE /rummetrics/{AppMonitorName}/metrics` (success 200)
- CLI: `aws rum batch-delete-rum-metric-definitions`
- boto3: `batch_delete_rum_metric_definitions` (client `rum`)
- IAM actions: `rum:BatchDeleteRumMetricDefinitions`
- Idempotent

Request (`BatchDeleteRumMetricDefinitionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppMonitorName` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the CloudWatch RUM app monitor that is sending these metrics. |
| `Destination` | string | query `destination` | yes |  | Defines the destination where you want to stop sending the specified metrics. Valid values are `CloudWatch` and `Evidently`. If you specify `Evidently`, you must also specify the ARN of the CloudWatchEvidently experiment that is to be the destination and an IAM role that has permission to write to the experiment. |
| `DestinationArn` | string | query `destinationArn` | no | length 0..2048; pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | This parameter is required if `Destination` is `Evidently`. If `Destination` is `CloudWatch`, do not use this parameter.<br>This parameter specifies the ARN of the Evidently experiment that was receiving the metrics that are being deleted. |
| `MetricDefinitionIds` | list<string> | query `metricDefinitionIds` | yes |  | An array of structures which define the metrics that you want to stop sending. |

Response (`BatchDeleteRumMetricDefinitionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Errors` | list<[BatchDeleteRumMetricDefinitionsError](shapes-1.md#batchdeleterummetricdefinitionserror)> | body |  | An array of error objects, if the operation caused any errors. |
| `MetricDefinitionIds` | list<string> | body |  | The IDs of the metric definitions that were deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetRumMetricDefinitions`

- Retrieves the list of metrics and dimensions that a RUM app monitor is sending to a single destination.
- HTTP: `GET /rummetrics/{AppMonitorName}/metrics` (success 200)
- CLI: `aws rum batch-get-rum-metric-definitions`
- boto3: `batch_get_rum_metric_definitions` (client `rum`)
- IAM actions: `rum:BatchGetRumMetricDefinitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `MetricDefinitions`
- Read-only

Request (`BatchGetRumMetricDefinitionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppMonitorName` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the CloudWatch RUM app monitor that is sending the metrics. |
| `Destination` | string | query `destination` | yes |  | The type of destination that you want to view metrics for. Valid values are `CloudWatch` and `Evidently`. |
| `DestinationArn` | string | query `destinationArn` | no | length 0..2048; pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | This parameter is required if `Destination` is `Evidently`. If `Destination` is `CloudWatch`, do not use this parameter.<br>This parameter specifies the ARN of the Evidently experiment that corresponds to the destination. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in one operation. The default is 50. The maximum that you can specify is 100.<br>To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `NextToken` | string | query `nextToken` | no |  | Use the token returned by the previous operation to request the next page of results. |

Response (`BatchGetRumMetricDefinitionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MetricDefinitions` | list<[MetricDefinition](shapes-1.md#metricdefinition)> | body |  | An array of structures that display information about the metrics that are sent by the specified app monitor to the specified destination. |
| `NextToken` | string | body |  | A token that you can use in a subsequent operation to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAppMonitor`

- Creates a Amazon CloudWatch RUM app monitor, which collects telemetry data from your application and sends that data to RUM. The data includes performance and reliability information such as page load time, client-side errors, and user behavior.<br>You use this operation only to create a new app monitor. To update an existing app monitor, use [UpdateAppMonitor](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_UpdateAppMonitor.html) instead.<br>After you create an app monitor, sign in to the CloudWatch RUM console to get the JavaScript code snippet to add to your web application. For more information, see [How do I find a code snippet that I've already generated?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-find-code-snippet.html)
- HTTP: `POST /appmonitor` (success 200)
- CLI: `aws rum create-app-monitor`
- boto3: `create_app_monitor` (client `rum`)
- IAM actions: `rum:CreateAppMonitor`, `rum:TagResource`
- Idempotent

Request (`CreateAppMonitorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | A name for the app monitor. |
| `Domain` | string | body | no | length 1..253; pattern `^(localhost)$\|^((25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\.){3}(25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$\|(?=^[a-zA-Z0-9\.\*-]{4,253}$)(?!.*\.-)(?!.*-\.)(?!.*\.\.)(?!.*[^\.]{64,})^(\*\.)?(?![-\.\*])[^\*]{1,}\.(\*\|(?!.*--)(?=.*[a-zA-Z])[^\*]{1,}[^\*-])$` | The top-level internet domain name for which your application has administrative authority. |
| `DomainList` | list<string> | body | no | length 1..5 | List the domain names for which your application has administrative authority. The `CreateAppMonitor` requires either the domain or the domain list. |
| `Tags` | map<string, string> | body | no |  | Assigns one or more tags (key-value pairs) to the app monitor.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.<br>You can associate as many as 50 tags with an app monitor.<br>For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |
| `AppMonitorConfiguration` | [AppMonitorConfiguration](shapes-1.md#appmonitorconfiguration) | body | no |  | A structure that contains much of the configuration data for the app monitor. If you are using Amazon Cognito for authorization, you must include this structure in your request, and it must include the ID of the Amazon Cognito identity pool to use for authorization. If you don't include `AppMonitorConfiguration`, you must set up your own authorization method. For more information, see [Authorize your application to send data to Amazon Web Services](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-get-started-authorization.html).<br>If you omit this argument, the sample rate used for RUM is set to 10% of the user sessions. |
| `CwLogEnabled` | boolean | body | no |  | Data collected by RUM is kept by RUM for 30 days and then deleted. This parameter specifies whether RUM sends a copy of this telemetry data to Amazon CloudWatch Logs in your account. This enables you to keep the telemetry data for more than 30 days, but it does incur Amazon CloudWatch Logs charges.<br>If you omit this parameter, the default is `false`. |
| `CustomEvents` | [CustomEvents](shapes-1.md#customevents) | body | no |  | Specifies whether this app monitor allows the web client to define and send custom events. If you omit this parameter, custom events are `DISABLED`.<br>For more information about custom events, see [Send custom events](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-custom-events.html). |
| `DeobfuscationConfiguration` | [DeobfuscationConfiguration](shapes-1.md#deobfuscationconfiguration) | body | no |  | A structure that contains the configuration for how an app monitor can deobfuscate stack traces. |
| `Platform` | string | body | no |  | The platform type for the app monitor. Valid values are `Web` for web applications, `Android` for Android applications, and `iOS` for IOS applications. If you omit this parameter, the default is `Web`. |

Response (`CreateAppMonitorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The unique ID of the new app monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAppMonitor`

- Deletes an existing app monitor. This immediately stops the collection of data.
- HTTP: `DELETE /appmonitor/{Name}` (success 200)
- CLI: `aws rum delete-app-monitor`
- boto3: `delete_app_monitor` (client `rum`)
- IAM actions: `rum:DeleteAppMonitor`
- Idempotent

Request (`DeleteAppMonitorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the app monitor to delete. |

Response (`DeleteAppMonitorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourcePolicy`

- Removes the association of a resource-based policy from an app monitor.
- HTTP: `DELETE /appmonitor/{Name}/policy` (success 200)
- CLI: `aws rum delete-resource-policy`
- boto3: `delete_resource_policy` (client `rum`)
- IAM actions: `rum:DeleteResourcePolicy`
- Idempotent

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The app monitor that you want to remove the resource policy from. |
| `PolicyRevisionId` | string | query `policyRevisionId` | no | length 1..255 | Specifies a specific policy revision to delete. Provide a `PolicyRevisionId` to ensure an atomic delete operation. If the revision ID that you provide doesn't match the latest policy revision ID, the request will be rejected with an `InvalidPolicyRevisionIdException` error. |

Response (`DeleteResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyRevisionId` | string | body | length 1..255 | The revision ID of the policy that was removed, if it had one. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidPolicyRevisionIdException`](shapes-1.md#invalidpolicyrevisionidexception), [`PolicyNotFoundException`](shapes-1.md#policynotfoundexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRumMetricsDestination`

- Deletes a destination for CloudWatch RUM extended metrics, so that the specified app monitor stops sending extended metrics to that destination.
- HTTP: `DELETE /rummetrics/{AppMonitorName}/metricsdestination` (success 200)
- CLI: `aws rum delete-rum-metrics-destination`
- boto3: `delete_rum_metrics_destination` (client `rum`)
- IAM actions: `rum:DeleteRumMetricsDestination`
- Idempotent

Request (`DeleteRumMetricsDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppMonitorName` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the app monitor that is sending metrics to the destination that you want to delete. |
| `Destination` | string | query `destination` | yes |  | The type of destination to delete. Valid values are `CloudWatch` and `Evidently`. |
| `DestinationArn` | string | query `destinationArn` | no | length 0..2048; pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | This parameter is required if `Destination` is `Evidently`. If `Destination` is `CloudWatch`, do not use this parameter. This parameter specifies the ARN of the Evidently experiment that corresponds to the destination to delete. |

Response (`DeleteRumMetricsDestinationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAppMonitor`

- Retrieves the complete configuration information for one app monitor.
- HTTP: `GET /appmonitor/{Name}` (success 200)
- CLI: `aws rum get-app-monitor`
- boto3: `get_app_monitor` (client `rum`)
- IAM actions: `rum:GetAppMonitor`
- Read-only

Request (`GetAppMonitorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The app monitor to retrieve information for. |

Response (`GetAppMonitorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppMonitor` | [AppMonitor](shapes-1.md#appmonitor) | body |  | A structure containing all the configuration information for the app monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAppMonitorData`

- Retrieves the raw performance events that RUM has collected from your web application, so that you can do your own processing or analysis of this data.
- HTTP: `POST /appmonitor/{Name}/data` (success 200)
- CLI: `aws rum get-app-monitor-data`
- boto3: `get_app_monitor_data` (client `rum`)
- IAM actions: `rum:GetAppMonitorData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Events`
- Read-only

Request (`GetAppMonitorDataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the app monitor that collected the data that you want to retrieve. |
| `TimeRange` | [TimeRange](shapes-1.md#timerange) | body | yes |  | A structure that defines the time range that you want to retrieve results from. |
| `Filters` | list<[QueryFilter](shapes-1.md#queryfilter)> | body | no |  | An array of structures that you can use to filter the results to those that match one or more sets of key-value pairs that you specify. |
| `MaxResults` | integer | body | no | range 0..100; model default `0` | The maximum number of results to return in one operation. |
| `NextToken` | string | body | no |  | Use the token returned by the previous operation to request the next page of results. |

Response (`GetAppMonitorDataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Events` | list<string> | body |  | The events that RUM collected that match your request. |
| `NextToken` | string | body |  | A token that you can use in a subsequent operation to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcePolicy`

- Use this operation to retrieve information about a resource-based policy that is attached to an app monitor.
- HTTP: `GET /appmonitor/{Name}/policy` (success 200)
- CLI: `aws rum get-resource-policy`
- boto3: `get_resource_policy` (client `rum`)
- IAM actions: `rum:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the app monitor that is associated with the resource-based policy that you want to view. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyDocument` | string | body |  | The JSON policy document that you requested. |
| `PolicyRevisionId` | string | body | length 1..255 | The revision ID information for this version of the policy document that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`PolicyNotFoundException`](shapes-1.md#policynotfoundexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAppMonitors`

- Returns a list of the Amazon CloudWatch RUM app monitors in the account.
- HTTP: `POST /appmonitors` (success 200)
- CLI: `aws rum list-app-monitors`
- boto3: `list_app_monitors` (client `rum`)
- IAM actions: `rum:ListAppMonitors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AppMonitorSummaries`
- Read-only

Request (`ListAppMonitorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in one operation. The default is 50. The maximum that you can specify is 100. |
| `NextToken` | string | query `nextToken` | no |  | Use the token returned by the previous operation to request the next page of results. |

Response (`ListAppMonitorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | A token that you can use in a subsequent operation to retrieve the next set of results. |
| `AppMonitorSummaries` | list<[AppMonitorSummary](shapes-1.md#appmonitorsummary)> | body |  | An array of structures that contain information about the returned app monitors. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRumMetricsDestinations`

- Returns a list of destinations that you have created to receive RUM extended metrics, for the specified app monitor.<br>For more information about extended metrics, see [AddRumMetrics](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_AddRumMetrcs.html).
- HTTP: `GET /rummetrics/{AppMonitorName}/metricsdestination` (success 200)
- CLI: `aws rum list-rum-metrics-destinations`
- boto3: `list_rum_metrics_destinations` (client `rum`)
- IAM actions: `rum:ListRumMetricsDestinations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Destinations`
- Read-only

Request (`ListRumMetricsDestinationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppMonitorName` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the app monitor associated with the destinations that you want to retrieve. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in one operation. The default is 50. The maximum that you can specify is 100.<br>To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `NextToken` | string | query `nextToken` | no |  | Use the token returned by the previous operation to request the next page of results. |

Response (`ListRumMetricsDestinationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Destinations` | list<[MetricDestinationSummary](shapes-1.md#metricdestinationsummary)> | body |  | The list of CloudWatch RUM extended metrics destinations associated with the app monitor that you specified. |
| `NextToken` | string | body |  | A token that you can use in a subsequent operation to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Displays the tags associated with a CloudWatch RUM resource.
- HTTP: `GET /tags/{ResourceArn}`
- CLI: `aws rum list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `rum`)
- IAM actions: `rum:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | The ARN of the resource that you want to see the tags of. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | body | pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | The ARN of the resource that you are viewing. |
| `Tags` | map<string, string> | body |  | The list of tag keys and values associated with the resource you specified. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutResourcePolicy`

- Use this operation to assign a resource-based policy to a CloudWatch RUM app monitor to control access to it. Each app monitor can have one resource-based policy. The maximum size of the policy is 4 KB. To learn more about using resource policies with RUM, see [Using resource-based policies with CloudWatch RUM](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-resource-policies.html).
- HTTP: `PUT /appmonitor/{Name}/policy` (success 200)
- CLI: `aws rum put-resource-policy`
- boto3: `put_resource_policy` (client `rum`)
- IAM actions: `rum:PutResourcePolicy`
- Idempotent

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the app monitor that you want to apply this resource-based policy to. To find the names of your app monitors, you can use the [ListAppMonitors](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_ListAppMonitors.html) operation. |
| `PolicyDocument` | string | body | yes |  | The JSON to use as the resource policy. The document can be up to 4 KB in size. For more information about the contents and syntax for this policy, see [Using resource-based policies with CloudWatch RUM](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-resource-policies.html). |
| `PolicyRevisionId` | string | body | no | length 1..255 | A string value that you can use to conditionally update your policy. You can provide the revision ID of your existing policy to make mutating requests against that policy.<br>When you assign a policy revision ID, then later requests about that policy will be rejected with an `InvalidPolicyRevisionIdException` error if they don't provide the correct current revision ID. |

Response (`PutResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyDocument` | string | body |  | The JSON policy document that you specified. |
| `PolicyRevisionId` | string | body | length 1..255 | The policy revision ID information that you specified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidPolicyRevisionIdException`](shapes-1.md#invalidpolicyrevisionidexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PolicySizeLimitExceededException`](shapes-1.md#policysizelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutRumEvents`

- Sends telemetry events about your application performance and user behavior to CloudWatch RUM. The code snippet that RUM generates for you to add to your application includes `PutRumEvents` operations to send this data to RUM.<br>Each `PutRumEvents` operation can send a batch of events from one user session.
- HTTP: `POST /appmonitors/{Id}/` (success 200)
- CLI: `aws rum put-rum-events`
- boto3: `put_rum_events` (client `rum`)
- IAM actions: `rum:PutRumEvents`

Request (`PutRumEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The ID of the app monitor that is sending this data. |
| `BatchId` | string | body | yes | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A unique identifier for this batch of RUM event data. |
| `AppMonitorDetails` | [AppMonitorDetails](shapes-1.md#appmonitordetails) | body | yes |  | A structure that contains information about the app monitor that collected this telemetry information. |
| `UserDetails` | [UserDetails](shapes-1.md#userdetails) | body | yes |  | A structure that contains information about the user session that this batch of events was collected from. |
| `RumEvents` | list<[RumEvent](shapes-1.md#rumevent)> | body | yes |  | An array of structures that contain the telemetry event data. |
| `Alias` | string | body | no | length 1..255 | If the app monitor uses a resource-based policy that requires `PutRumEvents` requests to specify a certain alias, specify that alias here. This alias will be compared to the `rum:alias` context key in the resource-based policy. For more information, see [Using resource-based policies with CloudWatch RUM](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-resource-policies.html). |
| `SessionMetadata` | string | body | no |  | A JSON serialization of attributes that apply to every event in this batch, such as the browser, device, and operating system of the end user. CloudWatch RUM merges these attributes into each event in the batch, so you send them once for the batch instead of once for each event. If an attribute appears both here and in an individual event's `metadata`, CloudWatch RUM uses the value in the event's `metadata`. |

Response (`PutRumEventsResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutRumMetricsDestination`

- Creates or updates a destination to receive extended metrics from CloudWatch RUM. You can send extended metrics to CloudWatch or to a CloudWatch Evidently experiment.<br>For more information about extended metrics, see [BatchCreateRumMetricDefinitions](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_BatchCreateRumMetricDefinitions.html).
- HTTP: `POST /rummetrics/{AppMonitorName}/metricsdestination` (success 200)
- CLI: `aws rum put-rum-metrics-destination`
- boto3: `put_rum_metrics_destination` (client `rum`)
- IAM actions: `rum:PutRumMetricsDestination`, `iam:PassRole`
- Idempotent

Request (`PutRumMetricsDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppMonitorName` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the CloudWatch RUM app monitor that will send the metrics. |
| `Destination` | string | body | yes |  | Defines the destination to send the metrics to. Valid values are `CloudWatch` and `Evidently`. If you specify `Evidently`, you must also specify the ARN of the CloudWatchEvidently experiment that is to be the destination and an IAM role that has permission to write to the experiment. |
| `DestinationArn` | string | body | no | length 0..2048; pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | Use this parameter only if `Destination` is `Evidently`. This parameter specifies the ARN of the Evidently experiment that will receive the extended metrics. |
| `IamRoleArn` | string | body | no | pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | This parameter is required if `Destination` is `Evidently`. If `Destination` is `CloudWatch`, don't use this parameter.<br>This parameter specifies the ARN of an IAM role that RUM will assume to write to the Evidently experiment that you are sending metrics to. This role must have permission to write to that experiment.<br>If you specify this parameter, you must be signed on to a role that has [PassRole](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html) permissions attached to it, to allow the role to be passed. The [CloudWatchAmazonCloudWatchRUMFullAccess](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/auth-and-access-control-cw.html#managed-policies-cloudwatch-RUM) policy doesn't include `PassRole` permissions. |

Response (`PutRumMetricsDestinationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified CloudWatch RUM resource. Currently, the only resources that can be tagged app monitors.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.<br>You can use the `TagResource` action with a resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag.<br>You can associate as many as 50 tags with a resource.<br>For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html).
- HTTP: `POST /tags/{ResourceArn}`
- CLI: `aws rum tag-resource`
- boto3: `tag_resource` (client `rum`)
- IAM actions: `rum:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | The ARN of the CloudWatch RUM resource that you're adding tags to. |
| `Tags` | map<string, string> | body | yes |  | The list of key-value pairs to associate with the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from the specified resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws rum untag-resource`
- boto3: `untag_resource` (client `rum`)
- IAM actions: `rum:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | The ARN of the CloudWatch RUM resource that you're removing tags from. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | The list of tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAppMonitor`

- Updates the configuration of an existing app monitor. When you use this operation, only the parts of the app monitor configuration that you specify in this operation are changed. For any parameters that you omit, the existing values are kept.<br>You can't use this operation to change the tags of an existing app monitor. To change the tags of an existing app monitor, use [TagResource](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_TagResource.html).<br>To create a new app monitor, use [CreateAppMonitor](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_CreateAppMonitor.html).<br>After you update an app monitor, sign in to the CloudWatch RUM console to get the updated JavaScript code snippet to add to your web application. For more information, see [How do I find a code snippet that I've already generated?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-find-code-snippet.html)
- HTTP: `PATCH /appmonitor/{Name}` (success 200)
- CLI: `aws rum update-app-monitor`
- boto3: `update_app_monitor` (client `rum`)
- IAM actions: `rum:UpdateAppMonitor`

Request (`UpdateAppMonitorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the app monitor to update. |
| `Domain` | string | body | no | length 1..253; pattern `^(localhost)$\|^((25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\.){3}(25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$\|(?=^[a-zA-Z0-9\.\*-]{4,253}$)(?!.*\.-)(?!.*-\.)(?!.*\.\.)(?!.*[^\.]{64,})^(\*\.)?(?![-\.\*])[^\*]{1,}\.(\*\|(?!.*--)(?=.*[a-zA-Z])[^\*]{1,}[^\*-])$` | The top-level internet domain name for which your application has administrative authority. |
| `DomainList` | list<string> | body | no | length 1..5 | List the domain names for which your application has administrative authority. The `UpdateAppMonitor` allows either the domain or the domain list. |
| `AppMonitorConfiguration` | [AppMonitorConfiguration](shapes-1.md#appmonitorconfiguration) | body | no |  | A structure that contains much of the configuration data for the app monitor. If you are using Amazon Cognito for authorization, you must include this structure in your request, and it must include the ID of the Amazon Cognito identity pool to use for authorization. If you don't include `AppMonitorConfiguration`, you must set up your own authorization method. For more information, see [Authorize your application to send data to Amazon Web Services](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-get-started-authorization.html). |
| `CwLogEnabled` | boolean | body | no |  | Data collected by RUM is kept by RUM for 30 days and then deleted. This parameter specifies whether RUM sends a copy of this telemetry data to Amazon CloudWatch Logs in your account. This enables you to keep the telemetry data for more than 30 days, but it does incur Amazon CloudWatch Logs charges. |
| `CustomEvents` | [CustomEvents](shapes-1.md#customevents) | body | no |  | Specifies whether this app monitor allows the web client to define and send custom events. The default is for custom events to be `DISABLED`.<br>For more information about custom events, see [Send custom events](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-custom-events.html). |
| `DeobfuscationConfiguration` | [DeobfuscationConfiguration](shapes-1.md#deobfuscationconfiguration) | body | no |  | A structure that contains the configuration for how an app monitor can deobfuscate stack traces. |

Response (`UpdateAppMonitorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRumMetricDefinition`

- Modifies one existing metric definition for CloudWatch RUM extended metrics. For more information about extended metrics, see [BatchCreateRumMetricsDefinitions](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_BatchCreateRumMetricsDefinitions.html).
- HTTP: `PATCH /rummetrics/{AppMonitorName}/metrics` (success 200)
- CLI: `aws rum update-rum-metric-definition`
- boto3: `update_rum_metric_definition` (client `rum`)
- IAM actions: `rum:UpdateRumMetricDefinition`
- Idempotent

Request (`UpdateRumMetricDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppMonitorName` | string | uri | yes | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the CloudWatch RUM app monitor that sends these metrics. |
| `Destination` | string | body | yes |  | The destination to send the metrics to. Valid values are `CloudWatch` and `Evidently`. If you specify `Evidently`, you must also specify the ARN of the CloudWatchEvidently experiment that will receive the metrics and an IAM role that has permission to write to the experiment. |
| `DestinationArn` | string | body | no | length 0..2048; pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | This parameter is required if `Destination` is `Evidently`. If `Destination` is `CloudWatch`, do not use this parameter.<br>This parameter specifies the ARN of the Evidently experiment that is to receive the metrics. You must have already defined this experiment as a valid destination. For more information, see [PutRumMetricsDestination](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_PutRumMetricsDestination.html). |
| `MetricDefinition` | [MetricDefinitionRequest](shapes-1.md#metricdefinitionrequest) | body | yes |  | A structure that contains the new definition that you want to use for this metric. |
| `MetricDefinitionId` | string | body | yes | length 1..255 | The ID of the metric definition to update. |

Response (`UpdateRumMetricDefinitionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rum/service/2018-05-10/rum-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rum.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rum/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rum/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

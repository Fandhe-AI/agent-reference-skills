---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-signals/service/2024-04-15/application-signals-2024-04-15.json
---

# Amazon CloudWatch Application Signals operations (application-signals)

## Signature / Usage

Operations of `application-signals` (sdkId `Application Signals`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchDeleteInstrumentationConfigurations`, built from the `smithy.api#http` trait; no values or body.

```http
POST /batch-delete-instrumentation-configurations HTTP/1.1
```

## Options / Props

### `BatchDeleteInstrumentationConfigurations`

- Deletes multiple instrumentation configurations in a single request. Supports two mutually exclusive selection methods: - By scope: Delete all configurations matching a Service + Environment + InstrumentationType - By ARN list: Delete specific configurations by providing a list of resource ARNs
- HTTP: `POST /batch-delete-instrumentation-configurations` (success 200)
- CLI: `aws application-signals batch-delete-instrumentation-configurations`
- boto3: `batch_delete_instrumentation_configurations` (client `application-signals`)
- IAM actions: `application-signals:BatchDeleteInstrumentationConfigurations`

Request (`BatchDeleteInstrumentationConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DeletionTarget` | [BatchDeleteDeletionTarget](shapes-1.md#batchdeletedeletiontarget) | body | yes |  | The deletion target - either bulk by scope or targeted by ARN list. |

Response (`BatchDeleteInstrumentationConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeletedCount` | integer | body |  | Number of configurations successfully deleted. When deleting by scope, this is the total count of deleted items. When deleting by ARN list, this equals the length of SuccessfulDeletions. |
| `SuccessfulDeletions` | list<[BatchDeleteSuccessfulDeletion](shapes-1.md#batchdeletesuccessfuldeletion)> | body |  | List of successfully deleted configurations. Deleting by scope populates SignalType and LocationHash per item. Deleting by ARN list populates ResourceArn per item. |
| `Errors` | list<[BatchDeleteError](shapes-1.md#batchdeleteerror)> | body |  | List of configurations that failed to delete. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetServiceLevelObjectiveBudgetReport`

- Use this operation to retrieve one or more service level objective (SLO) budget reports.<br>An error budget is the amount of time or requests in an unhealthy state that your service can accumulate during an interval before your overall SLO budget health is breached and the SLO is considered to be unmet. For example, an SLO with a threshold of 99.95% and a monthly interval translates to an error budget of 21.9 minutes of downtime in a 30-day month.<br>Budget reports include a health indicator, the attainment value, and remaining budget.<br>For more information about SLO error budgets, see [SLO concepts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-ServiceLevelObjectives.html#CloudWatch-ServiceLevelObjectives-concepts).
- HTTP: `POST /budget-report` (success 200)
- CLI: `aws application-signals batch-get-service-level-objective-budget-report`
- boto3: `batch_get_service_level_objective_budget_report` (client `application-signals`)
- IAM actions: `application-signals:BatchGetServiceLevelObjectiveBudgetReport`

Request (`BatchGetServiceLevelObjectiveBudgetReportInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Timestamp` | timestamp | body | yes |  | The date and time that you want the report to be for. It is expressed as the number of milliseconds since Jan 1, 1970 00:00:00 UTC. |
| `SloIds` | list<string> | body | yes | length 1..50 | An array containing the IDs of the service level objectives that you want to include in the report. |

Response (`BatchGetServiceLevelObjectiveBudgetReportOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | body |  | The date and time that the report is for. It is expressed as the number of milliseconds since Jan 1, 1970 00:00:00 UTC. |
| `Reports` | list<[ServiceLevelObjectiveBudgetReport](shapes-1.md#servicelevelobjectivebudgetreport)> | body | length ..50 | An array of structures, where each structure is one budget report. |
| `Errors` | list<[ServiceLevelObjectiveBudgetReportError](shapes-1.md#servicelevelobjectivebudgetreporterror)> | body | length ..50 | An array of structures, where each structure includes an error indicating that one of the requests in the array was not valid. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchUpdateExclusionWindows`

- Add or remove time window exclusions for one or more Service Level Objectives (SLOs).
- HTTP: `PATCH /exclusion-windows` (success 200)
- CLI: `aws application-signals batch-update-exclusion-windows`
- boto3: `batch_update_exclusion_windows` (client `application-signals`)
- IAM actions: `application-signals:BatchUpdateExclusionWindows`

Request (`BatchUpdateExclusionWindowsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SloIds` | list<string> | body | yes | length 1..50 | The list of SLO IDs to add or remove exclusion windows from. |
| `AddExclusionWindows` | list<[ExclusionWindow](shapes-1.md#exclusionwindow)> | body | no | length ..10 | A list of exclusion windows to add to the specified SLOs. You can add up to 10 exclusion windows per SLO. |
| `RemoveExclusionWindows` | list<[ExclusionWindow](shapes-1.md#exclusionwindow)> | body | no | length ..10 | A list of exclusion windows to remove from the specified SLOs. The window configuration must match an existing exclusion window. |

Response (`BatchUpdateExclusionWindowsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SloIds` | list<string> | body | length 1..50 | The list of SLO IDs that were successfully processed. |
| `Errors` | list<[BatchUpdateExclusionWindowsError](shapes-1.md#batchupdateexclusionwindowserror)> | body | length ..10 | A list of errors that occurred while processing the request. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateInstrumentationConfiguration`

- Creates a dynamic instrumentation configuration for a specific code or endpoint location within a service and environment. Configurations are immutable after creation.<br>For `BREAKPOINT` type configurations, they expire after 24 hours unless a shorter expiration is provided. For `PROBE` type configurations, they persist until explicitly deleted; an expiration cannot be set for `PROBE` configurations.<br>If a configuration already exists for the same service, environment, signal type, and location, this operation returns a conflict instead of overwriting it. Use attribute filters and capture settings to control where the instrumentation runs and which data is collected.
- HTTP: `POST /create-instrumentation-configuration` (success 200)
- CLI: `aws application-signals create-instrumentation-configuration`
- boto3: `create_instrumentation_configuration` (client `application-signals`)
- IAM actions: `application-signals:CreateInstrumentationConfiguration`, `application-signals:TagResource`

Request (`CreateInstrumentationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | body | yes |  | Type of instrumentation: BREAKPOINT (temporary) or PROBE (permanent) |
| `Service` | string | body | yes | length 1..255; pattern `^[A-Za-z0-9:/+=,.@_-]+$` | The name of the service to instrument. This should match the `service.name` resource attribute reported by the application. |
| `Environment` | string | body | yes | length 1..255; pattern `^[A-Za-z0-9:/+=,.@_-]+$` | The environment that the service is running in, such as `eks:cluster-prod/namespace` or `ec2:production`. |
| `SignalType` | [DynamicInstrumentationSignalType](shapes-1.md#dynamicinstrumentationsignaltype) | body | yes |  | The telemetry signal type to emit for this instrumentation. The supported value is `SNAPSHOT`. |
| `Location` | [Location](shapes-1.md#location) | body | yes |  | The location where instrumentation should be applied. Specify a `CodeLocation` for code-level instrumentation. |
| `Description` | string | body | no | length 1..50 | An optional short description (up to 50 characters) that explains the purpose of this instrumentation. |
| `ExpiresAt` | timestamp | body | no |  | For BREAKPOINT: optional, defaults to 24 hours, must be between 5 min and 24 hours. For PROBE: not supported. PROBE configurations are permanent and persist until explicitly deleted. |
| `AttributeFilters` | list<map<string, string>> | body | no | length 1..10 | Client-side filters that target specific instances. Each object in the array is AND-matched on its keys, and multiple objects are OR-matched to decide where to apply the instrumentation. |
| `CaptureConfiguration` | [CaptureConfiguration](shapes-1.md#captureconfiguration) | body | yes |  | Specifies what to capture when the instrumentation point is hit. Specify `CodeCapture` for code-level capture settings. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | An optional list of key-value pairs to associate with the instrumentation configuration. Tags can help you organize and categorize your resources. |

Response (`CreateInstrumentationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | body |  | The type of instrumentation that was created, echoed from the request. |
| `Service` | string | body | length 1..255 | The service name for the instrumentation configuration, echoed from the request. |
| `Environment` | string | body | length 1..255 | The environment for the instrumentation configuration, echoed from the request. |
| `SignalType` | [DynamicInstrumentationSignalType](shapes-1.md#dynamicinstrumentationsignaltype) | body |  | The telemetry signal type for the instrumentation configuration, echoed from the request. |
| `Location` | [Location](shapes-1.md#location) | body |  | The location where instrumentation is applied, echoed from the request. |
| `LocationHash` | string | body | length 16..16 | A stable hash computed from the location that uniquely identifies this instrumentation point within the service, environment, and signal type. |
| `Description` | string | body |  | The optional description that was stored with the instrumentation configuration. |
| `ExpiresAt` | timestamp | body |  | The timestamp after which this configuration is no longer served to clients. Present only for `BREAKPOINT` configurations; `PROBE` configurations do not expire. |
| `AttributeFilters` | list<map<string, string>> | body | length 1..10 | The attribute filters returned with the configuration so SDKs can perform client-side targeting. |
| `CaptureConfiguration` | [CaptureConfiguration](shapes-1.md#captureconfiguration) | body |  | The capture settings that were stored for this instrumentation configuration. |
| `CreatedAt` | timestamp | body |  | The server-generated creation timestamp for this instrumentation configuration. |
| `ARN` | string | body | pattern `^arn:[^:]+:application-signals:[^:]+:[0-9]{12}:instrumentationConfig/.+/[0-9a-f]{16}$` | ARN for the created instrumentation configuration |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateServiceLevelObjective`

- Creates a service level objective (SLO), which can help you ensure that your critical business operations are meeting customer expectations. Use SLOs to set and track specific target levels for the reliability and availability of your applications and services. SLOs use service level indicators (SLIs) to calculate whether the application is performing at the level that you want.<br>Create an SLO to set a target for a service or operation’s availability or latency. CloudWatch measures this target frequently you can find whether it has been breached.<br>The target performance quality that is defined for an SLO is the attainment goal.<br>You can set SLO targets for your applications that are discovered by Application Signals, using critical metrics such as latency and availability. You can also set SLOs against any CloudWatch metric or math expression that produces a time series.<br>Note:<br>You can't create an SLO for a service operation that was discovered by Application Signals until after that operation has reported standard metrics to Application Signals.<br>When you create an SLO, you specify whether it is a period-based SLO or a request-based SLO. Each type of SLO has a different way of evaluating your application's performance against its attainment goal.<br>- A period-based SLO uses defined periods of time within a specified total time interval. For each period of time, Application Signals determines whether the application met its goal. The attainment rate is calculated as the `number of good periods/number of total periods`.<br>For example, for a period-based SLO, meeting an attainment goal of 99.9% means that within your interval, your application must meet its performance goal during at least 99.9% of the time periods.<br>- A request-based SLO doesn't use pre-defined periods of time. Instead, the SLO measures `number of good requests/number of total requests` during the interval. At any time, you can find the ratio of good requests to total requests for the interval up to the time stamp that you specify, and measure that ratio against the goal set in your SLO.<br>After you have created an SLO, you can retrieve error budget reports for it. An error budget is the amount of time or amount of requests that your application can be non-compliant with the SLO's goal, and still have your application meet the goal.<br>- For a period-based SLO, the error budget starts at a number defined by the highest number of periods that can fail to meet the threshold, while still meeting the overall goal. The remaining error budget decreases with every failed period that is recorded. The error budget within one interval can never increase.<br>For example, an SLO with a threshold that 99.95% of requests must be completed under 2000ms every month translates to an error budget of 21.9 minutes of downtime per month.<br>- For a request-based SLO, the remaining error budget is dynamic and can increase or decrease, depending on the ratio of good requests to total requests.<br>For more information about SLOs, see [Service level objectives (SLOs)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-ServiceLevelObjectives.html).<br>When you perform a `CreateServiceLevelObjective` operation, Application Signals creates the AWSServiceRoleForCloudWatchApplicationSignals service-linked role, if it doesn't already exist in your account. This service- linked role has the following permissions:<br>- `xray:GetServiceGraph`<br>- `logs:StartQuery`<br>- `logs:GetQueryResults`<br>- `cloudwatch:GetMetricData`<br>- `cloudwatch:ListMetrics`<br>- `tag:GetResources`<br>- `autoscaling:DescribeAutoScalingGroups`
- HTTP: `POST /slo` (success 200)
- CLI: `aws application-signals create-service-level-objective`
- boto3: `create_service_level_objective` (client `application-signals`)
- IAM actions: `application-signals:CreateServiceLevelObjective`, `application-signals:TagResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `xray:GetServiceGraph`, `logs:StartQuery`, `logs:GetQueryResults`, `cloudwatch:GetMetricData`, `cloudwatch:ListMetrics`, `tag:GetResources`, `autoscaling:DescribeAutoScalingGroups`

Request (`CreateServiceLevelObjectiveInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | pattern `^[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | A name for this SLO. |
| `Description` | string | body | no | length 1..1024 | An optional description for this SLO. |
| `SliConfig` | [ServiceLevelIndicatorConfig](shapes-1.md#servicelevelindicatorconfig) | body | no |  | If this SLO is a period-based SLO, this structure defines the information about what performance metric this SLO will monitor.<br>You can't specify both `RequestBasedSliConfig` and `SliConfig` in the same operation. |
| `RequestBasedSliConfig` | [RequestBasedServiceLevelIndicatorConfig](shapes-1.md#requestbasedservicelevelindicatorconfig) | body | no |  | If this SLO is a request-based SLO, this structure defines the information about what performance metric this SLO will monitor.<br>You can't specify both `RequestBasedSliConfig` and `SliConfig` in the same operation. |
| `Goal` | [Goal](shapes-1.md#goal) | body | no |  | This structure contains the attributes that determine the goal of the SLO. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | A list of key-value pairs to associate with the SLO. You can associate as many as 50 tags with an SLO. To be able to associate tags with the SLO when you create the SLO, you must have the `cloudwatch:TagResource` permission.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. |
| `BurnRateConfigurations` | list<[BurnRateConfiguration](shapes-1.md#burnrateconfiguration)> | body | no | length ..10 | Use this array to create burn rates for this SLO. Each burn rate is a metric that indicates how fast the service is consuming the error budget, relative to the attainment goal of the SLO. |
| `CreateRecommendedSlo` | boolean | body | no | model default `false` | Set this to `true` to create a recommended SLO out of the box. When set to `true`, you don't need to specify the `MetricThreshold` or `ComparisonOperator` in the `SliConfig` or `RequestBasedSliConfig`. The default value is `false`.<br>This is supported for SLOs on a service, service operation, or a dependency. |
| `AutoInvestigationEnabled` | boolean | body | no |  | Indicates whether DevOps Agent will automatically investigate this SLO when it is breached |

Response (`CreateServiceLevelObjectiveOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Slo` | [ServiceLevelObjective](shapes-1.md#servicelevelobjective) | body |  | A structure that contains information about the SLO that you just created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteGroupingConfiguration`

- Deletes the grouping configuration for this account. This removes all custom grouping attribute definitions that were previously configured.
- HTTP: `DELETE /grouping-configuration` (success 200)
- CLI: `aws application-signals delete-grouping-configuration`
- boto3: `delete_grouping_configuration` (client `application-signals`)
- IAM actions: `application-signals:DeleteGroupingConfiguration`
- Idempotent

Request: none

Response (`DeleteGroupingConfigurationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteInstrumentationConfiguration`

- Deletes the specified instrumentation configuration. SDKs remove the instrumentation during their next sync after the configuration is deleted or expires.
- HTTP: `POST /delete-instrumentation-configuration` (success 200)
- CLI: `aws application-signals delete-instrumentation-configuration`
- boto3: `delete_instrumentation_configuration` (client `application-signals`)
- IAM actions: `application-signals:DeleteInstrumentationConfiguration`

Request (`DeleteInstrumentationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | body | yes |  | Type of instrumentation configuration (BREAKPOINT or PROBE). Required to identify the configuration to delete. |
| `Service` | string | body | yes | length 1..255 | Service name for the instrumentation configuration. |
| `Environment` | string | body | yes | length 1..255 | Environment name for the instrumentation configuration. |
| `SignalType` | [DynamicInstrumentationSignalType](shapes-1.md#dynamicinstrumentationsignaltype) | body | yes |  | Signal type for the instrumentation configuration. |
| `LocationIdentifier` | [LocationIdentifier](shapes-1.md#locationidentifier) | body | yes |  | Location identifier - either full code location or a pre-computed hash. |

Response (`DeleteInstrumentationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeletionStatus` | [DynamicInstrumentationDeletionStatus](shapes-1.md#dynamicinstrumentationdeletionstatus) | body |  | The result of the delete request. The value is `DELETED` when the configuration has been removed. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteServiceLevelObjective`

- Deletes the specified service level objective.
- HTTP: `DELETE /slo/{Id}` (success 200)
- CLI: `aws application-signals delete-service-level-objective`
- boto3: `delete_service_level_objective` (client `application-signals`)
- IAM actions: `application-signals:DeleteServiceLevelObjective`
- Idempotent

Request (`DeleteServiceLevelObjectiveInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | pattern `^[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$\|^arn:(aws\|aws-us-gov):application-signals:[^:]*:[^:]*:slo/[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The ARN or name of the service level objective to delete. |

Response (`DeleteServiceLevelObjectiveOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetInstrumentationConfiguration`

- Returns the details of a single instrumentation configuration identified by service, environment, signal type, and location. Use this to audit or display configuration details.
- HTTP: `POST /get-instrumentation-configuration` (success 200)
- CLI: `aws application-signals get-instrumentation-configuration`
- boto3: `get_instrumentation_configuration` (client `application-signals`)
- IAM actions: `application-signals:GetInstrumentationConfiguration`

Request (`GetInstrumentationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | body | yes |  | Type of instrumentation configuration (BREAKPOINT or PROBE). Required to identify the configuration to retrieve. |
| `Service` | string | body | yes | length 1..255 | Service name for the instrumentation configuration. |
| `Environment` | string | body | yes | length 1..255 | Environment name for the instrumentation configuration. |
| `SignalType` | [DynamicInstrumentationSignalType](shapes-1.md#dynamicinstrumentationsignaltype) | body | yes |  | Signal type for the instrumentation configuration. |
| `LocationIdentifier` | [LocationIdentifier](shapes-1.md#locationidentifier) | body | yes |  | Location identifier - either full code location or a pre-computed hash. |

Response (`GetInstrumentationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Configuration` | [InstrumentationConfiguration](shapes-1.md#instrumentationconfiguration) | body |  | The complete instrumentation configuration, including its location hash, capture settings, filters, expiration, and creation time. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetInstrumentationConfigurationStatus`

- Retrieves the status history for a single instrumentation configuration during a specified time range. The response lists when the configuration was ACTIVE, READY, ERROR, or DISABLED.<br>If no status or time window is provided, the operation defaults to ACTIVE events from the last hour.
- HTTP: `POST /get-instrumentation-configuration-status`
- CLI: `aws application-signals get-instrumentation-configuration-status`
- boto3: `get_instrumentation_configuration_status` (client `application-signals`)
- IAM actions: `application-signals:GetInstrumentationConfigurationStatus`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `Events`
- Read-only

Request (`GetInstrumentationConfigurationStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | body | yes |  | Type of instrumentation configuration (BREAKPOINT or PROBE). Required to identify the configuration to retrieve. |
| `Service` | string | body | yes | length 1..255 | Service name for the instrumentation configuration. |
| `Environment` | string | body | yes | length 1..255 | Environment name for the instrumentation configuration. |
| `SignalType` | [DynamicInstrumentationSignalType](shapes-1.md#dynamicinstrumentationsignaltype) | body | yes |  | Signal type for the instrumentation configuration. |
| `LocationIdentifier` | [LocationIdentifier](shapes-1.md#locationidentifier) | body | yes |  | Location identifier - either full code location or a pre-computed hash. |
| `Status` | [InstrumentationConfigurationStatus](shapes-1.md#instrumentationconfigurationstatus) | body | no |  | The single status to query for. If omitted, only `ACTIVE` status events are returned. |
| `StartTime` | timestamp | body | no |  | The start of the time range to retrieve status events for. `StartTime` and `EndTime` must both be provided together or both be omitted. When both are omitted, the time range defaults to the last hour. |
| `EndTime` | timestamp | body | no |  | The end of the time range to retrieve status events for. `StartTime` and `EndTime` must both be provided together or both be omitted. When both are omitted, the time range defaults to the last hour. |
| `MaxResults` | integer | body | no | range 1..100; model default `60` | The maximum number of status events to return in one call. The default is 60. |
| `NextToken` | string | body | no |  | Use the token returned by a previous call to retrieve the next page of status events. |

Response (`GetInstrumentationConfigurationStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Service` | string | body | length 1..255 | The service name echoed from the request. |
| `Environment` | string | body | length 1..255 | The environment echoed from the request. |
| `SignalType` | [DynamicInstrumentationSignalType](shapes-1.md#dynamicinstrumentationsignaltype) | body |  | The telemetry signal type echoed from the request. |
| `Location` | [Location](shapes-1.md#location) | body |  | The code location echoed from the request. |
| `Status` | [InstrumentationConfigurationStatus](shapes-1.md#instrumentationconfigurationstatus) | body |  | The status that was queried. If not specified in the request, this is `ACTIVE`. |
| `Events` | list<[InstrumentationStatusEvent](shapes-1.md#instrumentationstatusevent)> | body |  | The list of status events within the requested time window, sorted with the most recent first. Error events include an error cause. |
| `NextToken` | string | body |  | Pagination token to continue retrieving status events. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetService`

- Returns information about a service discovered by Application Signals.
- HTTP: `POST /service` (success 200)
- CLI: `aws application-signals get-service`
- boto3: `get_service` (client `application-signals`)
- IAM actions: `application-signals:GetService`
- Read-only

Request (`GetServiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartTime` | timestamp | query `StartTime` | yes |  | The start of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>Your requested start time will be rounded to the nearest hour. |
| `EndTime` | timestamp | query `EndTime` | yes |  | The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>Your requested start time will be rounded to the nearest hour. |
| `KeyAttributes` | map<string, string> | body | yes | length 1..4 | Use this field to specify which service you want to retrieve information for. You must specify at least the `Type`, `Name`, and `Environment` attributes.<br>This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |

Response (`GetServiceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Service` | [Service](shapes-1.md#service) | body |  | A structure containing information about the service. |
| `StartTime` | timestamp | body |  | The start time of the data included in the response. In a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`.<br>This displays the time that Application Signals used for the request. It might not match your request exactly, because it was rounded to the nearest hour. |
| `EndTime` | timestamp | body |  | The end time of the data included in the response. In a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`.<br>This displays the time that Application Signals used for the request. It might not match your request exactly, because it was rounded to the nearest hour. |
| `LogGroupReferences` | list<map<string, string>> | body |  | An array of string-to-string maps that each contain information about one log group associated with this service. Each string-to-string map includes the following fields:<br>- `"Type": "AWS::Resource"`<br>- `"ResourceType": "AWS::Logs::LogGroup"`<br>- `"Identifier": "name-of-log-group"` |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceLevelObjective`

- Returns information about one SLO created in the account.
- HTTP: `GET /slo/{Id}` (success 200)
- CLI: `aws application-signals get-service-level-objective`
- boto3: `get_service_level_objective` (client `application-signals`)
- IAM actions: `application-signals:GetServiceLevelObjective`
- Read-only

Request (`GetServiceLevelObjectiveInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | pattern `^[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$\|^arn:(aws\|aws-us-gov):application-signals:[^:]*:[^:]*:slo/[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The ARN or name of the SLO that you want to retrieve information about. You can find the ARNs of SLOs by using the [ListServiceLevelObjectives](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_ListServiceLevelObjectives.html) operation. |

Response (`GetServiceLevelObjectiveOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Slo` | [ServiceLevelObjective](shapes-1.md#servicelevelobjective) | body |  | A structure containing the information about the SLO. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAuditFindings`

- Returns a list of audit findings that provide automated analysis of service behavior and root cause analysis. These findings help identify the most significant observations about your services, including performance issues, anomalies, and potential problems. The findings are generated using heuristic algorithms based on established troubleshooting patterns.
- HTTP: `POST /auditFindings` (success 200)
- CLI: `aws application-signals list-audit-findings`
- boto3: `list_audit_findings` (client `application-signals`)
- IAM actions: `application-signals:GetServiceLevelObjective`, `application-signals:ListAuditFindings`, `application-signals:ListServiceLevelObjectives`
- Read-only

Request (`ListAuditFindingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartTime` | timestamp | query `StartTime` | yes |  | The start of the time period to retrieve audit findings for. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example, `1698778057` |
| `EndTime` | timestamp | query `EndTime` | yes |  | The end of the time period to retrieve audit findings for. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example, `1698778057` |
| `Auditors` | list<string> | body | no |  | A list of auditor names to filter the findings by. Only findings generated by the specified auditors will be returned.<br>The following auditors are available for configuration:<br>- `slo` - SloAuditor: Identifies SLO violations and detects breached thresholds during the Assessment phase.<br>- `operation_metric` - OperationMetricAuditor: Detects anomalies in service operation metrics from Application Signals RED metrics during the Assessment phase<br>Note:<br>Anomaly detection is not supported for sparse metrics (those missing more than 80% of datapoints within the given time period).<br>- `service_quota` - ServiceQuotaAuditor: Monitors resource utilization against service quotas during the Assessment phase<br>- `trace` - TraceAuditor: Performs deep-dive analysis of distributed traces, correlating traces with breached SLOs or abnormal RED metrics during the Analysis phase<br>- `dependency_metric` - CriticalPathAuditor: Analyzes service dependency impacts and maps dependency relationships from Application Signals RED metrics during the Analysis phase<br>- `top_contributor` - TopContributorAuditor: Identifies infrastructure-level contributors to issues by analyzing EMF logs of Application Signals RED metrics during the Analysis phase<br>- `log` - LogAuditor: Extracts insights from application logs, categorizing error types and ranking severity by frequency during the Analysis phase<br>- `change_indicator` - ChangeIndicatorAuditor: Detects change events (deployments, configuration changes) that occurred within 10 minutes before and during a detected anomaly, and surfaces them as findings with deployment timestamps in the Analysis phase. When changes are detected, the `top_contributor` auditor skips its analysis to avoid redundancy.<br>Note:<br>`InitAuditor` and `Summarizer` auditors are not configurable as they are automatically triggered during the audit process. |
| `AuditTargets` | list<[AuditTarget](shapes-1.md#audittarget)> | body | yes | length 1..10 | A list of audit targets to filter the findings by. You can specify services, SLOs, or service operations to limit the audit findings to specific entities. |
| `DetailLevel` | [DetailLevel](shapes-1.md#detaillevel) | body | no |  | The level of details of the audit findings. Supported values: `BRIEF`, `DETAILED`. |
| `NextToken` | string | body | no |  | Include this value, if it was returned by the previous operation, to get the next set of audit findings. |
| `MaxResults` | integer | body | no | range 1..10 | The maximum number of audit findings to return in one operation. If you omit this parameter, the default of 10 is used. |

Response (`ListAuditFindingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | body |  | The start of the time period that the returned audit findings apply to. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example, `1698778057` |
| `EndTime` | timestamp | body |  | The end of the time period that the returned audit findings apply to. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example, `1698778057` |
| `AuditFindings` | list<[AuditFinding](shapes-1.md#auditfinding)> | body | length ..10 | An array of structures, where each structure contains information about one audit finding, including the auditor results, severity, and associated metric and dependency graphs. |
| `NextToken` | string | body |  | Include this value in your next use of this API to get the next set of audit findings. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEntityEvents`

- Returns a list of change events for a specific entity, such as deployments, configuration changes, or other state-changing activities. This operation helps track the history of changes that may have affected service performance.
- HTTP: `POST /events` (success 200)
- CLI: `aws application-signals list-entity-events`
- boto3: `list_entity_events` (client `application-signals`)
- IAM actions: `application-signals:ListEntityEvents`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `ChangeEvents`
- Read-only

Request (`ListEntityEventsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Entity` | map<string, string> | body | yes | length 1..4 | The entity for which to retrieve change events. This specifies the service, resource, or other entity whose event history you want to examine.<br>This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to.<br>- `AwsAccountId` specifies the account where this object is in.<br>Below is an example of a service.<br>`{ "Type": "Service", "Name": "visits-service", "Environment": "petclinic-test" }`<br>Below is an example of a resource.<br>`{ "Type": "AWS::Resource", "ResourceType": "AWS::DynamoDB::Table", "Identifier": "Customers" }` |
| `StartTime` | timestamp | body | yes |  | The start of the time period to retrieve change events for. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example: `1698778057` |
| `EndTime` | timestamp | body | yes |  | The end of the time period to retrieve change events for. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example: `1698778057` |
| `MaxResults` | integer | query `MaxResults` | no | range 1..250; model default `20` | The maximum number of change events to return in one operation. If you omit this parameter, the default of 50 is used. |
| `NextToken` | string | query `NextToken` | no |  | Include this value, if it was returned by the previous operation, to get the next set of change events. |

Response (`ListEntityEventsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | body |  | The start of the time period that the returned change events apply to. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example: `1698778057` |
| `EndTime` | timestamp | body |  | The end of the time period that the returned change events apply to. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example: `1698778057` |
| `ChangeEvents` | list<[ChangeEvent](shapes-1.md#changeevent)> | body | length ..250 | An array of structures, where each structure contains information about one change event that occurred for the specified entity during the requested time period. |
| `NextToken` | string | body |  | Include this value in your next use of this API to get the next set of change events. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListGroupingAttributeDefinitions`

- Returns the current grouping configuration for this account, including all custom grouping attribute definitions that have been configured. These definitions determine how services are logically grouped based on telemetry attributes, Amazon Web Services tags, or predefined mappings.
- HTTP: `POST /grouping-attribute-definitions` (success 200)
- CLI: `aws application-signals list-grouping-attribute-definitions`
- boto3: `list_grouping_attribute_definitions` (client `application-signals`)
- IAM actions: `application-signals:ListGroupingAttributeDefinitions`
- Read-only

Request (`ListGroupingAttributeDefinitionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | Include this value, if it was returned by the previous operation, to get the next set of grouping attribute definitions. |
| `AwsAccountId` | string | query `AwsAccountId` | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID to retrieve grouping attribute definitions for. Use this when accessing grouping configurations from a different account in cross-account monitoring scenarios. |
| `IncludeLinkedAccounts` | boolean | query `IncludeLinkedAccounts` | no | model default `false` | If you are using this operation in a monitoring account, specify `true` to include grouping attributes from source accounts in the returned data. |

Response (`ListGroupingAttributeDefinitionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupingAttributeDefinitions` | list<[GroupingAttributeDefinition](shapes-1.md#groupingattributedefinition)> | body |  | An array of structures, where each structure contains information about one grouping attribute definition, including the grouping name, source keys, and default values. |
| `UpdatedAt` | timestamp | body |  | The timestamp when the grouping configuration was last updated. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. |
| `NextToken` | string | body |  | Include this value in your next use of this API to get the next set of grouping attribute definitions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListInstrumentationConfigurations`

- Returns all active instrumentation configurations for a service and environment. SDKs use this operation to sync configurations and apply client-side filters locally.<br>Include the previous `SyncedAt` value to perform incremental syncs. When no changes are detected, the response sets `Changed` to `false` and omits configuration details.
- HTTP: `POST /list-instrumentation-configurations` (success 200)
- CLI: `aws application-signals list-instrumentation-configurations`
- boto3: `list_instrumentation_configurations` (client `application-signals`)
- IAM actions: `application-signals:ListInstrumentationConfigurations`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `LatestConfigurations`

Request (`ListInstrumentationConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Service` | string | body | yes | length 1..255; pattern `^[A-Za-z0-9:/+=,.@_-]+$` | The name of the service to retrieve instrumentation configurations for. |
| `Environment` | string | body | yes | length 1..255; pattern `^[A-Za-z0-9:/+=,.@_-]+$` | The environment that the service is running in. |
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | body | yes |  | Type of instrumentation configuration (BREAKPOINT or PROBE). Required to determine which backing store to query. |
| `SyncedAt` | timestamp | body | no |  | The timestamp from the last successful sync. When provided, the response returns `Changed` as `false` if nothing is new since this time, or returns the latest configurations when changes exist. |
| `MaxResults` | integer | body | no | range 1..100; model default `50` | The maximum number of configurations to return in one call. The default is 50 and the maximum is 100. |
| `NextToken` | string | body | no |  | Use the token returned by a previous call to retrieve the next page of configurations. |

Response (`InstrumentationConfigurationsPage`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Service` | string | body | length 1..255 | The service name associated with the returned configurations. |
| `Environment` | string | body | length 1..255 | The environment associated with the returned configurations. |
| `Changed` | boolean | body |  | Indicates whether there are configuration changes since the provided `SyncedAt` timestamp. |
| `LatestConfigurations` | list<[InstrumentationConfigurationWithoutServiceEnv](shapes-1.md#instrumentationconfigurationwithoutserviceenv)> | body |  | The current set of active instrumentation configurations for the service and environment. Items omit service and environment because they are provided in the request. |
| `SyncedAt` | timestamp | body |  | The server timestamp to supply on the next sync call. |
| `SyncInterval` | integer | body | range 60.. | The suggested number of seconds to wait before the next sync request. This is at least 60 seconds to prevent excessive polling. |
| `NextToken` | string | body |  | Pagination token to continue listing configurations when more results are available. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceDependencies`

- Returns a list of service dependencies of the service that you specify. A dependency is an infrastructure component that an operation of this service connects with. Dependencies can include Amazon Web Services services, Amazon Web Services resources, and third-party services.
- HTTP: `POST /service-dependencies` (success 200)
- CLI: `aws application-signals list-service-dependencies`
- boto3: `list_service_dependencies` (client `application-signals`)
- IAM actions: `application-signals:ListServiceDependencies`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `ServiceDependencies`
- Read-only

Request (`ListServiceDependenciesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartTime` | timestamp | query `StartTime` | yes |  | The start of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>Your requested start time will be rounded to the nearest hour. |
| `EndTime` | timestamp | query `EndTime` | yes |  | The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>Your requested end time will be rounded to the nearest hour. |
| `KeyAttributes` | map<string, string> | body | yes | length 1..4 | Use this field to specify which service you want to retrieve information for. You must specify at least the `Type`, `Name`, and `Environment` attributes.<br>This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100; model default `20` | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used. |
| `NextToken` | string | query `NextToken` | no |  | Include this value, if it was returned by the previous operation, to get the next set of service dependencies. |

Response (`ListServiceDependenciesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | body |  | The start of the time period that the returned information applies to. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>This displays the time that Application Signals used for the request. It might not match your request exactly, because it was rounded to the nearest hour. |
| `EndTime` | timestamp | body |  | The end of the time period that the returned information applies to. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>This displays the time that Application Signals used for the request. It might not match your request exactly, because it was rounded to the nearest hour. |
| `ServiceDependencies` | list<[ServiceDependency](shapes-1.md#servicedependency)> | body | length 0..100 | An array, where each object in the array contains information about one of the dependencies of this service. |
| `NextToken` | string | body |  | Include this value in your next use of this API to get next set of service dependencies. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceDependents`

- Returns the list of dependents that invoked the specified service during the provided time range. Dependents include other services, CloudWatch Synthetics canaries, and clients that are instrumented with CloudWatch RUM app monitors.
- HTTP: `POST /service-dependents` (success 200)
- CLI: `aws application-signals list-service-dependents`
- boto3: `list_service_dependents` (client `application-signals`)
- IAM actions: `application-signals:ListServiceDependents`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `ServiceDependents`
- Read-only

Request (`ListServiceDependentsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartTime` | timestamp | query `StartTime` | yes |  | The start of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>Your requested start time will be rounded to the nearest hour. |
| `EndTime` | timestamp | query `EndTime` | yes |  | The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>Your requested start time will be rounded to the nearest hour. |
| `KeyAttributes` | map<string, string> | body | yes | length 1..4 | Use this field to specify which service you want to retrieve information for. You must specify at least the `Type`, `Name`, and `Environment` attributes.<br>This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100; model default `20` | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used. |
| `NextToken` | string | query `NextToken` | no |  | Include this value, if it was returned by the previous operation, to get the next set of service dependents. |

Response (`ListServiceDependentsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | body |  | The start of the time period that the returned information applies to. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>This displays the time that Application Signals used for the request. It might not match your request exactly, because it was rounded to the nearest hour. |
| `EndTime` | timestamp | body |  | The end of the time period that the returned information applies to. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>This displays the time that Application Signals used for the request. It might not match your request exactly, because it was rounded to the nearest hour. |
| `ServiceDependents` | list<[ServiceDependent](shapes-1.md#servicedependent)> | body | length 0..100 | An array, where each object in the array contains information about one of the dependents of this service. |
| `NextToken` | string | body |  | Include this value in your next use of this API to get next set of service dependents. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceLevelObjectiveExclusionWindows`

- Retrieves all exclusion windows configured for a specific SLO.
- HTTP: `GET /slo/{Id}/exclusion-windows` (success 200)
- CLI: `aws application-signals list-service-level-objective-exclusion-windows`
- boto3: `list_service_level_objective_exclusion_windows` (client `application-signals`)
- IAM actions: `application-signals:ListServiceLevelObjectiveExclusionWindows`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `ExclusionWindows`
- Read-only

Request (`ListServiceLevelObjectiveExclusionWindowsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | pattern `^[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$\|^arn:(aws\|aws-us-gov):application-signals:[^:]*:[^:]*:slo/[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The ID of the SLO to list exclusion windows for. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..10 | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used. |
| `NextToken` | string | query `NextToken` | no |  | Include this value, if it was returned by the previous operation, to get the next set of service level objectives. |

Response (`ListServiceLevelObjectiveExclusionWindowsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ExclusionWindows` | list<[ExclusionWindow](shapes-1.md#exclusionwindow)> | body | length ..10 | A list of exclusion windows configured for the SLO. |
| `NextToken` | string | body |  | Include this value, if it was returned by the previous operation, to get the next set of service level objectives. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceLevelObjectives`

- Returns a list of SLOs created in this account.
- HTTP: `POST /slos` (success 200)
- CLI: `aws application-signals list-service-level-objectives`
- boto3: `list_service_level_objectives` (client `application-signals`)
- IAM actions: `application-signals:ListServiceLevelObjectives`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `SloSummaries`
- Read-only

Request (`ListServiceLevelObjectivesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyAttributes` | map<string, string> | body | no | length 1..4 | You can use this optional field to specify which services you want to retrieve SLO information for.<br>This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `OperationName` | string | query `OperationName` | no | length 1..255 | The name of the operation that this SLO is associated with. |
| `DependencyConfig` | [DependencyConfig](shapes-1.md#dependencyconfig) | body | no |  | Identifies the dependency using the `DependencyKeyAttributes` and `DependencyOperationName`. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used. |
| `NextToken` | string | query `NextToken` | no |  | Include this value, if it was returned by the previous operation, to get the next set of service level objectives. |
| `MetricSourceTypes` | list<[MetricSourceType](shapes-1.md#metricsourcetype)> | body | no | length 1..3 | Use this optional field to only include SLOs with the specified metric source types in the output. Supported types are:<br>- Service operation<br>- Service dependency<br>- Service<br>- CloudWatch metric<br>- AppMonitor<br>- Canary |
| `IncludeLinkedAccounts` | boolean | query `IncludeLinkedAccounts` | no | model default `false` | If you are using this operation in a monitoring account, specify `true` to include SLO from source accounts in the returned data.<br>When you are monitoring an account, you can use Amazon Web Services account ID in `KeyAttribute` filter for service source account and `SloOwnerawsaccountID` for SLO source account with `IncludeLinkedAccounts` to filter the returned data to only a single source account. |
| `SloOwnerAwsAccountId` | string | query `SloOwnerAwsAccountId` | no | pattern `^[0-9]{12}$` | SLO's Amazon Web Services account ID. |
| `MetricSource` | [MetricSource](shapes-1.md#metricsource) | body | no |  | Identifies the metric source to filter SLOs by. |

Response (`ListServiceLevelObjectivesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SloSummaries` | list<[ServiceLevelObjectiveSummary](shapes-1.md#servicelevelobjectivesummary)> | body |  | An array of structures, where each structure contains information about one SLO. |
| `NextToken` | string | body |  | Include this value in your next use of this API to get next set of service level objectives. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceOperations`

- Returns a list of the operations of this service that have been discovered by Application Signals. Only the operations that were invoked during the specified time range are returned.
- HTTP: `POST /service-operations` (success 200)
- CLI: `aws application-signals list-service-operations`
- boto3: `list_service_operations` (client `application-signals`)
- IAM actions: `application-signals:ListServiceOperations`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `ServiceOperations`
- Read-only

Request (`ListServiceOperationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartTime` | timestamp | query `StartTime` | yes |  | The start of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>Your requested start time will be rounded to the nearest hour. |
| `EndTime` | timestamp | query `EndTime` | yes |  | The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>Your requested end time will be rounded to the nearest hour. |
| `KeyAttributes` | map<string, string> | body | yes | length 1..4 | Use this field to specify which service you want to retrieve information for. You must specify at least the `Type`, `Name`, and `Environment` attributes.<br>This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100; model default `20` | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used. |
| `NextToken` | string | query `NextToken` | no |  | Include this value, if it was returned by the previous operation, to get the next set of service operations. |

Response (`ListServiceOperationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | body |  | The start of the time period that the returned information applies to. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>This displays the time that Application Signals used for the request. It might not match your request exactly, because it was rounded to the nearest hour. |
| `EndTime` | timestamp | body |  | The end of the time period that the returned information applies to. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>This displays the time that Application Signals used for the request. It might not match your request exactly, because it was rounded to the nearest hour. |
| `ServiceOperations` | list<[ServiceOperation](shapes-1.md#serviceoperation)> | body | length 0..100 | An array of structures that each contain information about one operation of this service. |
| `NextToken` | string | body |  | Include this value in your next use of this API to get next set of service operations. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceStates`

- Returns information about the last deployment and other change states of services. This API provides visibility into recent changes that may have affected service performance, helping with troubleshooting and change correlation.
- HTTP: `POST /service/states` (success 200)
- CLI: `aws application-signals list-service-states`
- boto3: `list_service_states` (client `application-signals`)
- IAM actions: `application-signals:ListServiceStates`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `ServiceStates`

Request (`ListServiceStatesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartTime` | timestamp | body | yes |  | The start of the time period to retrieve service state information for. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example, `1698778057`. |
| `EndTime` | timestamp | body | yes |  | The end of the time period to retrieve service state information for. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example, `1698778057`. |
| `MaxResults` | integer | body | no | range ..250; model default `20` | The maximum number of service states to return in one operation. If you omit this parameter, the default of 20 is used. |
| `NextToken` | string | body | no |  | Include this value, if it was returned by the previous operation, to get the next set of service states. |
| `IncludeLinkedAccounts` | boolean | body | no | model default `false` | If you are using this operation in a monitoring account, specify `true` to include service states from source accounts in the returned data. |
| `AwsAccountId` | string | body | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID to filter service states by. Use this to limit results to services from a specific account. |
| `AttributeFilters` | list<[AttributeFilter](shapes-1.md#attributefilter)> | body | no | length ..20 | A list of attribute filters to narrow down the services. You can filter by platform, environment, or other service attributes. |

Response (`ListServiceStatesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | body |  | The start of the time period that the returned information applies to. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example, `1698778057`. |
| `EndTime` | timestamp | body |  | The end of the time period that the returned information applies to. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example, `1698778057`. |
| `ServiceStates` | list<[ServiceState](shapes-1.md#servicestate)> | body | length ..250 | An array of structures, where each structure contains information about the state of one service, including its latest change events such as deployments. |
| `NextToken` | string | body |  | Include this value in your next use of this API to get the next set of service states. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServices`

- Returns a list of services that have been discovered by Application Signals. A service represents a minimum logical and transactional unit that completes a business function. Services are discovered through Application Signals instrumentation.
- HTTP: `GET /services` (success 200)
- CLI: `aws application-signals list-services`
- boto3: `list_services` (client `application-signals`)
- IAM actions: `application-signals:ListServices`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `ServiceSummaries`
- Read-only

Request (`ListServicesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartTime` | timestamp | query `StartTime` | yes |  | The start of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>Your requested start time will be rounded to the nearest hour. |
| `EndTime` | timestamp | query `EndTime` | yes |  | The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>Your requested start time will be rounded to the nearest hour. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100; model default `50` | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used. |
| `NextToken` | string | query `NextToken` | no |  | Include this value, if it was returned by the previous operation, to get the next set of services. |
| `IncludeLinkedAccounts` | boolean | query `IncludeLinkedAccounts` | no | model default `false` | If you are using this operation in a monitoring account, specify `true` to include services from source accounts in the returned data. |
| `AwsAccountId` | string | query `AwsAccountId` | no | pattern `^[0-9]{12}$` | Amazon Web Services Account ID. |

Response (`ListServicesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | body |  | The start of the time period that the returned information applies to. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>This displays the time that Application Signals used for the request. It might not match your request exactly, because it was rounded to the nearest hour. |
| `EndTime` | timestamp | body |  | The end of the time period that the returned information applies to. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>This displays the time that Application Signals used for the request. It might not match your request exactly, because it was rounded to the nearest hour. |
| `ServiceSummaries` | list<[ServiceSummary](shapes-1.md#servicesummary)> | body |  | An array of structures, where each structure contains some information about a service. To get complete information about a service, use [GetService](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetService.html). |
| `NextToken` | string | body |  | Include this value in your next use of this API to get next set of services. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Displays the tags associated with a CloudWatch resource. Tags can be assigned to service level objectives.
- HTTP: `GET /tags` (success 200)
- CLI: `aws application-signals list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `application-signals`)
- IAM actions: `application-signals:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | query `ResourceArn` | yes | length 1..1024 | The Amazon Resource Name (ARN) of the CloudWatch resource that you want to view tags for.<br>The ARN format of an Application Signals SLO is `arn:aws:cloudwatch:Region:account-id:slo:slo-name`<br>For more information about ARN format, see [Resource Types Defined by Amazon CloudWatch](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazoncloudwatch.html#amazoncloudwatch-resources-for-iam-policies) in the Amazon Web Services General Reference. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | The list of tag keys and values associated with the resource you specified. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `PutGroupingConfiguration`

- Creates or updates the grouping configuration for this account. This operation allows you to define custom grouping attributes that determine how services are logically grouped based on telemetry attributes, Amazon Web Services tags, or predefined mappings. These grouping attributes can then be used to organize and filter services in the Application Signals console and APIs.
- HTTP: `PUT /grouping-configuration` (success 200)
- CLI: `aws application-signals put-grouping-configuration`
- boto3: `put_grouping_configuration` (client `application-signals`)
- IAM actions: `application-signals:PutGroupingConfiguration`
- Idempotent

Request (`PutGroupingConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupingAttributeDefinitions` | list<[GroupingAttributeDefinition](shapes-1.md#groupingattributedefinition)> | body | yes |  | An array of grouping attribute definitions that specify how services should be grouped. Each definition includes a friendly name, source keys to derive the grouping value from, and an optional default value. |

Response (`PutGroupingConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupingConfiguration` | [GroupingConfiguration](shapes-1.md#groupingconfiguration) | body |  | A structure containing the updated grouping configuration, including all grouping attribute definitions and the timestamp when it was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ReportInstrumentationConfigurationStatus`

- Reports the status of one or more instrumentation configurations from SDK instances. Use this to record when configurations become ready, hit errors, become active, or are disabled by limits.<br>Report `READY`, `ERROR`, and `DISABLED` when the status changes. Report `ACTIVE` periodically (for example, every minute) while instrumentation is running.
- HTTP: `POST /report-instrumentation-configuration-status`
- CLI: `aws application-signals report-instrumentation-configuration-status`
- boto3: `report_instrumentation_configuration_status` (client `application-signals`)
- IAM actions: `application-signals:ReportInstrumentationConfigurationStatus`
- Idempotent

Request (`ReportInstrumentationConfigurationStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Service` | string | body | yes | length 1..255 | The service that the reported configurations belong to. |
| `Environment` | string | body | yes | length 1..255 | The environment that the service is running in. |
| `Configurations` | list<[InstrumentationConfigurationStatusReport](shapes-1.md#instrumentationconfigurationstatusreport)> | body | yes | length 1..100 | An array of configuration status reports (up to 100) that include the instrumentation type, signal type, location hash, status, timestamp, and optional error cause. |

Response (`ReportInstrumentationConfigurationStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Service` | string | body | length 1..255 | The service name echoed from the request. |
| `Environment` | string | body | length 1..255 | The environment echoed from the request. |
| `UnprocessedStatusEvents` | list<[UnprocessedStatusEvent](shapes-1.md#unprocessedstatusevent)> | body |  | Status events that failed to be processed. Each entry includes the configuration identifiers, status, timestamp, and a reason for the failure. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartDiscovery`

- Enables this Amazon Web Services account to be able to use CloudWatch Application Signals by creating the AWSServiceRoleForCloudWatchApplicationSignals service-linked role. This service- linked role has the following permissions:<br>- `xray:GetServiceGraph`<br>- `logs:StartQuery`<br>- `logs:GetQueryResults`<br>- `cloudwatch:GetMetricData`<br>- `cloudwatch:ListMetrics`<br>- `tag:GetResources`<br>- `autoscaling:DescribeAutoScalingGroups`<br>A service-linked CloudTrail event channel is created to process CloudTrail events and return change event information. This includes last deployment time, userName, eventName, and other event metadata.<br>After completing this step, you still need to instrument your Java and Python applications to send data to Application Signals. For more information, see [Enabling Application Signals](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Application-Signals-Enable.html).
- HTTP: `POST /start-discovery` (success 200)
- CLI: `aws application-signals start-discovery`
- boto3: `start_discovery` (client `application-signals`)
- IAM actions: `application-signals:StartDiscovery`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `xray:GetServiceGraph`, `logs:StartQuery`, `logs:GetQueryResults`, `cloudwatch:GetMetricData`, `cloudwatch:ListMetrics`, `tag:GetResources`, `autoscaling:DescribeAutoScalingGroups`

Request (`StartDiscoveryInput`):

(no members)

Response (`StartDiscoveryOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified CloudWatch resource, such as a service level objective.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.<br>You can use the `TagResource` action with an alarm that already has tags. If you specify a new tag key for the alarm, this tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with the alarm, the new tag value that you specify replaces the previous value for that tag.<br>You can associate as many as 50 tags with a CloudWatch resource.
- HTTP: `POST /tag-resource` (success 200)
- CLI: `aws application-signals tag-resource`
- boto3: `tag_resource` (client `application-signals`)
- IAM actions: `application-signals:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes | length 1..1024 | The Amazon Resource Name (ARN) of the CloudWatch resource that you want to set tags for.<br>The ARN format of an Application Signals SLO is `arn:aws:cloudwatch:Region:account-id:slo:slo-name`<br>For more information about ARN format, see [Resource Types Defined by Amazon CloudWatch](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazoncloudwatch.html#amazoncloudwatch-resources-for-iam-policies) in the Amazon Web Services General Reference. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes | length 0..200 | The list of key-value pairs to associate with the alarm. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UntagResource`

- Removes one or more tags from the specified resource.
- HTTP: `POST /untag-resource` (success 200)
- CLI: `aws application-signals untag-resource`
- boto3: `untag_resource` (client `application-signals`)
- IAM actions: `application-signals:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes | length 1..1024 | The Amazon Resource Name (ARN) of the CloudWatch resource that you want to delete tags from.<br>The ARN format of an Application Signals SLO is `arn:aws:cloudwatch:Region:account-id:slo:slo-name`<br>For more information about ARN format, see [Resource Types Defined by Amazon CloudWatch](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazoncloudwatch.html#amazoncloudwatch-resources-for-iam-policies) in the Amazon Web Services General Reference. |
| `TagKeys` | list<string> | body | yes | length 0..200 | The list of tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateServiceLevelObjective`

- Updates an existing service level objective (SLO). If you omit parameters, the previous values of those parameters are retained.<br>You cannot change from a period-based SLO to a request-based SLO, or change from a request-based SLO to a period-based SLO.
- HTTP: `PATCH /slo/{Id}` (success 200)
- CLI: `aws application-signals update-service-level-objective`
- boto3: `update_service_level_objective` (client `application-signals`)
- IAM actions: `application-signals:UpdateServiceLevelObjective`

Request (`UpdateServiceLevelObjectiveInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | pattern `^[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$\|^arn:(aws\|aws-us-gov):application-signals:[^:]*:[^:]*:slo/[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The Amazon Resource Name (ARN) or name of the service level objective that you want to update. |
| `Description` | string | body | no | length 1..1024 | An optional description for the SLO. |
| `SliConfig` | [ServiceLevelIndicatorConfig](shapes-1.md#servicelevelindicatorconfig) | body | no |  | If this SLO is a period-based SLO, this structure defines the information about what performance metric this SLO will monitor. |
| `RequestBasedSliConfig` | [RequestBasedServiceLevelIndicatorConfig](shapes-1.md#requestbasedservicelevelindicatorconfig) | body | no |  | If this SLO is a request-based SLO, this structure defines the information about what performance metric this SLO will monitor.<br>You can't specify both `SliConfig` and `RequestBasedSliConfig` in the same operation. |
| `Goal` | [Goal](shapes-1.md#goal) | body | no |  | A structure that contains the attributes that determine the goal of the SLO. This includes the time period for evaluation and the attainment threshold. |
| `BurnRateConfigurations` | list<[BurnRateConfiguration](shapes-1.md#burnrateconfiguration)> | body | no | length ..10 | Use this array to create burn rates for this SLO. Each burn rate is a metric that indicates how fast the service is consuming the error budget, relative to the attainment goal of the SLO. |
| `AutoInvestigationEnabled` | boolean | body | no |  | Indicates whether DevOps Agent will automatically investigate this SLO when it is breached |

Response (`UpdateServiceLevelObjectiveOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Slo` | [ServiceLevelObjective](shapes-1.md#servicelevelobjective) | body |  | A structure that contains information about the SLO that you just updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-signals/service/2024-04-15/application-signals-2024-04-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-signals.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/application-signals/2024-04-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/application-signals/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

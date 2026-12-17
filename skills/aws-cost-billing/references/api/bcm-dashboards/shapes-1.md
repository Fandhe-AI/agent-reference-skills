---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-dashboards/service/2025-08-18/bcm-dashboards-2025-08-18.json
---

# AWS Billing and Cost Management Dashboards data types (bcm-dashboards)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bcm-dashboards`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-dashboards/service/2025-08-18/bcm-dashboards-2025-08-18.json#L2953-L2959 (shape `TableDisplayConfigStruct`, lines 2953-2959 of the model file, verbatim):

```json
    "com.amazonaws.bcmdashboards#TableDisplayConfigStruct": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Configuration structure for customizing the tabular display of widget data.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be completed due to a conflict with the current state of the resource. For example, attempting to create a resource that already exists or is being created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### CostAndUsageQuery

- Kind: structure
- Defines the parameters for retrieving Amazon Web Services cost and usage data. Includes specifications for metrics, time periods, granularity, grouping dimensions, and filtering conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metrics` | list<[MetricName](shapes-1.md#metricname)> | yes |  | The specific cost and usage metrics to retrieve.<br>Note:<br>Valid values for CostAndUsageQuery metrics are `AmortizedCost`, `BlendedCost`, `NetAmortizedCost`, `NetUnblendedCost`, `NormalizedUsageAmount`, `UnblendedCost`, and `UsageQuantity`. |
| `timeRange` | [DateTimeRange](shapes-1.md#datetimerange) | yes |  | The time period for which to retrieve data. Can be specified as absolute dates or relative time periods. |
| `granularity` | [Granularity](shapes-1.md#granularity) | yes |  | The granularity of the retrieved data: `HOURLY`, `DAILY`, or `MONTHLY`. |
| `groupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no |  | Specifies how to group the retrieved data, such as by `SERVICE`, `ACCOUNT`, or `TAG`. |
| `filter` | [Expression](shapes-1.md#expression) | no |  | The filter expression to be applied to the cost and usage data. |

### CostCategoryValues

- Kind: structure
- Specifies the values and match options for cost category-based filtering in cost and usage queries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The key of the cost category to filter on. |
| `values` | list<string> | no |  | The values to match for the specified cost category key. |
| `matchOptions` | list<[MatchOption](shapes-1.md#matchoption)> | no |  | The match options for cost category values, such as `EQUALS`, `CONTAINS`, `STARTS_WITH`, or `ENDS_WITH`. |

### DashboardReference

- Kind: structure
- Contains basic information about a dashboard, including its ARN, name, type, and timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the referenced dashboard. |
| `name` | string | yes | length 2..50; pattern `^(?!.* {2})[a-zA-Z][a-zA-Z0-9 _-]{0,48}[a-zA-Z0-9_-]$` | The name of the referenced dashboard. |
| `description` | string | no | length 1..200; pattern `^(?!.* {2})[ a-zA-Z0-9.,!?;:@#$%&\-_/\\]*$` | The description of the referenced dashboard. |
| `type` | [DashboardType](shapes-1.md#dashboardtype) | yes |  | The dashboard type. |
| `createdAt` | timestamp | yes |  | The timestamp when the dashboard was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the dashboard was last modified. |

### DashboardType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM` |  |

### DateTimeRange

- Kind: structure
- Defines a time period with explicit start and end times for data queries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | [DateTimeValue](shapes-1.md#datetimevalue) | yes |  | The start time of the date range for querying data. |
| `endTime` | [DateTimeValue](shapes-1.md#datetimevalue) | yes |  | The end time of the date range for querying data. |

### DateTimeType

- Kind: enum

| Value | Description |
|---|---|
| `ABSOLUTE` |  |
| `RELATIVE` |  |

### DateTimeValue

- Kind: structure
- Represents a point in time that can be specified as either an absolute date (for example, "2025-07-01") or a relative time period using ISO 8601 duration format (for example, "-P3M" for three months ago).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [DateTimeType](shapes-1.md#datetimetype) | yes |  | The type of date/time value: `ABSOLUTE` for specific dates or `RELATIVE` for dynamic time periods. |
| `value` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The actual date/time value. |

### Dimension

- Kind: enum

| Value | Description |
|---|---|
| `AZ` |  |
| `INSTANCE_TYPE` |  |
| `LINKED_ACCOUNT` |  |
| `OPERATION` |  |
| `PURCHASE_TYPE` |  |
| `REGION` |  |
| `SERVICE` |  |
| `USAGE_TYPE` |  |
| `USAGE_TYPE_GROUP` |  |
| `RECORD_TYPE` |  |
| `RESOURCE_ID` |  |
| `SUBSCRIPTION_ID` |  |
| `TAG_KEY` |  |
| `OPERATING_SYSTEM` |  |
| `TENANCY` |  |
| `BILLING_ENTITY` |  |
| `RESERVATION_ID` |  |
| `COST_CATEGORY_NAME` |  |
| `DATABASE_ENGINE` |  |
| `LEGAL_ENTITY_NAME` |  |
| `SAVINGS_PLANS_TYPE` |  |
| `INSTANCE_TYPE_FAMILY` |  |
| `CACHE_ENGINE` |  |
| `DEPLOYMENT_OPTION` |  |
| `SCOPE` |  |
| `PLATFORM` |  |

### DimensionValues

- Kind: structure
- Specifies the values and match options for dimension-based filtering in cost and usage queries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [Dimension](shapes-1.md#dimension) | yes |  | The key of the dimension to filter on (for example, `SERVICE`, `USAGE_TYPE`, or `OPERATION`). |
| `values` | list<string> | yes |  | The values to match for the specified dimension key. |
| `matchOptions` | list<[MatchOption](shapes-1.md#matchoption)> | no |  | The match options for dimension values, such as `EQUALS`, `CONTAINS`, `STARTS_WITH`, or `ENDS_WITH`. |

### DisplayConfig

- Kind: union
- Defines how the widget's data should be visualized, including chart type, color schemes, axis configurations, and other display preferences.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `graph` | map<string, [GraphDisplayConfig](shapes-1.md#graphdisplayconfig)> | no |  | The configuration for graphical display of the widget data, including chart type and visual options. |
| `table` | [TableDisplayConfigStruct](shapes-1.md#tabledisplayconfigstruct) | no |  | The configuration for tabular display of the widget data. |

### Expression

- Kind: structure
- Defines complex filtering conditions using logical operators (`AND`, `OR`, `NOT`) and various filter types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `or` | list<[Expression](shapes-1.md#expression)> | no |  | A list of expressions to combine with OR logic. |
| `and` | list<[Expression](shapes-1.md#expression)> | no |  | A list of expressions to combine with AND logic. |
| `not` | [Expression](shapes-1.md#expression) | no |  | An expression to negate with NOT logic. |
| `dimensions` | [DimensionValues](shapes-1.md#dimensionvalues) | no |  | The dimension values to include in the filter expression. |
| `tags` | [TagValues](shapes-1.md#tagvalues) | no |  | The tag values to include in the filter expression. |
| `costCategories` | [CostCategoryValues](shapes-1.md#costcategoryvalues) | no |  | The cost category values to include in the filter expression. |

### Granularity

- Kind: enum

| Value | Description |
|---|---|
| `HOURLY` |  |
| `DAILY` |  |
| `MONTHLY` |  |

### GraphDisplayConfig

- Kind: structure
- Defines the visual representation settings for widget data, including the visualization type, styling options, and display preferences for different metric types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `visualType` | [VisualType](shapes-1.md#visualtype) | yes |  | The type of visualization to use for the data. |

### GroupDefinition

- Kind: structure
- Specifies how to group cost and usage data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..1024; pattern `^[\S\s]*$` | The key to use for grouping cost and usage data. |
| `type` | [GroupDefinitionType](shapes-1.md#groupdefinitiontype) | no | model default `"DIMENSION"` | The type of grouping to apply. |

### GroupDefinitionType

- Kind: enum

| Value | Description |
|---|---|
| `DIMENSION` |  |
| `TAG` |  |
| `COST_CATEGORY` |  |

### HealthStatus

- Kind: structure
- Contains the health status information for a scheduled report, including the status code and any reasons for an unhealthy state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | [HealthStatusCode](shapes-1.md#healthstatuscode) | yes |  | The health status code. `HEALTHY` indicates the scheduled report is configured properly and has all required permissions to execute. `UNHEALTHY` indicates the scheduled report is unable to deliver the notification to the default Amazon EventBridge EventBus in your account and your action is needed. The reason for the unhealthy state is captured in the health status reasons. |
| `lastRefreshedAt` | timestamp | no |  | The timestamp when the health status was last refreshed. |
| `statusReasons` | list<[StatusReason](shapes-1.md#statusreason)> | no |  | The list of reasons for the current health status. Only present when the status is `UNHEALTHY`. |

### HealthStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `HEALTHY` |  |
| `UNHEALTHY` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### MatchOption

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `ABSENT` |  |
| `STARTS_WITH` |  |
| `ENDS_WITH` |  |
| `CONTAINS` |  |
| `GREATER_THAN_OR_EQUAL` |  |
| `CASE_SENSITIVE` |  |
| `CASE_INSENSITIVE` |  |

### MetricName

- Kind: enum

| Value | Description |
|---|---|
| `AmortizedCost` |  |
| `BlendedCost` |  |
| `NetAmortizedCost` |  |
| `NetUnblendedCost` |  |
| `NormalizedUsageAmount` |  |
| `UnblendedCost` |  |
| `UsageQuantity` |  |
| `SpendCoveredBySavingsPlans` |  |
| `Hour` |  |
| `Unit` |  |
| `Cost` |  |

### QueryParameters

- Kind: union
- Defines the data retrieval parameters for a widget.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `costAndUsage` | [CostAndUsageQuery](shapes-1.md#costandusagequery) | no |  | The parameters for querying cost and usage data, including metrics, time range, granularity, grouping dimensions, and filters. |
| `savingsPlansCoverage` | [SavingsPlansCoverageQuery](shapes-1.md#savingsplanscoveragequery) | no |  | The parameters for querying Savings Plans coverage data, showing how much of your eligible compute usage is covered by Savings Plans. |
| `savingsPlansUtilization` | [SavingsPlansUtilizationQuery](shapes-1.md#savingsplansutilizationquery) | no |  | The parameters for querying Savings Plans utilization data, showing how effectively your Savings Plans are being used. |
| `reservationCoverage` | [ReservationCoverageQuery](shapes-1.md#reservationcoveragequery) | no |  | The parameters for querying Reserved Instance coverage data, showing how much of your eligible instance usage is covered by Reserved Instances. |
| `reservationUtilization` | [ReservationUtilizationQuery](shapes-1.md#reservationutilizationquery) | no |  | The parameters for querying Reserved Instance utilization data, showing how effectively your Reserved Instances are being used. |

### ReservationCoverageQuery

- Kind: structure
- Defines the parameters for querying Reserved Instance coverage data, including grouping options, metrics, and sorting preferences.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeRange` | [DateTimeRange](shapes-1.md#datetimerange) | yes |  |  |
| `groupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no |  | Specifies how to group the Reserved Instance coverage data, such as by service, Region, or instance type. |
| `granularity` | [Granularity](shapes-1.md#granularity) | no |  | The time granularity of the retrieved data: `HOURLY`, `DAILY`, or `MONTHLY`. |
| `filter` | [Expression](shapes-1.md#expression) | no |  |  |
| `metrics` | list<[MetricName](shapes-1.md#metricname)> | no |  | The coverage metrics to include in the results.<br>Note:<br>Valid values for ReservationCoverageQuery metrics are `Hour`, `Unit`, and `Cost`. |

### ReservationUtilizationQuery

- Kind: structure
- Defines the parameters for querying Reserved Instance utilization data, including grouping options and time granularity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeRange` | [DateTimeRange](shapes-1.md#datetimerange) | yes |  |  |
| `groupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no |  | Specifies how to group the Reserved Instance utilization data, such as by service, Region, or instance type. |
| `granularity` | [Granularity](shapes-1.md#granularity) | no |  | The time granularity of the retrieved data: `HOURLY`, `DAILY`, or `MONTHLY`. |
| `filter` | [Expression](shapes-1.md#expression) | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource (dashboard, policy, or widget) was not found. Verify the ARN and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### ResourceTag

- Kind: structure
- A key-value pair that can be attached to a dashboard for organization and management purposes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[\S\s]*$` | The key of the tag to be attached to the dashboard resource. |
| `value` | string | yes | length 0..256; pattern `^[\S\s]*$` | The value of the tag to be attached to the dashboard resource. |

### SavingsPlansCoverageQuery

- Kind: structure
- Defines the parameters for querying Savings Plans coverage data, including metrics, grouping options, and time granularity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeRange` | [DateTimeRange](shapes-1.md#datetimerange) | yes |  |  |
| `metrics` | list<[MetricName](shapes-1.md#metricname)> | no |  | The coverage metrics to include in the results.<br>Note:<br>Valid value for SavingsPlansCoverageQuery metrics is `SpendCoveredBySavingsPlans`. |
| `granularity` | [Granularity](shapes-1.md#granularity) | no |  | The time granularity of the retrieved data: `HOURLY`, `DAILY`, or `MONTHLY`. |
| `groupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no |  | Specifies how to group the Savings Plans coverage data, such as by service or instance family. |
| `filter` | [Expression](shapes-1.md#expression) | no |  |  |

### SavingsPlansUtilizationQuery

- Kind: structure
- Defines the parameters for querying Savings Plans utilization data, including time granularity and sorting preferences.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeRange` | [DateTimeRange](shapes-1.md#datetimerange) | yes |  |  |
| `granularity` | [Granularity](shapes-1.md#granularity) | no |  | The time granularity of the retrieved data: `HOURLY`, `DAILY`, or `MONTHLY`. |
| `filter` | [Expression](shapes-1.md#expression) | no |  |  |

### ScheduleConfig

- Kind: structure
- Defines the schedule for a scheduled report, including the cron expression, time zone, active period, and the schedule state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduleExpression` | string | no | length 0..1024; pattern `^[\S\s]*$` | The schedule expression that specifies when to trigger the scheduled report run. This value must be a cron expression consisting of six fields separated by white spaces: `cron(minutes hours day_of_month month day_of_week year)`. |
| `scheduleExpressionTimeZone` | string | no | length 0..1024; pattern `^[\S\s]*$` | The time zone for the schedule expression, for example, `UTC`. |
| `schedulePeriod` | [SchedulePeriod](shapes-1.md#scheduleperiod) | no |  | The time period during which the schedule is active. |
| `state` | [ScheduleState](shapes-1.md#schedulestate) | no |  | The state of the schedule. `ENABLED` means the scheduled report runs according to its schedule expression. `DISABLED` means the scheduled report is paused and will not run until re-enabled. |

### SchedulePeriod

- Kind: structure
- Defines the active time period for execution of the scheduled report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | timestamp | no |  | The start time of the schedule period. If not specified, defaults to the time of the create or update request. The start time cannot be more than 5 minutes before the time of the request. |
| `endTime` | timestamp | no |  | The end time of the schedule period. If not specified, defaults to 3 years from the time of the create or update request. The maximum allowed value is 3 years from the current time. Setting an end time beyond this limit returns a `ValidationException`. |

### ScheduleState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ScheduledReport

- Kind: structure
- Contains the full configuration and metadata of a scheduled report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:scheduled-report/(\*\|[-a-z0-9]+)$` | The ARN of the scheduled report. |
| `name` | string | yes | length 2..50; pattern `^(?!.* {2})[a-zA-Z][a-zA-Z0-9 _-]{0,48}[a-zA-Z0-9_-]$` | The name of the scheduled report. |
| `dashboardArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the dashboard associated with the scheduled report. |
| `scheduledReportExecutionRoleArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The ARN of the IAM role that the scheduled report uses to execute. Amazon Web Services Billing and Cost Management Dashboards will assume this IAM role while executing the scheduled report. |
| `scheduleConfig` | [ScheduleConfig](shapes-1.md#scheduleconfig) | yes |  | The schedule configuration that defines when and how often the report is generated. |
| `description` | string | no | length 1..200; pattern `^(?!.* {2})[ a-zA-Z0-9.,!?;:@#$%&\-_/\\]*$` | A description of the scheduled report's purpose or contents. |
| `widgetIds` | list<string> | no | length ..1 | The list of widget identifiers included in the scheduled report. |
| `widgetDateRangeOverride` | [DateTimeRange](shapes-1.md#datetimerange) | no |  | The date range override applied to widgets in the scheduled report. |
| `createdAt` | timestamp | no |  | The timestamp when the scheduled report was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the scheduled report was last modified. |
| `lastExecutionAt` | timestamp | no |  | The timestamp of the most recent execution of the scheduled report. |
| `healthStatus` | [HealthStatus](shapes-1.md#healthstatus) | no |  | The health status of the scheduled report at last refresh time. |

### ScheduledReportInput

- Kind: structure
- Defines the configuration for creating a new scheduled report, including the dashboard, schedule, execution role, and optional widget settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 2..50; pattern `^(?!.* {2})[a-zA-Z][a-zA-Z0-9 _-]{0,48}[a-zA-Z0-9_-]$` | The name of the scheduled report. |
| `dashboardArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the dashboard to generate the scheduled report from. |
| `scheduledReportExecutionRoleArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The ARN of the IAM role that the scheduled report uses to execute. Amazon Web Services Billing and Cost Management Dashboards will assume this IAM role while executing the scheduled report. |
| `scheduleConfig` | [ScheduleConfig](shapes-1.md#scheduleconfig) | yes |  | The schedule configuration that defines when and how often the report is generated. If the schedule state is not specified, it defaults to `ENABLED`. |
| `description` | string | no | length 1..200; pattern `^(?!.* {2})[ a-zA-Z0-9.,!?;:@#$%&\-_/\\]*$` | A description of the scheduled report's purpose or contents. |
| `widgetIds` | list<string> | no | length ..1 | The list of widget identifiers to include in the scheduled report. If not specified, all widgets in the dashboard are included. |
| `widgetDateRangeOverride` | [DateTimeRange](shapes-1.md#datetimerange) | no |  | The date range override to apply to widgets in the scheduled report. |

### ScheduledReportSummary

- Kind: structure
- Contains summary information for a scheduled report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:scheduled-report/(\*\|[-a-z0-9]+)$` | The ARN of the scheduled report. |
| `name` | string | yes | length 2..50; pattern `^(?!.* {2})[a-zA-Z][a-zA-Z0-9 _-]{0,48}[a-zA-Z0-9_-]$` | The name of the scheduled report. |
| `dashboardArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the dashboard associated with the scheduled report. |
| `scheduleExpression` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The schedule expression that defines when the report runs. |
| `state` | [ScheduleState](shapes-1.md#schedulestate) | yes |  | The state of the schedule: `ENABLED` or `DISABLED`. |
| `healthStatus` | [HealthStatus](shapes-1.md#healthstatus) | yes |  | The health status of the scheduled report as of its last refresh time. |
| `scheduleExpressionTimeZone` | string | no | length 0..1024; pattern `^[\S\s]*$` | The time zone for the schedule expression, for example, `UTC`. |
| `widgetIds` | list<string> | no | length ..1 | The list of widget identifiers included in the scheduled report. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota. Review the service quotas for Amazon Web Services Billing and Cost Management Dashboards and retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### StatusReason

- Kind: enum

| Value | Description |
|---|---|
| `DATA_SOURCE_ACCESS_DENIED` |  |
| `EXECUTION_ROLE_ASSUME_FAILED` |  |
| `EXECUTION_ROLE_INSUFFICIENT_PERMISSIONS` |  |
| `DASHBOARD_NOT_FOUND` |  |
| `DASHBOARD_ACCESS_DENIED` |  |
| `INTERNAL_FAILURE` |  |
| `WIDGET_ID_NOT_FOUND` |  |

### TableDisplayConfigStruct

- Kind: structure
- Configuration structure for customizing the tabular display of widget data.

(no members)

### TagValues

- Kind: structure
- Specifies tag-based filtering options for cost and usage queries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The key of the tag to filter on. |
| `values` | list<string> | no |  | The values to match for the specified tag key. |
| `matchOptions` | list<[MatchOption](shapes-1.md#matchoption)> | no |  | The match options for tag values, such as `EQUALS`, `CONTAINS`, `STARTS_WITH`, or `ENDS_WITH`. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input parameters do not satisfy the requirements. Check the error message for specific validation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### VisualType

- Kind: enum

| Value | Description |
|---|---|
| `LINE` |  |
| `BAR` |  |
| `STACK` |  |

### Widget

- Kind: structure
- A configurable visualization component within a dashboard that displays specific cost and usage metrics. Each widget can show data as charts or tables and includes settings for data querying, filtering, and visual presentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` | The unique identifier for the widget. |
| `title` | string | yes | length 2..50; pattern `^(?!.* {2})[a-zA-Z0-9_-][ a-zA-Z0-9_-]*[a-zA-Z0-9_-]$` | The title of the widget. |
| `description` | string | no | length 1..200; pattern `^(?!.* {2})[ a-zA-Z0-9.,!?;:@#$%&\-_/\\]*$` | A description of the widget's purpose or the data it displays. |
| `width` | integer | no | range 2..6; model default `4` | The width of the widget in column spans. The dashboard layout consists of a grid system. |
| `height` | integer | no | range 4..10; model default `7` | The height of the widget in row spans. The dashboard layout consists of a grid system. |
| `horizontalOffset` | integer | no | model default `0` | Specifies the starting column position of the widget in the dashboard's grid layout. Used to control widget placement. |
| `configs` | list<[WidgetConfig](shapes-1.md#widgetconfig)> | yes | length 1..2 | An array of configurations that define the data queries and display settings for the widget. |

### WidgetConfig

- Kind: structure
- Defines the complete configuration for a widget, including data retrieval settings and visualization preferences.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryParameters` | [QueryParameters](shapes-1.md#queryparameters) | yes |  | The parameters that define what data the widget should retrieve and how it should be filtered or grouped. |
| `displayConfig` | [DisplayConfig](shapes-1.md#displayconfig) | yes |  | The configuration that determines how the retrieved data should be visualized in the widget. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-dashboards/service/2025-08-18/bcm-dashboards-2025-08-18.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

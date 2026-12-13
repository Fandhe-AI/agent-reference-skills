---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling-plans/service/2018-01-06/auto-scaling-plans-2018-01-06.json
---

# AWS Auto Scaling Plans operations (auto-scaling-plans)

## Signature / Usage

Operations of `auto-scaling-plans` (sdkId `Auto Scaling Plans`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateScalingPlan`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AnyScaleScalingPlannerFrontendService.CreateScalingPlan
```

## Options / Props

### `CreateScalingPlan`

- Creates a scaling plan.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleScalingPlannerFrontendService.CreateScalingPlan`
- CLI: `aws autoscaling-plans create-scaling-plan`
- boto3: `create_scaling_plan` (client `autoscaling-plans`)
- IAM actions: `autoscaling-plans:CreateScalingPlan`

Request (`CreateScalingPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalingPlanName` | string | yes | length 1..128; pattern `^[\p{Print}&&[^\|:/]]+$` | The name of the scaling plan. Names cannot contain vertical bars, colons, or forward slashes. |
| `ApplicationSource` | [ApplicationSource](shapes-1.md#applicationsource) | yes |  | A CloudFormation stack or set of tags. You can create one scaling plan per application source.<br>For more information, see [ApplicationSource](https://docs.aws.amazon.com/autoscaling/plans/APIReference/API_ApplicationSource.html) in the AWS Auto Scaling API Reference. |
| `ScalingInstructions` | list<[ScalingInstruction](shapes-1.md#scalinginstruction)> | yes |  | The scaling instructions.<br>For more information, see [ScalingInstruction](https://docs.aws.amazon.com/autoscaling/plans/APIReference/API_ScalingInstruction.html) in the AWS Auto Scaling API Reference. |

Response (`CreateScalingPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScalingPlanVersion` | long |  | The version number of the scaling plan. This value is always `1`. Currently, you cannot have multiple scaling plan versions. |

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteScalingPlan`

- Deletes the specified scaling plan.<br>Deleting a scaling plan deletes the underlying ScalingInstruction for all of the scalable resources that are covered by the plan.<br>If the plan has launched resources or has scaling activities in progress, you must delete those resources separately.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleScalingPlannerFrontendService.DeleteScalingPlan`
- CLI: `aws autoscaling-plans delete-scaling-plan`
- boto3: `delete_scaling_plan` (client `autoscaling-plans`)
- IAM actions: `autoscaling-plans:DeleteScalingPlan`

Request (`DeleteScalingPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalingPlanName` | string | yes | length 1..128; pattern `^[\p{Print}&&[^\|:/]]+$` | The name of the scaling plan. |
| `ScalingPlanVersion` | long | yes |  | The version number of the scaling plan. Currently, the only valid value is `1`. |

Response (`DeleteScalingPlanResponse`):

(no members)

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`ObjectNotFoundException`](shapes-1.md#objectnotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeScalingPlanResources`

- Describes the scalable resources in the specified scaling plan.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleScalingPlannerFrontendService.DescribeScalingPlanResources`
- CLI: `aws autoscaling-plans describe-scaling-plan-resources`
- boto3: `describe_scaling_plan_resources` (client `autoscaling-plans`)
- IAM actions: `autoscaling-plans:DescribeScalingPlanResources`

Request (`DescribeScalingPlanResourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalingPlanName` | string | yes | length 1..128; pattern `^[\p{Print}&&[^\|:/]]+$` | The name of the scaling plan. |
| `ScalingPlanVersion` | long | yes |  | The version number of the scaling plan. Currently, the only valid value is `1`. |
| `MaxResults` | integer | no |  | The maximum number of scalable resources to return. The value must be between 1 and 50. The default value is 50. |
| `NextToken` | string | no |  | The token for the next set of results. |

Response (`DescribeScalingPlanResourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScalingPlanResources` | list<[ScalingPlanResource](shapes-1.md#scalingplanresource)> |  | Information about the scalable resources. |
| `NextToken` | string |  | The token required to get the next set of results. This value is `null` if there are no more results to return. |

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeScalingPlans`

- Describes one or more of your scaling plans.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleScalingPlannerFrontendService.DescribeScalingPlans`
- CLI: `aws autoscaling-plans describe-scaling-plans`
- boto3: `describe_scaling_plans` (client `autoscaling-plans`)
- IAM actions: `autoscaling-plans:DescribeScalingPlans`

Request (`DescribeScalingPlansRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalingPlanNames` | list<string> | no |  | The names of the scaling plans (up to 10). If you specify application sources, you cannot specify scaling plan names. |
| `ScalingPlanVersion` | long | no |  | The version number of the scaling plan. Currently, the only valid value is `1`.<br>Note:<br>If you specify a scaling plan version, you must also specify a scaling plan name. |
| `ApplicationSources` | list<[ApplicationSource](shapes-1.md#applicationsource)> | no |  | The sources for the applications (up to 10). If you specify scaling plan names, you cannot specify application sources. |
| `MaxResults` | integer | no |  | The maximum number of scalable resources to return. This value can be between 1 and 50. The default value is 50. |
| `NextToken` | string | no |  | The token for the next set of results. |

Response (`DescribeScalingPlansResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScalingPlans` | list<[ScalingPlan](shapes-1.md#scalingplan)> |  | Information about the scaling plans. |
| `NextToken` | string |  | The token required to get the next set of results. This value is `null` if there are no more results to return. |

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetScalingPlanResourceForecastData`

- Retrieves the forecast data for a scalable resource.<br>Capacity forecasts are represented as predicted values, or data points, that are calculated using historical data points from a specified CloudWatch load metric. Data points are available for up to 56 days.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleScalingPlannerFrontendService.GetScalingPlanResourceForecastData`
- CLI: `aws autoscaling-plans get-scaling-plan-resource-forecast-data`
- boto3: `get_scaling_plan_resource_forecast_data` (client `autoscaling-plans`)
- IAM actions: `autoscaling-plans:GetScalingPlanResourceForecastData`

Request (`GetScalingPlanResourceForecastDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalingPlanName` | string | yes | length 1..128; pattern `^[\p{Print}&&[^\|:/]]+$` | The name of the scaling plan. |
| `ScalingPlanVersion` | long | yes |  | The version number of the scaling plan. Currently, the only valid value is `1`. |
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the AWS service. The only valid value is `autoscaling`. |
| `ResourceId` | string | yes | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the resource. This string consists of a prefix (`autoScalingGroup`) followed by the name of a specified Auto Scaling group (`my-asg`). Example: `autoScalingGroup/my-asg`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension for the resource. The only valid value is `autoscaling:autoScalingGroup:DesiredCapacity`. |
| `ForecastDataType` | [ForecastDataType](shapes-1.md#forecastdatatype) | yes |  | The type of forecast data to get.<br>- `LoadForecast`: The load metric forecast.<br>- `CapacityForecast`: The capacity forecast.<br>- `ScheduledActionMinCapacity`: The minimum capacity for each scheduled scaling action. This data is calculated as the larger of two values: the capacity forecast or the minimum capacity in the scaling instruction.<br>- `ScheduledActionMaxCapacity`: The maximum capacity for each scheduled scaling action. The calculation used is determined by the predictive scaling maximum capacity behavior setting in the scaling instruction. |
| `StartTime` | timestamp | yes |  | The inclusive start time of the time range for the forecast data to get. The date and time can be at most 56 days before the current date and time. |
| `EndTime` | timestamp | yes |  | The exclusive end time of the time range for the forecast data to get. The maximum time duration between the start and end time is seven days.<br>Although this parameter can accept a date and time that is more than two days in the future, the availability of forecast data has limits. AWS Auto Scaling only issues forecasts for periods of two days in advance. |

Response (`GetScalingPlanResourceForecastDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Datapoints` | list<[Datapoint](shapes-1.md#datapoint)> |  | The data points to return. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateScalingPlan`

- Updates the specified scaling plan.<br>You cannot update a scaling plan if it is in the process of being created, updated, or deleted.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleScalingPlannerFrontendService.UpdateScalingPlan`
- CLI: `aws autoscaling-plans update-scaling-plan`
- boto3: `update_scaling_plan` (client `autoscaling-plans`)
- IAM actions: `autoscaling-plans:UpdateScalingPlan`

Request (`UpdateScalingPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalingPlanName` | string | yes | length 1..128; pattern `^[\p{Print}&&[^\|:/]]+$` | The name of the scaling plan. |
| `ScalingPlanVersion` | long | yes |  | The version number of the scaling plan. The only valid value is `1`. Currently, you cannot have multiple scaling plan versions. |
| `ApplicationSource` | [ApplicationSource](shapes-1.md#applicationsource) | no |  | A CloudFormation stack or set of tags.<br>For more information, see [ApplicationSource](https://docs.aws.amazon.com/autoscaling/plans/APIReference/API_ApplicationSource.html) in the AWS Auto Scaling API Reference. |
| `ScalingInstructions` | list<[ScalingInstruction](shapes-1.md#scalinginstruction)> | no |  | The scaling instructions.<br>For more information, see [ScalingInstruction](https://docs.aws.amazon.com/autoscaling/plans/APIReference/API_ScalingInstruction.html) in the AWS Auto Scaling API Reference. |

Response (`UpdateScalingPlanResponse`):

(no members)

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`ObjectNotFoundException`](shapes-1.md#objectnotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling-plans/service/2018-01-06/auto-scaling-plans-2018-01-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/autoscaling-plans/2018-01-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/autoscaling-plans/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

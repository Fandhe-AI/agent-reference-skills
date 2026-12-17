---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-optimization-hub/service/2022-07-26/cost-optimization-hub-2022-07-26.json
---

# Cost Optimization Hub operations (cost-optimization-hub)

## Signature / Usage

Operations of `cost-optimization-hub` (sdkId `Cost Optimization Hub`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetPreferences`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CostOptimizationHubService.GetPreferences
```

## Options / Props

### `GetPreferences`

- Returns a set of preferences for an account in order to add account-specific preferences into the service. These preferences impact how the savings associated with recommendations are presented—estimated savings after discounts or estimated savings before discounts, for example.
- HTTP: `POST /` with `X-Amz-Target: CostOptimizationHubService.GetPreferences`
- CLI: `aws cost-optimization-hub get-preferences`
- boto3: `get_preferences` (client `cost-optimization-hub`)
- IAM actions: `cost-optimization-hub:GetPreferences`
- Read-only

Request (`GetPreferencesRequest`):

(no members)

Response (`GetPreferencesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `savingsEstimationMode` | [SavingsEstimationMode](shapes-1.md#savingsestimationmode) |  | Retrieves the status of the "savings estimation mode" preference. |
| `memberAccountDiscountVisibility` | [MemberAccountDiscountVisibility](shapes-1.md#memberaccountdiscountvisibility) |  | Retrieves the status of the "member account discount visibility" preference. |
| `preferredCommitment` | [PreferredCommitment](shapes-1.md#preferredcommitment) |  | Retrieves the current preferences for how Reserved Instances and Savings Plans cost-saving opportunities are prioritized in terms of payment option and term length. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRecommendation`

- Returns both the current and recommended resource configuration and the estimated cost impact for a recommendation.<br>The `recommendationId` is only valid for up to a maximum of 24 hours as recommendations are refreshed daily. To retrieve the `recommendationId`, use the `ListRecommendations` API.
- HTTP: `POST /` with `X-Amz-Target: CostOptimizationHubService.GetRecommendation`
- CLI: `aws cost-optimization-hub get-recommendation`
- boto3: `get_recommendation` (client `cost-optimization-hub`)
- IAM actions: `cost-optimization-hub:GetRecommendation`
- Read-only

Request (`GetRecommendationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendationId` | string | yes |  | The ID for the recommendation. |

Response (`GetRecommendationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommendationId` | string |  | The ID for the recommendation. |
| `resourceId` | string |  | The unique identifier for the resource. This is the same as the Amazon Resource Name (ARN), if available. |
| `resourceArn` | string |  | The Amazon Resource Name (ARN) of the resource. |
| `accountId` | string |  | The account to which the recommendation applies. |
| `currencyCode` | string |  | The currency code used for the recommendation. |
| `recommendationLookbackPeriodInDays` | integer |  | The lookback period that's used to generate the recommendation. |
| `costCalculationLookbackPeriodInDays` | integer |  | The lookback period used to calculate cost impact for a recommendation. |
| `estimatedSavingsPercentage` | double |  | The estimated savings percentage relative to the total cost over the cost calculation lookback period. |
| `estimatedSavingsOverCostCalculationLookbackPeriod` | double |  | The estimated savings amount over the lookback period used to calculate cost impact for a recommendation. |
| `currentResourceType` | [ResourceType](shapes-1.md#resourcetype) |  | The type of resource. |
| `recommendedResourceType` | [ResourceType](shapes-1.md#resourcetype) |  | The resource type of the recommendation. |
| `region` | string |  | The Amazon Web Services Region of the resource. |
| `source` | [Source](shapes-1.md#source) |  | The source of the recommendation. |
| `lastRefreshTimestamp` | timestamp |  | The time when the recommendation was last generated. |
| `estimatedMonthlySavings` | double |  | The estimated monthly savings amount for the recommendation. |
| `estimatedMonthlyCost` | double |  | The estimated monthly cost of the current resource. For Reserved Instances and Savings Plans, it refers to the cost for eligible usage. |
| `implementationEffort` | [ImplementationEffort](shapes-1.md#implementationeffort) |  | The effort required to implement the recommendation. |
| `restartNeeded` | boolean |  | Whether or not implementing the recommendation requires a restart. |
| `actionType` | [ActionType](shapes-1.md#actiontype) |  | The type of action you can take by adopting the recommendation. |
| `rollbackPossible` | boolean |  | Whether or not implementing the recommendation can be rolled back. |
| `currentResourceDetails` | [ResourceDetails](shapes-1.md#resourcedetails) |  | The details for the resource. |
| `recommendedResourceDetails` | [ResourceDetails](shapes-1.md#resourcedetails) |  | The details about the recommended resource. |
| `tags` | list<[Tag](shapes-1.md#tag)> | length 1..100 | A list of tags associated with the resource for which the recommendation exists. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEfficiencyMetrics`

- Returns cost efficiency metrics aggregated over time and optionally grouped by a specified dimension. The metrics provide insights into your cost optimization progress by tracking estimated savings, spending, and measures how effectively you're optimizing your Cloud resources.<br>The operation supports both daily and monthly time granularities and allows grouping results by account ID, Amazon Web Services Region. Results are returned as time-series data, enabling you to analyze trends in your cost optimization performance over the specified time period.
- HTTP: `POST /` with `X-Amz-Target: CostOptimizationHubService.ListEfficiencyMetrics`
- CLI: `aws cost-optimization-hub list-efficiency-metrics`
- boto3: `list_efficiency_metrics` (client `cost-optimization-hub`)
- IAM actions: `cost-optimization-hub:ListEfficiencyMetrics`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `efficiencyMetricsByGroup`
- Read-only

Request (`ListEfficiencyMetricsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupBy` | string | no |  | The dimension by which to group the cost efficiency metrics. Valid values include account ID, Amazon Web Services Region. When no grouping is specified, metrics are aggregated across all resources in the specified time period. |
| `granularity` | [GranularityType](shapes-1.md#granularitytype) | yes |  | The time granularity for the cost efficiency metrics. Specify `Daily` for metrics aggregated by day, or `Monthly` for metrics aggregated by month. |
| `timePeriod` | [TimePeriod](shapes-1.md#timeperiod) | yes |  | The time period for which to retrieve the cost efficiency metrics. The start date is inclusive and the end date is exclusive. Dates can be specified in either YYYY-MM-DD format or YYYY-MM format depending on the desired granularity. |
| `maxResults` | integer | no | range 0..1000; range 0..100 | The maximum number of groups to return in the response. Valid values range from 0 to 1000. Use in conjunction with `nextToken` to paginate through results when the total number of groups exceeds this limit. |
| `orderBy` | [OrderBy](shapes-1.md#orderby) | no |  | The ordering specification for the results. Defines which dimension to sort by and whether to sort in ascending or descending order. |
| `nextToken` | string | no |  | The token to retrieve the next page of results. This value is returned in the response when the number of groups exceeds the specified `maxResults` value. |

Response (`ListEfficiencyMetricsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `efficiencyMetricsByGroup` | list<[EfficiencyMetricsByGroup](shapes-1.md#efficiencymetricsbygroup)> |  | A list of cost efficiency metrics grouped by the specified dimension. Each group contains time-series data points with cost efficiency, potential savings, and optimzable spend for the specified time period. |
| `nextToken` | string |  | The token to retrieve the next page of results. When this value is present in the response, additional groups are available. Pass this token in the `nextToken` parameter of a subsequent request to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEnrollmentStatuses`

- Retrieves the enrollment status for an account. It can also return the list of accounts that are enrolled under the organization.
- HTTP: `POST /` with `X-Amz-Target: CostOptimizationHubService.ListEnrollmentStatuses`
- CLI: `aws cost-optimization-hub list-enrollment-statuses`
- boto3: `list_enrollment_statuses` (client `cost-optimization-hub`)
- IAM actions: `cost-optimization-hub:ListEnrollmentStatuses`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListEnrollmentStatusesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeOrganizationInfo` | primitiveboolean | no | model default `false` | Indicates whether to return the enrollment status for the organization. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The account ID of a member account in the organization. |
| `nextToken` | string | no |  | The token to retrieve the next set of results. |
| `maxResults` | integer | no | range 0..100 | The maximum number of objects that are returned for the request. |

Response (`ListEnrollmentStatusesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[AccountEnrollmentStatus](shapes-1.md#accountenrollmentstatus)> |  | The enrollment status of a specific account ID, including creation and last updated timestamps. |
| `includeMemberAccounts` | boolean |  | The enrollment status of all member accounts in the organization if the account is the management account or delegated administrator. |
| `nextToken` | string |  | The token to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecommendationSummaries`

- Returns a concise representation of savings estimates for resources. Also returns de-duped savings across different types of recommendations.<br>Note:<br>The following filters are not supported for this API: `recommendationIds`, `resourceArns`, and `resourceIds`.
- HTTP: `POST /` with `X-Amz-Target: CostOptimizationHubService.ListRecommendationSummaries`
- CLI: `aws cost-optimization-hub list-recommendation-summaries`
- boto3: `list_recommendation_summaries` (client `cost-optimization-hub`)
- IAM actions: `cost-optimization-hub:ListRecommendationSummaries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListRecommendationSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [Filter](shapes-1.md#filter) | no |  |  |
| `groupBy` | string | yes |  | The grouping of recommendations by a dimension. |
| `maxResults` | integer | no | range 0..1000; range 0..100 | The maximum number of recommendations to be returned for the request. |
| `metrics` | list<[SummaryMetrics](shapes-1.md#summarymetrics)> | no | length 1..100 | Additional metrics to be returned for the request. The only valid value is `savingsPercentage`. |
| `nextToken` | string | no |  | The token to retrieve the next set of results. |

Response (`ListRecommendationSummariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `estimatedTotalDedupedSavings` | double |  | The total overall savings for the aggregated view. |
| `items` | list<[RecommendationSummary](shapes-1.md#recommendationsummary)> |  | A list of all savings recommendations. |
| `groupBy` | string |  | The dimension used to group the recommendations by. |
| `currencyCode` | string |  | The currency code used for the recommendation. |
| `metrics` | [SummaryMetricsResult](shapes-1.md#summarymetricsresult) |  | The results or descriptions for the additional metrics, based on whether the metrics were or were not requested. |
| `nextToken` | string |  | The token to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecommendations`

- Returns a list of recommendations.
- HTTP: `POST /` with `X-Amz-Target: CostOptimizationHubService.ListRecommendations`
- CLI: `aws cost-optimization-hub list-recommendations`
- boto3: `list_recommendations` (client `cost-optimization-hub`)
- IAM actions: `cost-optimization-hub:ListRecommendations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [Filter](shapes-1.md#filter) | no |  | The constraints that you want all returned recommendations to match. |
| `orderBy` | [OrderBy](shapes-1.md#orderby) | no |  | The ordering of recommendations by a dimension. |
| `includeAllRecommendations` | primitiveboolean | no | model default `false` | List of all recommendations for a resource, or a single recommendation if de-duped by `resourceId`. |
| `maxResults` | integer | no | range 0..1000; range 0..100 | The maximum number of recommendations that are returned for the request. |
| `nextToken` | string | no |  | The token to retrieve the next set of results. |

Response (`ListRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[Recommendation](shapes-1.md#recommendation)> |  | List of all savings recommendations. |
| `nextToken` | string |  | The token to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEnrollmentStatus`

- Updates the enrollment (opt in and opt out) status of an account to the Cost Optimization Hub service.<br>If the account is a management account of an organization, this action can also be used to enroll member accounts of the organization.<br>You must have the appropriate permissions to opt in to Cost Optimization Hub and to view its recommendations. When you opt in, Cost Optimization Hub automatically creates a service-linked role in your account to access its data.
- HTTP: `POST /` with `X-Amz-Target: CostOptimizationHubService.UpdateEnrollmentStatus`
- CLI: `aws cost-optimization-hub update-enrollment-status`
- boto3: `update_enrollment_status` (client `cost-optimization-hub`)
- IAM actions: `cost-optimization-hub:UpdateEnrollmentStatus`

Request (`UpdateEnrollmentStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [EnrollmentStatus](shapes-1.md#enrollmentstatus) | yes |  | Sets the account status. |
| `includeMemberAccounts` | boolean | no |  | Indicates whether to enroll member accounts of the organization if the account is the management account or delegated administrator. |

Response (`UpdateEnrollmentStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | string |  | The enrollment status of the account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePreferences`

- Updates a set of preferences for an account in order to add account-specific preferences into the service. These preferences impact how the savings associated with recommendations are presented.
- HTTP: `POST /` with `X-Amz-Target: CostOptimizationHubService.UpdatePreferences`
- CLI: `aws cost-optimization-hub update-preferences`
- boto3: `update_preferences` (client `cost-optimization-hub`)
- IAM actions: `cost-optimization-hub:UpdatePreferences`

Request (`UpdatePreferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsEstimationMode` | [SavingsEstimationMode](shapes-1.md#savingsestimationmode) | no |  | Sets the "savings estimation mode" preference. |
| `memberAccountDiscountVisibility` | [MemberAccountDiscountVisibility](shapes-1.md#memberaccountdiscountvisibility) | no |  | Sets the "member account discount visibility" preference. |
| `preferredCommitment` | [PreferredCommitment](shapes-1.md#preferredcommitment) | no |  | Sets the preferences for how Reserved Instances and Savings Plans cost-saving opportunities are prioritized in terms of payment option and term length. |

Response (`UpdatePreferencesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `savingsEstimationMode` | [SavingsEstimationMode](shapes-1.md#savingsestimationmode) |  | Shows the status of the "savings estimation mode" preference. |
| `memberAccountDiscountVisibility` | [MemberAccountDiscountVisibility](shapes-1.md#memberaccountdiscountvisibility) |  | Shows the status of the "member account discount visibility" preference. |
| `preferredCommitment` | [PreferredCommitment](shapes-1.md#preferredcommitment) |  | Shows the updated preferences for how Reserved Instances and Savings Plans cost-saving opportunities are prioritized in terms of payment option and term length. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-optimization-hub/service/2022-07-26/cost-optimization-hub-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cost-optimization-hub.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cost-optimization-hub/2022-07-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cost-optimization-hub/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

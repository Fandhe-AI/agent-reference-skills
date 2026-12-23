---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cost-explorer/service/2017-10-25/cost-explorer-2017-10-25.json
---

# AWS Cost Explorer Service operations (cost-explorer)

## Signature / Usage

Operations of `cost-explorer` (sdkId `Cost Explorer`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateAnomalyMonitor`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSInsightsIndexService.CreateAnomalyMonitor
```

## Options / Props

### `CreateAnomalyMonitor`

- Creates a new cost anomaly detection monitor with the requested type and monitor specification.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.CreateAnomalyMonitor`
- CLI: `aws ce create-anomaly-monitor`
- boto3: `create_anomaly_monitor` (client `ce`)
- IAM actions: `ce:CreateAnomalyMonitor`, `ce:TagResource`

Request (`CreateAnomalyMonitorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnomalyMonitor` | [AnomalyMonitor](shapes-2.md#anomalymonitor) | yes |  | The cost anomaly detection monitor object that you want to create. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..200 | An optional list of tags to associate with the specified [`AnomalyMonitor`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AnomalyMonitor.html). You can use resource tags to control access to your `monitor` using IAM policies.<br>Each tag consists of a key and a value, and each key must be unique for the resource. The following restrictions apply to resource tags:<br>- Although the maximum number of array members is 200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for Amazon Web Services use<br>- The maximum length of a key is 128 characters<br>- The maximum length of a value is 256 characters<br>- Keys and values can only contain alphanumeric characters, spaces, and any of the following: `_.:/=+@-`<br>- Keys and values are case sensitive<br>- Keys and values are trimmed for any leading or trailing whitespaces<br>- Don’t use `aws:` as a prefix for your keys. This prefix is reserved for Amazon Web Services use |

Response (`CreateAnomalyMonitorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitorArn` | string | length 0..1024; pattern `^[\S\s]*$` | The unique identifier of your newly created cost anomaly detection monitor. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateAnomalySubscription`

- Adds an alert subscription to a cost anomaly detection monitor. You can use each subscription to define subscribers with email or SNS notifications. Email subscribers can set an absolute or percentage threshold and a time frequency for receiving notifications.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.CreateAnomalySubscription`
- CLI: `aws ce create-anomaly-subscription`
- boto3: `create_anomaly_subscription` (client `ce`)
- IAM actions: `ce:CreateAnomalySubscription`, `ce:TagResource`

Request (`CreateAnomalySubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnomalySubscription` | [AnomalySubscription](shapes-2.md#anomalysubscription) | yes |  | The cost anomaly subscription object that you want to create. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..200 | An optional list of tags to associate with the specified [`AnomalySubscription`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AnomalySubscription.html). You can use resource tags to control access to your `subscription` using IAM policies.<br>Each tag consists of a key and a value, and each key must be unique for the resource. The following restrictions apply to resource tags:<br>- Although the maximum number of array members is 200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for Amazon Web Services use<br>- The maximum length of a key is 128 characters<br>- The maximum length of a value is 256 characters<br>- Keys and values can only contain alphanumeric characters, spaces, and any of the following: `_.:/=+@-`<br>- Keys and values are case sensitive<br>- Keys and values are trimmed for any leading or trailing whitespaces<br>- Don’t use `aws:` as a prefix for your keys. This prefix is reserved for Amazon Web Services use |

Response (`CreateAnomalySubscriptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubscriptionArn` | string | length 0..1024; pattern `^[\S\s]*$` | The unique identifier of your newly created cost anomaly subscription. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnknownMonitorException`](shapes-2.md#unknownmonitorexception)

### `CreateCostCategoryDefinition`

- Creates a new cost category with the requested name and rules.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.CreateCostCategoryDefinition`
- CLI: `aws ce create-cost-category-definition`
- boto3: `create_cost_category_definition` (client `ce`)
- IAM actions: `ce:CreateCostCategoryDefinition`, `ce:TagResource`

Request (`CreateCostCategoryDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` |  |
| `EffectiveStart` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The cost category's effective start date. It can only be a billing start date (first day of the month). If the date isn't provided, it's the first day of the current month. Dates can't be before the previous twelve months, or in the future. |
| `RuleVersion` | [CostCategoryRuleVersion](shapes-1.md#costcategoryruleversion) | yes |  |  |
| `Rules` | list<[CostCategoryRule](shapes-2.md#costcategoryrule)> | yes | length 1..500 | The cost category rules used to categorize costs. For more information, see [CostCategoryRule](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategoryRule.html). |
| `DefaultValue` | string | no | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` |  |
| `SplitChargeRules` | list<[CostCategorySplitChargeRule](shapes-1.md#costcategorysplitchargerule)> | no | length 1..10 | The split charge rules used to allocate your charges between your cost category values. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..200 | An optional list of tags to associate with the specified [`CostCategory`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategory.html). You can use resource tags to control access to your `cost category` using IAM policies.<br>Each tag consists of a key and a value, and each key must be unique for the resource. The following restrictions apply to resource tags:<br>- Although the maximum number of array members is 200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for Amazon Web Services use<br>- The maximum length of a key is 128 characters<br>- The maximum length of a value is 256 characters<br>- Keys and values can only contain alphanumeric characters, spaces, and any of the following: `_.:/=+@-`<br>- Keys and values are case sensitive<br>- Keys and values are trimmed for any leading or trailing whitespaces<br>- Don’t use `aws:` as a prefix for your keys. This prefix is reserved for Amazon Web Services use |

Response (`CreateCostCategoryDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CostCategoryArn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for your newly created cost category. |
| `EffectiveStart` | string | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The cost category's effective start date. It can only be a billing start date (first day of the month). |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception)

### `DeleteAnomalyMonitor`

- Deletes a cost anomaly monitor.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.DeleteAnomalyMonitor`
- CLI: `aws ce delete-anomaly-monitor`
- boto3: `delete_anomaly_monitor` (client `ce`)
- IAM actions: `ce:DeleteAnomalyMonitor`

Request (`DeleteAnomalyMonitorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorArn` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The unique identifier of the cost anomaly monitor that you want to delete. |

Response (`DeleteAnomalyMonitorResponse`):

(no members)

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnknownMonitorException`](shapes-2.md#unknownmonitorexception)

### `DeleteAnomalySubscription`

- Deletes a cost anomaly subscription.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.DeleteAnomalySubscription`
- CLI: `aws ce delete-anomaly-subscription`
- boto3: `delete_anomaly_subscription` (client `ce`)
- IAM actions: `ce:DeleteAnomalySubscription`

Request (`DeleteAnomalySubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionArn` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The unique identifier of the cost anomaly subscription that you want to delete. |

Response (`DeleteAnomalySubscriptionResponse`):

(no members)

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnknownSubscriptionException`](shapes-2.md#unknownsubscriptionexception)

### `DeleteCostCategoryDefinition`

- Deletes a cost category. Expenses from this month going forward will no longer be categorized with this cost category.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.DeleteCostCategoryDefinition`
- CLI: `aws ce delete-cost-category-definition`
- boto3: `delete_cost_category_definition` (client `ce`)
- IAM actions: `ce:DeleteCostCategoryDefinition`

Request (`DeleteCostCategoryDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CostCategoryArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for your cost category. |

Response (`DeleteCostCategoryDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CostCategoryArn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for your cost category. |
| `EffectiveEnd` | string | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The effective end date of the cost category after you delete it. The deleted cost category doesn't categorize costs after this date. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeCostCategoryDefinition`

- Returns the name, Amazon Resource Name (ARN), rules, definition, and effective dates of a cost category that's defined in the account.<br>You have the option to use `EffectiveOn` to return a cost category that's active on a specific date. If there's no `EffectiveOn` specified, you see a Cost Category that's effective on the current date. If cost category is still effective, `EffectiveEnd` is omitted in the response.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.DescribeCostCategoryDefinition`
- CLI: `aws ce describe-cost-category-definition`
- boto3: `describe_cost_category_definition` (client `ce`)
- IAM actions: `ce:DescribeCostCategoryDefinition`

Request (`DescribeCostCategoryDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CostCategoryArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for your cost category. |
| `EffectiveOn` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The date when the cost category was effective. |

Response (`DescribeCostCategoryDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CostCategory` | [CostCategory](shapes-2.md#costcategory) |  |  |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetAnomalies`

- Retrieves all of the cost anomalies detected on your account during the time period that's specified by the `DateInterval` object. Anomalies are available for up to 90 days.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetAnomalies`
- CLI: `aws ce get-anomalies`
- boto3: `get_anomalies` (client `ce`)
- IAM actions: `ce:GetAnomalies`
- Paginated: inputToken `NextPageToken`, outputToken `NextPageToken`, items `Anomalies`, pageSize `MaxResults`

Request (`GetAnomaliesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorArn` | string | no | length 0..1024; pattern `^[\S\s]*$` | Retrieves all of the cost anomalies detected for a specific cost anomaly monitor Amazon Resource Name (ARN). |
| `DateInterval` | [AnomalyDateInterval](shapes-1.md#anomalydateinterval) | yes |  | Assigns the start and end dates for retrieving cost anomalies. The returned anomaly object will have an `AnomalyEndDate` in the specified time range. |
| `Feedback` | [AnomalyFeedbackType](shapes-1.md#anomalyfeedbacktype) | no |  | Filters anomaly results by the feedback field on the anomaly object. |
| `TotalImpact` | [TotalImpactFilter](shapes-2.md#totalimpactfilter) | no |  | Filters anomaly results by the total impact field on the anomaly object. For example, you can filter anomalies `GREATER_THAN 200.00` to retrieve anomalies, with an estimated dollar impact greater than 200. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `MaxResults` | integer | no |  | The number of entries a paginated response contains. |

Response (`GetAnomaliesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Anomalies` | list<[Anomaly](shapes-1.md#anomaly)> |  | A list of cost anomalies. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetAnomalyMonitors`

- Retrieves the cost anomaly monitor definitions for your account. You can filter using a list of cost anomaly monitor Amazon Resource Names (ARNs).
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetAnomalyMonitors`
- CLI: `aws ce get-anomaly-monitors`
- boto3: `get_anomaly_monitors` (client `ce`)
- IAM actions: `ce:GetAnomalyMonitors`
- Paginated: inputToken `NextPageToken`, outputToken `NextPageToken`, items `AnomalyMonitors`, pageSize `MaxResults`

Request (`GetAnomalyMonitorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorArnList` | list<string> | no |  | A list of cost anomaly monitor ARNs. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `MaxResults` | integer | no |  | The number of entries that a paginated response contains. |

Response (`GetAnomalyMonitorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnomalyMonitors` | list<[AnomalyMonitor](shapes-2.md#anomalymonitor)> |  | A list of cost anomaly monitors that includes the detailed metadata for each monitor. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnknownMonitorException`](shapes-2.md#unknownmonitorexception)

### `GetAnomalySubscriptions`

- Retrieves the cost anomaly subscription objects for your account. You can filter using a list of cost anomaly monitor Amazon Resource Names (ARNs).
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetAnomalySubscriptions`
- CLI: `aws ce get-anomaly-subscriptions`
- boto3: `get_anomaly_subscriptions` (client `ce`)
- IAM actions: `ce:GetAnomalySubscriptions`
- Paginated: inputToken `NextPageToken`, outputToken `NextPageToken`, items `AnomalySubscriptions`, pageSize `MaxResults`

Request (`GetAnomalySubscriptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionArnList` | list<string> | no |  | A list of cost anomaly subscription ARNs. |
| `MonitorArn` | string | no | length 0..1024; pattern `^[\S\s]*$` | Cost anomaly monitor ARNs. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `MaxResults` | integer | no |  | The number of entries a paginated response contains. |

Response (`GetAnomalySubscriptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnomalySubscriptions` | list<[AnomalySubscription](shapes-2.md#anomalysubscription)> |  | A list of cost anomaly subscriptions that includes the detailed metadata for each one. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnknownSubscriptionException`](shapes-2.md#unknownsubscriptionexception)

### `GetApproximateUsageRecords`

- Retrieves estimated usage records for hourly granularity or resource-level data at daily granularity.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetApproximateUsageRecords`
- CLI: `aws ce get-approximate-usage-records`
- boto3: `get_approximate_usage_records` (client `ce`)
- IAM actions: `ce:GetApproximateUsageRecords`

Request (`GetApproximateUsageRecordsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Granularity` | [Granularity](shapes-1.md#granularity) | yes |  | How granular you want the data to be. You can enable data at hourly or daily granularity. |
| `Services` | list<string> | no |  | The service metadata for the service or services you want to query. If not specified, all elements are returned. |
| `ApproximationDimension` | [ApproximationDimension](shapes-1.md#approximationdimension) | yes |  | The service to evaluate for the usage records. You can choose resource-level data at daily granularity, or hourly granularity with or without resource-level data. |

Response (`GetApproximateUsageRecordsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Services` | map<string, long> |  | The service metadata for the service or services in the response. |
| `TotalRecords` | long | range 0..; model default `0` | The total number of usage records for all services in the services list. |
| `LookbackPeriod` | [DateInterval](shapes-1.md#dateinterval) |  | The lookback period that's used for the estimation. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetCommitmentPurchaseAnalysis`

- Retrieves a commitment purchase analysis result based on the `AnalysisId`.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetCommitmentPurchaseAnalysis`
- CLI: `aws ce get-commitment-purchase-analysis`
- boto3: `get_commitment_purchase_analysis` (client `ce`)
- IAM actions: `ce:GetCommitmentPurchaseAnalysis`

Request (`GetCommitmentPurchaseAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnalysisId` | string | yes | length 36..36; pattern `^[\S\s]{8}-[\S\s]{4}-[\S\s]{4}-[\S\s]{4}-[\S\s]{12}$` | The analysis ID that's associated with the commitment purchase analysis. |

Response (`GetCommitmentPurchaseAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EstimatedCompletionTime` | string | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The estimated time for when the analysis will complete. |
| `AnalysisCompletionTime` | string | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The completion time of the analysis. |
| `AnalysisStartedTime` | string | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The start time of the analysis. |
| `AnalysisId` | string | length 36..36; pattern `^[\S\s]{8}-[\S\s]{4}-[\S\s]{4}-[\S\s]{4}-[\S\s]{12}$` | The analysis ID that's associated with the commitment purchase analysis. |
| `AnalysisStatus` | [AnalysisStatus](shapes-1.md#analysisstatus) |  | The status of the analysis. |
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) |  | The error code used for the analysis. |
| `AnalysisDetails` | [AnalysisDetails](shapes-1.md#analysisdetails) |  | Details about the analysis. |
| `CommitmentPurchaseAnalysisConfiguration` | [CommitmentPurchaseAnalysisConfiguration](shapes-2.md#commitmentpurchaseanalysisconfiguration) |  | The configuration for the commitment purchase analysis. |

Errors: [`AnalysisNotFoundException`](shapes-1.md#analysisnotfoundexception), [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetCostAndUsage`

- Retrieves cost and usage metrics for your account. You can specify which cost and usage-related metric that you want the request to return. For example, you can specify `BlendedCosts` or `UsageQuantity`. You can also filter and group your data by various dimensions, such as `SERVICE` or `AZ`, in a specific time range. For a complete list of valid dimensions, see the [GetDimensionValues](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_GetDimensionValues.html) operation. Management account in an organization in Organizations have access to all member accounts.<br>For information about filter limitations, see [Quotas and restrictions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-limits.html) in the Billing and Cost Management User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetCostAndUsage`
- CLI: `aws ce get-cost-and-usage`
- boto3: `get_cost_and_usage` (client `ce`)
- IAM actions: `ce:GetCostAndUsage`, `aws-portal:ViewBilling`

Request (`GetCostAndUsageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | Sets the start date and end date for retrieving Amazon Web Services costs. The start date is inclusive, but the end date is exclusive. For example, if `start` is `2017-01-01` and `end` is `2017-05-01`, then the cost and usage data is retrieved from `2017-01-01` up to and including `2017-04-30` but not including `2017-05-01`. |
| `Granularity` | [Granularity](shapes-1.md#granularity) | yes |  | Sets the Amazon Web Services cost granularity to `MONTHLY` or `DAILY`, or `HOURLY`. If `Granularity` isn't set, the response object doesn't include the `Granularity`, either `MONTHLY` or `DAILY`, or `HOURLY`. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  | Filters Amazon Web Services costs by different dimensions. For example, you can specify `SERVICE` and `LINKED_ACCOUNT` and get the costs that are associated with that account's usage of that service. You can nest `Expression` objects to define any combination of dimension filters. For more information, see [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html).<br>Valid values for `MatchOptions` for `Dimensions` are `EQUALS` and `CASE_SENSITIVE`.<br>Valid values for `MatchOptions` for `CostCategories`, `Tags`, and `ProductAttributes` are `EQUALS`, `ABSENT`, and `CASE_SENSITIVE`. Default values are `EQUALS` and `CASE_SENSITIVE`.<br>You can filter by product attributes with or without grouping by them. If you filter or group by product attributes, the results include only the costs of supported services, and a `SERVICE` filter is optional. For more information, see [ProductAttributeValues](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ProductAttributeValues.html).<br>If you include a `SERVICE` filter, it must apply to the whole request: combine it with other filters by using `And`, and include it in every branch of an `Or`. A `SERVICE` filter inside `Not` doesn't meet this requirement, and the request fails with a `ValidationException`. |
| `Metrics` | list<string> | yes |  | Which metrics are returned in the query. For more information about blended and unblended rates, see [Why does the "blended" annotation appear on some line items in my bill?](http://aws.amazon.com/premiumsupport/knowledge-center/blended-rates-intro/).<br>Valid values are `AmortizedCost`, `BlendedCost`, `NetAmortizedCost`, `NetUnblendedCost`, `NormalizedUsageAmount`, `UnblendedCost`, `UsageQuantity`, `BilledCost`, `ContractedCost`, `ListCost`, `PublicEquivalentBilledCost`, `PublicOnDemandCost`, and `EstimatedContractedCost`.<br>`BilledCost`, `ContractedCost`, `ListCost`, `PublicEquivalentBilledCost`, and `PublicOnDemandCost` are cost analytics metrics. They use the same definitions as the cost analytics columns in Cost and Usage Report (CUR) 2.0.<br>`EstimatedContractedCost` is supported only in requests that filter on an artificial intelligence (AI) usage type group with the `USAGE_TYPE_GROUP` dimension, such as `Bedrock: Inference Model (Token)`. These requests can use only the `PublicOnDemandCost`, `EstimatedContractedCost`, and `UsageQuantity` metrics.<br>Note:<br>If you return the `UsageQuantity` metric, the service aggregates all usage numbers without taking into account the units. For example, if you aggregate `usageQuantity` across all of Amazon EC2, the results aren't meaningful because Amazon EC2 compute hours and data transfer are measured in different units (for example, hours and GB). To get more meaningful `UsageQuantity` metrics, filter by `UsageType` or `UsageTypeGroups`.<br>`Metrics` is required for `GetCostAndUsage` requests. |
| `GroupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no |  | You can group Amazon Web Services costs using up to two different groups, either dimensions, tag keys, cost categories, product attributes, or any two group by types.<br>Valid values for the `DIMENSION` type are `AZ`, `INSTANCE_TYPE`, `LEGAL_ENTITY_NAME`, `INVOICING_ENTITY`, `LINKED_ACCOUNT`, `OPERATION`, `PLATFORM`, `PURCHASE_TYPE`, `SERVICE`, `TENANCY`, `RECORD_TYPE`, and `USAGE_TYPE`.<br>In requests that filter on an AI usage type group, the `DIMENSION` type also accepts the following values:<br>- IAM_PRINCIPAL – The IAM principal that made your AI requests.<br>- IDENTITY_CENTER_GROUP – The IAM Identity Center group ID on your AI usage.<br>- IDENTITY_CENTER_USER – The IAM Identity Center user ID on your AI usage.<br>These requests support only one group. For more information about these values, see `Context` in [GetDimensionValues](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_GetDimensionValues.html).<br>When you group by the `TAG` type and include a valid tag key, you get all tag values, including empty strings.<br>To group by the `PRODUCT_ATTRIBUTE` type, set `Key` to a product attribute key, such as `model`. For the keys of each supported service, see [ProductAttributeValues](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ProductAttributeValues.html). The results include only the costs of supported services, and if you have no such costs, the response contains no groups.<br>In the response, each group key has the format `key$value`, for example, `model$Claude Sonnet 5`. Costs that have no value for the key are in the group `key$`, for example, `model$`. Remove the `key$` prefix before you use a value in a `ProductAttributes` filter. Keys are case-sensitive: if you group by a key that doesn't exist, such as `Model`, all of your costs of supported services are in the group `Model$`. |
| `BillingViewArn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[-a-zA-Z0-9/:_+=.-@]{1,43}$` | The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Response (`GetCostAndUsageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token for the next set of retrievable results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `GroupDefinitions` | list<[GroupDefinition](shapes-1.md#groupdefinition)> |  | The groups that are specified by the `Filter` or `GroupBy` parameters in the request. |
| `ResultsByTime` | list<[ResultByTime](shapes-1.md#resultbytime)> |  | The time period that's covered by the results in the response. |
| `DimensionValueAttributes` | list<[DimensionValuesWithAttributes](shapes-1.md#dimensionvalueswithattributes)> |  | The attributes that apply to a specific dimension value. For example, if the value is a linked account, the attribute is that account name. |

Errors: [`BillExpirationException`](shapes-1.md#billexpirationexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RequestChangedException`](shapes-1.md#requestchangedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCostAndUsageComparisons`

- Retrieves cost and usage comparisons for your account between two periods within the last 13 months. If you have enabled multi-year data at monthly granularity, you can go back up to 38 months.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetCostAndUsageComparisons`
- CLI: `aws ce get-cost-and-usage-comparisons`
- boto3: `get_cost_and_usage_comparisons` (client `ce`)
- IAM actions: `ce:GetCostAndUsageComparisons`
- Paginated: inputToken `NextPageToken`, outputToken `NextPageToken`, items `CostAndUsageComparisons`, pageSize `MaxResults`

Request (`GetCostAndUsageComparisonsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BillingViewArn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[-a-zA-Z0-9/:_+=.-@]{1,43}$` | The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API. |
| `BaselineTimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The reference time period for comparison. This time period serves as the baseline against which other cost and usage data will be compared. The interval must start and end on the first day of a month, with a duration of exactly one month. |
| `ComparisonTimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The comparison time period for analysis. This time period's cost and usage data will be compared against the baseline time period. The interval must start and end on the first day of a month, with a duration of exactly one month. |
| `MetricForComparison` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The cost and usage metric to compare. Valid values are `AmortizedCost`, `BlendedCost`, `NetAmortizedCost`, `NetUnblendedCost`, `NormalizedUsageAmount`, `UnblendedCost`, and `UsageQuantity`. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  |  |
| `GroupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no |  | You can group results using the attributes `DIMENSION`, `TAG`, and `COST_CATEGORY`. |
| `MaxResults` | integer | no | range 1..2000 | The maximum number of results that are returned for the request. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of paginated results. |

Response (`GetCostAndUsageComparisonsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CostAndUsageComparisons` | list<[CostAndUsageComparison](shapes-2.md#costandusagecomparison)> |  | An array of comparison results showing cost and usage metrics between `BaselineTimePeriod` and `ComparisonTimePeriod`. |
| `TotalCostAndUsage` | map<string, [ComparisonMetricValue](shapes-1.md#comparisonmetricvalue)> |  | A summary of the total cost and usage, comparing amounts between `BaselineTimePeriod` and `ComparisonTimePeriod` and their differences. This total represents the aggregate total across all paginated results, if the response spans multiple pages. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of paginated results. |

Errors: [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCostAndUsageWithResources`

- Retrieves cost and usage metrics with resources for your account. You can specify which cost and usage-related metric, such as `BlendedCosts` or `UsageQuantity`, that you want the request to return. You can also filter and group your data by various dimensions, such as `SERVICE` or `AZ`, in a specific time range. For a complete list of valid dimensions, see the [GetDimensionValues](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_GetDimensionValues.html) operation. Management account in an organization in Organizations have access to all member accounts.<br>Hourly granularity is only available for EC2-Instances (Elastic Compute Cloud) resource-level data. All other resource-level data is available at daily granularity.<br>Note:<br>This is an opt-in only feature. You can enable this feature from the Cost Explorer Settings page. For information about how to access the Settings page, see [Controlling Access for Cost Explorer](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/ce-access.html) in the Billing and Cost Management User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetCostAndUsageWithResources`
- CLI: `aws ce get-cost-and-usage-with-resources`
- boto3: `get_cost_and_usage_with_resources` (client `ce`)
- IAM actions: `ce:GetCostAndUsageWithResources`, `aws-portal:ViewBilling`

Request (`GetCostAndUsageWithResourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | Sets the start and end dates for retrieving Amazon Web Services costs. The range must be within the last 14 days (the start date cannot be earlier than 14 days ago). The start date is inclusive, but the end date is exclusive. For example, if `start` is `2017-01-01` and `end` is `2017-05-01`, then the cost and usage data is retrieved from `2017-01-01` up to and including `2017-04-30` but not including `2017-05-01`. |
| `Granularity` | [Granularity](shapes-1.md#granularity) | yes |  | Sets the Amazon Web Services cost granularity to `MONTHLY`, `DAILY`, or `HOURLY`. If `Granularity` isn't set, the response object doesn't include the `Granularity`, `MONTHLY`, `DAILY`, or `HOURLY`. |
| `Filter` | [Expression](shapes-2.md#expression) | yes |  | Filters Amazon Web Services costs by different dimensions. For example, you can specify `SERVICE` and `LINKED_ACCOUNT` and get the costs that are associated with that account's usage of that service. You can nest `Expression` objects to define any combination of dimension filters. For more information, see [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html).<br>The `GetCostAndUsageWithResources` operation requires that you either group by or filter by a `ResourceId`. Resource-level data is available for the services that you opt in to in Cost Management Console preferences.<br>Valid values for `MatchOptions` for `Dimensions` are `EQUALS` and `CASE_SENSITIVE`.<br>Valid values for `MatchOptions` for `CostCategories`, `Tags`, and `ProductAttributes` are `EQUALS`, `ABSENT`, and `CASE_SENSITIVE`. Default values are `EQUALS` and `CASE_SENSITIVE`.<br>If you filter or group by product attributes, the `SERVICE` filter rules are the same as for [GetCostAndUsage](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_GetCostAndUsage.html). |
| `Metrics` | list<string> | no |  | Which metrics are returned in the query. For more information about blended and unblended rates, see [Why does the "blended" annotation appear on some line items in my bill?](http://aws.amazon.com/premiumsupport/knowledge-center/blended-rates-intro/).<br>Valid values are `AmortizedCost`, `BlendedCost`, `NetAmortizedCost`, `NetUnblendedCost`, `NormalizedUsageAmount`, `UnblendedCost`, `UsageQuantity`, `BilledCost`, `ContractedCost`, `ListCost`, `PublicEquivalentBilledCost`, and `PublicOnDemandCost`.<br>`BilledCost`, `ContractedCost`, `ListCost`, `PublicEquivalentBilledCost`, and `PublicOnDemandCost` are cost analytics metrics. They use the same definitions as the cost analytics columns in Cost and Usage Report (CUR) 2.0.<br>Note:<br>If you return the `UsageQuantity` metric, the service aggregates all usage numbers without taking the units into account. For example, if you aggregate `usageQuantity` across all of Amazon EC2, the results aren't meaningful because Amazon EC2 compute hours and data transfer are measured in different units (for example, hour or GB). To get more meaningful `UsageQuantity` metrics, filter by `UsageType` or `UsageTypeGroups`.<br>`Metrics` is required for `GetCostAndUsageWithResources` requests. |
| `GroupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no |  | You can group Amazon Web Services costs using up to two different groups: `DIMENSION`, `TAG`, `COST_CATEGORY`, and `PRODUCT_ATTRIBUTE`.<br>`PRODUCT_ATTRIBUTE` groups work the same way as in [GetCostAndUsage](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_GetCostAndUsage.html). A `PRODUCT_ATTRIBUTE` group or a `ProductAttributes` filter doesn't meet the requirement to group by or filter by a `ResourceId`. |
| `BillingViewArn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[-a-zA-Z0-9/:_+=.-@]{1,43}$` | The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Response (`GetCostAndUsageWithResourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token for the next set of retrievable results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `GroupDefinitions` | list<[GroupDefinition](shapes-1.md#groupdefinition)> |  | The groups that are specified by the `Filter` or `GroupBy` parameters in the request. |
| `ResultsByTime` | list<[ResultByTime](shapes-1.md#resultbytime)> |  | The time period that's covered by the results in the response. |
| `DimensionValueAttributes` | list<[DimensionValuesWithAttributes](shapes-1.md#dimensionvalueswithattributes)> |  | The attributes that apply to a specific dimension value. For example, if the value is a linked account, the attribute is that account name. |

Errors: [`BillExpirationException`](shapes-1.md#billexpirationexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RequestChangedException`](shapes-1.md#requestchangedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCostCategories`

- Retrieves an array of cost category names and values incurred cost.<br>Note:<br>If some cost category names and values are not associated with any cost, they will not be returned by this API.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetCostCategories`
- CLI: `aws ce get-cost-categories`
- boto3: `get_cost_categories` (client `ce`)
- IAM actions: `ce:GetCostCategories`, `aws-portal:ViewBilling`

Request (`GetCostCategoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchString` | string | no | length 0..1024; pattern `^[\S\s]*$` | The value that you want to search the filter values for.<br>If you don't specify a `CostCategoryName`, `SearchString` is used to filter cost category names that match the `SearchString` pattern. If you specify a `CostCategoryName`, `SearchString` is used to filter cost category values that match the `SearchString` pattern. |
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  |  |
| `CostCategoryName` | string | no | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` |  |
| `Filter` | [Expression](shapes-2.md#expression) | no |  |  |
| `SortBy` | list<[SortDefinition](shapes-2.md#sortdefinition)> | no |  | The value that you sort the data by.<br>The key represents the cost and usage metrics. The following values are supported:<br>- `BlendedCost`<br>- `UnblendedCost`<br>- `AmortizedCost`<br>- `NetAmortizedCost`<br>- `NetUnblendedCost`<br>- `UsageQuantity`<br>- `NormalizedUsageAmount`<br>- `BilledCost`<br>- `ContractedCost`<br>- `ListCost`<br>- `PublicEquivalentBilledCost`<br>- `PublicOnDemandCost`<br>The supported key values for the `SortOrder` value are `ASCENDING` and `DESCENDING`.<br>When you use the `SortBy` value, the `NextPageToken` and `SearchString` key values aren't supported. |
| `BillingViewArn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[-a-zA-Z0-9/:_+=.-@]{1,43}$` | The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API. |
| `MaxResults` | integer | no | range 1.. | The maximum number of objects that are returned for this request. If `MaxResults` isn't specified with the `SortBy` value, the request returns 1000 results as the default value for this parameter.<br>You can use this field only when you specify the `SortBy` value in the request. If you specify a nonzero `MaxResults` without `SortBy`, the request fails with a `ValidationException`.<br>For `GetCostCategories`, MaxResults has an upper quota of 1000. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | If the number of objects that are still available for retrieval exceeds the quota, Amazon Web Services returns a NextPageToken value in the response. To retrieve the next batch of objects, provide the NextPageToken from the previous call in your next request. |

Response (`GetCostCategoriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | If the number of objects that are still available for retrieval exceeds the quota, Amazon Web Services returns a NextPageToken value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `CostCategoryNames` | list<string> |  | The names of the cost categories. |
| `CostCategoryValues` | list<string> |  | The cost category values.<br>If the `CostCategoryName` key isn't specified in the request, the `CostCategoryValues` fields aren't returned. |
| `ReturnSize` | integer |  | The number of objects that are returned. |
| `TotalSize` | integer |  | The total number of objects. When you specify `SortBy`, `TotalSize` equals `ReturnSize`: the number of values that Cost Explorer returns after it applies the `MaxResults` limit, not the number of values that match the request. Without `SortBy`, `TotalSize` can be greater than `ReturnSize`. |

Errors: [`BillExpirationException`](shapes-1.md#billexpirationexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RequestChangedException`](shapes-1.md#requestchangedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCostComparisonDrivers`

- Retrieves key factors driving cost changes between two time periods within the last 13 months, such as usage changes, discount changes, and commitment-based savings. If you have enabled multi-year data at monthly granularity, you can go back up to 38 months.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetCostComparisonDrivers`
- CLI: `aws ce get-cost-comparison-drivers`
- boto3: `get_cost_comparison_drivers` (client `ce`)
- IAM actions: `ce:GetCostComparisonDrivers`
- Paginated: inputToken `NextPageToken`, outputToken `NextPageToken`, items `CostComparisonDrivers`, pageSize `MaxResults`

Request (`GetCostComparisonDriversRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BillingViewArn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[-a-zA-Z0-9/:_+=.-@]{1,43}$` | The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API. |
| `BaselineTimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The reference time period for comparison. This time period serves as the baseline against which other cost and usage data will be compared. The interval must start and end on the first day of a month, with a duration of exactly one month. |
| `ComparisonTimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The comparison time period for analysis. This time period's cost and usage data will be compared against the baseline time period. The interval must start and end on the first day of a month, with a duration of exactly one month. |
| `MetricForComparison` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The cost and usage metric to compare. Valid values are `AmortizedCost`, `BlendedCost`, `NetAmortizedCost`, `NetUnblendedCost`, `NormalizedUsageAmount`, `UnblendedCost`, and `UsageQuantity`. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  |  |
| `GroupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no |  | You can group results using the attributes `DIMENSION`, `TAG`, and `COST_CATEGORY`. Note that `SERVICE` and `USAGE_TYPE` dimensions are automatically included in the cost comparison drivers analysis. |
| `MaxResults` | integer | no | range 1..10 | The maximum number of results that are returned for the request. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of paginated results. |

Response (`GetCostComparisonDriversResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CostComparisonDrivers` | list<[CostComparisonDriver](shapes-2.md#costcomparisondriver)> |  | An array of comparison results showing factors that drive significant cost differences between `BaselineTimePeriod` and `ComparisonTimePeriod`. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of paginated results. |

Errors: [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCostForecast`

- Retrieves a forecast for how much Amazon Web Services predicts that you will spend over the forecast time period that you select, based on your past costs.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetCostForecast`
- CLI: `aws ce get-cost-forecast`
- boto3: `get_cost_forecast` (client `ce`)
- IAM actions: `ce:GetCostForecast`, `aws-portal:ViewBilling`

Request (`GetCostForecastRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The period of time that you want the forecast to cover. The start date must be equal to or no later than the current date to avoid a validation error. |
| `Metric` | [Metric](shapes-1.md#metric) | yes |  | Which metric Cost Explorer uses to create your forecast. For more information about blended and unblended rates, see [Why does the "blended" annotation appear on some line items in my bill?](http://aws.amazon.com/premiumsupport/knowledge-center/blended-rates-intro/).<br>Valid values for a `GetCostForecast` call are the following:<br>- AMORTIZED_COST<br>- BLENDED_COST<br>- NET_AMORTIZED_COST<br>- NET_UNBLENDED_COST<br>- UNBLENDED_COST |
| `Granularity` | [Granularity](shapes-1.md#granularity) | yes |  | How granular you want the forecast to be. You can get 3 months of `DAILY` forecasts or 18 months of `MONTHLY` forecasts.<br>The `GetCostForecast` operation supports only `DAILY` and `MONTHLY` granularities. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  | The filters that you want to use to filter your forecast. The `GetCostForecast` API supports filtering by the following dimensions:<br>- `AZ`<br>- `INSTANCE_TYPE`<br>- `LINKED_ACCOUNT`<br>- `OPERATION`<br>- `PURCHASE_TYPE`<br>- `REGION`<br>- `SERVICE`<br>- `USAGE_TYPE`<br>- `USAGE_TYPE_GROUP`<br>- `RECORD_TYPE`<br>- `OPERATING_SYSTEM`<br>- `TENANCY`<br>- `SCOPE`<br>- `PLATFORM`<br>- `SUBSCRIPTION_ID`<br>- `LEGAL_ENTITY_NAME`<br>- `DEPLOYMENT_OPTION`<br>- `DATABASE_ENGINE`<br>- `INSTANCE_TYPE_FAMILY`<br>- `BILLING_ENTITY`<br>- `RESERVATION_ID`<br>- `SAVINGS_PLAN_ARN` |
| `BillingViewArn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[-a-zA-Z0-9/:_+=.-@]{1,43}$` | The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API. |
| `PredictionIntervalLevel` | integer | no | range 51..99 | Cost Explorer always returns the mean forecast as a single point. You can request a prediction interval around the mean by specifying a confidence level. The higher the confidence level, the more confident Cost Explorer is about the actual value falling in the prediction interval. Higher confidence levels result in wider prediction intervals. |

Response (`GetCostForecastResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Total` | [MetricValue](shapes-1.md#metricvalue) |  | How much you are forecasted to spend over the forecast period, in `USD`. |
| `ForecastResultsByTime` | list<[ForecastResult](shapes-1.md#forecastresult)> |  | The forecasts for your query, in order. For `DAILY` forecasts, this is a list of days. For `MONTHLY` forecasts, this is a list of months. |

Errors: [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetDimensionValues`

- Retrieves all available filter values for a specified filter over a period of time. You can search the dimension values for an arbitrary string.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetDimensionValues`
- CLI: `aws ce get-dimension-values`
- boto3: `get_dimension_values` (client `ce`)
- IAM actions: `ce:GetDimensionValues`, `aws-portal:ViewBilling`

Request (`GetDimensionValuesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchString` | string | no | length 0..1024; pattern `^[\S\s]*$` | The value that you want to search the filter values for. |
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The start date and end date for retrieving the dimension values. The start date is inclusive, but the end date is exclusive. For example, if `start` is `2017-01-01` and `end` is `2017-05-01`, then the cost and usage data is retrieved from `2017-01-01` up to and including `2017-04-30` but not including `2017-05-01`. |
| `Dimension` | [Dimension](shapes-1.md#dimension) | yes |  | The name of the dimension. Each `Dimension` is available for a different `Context`. For more information, see `Context`. `LINK_ACCOUNT_NAME` and `SERVICE_CODE` can only be used in [CostCategoryRule](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/AAPI_CostCategoryRule.html).<br>`PRODUCT_ATTRIBUTE` returns the product attribute keys that are available for your costs of supported services, or the values of the key that you specify in `DimensionKey`. `PRODUCT_ATTRIBUTE` is supported only in the `COST_AND_USAGE` context.<br>`IAM_PRINCIPAL`, `IDENTITY_CENTER_GROUP`, and `IDENTITY_CENTER_USER` return values from your artificial intelligence (AI) usage only. |
| `DimensionKey` | string | no | length 0..1024; pattern `^[\S\s]*$` | The product attribute key to return values for, such as `model`. If you omit `DimensionKey` or set it to an empty string, the response lists the product attribute keys that are available for your costs of supported services instead. For the supported services, see [ProductAttributeValues](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ProductAttributeValues.html).<br>If you specify a key, the response lists the values of that key. If some of your costs have no value for the key, the response includes an empty-string value. Keys are case-sensitive, and a key that doesn't exist returns no values other than an empty string.<br>You can specify `DimensionKey` only when `Dimension` is `PRODUCT_ATTRIBUTE`. If you also specify `SortBy`, `DimensionKey` is required. As a result, you can't list product attribute keys when you use `SortBy`. |
| `Context` | [Context](shapes-1.md#context) | no |  | The context for the call to `GetDimensionValues`. This can be `COST_AND_USAGE`, `RESERVATIONS`, or `SAVINGS_PLANS`. The default value is `COST_AND_USAGE`. If the context is set to `RESERVATIONS`, the resulting dimension values can be used in the `GetReservationUtilization` operation. `GetReservationCoverage` filters match cost and usage data, so use `COST_AND_USAGE` values for them. If the context is set to `SAVINGS_PLANS`, the resulting dimension values can be used in the `GetSavingsPlansUtilization` and `GetSavingsPlansUtilizationDetails` operations. If the context is set to `COST_AND_USAGE`, the resulting dimension values can be used in the `GetCostAndUsage` operation.<br>If you set the context to `COST_AND_USAGE`, you can use the following dimensions for searching:<br>- AZ - The Availability Zone. An example is `us-east-1a`.<br>- BILLING_ENTITY - The Amazon Web Services seller that your account is with. Possible values are the following:<br>- Amazon Web Services(Amazon Web Services): The entity that sells Amazon Web Services services.<br>- AISPL (Amazon Internet Services Pvt. Ltd.): The local Indian entity that's an acting reseller for Amazon Web Services services in India.<br>- Amazon Web Services Marketplace: The entity that supports the sale of solutions that are built on Amazon Web Services by third-party software providers.<br>- CACHE_ENGINE - The Amazon ElastiCache engine. Examples are `Redis`, `Valkey`, and `Memcached`.<br>- DEPLOYMENT_OPTION - The scope of Amazon Relational Database Service deployments. Examples are `Single-AZ` and `Multi-AZ`.<br>- DATABASE_ENGINE - The Amazon Relational Database Service database engine. Examples are `Aurora MySQL`, `Aurora PostgreSQL`, and `MySQL`.<br>- INSTANCE_TYPE - The type of Amazon EC2 instance. An example is `m4.xlarge`.<br>- INSTANCE_TYPE_FAMILY - A family of instance types optimized to fit different use cases. The value is the family code, such as `m5` or `c6g` for Amazon EC2. The casing of the code follows each service's product catalog, for example `R6G` for Amazon Relational Database Service.<br>- INVOICING_ENTITY - The name of the entity that issues the Amazon Web Services invoice.<br>- LEGAL_ENTITY_NAME - The name of the organization that sells you Amazon Web Services services, such as Amazon Web Services.<br>- LINKED_ACCOUNT - The description in the attribute map that includes the full name of the member account. The value field contains the Amazon Web Services ID of the member account.<br>- OPERATING_SYSTEM - The operating system. Examples are `Linux/UNIX`, `Windows (Amazon VPC)`, and `Red Hat Enterprise Linux`.<br>- OPERATION - The action performed. Examples include `RunInstance` and `CreateBucket`.<br>- PLATFORM - The operating system or platform of the usage. Examples are `Linux/UNIX`, `Windows (Amazon VPC)`, and `Red Hat Enterprise Linux`.<br>- PRODUCT_ATTRIBUTE - The product attributes of supported services, such as the model provider or the model for Amazon Bedrock.<br>- PURCHASE_TYPE - The reservation type of the purchase that this usage is related to. Examples include `On Demand Instances`, `Standard Reserved Instances`, `Spot Instances`, and `Savings Plans`.<br>- RESERVATION_ID - The unique identifier for an Amazon Web Services Reservation Instance.<br>- SAVINGS_PLAN_ARN - The unique identifier for your Savings Plans.<br>- SAVINGS_PLANS_TYPE - Type of Savings Plans. Examples are `ComputeSavingsPlans` and `EC2InstanceSavingsPlans`.<br>- SERVICE - The Amazon Web Services service such as Amazon DynamoDB.<br>- TENANCY - The tenancy of a resource. Examples are `Shared`, `Dedicated`, and `Host`.<br>- USAGE_TYPE - The type of usage. An example is DataTransfer-In-Bytes. The response for the `GetDimensionValues` operation includes a unit attribute. Examples include GB and Hrs.<br>- USAGE_TYPE_GROUP - The grouping of common usage types. An example is Amazon EC2: CloudWatch – Alarms. The response for this operation includes a unit attribute.<br>- REGION - The Amazon Web Services Region.<br>- RECORD_TYPE - The different types of charges such as Reserved Instance (RI) fees, usage costs, tax refunds, and credits. Examples include `Usage`, `Credit`, `Tax`, `Recurring`, `Upfront`, and `Support`.<br>- RESOURCE_ID - The unique identifier of the resource. ResourceId is an opt-in feature that is available for the last 14 days, for the services that you opt in to in Cost Management Console preferences.<br>- IAM_PRINCIPAL – The IAM principal that made your AI requests. Cost Explorer removes the session name from an assumed role, and keeps it for an IAM Identity Center session.<br>- IDENTITY_CENTER_GROUP – The IAM Identity Center group ID on your AI usage. Your usage counts under every group that its IAM Identity Center user belongs to.<br>- IDENTITY_CENTER_USER – The IAM Identity Center user ID on your AI usage.<br>Dimension values are case-sensitive and must match exactly when you use them in a filter. Use `GetDimensionValues` to list the values that are available for your account.<br>If you set the context to `RESERVATIONS`, you can use the following dimensions for searching:<br>- AZ - The Availability Zone. An example is `us-east-1a`.<br>- INSTANCE_TYPE - The type of Amazon EC2 instance. An example is `m4.xlarge`.<br>- INSTANCE_TYPE_FAMILY - The family of the instance type. An example is `m5`.<br>- LINKED_ACCOUNT - The Amazon Web Services ID of the member account. The `name` attribute contains the full name of the member account.<br>- PLATFORM - The platform of the reservation. For Amazon EC2, examples are `Linux/UNIX`, `Windows`, and `Red Hat Enterprise Linux`. For Amazon Relational Database Service and Amazon ElastiCache, the value is the engine, such as `MySQL` or `Redis`. These values can differ from the `COST_AND_USAGE` values, for example `Windows` instead of `Windows (Amazon VPC)`.<br>- REGION - The Amazon Web Services Region.<br>- SCOPE (Utilization only) - The scope of a Reserved Instance (RI). Values are `Region` and `Availability Zone`.<br>- SERVICE - The Amazon Web Services service of the reservation, such as Amazon Relational Database Service.<br>- TENANCY - The tenancy of the reservation. Values are `Shared` and `Dedicated`.<br>If you set the context to `SAVINGS_PLANS`, you can use the following dimensions for searching:<br>- SAVINGS_PLANS_TYPE - Type of Savings Plans. Examples are `ComputeSavingsPlans`, `EC2InstanceSavingsPlans`, `SageMakerSavingsPlans`, and `DatabaseSavingsPlans`.<br>- PAYMENT_OPTION - The payment option for the given Savings Plans (for example, All Upfront)<br>- REGION - The Amazon Web Services Region.<br>- INSTANCE_TYPE_FAMILY - The family of instances (For example, `m5`)<br>- LINKED_ACCOUNT - The Amazon Web Services ID of the member account. The `name` attribute contains the full name of the member account.<br>- SAVINGS_PLAN_ARN - The unique identifier for your Savings Plans. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  | To filter your results, use an [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html) object.<br>The supported filter shapes depend on `Context` and on whether you specify `SortBy`:<br>- `COST_AND_USAGE` without `SortBy`: a single `Dimensions`, `Tags`, or `CostCategories` expression, or one `And` of such expressions. `Or`, `Not`, and an `And` inside another `And` aren't supported.<br>- `COST_AND_USAGE` with `SortBy`: `And`, `Or`, and `Not` are supported, nested up to four levels.<br>- `RESERVATIONS` and `SAVINGS_PLANS`: a single `Dimensions` expression, a `Not` expression that contains one `Dimensions` expression, or one `And` of such expressions. Each dimension can appear only once. `Or`, `Tags`, `CostCategories`, and an `And` inside another `And` aren't supported. For `RESERVATIONS`, don't specify `MatchOptions`. For `SAVINGS_PLANS`, `MatchOptions` can be only `EQUALS`, or `EQUALS` and `CASE_SENSITIVE`. `SortBy` isn't supported in these contexts. |
| `SortBy` | list<[SortDefinition](shapes-2.md#sortdefinition)> | no |  | The value that you want to sort the data by.<br>The key represents cost and usage metrics. The following values are supported:<br>- `BlendedCost`<br>- `UnblendedCost`<br>- `AmortizedCost`<br>- `NetAmortizedCost`<br>- `NetUnblendedCost`<br>- `UsageQuantity`<br>- `NormalizedUsageAmount`<br>- `BilledCost`<br>- `ContractedCost`<br>- `ListCost`<br>- `PublicEquivalentBilledCost`<br>- `PublicOnDemandCost`<br>The supported values for the `SortOrder` key are `ASCENDING` or `DESCENDING`.<br>When you specify a `SortBy` paramater, the context must be `COST_AND_USAGE`. Further, when using `SortBy`, `NextPageToken` and `SearchString` aren't supported. |
| `BillingViewArn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[-a-zA-Z0-9/:_+=.-@]{1,43}$` | The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API. |
| `MaxResults` | integer | no | range 1.. | The maximum number of objects that are returned for this request. If MaxResults isn't specified with SortBy, the request returns 1000 results as the default value for this parameter. This field takes effect only when you specify SortBy in the request. If you don't specify SortBy, Cost Explorer ignores MaxResults.<br>For `GetDimensionValues`, MaxResults has an upper limit of 1000. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Response (`GetDimensionValuesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DimensionValues` | list<[DimensionValuesWithAttributes](shapes-1.md#dimensionvalueswithattributes)> |  | The dimension values that match your request. Some dimensions are available only for a specific context.<br>If you set the context to `COST_AND_USAGE`, you can use the following dimensions for searching:<br>- AZ - The Availability Zone. An example is `us-east-1a`.<br>- DATABASE_ENGINE - The Amazon Relational Database Service database engine. Examples are `Aurora MySQL`, `Aurora PostgreSQL`, and `MySQL`.<br>- INSTANCE_TYPE - The type of Amazon EC2 instance. An example is `m4.xlarge`.<br>- LEGAL_ENTITY_NAME - The name of the organization that sells you Amazon Web Services services, such as Amazon Web Services.<br>- LINKED_ACCOUNT - The description in the attribute map that includes the full name of the member account. The value field contains the Amazon Web Services ID of the member account.<br>- OPERATING_SYSTEM - The operating system. Examples are `Linux/UNIX`, `Windows (Amazon VPC)`, and `Red Hat Enterprise Linux`.<br>- OPERATION - The action performed. Examples include `RunInstance` and `CreateBucket`.<br>- PLATFORM - The operating system or platform of the usage. Examples are `Linux/UNIX`, `Windows (Amazon VPC)`, and `Red Hat Enterprise Linux`.<br>- PURCHASE_TYPE - The reservation type of the purchase to which this usage is related. Examples include `On Demand Instances`, `Standard Reserved Instances`, `Spot Instances`, and `Savings Plans`.<br>- SERVICE - The Amazon Web Services service such as Amazon DynamoDB.<br>- USAGE_TYPE - The type of usage. An example is DataTransfer-In-Bytes. The response for the `GetDimensionValues` operation includes a unit attribute. Examples include GB and Hrs.<br>- USAGE_TYPE_GROUP - The grouping of common usage types. An example is Amazon EC2: CloudWatch – Alarms. The response for this operation includes a unit attribute.<br>- RECORD_TYPE - The different types of charges such as RI fees, usage costs, tax refunds, and credits. Examples include `Usage`, `Credit`, `Tax`, `Recurring`, `Upfront`, and `Support`.<br>- RESOURCE_ID - The unique identifier of the resource. ResourceId is an opt-in feature that is available for the last 14 days. You can opt in by enabling resource-level data for the services that you want in Cost Management Console preferences.<br>If you set the context to `RESERVATIONS`, you can use the following dimensions for searching:<br>- AZ - The Availability Zone. An example is `us-east-1a`.<br>- INSTANCE_TYPE - The type of Amazon EC2 instance. An example is `m4.xlarge`.<br>- INSTANCE_TYPE_FAMILY - The family of the instance type. An example is `m5`.<br>- LINKED_ACCOUNT - The Amazon Web Services ID of the member account. The `name` attribute contains the full name of the member account.<br>- PLATFORM - The platform of the reservation. For Amazon EC2, examples are `Linux/UNIX`, `Windows`, and `Red Hat Enterprise Linux`. For Amazon Relational Database Service and Amazon ElastiCache, the value is the engine, such as `MySQL` or `Redis`. These values can differ from the `COST_AND_USAGE` values, for example `Windows` instead of `Windows (Amazon VPC)`.<br>- REGION - The Amazon Web Services Region.<br>- SCOPE (Utilization only) - The scope of a Reserved Instance (RI). Values are `Region` and `Availability Zone`.<br>- SERVICE - The Amazon Web Services service of the reservation, such as Amazon Relational Database Service.<br>- TENANCY - The tenancy of the reservation. Values are `Shared` and `Dedicated`.<br>If you set the context to `SAVINGS_PLANS`, you can use the following dimensions for searching:<br>- SAVINGS_PLANS_TYPE - Type of Savings Plans. Examples are `ComputeSavingsPlans`, `EC2InstanceSavingsPlans`, `SageMakerSavingsPlans`, and `DatabaseSavingsPlans`.<br>- PAYMENT_OPTION - Payment option for the given Savings Plans (for example, All Upfront)<br>- REGION - The Amazon Web Services Region.<br>- INSTANCE_TYPE_FAMILY - The family of instances (For example, `m5`)<br>- LINKED_ACCOUNT - The Amazon Web Services ID of the member account. The `name` attribute contains the full name of the member account.<br>- SAVINGS_PLAN_ARN - The unique identifier for your Savings Plan |
| `ReturnSize` | integer |  | The number of results that Amazon Web Services returned at one time. |
| `TotalSize` | integer |  | The total number of search results. When you specify `SortBy`, `TotalSize` equals `ReturnSize`: the number of values that Cost Explorer returns after it applies the `MaxResults` limit, not the number of values that match the request. In the `COST_AND_USAGE` context without `SortBy`, `TotalSize` can be greater than `ReturnSize`. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token for the next set of retrievable results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`BillExpirationException`](shapes-1.md#billexpirationexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RequestChangedException`](shapes-1.md#requestchangedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetReservationCoverage`

- Retrieves the reservation coverage for your account, which you can use to see how much of your Amazon Elastic Compute Cloud, Amazon Relational Database Service, Amazon ElastiCache, Amazon MemoryDB, Amazon Redshift, Amazon Elasticsearch Service, or Amazon OpenSearch Service usage a reservation covers. An organization's management account can see the coverage of the associated member accounts. The filter supports dimensions, tags, and cost categories, combined with one level of `And` or `Not`. For any time period, you can filter data about reservation usage by the following dimensions:<br>- AZ<br>- CACHE_ENGINE<br>- DATABASE_ENGINE<br>- DEPLOYMENT_OPTION<br>- INSTANCE_TYPE<br>- INSTANCE_TYPE_FAMILY<br>- LINKED_ACCOUNT<br>- PLATFORM<br>- REGION<br>- SERVICE<br>- TAG<br>- TENANCY<br>The dimensions that you can use depend on the service in the `SERVICE` filter. For details, see `Filter`.<br>To determine valid values for a dimension, use the `GetDimensionValues` operation with `Context` set to `COST_AND_USAGE`. Coverage filters apply to cost and usage data, so `RESERVATIONS` values such as `Windows` or `Aurora` don't match any coverage data. Use the `COST_AND_USAGE` spelling, such as `Windows (Amazon VPC)` or `Aurora MySQL`.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetReservationCoverage`
- CLI: `aws ce get-reservation-coverage`
- boto3: `get_reservation_coverage` (client `ce`)
- IAM actions: `ce:GetReservationCoverage`, `aws-portal:ViewBilling`

Request (`GetReservationCoverageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The start and end dates of the period that you want to retrieve data about reservation coverage for. You can retrieve data for a maximum of 13 months: the last 12 months and the current month. The start date is inclusive, but the end date is exclusive. For example, if `start` is `2017-01-01` and `end` is `2017-05-01`, then the cost and usage data is retrieved from `2017-01-01` up to and including `2017-04-30` but not including `2017-05-01`. |
| `GroupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no |  | You can group the data by the following attributes. The attributes that you can use depend on the service in the `SERVICE` filter. If you don't provide a `SERVICE` filter, Cost Explorer uses Amazon Elastic Compute Cloud - Compute.<br>- Amazon Elastic Compute Cloud - Compute: `AZ`, `INSTANCE_TYPE`, `INSTANCE_TYPE_FAMILY`, `LINKED_ACCOUNT`, `PLATFORM`, `REGION`, and `TENANCY`<br>- Amazon Relational Database Service: `AZ`, `DATABASE_ENGINE`, `DEPLOYMENT_OPTION`, `INSTANCE_TYPE`, `LINKED_ACCOUNT`, and `REGION`<br>- Amazon ElastiCache and Amazon MemoryDB: `AZ`, `CACHE_ENGINE`, `INSTANCE_TYPE`, `LINKED_ACCOUNT`, and `REGION`<br>- Amazon Redshift, Amazon Elasticsearch Service, and Amazon OpenSearch Service: `AZ`, `INSTANCE_TYPE`, `LINKED_ACCOUNT`, and `REGION`<br>If you specify two `SERVICE` values, use only attributes that both services support. You can specify up to four attributes, and only the `DIMENSION` type is supported. |
| `Granularity` | [Granularity](shapes-1.md#granularity) | no |  | The granularity of the Amazon Web Services cost data for the reservation. Valid values are `MONTHLY` and `DAILY`.<br>If `GroupBy` is set, `Granularity` can't be set. If `Granularity` isn't set, the response object doesn't include `Granularity`, either `MONTHLY` or `DAILY`.<br>The `GetReservationCoverage` operation supports only `DAILY` and `MONTHLY` granularities. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  | Filters coverage data by dimensions. You can filter by the following dimensions:<br>- AZ<br>- CACHE_ENGINE<br>- DATABASE_ENGINE<br>- DEPLOYMENT_OPTION<br>- INSTANCE_TYPE<br>- INSTANCE_TYPE_FAMILY<br>- LINKED_ACCOUNT<br>- PLATFORM<br>- REGION<br>- SERVICE<br>Note:<br>Supported values for `SERVICE` are Amazon Elastic Compute Cloud - Compute, Amazon Relational Database Service, Amazon ElastiCache, Amazon MemoryDB, Amazon Redshift, Amazon Elasticsearch Service, and Amazon OpenSearch Service. You can specify up to two `SERVICE` values.<br>- TAG<br>- TENANCY<br>The dimensions that you can use depend on the service in the `SERVICE` filter. `CACHE_ENGINE` applies only to Amazon ElastiCache and Amazon MemoryDB. `DATABASE_ENGINE` and `DEPLOYMENT_OPTION` apply only to Amazon Relational Database Service. `INSTANCE_TYPE_FAMILY`, `PLATFORM`, and `TENANCY` apply only to Amazon Elastic Compute Cloud - Compute. If you specify two `SERVICE` values, use only dimensions that both services support.<br>`GetReservationCoverage` uses the same [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html) object as the other operations, with the following limits. `Filter` accepts one `Dimensions`, `Tags`, or `CostCategories` expression, a `Not` of one of these expressions, or one `And` of two or more of these. The operation doesn't support `Or`, an `And` inside an `And`, or a `Not` around any other expression.<br>Each dimension can appear only once in a filter, including inside a `Not`. `Tags` is the only exception: you can filter on more than one tag key. You can use only one `CostCategories` expression. To filter on several values of a dimension, put them in one expression. The operation ORs multiple values for a dimension together.<br>If you don't provide a `SERVICE` filter, Cost Explorer defaults to EC2. |
| `Metrics` | list<string> | no |  | The measurement that you want your reservation coverage reported in.<br>Valid values are `Hour`, `Unit`, and `Cost`. You can use multiple values in a request. `Hour` returns `CoverageHours`, `Unit` returns `CoverageNormalizedUnits`, and `Cost` returns `CoverageCost`. `Unit` is supported only for Amazon Elastic Compute Cloud - Compute. If you don't specify `Metrics`, the response includes only `CoverageHours`. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `SortBy` | [SortDefinition](shapes-2.md#sortdefinition) | no |  | The value by which you want to sort the data.<br>The following values are supported for `Key`:<br>- `OnDemandCost`<br>- `CoverageHoursPercentage`<br>- `OnDemandHours`<br>- `ReservedHours`<br>- `TotalRunningHours`<br>- `CoverageNormalizedUnitsPercentage`<br>- `OnDemandNormalizedUnits`<br>- `ReservedNormalizedUnits`<br>- `TotalRunningNormalizedUnits`<br>- `Time`<br>If you specify `SortBy`, you must also specify `SortOrder`. There is no default. Supported values for `SortOrder` are `ASCENDING` or `DESCENDING`. |
| `MaxResults` | integer | no | range 1.. | The maximum number of objects that you returned for this request. If more objects are available, in the response, Amazon Web Services provides a NextPageToken value that you can use in a subsequent call to get the next batch of objects. |

Response (`GetReservationCoverageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CoveragesByTime` | list<[CoverageByTime](shapes-1.md#coveragebytime)> |  | The amount of time that your reservations covered. |
| `Total` | [Coverage](shapes-1.md#coverage) |  | The total amount of instance usage that a reservation covered. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token for the next set of retrievable results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetReservationPurchaseRecommendation`

- Gets recommendations for reservation purchases. These recommendations might help you to reduce your costs. Reservations provide a discounted hourly rate (up to 75%) compared to On-Demand pricing.<br>Amazon Web Services generates your recommendations by identifying your On-Demand usage during a specific time period and collecting your usage into categories that are eligible for a reservation. After Amazon Web Services has these categories, it simulates every combination of reservations in each category of usage to identify the best number of each type of Reserved Instance (RI) to purchase to maximize your estimated savings.<br>For example, Amazon Web Services automatically aggregates your Amazon EC2 Linux, shared tenancy, and c4 family usage in the US West (Oregon) Region and recommends that you buy size-flexible regional reservations to apply to the c4 family usage. Amazon Web Services recommends the smallest size instance in an instance family. This makes it easier to purchase a size-flexible Reserved Instance (RI). Amazon Web Services also shows the equal number of normalized units. This way, you can purchase any instance size that you want. For this example, your RI recommendation is for `c4.large` because that is the smallest size instance in the c4 instance family.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetReservationPurchaseRecommendation`
- CLI: `aws ce get-reservation-purchase-recommendation`
- boto3: `get_reservation_purchase_recommendation` (client `ce`)
- IAM actions: `ce:GetReservationPurchaseRecommendation`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextPageToken`, outputToken `NextPageToken`, items `Recommendations`, pageSize `PageSize`

Request (`GetReservationPurchaseRecommendationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The account ID that's associated with the recommendation. |
| `Service` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The specific service that you want recommendations for. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  |  |
| `AccountScope` | [AccountScope](shapes-1.md#accountscope) | no |  | The account scope that you want your recommendations for. Amazon Web Services calculates recommendations including the management account and member accounts if the value is set to `PAYER`. If the value is `LINKED`, recommendations are calculated for individual member accounts only. |
| `LookbackPeriodInDays` | [LookbackPeriodInDays](shapes-1.md#lookbackperiodindays) | no |  | The number of previous days that you want Amazon Web Services to consider when it calculates your recommendations. |
| `TermInYears` | [TermInYears](shapes-2.md#terminyears) | no |  | The reservation term that you want recommendations for. |
| `PaymentOption` | [PaymentOption](shapes-1.md#paymentoption) | no |  | The reservation purchase option that you want recommendations for. |
| `ServiceSpecification` | [ServiceSpecification](shapes-2.md#servicespecification) | no |  | The hardware specifications for the service instances that you want recommendations for, such as standard or convertible Amazon EC2 instances. |
| `PageSize` | integer | no | range 0..6000; model default `0` | The number of recommendations that you want returned in a single response object. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The pagination token that indicates the next set of results that you want to retrieve. |

Response (`GetReservationPurchaseRecommendationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Metadata` | [ReservationPurchaseRecommendationMetadata](shapes-1.md#reservationpurchaserecommendationmetadata) |  | Information about this specific recommendation call, such as the time stamp for when Cost Explorer generated this recommendation. |
| `Recommendations` | list<[ReservationPurchaseRecommendation](shapes-2.md#reservationpurchaserecommendation)> |  | Recommendations for reservations to purchase. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The pagination token for the next set of retrievable results. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetReservationUtilization`

- Retrieves the reservation utilization for your account. Management account in an organization have access to member accounts. You can filter data by dimensions in a time period. You can use `GetDimensionValues` to determine the possible dimension values. Currently, you can group only by `SUBSCRIPTION_ID`.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetReservationUtilization`
- CLI: `aws ce get-reservation-utilization`
- boto3: `get_reservation_utilization` (client `ce`)
- IAM actions: `ce:GetReservationUtilization`, `aws-portal:ViewBilling`

Request (`GetReservationUtilizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | Sets the start and end dates for retrieving Reserved Instance (RI) utilization. The start date is inclusive, but the end date is exclusive. For example, if `start` is `2017-01-01` and `end` is `2017-05-01`, then the cost and usage data is retrieved from `2017-01-01` up to and including `2017-04-30` but not including `2017-05-01`. |
| `GroupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no |  | Groups only by `SUBSCRIPTION_ID`. Metadata is included. |
| `Granularity` | [Granularity](shapes-1.md#granularity) | no |  | If `GroupBy` is set, `Granularity` can't be set. If `Granularity` isn't set, the response object doesn't include `Granularity`, either `MONTHLY` or `DAILY`. If both `GroupBy` and `Granularity` aren't set, `GetReservationUtilization` defaults to `DAILY`.<br>The `GetReservationUtilization` operation supports only `DAILY` and `MONTHLY` granularities. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  | Filters utilization data by dimensions. You can filter by the following dimensions:<br>- AZ<br>- INSTANCE_TYPE<br>- INSTANCE_TYPE_FAMILY<br>- LINKED_ACCOUNT<br>- PLATFORM<br>- REGION<br>- SERVICE<br>Note:<br>If not specified, the `SERVICE` filter defaults to Amazon Elastic Compute Cloud - Compute. Supported values for `SERVICE` are Amazon Elastic Compute Cloud - Compute, Amazon Relational Database Service, Amazon ElastiCache, Amazon MemoryDB, Amazon Redshift, Amazon Elasticsearch Service, and Amazon OpenSearch Service.<br>- SCOPE<br>The valid values for `SCOPE` are the following. Use them exactly as shown, including capitalization.<br>- `Region` - Matches reservations that aren't tied to an Availability Zone.<br>- `Availability Zone` - Matches reservations for a specific Availability Zone.<br>- SUBSCRIPTION_ID<br>Note:<br>Values for `SUBSCRIPTION_ID` must contain only digits.<br>- TENANCY<br>`GetReservationUtilization` uses the same [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html) object as the other operations, with the following limits. `Filter` accepts one `Dimensions` expression, a `Not` of one `Dimensions` expression, or one `And` of two or more of these. The operation doesn't support `Or`, an `And` inside an `And`, a `Not` around any other expression, `Tags`, or `CostCategories`.<br>Each dimension can appear only once in a filter, including inside a `Not`. To filter on several values of a dimension, put them in one expression. The operation ORs multiple values for a dimension together. |
| `SortBy` | [SortDefinition](shapes-2.md#sortdefinition) | no |  | The value that you want to sort the data by.<br>The following values are supported for `Key`:<br>- `UtilizationPercentage`<br>- `UtilizationPercentageInUnits`<br>- `PurchasedHours`<br>- `PurchasedUnits`<br>- `TotalActualHours`<br>- `TotalActualUnits`<br>- `UnusedHours`<br>- `UnusedUnits`<br>- `OnDemandCostOfRIHoursUsed`<br>- `NetRISavings`<br>- `TotalPotentialRISavings`<br>- `AmortizedUpfrontFee`<br>- `AmortizedRecurringFee`<br>- `TotalAmortizedFee`<br>- `RICostForUnusedHours`<br>- `RealizedSavings`<br>- `UnrealizedSavings`<br>`SortBy` applies only when you set `GroupBy`. If you don't set `GroupBy`, the operation ignores `SortBy`, including its `Key`.<br>If you specify `SortBy` with `GroupBy`, you must also specify `SortOrder`. There is no default. The supported values for `SortOrder` are `ASCENDING` and `DESCENDING`. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `MaxResults` | integer | no | range 1.. | The maximum number of objects that you returned for this request. If more objects are available, in the response, Amazon Web Services provides a NextPageToken value that you can use in a subsequent call to get the next batch of objects. |

Response (`GetReservationUtilizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UtilizationsByTime` | list<[UtilizationByTime](shapes-2.md#utilizationbytime)> |  | The amount of time that you used your Reserved Instances (RIs). |
| `Total` | [ReservationAggregates](shapes-1.md#reservationaggregates) |  | The total amount of time that you used your Reserved Instances (RIs). |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token for the next set of retrievable results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetRightsizingRecommendation`

- Creates recommendations that help you save cost by identifying idle and underutilized Amazon EC2 instances.<br>Recommendations are generated to either downsize or terminate instances, along with providing savings detail and metrics. For more information about calculation and function, see [Optimizing Your Cost with Rightsizing Recommendations](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/ce-rightsizing.html) in the Billing and Cost Management User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetRightsizingRecommendation`
- CLI: `aws ce get-rightsizing-recommendation`
- boto3: `get_rightsizing_recommendation` (client `ce`)
- IAM actions: `ce:GetRightsizingRecommendation`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextPageToken`, outputToken `NextPageToken`, items `RightsizingRecommendations`, pageSize `PageSize`

Request (`GetRightsizingRecommendationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [Expression](shapes-2.md#expression) | no |  |  |
| `Configuration` | [RightsizingRecommendationConfiguration](shapes-1.md#rightsizingrecommendationconfiguration) | no |  | You can use Configuration to customize recommendations across two attributes. You can choose to view recommendations for instances within the same instance families or across different instance families. You can also choose to view your estimated savings that are associated with recommendations with consideration of existing Savings Plans or RI benefits, or neither. |
| `Service` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The specific service that you want recommendations for. The only valid value for `GetRightsizingRecommendation` is "`AmazonEC2`". |
| `PageSize` | integer | no | range 0..6000; model default `0` | The number of recommendations that you want returned in a single response object. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The pagination token that indicates the next set of results that you want to retrieve. |

Response (`GetRightsizingRecommendationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Metadata` | [RightsizingRecommendationMetadata](shapes-1.md#rightsizingrecommendationmetadata) |  | Information regarding this specific recommendation set. |
| `Summary` | [RightsizingRecommendationSummary](shapes-1.md#rightsizingrecommendationsummary) |  | Summary of this recommendation set. |
| `RightsizingRecommendations` | list<[RightsizingRecommendation](shapes-2.md#rightsizingrecommendation)> |  | Recommendations to rightsize resources. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |
| `Configuration` | [RightsizingRecommendationConfiguration](shapes-1.md#rightsizingrecommendationconfiguration) |  | You can use Configuration to customize recommendations across two attributes. You can choose to view recommendations for instances within the same instance families or across different instance families. You can also choose to view your estimated savings that are associated with recommendations with consideration of existing Savings Plans or RI benefits, or neither. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetSavingsPlanPurchaseRecommendationDetails`

- Retrieves the details for a Savings Plan recommendation. These details include the hourly data-points that construct the cost, coverage, and utilization charts.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetSavingsPlanPurchaseRecommendationDetails`
- CLI: `aws ce get-savings-plan-purchase-recommendation-details`
- boto3: `get_savings_plan_purchase_recommendation_details` (client `ce`)
- IAM actions: `ce:GetSavingsPlanPurchaseRecommendationDetails`, `aws-portal:ViewBilling`

Request (`GetSavingsPlanPurchaseRecommendationDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationDetailId` | string | yes | length 36..36; pattern `^[\S\s]{8}-[\S\s]{4}-[\S\s]{4}-[\S\s]{4}-[\S\s]{12}$` | The ID that is associated with the Savings Plan recommendation. |

Response (`GetSavingsPlanPurchaseRecommendationDetailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecommendationDetailId` | string | length 36..36; pattern `^[\S\s]{8}-[\S\s]{4}-[\S\s]{4}-[\S\s]{4}-[\S\s]{12}$` | The ID that is associated with the Savings Plan recommendation. |
| `RecommendationDetailData` | [RecommendationDetailData](shapes-2.md#recommendationdetaildata) |  | Contains detailed information about a specific Savings Plan recommendation. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetSavingsPlansCoverage`

- Retrieves the Savings Plans covered for your account. This enables you to see how much of your cost is covered by a Savings Plan. An organization’s management account can see the coverage of the associated member accounts. The filter supports dimensions and cost categories, combined with one level of `And` or `Not`. For details, see `Filter`. For any time period, you can filter data for Savings Plans usage with the following dimensions:<br>- `LINKED_ACCOUNT`<br>- `REGION`<br>- `SERVICE`<br>- `INSTANCE_TYPE_FAMILY`<br>To determine valid values for a dimension, use the `GetDimensionValues` operation.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetSavingsPlansCoverage`
- CLI: `aws ce get-savings-plans-coverage`
- boto3: `get_savings_plans_coverage` (client `ce`)
- IAM actions: `ce:GetSavingsPlansCoverage`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetSavingsPlansCoverageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The time period that you want the usage and costs for. The `Start` date must be within 13 months. The `End` date must be after the `Start` date, and before the current date. Future dates can't be used as an `End` date. |
| `GroupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no |  | You can group the data using the attributes `INSTANCE_TYPE_FAMILY`, `REGION`, or `SERVICE`. |
| `Granularity` | [Granularity](shapes-1.md#granularity) | no |  | The granularity of the Amazon Web Services cost data for your Savings Plans. `Granularity` can't be set if `GroupBy` is set.<br>The `GetSavingsPlansCoverage` operation supports only `DAILY` and `MONTHLY` granularities. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  | Filters Savings Plans coverage data by dimensions. You can filter data for Savings Plans usage with the following dimensions:<br>- `LINKED_ACCOUNT`<br>- `REGION`<br>- `SERVICE`<br>- `INSTANCE_TYPE_FAMILY`<br>`GetSavingsPlansCoverage` uses the same [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html) object as the other operations. The filter must have one of the following shapes:<br>- A `Dimensions` or `CostCategories` expression.<br>- A `Not` expression that contains one `Dimensions` or `CostCategories` expression.<br>- An `And` expression with two or more operands, where each operand has one of the two shapes above.<br>`Or` and `Tags` expressions aren't supported. An `And` expression can't contain another `And`, and a `Not` expression can't contain an `And` or another `Not`.<br>Each dimension can appear only once in the filter, including inside `Not`, and you can use only one `CostCategories` expression. To filter on several values of a dimension, put all of the values in one expression. Cost Explorer combines the values in one expression with OR. |
| `Metrics` | list<string> | no |  | The measurement that you want your Savings Plans coverage reported in. The only valid value is `SpendCoveredBySavingsPlans`. |
| `NextToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `MaxResults` | integer | no | range 1.. | The number of items to be returned in a response. The default is `20`, with a minimum value of `1`. |
| `SortBy` | [SortDefinition](shapes-2.md#sortdefinition) | no |  | The value that you want to sort the data by.<br>The following values are supported for `Key`:<br>- `SpendCoveredBySavingsPlan`<br>- `OnDemandCost`<br>- `CoveragePercentage`<br>- `TotalCost`<br>- `InstanceFamily`<br>- `Region`<br>- `Service`<br>The supported values for `SortOrder` are `ASCENDING` and `DESCENDING`. |

Response (`GetSavingsPlansCoverageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SavingsPlansCoverages` | list<[SavingsPlansCoverage](shapes-1.md#savingsplanscoverage)> |  | The amount of spend that your Savings Plans covered. |
| `NextToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetSavingsPlansPurchaseRecommendation`

- Retrieves the Savings Plans recommendations for your account. First use `StartSavingsPlansPurchaseRecommendationGeneration` to generate a new set of recommendations, and then use `GetSavingsPlansPurchaseRecommendation` to retrieve them.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetSavingsPlansPurchaseRecommendation`
- CLI: `aws ce get-savings-plans-purchase-recommendation`
- boto3: `get_savings_plans_purchase_recommendation` (client `ce`)
- IAM actions: `ce:GetSavingsPlansPurchaseRecommendation`, `aws-portal:ViewBilling`

Request (`GetSavingsPlansPurchaseRecommendationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SavingsPlansType` | [SupportedSavingsPlansType](shapes-2.md#supportedsavingsplanstype) | yes |  | The Savings Plans recommendation type that's requested. |
| `TermInYears` | [TermInYears](shapes-2.md#terminyears) | yes |  | The savings plan recommendation term that's used to generate these recommendations. |
| `PaymentOption` | [PaymentOption](shapes-1.md#paymentoption) | yes |  | The payment option that's used to generate these recommendations. |
| `AccountScope` | [AccountScope](shapes-1.md#accountscope) | no |  | The account scope that you want your recommendations for. Amazon Web Services calculates recommendations including the management account and member accounts if the value is set to `PAYER`. If the value is `LINKED`, recommendations are calculated for individual member accounts only. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `PageSize` | integer | no | range 0..6000; model default `0` | The number of recommendations that you want returned in a single response object. |
| `LookbackPeriodInDays` | [LookbackPeriodInDays](shapes-1.md#lookbackperiodindays) | yes |  | The lookback period that's used to generate the recommendation. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  | You can filter your recommendations by Account ID with the `LINKED_ACCOUNT` dimension. To filter your recommendations by Account ID, specify `Key` as `LINKED_ACCOUNT` and `Value` as the comma-separated Acount ID(s) that you want to see Savings Plans purchase recommendations for.<br>For GetSavingsPlansPurchaseRecommendation, the `Filter` doesn't include `CostCategories` or `Tags`. It only includes `Dimensions`. With `Dimensions`, `Key` must be `LINKED_ACCOUNT` and `Value` can be a single Account ID or multiple comma-separated Account IDs that you want to see Savings Plans Purchase Recommendations for. `AND` and `OR` operators are not supported. |

Response (`GetSavingsPlansPurchaseRecommendationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Metadata` | [SavingsPlansPurchaseRecommendationMetadata](shapes-1.md#savingsplanspurchaserecommendationmetadata) |  | Information that regards this specific recommendation set. |
| `SavingsPlansPurchaseRecommendation` | [SavingsPlansPurchaseRecommendation](shapes-2.md#savingsplanspurchaserecommendation) |  | Contains your request parameters, Savings Plan Recommendations Summary, and Details. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token for the next set of retrievable results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetSavingsPlansUtilization`

- Retrieves the Savings Plans utilization for your account across date ranges with daily or monthly granularity. Management account in an organization have access to member accounts. You can use `GetDimensionValues` in `SAVINGS_PLANS` to determine the possible dimension values.<br>Note:<br>You can't group by any dimension values for `GetSavingsPlansUtilization`.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetSavingsPlansUtilization`
- CLI: `aws ce get-savings-plans-utilization`
- boto3: `get_savings_plans_utilization` (client `ce`)
- IAM actions: `ce:GetSavingsPlansUtilization`, `aws-portal:ViewBilling`

Request (`GetSavingsPlansUtilizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The time period that you want the usage and costs for. The `Start` date must be within 13 months. The `End` date must be after the `Start` date, and before the current date. Future dates can't be used as an `End` date. |
| `Granularity` | [Granularity](shapes-1.md#granularity) | no |  | The granularity of the Amazon Web Services utilization data for your Savings Plans.<br>The `GetSavingsPlansUtilization` operation supports only `DAILY` and `MONTHLY` granularities.<br>With `MONTHLY`, each result's `TimePeriod` shows a full calendar month, but its amounts include only the days inside the requested `TimePeriod`. If `TimePeriod` doesn't start on the first day of a month, the first result covers only part of that month. The same applies to the last result if `TimePeriod` doesn't end on the first day of a month. For the current month, the result's `End` is the first day without complete data. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  | Filters Savings Plans utilization coverage data for active Savings Plans dimensions. You can filter data with the following dimensions:<br>- `LINKED_ACCOUNT`<br>- `SAVINGS_PLAN_ARN`<br>- `SAVINGS_PLANS_TYPE`<br>- `REGION`<br>- `PAYMENT_OPTION`<br>- `INSTANCE_TYPE_FAMILY`<br>`GetSavingsPlansUtilization` uses the same [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html) object as the other operations. The filter must have one of the following shapes:<br>- A `Dimensions` expression.<br>- A `Not` expression that contains one `Dimensions` expression.<br>- An `And` expression with two or more operands, where each operand has one of the two shapes above.<br>`Or`, `Tags`, and `CostCategories` expressions aren't supported. An `And` expression can't contain another `And`, and a `Not` expression can't contain an `And` or another `Not`.<br>Each dimension can appear only once in the filter, including inside `Not`. To filter on several values of a dimension, put all of the values in one expression. Cost Explorer combines the values in one expression with OR. |
| `SortBy` | [SortDefinition](shapes-2.md#sortdefinition) | no |  | The value that you want to sort the data by.<br>The following values are supported for `Key`:<br>- `UtilizationPercentage`<br>- `TotalCommitment`<br>- `UsedCommitment`<br>- `UnusedCommitment`<br>- `NetSavings`<br>The supported values for `SortOrder` are `ASCENDING` and `DESCENDING`. |

Response (`GetSavingsPlansUtilizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SavingsPlansUtilizationsByTime` | list<[SavingsPlansUtilizationByTime](shapes-1.md#savingsplansutilizationbytime)> |  | The amount of cost/commitment that you used your Savings Plans. You can use it to specify date ranges. |
| `Total` | [SavingsPlansUtilizationAggregates](shapes-1.md#savingsplansutilizationaggregates) |  | The total amount of cost/commitment that you used your Savings Plans, regardless of date ranges. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetSavingsPlansUtilizationDetails`

- Retrieves attribute data along with aggregate utilization and savings data for a given time period. This doesn't support granular or grouped data (daily/monthly) in response. You can't retrieve data by dates in a single response similar to `GetSavingsPlanUtilization`, but you have the option to make multiple calls to `GetSavingsPlanUtilizationDetails` by providing individual dates. You can use `GetDimensionValues` in `SAVINGS_PLANS` to determine the possible dimension values.<br>Note:<br>`GetSavingsPlanUtilizationDetails` internally groups data by `SavingsPlansArn`.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetSavingsPlansUtilizationDetails`
- CLI: `aws ce get-savings-plans-utilization-details`
- boto3: `get_savings_plans_utilization_details` (client `ce`)
- IAM actions: `ce:GetSavingsPlansUtilizationDetails`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetSavingsPlansUtilizationDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The time period that you want the usage and costs for. The `Start` date must be within 13 months. The `End` date must be after the `Start` date.<br>The `End` date is exclusive. If utilization data isn't complete for the whole period, Cost Explorer moves `End` earlier to the first day without complete data, unless `DataType` is only `ATTRIBUTES`. The response `TimePeriod` shows the period used. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  | Filters Savings Plans utilization coverage data for active Savings Plans dimensions. You can filter data with the following dimensions:<br>- `LINKED_ACCOUNT`<br>- `SAVINGS_PLAN_ARN`<br>- `SAVINGS_PLANS_TYPE`<br>- `REGION`<br>- `PAYMENT_OPTION`<br>- `INSTANCE_TYPE_FAMILY`<br>`GetSavingsPlansUtilizationDetails` uses the same [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html) object as the other operations. The filter must have one of the following shapes:<br>- A `Dimensions` expression.<br>- A `Not` expression that contains one `Dimensions` expression.<br>- An `And` expression with two or more operands, where each operand has one of the two shapes above.<br>`Or`, `Tags`, and `CostCategories` expressions aren't supported. An `And` expression can't contain another `And`, and a `Not` expression can't contain an `And` or another `Not`.<br>Each dimension can appear only once in the filter, including inside `Not`. To filter on several values of a dimension, put all of the values in one expression. Cost Explorer combines the values in one expression with OR. |
| `DataType` | list<[SavingsPlansDataType](shapes-1.md#savingsplansdatatype)> | no |  | The data type. |
| `NextToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `MaxResults` | integer | no | range 1.. | The number of items to be returned in a response. The default is `20`, with a minimum value of `1`. |
| `SortBy` | [SortDefinition](shapes-2.md#sortdefinition) | no |  | The value that you want to sort the data by.<br>The following values are supported for `Key`:<br>- `UtilizationPercentage`<br>- `TotalCommitment`<br>- `UsedCommitment`<br>- `UnusedCommitment`<br>- `NetSavings`<br>- `AmortizedRecurringCommitment`<br>- `AmortizedUpfrontCommitment`<br>The supported values for `SortOrder` are `ASCENDING` and `DESCENDING`. |

Response (`GetSavingsPlansUtilizationDetailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SavingsPlansUtilizationDetails` | list<[SavingsPlansUtilizationDetail](shapes-2.md#savingsplansutilizationdetail)> |  | Retrieves a single daily or monthly Savings Plans utilization rate and details for your account. |
| `Total` | [SavingsPlansUtilizationAggregates](shapes-1.md#savingsplansutilizationaggregates) |  | The total Savings Plans utilization for the Savings Plans in this page of results. `Total` covers only the current page, not the whole query. If the response includes a `NextToken`, add `TotalCommitment` and `UsedCommitment` across all pages, and then compute the utilization percentage from those sums. |
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) |  | The time period that the response covers. `End` can be earlier than the `End` date in the request if utilization data isn't complete for the whole period. |
| `NextToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetTags`

- Queries for available tag keys and tag values for a specified period. You can search the tag values for an arbitrary string.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetTags`
- CLI: `aws ce get-tags`
- boto3: `get_tags` (client `ce`)
- IAM actions: `ce:GetTags`, `aws-portal:ViewBilling`

Request (`GetTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchString` | string | no | length 0..1024; pattern `^[\S\s]*$` | The value that you want to search for. |
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The start and end dates for retrieving the dimension values. The start date is inclusive, but the end date is exclusive. For example, if `start` is `2017-01-01` and `end` is `2017-05-01`, then the cost and usage data is retrieved from `2017-01-01` up to and including `2017-04-30` but not including `2017-05-01`. |
| `TagKey` | string | no | length 0..1024; pattern `^[\S\s]*$` | The key of the tag that you want to return values for. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  |  |
| `SortBy` | list<[SortDefinition](shapes-2.md#sortdefinition)> | no |  | The value that you want to sort the data by.<br>The key represents cost and usage metrics. The following values are supported:<br>- `BlendedCost`<br>- `UnblendedCost`<br>- `AmortizedCost`<br>- `NetAmortizedCost`<br>- `NetUnblendedCost`<br>- `UsageQuantity`<br>- `NormalizedUsageAmount`<br>- `BilledCost`<br>- `ContractedCost`<br>- `ListCost`<br>- `PublicEquivalentBilledCost`<br>- `PublicOnDemandCost`<br>The supported values for `SortOrder` are `ASCENDING` and `DESCENDING`.<br>When you use `SortBy`, `NextPageToken` and `SearchString` aren't supported. |
| `BillingViewArn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[-a-zA-Z0-9/:_+=.-@]{1,43}$` | The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API. |
| `MaxResults` | integer | no | range 1.. | The maximum number of objects that are returned for this request. If MaxResults isn't specified with SortBy, the request returns 1000 results as the default value for this parameter. You can use this field only when you specify SortBy in the request. If you specify a nonzero MaxResults without SortBy, the request fails with a `ValidationException`.<br>For `GetTags`, MaxResults has an upper quota of 1000. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Response (`GetTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token for the next set of retrievable results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `Tags` | list<string> |  | The tags that match your request. |
| `ReturnSize` | integer |  | The number of query results that Amazon Web Services returns at a time. |
| `TotalSize` | integer |  | The total number of query results. When you specify `SortBy`, `TotalSize` equals `ReturnSize`: the number of values that Cost Explorer returns after it applies the `MaxResults` limit, not the number of values that match the request. Without `SortBy`, `TotalSize` can be greater than `ReturnSize`. |

Errors: [`BillExpirationException`](shapes-1.md#billexpirationexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RequestChangedException`](shapes-1.md#requestchangedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetUsageForecast`

- Retrieves a forecast for how much Amazon Web Services predicts that you will use over the forecast time period that you select, based on your past usage.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.GetUsageForecast`
- CLI: `aws ce get-usage-forecast`
- boto3: `get_usage_forecast` (client `ce`)
- IAM actions: `ce:GetUsageForecast`, `aws-portal:ViewBilling`

Request (`GetUsageForecastRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The start and end dates of the period that you want to retrieve usage forecast for. The start date is included in the period, but the end date isn't included in the period. For example, if `start` is `2017-01-01` and `end` is `2017-05-01`, then the cost and usage data is retrieved from `2017-01-01` up to and including `2017-04-30` but not including `2017-05-01`. The start date must be equal to or later than the current date to avoid a validation error. |
| `Metric` | [Metric](shapes-1.md#metric) | yes |  | Which metric Cost Explorer uses to create your forecast.<br>Valid values for a `GetUsageForecast` call are the following:<br>- USAGE_QUANTITY<br>- NORMALIZED_USAGE_AMOUNT |
| `Granularity` | [Granularity](shapes-1.md#granularity) | yes |  | How granular you want the forecast to be. You can get 3 months of `DAILY` forecasts or 18 months of `MONTHLY` forecasts.<br>The `GetUsageForecast` operation supports only `DAILY` and `MONTHLY` granularities. |
| `Filter` | [Expression](shapes-2.md#expression) | no |  | The filters that you want to use to filter your forecast. The `GetUsageForecast` API supports filtering by the following dimensions:<br>- `AZ`<br>- `INSTANCE_TYPE`<br>- `LINKED_ACCOUNT`<br>- `LINKED_ACCOUNT_NAME`<br>- `OPERATION`<br>- `PURCHASE_TYPE`<br>- `REGION`<br>- `SERVICE`<br>- `USAGE_TYPE`<br>- `USAGE_TYPE_GROUP`<br>- `RECORD_TYPE`<br>- `OPERATING_SYSTEM`<br>- `TENANCY`<br>- `SCOPE`<br>- `PLATFORM`<br>- `SUBSCRIPTION_ID`<br>- `LEGAL_ENTITY_NAME`<br>- `DEPLOYMENT_OPTION`<br>- `DATABASE_ENGINE`<br>- `INSTANCE_TYPE_FAMILY`<br>- `BILLING_ENTITY`<br>- `RESERVATION_ID`<br>- `SAVINGS_PLAN_ARN` |
| `BillingViewArn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[-a-zA-Z0-9/:_+=.-@]{1,43}$` | The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API. |
| `PredictionIntervalLevel` | integer | no | range 51..99 | Amazon Web Services Cost Explorer always returns the mean forecast as a single point. You can request a prediction interval around the mean by specifying a confidence level. The higher the confidence level, the more confident Cost Explorer is about the actual value falling in the prediction interval. Higher confidence levels result in wider prediction intervals. |

Response (`GetUsageForecastResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Total` | [MetricValue](shapes-1.md#metricvalue) |  | How much you're forecasted to use over the forecast period. |
| `ForecastResultsByTime` | list<[ForecastResult](shapes-1.md#forecastresult)> |  | The forecasts for your query, in order. For `DAILY` forecasts, this is a list of days. For `MONTHLY` forecasts, this is a list of months. |

Errors: [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnresolvableUsageUnitException`](shapes-2.md#unresolvableusageunitexception)

### `ListCommitmentPurchaseAnalyses`

- Lists the commitment purchase analyses for your account.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.ListCommitmentPurchaseAnalyses`
- CLI: `aws ce list-commitment-purchase-analyses`
- boto3: `list_commitment_purchase_analyses` (client `ce`)
- IAM actions: `ce:ListCommitmentPurchaseAnalyses`
- Paginated: inputToken `NextPageToken`, outputToken `NextPageToken`, items `AnalysisSummaryList`, pageSize `PageSize`

Request (`ListCommitmentPurchaseAnalysesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnalysisStatus` | [AnalysisStatus](shapes-1.md#analysisstatus) | no |  | The status of the analysis. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |
| `PageSize` | integer | no | range 0..600; model default `0` | The number of analyses that you want returned in a single response object. |
| `AnalysisIds` | list<string> | no | length 0..600 | The analysis IDs associated with the commitment purchase analyses. |

Response (`ListCommitmentPurchaseAnalysesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnalysisSummaryList` | list<[AnalysisSummary](shapes-2.md#analysissummary)> |  | The list of analyses. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListCostAllocationTagBackfillHistory`

- Retrieves a list of your historical cost allocation tag backfill requests, starting with the most recent request.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.ListCostAllocationTagBackfillHistory`
- CLI: `aws ce list-cost-allocation-tag-backfill-history`
- boto3: `list_cost_allocation_tag_backfill_history` (client `ce`)
- IAM actions: `ce:ListCostAllocationTagBackfillHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BackfillRequests`, pageSize `MaxResults`

Request (`ListCostAllocationTagBackfillHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of objects that are returned for this request. |

Response (`ListCostAllocationTagBackfillHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BackfillRequests` | list<[CostAllocationTagBackfillRequest](shapes-1.md#costallocationtagbackfillrequest)> | length 0..1000 | The list of historical cost allocation tag backfill requests. |
| `NextToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListCostAllocationTags`

- Lists cost allocation tags. All inputs in the API are optional and serve as filters. By default, the operation returns all cost allocation tags.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.ListCostAllocationTags`
- CLI: `aws ce list-cost-allocation-tags`
- boto3: `list_cost_allocation_tags` (client `ce`)
- IAM actions: `ce:ListCostAllocationTags`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CostAllocationTags`, pageSize `MaxResults`

Request (`ListCostAllocationTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [CostAllocationTagStatus](shapes-1.md#costallocationtagstatus) | no |  | The status of cost allocation tag keys that are returned for this request. |
| `TagKeys` | list<string> | no | length 1..100 | The request returns only the cost allocation tag keys in this list. Each key must match exactly, including case and any prefix. List each key only once. Otherwise, the request fails with a `ValidationException`. |
| `Type` | [CostAllocationTagType](shapes-1.md#costallocationtagtype) | no |  | The request returns only `CostAllocationTag` objects of this type. The tag type depends on the key:<br>AWSGenerated<br>The key starts with `aws:`. Amazon Web Services defines and applies these tags to supported Amazon Web Services resources for cost allocation purposes.<br>UserDefined<br>The key doesn't start with `aws:`. |
| `NextToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of objects that are returned for this request. By default, the request returns 100 results. |

Response (`ListCostAllocationTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CostAllocationTags` | list<[CostAllocationTag](shapes-1.md#costallocationtag)> | length 0..100 | A list of cost allocation tags that includes the detailed metadata for each one. |
| `NextToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListCostCategoryDefinitions`

- Returns the name, Amazon Resource Name (ARN), `NumberOfRules` and effective dates of all cost categories defined in the account. You have the option to use `EffectiveOn` and `SupportedResourceTypes` to return a list of cost categories that were active on a specific date. If there is no `EffectiveOn` specified, you’ll see cost categories that are effective on the current date. If cost category is still effective, `EffectiveEnd` is omitted in the response. `ListCostCategoryDefinitions` supports pagination. The request can have a `MaxResults` range up to 100.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.ListCostCategoryDefinitions`
- CLI: `aws ce list-cost-category-definitions`
- boto3: `list_cost_category_definitions` (client `ce`)
- IAM actions: `ce:ListCostCategoryDefinitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CostCategoryReferences`, pageSize `MaxResults`

Request (`ListCostCategoryDefinitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EffectiveOn` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The date when the cost category was effective. |
| `NextToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `MaxResults` | integer | no | range 1..100 | The number of entries a paginated response contains. The default is 100. To get the next page of results, use `NextToken`. |
| `SupportedResourceTypes` | list<string> | no | length 0..5 | Filter cost category definitions that are supported by given resource types based on the latest version. If the filter is present, the result only includes Cost Categories that supports input resource type. If the filter isn't provided, no filtering is applied. The valid values are `billing:rispgroupsharing`, `billing:billingview`, `billing:creditsharing`, `billing:benefitlevelsharing`, and `billing:benefitgroupsharing`. |

Response (`ListCostCategoryDefinitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CostCategoryReferences` | list<[CostCategoryReference](shapes-1.md#costcategoryreference)> |  | A reference to a cost category that contains enough information to identify the Cost Category. |
| `NextToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListCostCategoryResourceAssociations`

- Returns resource associations of all cost categories defined in the account. You have the option to use `CostCategoryArn` to get the association for a specific cost category. For benefit level sharing, the resource ARN is `arn:aws:billing::<accountId>:benefitlevelsharing/<ri|sp>/<benefitId>/<prioritized|restricted>` or `arn:aws:billing::<payerAccountId>:benefitlevelsharing/credit/<creditId>`. For a Reserved Instance, `<accountId>` is the management account. For a Savings Plan, it's the account that owns the Savings Plan. For benefit group sharing, the resource ARN is `arn:aws:billing::<payerAccountId>:benefitgroupsharing/<risp|credit>/<payerAccountId>`. `ListCostCategoryResourceAssociations` supports pagination. The request can have a `MaxResults` range up to 100.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.ListCostCategoryResourceAssociations`
- CLI: `aws ce list-cost-category-resource-associations`
- boto3: `list_cost_category_resource_associations` (client `ce`)
- IAM actions: `ce:ListCostCategoryResourceAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CostCategoryResourceAssociations`, pageSize `MaxResults`

Request (`ListCostCategoryResourceAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CostCategoryArn` | string | no | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for your cost category. |
| `NextToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |
| `MaxResults` | integer | no | range 1..100 | The number of entries a paginated response contains. The default is 100. To get the next page of results, use `NextToken`. |

Response (`ListCostCategoryResourceAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CostCategoryResourceAssociations` | list<[CostCategoryResourceAssociation](shapes-1.md#costcategoryresourceassociation)> |  | A reference to a cost category association that contains information on an associated resource. |
| `NextToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListSavingsPlansPurchaseRecommendationGeneration`

- Retrieves a list of your historical recommendation generations within the past 30 days.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.ListSavingsPlansPurchaseRecommendationGeneration`
- CLI: `aws ce list-savings-plans-purchase-recommendation-generation`
- boto3: `list_savings_plans_purchase_recommendation_generation` (client `ce`)
- IAM actions: `ce:ListSavingsPlansPurchaseRecommendationGeneration`
- Paginated: inputToken `NextPageToken`, outputToken `NextPageToken`, items `GenerationSummaryList`, pageSize `PageSize`

Request (`ListSavingsPlansPurchaseRecommendationGenerationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GenerationStatus` | [GenerationStatus](shapes-1.md#generationstatus) | no |  | The status of the recommendation generation. |
| `RecommendationIds` | list<string> | no |  | The IDs for each specific recommendation. |
| `PageSize` | integer | no | range 0..6000; model default `0` | The number of recommendations that you want returned in a single response object. |
| `NextPageToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |

Response (`ListSavingsPlansPurchaseRecommendationGenerationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GenerationSummaryList` | list<[GenerationSummary](shapes-1.md#generationsummary)> |  | The list of historical recommendation generations. |
| `NextPageToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListTagsForResource`

- Returns a list of resource tags associated with the resource specified by the Amazon Resource Name (ARN).
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.ListTagsForResource`
- CLI: `aws ce list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `ce`)
- IAM actions: `ce:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) of the resource. For a list of supported resources, see [ResourceTag](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ResourceTag.html). |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | length 0..200 | A list of tag key value pairs that are associated with the resource. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ProvideAnomalyFeedback`

- Modifies the feedback property of a given cost anomaly.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.ProvideAnomalyFeedback`
- CLI: `aws ce provide-anomaly-feedback`
- boto3: `provide_anomaly_feedback` (client `ce`)
- IAM actions: `ce:ProvideAnomalyFeedback`

Request (`ProvideAnomalyFeedbackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnomalyId` | string | yes | length 0..1024; pattern `^[\S\s]*$` | A cost anomaly ID. |
| `Feedback` | [AnomalyFeedbackType](shapes-1.md#anomalyfeedbacktype) | yes |  | Describes whether the cost anomaly was a planned activity or you considered it an anomaly. |

Response (`ProvideAnomalyFeedbackResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnomalyId` | string | length 0..1024; pattern `^[\S\s]*$` | The ID of the modified cost anomaly. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `StartCommitmentPurchaseAnalysis`

- Specifies the parameters of a planned commitment purchase and starts the generation of the analysis. This enables you to estimate the cost, coverage, and utilization impact of your planned commitment purchases.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.StartCommitmentPurchaseAnalysis`
- CLI: `aws ce start-commitment-purchase-analysis`
- boto3: `start_commitment_purchase_analysis` (client `ce`)
- IAM actions: `ce:StartCommitmentPurchaseAnalysis`

Request (`StartCommitmentPurchaseAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommitmentPurchaseAnalysisConfiguration` | [CommitmentPurchaseAnalysisConfiguration](shapes-2.md#commitmentpurchaseanalysisconfiguration) | yes |  | The configuration for the commitment purchase analysis. |

Response (`StartCommitmentPurchaseAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnalysisId` | string | length 36..36; pattern `^[\S\s]{8}-[\S\s]{4}-[\S\s]{4}-[\S\s]{4}-[\S\s]{12}$` | The analysis ID that's associated with the commitment purchase analysis. |
| `AnalysisStartedTime` | string | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The start time of the analysis. |
| `EstimatedCompletionTime` | string | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The estimated time for when the analysis will complete. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`GenerationExistsException`](shapes-1.md#generationexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception)

### `StartCostAllocationTagBackfill`

- Backfills the activation status (either `active` or `inactive`) of all tag keys from `BackfillFrom` up to the time that you make this request, so that cost data for those months uses each tag key's current status. You can request a backfill once every 24 hours, and only when no other backfill is in progress. Otherwise, the request fails with a `BackfillLimitExceededException`.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.StartCostAllocationTagBackfill`
- CLI: `aws ce start-cost-allocation-tag-backfill`
- boto3: `start_cost_allocation_tag_backfill` (client `ce`)
- IAM actions: `ce:StartCostAllocationTagBackfill`

Request (`StartCostAllocationTagBackfillRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackfillFrom` | string | yes | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The date you want the backfill to start from. The date must be the first day of a month at 00:00:00 UTC, for example `2024-02-01T00:00:00Z`. You can choose the current month or any of the previous 12 months. You can't choose a future month. |

Response (`StartCostAllocationTagBackfillResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BackfillRequest` | [CostAllocationTagBackfillRequest](shapes-1.md#costallocationtagbackfillrequest) |  | An object containing detailed metadata of your new backfill request. |

Errors: [`BackfillLimitExceededException`](shapes-1.md#backfilllimitexceededexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `StartSavingsPlansPurchaseRecommendationGeneration`

- Requests a Savings Plans recommendation generation. This enables you to calculate a fresh set of Savings Plans recommendations that takes your latest usage data and current Savings Plans inventory into account. You can refresh Savings Plans recommendations up to three times daily for a consolidated billing family.<br>Note:<br>`StartSavingsPlansPurchaseRecommendationGeneration` has no request syntax because no input parameters are needed to support this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.StartSavingsPlansPurchaseRecommendationGeneration`
- CLI: `aws ce start-savings-plans-purchase-recommendation-generation`
- boto3: `start_savings_plans_purchase_recommendation_generation` (client `ce`)
- IAM actions: `ce:StartSavingsPlansPurchaseRecommendationGeneration`

Request (`StartSavingsPlansPurchaseRecommendationGenerationRequest`):

(no members)

Response (`StartSavingsPlansPurchaseRecommendationGenerationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecommendationId` | string | length 36..36; pattern `^[\S\s]{8}-[\S\s]{4}-[\S\s]{4}-[\S\s]{4}-[\S\s]{12}$` | The ID for this specific recommendation. |
| `GenerationStartedTime` | string | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The start time of the recommendation generation. |
| `EstimatedCompletionTime` | string | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The estimated time for when the recommendation generation will complete. |

Errors: [`DataUnavailableException`](shapes-1.md#dataunavailableexception), [`GenerationExistsException`](shapes-1.md#generationexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception)

### `TagResource`

- An API operation for adding one or more tags (key-value pairs) to a resource.<br>You can use the `TagResource` operation with a resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value you specify replaces the previous value for that tag.<br>Although the maximum number of array members is 200, user-tag maximum is 50. The remaining are reserved for Amazon Web Services use.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.TagResource`
- CLI: `aws ce tag-resource`
- boto3: `tag_resource` (client `ce`)
- IAM actions: `ce:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) of the resource. For a list of supported resources, see [ResourceTag](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ResourceTag.html). |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | yes | length 0..200 | A list of tag key-value pairs to be added to the resource.<br>Each tag consists of a key and a value, and each key must be unique for the resource. The following restrictions apply to resource tags:<br>- Although the maximum number of array members is 200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for Amazon Web Services use<br>- The maximum length of a key is 128 characters<br>- The maximum length of a value is 256 characters<br>- Keys and values can only contain alphanumeric characters, spaces, and any of the following: `_.:/=+@-`<br>- Keys and values are case sensitive<br>- Keys and values are trimmed for any leading or trailing whitespaces<br>- Don’t use `aws:` as a prefix for your keys. This prefix is reserved for Amazon Web Services use |

Response (`TagResourceResponse`):

(no members)

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `UntagResource`

- Removes one or more tags from a resource. Specify only tag keys in your request. Don't specify the value.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.UntagResource`
- CLI: `aws ce untag-resource`
- boto3: `untag_resource` (client `ce`)
- IAM actions: `ce:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) of the resource. For a list of supported resources, see [ResourceTag](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ResourceTag.html). |
| `ResourceTagKeys` | list<string> | yes | length 0..200 | A list of tag keys associated with tags that need to be removed from the resource. If you specify a tag key that doesn't exist, it's ignored. Although the maximum number of array members is 200, user-tag maximum is 50. The remaining are reserved for Amazon Web Services use. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateAnomalyMonitor`

- Updates an existing cost anomaly monitor. The changes made are applied going forward, and doesn't change anomalies detected in the past.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.UpdateAnomalyMonitor`
- CLI: `aws ce update-anomaly-monitor`
- boto3: `update_anomaly_monitor` (client `ce`)
- IAM actions: `ce:UpdateAnomalyMonitor`

Request (`UpdateAnomalyMonitorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorArn` | string | yes | length 0..1024; pattern `^[\S\s]*$` | Cost anomaly monitor Amazon Resource Names (ARNs). |
| `MonitorName` | string | no | length 0..1024; pattern `^[\S\s]*$` | The new name for the cost anomaly monitor. |

Response (`UpdateAnomalyMonitorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitorArn` | string | length 0..1024; pattern `^[\S\s]*$` | A cost anomaly monitor ARN. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnknownMonitorException`](shapes-2.md#unknownmonitorexception)

### `UpdateAnomalySubscription`

- Updates an existing cost anomaly subscription. Specify the fields that you want to update. Omitted fields are unchanged.<br>Note:<br>The JSON below describes the generic construct for each type. See [Request Parameters](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_UpdateAnomalySubscription.html#API_UpdateAnomalySubscription_RequestParameters) for possible values as they apply to `AnomalySubscription`.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.UpdateAnomalySubscription`
- CLI: `aws ce update-anomaly-subscription`
- boto3: `update_anomaly_subscription` (client `ce`)
- IAM actions: `ce:UpdateAnomalySubscription`

Request (`UpdateAnomalySubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionArn` | string | yes | length 0..1024; pattern `^[\S\s]*$` | A cost anomaly subscription Amazon Resource Name (ARN). |
| `Threshold` | double | no | range 0.0..; deprecated: Threshold has been deprecated in favor of ThresholdExpression | (deprecated)<br>The update to the threshold value for receiving notifications.<br>This field has been deprecated. To update a threshold, use ThresholdExpression. Continued use of Threshold will be treated as shorthand syntax for a ThresholdExpression.<br>You can specify either Threshold or ThresholdExpression, but not both. |
| `Frequency` | [AnomalySubscriptionFrequency](shapes-1.md#anomalysubscriptionfrequency) | no |  | The update to the frequency value that subscribers receive notifications. |
| `MonitorArnList` | list<string> | no |  | A list of cost anomaly monitor ARNs. |
| `Subscribers` | list<[Subscriber](shapes-2.md#subscriber)> | no |  | The update to the subscriber list. |
| `SubscriptionName` | string | no | length 0..1024; pattern `^[\S\s]*$` | The new name of the subscription. |
| `ThresholdExpression` | [Expression](shapes-2.md#expression) | no |  | The update to the [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html) object used to specify the anomalies that you want to generate alerts for. This supports dimensions and nested expressions. The supported dimensions are `ANOMALY_TOTAL_IMPACT_ABSOLUTE` and `ANOMALY_TOTAL_IMPACT_PERCENTAGE`, corresponding to an anomaly’s TotalImpact and TotalImpactPercentage, respectively (see [Impact](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Impact.html) for more details). The supported nested expression types are `AND` and `OR`. The match option `GREATER_THAN_OR_EQUAL` is required. Values must be numbers between 0 and 10,000,000,000 in string format.<br>You can specify either Threshold or ThresholdExpression, but not both.<br>The following are examples of valid ThresholdExpressions:<br>- Absolute threshold: `{ "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_ABSOLUTE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }`<br>- Percentage threshold: `{ "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_PERCENTAGE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }`<br>- `AND` two thresholds together: `{ "And": [ { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_ABSOLUTE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }, { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_PERCENTAGE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } } ] }`<br>- `OR` two thresholds together: `{ "Or": [ { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_ABSOLUTE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }, { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_PERCENTAGE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } } ] }` |

Response (`UpdateAnomalySubscriptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubscriptionArn` | string | length 0..1024; pattern `^[\S\s]*$` | A cost anomaly subscription ARN. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnknownMonitorException`](shapes-2.md#unknownmonitorexception), [`UnknownSubscriptionException`](shapes-2.md#unknownsubscriptionexception)

### `UpdateCostAllocationTagsStatus`

- Updates status for cost allocation tags in bulk, with maximum batch size of 20. If the tag status that's updated is the same as the existing tag status, the request doesn't fail. Instead, it doesn't change the tag status (for example, activating the active tag). If some tag keys in the request don't exist, the operation updates the other tag keys and returns an entry in `Errors` for each missing key.<br>If none of the tag keys exist, the request fails with a `ValidationException`. Check that the tag keys exist, then try again. If the update would take your account over its quota of active cost allocation tag keys, the request fails with a `ValidationException`. In that case, the request doesn't change the status of any tag key. You can't include the same tag key more than once in a request.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.UpdateCostAllocationTagsStatus`
- CLI: `aws ce update-cost-allocation-tags-status`
- boto3: `update_cost_allocation_tags_status` (client `ce`)
- IAM actions: `ce:UpdateCostAllocationTagsStatus`, `aws-portal:ModifyBilling`

Request (`UpdateCostAllocationTagsStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CostAllocationTagsStatus` | list<[CostAllocationTagStatusEntry](shapes-1.md#costallocationtagstatusentry)> | yes | length 1..20 | The list of `CostAllocationTagStatusEntry` objects that are used to update cost allocation tags status for this request. |

Response (`UpdateCostAllocationTagsStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Errors` | list<[UpdateCostAllocationTagsStatusError](shapes-2.md#updatecostallocationtagsstatuserror)> | length 0..20 | A list of `UpdateCostAllocationTagsStatusError` objects with error details about each cost allocation tag that can't be updated. If there's no failure, an empty array returns. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `UpdateCostCategoryDefinition`

- Updates an existing cost category. Changes apply from `EffectiveStart`, or from the first day of the current month if you don't specify it. To apply changes to earlier months, set `EffectiveStart` to the first day of a month in the previous 12 months.
- HTTP: `POST /` with `X-Amz-Target: AWSInsightsIndexService.UpdateCostCategoryDefinition`
- CLI: `aws ce update-cost-category-definition`
- boto3: `update_cost_category_definition` (client `ce`)
- IAM actions: `ce:UpdateCostCategoryDefinition`

Request (`UpdateCostCategoryDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CostCategoryArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for your cost category. |
| `EffectiveStart` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The cost category's effective start date. It can only be a billing start date (first day of the month). If the date isn't provided, it's the first day of the current month. Dates can't be before the previous twelve months, or in the future. |
| `RuleVersion` | [CostCategoryRuleVersion](shapes-1.md#costcategoryruleversion) | yes |  |  |
| `Rules` | list<[CostCategoryRule](shapes-2.md#costcategoryrule)> | yes | length 1..500 | The `Expression` object used to categorize costs. For more information, see [CostCategoryRule](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategoryRule.html). |
| `DefaultValue` | string | no | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` |  |
| `SplitChargeRules` | list<[CostCategorySplitChargeRule](shapes-1.md#costcategorysplitchargerule)> | no | length 1..10 | The split charge rules used to allocate your charges between your cost category values. |

Response (`UpdateCostCategoryDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CostCategoryArn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for your cost category. |
| `EffectiveStart` | string | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The cost category's effective start date. It can only be a billing start date (first day of the month). |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cost-explorer/service/2017-10-25/cost-explorer-2017-10-25.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `UpdateAnomalySubscription`: `Threshold` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Threshold has been deprecated in favor of ThresholdExpression").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ce.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/ce/2017-10-25/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ce/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

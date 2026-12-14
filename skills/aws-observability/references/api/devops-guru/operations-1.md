---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-guru/service/2020-12-01/devops-guru-2020-12-01.json
---

# Amazon DevOps Guru operations (devops-guru)

## Signature / Usage

Operations of `devops-guru` (sdkId `DevOps Guru`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddNotificationChannel`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /channels HTTP/1.1
```

## Options / Props

### `AddNotificationChannel`

- Adds a notification channel to DevOps Guru. A notification channel is used to notify you about important DevOps Guru events, such as when an insight is generated.<br>If you use an Amazon SNS topic in another account, you must attach a policy to it that grants DevOps Guru permission to send it notifications. DevOps Guru adds the required policy on your behalf to send notifications using Amazon SNS in your account. DevOps Guru only supports standard SNS topics. For more information, see [Permissions for Amazon SNS topics](https://docs.aws.amazon.com/devops-guru/latest/userguide/sns-required-permissions.html).<br>If you use an Amazon SNS topic that is encrypted by an Amazon Web Services Key Management Service customer-managed key (CMK), then you must add permissions to the CMK. For more information, see [Permissions for Amazon Web Services KMS–encrypted Amazon SNS topics](https://docs.aws.amazon.com/devops-guru/latest/userguide/sns-kms-permissions.html).
- HTTP: `PUT /channels` (success 200)
- CLI: `aws devops-guru add-notification-channel`
- boto3: `add_notification_channel` (client `devops-guru`)
- IAM actions: `devops-guru:AddNotificationChannel`

Request (`AddNotificationChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Config` | [NotificationChannelConfig](shapes-1.md#notificationchannelconfig) | body | yes |  | A `NotificationChannelConfig` object that specifies what type of notification channel to add. The one supported notification channel is Amazon Simple Notification Service (Amazon SNS). |

Response (`AddNotificationChannelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the added notification channel. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteInsight`

- Deletes the insight along with the associated anomalies, events and recommendations.
- HTTP: `DELETE /insights/{Id}` (success 200)
- CLI: `aws devops-guru delete-insight`
- boto3: `delete_insight` (client `devops-guru`)
- IAM actions: `devops-guru:DeleteInsight`

Request (`DeleteInsightRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..100; pattern `^[\w-]*$` | The ID of the insight. |

Response (`DeleteInsightResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeAccountHealth`

- Returns the number of open reactive insights, the number of open proactive insights, and the number of metrics analyzed in your Amazon Web Services account. Use these numbers to gauge the health of operations in your Amazon Web Services account.
- HTTP: `GET /accounts/health` (success 200)
- CLI: `aws devops-guru describe-account-health`
- boto3: `describe_account_health` (client `devops-guru`)
- IAM actions: `devops-guru:DescribeAccountHealth`

Request (`DescribeAccountHealthRequest`):

(no members)

Response (`DescribeAccountHealthResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OpenReactiveInsights` | integer | body | model default `0` | An integer that specifies the number of open reactive insights in your Amazon Web Services account. |
| `OpenProactiveInsights` | integer | body | model default `0` | An integer that specifies the number of open proactive insights in your Amazon Web Services account. |
| `MetricsAnalyzed` | integer | body | model default `0` | An integer that specifies the number of metrics that have been analyzed in your Amazon Web Services account. |
| `ResourceHours` | long | body |  | The number of Amazon DevOps Guru resource analysis hours billed to the current Amazon Web Services account in the last hour. |
| `AnalyzedResourceCount` | long | body |  | Number of resources that DevOps Guru is monitoring in your Amazon Web Services account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeAccountOverview`

- For the time range passed in, returns the number of open reactive insight that were created, the number of open proactive insights that were created, and the Mean Time to Recover (MTTR) for all closed reactive insights.
- HTTP: `POST /accounts/overview` (success 200)
- CLI: `aws devops-guru describe-account-overview`
- boto3: `describe_account_overview` (client `devops-guru`)
- IAM actions: `devops-guru:DescribeAccountOverview`

Request (`DescribeAccountOverviewRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FromTime` | timestamp | body | yes |  | The start of the time range passed in. The start time granularity is at the day level. The floor of the start time is used. Returned information occurred after this day. |
| `ToTime` | timestamp | body | no |  | The end of the time range passed in. The start time granularity is at the day level. The floor of the start time is used. Returned information occurred before this day. If this is not specified, then the current day is used. |

Response (`DescribeAccountOverviewResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReactiveInsights` | integer | body | model default `0` | An integer that specifies the number of open reactive insights in your Amazon Web Services account that were created during the time range passed in. |
| `ProactiveInsights` | integer | body | model default `0` | An integer that specifies the number of open proactive insights in your Amazon Web Services account that were created during the time range passed in. |
| `MeanTimeToRecoverInMilliseconds` | long | body |  | The Mean Time to Recover (MTTR) for all closed insights that were created during the time range passed in. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeAnomaly`

- Returns details about an anomaly that you specify using its ID.
- HTTP: `GET /anomalies/{Id}` (success 200)
- CLI: `aws devops-guru describe-anomaly`
- boto3: `describe_anomaly` (client `devops-guru`)
- IAM actions: `devops-guru:DescribeAnomaly`

Request (`DescribeAnomalyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..100; pattern `^[\w~.-]*$` | The ID of the anomaly. |
| `AccountId` | string | query `AccountId` | no | length 12..12; pattern `^\d{12}$` | The ID of the member account. |

Response (`DescribeAnomalyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProactiveAnomaly` | [ProactiveAnomaly](shapes-1.md#proactiveanomaly) | body |  | A `ProactiveAnomaly` object that represents the requested anomaly. |
| `ReactiveAnomaly` | [ReactiveAnomaly](shapes-1.md#reactiveanomaly) | body |  | A `ReactiveAnomaly` object that represents the requested anomaly. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeEventSourcesConfig`

- Returns the integration status of services that are integrated with DevOps Guru as Consumer via EventBridge. The one service that can be integrated with DevOps Guru is Amazon CodeGuru Profiler, which can produce proactive recommendations which can be stored and viewed in DevOps Guru.
- HTTP: `POST /event-sources` (success 200)
- CLI: `aws devops-guru describe-event-sources-config`
- boto3: `describe_event_sources_config` (client `devops-guru`)
- IAM actions: `devops-guru:DescribeEventSourcesConfig`

Request (`DescribeEventSourcesConfigRequest`):

(no members)

Response (`DescribeEventSourcesConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EventSources` | [EventSourcesConfig](shapes-1.md#eventsourcesconfig) | body |  | Lists the event sources in the configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeFeedback`

- Returns the most recent feedback submitted in the current Amazon Web Services account and Region.
- HTTP: `POST /feedback` (success 200)
- CLI: `aws devops-guru describe-feedback`
- boto3: `describe_feedback` (client `devops-guru`)
- IAM actions: `devops-guru:DescribeFeedback`

Request (`DescribeFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightId` | string | body | no | length 1..100; pattern `^[\w-]*$` | The ID of the insight for which the feedback was provided. |

Response (`DescribeFeedbackResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InsightFeedback` | [InsightFeedback](shapes-1.md#insightfeedback) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeInsight`

- Returns details about an insight that you specify using its ID.
- HTTP: `GET /insights/{Id}` (success 200)
- CLI: `aws devops-guru describe-insight`
- boto3: `describe_insight` (client `devops-guru`)
- IAM actions: `devops-guru:DescribeInsight`

Request (`DescribeInsightRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..100; pattern `^[\w-]*$` | The ID of the insight. |
| `AccountId` | string | query `AccountId` | no | length 12..12; pattern `^\d{12}$` | The ID of the member account in the organization. |

Response (`DescribeInsightResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProactiveInsight` | [ProactiveInsight](shapes-1.md#proactiveinsight) | body |  | A `ProactiveInsight` object that represents the requested insight. |
| `ReactiveInsight` | [ReactiveInsight](shapes-1.md#reactiveinsight) | body |  | A `ReactiveInsight` object that represents the requested insight. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeOrganizationHealth`

- Returns active insights, predictive insights, and resource hours analyzed in last hour.
- HTTP: `POST /organization/health` (success 200)
- CLI: `aws devops-guru describe-organization-health`
- boto3: `describe_organization_health` (client `devops-guru`)
- IAM actions: `devops-guru:DescribeOrganizationHealth`

Request (`DescribeOrganizationHealthRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIds` | list<string> | body | no | length 0..5 | The ID of the Amazon Web Services account. |
| `OrganizationalUnitIds` | list<string> | body | no | length 0..5 | The ID of the organizational unit. |

Response (`DescribeOrganizationHealthResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OpenReactiveInsights` | integer | body | model default `0` | An integer that specifies the number of open reactive insights in your Amazon Web Services account. |
| `OpenProactiveInsights` | integer | body | model default `0` | An integer that specifies the number of open proactive insights in your Amazon Web Services account. |
| `MetricsAnalyzed` | integer | body | model default `0` | An integer that specifies the number of metrics that have been analyzed in your organization. |
| `ResourceHours` | long | body |  | The number of Amazon DevOps Guru resource analysis hours billed to the current Amazon Web Services account in the last hour. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeOrganizationOverview`

- Returns an overview of your organization's history based on the specified time range. The overview includes the total reactive and proactive insights.
- HTTP: `POST /organization/overview` (success 200)
- CLI: `aws devops-guru describe-organization-overview`
- boto3: `describe_organization_overview` (client `devops-guru`)
- IAM actions: `devops-guru:DescribeOrganizationOverview`

Request (`DescribeOrganizationOverviewRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FromTime` | timestamp | body | yes |  | The start of the time range passed in. The start time granularity is at the day level. The floor of the start time is used. Returned information occurred after this day. |
| `ToTime` | timestamp | body | no |  | The end of the time range passed in. The start time granularity is at the day level. The floor of the start time is used. Returned information occurred before this day. If this is not specified, then the current day is used. |
| `AccountIds` | list<string> | body | no | length 0..5 | The ID of the Amazon Web Services account. |
| `OrganizationalUnitIds` | list<string> | body | no | length 0..5 | The ID of the organizational unit. |

Response (`DescribeOrganizationOverviewResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReactiveInsights` | integer | body | model default `0` | An integer that specifies the number of open reactive insights in your Amazon Web Services account. |
| `ProactiveInsights` | integer | body | model default `0` | An integer that specifies the number of open proactive insights in your Amazon Web Services account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeOrganizationResourceCollectionHealth`

- Provides an overview of your system's health. If additional member accounts are part of your organization, you can filter those accounts using the `AccountIds` field.
- HTTP: `POST /organization/health/resource-collection` (success 200)
- CLI: `aws devops-guru describe-organization-resource-collection-health`
- boto3: `describe_organization_resource_collection_health` (client `devops-guru`)
- IAM actions: `devops-guru:DescribeOrganizationResourceCollectionHealth`
- Paginated: inputToken `NextToken`, outputToken `NextToken`

Request (`DescribeOrganizationResourceCollectionHealthRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `OrganizationResourceCollectionType` | [OrganizationResourceCollectionType](shapes-1.md#organizationresourcecollectiontype) | body | yes |  | An Amazon Web Services resource collection type. This type specifies how analyzed Amazon Web Services resources are defined. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag key. You can specify up to 500 Amazon Web Services CloudFormation stacks. |
| `AccountIds` | list<string> | body | no | length 0..5 | The ID of the Amazon Web Services account. |
| `OrganizationalUnitIds` | list<string> | body | no | length 0..5 | The ID of the organizational unit. |
| `NextToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |
| `MaxResults` | integer | body | no | range 1..500 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |

Response (`DescribeOrganizationResourceCollectionHealthResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CloudFormation` | list<[CloudFormationHealth](shapes-1.md#cloudformationhealth)> | body |  | The returned `CloudFormationHealthOverview` object that contains an `InsightHealthOverview` object with the requested system health information. |
| `Service` | list<[ServiceHealth](shapes-1.md#servicehealth)> | body |  | An array of `ServiceHealth` objects that describes the health of the Amazon Web Services services associated with the resources in the collection. |
| `Account` | list<[AccountHealth](shapes-1.md#accounthealth)> | body |  | The name of the organization's account. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |
| `Tags` | list<[TagHealth](shapes-1.md#taghealth)> | body |  | Tags help you identify and organize your Amazon Web Services resources. Many Amazon Web Services services support tagging, so you can assign the same tag to resources from different services to indicate that the resources are related. For example, you can assign the same tag to an Amazon DynamoDB table resource that you assign to an Lambda function. For more information about using tags, see the [Tagging best practices](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html) whitepaper.<br>Each Amazon Web Services tag has two parts.<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case-sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive.<br>Together these are known as key-value pairs.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeResourceCollectionHealth`

- Returns the number of open proactive insights, open reactive insights, and the Mean Time to Recover (MTTR) for all closed insights in resource collections in your account. You specify the type of Amazon Web Services resources collection. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag key. You can specify up to 500 Amazon Web Services CloudFormation stacks.
- HTTP: `GET /accounts/health/resource-collection/{ResourceCollectionType}` (success 200)
- CLI: `aws devops-guru describe-resource-collection-health`
- boto3: `describe_resource_collection_health` (client `devops-guru`)
- IAM actions: `devops-guru:DescribeResourceCollectionHealth`
- Paginated: inputToken `NextToken`, outputToken `NextToken`

Request (`DescribeResourceCollectionHealthRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceCollectionType` | [ResourceCollectionType](shapes-1.md#resourcecollectiontype) | uri | yes |  | An Amazon Web Services resource collection type. This type specifies how analyzed Amazon Web Services resources are defined. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag key. You can specify up to 500 Amazon Web Services CloudFormation stacks. |
| `NextToken` | string | query `NextToken` | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |

Response (`DescribeResourceCollectionHealthResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CloudFormation` | list<[CloudFormationHealth](shapes-1.md#cloudformationhealth)> | body |  | The returned `CloudFormationHealthOverview` object that contains an `InsightHealthOverview` object with the requested system health information. |
| `Service` | list<[ServiceHealth](shapes-1.md#servicehealth)> | body |  | An array of `ServiceHealth` objects that describes the health of the Amazon Web Services services associated with the resources in the collection. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |
| `Tags` | list<[TagHealth](shapes-1.md#taghealth)> | body |  | The Amazon Web Services tags that are used by resources in the resource collection.<br>Tags help you identify and organize your Amazon Web Services resources. Many Amazon Web Services services support tagging, so you can assign the same tag to resources from different services to indicate that the resources are related. For example, you can assign the same tag to an Amazon DynamoDB table resource that you assign to an Lambda function. For more information about using tags, see the [Tagging best practices](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html) whitepaper.<br>Each Amazon Web Services tag has two parts.<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case-sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive.<br>Together these are known as key-value pairs.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeServiceIntegration`

- Returns the integration status of services that are integrated with DevOps Guru. The one service that can be integrated with DevOps Guru is Amazon Web Services Systems Manager, which can be used to create an OpsItem for each generated insight.
- HTTP: `GET /service-integrations` (success 200)
- CLI: `aws devops-guru describe-service-integration`
- boto3: `describe_service_integration` (client `devops-guru`)
- IAM actions: `devops-guru:DescribeServiceIntegration`

Request (`DescribeServiceIntegrationRequest`):

(no members)

Response (`DescribeServiceIntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ServiceIntegration` | [ServiceIntegrationConfig](shapes-1.md#serviceintegrationconfig) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCostEstimation`

- Returns an estimate of the monthly cost for DevOps Guru to analyze your Amazon Web Services resources. For more information, see [Estimate your Amazon DevOps Guru costs](https://docs.aws.amazon.com/devops-guru/latest/userguide/cost-estimate.html) and [Amazon DevOps Guru pricing](http://aws.amazon.com/devops-guru/pricing/).
- HTTP: `GET /cost-estimation` (success 200)
- CLI: `aws devops-guru get-cost-estimation`
- boto3: `get_cost_estimation` (client `devops-guru`)
- IAM actions: `devops-guru:GetCostEstimation`
- Paginated: inputToken `NextToken`, outputToken `NextToken`

Request (`GetCostEstimationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |

Response (`GetCostEstimationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceCollection` | [CostEstimationResourceCollectionFilter](shapes-1.md#costestimationresourcecollectionfilter) | body |  | The collection of the Amazon Web Services resources used to create your monthly DevOps Guru cost estimate. |
| `Status` | [CostEstimationStatus](shapes-1.md#costestimationstatus) | body |  | The status of creating this cost estimate. If it's still in progress, the status `ONGOING` is returned. If it is finished, the status `COMPLETED` is returned. |
| `Costs` | list<[ServiceResourceCost](shapes-1.md#serviceresourcecost)> | body |  | An array of `ResourceCost` objects that each contains details about the monthly cost estimate to analyze one of your Amazon Web Services resources. |
| `TimeRange` | [CostEstimationTimeRange](shapes-1.md#costestimationtimerange) | body |  | The start and end time of the cost estimation. |
| `TotalCost` | double | body | model default `0` | The estimated monthly cost to analyze the Amazon Web Services resources. This value is the sum of the estimated costs to analyze each resource in the `Costs` object in this response. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetResourceCollection`

- Returns lists Amazon Web Services resources that are of the specified resource collection type. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag key. You can specify up to 500 Amazon Web Services CloudFormation stacks.
- HTTP: `GET /resource-collections/{ResourceCollectionType}` (success 200)
- CLI: `aws devops-guru get-resource-collection`
- boto3: `get_resource_collection` (client `devops-guru`)
- IAM actions: `devops-guru:GetResourceCollection`
- Paginated: inputToken `NextToken`, outputToken `NextToken`

Request (`GetResourceCollectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceCollectionType` | [ResourceCollectionType](shapes-1.md#resourcecollectiontype) | uri | yes |  | The type of Amazon Web Services resource collections to return. The one valid value is `CLOUD_FORMATION` for Amazon Web Services CloudFormation stacks. |
| `NextToken` | string | query `NextToken` | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |

Response (`GetResourceCollectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceCollection` | [ResourceCollectionFilter](shapes-1.md#resourcecollectionfilter) | body |  | The requested list of Amazon Web Services resource collections. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag key. You can specify up to 500 Amazon Web Services CloudFormation stacks. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAnomaliesForInsight`

- Returns a list of the anomalies that belong to an insight that you specify using its ID.
- HTTP: `POST /anomalies/insight/{InsightId}` (success 200)
- CLI: `aws devops-guru list-anomalies-for-insight`
- boto3: `list_anomalies_for_insight` (client `devops-guru`)
- IAM actions: `devops-guru:ListAnomaliesForInsight`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAnomaliesForInsightRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightId` | string | uri | yes | length 1..100; pattern `^[\w-]*$` | The ID of the insight. The returned anomalies belong to this insight. |
| `StartTimeRange` | [StartTimeRange](shapes-1.md#starttimerange) | body | no |  | A time range used to specify when the requested anomalies started. All returned anomalies started during this time range. |
| `MaxResults` | integer | body | no | range 1..500 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |
| `AccountId` | string | body | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account. |
| `Filters` | [ListAnomaliesForInsightFilters](shapes-1.md#listanomaliesforinsightfilters) | body | no |  | Specifies one or more service names that are used to list anomalies. |

Response (`ListAnomaliesForInsightResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProactiveAnomalies` | list<[ProactiveAnomalySummary](shapes-1.md#proactiveanomalysummary)> | body |  | An array of `ProactiveAnomalySummary` objects that represent the requested anomalies |
| `ReactiveAnomalies` | list<[ReactiveAnomalySummary](shapes-1.md#reactiveanomalysummary)> | body |  | An array of `ReactiveAnomalySummary` objects that represent the requested anomalies |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAnomalousLogGroups`

- Returns the list of log groups that contain log anomalies.
- HTTP: `POST /list-log-anomalies` (success 200)
- CLI: `aws devops-guru list-anomalous-log-groups`
- boto3: `list_anomalous_log_groups` (client `devops-guru`)
- IAM actions: `devops-guru:ListAnomalousLogGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAnomalousLogGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightId` | string | body | yes | length 1..100; pattern `^[\w-]*$` | The ID of the insight containing the log groups. |
| `MaxResults` | integer | body | no | range 1..200 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |

Response (`ListAnomalousLogGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InsightId` | string | body | length 1..100; pattern `^[\w-]*$` | The ID of the insight containing the log groups. |
| `AnomalousLogGroups` | list<[AnomalousLogGroup](shapes-1.md#anomalousloggroup)> | body |  | The list of Amazon CloudWatch log groups that are related to an insight. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListEvents`

- Returns a list of the events emitted by the resources that are evaluated by DevOps Guru. You can use filters to specify which events are returned.
- HTTP: `POST /events` (success 200)
- CLI: `aws devops-guru list-events`
- boto3: `list_events` (client `devops-guru`)
- IAM actions: `devops-guru:ListEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Events`, pageSize `MaxResults`

Request (`ListEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [ListEventsFilters](shapes-1.md#listeventsfilters) | body | yes |  | A `ListEventsFilters` object used to specify which events to return. |
| `MaxResults` | integer | body | no | range 1..200 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |
| `AccountId` | string | body | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account. |

Response (`ListEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Events` | list<[Event](shapes-1.md#event)> | body |  | A list of the requested events. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListInsights`

- Returns a list of insights in your Amazon Web Services account. You can specify which insights are returned by their start time and status (`ONGOING`, `CLOSED`, or `ANY`).
- HTTP: `POST /insights` (success 200)
- CLI: `aws devops-guru list-insights`
- boto3: `list_insights` (client `devops-guru`)
- IAM actions: `devops-guru:ListInsights`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StatusFilter` | [ListInsightsStatusFilter](shapes-1.md#listinsightsstatusfilter) | body | yes |  | A filter used to filter the returned insights by their status. You can specify one status filter. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |

Response (`ListInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProactiveInsights` | list<[ProactiveInsightSummary](shapes-1.md#proactiveinsightsummary)> | body |  | The returned list of proactive insights. |
| `ReactiveInsights` | list<[ReactiveInsightSummary](shapes-1.md#reactiveinsightsummary)> | body |  | The returned list of reactive insights. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListMonitoredResources`

- Returns the list of all log groups that are being monitored and tagged by DevOps Guru.
- HTTP: `POST /monitoredResources` (success 200)
- CLI: `aws devops-guru list-monitored-resources`
- boto3: `list_monitored_resources` (client `devops-guru`)
- IAM actions: `devops-guru:ListMonitoredResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListMonitoredResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [ListMonitoredResourcesFilters](shapes-1.md#listmonitoredresourcesfilters) | body | no |  | Filters to determine which monitored resources you want to retrieve. You can filter by resource type or resource permission status. |
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |

Response (`ListMonitoredResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MonitoredResourceIdentifiers` | list<[MonitoredResourceIdentifier](shapes-1.md#monitoredresourceidentifier)> | body |  | Information about the resource that is being monitored, including the name of the resource, the type of resource, and whether or not permission is given to DevOps Guru to access that resource. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListNotificationChannels`

- Returns a list of notification channels configured for DevOps Guru. Each notification channel is used to notify you when DevOps Guru generates an insight that contains information about how to improve your operations. The one supported notification channel is Amazon Simple Notification Service (Amazon SNS).
- HTTP: `POST /channels` (success 200)
- CLI: `aws devops-guru list-notification-channels`
- boto3: `list_notification_channels` (client `devops-guru`)
- IAM actions: `devops-guru:ListNotificationChannels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Channels`

Request (`ListNotificationChannelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |

Response (`ListNotificationChannelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Channels` | list<[NotificationChannel](shapes-1.md#notificationchannel)> | body |  | An array that contains the requested notification channels. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListOrganizationInsights`

- Returns a list of insights associated with the account or OU Id.
- HTTP: `POST /organization/insights` (success 200)
- CLI: `aws devops-guru list-organization-insights`
- boto3: `list_organization_insights` (client `devops-guru`)
- IAM actions: `devops-guru:ListOrganizationInsights`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListOrganizationInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StatusFilter` | [ListInsightsStatusFilter](shapes-1.md#listinsightsstatusfilter) | body | yes |  |  |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `AccountIds` | list<string> | body | no | length 0..1 | The ID of the Amazon Web Services account. |
| `OrganizationalUnitIds` | list<string> | body | no | length 0..1 | The ID of the organizational unit. |
| `NextToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |

Response (`ListOrganizationInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProactiveInsights` | list<[ProactiveOrganizationInsightSummary](shapes-1.md#proactiveorganizationinsightsummary)> | body |  | An integer that specifies the number of open proactive insights in your Amazon Web Services account. |
| `ReactiveInsights` | list<[ReactiveOrganizationInsightSummary](shapes-1.md#reactiveorganizationinsightsummary)> | body |  | An integer that specifies the number of open reactive insights in your Amazon Web Services account. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListRecommendations`

- Returns a list of a specified insight's recommendations. Each recommendation includes a list of related metrics and a list of related events.
- HTTP: `POST /recommendations` (success 200)
- CLI: `aws devops-guru list-recommendations`
- boto3: `list_recommendations` (client `devops-guru`)
- IAM actions: `devops-guru:ListRecommendations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Recommendations`

Request (`ListRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightId` | string | body | yes | length 1..100; pattern `^[\w-]*$` | The ID of the requested insight. |
| `NextToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |
| `Locale` | [Locale](shapes-1.md#locale) | body | no |  | A locale that specifies the language to use for recommendations. |
| `AccountId` | string | body | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account. |

Response (`ListRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Recommendations` | list<[Recommendation](shapes-1.md#recommendation)> | body | length 0..10 | An array of the requested recommendations. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutFeedback`

- Collects customer feedback about the specified insight.
- HTTP: `PUT /feedback` (success 200)
- CLI: `aws devops-guru put-feedback`
- boto3: `put_feedback` (client `devops-guru`)
- IAM actions: `devops-guru:PutFeedback`

Request (`PutFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightFeedback` | [InsightFeedback](shapes-1.md#insightfeedback) | body | no |  | The feedback from customers is about the recommendations in this insight. |

Response (`PutFeedbackResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RemoveNotificationChannel`

- Removes a notification channel from DevOps Guru. A notification channel is used to notify you when DevOps Guru generates an insight that contains information about how to improve your operations.
- HTTP: `DELETE /channels/{Id}` (success 200)
- CLI: `aws devops-guru remove-notification-channel`
- boto3: `remove_notification_channel` (client `devops-guru`)
- IAM actions: `devops-guru:RemoveNotificationChannel`

Request (`RemoveNotificationChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the notification channel to be removed. |

Response (`RemoveNotificationChannelResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `SearchInsights`

- Returns a list of insights in your Amazon Web Services account. You can specify which insights are returned by their start time, one or more statuses (`ONGOING` or `CLOSED`), one or more severities (`LOW`, `MEDIUM`, and `HIGH`), and type (`REACTIVE` or `PROACTIVE`).<br>Use the `Filters` parameter to specify status and severity search parameters. Use the `Type` parameter to specify `REACTIVE` or `PROACTIVE` in your search.
- HTTP: `POST /insights/search` (success 200)
- CLI: `aws devops-guru search-insights`
- boto3: `search_insights` (client `devops-guru`)
- IAM actions: `devops-guru:SearchInsights`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`SearchInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartTimeRange` | [StartTimeRange](shapes-1.md#starttimerange) | body | yes |  | The start of the time range passed in. Returned insights occurred after this time. |
| `Filters` | [SearchInsightsFilters](shapes-1.md#searchinsightsfilters) | body | no |  | A `SearchInsightsFilters` object that is used to set the severity and status filters on your insight search. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |
| `Type` | [InsightType](shapes-1.md#insighttype) | body | yes |  | The type of insights you are searching for (`REACTIVE` or `PROACTIVE`). |

Response (`SearchInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProactiveInsights` | list<[ProactiveInsightSummary](shapes-1.md#proactiveinsightsummary)> | body |  | The returned proactive insights. |
| `ReactiveInsights` | list<[ReactiveInsightSummary](shapes-1.md#reactiveinsightsummary)> | body |  | The returned reactive insights. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `SearchOrganizationInsights`

- Returns a list of insights in your organization. You can specify which insights are returned by their start time, one or more statuses (`ONGOING`, `CLOSED`, and `CLOSED`), one or more severities (`LOW`, `MEDIUM`, and `HIGH`), and type (`REACTIVE` or `PROACTIVE`).<br>Use the `Filters` parameter to specify status and severity search parameters. Use the `Type` parameter to specify `REACTIVE` or `PROACTIVE` in your search.
- HTTP: `POST /organization/insights/search` (success 200)
- CLI: `aws devops-guru search-organization-insights`
- boto3: `search_organization_insights` (client `devops-guru`)
- IAM actions: `devops-guru:SearchOrganizationInsights`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`SearchOrganizationInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIds` | list<string> | body | yes | length 1..1 | The ID of the Amazon Web Services account. |
| `StartTimeRange` | [StartTimeRange](shapes-1.md#starttimerange) | body | yes |  |  |
| `Filters` | [SearchOrganizationInsightsFilters](shapes-1.md#searchorganizationinsightsfilters) | body | no |  | A `SearchOrganizationInsightsFilters` object that is used to set the severity and status filters on your insight search. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page. |
| `Type` | [InsightType](shapes-1.md#insighttype) | body | yes |  | The type of insights you are searching for (`REACTIVE` or `PROACTIVE`). |

Response (`SearchOrganizationInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProactiveInsights` | list<[ProactiveInsightSummary](shapes-1.md#proactiveinsightsummary)> | body |  | An integer that specifies the number of open proactive insights in your Amazon Web Services account. |
| `ReactiveInsights` | list<[ReactiveInsightSummary](shapes-1.md#reactiveinsightsummary)> | body |  | An integer that specifies the number of open reactive insights in your Amazon Web Services account. |
| `NextToken` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartCostEstimation`

- Starts the creation of an estimate of the monthly cost to analyze your Amazon Web Services resources.
- HTTP: `PUT /cost-estimation` (success 200)
- CLI: `aws devops-guru start-cost-estimation`
- boto3: `start_cost_estimation` (client `devops-guru`)
- IAM actions: `devops-guru:StartCostEstimation`

Request (`StartCostEstimationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceCollection` | [CostEstimationResourceCollectionFilter](shapes-1.md#costestimationresourcecollectionfilter) | body | yes |  | The collection of Amazon Web Services resources used to create a monthly DevOps Guru cost estimate. |
| `ClientToken` | string | body | no | length 1..100; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9-]*$` | The idempotency token used to identify each cost estimate request. |

Response (`StartCostEstimationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateEventSourcesConfig`

- Enables or disables integration with a service that can be integrated with DevOps Guru. The one service that can be integrated with DevOps Guru is Amazon CodeGuru Profiler, which can produce proactive recommendations which can be stored and viewed in DevOps Guru.
- HTTP: `PUT /event-sources` (success 200)
- CLI: `aws devops-guru update-event-sources-config`
- boto3: `update_event_sources_config` (client `devops-guru`)
- IAM actions: `devops-guru:UpdateEventSourcesConfig`

Request (`UpdateEventSourcesConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EventSources` | [EventSourcesConfig](shapes-1.md#eventsourcesconfig) | body | no |  | Configuration information about the integration of DevOps Guru as the Consumer via EventBridge with another AWS Service. |

Response (`UpdateEventSourcesConfigResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateResourceCollection`

- Updates the collection of resources that DevOps Guru analyzes. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag key. You can specify up to 500 Amazon Web Services CloudFormation stacks. This method also creates the IAM role required for you to use DevOps Guru.
- HTTP: `PUT /resource-collections` (success 200)
- CLI: `aws devops-guru update-resource-collection`
- boto3: `update_resource_collection` (client `devops-guru`)
- IAM actions: `devops-guru:UpdateResourceCollection`

Request (`UpdateResourceCollectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Action` | [UpdateResourceCollectionAction](shapes-1.md#updateresourcecollectionaction) | body | yes |  | Specifies if the resource collection in the request is added or deleted to the resource collection. |
| `ResourceCollection` | [UpdateResourceCollectionFilter](shapes-1.md#updateresourcecollectionfilter) | body | yes |  |  |

Response (`UpdateResourceCollectionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateServiceIntegration`

- Enables or disables integration with a service that can be integrated with DevOps Guru. The one service that can be integrated with DevOps Guru is Amazon Web Services Systems Manager, which can be used to create an OpsItem for each generated insight.
- HTTP: `PUT /service-integrations` (success 200)
- CLI: `aws devops-guru update-service-integration`
- boto3: `update_service_integration` (client `devops-guru`)
- IAM actions: `devops-guru:UpdateServiceIntegration`

Request (`UpdateServiceIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ServiceIntegration` | [UpdateServiceIntegrationConfig](shapes-1.md#updateserviceintegrationconfig) | body | yes |  | An `IntegratedServiceConfig` object used to specify the integrated service you want to update, and whether you want to update it to enabled or disabled. |

Response (`UpdateServiceIntegrationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-guru/service/2020-12-01/devops-guru-2020-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devops-guru.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/devops-guru/2020-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/devops-guru/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/trustedadvisor/service/2022-09-15/trustedadvisor-2022-09-15.json
---

# TrustedAdvisor Public API operations (trustedadvisor)

## Signature / Usage

Operations of `trustedadvisor` (sdkId `TrustedAdvisor`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `BatchUpdateRecommendationResourceExclusion`

- Update one or more exclusion statuses for a list of recommendation resources. This API supports up to 25 unique recommendation resource ARNs per request. This API currently doesn't support prioritized recommendation resources. This API updates global recommendations, eliminating the need to call the API in each AWS Region. After submitting an exclusion update, note that it might take a few minutes for the changes to be reflected in the system.
- HTTP: `PUT /v1/batch-update-recommendation-resource-exclusion` (success 200)
- CLI: `aws trustedadvisor batch-update-recommendation-resource-exclusion`
- boto3: `batch_update_recommendation_resource_exclusion` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:BatchUpdateRecommendationResourceExclusion`
- Idempotent

Request (`BatchUpdateRecommendationResourceExclusionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationResourceExclusions` | list<[RecommendationResourceExclusion](shapes-1.md#recommendationresourceexclusion)> | body | yes | length 1..25 | A list of recommendation resource ARNs and exclusion status to update |

Response (`BatchUpdateRecommendationResourceExclusionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `batchUpdateRecommendationResourceExclusionErrors` | list<[UpdateRecommendationResourceExclusionError](shapes-1.md#updaterecommendationresourceexclusionerror)> | body |  | A list of recommendation resource ARNs whose exclusion status failed to update, if any |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchUpdateRecommendationResourceExclusion`, lines 151-170 of the model file, verbatim): Batch updates the exclusion status for a list of recommendation resources

```json
          {
            "title": "Batch updates the exclusion status for a list of recommendation resources",
            "input": {
              "recommendationResourceExclusions": [
                {
                  "arn": "arn:aws:trustedadvisor::000000000000:recommendation-resource/55fa4d2e-bbb7-491a-833b-5773e9589578/18959a1f1973cff8e706e9d9bde28bba36cd602a6b2cb86c8b61252835236010",
                  "isExcluded": true
                }
              ]
            },
            "output": {
              "batchUpdateRecommendationResourceExclusionErrors": [
                {
                  "arn": "arn:aws:trustedadvisor::000000000000:recommendation-resource/55fa4d2e-bbb7-491a-833b-5773e9589578/18959a1f1973cff8e706e9d9bde28bba36cd602a6b2cb86c8b61252835236010",
                  "errorCode": "404",
                  "errorMessage": "Exception that the requested resource has not been found"
                }
              ]
            }
          }
```

### `GetOrganizationRecommendation`

- Get a specific recommendation within an AWS Organizations organization. This API supports only prioritized recommendations and provides global priority recommendations, eliminating the need to call the API in each AWS Region.
- HTTP: `GET /v1/organization-recommendations/{organizationRecommendationIdentifier}` (success 200)
- CLI: `aws trustedadvisor get-organization-recommendation`
- boto3: `get_organization_recommendation` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:GetOrganizationRecommendation`
- Read-only

Request (`GetOrganizationRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `organizationRecommendationIdentifier` | string | uri | yes | length 20..200; pattern `^arn:[\w-]+:trustedadvisor:::organization-recommendation\/[\w-]+$` | The Recommendation identifier |

Response (`GetOrganizationRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `organizationRecommendation` | [OrganizationRecommendation](shapes-1.md#organizationrecommendation) | body |  | The Recommendation |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetOrganizationRecommendation`, lines 391-420 of the model file, verbatim): Get an AWS Organization's Recommendation by ARN

```json
          {
            "title": "Get an AWS Organization's Recommendation by ARN",
            "input": {
              "organizationRecommendationIdentifier": "arn:aws:trustedadvisor:::organization-recommendation/9534ec9b-bf3a-44e8-8213-2ed68b39d9d5"
            },
            "output": {
              "organizationRecommendation": {
                "arn": "arn:aws:trustedadvisor:::organization-recommendation/9534ec9b-bf3a-44e8-8213-2ed68b39d9d5",
                "name": "Lambda Runtime Deprecation Warning",
                "description": "One or more lambdas are using a deprecated runtime",
                "awsServices": [
                  "lambda"
                ],
                "checkArn": "arn:aws:trustedadvisor:::check/L4dfs2Q4C5",
                "id": "9534ec9b-bf3a-44e8-8213-2ed68b39d9d5",
                "lifecycleStage": "resolved",
                "pillars": [
                  "security"
                ],
                "resourcesAggregates": {
                  "errorCount": 0,
                  "okCount": 0,
                  "warningCount": 0
                },
                "source": "ta_check",
                "status": "warning",
                "type": "priority"
              }
            }
          }
```

### `GetRecommendation`

- Get a specific Recommendation. This API provides global recommendations, eliminating the need to call the API in each AWS Region.
- HTTP: `GET /v1/recommendations/{recommendationIdentifier}` (success 200)
- CLI: `aws trustedadvisor get-recommendation`
- boto3: `get_recommendation` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:DescribeCheckSummaries`, `trustedadvisor:GetRecommendation`, `support:DescribeTrustedAdvisorCheckSummaries`
- Read-only

Request (`GetRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationIdentifier` | string | uri | yes | length 20..200; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation\/[\w-]+$` | The Recommendation identifier |
| `language` | [RecommendationLanguage](shapes-1.md#recommendationlanguage) | query `language` | no |  | The ISO 639-1 code for the language that you want your recommendations to appear in. |

Response (`GetRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendation` | [Recommendation](shapes-1.md#recommendation) | body |  | The Recommendation |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetRecommendation`, lines 489-524 of the model file, verbatim): Get a Recommendation by ARN

```json
          {
            "title": "Get a Recommendation by ARN",
            "input": {
              "recommendationIdentifier": "arn:aws:trustedadvisor::000000000000:recommendation/55fa4d2e-bbb7-491a-833b-5773e9589578"
            },
            "output": {
              "recommendation": {
                "arn": "arn:aws:trustedadvisor::000000000000:recommendation/55fa4d2e-bbb7-491a-833b-5773e9589578",
                "name": "MFA Recommendation",
                "description": "Enable multi-factor authentication",
                "awsServices": [
                  "iam"
                ],
                "checkArn": "arn:aws:trustedadvisor:::check/7DAFEmoDos",
                "id": "55fa4d2e-bbb7-491a-833b-5773e9589578",
                "lastUpdatedAt": "2023-11-01T15:57:58.673Z",
                "pillarSpecificAggregates": {
                  "costOptimizing": {
                    "estimatedMonthlySavings": 0.0,
                    "estimatedPercentMonthlySavings": 0.0
                  }
                },
                "pillars": [
                  "security"
                ],
                "resourcesAggregates": {
                  "errorCount": 1,
                  "okCount": 0,
                  "warningCount": 0
                },
                "source": "ta_check",
                "status": "error",
                "type": "standard"
              }
            }
          }
```

### `ListChecks`

- List a filterable set of Checks. This API provides global recommendations, eliminating the need to call the API in each AWS Region.
- HTTP: `GET /v1/checks` (success 200)
- CLI: `aws trustedadvisor list-checks`
- boto3: `list_checks` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:DescribeChecks`, `trustedadvisor:ListChecks`, `support:DescribeTrustedAdvisorChecks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `checkSummaries`
- Read-only

Request (`ListChecksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..200 | The maximum number of results to return per page. |
| `pillar` | [RecommendationPillar](shapes-1.md#recommendationpillar) | query `pillar` | no |  | The pillar of the check |
| `awsService` | string | query `awsService` | no | length 2..30 | The aws service associated with the check |
| `source` | [RecommendationSource](shapes-1.md#recommendationsource) | query `source` | no |  | The source of the check |
| `language` | [RecommendationLanguage](shapes-1.md#recommendationlanguage) | query `language` | no |  | The ISO 639-1 code for the language that you want your checks to appear in. |

Response (`ListChecksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `checkSummaries` | list<[CheckSummary](shapes-1.md#checksummary)> | body |  | The list of Checks |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListOrganizationRecommendationAccounts`

- Lists the accounts that own the resources for an organization aggregate recommendation. This API only supports prioritized recommendations and provides global priority recommendations, eliminating the need to call the API in each AWS Region.
- HTTP: `GET /v1/organization-recommendations/{organizationRecommendationIdentifier}/accounts` (success 200)
- CLI: `aws trustedadvisor list-organization-recommendation-accounts`
- boto3: `list_organization_recommendation_accounts` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:ListOrganizationRecommendationAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `accountRecommendationLifecycleSummaries`
- Read-only

Request (`ListOrganizationRecommendationAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..200 | The maximum number of results to return per page. |
| `organizationRecommendationIdentifier` | string | uri | yes | length 20..200; pattern `^arn:[\w-]+:trustedadvisor:::organization-recommendation\/[\w-]+$` | The Recommendation identifier |
| `affectedAccountId` | string | query `affectedAccountId` | no | length 12..12; pattern `^\d+$` | An account affected by this organization recommendation |

Response (`ListOrganizationRecommendationAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `accountRecommendationLifecycleSummaries` | list<[AccountRecommendationLifecycleSummary](shapes-1.md#accountrecommendationlifecyclesummary)> | body |  | The account recommendations lifecycles that are applicable to the Recommendation |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListOrganizationRecommendationResources`

- List Resources of a Recommendation within an Organization. This API only supports prioritized recommendations and provides global priority recommendations, eliminating the need to call the API in each AWS Region.
- HTTP: `GET /v1/organization-recommendations/{organizationRecommendationIdentifier}/resources` (success 200)
- CLI: `aws trustedadvisor list-organization-recommendation-resources`
- boto3: `list_organization_recommendation_resources` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:ListOrganizationRecommendationResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `organizationRecommendationResourceSummaries`
- Read-only

Request (`ListOrganizationRecommendationResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..200 | The maximum number of results to return per page. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | query `status` | no |  | The status of the resource |
| `exclusionStatus` | [ExclusionStatus](shapes-1.md#exclusionstatus) | query `exclusionStatus` | no |  | The exclusion status of the resource |
| `regionCode` | string | query `regionCode` | no |  | The AWS Region code of the resource |
| `organizationRecommendationIdentifier` | string | uri | yes | length 20..200; pattern `^arn:[\w-]+:trustedadvisor:::organization-recommendation\/[\w-]+$` | The AWS Organization organization's Recommendation identifier |
| `affectedAccountId` | string | query `affectedAccountId` | no | length 12..12; pattern `^\d+$` | An account affected by this organization recommendation |

Response (`ListOrganizationRecommendationResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `organizationRecommendationResourceSummaries` | list<[OrganizationRecommendationResourceSummary](shapes-1.md#organizationrecommendationresourcesummary)> | body |  | A list of Recommendation Resources |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListOrganizationRecommendations`

- List a filterable set of Recommendations within an Organization. This API only supports prioritized recommendations and provides global priority recommendations, eliminating the need to call the API in each AWS Region.
- HTTP: `GET /v1/organization-recommendations` (success 200)
- CLI: `aws trustedadvisor list-organization-recommendations`
- boto3: `list_organization_recommendations` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:ListOrganizationRecommendations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `organizationRecommendationSummaries`
- Read-only

Request (`ListOrganizationRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..200 | The maximum number of results to return per page. |
| `type` | [RecommendationType](shapes-1.md#recommendationtype) | query `type` | no |  | The type of the Recommendation |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | query `status` | no |  | The status of the Recommendation |
| `pillar` | [RecommendationPillar](shapes-1.md#recommendationpillar) | query `pillar` | no |  | The pillar of the Recommendation |
| `awsService` | string | query `awsService` | no | length 2..30 | The aws service associated with the Recommendation |
| `source` | [RecommendationSource](shapes-1.md#recommendationsource) | query `source` | no |  | The source of the Recommendation |
| `checkIdentifier` | string | query `checkIdentifier` | no | length 20..64; pattern `^arn:[\w-]+:trustedadvisor:::check\/[\w-]+$` | The check identifier of the Recommendation |
| `afterLastUpdatedAt` | timestamp | query `afterLastUpdatedAt` | no |  | After the last update of the Recommendation |
| `beforeLastUpdatedAt` | timestamp | query `beforeLastUpdatedAt` | no |  | Before the last update of the Recommendation |

Response (`ListOrganizationRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `organizationRecommendationSummaries` | list<[OrganizationRecommendationSummary](shapes-1.md#organizationrecommendationsummary)> | body |  | The list of Recommendations |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecommendationResources`

- List Resources of a Recommendation. This API provides global recommendations, eliminating the need to call the API in each AWS Region.
- HTTP: `GET /v1/recommendations/{recommendationIdentifier}/resources` (success 200)
- CLI: `aws trustedadvisor list-recommendation-resources`
- boto3: `list_recommendation_resources` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:DescribeCheckItems`, `trustedadvisor:ListRecommendationResources`, `support:DescribeTrustedAdvisorCheckResult`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recommendationResourceSummaries`
- Read-only

Request (`ListRecommendationResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..5000 | The maximum number of results to return per page. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | query `status` | no |  | The status of the resource |
| `exclusionStatus` | [ExclusionStatus](shapes-1.md#exclusionstatus) | query `exclusionStatus` | no |  | The exclusion status of the resource |
| `regionCode` | string | query `regionCode` | no |  | The AWS Region code of the resource |
| `recommendationIdentifier` | string | uri | yes | length 20..200; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation\/[\w-]+$` | The Recommendation identifier |
| `language` | [RecommendationLanguage](shapes-1.md#recommendationlanguage) | query `language` | no |  | The ISO 639-1 code for the language that you want your recommendations to appear in. |

Response (`ListRecommendationResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `recommendationResourceSummaries` | list<[RecommendationResourceSummary](shapes-1.md#recommendationresourcesummary)> | body |  | A list of Recommendation Resources |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecommendations`

- List a filterable set of Recommendations. This API provides global recommendations, eliminating the need to call the API in each AWS Region.
- HTTP: `GET /v1/recommendations` (success 200)
- CLI: `aws trustedadvisor list-recommendations`
- boto3: `list_recommendations` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:DescribeCheckSummaries`, `trustedadvisor:ListRecommendations`, `support:DescribeTrustedAdvisorCheckSummaries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recommendationSummaries`
- Read-only

Request (`ListRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..200 | The maximum number of results to return per page. |
| `type` | [RecommendationType](shapes-1.md#recommendationtype) | query `type` | no |  | The type of the Recommendation |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | query `status` | no |  | The status of the Recommendation |
| `pillar` | [RecommendationPillar](shapes-1.md#recommendationpillar) | query `pillar` | no |  | The pillar of the Recommendation |
| `awsService` | string | query `awsService` | no | length 2..30 | The aws service associated with the Recommendation |
| `source` | [RecommendationSource](shapes-1.md#recommendationsource) | query `source` | no |  | The source of the Recommendation |
| `checkIdentifier` | string | query `checkIdentifier` | no | length 20..64; pattern `^arn:[\w-]+:trustedadvisor:::check\/[\w-]+$` | The check identifier of the Recommendation |
| `afterLastUpdatedAt` | timestamp | query `afterLastUpdatedAt` | no |  | After the last update of the Recommendation |
| `beforeLastUpdatedAt` | timestamp | query `beforeLastUpdatedAt` | no |  | Before the last update of the Recommendation |
| `language` | [RecommendationLanguage](shapes-1.md#recommendationlanguage) | query `language` | no |  | The ISO 639-1 code for the language that you want your recommendations to appear in. |

Response (`ListRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `recommendationSummaries` | list<[RecommendationSummary](shapes-1.md#recommendationsummary)> | body |  | The list of Recommendations |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecommendationsForResource`

- List all Trusted Advisor recommendations for a given AWS resource ARN.
- HTTP: `GET /v1/recommendations-for-resource/{awsResourceArn}` (success 200)
- CLI: `aws trustedadvisor list-recommendations-for-resource`
- boto3: `list_recommendations_for_resource` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:DescribeCheckItems`, `trustedadvisor:ListRecommendationsForResource`, `support:DescribeTrustedAdvisorCheckResult`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recommendationForResourceSummaries`
- Read-only

Request (`ListRecommendationsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..600 | The maximum number of results to return per page |
| `awsResourceArn` | string | uri | yes | length 20..2048; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The ARN of the AWS resource to query recommendations for |
| `pillar` | [RecommendationPillar](shapes-1.md#recommendationpillar) | query `pillar` | no |  | The pillar that the recommendation belongs to |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | query `status` | no |  | The current status of the Recommendation Resource |
| `checkArn` | string | query `checkArn` | no | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor:::check\/[\w-]+$` | The AWS Trusted Advisor Check ARN that relates to the Recommendation |
| `language` | [RecommendationLanguage](shapes-1.md#recommendationlanguage) | query `language` | no |  | The ISO 639-1 code for the language that you want your recommendations to appear in. |

Response (`ListRecommendationsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 4..10000 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `recommendationForResourceSummaries` | list<[RecommendationForResourceSummary](shapes-1.md#recommendationforresourcesummary)> | body |  | List of Trusted Advisor recommendations associated with the given AWS resource |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateOrganizationRecommendationLifecycle`

- Update the lifecycle of a Recommendation within an Organization. This API only supports prioritized recommendations and updates global priority recommendations, eliminating the need to call the API in each AWS Region.
- HTTP: `PUT /v1/organization-recommendations/{organizationRecommendationIdentifier}/lifecycle` (success 200)
- CLI: `aws trustedadvisor update-organization-recommendation-lifecycle`
- boto3: `update_organization_recommendation_lifecycle` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:UpdateOrganizationRecommendationLifecycle`
- Idempotent

Request (`UpdateOrganizationRecommendationLifecycleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `lifecycleStage` | [UpdateRecommendationLifecycleStage](shapes-1.md#updaterecommendationlifecyclestage) | body | yes |  | The new lifecycle stage |
| `updateReason` | string | body | no | length 10..4096; pattern `^[\s\S]*$`; sensitive | Reason for the lifecycle stage change |
| `updateReasonCode` | [UpdateRecommendationLifecycleStageReasonCode](shapes-1.md#updaterecommendationlifecyclestagereasoncode) | body | no |  | Reason code for the lifecycle state change |
| `organizationRecommendationIdentifier` | string | uri | yes | length 20..200; pattern `^arn:[\w-]+:trustedadvisor:::organization-recommendation\/[\w-]+$` | The Recommendation identifier for AWS Trusted Advisor Priority recommendations |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateOrganizationRecommendationLifecycle`, lines 4316-4325 of the model file, verbatim): Update the lifecycle stage of an AWS Organization's Recommendation that is managed by AWS Trusted Advisor Priority

```json
          {
            "title": "Update the lifecycle stage of an AWS Organization's Recommendation that is managed by AWS Trusted Advisor Priority",
            "input": {
              "organizationRecommendationIdentifier": "arn:aws:trustedadvisor:::organization-recommendation/96b5e5ca-7930-444c-90c6-06d386128100",
              "lifecycleStage": "dismissed",
              "updateReasonCode": "not_applicable",
              "updateReason": "Does not apply to this resource"
            },
            "output": {}
          }
```

### `UpdateRecommendationLifecycle`

- Update the lifecyle of a Recommendation. This API only supports prioritized recommendations and updates global priority recommendations, eliminating the need to call the API in each AWS Region.
- HTTP: `PUT /v1/recommendations/{recommendationIdentifier}/lifecycle` (success 200)
- CLI: `aws trustedadvisor update-recommendation-lifecycle`
- boto3: `update_recommendation_lifecycle` (client `trustedadvisor`)
- IAM actions: `trustedadvisor:UpdateRecommendationLifecycle`
- Idempotent

Request (`UpdateRecommendationLifecycleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `lifecycleStage` | [UpdateRecommendationLifecycleStage](shapes-1.md#updaterecommendationlifecyclestage) | body | yes |  | The new lifecycle stage |
| `updateReason` | string | body | no | length 10..4096; pattern `^[\s\S]*$`; sensitive | Reason for the lifecycle stage change |
| `updateReasonCode` | [UpdateRecommendationLifecycleStageReasonCode](shapes-1.md#updaterecommendationlifecyclestagereasoncode) | body | no |  | Reason code for the lifecycle state change |
| `recommendationIdentifier` | string | uri | yes | length 20..200; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation\/[\w-]+$` | The Recommendation identifier for AWS Trusted Advisor Priority recommendations |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateRecommendationLifecycle`, lines 4402-4411 of the model file, verbatim): Update the lifecycle stage of a Recommendation managed by AWS Trusted Advisor Priority

```json
          {
            "title": "Update the lifecycle stage of a Recommendation managed by AWS Trusted Advisor Priority",
            "input": {
              "recommendationIdentifier": "arn:aws:trustedadvisor::000000000000:recommendation/861c9c6e-f169-405a-8b59-537a8caccd7a",
              "lifecycleStage": "resolved",
              "updateReasonCode": "valid_business_case",
              "updateReason": "Resolved the recommendation"
            },
            "output": {}
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/trustedadvisor/service/2022-09-15/trustedadvisor-2022-09-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_trustedadvisor.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/trustedadvisor/2022-09-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 11 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/trustedadvisor/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

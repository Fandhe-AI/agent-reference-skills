---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json
---

# AWS Well-Architected Tool operations (wellarchitected) (part 2/3)

## Signature / Usage

Operations of `wellarchitected` (sdkId `WellArchitected`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetReviewTemplateLensReview`, built from the `smithy.api#http` trait; no values or body.

```http
GET /reviewTemplates/{TemplateArn}/lensReviews/{LensAlias} HTTP/1.1
```

## Options / Props

### `GetReviewTemplateLensReview`

- Get a lens review associated with a review template.
- HTTP: `GET /reviewTemplates/{TemplateArn}/lensReviews/{LensAlias}` (success 200)
- CLI: `aws wellarchitected get-review-template-lens-review`
- boto3: `get_review_template_lens_review` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetReviewTemplateLensReview`

Request (`GetReviewTemplateLensReviewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `LensAlias` | string | uri | yes | length 1..128 |  |

Response (`GetReviewTemplateLensReviewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | body | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `LensReview` | [ReviewTemplateLensReview](shapes-1.md#reviewtemplatelensreview) | body |  | A lens review of a question. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetWorkload`

- Get an existing workload.
- HTTP: `GET /workloads/{WorkloadId}` (success 200)
- CLI: `aws wellarchitected get-workload`
- boto3: `get_workload` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetWorkload`

Request (`GetWorkloadInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |

Response (`GetWorkloadOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Workload` | [Workload](shapes-2.md#workload) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ImportLens`

- Import a new custom lens or update an existing custom lens.<br>To update an existing custom lens, specify its ARN as the `LensAlias`. If no ARN is specified, a new custom lens is created.<br>The new or updated lens will have a status of `DRAFT`. The lens cannot be applied to workloads or shared with other Amazon Web Services accounts until it's published with CreateLensVersion.<br>Lenses are defined in JSON. For more information, see [JSON format specification](https://docs.aws.amazon.com/wellarchitected/latest/userguide/lenses-format-specification.html) in the Well-Architected Tool User Guide.<br>A custom lens cannot exceed 500 KB in size.<br>Note:<br>Disclaimer<br>Do not include or gather personal identifiable information (PII) of end users or other identifiable individuals in or via your custom lenses. If your custom lens or those shared with you and used in your account do include or collect PII you are responsible for: ensuring that the included PII is processed in accordance with applicable law, providing adequate privacy notices, and obtaining necessary consents for processing such data.
- HTTP: `PUT /importLens` (success 200)
- CLI: `aws wellarchitected import-lens`
- boto3: `import_lens` (client `wellarchitected`)
- IAM actions: `wellarchitected:ImportLens`, `wellarchitected:TagResource`

Request (`ImportLensInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LensAlias` | string | body | no | length 1..128 |  |
| `JSONString` | string | body | yes | length 2..500000 | The JSON representation of a lens. |
| `ClientRequestToken` | string | body | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |
| `Tags` | map<string, string> | body | no | length 1..50 | Tags to associate to a lens. |

Response (`ImportLensOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LensArn` | string | body |  | The ARN for the lens that was created or updated. |
| `Status` | [ImportLensStatus](shapes-1.md#importlensstatus) | body |  | The status of the imported lens. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAgentContexts`

- Lists contexts associated with a profile.
- HTTP: `GET /api/v1/agent-profiles/{profileArn}/contexts`
- CLI: `aws wellarchitected list-agent-contexts`
- boto3: `list_agent_contexts` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListAgentContexts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAgentContextsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile to list contexts for. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000; model default `100` | The maximum number of contexts to return in a single call. Default is 100. |
| `nextToken` | string | query `nextToken` | no | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token returned from a previous call to continue retrieving results. |

Response (`ListAgentContextsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ContextSummary](shapes-1.md#contextsummary)> | body |  | A list of context summaries associated with the profile. |
| `nextToken` | string | body | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token to retrieve the next set of results, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAgentGoals`

- Lists optimization goals associated with a specified profile. Goals define specific targets and objectives for the optimization process.
- HTTP: `GET /api/v1/agent-profiles/{profileArn}/goals`
- CLI: `aws wellarchitected list-agent-goals`
- boto3: `list_agent_goals` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListAgentGoals`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAgentGoalsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the optimization profile to list goals for. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000; model default `100` | The maximum number of goals to return in a single response. |
| `nextToken` | string | query `nextToken` | no | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token returned from a previous call to continue retrieving results. |

Response (`ListAgentGoalsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[GoalSummary](shapes-1.md#goalsummary)> | body |  | A list of goal summaries associated with the profile. |
| `nextToken` | string | body | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token to retrieve the next set of results, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAgentOrganizationalReports`

- Lists Organizational Reports owned by the caller's account within the caller's AWS Organization, ordered by most recently created first. Supports pagination and an optional state filter.
- HTTP: `GET /api/v1/agent-organizational-reports` (success 200)
- CLI: `aws wellarchitected list-agent-organizational-reports`
- boto3: `list_agent_organizational_reports` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListAgentOrganizationalReports`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAgentOrganizationalReportsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..1000; model default `100` | Maximum number of items to return in a single page. Defaults to 100. |
| `nextToken` | string | query `nextToken` | no | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | Pagination token from a previous ListAgentOrganizationalReports response. Absent on the first page. |
| `state` | [OrganizationalReportState](shapes-1.md#organizationalreportstate) | query `state` | no |  | Optional filter restricting the response to reports in a single lifecycle state. |

Response (`ListAgentOrganizationalReportsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[OrganizationalReportSummary](shapes-1.md#organizationalreportsummary)> | body |  | Page of report summaries, most-recently-created first. |
| `nextToken` | string | body | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | Pagination token to supply on the next request, or absent when there are no more pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAgentProfiles`

- Lists optimization profiles in your account. Profiles define the scope and configuration for generating optimization recommendations.
- HTTP: `GET /api/v1/agent-profiles`
- CLI: `aws wellarchitected list-agent-profiles`
- boto3: `list_agent_profiles` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListAgentProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAgentProfilesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..1000; model default `100` | The maximum number of profiles to return in a single call. Default is 100. |
| `nextToken` | string | query `nextToken` | no | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token returned from a previous call to continue retrieving results. |

Response (`ListAgentProfilesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AgentProfileSummary](shapes-1.md#agentprofilesummary)> | body |  | A list of profile summaries. |
| `nextToken` | string | body | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token to retrieve the next set of results, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAgentRecommendationGenerations`

- Important:<br>Application-level recommendations are a new recommendation format currently in beta. We are actively seeking customer feedback to improve their quality and relevance. As with any AI-generated content, please thoroughly review each recommendation before taking any action based on it.<br>Lists recommendation generation processes for a specified profile.
- HTTP: `GET /api/v1/agent-profiles/{profileArn}/generations`
- CLI: `aws wellarchitected list-agent-recommendation-generations`
- boto3: `list_agent_recommendation_generations` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListAgentRecommendationGenerations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAgentRecommendationGenerationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the optimization profile to list generation processes for. |
| `recommendationType` | [RecommendationType](shapes-1.md#recommendationtype) | query `RecommendationType` | no |  | Optional filter by recommendation type. |
| `maxResults` | integer | query `MaxResults` | no | range 1..1000; model default `100` | The maximum number of generation processes to return in a single response. |
| `nextToken` | string | query `NextToken` | no | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token returned from a previous call to continue retrieving results. |

Response (`ListAgentRecommendationGenerationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AgentRecommendationGenerationSummary](shapes-1.md#agentrecommendationgenerationsummary)> | body |  | A list of recommendation generation summaries. |
| `nextToken` | string | body | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token to retrieve the next set of results, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAgentRecommendationItems`

- Important:<br>Application-level recommendations are a new recommendation format currently in beta. We are actively seeking customer feedback to improve their quality and relevance. As with any AI-generated content, please thoroughly review each recommendation before taking any action based on it.<br>Lists recommendation items for a specific recommendation. Recommendation items provide detailed information about individual optimization opportunities.
- HTTP: `GET /api/v1/agent-recommendations/{recommendationArn}/items`
- CLI: `aws wellarchitected list-agent-recommendation-items`
- boto3: `list_agent_recommendation_items` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListAgentRecommendationItems`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAgentRecommendationItemsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the recommendation to list items for. |
| `type` | [RecommendationItemType](shapes-1.md#recommendationitemtype) | query `type` | no |  | Optional filter to return only recommendation items of the specified type. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000; model default `100` | The maximum number of recommendation items to return in a single response. |
| `nextToken` | string | query `nextToken` | no | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token returned from a previous call to continue retrieving results. |

Response (`ListAgentRecommendationItemsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AgentRecommendationItemSummary](shapes-1.md#agentrecommendationitemsummary)> | body |  | A list of recommendation items with their detailed metadata and configuration information. |
| `nextToken` | string | body | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token to retrieve the next set of results, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAgentRecommendations`

- Important:<br>Application-level recommendations are a new recommendation format currently in beta. We are actively seeking customer feedback to improve their quality and relevance. As with any AI-generated content, please thoroughly review each recommendation before taking any action based on it.<br>Lists active optimization recommendations for a specified profile with optional filtering by state.
- HTTP: `GET /api/v1/agent-profiles/{profileArn}/recommendations`
- CLI: `aws wellarchitected list-agent-recommendations`
- boto3: `list_agent_recommendations` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListAgentRecommendations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAgentRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the optimization profile to list recommendations for. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000; model default `100` | The maximum number of recommendations to return in a single response. |
| `nextToken` | string | query `nextToken` | no | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token returned from a previous call to continue retrieving results. |
| `state` | [RecommendationState](shapes-1.md#recommendationstate) | query `state` | no |  | Optional filter to return only recommendations with the specified state (OPEN or CLOSED). |
| `pillar` | [Pillar](shapes-1.md#pillar) | query `pillar` | no |  | Optional filter to return only recommendations for the specified pillar. |

Response (`ListAgentRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AgentRecommendationSummary](shapes-2.md#agentrecommendationsummary)> | body |  | A list of recommendation summaries. |
| `nextToken` | string | body | length 1..; pattern `^[A-Za-z0-9+\/=_-]+$` | A pagination token to retrieve the next set of results, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAnswers`

- List of answers for a particular workload and lens.
- HTTP: `GET /workloads/{WorkloadId}/lensReviews/{LensAlias}/answers` (success 200)
- CLI: `aws wellarchitected list-answers`
- boto3: `list_answers` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListAnswers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAnswersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `PillarId` | string | query `PillarId` | no | length 1..64 |  |
| `MilestoneNumber` | integer | query `MilestoneNumber` | no | range 1..100 |  |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of results to return for this request. |
| `QuestionPriority` | [QuestionPriority](shapes-1.md#questionpriority) | query `QuestionPriority` | no |  | The priority of the question. |

Response (`ListAnswersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `MilestoneNumber` | integer | body | range 1..100 |  |
| `LensAlias` | string | body | length 1..128 |  |
| `LensArn` | string | body |  | The ARN for the lens. |
| `AnswerSummaries` | list<[AnswerSummary](shapes-2.md#answersummary)> | body |  |  |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCheckDetails`

- List of Trusted Advisor check details by account related to the workload.
- HTTP: `POST /workloads/{WorkloadId}/checks` (success 200)
- CLI: `aws wellarchitected list-check-details`
- boto3: `list_check_details` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListCheckDetails`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListCheckDetailsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `NextToken` | string | body | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | body | no | range 1..50 |  |
| `LensArn` | string | body | yes |  | Well-Architected Lens ARN. |
| `PillarId` | string | body | yes | length 1..64 |  |
| `QuestionId` | string | body | yes | length 1..128 |  |
| `ChoiceId` | string | body | yes | length 1..64 |  |

Response (`ListCheckDetailsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CheckDetails` | list<[CheckDetail](shapes-1.md#checkdetail)> | body |  | The details about the Trusted Advisor checks related to the Well-Architected best practice. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCheckSummaries`

- List of Trusted Advisor checks summarized for all accounts related to the workload.
- HTTP: `POST /workloads/{WorkloadId}/checkSummaries` (success 200)
- CLI: `aws wellarchitected list-check-summaries`
- boto3: `list_check_summaries` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListCheckSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListCheckSummariesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `NextToken` | string | body | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | body | no | range 1..50 |  |
| `LensArn` | string | body | yes |  | Well-Architected Lens ARN. |
| `PillarId` | string | body | yes | length 1..64 |  |
| `QuestionId` | string | body | yes | length 1..128 |  |
| `ChoiceId` | string | body | yes | length 1..64 |  |

Response (`ListCheckSummariesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CheckSummaries` | list<[CheckSummary](shapes-1.md#checksummary)> | body |  | List of Trusted Advisor summaries related to the Well-Architected best practice. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListLensReviewImprovements`

- List the improvements of a particular lens review.
- HTTP: `GET /workloads/{WorkloadId}/lensReviews/{LensAlias}/improvements` (success 200)
- CLI: `aws wellarchitected list-lens-review-improvements`
- boto3: `list_lens_review_improvements` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListLensReviewImprovements`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListLensReviewImprovementsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `PillarId` | string | query `PillarId` | no | length 1..64 |  |
| `MilestoneNumber` | integer | query `MilestoneNumber` | no | range 1..100 |  |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results to return for this request. |
| `QuestionPriority` | [QuestionPriority](shapes-1.md#questionpriority) | query `QuestionPriority` | no |  | The priority of the question. |

Response (`ListLensReviewImprovementsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `MilestoneNumber` | integer | body | range 1..100 |  |
| `LensAlias` | string | body | length 1..128 |  |
| `LensArn` | string | body |  | The ARN for the lens. |
| `ImprovementSummaries` | list<[ImprovementSummary](shapes-2.md#improvementsummary)> | body |  |  |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListLensReviews`

- List lens reviews for a particular workload.
- HTTP: `GET /workloads/{WorkloadId}/lensReviews` (success 200)
- CLI: `aws wellarchitected list-lens-reviews`
- boto3: `list_lens_reviews` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListLensReviews`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListLensReviewsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `MilestoneNumber` | integer | query `MilestoneNumber` | no | range 1..100 |  |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 |  |

Response (`ListLensReviewsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `MilestoneNumber` | integer | body | range 1..100 |  |
| `LensReviewSummaries` | list<[LensReviewSummary](shapes-2.md#lensreviewsummary)> | body |  |  |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListLensShares`

- List the lens shares associated with the lens.
- HTTP: `GET /lenses/{LensAlias}/shares` (success 200)
- CLI: `aws wellarchitected list-lens-shares`
- boto3: `list_lens_shares` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListLensShares`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListLensSharesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `SharedWithPrefix` | string | query `SharedWithPrefix` | no | length ..100 | The Amazon Web Services account ID, organization ID, or organizational unit (OU) ID with which the lens is shared. |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of results to return for this request. |
| `Status` | [ShareStatus](shapes-2.md#sharestatus) | query `Status` | no |  |  |

Response (`ListLensSharesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LensShareSummaries` | list<[LensShareSummary](shapes-2.md#lenssharesummary)> | body |  | A list of lens share summaries. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListLenses`

- List the available lenses.
- HTTP: `GET /lenses` (success 200)
- CLI: `aws wellarchitected list-lenses`
- boto3: `list_lenses` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListLenses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListLensesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 |  |
| `LensType` | [LensType](shapes-1.md#lenstype) | query `LensType` | no |  | The type of lenses to be returned. |
| `LensStatus` | [LensStatusType](shapes-1.md#lensstatustype) | query `LensStatus` | no |  | The status of lenses to be returned. |
| `LensName` | string | query `LensName` | no | length 1..128 |  |

Response (`ListLensesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LensSummaries` | list<[LensSummary](shapes-1.md#lenssummary)> | body |  |  |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListMilestones`

- List all milestones for an existing workload.
- HTTP: `POST /workloads/{WorkloadId}/milestonesSummaries` (success 200)
- CLI: `aws wellarchitected list-milestones`
- boto3: `list_milestones` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListMilestones`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListMilestonesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `NextToken` | string | body | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | body | no | range 1..50 |  |

Response (`ListMilestonesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `MilestoneSummaries` | list<[MilestoneSummary](shapes-2.md#milestonesummary)> | body |  |  |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListNotifications`

- List lens notifications.
- HTTP: `POST /notifications` (success 200)
- CLI: `aws wellarchitected list-notifications`
- boto3: `list_notifications` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListNotifications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListNotificationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | body | no | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `NextToken` | string | body | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of results to return for this request. |
| `ResourceArn` | string | body | no | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The ARN for the related resource for the notification.<br>Note:<br>Only one of `WorkloadID` or `ResourceARN` should be specified. |

Response (`ListNotificationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NotificationSummaries` | list<[NotificationSummary](shapes-1.md#notificationsummary)> | body |  | List of lens notification summaries in a workload. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListProfileNotifications`

- List profile notifications.
- HTTP: `GET /profileNotifications` (success 200)
- CLI: `aws wellarchitected list-profile-notifications`
- boto3: `list_profile_notifications` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListProfileNotifications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListProfileNotificationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | query `WorkloadId` | no | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 |  |

Response (`ListProfileNotificationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NotificationSummaries` | list<[ProfileNotificationSummary](shapes-1.md#profilenotificationsummary)> | body |  | Notification summaries. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListProfileShares`

- List profile shares.
- HTTP: `GET /profiles/{ProfileArn}/shares` (success 200)
- CLI: `aws wellarchitected list-profile-shares`
- boto3: `list_profile_shares` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListProfileShares`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListProfileSharesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileArn` | string | uri | yes | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `SharedWithPrefix` | string | query `SharedWithPrefix` | no | length ..100 | The Amazon Web Services account ID, organization ID, or organizational unit (OU) ID with which the profile is shared. |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of results to return for this request. |
| `Status` | [ShareStatus](shapes-2.md#sharestatus) | query `Status` | no |  |  |

Response (`ListProfileSharesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileShareSummaries` | list<[ProfileShareSummary](shapes-2.md#profilesharesummary)> | body |  | Profile share summaries. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListProfiles`

- List profiles.
- HTTP: `GET /profileSummaries` (success 200)
- CLI: `aws wellarchitected list-profiles`
- boto3: `list_profiles` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListProfiles`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListProfilesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileNamePrefix` | string | query `ProfileNamePrefix` | no | length ..100 | An optional string added to the beginning of each profile name returned in the results. |
| `ProfileOwnerType` | [ProfileOwnerType](shapes-1.md#profileownertype) | query `ProfileOwnerType` | no |  | Profile owner type. |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 |  |

Response (`ListProfilesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileSummaries` | list<[ProfileSummary](shapes-1.md#profilesummary)> | body |  | Profile summaries. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListReviewTemplateAnswers`

- List the answers of a review template.
- HTTP: `GET /reviewTemplates/{TemplateArn}/lensReviews/{LensAlias}/answers` (success 200)
- CLI: `aws wellarchitected list-review-template-answers`
- boto3: `list_review_template_answers` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListReviewTemplateAnswers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListReviewTemplateAnswersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The ARN of the review template. |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `PillarId` | string | query `PillarId` | no | length 1..64 |  |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of results to return for this request. |

Response (`ListReviewTemplateAnswersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | body | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The ARN of the review template. |
| `LensAlias` | string | body | length 1..128 |  |
| `AnswerSummaries` | list<[ReviewTemplateAnswerSummary](shapes-1.md#reviewtemplateanswersummary)> | body |  | List of answer summaries of a lens review in a review template. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListReviewTemplates`

- List review templates.
- HTTP: `GET /reviewTemplates` (success 200)
- CLI: `aws wellarchitected list-review-templates`
- boto3: `list_review_templates` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListReviewTemplates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListReviewTemplatesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 |  |

Response (`ListReviewTemplatesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReviewTemplates` | list<[ReviewTemplateSummary](shapes-2.md#reviewtemplatesummary)> | body |  | List of review templates. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListShareInvitations`

- List the share invitations.<br>`WorkloadNamePrefix`, `LensNamePrefix`, `ProfileNamePrefix`, and `TemplateNamePrefix` are mutually exclusive. Use the parameter that matches your `ShareResourceType`.
- HTTP: `GET /shareInvitations` (success 200)
- CLI: `aws wellarchitected list-share-invitations`
- boto3: `list_share_invitations` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListShareInvitations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListShareInvitationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadNamePrefix` | string | query `WorkloadNamePrefix` | no | length ..100 |  |
| `LensNamePrefix` | string | query `LensNamePrefix` | no | length ..100 | An optional string added to the beginning of each lens name returned in the results. |
| `ShareResourceType` | [ShareResourceType](shapes-2.md#shareresourcetype) | query `ShareResourceType` | no |  | The type of share invitations to be returned. |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of results to return for this request. |
| `ProfileNamePrefix` | string | query `ProfileNamePrefix` | no | length ..100 | An optional string added to the beginning of each profile name returned in the results. |
| `TemplateNamePrefix` | string | query `TemplateNamePrefix` | no | length ..100; pattern `^[A-Za-z0-9-_.,:/()@!&?#+'’\s]+$` | An optional string added to the beginning of each review template name returned in the results. |

Response (`ListShareInvitationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ShareInvitationSummaries` | list<[ShareInvitationSummary](shapes-2.md#shareinvitationsummary)> | body |  | List of share invitation summaries in a workload. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- List the tags for a resource.<br>Note:<br>The WorkloadArn parameter can be a workload ARN, a custom lens ARN, a profile ARN, or review template ARN.
- HTTP: `GET /tags/{WorkloadArn}` (success 200)
- CLI: `aws wellarchitected list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListTagsForResource`

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadArn` | string | uri | yes |  |  |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..50 | The tags for the resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTemplateShares`

- List review template shares.
- HTTP: `GET /templates/shares/{TemplateArn}` (success 200)
- CLI: `aws wellarchitected list-template-shares`
- boto3: `list_template_shares` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListTemplateShares`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTemplateSharesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `SharedWithPrefix` | string | query `SharedWithPrefix` | no | length ..100 | The Amazon Web Services account ID, organization ID, or organizational unit (OU) ID with which the profile is shared. |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of results to return for this request. |
| `Status` | [ShareStatus](shapes-2.md#sharestatus) | query `Status` | no |  |  |

Response (`ListTemplateSharesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | body | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `TemplateShareSummaries` | list<[TemplateShareSummary](shapes-2.md#templatesharesummary)> | body |  | A review template share summary return object. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListWorkloadShares`

- List the workload shares associated with the workload.
- HTTP: `GET /workloads/{WorkloadId}/shares` (success 200)
- CLI: `aws wellarchitected list-workload-shares`
- boto3: `list_workload_shares` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListWorkloadShares`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListWorkloadSharesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `SharedWithPrefix` | string | query `SharedWithPrefix` | no | length ..100 | The Amazon Web Services account ID, organization ID, or organizational unit (OU) ID with which the workload is shared. |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of results to return for this request. |
| `Status` | [ShareStatus](shapes-2.md#sharestatus) | query `Status` | no |  |  |

Response (`ListWorkloadSharesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `WorkloadShareSummaries` | list<[WorkloadShareSummary](shapes-2.md#workloadsharesummary)> | body |  |  |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListWorkloads`

- Paginated list of workloads.
- HTTP: `POST /workloadsSummaries` (success 200)
- CLI: `aws wellarchitected list-workloads`
- boto3: `list_workloads` (client `wellarchitected`)
- IAM actions: `wellarchitected:ListWorkloads`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListWorkloadsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadNamePrefix` | string | body | no | length ..100 |  |
| `NextToken` | string | body | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of results to return for this request. |

Response (`ListWorkloadsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadSummaries` | list<[WorkloadSummary](shapes-2.md#workloadsummary)> | body |  |  |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutAgentPreferences`

- Creates or replaces the caller's Well-Architected Agent preferences. Each supplied update sets the desired state of one preference. Preferences not named in the request are left unchanged. Enabling or disabling is performed synchronously, so a failure to reach the requested state is returned as a modeled exception rather than a FAILED status. On success the operation returns an empty response. Call GetAgentPreferences to read the resulting state. The account the preferences belong to is inferred from the caller's authorization context.
- HTTP: `PUT /api/v1/agent-preferences`
- CLI: `aws wellarchitected put-agent-preferences`
- boto3: `put_agent_preferences` (client `wellarchitected`)
- IAM actions: `wellarchitected:PutAgentPreferences`
- Idempotent

Request (`PutAgentPreferencesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `preferences` | list<[PreferenceUpdate](shapes-1.md#preferenceupdate)> | body | yes | length 1..50 | Preference updates to apply. A given preference key may appear at most once. |

Response (`PutAgentPreferencesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutAgentProfilePolicy`

- Attaches or replaces a resource-based policy on an Agent Profile. The policy controls cross-account access to the profile and its child resources such as recommendations, goals, and contexts. Only the profile owner can call this operation. The policy must be valid IAM JSON with Allow-only statements and no negation condition operators.
- HTTP: `PUT /api/v1/agent-profiles/{profileArn}/policy`
- CLI: `aws wellarchitected put-agent-profile-policy`
- boto3: `put_agent_profile_policy` (client `wellarchitected`)
- IAM actions: `wellarchitected:PutAgentProfilePolicy`
- Idempotent

Request (`PutAgentProfilePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The ARN of the Agent Profile to attach the policy to. |
| `policy` | string | body | yes | length 1..51200; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The IAM resource-based policy document in JSON format. Maximum size 50KB. |

Response (`PutAgentProfilePolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutAgentRecommendationFeedback`

- Submits user feedback on a recommendation to help improve future optimization suggestions and track implementation outcomes.
- HTTP: `PUT /api/v1/agent-recommendations/{recommendationArn}/feedback`
- CLI: `aws wellarchitected put-agent-recommendation-feedback`
- boto3: `put_agent_recommendation_feedback` (client `wellarchitected`)
- IAM actions: `wellarchitected:PutAgentRecommendationFeedback`
- Idempotent

Request (`PutAgentRecommendationFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the recommendation to provide feedback for. |
| `type` | [RecommendationFeedbackType](shapes-1.md#recommendationfeedbacktype) | body | yes |  | The type of feedback being provided. |
| `feedbackCategory` | [FeedbackCategory](shapes-1.md#feedbackcategory) | body | no |  | Optional category classifying the nature of the feedback. |
| `comments` | string | body | no | length 1..4096; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}\r\n])+$`; sensitive | Optional comments providing additional context about the feedback. |

Response (`PutAgentRecommendationFeedbackResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutAgentRecommendationPolicy`

- Attaches or replaces a resource-based policy on an individual Agent Recommendation. The policy controls cross-account access to the recommendation and its child resources such as items and remediations. The recommendation owner or any principal with profile write access on the parent profile can call this operation. The policy must be valid IAM JSON with Allow-only statements and no negation condition operators.
- HTTP: `PUT /api/v1/agent-recommendations/{recommendationArn}/policy`
- CLI: `aws wellarchitected put-agent-recommendation-policy`
- boto3: `put_agent_recommendation_policy` (client `wellarchitected`)
- IAM actions: `wellarchitected:PutAgentRecommendationPolicy`
- Idempotent

Request (`PutAgentRecommendationPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ARN of the Agent Recommendation to attach the policy to. |
| `policy` | string | body | yes | length 1..51200; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The IAM resource-based policy document in JSON format. Maximum size 50KB. |

Response (`PutAgentRecommendationPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `SendAgentOrganizationalReportDataToS3`

- Writes the data artifact for a completed Organizational Report directly into a caller-owned S3 bucket. The artifact is written in the requested format to the supplied bucketArn and objectKey, and the resulting S3 location is returned in deliveredTo. This operation creates an S3 object and should not be retried indiscriminately. To download the artifact through a short-lived presigned URL instead, use GetAgentOrganizationalReportData.
- HTTP: `POST /api/v1/agent-organizational-reports/{reportId}/send-to-s3` (success 200)
- CLI: `aws wellarchitected send-agent-organizational-report-data-to-s3`
- boto3: `send_agent_organizational_report_data_to_s3` (client `wellarchitected`)
- IAM actions: `wellarchitected:SendAgentOrganizationalReportDataToS3`

Request (`SendAgentOrganizationalReportDataToS3Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Identifier of the report whose data is being delivered. |
| `format` | [OrganizationalReportFormat](shapes-1.md#organizationalreportformat) | body | yes |  | Format of the delivered artifact (CSV, JSON, or PARQUET). |
| `bucketArn` | string | body | yes | length 1..2048; pattern `^arn:[^:]+:s3:::.+$` | ARN of the caller-owned S3 bucket that will receive the artifact. |
| `objectKey` | string | body | yes | length 1..1024 | S3 object key under bucketArn where the artifact will be written. |

Response (`SendAgentOrganizationalReportDataToS3Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `deliveredTo` | string | body |  | S3 URI (format s3://bucket/key) where the artifact was written. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartAgentRecommendationGeneration`

- Starts a recommendation generation process for the specified agent profile. This asynchronous operation returns immediately. Use `GetAgentRecommendationGeneration` to check the status of the generation.<br>Currently, only the `ARCHITECTURE` recommendation type is supported. `RESOURCE` and `APPLICATION` recommendations are generated only by the scheduled generation cycle and cannot be started with this operation.<br>For the `ARCHITECTURE` type, the generation analyzes the infrastructure as code (IaC) template that you specify in `additionalContext`, and returns updated templates with best practice fixes applied. You must specify `scope` and `additionalContext`. You can optionally specify `name`.<br>Architecture review generations are subject to a daily quota for each profile. For more information, see [Quotas and limits](https://docs.aws.amazon.com/wellarchitected/latest/userguide/agent-quotas.html) in the Amazon Web Services Well-Architected User Guide.
- HTTP: `POST /api/v1/agent-profiles/{profileArn}/generations`
- CLI: `aws wellarchitected start-agent-recommendation-generation`
- boto3: `start_agent_recommendation_generation` (client `wellarchitected`)
- IAM actions: `wellarchitected:StartAgentRecommendationGeneration`
- Idempotent

Request (`StartAgentRecommendationGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the optimization profile to use for generating recommendations. |
| `types` | list<[RecommendationType](shapes-1.md#recommendationtype)> | body | yes | length 1..2 | The types of recommendations to generate. You can specify up to two types in a single request. Currently, only `ARCHITECTURE` is supported for this operation. |
| `name` | string | body | no | length 1..128; pattern `^[A-Za-z0-9_-]+$` | An optional name for this generation that identifies the architecture review in the console and in `ListAgentRecommendationGenerations` results. Applies to `ARCHITECTURE` type only. Must be absent for other types. |
| `additionalContext` | document | body | no | sensitive | The location of the infrastructure as code (IaC) template to review, and the lenses to review it against. Required for the `ARCHITECTURE` type. Must be absent for other types. Specify a JSON object with the following members:<br>- `s3Uri`: The Amazon S3 URI of the IaC template, .zip archive, or folder to review.<br>- `s3VersionId`: The version ID of the Amazon S3 object. If you omit this member, the current version is used.<br>- `lensArns`: The ARNs of the lenses to review against. Only `arn:aws:wellarchitected::aws:lens/wellarchitected` is supported. |
| `scope` | [Scope](shapes-2.md#scope) | body | no |  | Defines which pillars, goals, and items the review covers. Required for the `ARCHITECTURE` type. Must be absent for other types. |

Response (`StartAgentRecommendationGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the recommendation generation. |
| `profileArn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile used for this generation. |
| `name` | string | body |  | The name of the recommendation generation. |
| `status` | [GenerationStatus](shapes-1.md#generationstatus) | body |  | The current status of the recommendation generation. |
| `estimatedCompletionTime` | timestamp | body |  | The estimated time for the generation to complete. |
| `createdBy` | string | body | length 1..128 | The identifier of the user or system that started this generation. |
| `createdAt` | timestamp | body |  | The timestamp when the generation was started. |
| `lastModifiedBy` | string | body | length 1..128 | The identifier of the user or system that last modified this generation. |
| `lastModifiedAt` | timestamp | body |  | The timestamp when the generation was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Adds one or more tags to the specified resource.<br>Note:<br>The WorkloadArn parameter can be a workload ARN, a custom lens ARN, a profile ARN, or review template ARN.
- HTTP: `POST /tags/{WorkloadArn}` (success 200)
- CLI: `aws wellarchitected tag-resource`
- boto3: `tag_resource` (client `wellarchitected`)
- IAM actions: `wellarchitected:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadArn` | string | uri | yes |  |  |
| `Tags` | map<string, string> | body | yes | length 1..50 | The tags for the resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Deletes specified tags from a resource.<br>Note:<br>The WorkloadArn parameter can be a workload ARN, a custom lens ARN, a profile ARN, or review template ARN.<br>To specify multiple tags, use separate tagKeys parameters, for example:<br>`DELETE /tags/WorkloadArn?tagKeys=key1&tagKeys=key2`
- HTTP: `DELETE /tags/{WorkloadArn}` (success 200)
- CLI: `aws wellarchitected untag-resource`
- boto3: `untag_resource` (client `wellarchitected`)
- IAM actions: `wellarchitected:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadArn` | string | uri | yes |  |  |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | A list of tag keys. Existing tags of the resource whose keys are members of this list are removed from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateAgentContext`

- Updates an existing context associated with a profile.
- HTTP: `PUT /api/v1/agent-profiles/{profileArn}/contexts/{id}`
- CLI: `aws wellarchitected update-agent-context`
- boto3: `update_agent_context` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateAgentContext`
- Idempotent

Request (`UpdateAgentContextRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile containing the context. |
| `id` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the context to update. |
| `title` | string | body | no | length 1..1000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The updated title of the context. |
| `content` | [ContextContent](shapes-1.md#contextcontent) | body | no |  | The updated typed content of the context. The structure contains application-specific fields such as account IDs, Regions, services, and resource types. |

Response (`UpdateAgentContextResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `context` | [ContextSummary](shapes-1.md#contextsummary) | body |  | The updated context summary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAgentGoal`

- Updates the pillars and title of an existing goal associated with a profile.
- HTTP: `PUT /api/v1/agent-profiles/{profileArn}/goals/{id}`
- CLI: `aws wellarchitected update-agent-goal`
- boto3: `update_agent_goal` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateAgentGoal`
- Idempotent

Request (`UpdateAgentGoalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile containing the goal to update. |
| `id` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the goal to update. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | body | no | length 1..5 | The updated pillars for the goal. Pillars define the optimization focus areas such as cost, performance, resilience, and operational excellence. |
| `title` | string | body | no | length 1..1000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The updated title for the goal. Maximum length of 1000 characters. |
| `description` | string | body | no | length 1..4000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | A description of the goal. |

Response (`UpdateAgentGoalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `goal` | [GoalSummary](shapes-1.md#goalsummary) | body |  | The updated goal summary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAgentOrganizationalProfile`

- Updates an Organizational Profile. Organizational Profiles are specific to Profiles created using AWS Organizations integration. Include only the fields you want to change; any field you omit from the request keeps its current value.<br>To clear an optional text field, supply an empty string for it; the field is then unset, and a subsequent read omits it rather than returning an empty string. Omitting the field from the request leaves the stored value in place. `description` and `businessOverview` can be cleared this way. `displayName` cannot be cleared because a display name is required, though you can change it. `pillars` cannot be cleared because a profile must target at least one pillar.<br>`organizationalAggregationConfiguration` behaves differently because it is a structure rather than a text field. Supplying it with both its `organizationalUnits` and `accounts` lists empty removes every monitored organizational unit and account, but the field itself remains set: a subsequent read returns the structure with two empty lists rather than omitting it. Omitting the field from the request keeps the stored boundary.
- HTTP: `PUT /api/v1/agent-organizational-profiles/{profileArn}`
- CLI: `aws wellarchitected update-agent-organizational-profile`
- boto3: `update_agent_organizational_profile` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateAgentOrganizationalProfile`
- Idempotent

Request (`UpdateAgentOrganizationalProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the organizational profile to update. |
| `displayName` | string | body | no | length 3..128; pattern `^[\P{C}]+$`; sensitive | The updated display name of the organizational profile. Omit this field to keep the current display name. A display name is required, so it cannot be cleared. |
| `description` | string | body | no | length ..512; pattern `^[\P{C}]*$`; sensitive | The updated description of the organizational profile. Omit this field to keep the current description, or supply an empty string to clear it; a cleared description is read back as absent rather than as an empty string. |
| `businessOverview` | string | body | no | length ..512; pattern `^[\P{C}]*$`; sensitive | The updated business overview for the organizational profile. Omit this field to keep the current business overview, or supply an empty string to clear it; a cleared business overview is read back as absent rather than as an empty string. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | body | no | length 1..5 | The updated Amazon Web Services Well-Architected Framework pillars for the organizational profile. Omit this field to keep the current pillars. A profile must target at least one pillar, so an empty list is rejected. |
| `deletionProtection` | boolean | body | no |  | Indicates whether deletion protection is enabled for the organizational profile. |
| `organizationalAggregationConfiguration` | [OrganizationalAggregationConfiguration](shapes-1.md#organizationalaggregationconfiguration) | body | no |  | The organizational monitoring boundary. Contains organizational unit or root entries and individual account entries that define the scope for the profile. Omit this field to keep the current boundary, or supply this structure with both its `organizationalUnits` and `accounts` lists empty to remove every monitored organizational unit and account. The field remains set either way — an emptied boundary is read back as a structure with two empty lists, not as an absent field. |

Response (`UpdateAgentOrganizationalProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..128; pattern `^[a-zA-Z0-9_-]+$` | The system name of the updated organizational profile. |
| `displayName` | string | body | length 3..128; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The display name of the updated organizational profile. |
| `description` | string | body | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | A description of the updated organizational profile. |
| `businessOverview` | string | body | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | The business overview of the updated organizational profile. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | body | length 1..5 | The Amazon Web Services Well-Architected Framework pillars associated with the updated organizational profile. |
| `deletionProtection` | boolean | body | model default `true` | Indicates whether deletion protection is enabled. |
| `organizationId` | string | body |  | The identifier of the Amazon Web Services Organization this profile belongs to. |
| `organizationalAggregationConfiguration` | [OrganizationalAggregationConfiguration](shapes-1.md#organizationalaggregationconfiguration) | body |  | The organizational monitoring boundary for the updated profile. |
| `arn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the updated organizational profile. |
| `eligibleForScheduledGeneration` | boolean | body |  | Indicates whether the profile is valid for scheduled recommendation generation. |
| `eligibleForArchitectureGeneration` | boolean | body |  | Indicates whether the profile is valid for manual architecture generation. |
| `fieldErrors` | map<string, string> | body | length ..100 | A map of field paths to error messages for invalid or missing input fields. |
| `createdBy` | string | body | length 1..128 | The identifier of the user or system that created this organizational profile. |
| `createdAt` | timestamp | body |  | The timestamp when the organizational profile was created. |
| `lastModifiedBy` | string | body | length 1..128 | The identifier of the user or system that last modified this organizational profile. |
| `lastModifiedAt` | timestamp | body |  | The timestamp when the organizational profile was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAgentProfile`

- Updates an existing optimization profile's configuration, including its pillars, execution role, and aggregation settings. Include only the fields you want to change. Any field you omit from the request keeps its current value, so you do not need to retrieve the profile first and resend the fields you are not changing.<br>To clear an optional text field, supply an empty string for it; the field is then unset, and a subsequent read omits it rather than returning an empty string. Omitting the field from the request leaves the stored value in place. `description` and `businessOverview` can be cleared this way. `displayName` cannot be cleared because a display name is required, though you can change it. `pillars` cannot be cleared because a profile must target at least one pillar.<br>`aggregationConfiguration` behaves differently because it is a list of per-account configurations rather than a text field. Supplying an empty list removes every account entry, but the field itself remains set: a subsequent read returns an empty list rather than omitting the field. Omitting it from the request keeps the stored entries.
- HTTP: `PUT /api/v1/agent-profiles/{profileArn}`
- CLI: `aws wellarchitected update-agent-profile`
- boto3: `update_agent_profile` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateAgentProfile`, `iam:PassRole`
- Idempotent

Request (`UpdateAgentProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile to update. |
| `displayName` | string | body | no | length 3..128; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The updated display name of the profile. Omit this field to keep the current display name. A display name is required, so it cannot be cleared. |
| `description` | string | body | no | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | The updated description of the profile. Omit this field to keep the current description, or supply an empty string to clear it; a cleared description is read back as absent rather than as an empty string. |
| `executionRoleArn` | string | body | no | length ..2048; pattern `^arn:([a-z\-]+):iam::\d{12}:role/(service-role/)?[a-zA-Z0-9+=,.@\-_]+$` | The updated ARN of the IAM execution role. Omit this field to keep the current execution role. |
| `aggregationConfiguration` | list<[AggregationConfiguration](shapes-1.md#aggregationconfiguration)> | body | no | length 0..1000 | The updated aggregation configuration, as a list of per-account entries. Omit this field to keep the current entries, or supply an empty list to remove them all. The field remains set either way — an emptied configuration is read back as an empty list, not as an absent field. |
| `businessOverview` | string | body | no | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | The updated business overview for the profile. Omit this field to keep the current business overview, or supply an empty string to clear it; a cleared business overview is read back as absent rather than as an empty string. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | body | no | length 1..5 | The updated Amazon Web Services Well-Architected Framework pillars for the profile. Omit this field to keep the current pillars. A profile must target at least one pillar, so an empty list is rejected. |
| `deletionProtection` | boolean | body | no |  | Indicates whether deletion protection is enabled for the profile. |

Response (`UpdateAgentProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..128; pattern `^[a-zA-Z0-9_-]+$` | The system name of the updated profile. |
| `displayName` | string | body | length 3..128; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The display name of the updated profile. |
| `description` | string | body | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | A description of the updated profile. |
| `businessOverview` | string | body | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | The business overview of the updated profile. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | body | length 1..5 | The Amazon Web Services Well-Architected Framework pillars associated with the updated profile. |
| `deletionProtection` | boolean | body | model default `true` | Indicates whether deletion protection is enabled. |
| `executionRoleArn` | string | body | length ..2048; pattern `^arn:([a-z\-]+):iam::\d{12}:role/(service-role/)?[a-zA-Z0-9+=,.@\-_]+$` | The ARN of the IAM execution role. |
| `aggregationConfiguration` | list<[AggregationConfiguration](shapes-1.md#aggregationconfiguration)> | body | length 0..1000 | The aggregation configuration. |
| `arn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the updated profile. |
| `eligibleForScheduledGeneration` | boolean | body |  | Indicates whether the profile is valid for scheduled recommendation generation. |
| `eligibleForArchitectureGeneration` | boolean | body |  | Indicates whether the profile is valid for manual architecture generation. |
| `fieldErrors` | map<string, string> | body | length ..100 | A map of field paths to error messages for invalid or missing input fields. |
| `createdBy` | string | body | length 1..128 | The identifier of the user or system that created this profile. |
| `createdAt` | timestamp | body |  | The timestamp when the profile was created. |
| `lastModifiedBy` | string | body | length 1..128 | The identifier of the user or system that last modified this profile. |
| `lastModifiedAt` | timestamp | body |  | The timestamp when the profile was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAgentRecommendationStatus`

- Updates the status of a recommendation to track its progress through the implementation lifecycle.
- HTTP: `PATCH /api/v1/agent-recommendations/{recommendationArn}/status`
- CLI: `aws wellarchitected update-agent-recommendation-status`
- boto3: `update_agent_recommendation_status` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateAgentRecommendationStatus`
- Idempotent

Request (`UpdateAgentRecommendationStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the recommendation to update. |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | body | yes |  | The new status to assign to the recommendation. |
| `updateReason` | string | body | no | length 1..4096; sensitive | A free-text reason explaining this status update. |

Response (`UpdateAgentRecommendationStatusResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAnswer`

- Update the answer to a specific question in a workload review.
- HTTP: `PATCH /workloads/{WorkloadId}/lensReviews/{LensAlias}/answers/{QuestionId}` (success 200)
- CLI: `aws wellarchitected update-answer`
- boto3: `update_answer` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateAnswer`

Request (`UpdateAnswerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `QuestionId` | string | uri | yes | length 1..128 |  |
| `SelectedChoices` | list<string> | body | no |  |  |
| `ChoiceUpdates` | map<string, [ChoiceUpdate](shapes-1.md#choiceupdate)> | body | no |  | A list of choices to update on a question in your workload. The String key corresponds to the choice ID to be updated. |
| `Notes` | string | body | no | length ..2084 |  |
| `IsApplicable` | boolean | body | no |  |  |
| `Reason` | [AnswerReason](shapes-1.md#answerreason) | body | no |  | The reason why a question is not applicable to your workload. |

Response (`UpdateAnswerOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAlias` | string | body | length 1..128 |  |
| `LensArn` | string | body |  | The ARN for the lens. |
| `Answer` | [Answer](shapes-2.md#answer) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateGlobalSettings`

- Update whether the Amazon Web Services account is opted into organization sharing and discovery integration features.
- HTTP: `PATCH /global-settings` (success 200)
- CLI: `aws wellarchitected update-global-settings`
- boto3: `update_global_settings` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateGlobalSettings`

Request (`UpdateGlobalSettingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `OrganizationSharingStatus` | [OrganizationSharingStatus](shapes-1.md#organizationsharingstatus) | body | no |  | The status of organization sharing settings. |
| `DiscoveryIntegrationStatus` | [DiscoveryIntegrationStatus](shapes-1.md#discoveryintegrationstatus) | body | no |  | The status of discovery support settings. |
| `JiraConfiguration` | [AccountJiraConfigurationInput](shapes-1.md#accountjiraconfigurationinput) | body | no |  | The status of Jira integration settings. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateIntegration`

- Update integration features.
- HTTP: `POST /workloads/{WorkloadId}/updateIntegration` (success 200)
- CLI: `aws wellarchitected update-integration`
- boto3: `update_integration` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateIntegration`

Request (`UpdateIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `ClientRequestToken` | string | body | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |
| `IntegratingService` | [IntegratingService](shapes-1.md#integratingservice) | body | yes |  | Which integrated service to update. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateLensReview`

- Update lens review for a particular workload.
- HTTP: `PATCH /workloads/{WorkloadId}/lensReviews/{LensAlias}` (success 200)
- CLI: `aws wellarchitected update-lens-review`
- boto3: `update_lens_review` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateLensReview`

Request (`UpdateLensReviewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `LensNotes` | string | body | no | length ..2084 |  |
| `PillarNotes` | map<string, string> | body | no |  |  |
| `JiraConfiguration` | [JiraSelectedQuestionConfiguration](shapes-2.md#jiraselectedquestionconfiguration) | body | no |  | Configuration of the Jira integration. |

Response (`UpdateLensReviewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensReview` | [LensReview](shapes-2.md#lensreview) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateProfile`

- Update a profile.
- HTTP: `PATCH /profiles/{ProfileArn}` (success 200)
- CLI: `aws wellarchitected update-profile`
- boto3: `update_profile` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateProfile`

Request (`UpdateProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileArn` | string | uri | yes | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `ProfileDescription` | string | body | no | length 3..100 | The profile description. |
| `ProfileQuestions` | list<[ProfileQuestionUpdate](shapes-1.md#profilequestionupdate)> | body | no |  | Profile questions. |

Response (`UpdateProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Profile` | [Profile](shapes-1.md#profile) | body |  | The profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateReviewTemplate`

- Update a review template.
- HTTP: `PATCH /reviewTemplates/{TemplateArn}` (success 200)
- CLI: `aws wellarchitected update-review-template`
- boto3: `update_review_template` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateReviewTemplate`

Request (`UpdateReviewTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `TemplateName` | string | body | no | length 3..100; pattern `^[A-Za-z0-9-_.,:/()@!&?#+'’\s]+$` | The review template name. |
| `Description` | string | body | no | length 3..250; pattern `^[A-Za-z0-9-_.,:/()@!&?#+'’\s]+$` | The review template description. |
| `Notes` | string | body | no | length ..2084 |  |
| `LensesToAssociate` | list<string> | body | no | length 1..10 | A list of lens aliases or ARNs to apply to the review template. |
| `LensesToDisassociate` | list<string> | body | no | length 1..10 | A list of lens aliases or ARNs to unapply to the review template. The `wellarchitected` lens cannot be unapplied. |

Response (`UpdateReviewTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReviewTemplate` | [ReviewTemplate](shapes-2.md#reviewtemplate) | body |  | A review template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateReviewTemplateAnswer`

- Update a review template answer.
- HTTP: `PATCH /reviewTemplates/{TemplateArn}/lensReviews/{LensAlias}/answers/{QuestionId}` (success 200)
- CLI: `aws wellarchitected update-review-template-answer`
- boto3: `update_review_template_answer` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateReviewTemplateAnswer`

Request (`UpdateReviewTemplateAnswerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `QuestionId` | string | uri | yes | length 1..128 |  |
| `SelectedChoices` | list<string> | body | no |  |  |
| `ChoiceUpdates` | map<string, [ChoiceUpdate](shapes-1.md#choiceupdate)> | body | no |  | A list of choices to be updated. |
| `Notes` | string | body | no | length ..2084 |  |
| `IsApplicable` | boolean | body | no |  |  |
| `Reason` | [AnswerReason](shapes-1.md#answerreason) | body | no |  | The update reason. |

Response (`UpdateReviewTemplateAnswerOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | body | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `LensAlias` | string | body | length 1..128 |  |
| `Answer` | [ReviewTemplateAnswer](shapes-1.md#reviewtemplateanswer) | body |  | An answer of the question. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateReviewTemplateLensReview`

- Update a lens review associated with a review template.
- HTTP: `PATCH /reviewTemplates/{TemplateArn}/lensReviews/{LensAlias}` (success 200)
- CLI: `aws wellarchitected update-review-template-lens-review`
- boto3: `update_review_template_lens_review` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateReviewTemplateLensReview`

Request (`UpdateReviewTemplateLensReviewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `LensNotes` | string | body | no | length ..2084 |  |
| `PillarNotes` | map<string, string> | body | no |  |  |

Response (`UpdateReviewTemplateLensReviewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | body | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `LensReview` | [ReviewTemplateLensReview](shapes-1.md#reviewtemplatelensreview) | body |  | A lens review of a question. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateShareInvitation`

- Update a workload or custom lens share invitation.<br>Note:<br>This API operation can be called independently of any resource. Previous documentation implied that a workload ARN must be specified.
- HTTP: `PATCH /shareInvitations/{ShareInvitationId}` (success 200)
- CLI: `aws wellarchitected update-share-invitation`
- boto3: `update_share_invitation` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateShareInvitation`

Request (`UpdateShareInvitationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ShareInvitationId` | string | uri | yes | pattern `^[0-9a-f]{32}$` | The ID assigned to the share invitation. |
| `ShareInvitationAction` | [ShareInvitationAction](shapes-2.md#shareinvitationaction) | body | yes |  |  |

Response (`UpdateShareInvitationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ShareInvitation` | [ShareInvitation](shapes-2.md#shareinvitation) | body |  | The updated workload or custom lens share invitation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateWorkload`

- Update an existing workload.
- HTTP: `PATCH /workloads/{WorkloadId}` (success 200)
- CLI: `aws wellarchitected update-workload`
- boto3: `update_workload` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateWorkload`

Request (`UpdateWorkloadInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `WorkloadName` | string | body | no | length 3..100 |  |
| `Description` | string | body | no | length 3..250 |  |
| `Environment` | [WorkloadEnvironment](shapes-2.md#workloadenvironment) | body | no |  |  |
| `AccountIds` | list<string> | body | no | length ..100 |  |
| `AwsRegions` | list<string> | body | no | length ..50 |  |
| `NonAwsRegions` | list<string> | body | no | length ..5 |  |
| `PillarPriorities` | list<string> | body | no |  |  |
| `ArchitecturalDesign` | string | body | no | length ..2048; pattern `^(\|(https?\|ftp):\/\/[^\s/$.?#].[^\s]*)$` |  |
| `ReviewOwner` | string | body | no | length 3..255 |  |
| `IsReviewOwnerUpdateAcknowledged` | boolean | body | no |  | Flag indicating whether the workload owner has acknowledged that the Review owner field is required.<br>If a Review owner is not added to the workload within 60 days of acknowledgement, access to the workload is restricted until an owner is added. |
| `IndustryType` | string | body | no | length ..100 |  |
| `Industry` | string | body | no | length ..100 |  |
| `Notes` | string | body | no | length ..2084 |  |
| `ImprovementStatus` | [WorkloadImprovementStatus](shapes-2.md#workloadimprovementstatus) | body | no |  |  |
| `DiscoveryConfig` | [WorkloadDiscoveryConfig](shapes-2.md#workloaddiscoveryconfig) | body | no |  | Well-Architected discovery configuration settings to associate to the workload. |
| `Applications` | list<string> | body | no | length ..1 | List of AppRegistry application ARNs to associate to the workload. |
| `JiraConfiguration` | [WorkloadJiraConfigurationInput](shapes-2.md#workloadjiraconfigurationinput) | body | no |  | Configuration of the Jira integration. |

Response (`UpdateWorkloadOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Workload` | [Workload](shapes-2.md#workload) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateWorkloadShare`

- Update a workload share.
- HTTP: `PATCH /workloads/{WorkloadId}/shares/{ShareId}` (success 200)
- CLI: `aws wellarchitected update-workload-share`
- boto3: `update_workload_share` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpdateWorkloadShare`

Request (`UpdateWorkloadShareInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ShareId` | string | uri | yes | pattern `^[0-9a-f]{32}$` |  |
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `PermissionType` | [PermissionType](shapes-1.md#permissiontype) | body | yes |  |  |

Response (`UpdateWorkloadShareOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `WorkloadShare` | [WorkloadShare](shapes-2.md#workloadshare) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_wellarchitected.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/wellarchitected/2020-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/wellarchitected/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

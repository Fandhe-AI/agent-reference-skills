---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json
---

# AWS Resilience Hub V2 operations (resiliencehubv2) (part 2/2)

## Signature / Usage

Operations of `resiliencehubv2` (sdkId `resiliencehubv2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateTestTemplate`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v2/create-test-template HTTP/1.1
```

## Options / Props

### `CreateTestTemplate`

- The `CreateTestTemplate` operation creates a custom test template in AWS Resilience Hub. A custom test template defines the fault actions to run, the order to run them in, the test boundary, and the evaluation criteria. You can then create tests for your services from the template. The new template starts at version 1.<br>You don't specify a test duration. The maximum duration of a test run is the duration of the longest chain of actions in the template, up to 720 minutes. Each account has a quota of 100 test templates. If you exceed this quota, the operation fails with a `ServiceQuotaExceededException`.
- HTTP: `POST /v2/create-test-template`
- CLI: `aws resiliencehubv2 create-test-template`
- boto3: `create_test_template` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreateTestTemplate`, `resiliencehub:TagResource`

Request (`CreateTestTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name of the test template. The name must meet the following requirements:<br>- Contains 2-60 letters, numbers, hyphens, or underscores, and starts with a letter or number.<br>- Doesn't start with `aws`, in any combination of uppercase and lowercase letters.<br>- Is unique among the test templates in your account and Region.<br>You can't change the name after you create the template. |
| `description` | string | body | yes | length ..500 | A description of the test template. You must provide a description, and it can't be blank. |
| `testBoundary` | [TestTemplateTestBoundary](shapes-2.md#testtemplatetestboundary) | body | yes |  | The scope of the disruption that the test template simulates. You can't change the test boundary after you create the template. |
| `evaluationCriteria` | [TestTemplateEvaluationCriteria](shapes-2.md#testtemplateevaluationcriteria) | body | yes |  | How AWS Resilience Hub evaluates the runs of tests that you create from this template. |
| `actions` | list<[TestTemplateActionInput](shapes-2.md#testtemplateactioninput)> | body | yes | length ..10 | The fault actions that the test template runs. A template can have up to 10 actions, including wait actions. |
| `tags` | map<string, string> | body | no | length 1..50; sensitive | The tags to add to the test template. |
| `sharingEnabled` | boolean | body | no |  | Specifies whether you share the test template with your organization. To enable sharing, you must be the delegated administrator or the management account of your organization. The default is false. |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request, AWS Resilience Hub ignores the request, but doesn't return an error, and returns the test template that the first request created. |

Response (`CreateTestTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testTemplate` | [TestTemplate](shapes-2.md#testtemplate) | body |  | The test template that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateTestTemplateVersion`

- Creates a new version of a custom test template. You must specify at least one of `evaluationCriteria`, `actions`, or `versionDescription`. Every request creates a new version, even if it matches the previous version. The new version becomes the latest version of the template, and fields that you don't specify keep their values from the previous latest version.<br>Tests that you pinned to an earlier version keep using that version until you update them. You can't create versions of recommended test templates.
- HTTP: `POST /v2/create-test-template-version`
- CLI: `aws resiliencehubv2 create-test-template-version`
- boto3: `create_test_template_version` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreateTestTemplateVersion`

Request (`CreateTestTemplateVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testTemplateArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the test template to create a version of. |
| `evaluationCriteria` | [TestTemplateEvaluationCriteria](shapes-2.md#testtemplateevaluationcriteria) | body | no |  | How AWS Resilience Hub evaluates the runs of tests that use this version. |
| `actions` | list<[TestTemplateActionInput](shapes-2.md#testtemplateactioninput)> | body | no | length ..10 | The fault actions for the new version. When specified, this list replaces all of the actions of the previous version. |
| `versionDescription` | string | body | no | length ..500 | A description of the changes in this version. |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request, AWS Resilience Hub ignores the request, but doesn't return an error. |

Response (`CreateTestTemplateVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testTemplate` | [TestTemplate](shapes-2.md#testtemplate) | body |  | The test template at the new version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteTestTemplate`

- Deletes a custom test template and all of its versions. You can't delete recommended test templates.
- HTTP: `POST /v2/delete-test-template`
- CLI: `aws resiliencehubv2 delete-test-template`
- boto3: `delete_test_template` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:DeleteTestTemplate`
- Idempotent

Request (`DeleteTestTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testTemplateArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the test template to delete. |

Response (`DeleteTestTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testTemplateArn` | string | body | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the deleted test template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetResilienceScore`

- Retrieves the resilience score of a service, or previews it under a proposed scoring configuration.
- HTTP: `POST /v2/get-resilience-score`
- CLI: `aws resiliencehubv2 get-resilience-score`
- boto3: `get_resilience_score` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:GetResilienceScore`
- Read-only

Request (`GetResilienceScoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service to retrieve the score for. |
| `signals` | [ScoringSignals](shapes-2.md#scoringsignals) | body | no |  | The signal settings of a proposed scoring configuration to preview. |
| `scoreThresholds` | [ScoreThresholds](shapes-2.md#scorethresholds) | body | no |  | The score thresholds of a proposed scoring configuration to preview. |

Response (`GetResilienceScoreResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | body | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service. |
| `resilienceScore` | [ResilienceScore](shapes-2.md#resiliencescore) | body |  | The resilience score of the service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetScoringConfiguration`

- Retrieves the active resilience scoring configuration for your account.
- HTTP: `GET /v2/get-scoring-configuration`
- CLI: `aws resiliencehubv2 get-scoring-configuration`
- boto3: `get_scoring_configuration` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:GetScoringConfiguration`
- Read-only

Request (`GetScoringConfigurationRequest`):

(no members)

Response (`GetScoringConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scoringConfiguration` | [ScoringConfiguration](shapes-2.md#scoringconfiguration) | body |  | The active scoring configuration for your account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListServiceScoreEvents`

- Lists score events for a service.
- HTTP: `GET /v2/list-service-score-events`
- CLI: `aws resiliencehubv2 list-service-score-events`
- boto3: `list_service_score_events` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListServiceScoreEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `events`
- Read-only

Request (`ListServiceScoreEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service to list score events for. |
| `startTime` | timestamp | query `startTime` | no |  | The start time for filtering events. |
| `endTime` | timestamp | query `endTime` | no |  | The end time for filtering events. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` | The maximum number of events to return, from 1 to 100. The default is 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` | The token for the next page of results. |

Response (`ListServiceScoreEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `events` | list<[ServiceScoreEvent](shapes-2.md#servicescoreevent)> | body |  | The list of score events. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTestTemplateVersions`

- Lists the versions of a test template. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /v2/list-test-template-versions`
- CLI: `aws resiliencehubv2 list-test-template-versions`
- boto3: `list_test_template_versions` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListTestTemplateVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `testTemplateVersions`
- Read-only

Request (`ListTestTemplateVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testTemplateArn` | string | query `testTemplateArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the test template to list versions for. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` | The maximum number of results to return in a single call. The default is 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` | The token for the next page of results. |

Response (`ListTestTemplateVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testTemplateVersions` | list<[TestTemplateVersionSummary](shapes-2.md#testtemplateversionsummary)> | body |  | The versions of the test template. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTestTemplates`

- Lists the available resilience test templates. A test template is a pre-configured, AWS recommended test that defines which resilience capability to validate.
- HTTP: `GET /v2/list-test-templates`
- CLI: `aws resiliencehubv2 list-test-templates`
- boto3: `list_test_templates` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListTestTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `testTemplates`
- Read-only

Request (`ListTestTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `source` | [TestTemplateSource](shapes-2.md#testtemplatesource) | query `source` | no |  | Filters the test templates by where they come from. If you don't specify a source, the operation returns test templates from all sources. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListTestTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testTemplates` | list<[TestTemplateSummary](shapes-2.md#testtemplatesummary)> | body |  | The list of test template summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTests`

- Lists the tests configured for a service.
- HTTP: `GET /v2/list-tests`
- CLI: `aws resiliencehubv2 list-tests`
- boto3: `list_tests` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListTests`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `tests`
- Read-only

Request (`ListTestsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service to list tests for. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListTestsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tests` | list<[TestSummary](shapes-2.md#testsummary)> | body |  | The list of test summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListUserJourneys`

- Lists user journeys for a system.
- HTTP: `GET /v2/list-user-journeys`
- CLI: `aws resiliencehubv2 list-user-journeys`
- boto3: `list_user_journeys` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListUserJourneys`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `userJourneySummaries`
- Read-only

Request (`ListUserJourneysRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `systemArn` | string | query `systemArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListUserJourneysResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `userJourneySummaries` | list<[UserJourneySummary](shapes-2.md#userjourneysummary)> | body |  | The list of user journey summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutScoringConfiguration`

- Sets the resilience scoring configuration for your account.
- HTTP: `POST /v2/put-scoring-configuration`
- CLI: `aws resiliencehubv2 put-scoring-configuration`
- boto3: `put_scoring_configuration` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:PutScoringConfiguration`
- Idempotent

Request (`PutScoringConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `status` | [EnablementStatus](shapes-2.md#enablementstatus) | body | yes |  | The enablement status of scoring for your account. |
| `scope` | [ScoringConfigurationScope](shapes-2.md#scoringconfigurationscope) | body | yes |  | The scope of the scoring configuration. |
| `signals` | [ScoringSignals](shapes-2.md#scoringsignals) | body | no |  | The settings of the signals that contribute to the resilience score. |
| `scoreThresholds` | [ScoreThresholds](shapes-2.md#scorethresholds) | body | no |  | The score thresholds that define the score bands. |

Response (`PutScoringConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scoringConfiguration` | [ScoringConfiguration](shapes-2.md#scoringconfiguration) | body |  | The saved scoring configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutTestSources`

- Adds or updates the monitoring sources on a test. The operation is transactional — either every source is written or the call fails and nothing is written.
- HTTP: `POST /v2/put-test-sources`
- CLI: `aws resiliencehubv2 put-test-sources`
- boto3: `put_test_sources` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:PutTestSources`

Request (`PutTestSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testId` | string | body | yes | length 1.. | The identifier of the test to add sources to. |
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test belongs to. |
| `testSources` | list<[TestSourceInput](shapes-2.md#testsourceinput)> | body | yes | length 1..5 | The monitoring sources to add or update. |

Response (`PutTestSourcesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartDependencyInsights`

- Starts generating dependency insights for a service. Generation runs asynchronously; the response returns the initial status, and you retrieve the results with GetDependencyInsights. To use this operation, you must have the `resiliencehub:StartDependencyInsights` permission on the service.
- HTTP: `POST /v2/start-dependency-insights` (success 202)
- CLI: `aws resiliencehubv2 start-dependency-insights`
- boto3: `start_dependency_insights` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:StartDependencyInsights`

Request (`StartDependencyInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`StartDependencyInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [DependencyInsightsStatus](shapes-1.md#dependencyinsightsstatus) | body |  | The status of the dependency insights generation. Valid values:<br>- IN_PROGRESS - Insights generation is in progress.<br>- COMPLETED - Insights generation completed successfully.<br>- FAILED - Insights generation failed. Call GetDependencyInsights for the error code and message. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartFailureModeAssessment`

- Starts a failure mode assessment.
- HTTP: `POST /v2/start-failure-mode-assessment`
- CLI: `aws resiliencehubv2 start-failure-mode-assessment`
- boto3: `start_failure_mode_assessment` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:StartFailureModeAssessment`

Request (`StartFailureModeAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`StartFailureModeAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessmentId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the started assessment. |
| `serviceArn` | string | body | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `assessmentStatus` | [AssessmentStatus](shapes-1.md#assessmentstatus) | body |  | The status of the started assessment. |
| `startedAt` | timestamp | body |  | The timestamp when the assessment started. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartTestRun`

- Starts a run of a test. Each run scopes to the current resources in the service and produces a pass or fail outcome.
- HTTP: `POST /v2/start-test-run`
- CLI: `aws resiliencehubv2 start-test-run`
- boto3: `start_test_run` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:StartTestRun`

Request (`StartTestRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testId` | string | body | yes | length 1.. | The identifier of the test to run. |
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test belongs to. |

Response (`StartTestRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testRunId` | string | body | length 1.. | The identifier of the started test run. |
| `status` | [TestRunStatus](shapes-2.md#testrunstatus) | body |  | The status of the started test run. |
| `experimentArns` | list<string> | body |  | The ARNs of the AWS Fault Injection Service (AWS FIS) experiments started for the run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `StopTestRun`

- Stops an in-progress test run.
- HTTP: `POST /v2/stop-test-run`
- CLI: `aws resiliencehubv2 stop-test-run`
- boto3: `stop_test_run` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:StopTestRun`

Request (`StopTestRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testRunId` | string | body | yes | length 1.. | The identifier of the test run to stop. |
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test run belongs to. |

Response (`StopTestRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testRunId` | string | body | length 1.. | The identifier of the stopped test run. |
| `status` | [TestRunStatus](shapes-2.md#testrunstatus) | body |  | The status of the test run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Adds tags to a resource.
- HTTP: `POST /v2/tags/{resourceArn}` (success 200)
- CLI: `aws resiliencehubv2 tag-resource`
- boto3: `tag_resource` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `tags` | map<string, string> | body | yes | length 1..50; sensitive |  |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Removes tags from a resource.
- HTTP: `DELETE /v2/tags/{resourceArn}` (success 200)
- CLI: `aws resiliencehubv2 untag-resource`
- boto3: `untag_resource` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50; sensitive | The tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAssertion`

- Updates a resilience assertion.
- HTTP: `POST /v2/update-assertion`
- CLI: `aws resiliencehubv2 update-assertion`
- boto3: `update_assertion` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:UpdateAssertion`

Request (`UpdateAssertionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `assertionId` | string | body | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the assertion to update. |
| `text` | string | body | no | length 1..1000 | The updated text content of the assertion. |

Response (`UpdateAssertionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assertion` | [Assertion](shapes-1.md#assertion) | body |  | The updated assertion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateDependency`

- Updates a dependency classification.
- HTTP: `POST /v2/update-dependency`
- CLI: `aws resiliencehubv2 update-dependency`
- boto3: `update_dependency` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:UpdateDependency`

Request (`UpdateDependencyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `dependencyId` | string | body | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The identifier of the dependency to update. |
| `criticality` | [DependencyCriticality](shapes-1.md#dependencycriticality) | body | no |  | The updated criticality level of the dependency. |
| `comment` | string | body | no |  | A comment about the dependency. |

Response (`UpdateDependencyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dependencyId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The identifier of the updated dependency. |
| `dependencyName` | string | body |  | The name of the updated dependency. |
| `location` | string | body |  | The location of the dependency. |
| `criticality` | [DependencyCriticality](shapes-1.md#dependencycriticality) | body |  | The criticality level of the dependency. |
| `comment` | string | body |  | The comment about the dependency. |
| `provider` | string | body |  | The provider of the dependency. |
| `updatedAt` | timestamp | body |  | The timestamp when the dependency was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateFailureModeFinding`

- Updates an existing finding.
- HTTP: `POST /v2/update-failure-mode-finding`
- CLI: `aws resiliencehubv2 update-failure-mode-finding`
- boto3: `update_failure_mode_finding` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:UpdateFailureModeFinding`

Request (`UpdateFailureModeFindingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingId` | string | body | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The identifier of the finding to update. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | body | yes |  | The new status for the finding. |
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `comment` | string | body | no | length ..2048 | A comment about the finding update. |

Response (`UpdateFailureModeFindingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `finding` | [Finding](shapes-2.md#finding) | body |  | The updated finding. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdatePolicy`

- Updates an existing resilience policy.
- HTTP: `POST /v2/update-policy`
- CLI: `aws resiliencehubv2 update-policy`
- boto3: `update_policy` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:UpdatePolicy`

Request (`UpdatePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `description` | string | body | no | length ..615 |  |
| `availabilitySlo` | [AvailabilitySlo](shapes-1.md#availabilityslo) | body | no |  | The updated availability SLO for the policy. |
| `multiAz` | [MultiAzTargets](shapes-1.md#multiaztargets) | body | no |  | The updated multi-AZ disaster recovery targets for the policy. |
| `multiRegion` | [MultiRegionTargets](shapes-1.md#multiregiontargets) | body | no |  | The updated multi-Region disaster recovery targets for the policy. |
| `dataRecovery` | [DataRecoveryTargets](shapes-1.md#datarecoverytargets) | body | no |  | The updated data recovery targets for the policy. |
| `sharingEnabled` | boolean | body | no |  | Specifies whether cross-account sharing is enabled for the policy. Disabling sharing stops member services from using the policy. |

Response (`UpdatePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [Policy](shapes-1.md#policy) | body |  | The updated policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateService`

- Updates an existing service.
- HTTP: `POST /v2/update-service`
- CLI: `aws resiliencehubv2 update-service`
- boto3: `update_service` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:UpdateService`, `iam:PassRole`

Request (`UpdateServiceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `description` | string | body | no | length ..615 |  |
| `associatedSystems` | list<[AssociatedSystem](shapes-1.md#associatedsystem)> | body | no | length ..20 | The updated systems to associate with the service. |
| `policyArn` | string | body | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `regions` | list<string> | body | no | length 1..5 | The updated AWS Regions where the service operates. |
| `permissionModel` | [PermissionModel](shapes-1.md#permissionmodel) | body | no |  | The updated permission model for the service. |
| `dependencyDiscovery` | [DependencyDiscoveryInput](shapes-1.md#dependencydiscoveryinput) | body | no |  |  |
| `reportConfiguration` | [ServiceReportConfiguration](shapes-1.md#servicereportconfiguration) | body | no |  |  |
| `devOpsAgentConfiguration` | [DevOpsAgentConfiguration](shapes-1.md#devopsagentconfiguration) | body | no |  | The optional DevOps Agent integration configuration to set, replace, or disconnect for the service. If you omit this field, the existing DevOps Agent linkage stays unchanged. |

Response (`UpdateServiceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `service` | [Service](shapes-2.md#service) | body |  | The updated service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateServiceFunction`

- Updates a service function.
- HTTP: `POST /v2/update-function`
- CLI: `aws resiliencehubv2 update-service-function`
- boto3: `update_service_function` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:UpdateServiceFunction`

Request (`UpdateServiceFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `serviceFunctionId` | string | body | yes | length 1..255; pattern `^\S{1,255}$` | The identifier of the service function to update. |
| `name` | string | body | no | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9 _\-]{1,59}$` |  |
| `description` | string | body | no | length ..500 |  |
| `criticality` | [ServiceFunctionCriticality](shapes-1.md#servicefunctioncriticality) | body | no |  | The updated criticality level of the service function. |

Response (`UpdateServiceFunctionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceFunction` | [ServiceFunction](shapes-1.md#servicefunction) | body |  | The updated service function. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateSystem`

- Updates an existing system.
- HTTP: `POST /v2/update-system`
- CLI: `aws resiliencehubv2 update-system`
- boto3: `update_system` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:UpdateSystem`

Request (`UpdateSystemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `systemArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `description` | string | body | no | length ..500 |  |
| `sharingEnabled` | boolean | body | no |  | Whether cross-account sharing is enabled for the system. |

Response (`UpdateSystemResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `system` | [System](shapes-2.md#system) | body |  | The updated system. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateTest`

- Updates the configuration of an existing test.
- HTTP: `POST /v2/update-test`
- CLI: `aws resiliencehubv2 update-test`
- boto3: `update_test` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:UpdateTest`, `iam:PassRole`

Request (`UpdateTestRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testId` | string | body | yes | length 1.. | The identifier of the test to update. |
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test belongs to. |
| `loggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | body | no |  | The updated logging configuration for the test. |
| `stopConditions` | list<[StopCondition](shapes-2.md#stopcondition)> | body | no |  | The updated stop conditions for the test. |
| `roleName` | string | body | no | length 1..576; pattern `^([A-Za-z0-9_+=,.@\-]+/)*[A-Za-z0-9_+=,.@\-]+$` | The updated IAM execution role name. |
| `parameters` | map<string, list<string>> | body | no | length ..20 | The updated parameter values for the test. |
| `testTemplateVersion` | string | body | no | pattern `^[1-9][0-9]{0,9}$` | The version of the custom test template to pin the test to. The test takes the actions, evaluation criteria, and duration of that version. Member accounts can use only the latest version of a shared test template. You can't change the version of a test that you created from a recommended test template.<br>AWS Resilience Hub checks the test boundary and RTO again for the new version. If the version can't be used, the operation fails with the message `Version N can't be used for this test`, followed by the reason. |

Response (`UpdateTestResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `test` | [Test](shapes-2.md#test) | body |  | The updated test. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateTestTemplate`

- Updates the description and organization sharing of a custom test template. These settings apply to the template as a whole and don't create a new version. To change the actions or evaluation criteria, use `CreateTestTemplateVersion`.
- HTTP: `POST /v2/update-test-template`
- CLI: `aws resiliencehubv2 update-test-template`
- boto3: `update_test_template` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:UpdateTestTemplate`

Request (`UpdateTestTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testTemplateArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The Amazon Resource Name (ARN) of the test template to update. |
| `description` | string | body | no | length ..500 | The new description of the test template. |
| `sharingEnabled` | boolean | body | no |  | Specifies whether you share the test template with your organization. To enable sharing, you must be the delegated administrator or the management account of your organization. |

Response (`UpdateTestTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testTemplate` | [TestTemplate](shapes-2.md#testtemplate) | body |  | The updated test template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateUserJourney`

- Updates an existing user journey.
- HTTP: `POST /v2/update-user-journey`
- CLI: `aws resiliencehubv2 update-user-journey`
- boto3: `update_user_journey` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:UpdateUserJourney`

Request (`UpdateUserJourneyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `systemArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `userJourneyId` | string | body | yes | length 1..255; pattern `^\S{1,255}$` | The identifier of the user journey to update. |
| `name` | string | body | no | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9 _\-]{1,59}$` |  |
| `description` | string | body | no | length ..500 |  |
| `policyArn` | string | body | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Response (`UpdateUserJourneyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `userJourney` | [UserJourney](shapes-2.md#userjourney) | body |  | The updated user journey. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resilience-hub.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/resiliencehubv2/2026-02-17/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

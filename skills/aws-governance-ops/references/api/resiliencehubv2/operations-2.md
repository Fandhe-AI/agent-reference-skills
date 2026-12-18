---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json
---

# AWS Resilience Hub V2 operations (resiliencehubv2) (part 2/2)

## Signature / Usage

Operations of `resiliencehubv2` (sdkId `resiliencehubv2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListTests`, built from the `smithy.api#http` trait; no values or body.

```http
GET /v2/list-tests HTTP/1.1
```

## Options / Props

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

Response (`UpdateTestResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `test` | [Test](shapes-2.md#test) | body |  | The updated test. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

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

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resilience-hub.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/resiliencehubv2/2026-02-17/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

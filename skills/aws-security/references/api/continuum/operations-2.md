---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json
---

# AWS Continuum operations (continuum) (part 2/2)

## Signature / Usage

Operations of `continuum` (sdkId `Continuum`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetSupplyChainPolicyException`, built from the `smithy.api#http` trait; no values or body.

```http
GET /supplychain/policy-exceptions/{id} HTTP/1.1
```

## Options / Props

### `GetSupplyChainPolicyException`

- Returns one policy exception owned by the calling account, with its status computed from expiresAt. The path identifier is the opaque ID returned by CreateSupplyChainPolicyException.
- HTTP: `GET /supplychain/policy-exceptions/{id}` (success 200)
- CLI: `aws continuum get-supply-chain-policy-exception`
- boto3: `get_supply_chain_policy_exception` (client `continuum`)
- IAM actions: `continuum:GetSupplyChainPolicyException`
- Read-only

Request (`GetSupplyChainPolicyExceptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy exception. |

Response (`GetSupplyChainPolicyExceptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy exception. |
| `arn` | string | body | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy-exception/[a-z0-9]{1,64}$` | The ARN of the policy exception. |
| `exception` | [SupplyChainPolicyException](shapes-3.md#supplychainpolicyexception) | body |  | The definition of the policy exception. |
| `status` | [ExceptionStatus](shapes-2.md#exceptionstatus) | body |  | Computed from expiresAt at read time. |
| `createdAt` | timestamp | body |  | The time the policy exception was created. |
| `updatedAt` | timestamp | body |  | The time the policy exception was last updated. |
| `tags` | map<string, string> | body | length 0..53 | The tags on the policy exception. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetVulnerability`

- Returns metadata for one vulnerability ID, such as an ID from MandatoryBaselineEvidence.vulnerabilityIds.
- HTTP: `GET /supplychain/vulnerabilities/{vulnerabilityId}` (success 200)
- CLI: `aws continuum get-vulnerability`
- boto3: `get_vulnerability` (client `continuum`)
- IAM actions: `continuum:GetVulnerability`
- Read-only

Request (`GetVulnerabilityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vulnerabilityId` | string | uri | yes | length 1..128 | The vulnerability ID, such as CVE-2024-1234 or an ID from MandatoryBaselineEvidence.vulnerabilityIds. |

Response (`GetVulnerabilityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..128 | The vulnerability ID. |
| `malicious` | boolean | body |  | Whether Amazon Inspector classifies this vulnerability as malicious. |
| `severity` | [VulnerabilitySeverity](shapes-3.md#vulnerabilityseverity) | body |  | Amazon Inspector's severity rating. |
| `analysisState` | [VulnerabilityAnalysisState](shapes-3.md#vulnerabilityanalysisstate) | body |  | Amazon Inspector's analysis state. |
| `description` | string | body | length 1..10000 | A description of the vulnerability. |
| `cwes` | list<integer> | body | length ..100 | The CWE numbers of the weaknesses behind the vulnerability. |
| `advisoryUrls` | list<string> | body | length ..100 | URLs of advisories that describe the vulnerability. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDecisionEvidence`

- Returns the immutable evidence recorded for one decision: which baseline, rules, and policy exceptions applied to the package. Never re-evaluates.
- HTTP: `GET /supplychain/package-decisions/{decisionId}/evidence` (success 200)
- CLI: `aws continuum list-decision-evidence`
- boto3: `list_decision_evidence` (client `continuum`)
- IAM actions: `continuum:ListDecisionEvidence`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `evidence`
- Read-only

Request (`ListDecisionEvidenceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `decisionId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the decision, as returned by CreatePackageDecision. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of evidence items to return, from 1 to 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The token returned by a previous call, to get the next page of evidence. |

Response (`ListDecisionEvidenceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evidence` | list<[DecisionEvidence](shapes-3.md#decisionevidence)> | body | length ..100 | The evidence recorded for the decision. |
| `nextToken` | string | body | length 1..2048 | The token to pass in the next call to get the next page of evidence. Absent when there is no more evidence. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPackageDecisions`

- Lists the package decisions made for the calling account, newest first by completedAt. Decisions are retained for 45 days.
- HTTP: `GET /supplychain/package-decisions` (success 200)
- CLI: `aws continuum list-package-decisions`
- boto3: `list_package_decisions` (client `continuum`)
- IAM actions: `continuum:ListPackageDecisions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `decisions`
- Read-only

Request (`ListPackageDecisionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `completedAfter` | timestamp | query `completedAfter` | no |  | Only return decisions completed at or after this time. |
| `completedBefore` | timestamp | query `completedBefore` | no |  | Only return decisions completed before this time. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of decisions to return, from 1 to 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The token returned by a previous call, to get the next page of decisions. |

Response (`ListPackageDecisionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `decisions` | list<[PackageDecisionSummary](shapes-2.md#packagedecisionsummary)> | body | length ..100 | The decisions, newest first. |
| `nextToken` | string | body | length 1..2048 | The token to pass in the next call to get the next page of decisions. Absent when there are no more decisions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPentestActorMessages`

- Lists the MFA messages received for an actor at its server-generated address.
- HTTP: `GET /pentests/{pentestId}/actor-messages` (success 200)
- CLI: `aws continuum list-pentest-actor-messages`
- boto3: `list_pentest_actor_messages` (client `continuum`)
- IAM actions: `continuum:ListPentestActorMessages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `messages`
- Read-only

Request (`ListPentestActorMessagesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | query `environmentId` | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `pentestId` | string | uri | yes |  | ID of the pentest the actor belongs to. |
| `actorIdentifier` | string | query `actorIdentifier` | yes |  | Identifier of the actor whose messages to list (case-insensitive). |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of messages to return in a single request. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Token for pagination. |

Response (`ListPentestActorMessagesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<[PentestActorMessage](shapes-2.md#pentestactormessage)> | body |  | Messages received for the actor, most recent first. |
| `nextToken` | string | body | length 1..2048 | Token for pagination to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPentestDiscoveredEndpoints`

- Lists discovered endpoints associated with a pentest job with optional URI prefix filtering.
- HTTP: `GET /pentest-discovered-endpoints` (success 200)
- CLI: `aws continuum list-pentest-discovered-endpoints`
- boto3: `list_pentest_discovered_endpoints` (client `continuum`)
- IAM actions: `continuum:ListPentestDiscoveredEndpoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `discoveredEndpoints`
- Read-only

Request (`ListPentestDiscoveredEndpointsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of discovered endpoints to return in a single request (default: 50). |
| `pentestJobId` | string | query `pentestJobId` | yes |  | Identifier of the pentest job ID for which to retrieve discovered endpoints. |
| `environmentId` | string | query `environmentId` | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `prefix` | string | query `prefix` | no |  | Optional URI prefix filter to narrow down results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Token for pagination. |

Response (`ListPentestDiscoveredEndpointsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `discoveredEndpoints` | list<[PentestDiscoveredEndpoint](shapes-2.md#pentestdiscoveredendpoint)> | body |  | List of discovered endpoints for the pentest job. |
| `nextToken` | string | body | length 1..2048 | Token for pagination to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPentestFindings`

- Lists findings with filtering and pagination support. When filters are applied, the actual number of results returned may be less than the specified limit.
- HTTP: `GET /pentest-findings` (success 200)
- CLI: `aws continuum list-pentest-findings`
- boto3: `list_pentest_findings` (client `continuum`)
- IAM actions: `continuum:ListPentestFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findingsSummaries`
- Read-only

Request (`ListPentestFindingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of findings to return in a single request (default: 50). |
| `pentestJobId` | string | query `pentestJobId` | no |  | Identifier of the pentest job to list findings for. |
| `environmentId` | string | query `environmentId` | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Token for pagination. |
| `riskLevel` | [PentestRiskLevel](shapes-2.md#pentestrisklevel) | query `riskLevel` | no |  | Filter findings by risk level. |
| `status` | [PentestFindingStatus](shapes-2.md#pentestfindingstatus) | query `status` | no |  | Filter findings by status. |
| `confidence` | [PentestConfidenceLevel](shapes-2.md#pentestconfidencelevel) | query `confidence` | no |  | Filter findings by confidence level. |
| `name` | string | query `name` | no |  | Filter findings by name (case-insensitive substring search). |
| `riskType` | string | query `riskType` | no |  | Filter findings by risk type. |

Response (`ListPentestFindingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingsSummaries` | list<[PentestFindingSummary](shapes-2.md#pentestfindingsummary)> | body |  | List of finding summaries matching the filter criteria. |
| `nextToken` | string | body | length 1..2048 | Token for pagination to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPentestIntegratedResources`

- Lists the integrated resources for an Environment.
- HTTP: `GET /pentest-integrated-resources` (success 200)
- CLI: `aws continuum list-pentest-integrated-resources`
- boto3: `list_pentest_integrated_resources` (client `continuum`)
- IAM actions: `continuum:ListPentestIntegratedResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `integratedResourceSummaries`
- Read-only

Request (`ListPentestIntegratedResourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | query `environmentId` | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `integrationId` | string | query `integrationId` | no |  | Filter integrated resources by a specific integration. |
| `resourceType` | [PentestResourceType](shapes-2.md#pentestresourcetype) | query `resourceType` | no |  | Filter integrated resources by resource type. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |

Response (`ListPentestIntegratedResourcesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integratedResourceSummaries` | list<[PentestIntegratedResourceSummary](shapes-2.md#pentestintegratedresourcesummary)> | body |  | The list of integrated resource summaries. |
| `nextToken` | string | body | length 1..2048 | A token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPentestJobTasks`

- Lists tasks associated with a specific pentest job.
- HTTP: `GET /pentest-jobs/{pentestJobId}/tasks` (success 200)
- CLI: `aws continuum list-pentest-job-tasks`
- boto3: `list_pentest_job_tasks` (client `continuum`)
- IAM actions: `continuum:ListPentestJobTasks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `taskSummaries`
- Read-only

Request (`ListPentestJobTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | query `environmentId` | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of tasks to return in a single request. |
| `pentestJobId` | string | uri | yes |  | Identifier of the pentest job whose tasks to list. |
| `stepName` | [PentestStepName](shapes-2.md#penteststepname) | query `stepName` | no |  | Filter tasks by step name. |
| `categoryName` | string | query `categoryName` | no |  | Filter tasks by category name. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Token for pagination to retrieve the next set of results. |

Response (`ListPentestJobTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `taskSummaries` | list<[PentestTaskSummary](shapes-2.md#pentesttasksummary)> | body |  | List of task summaries associated with the specified pentest job. |
| `nextToken` | string | body | length 1..2048 | Token for pagination to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPentestJobs`

- Lists penetration test jobs associated with a penetration test.
- HTTP: `GET /pentest-jobs` (success 200)
- CLI: `aws continuum list-pentest-jobs`
- boto3: `list_pentest_jobs` (client `continuum`)
- IAM actions: `continuum:ListPentestJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `pentestJobSummaries`
- Read-only

Request (`ListPentestJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of pentest jobs to return in a single request. |
| `pentestId` | string | query `pentestId` | yes |  | Identifier of the pentest for which to retrieve associated jobs. |
| `environmentId` | string | query `environmentId` | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Token for pagination. |
| `jobType` | [PentestJobType](shapes-2.md#pentestjobtype) | query `jobType` | no |  | Optional filter that returns only pentest jobs of the given type. |

Response (`ListPentestJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestJobSummaries` | list<[PentestJobSummary](shapes-2.md#pentestjobsummary)> | body |  | List of pentest job summaries associated with the pentest. |
| `nextToken` | string | body | length 1..2048 | Token for pagination to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPentestThreatModelRuns`

- Lists pentest threat model runs for a pentest.
- HTTP: `GET /pentest-threat-model-runs` (success 200)
- CLI: `aws continuum list-pentest-threat-model-runs`
- boto3: `list_pentest_threat_model_runs` (client `continuum`)
- IAM actions: `continuum:ListPentestThreatModelRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `pentestThreatModelRunSummaries`
- Read-only

Request (`ListPentestThreatModelRunsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pentestId` | string | query `pentestId` | yes |  | Identifier of the parent pentest whose threat model runs to list. |
| `environmentId` | string | query `environmentId` | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

Response (`ListPentestThreatModelRunsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestThreatModelRunSummaries` | list<[PentestThreatModelRunSummary](shapes-2.md#pentestthreatmodelrunsummary)> | body |  | The list of pentest threat model run summaries. |
| `nextToken` | string | body | length 1..2048 | A token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPentestThreats`

- Lists the threats from a pentest threat model run.
- HTTP: `GET /pentest-threats` (success 200)
- CLI: `aws continuum list-pentest-threats`
- boto3: `list_pentest_threats` (client `continuum`)
- IAM actions: `continuum:ListPentestThreats`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `threats`
- Read-only

Request (`ListPentestThreatsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pentestThreatModelRunId` | string | query `pentestThreatModelRunId` | yes |  | Identifier of the pentest threat model run. |
| `environmentId` | string | query `environmentId` | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of threats to return. |

Response (`ListPentestThreatsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threats` | list<[PentestThreatSummary](shapes-3.md#pentestthreatsummary)> | body |  | The list of threat summaries. |
| `nextToken` | string | body | length 1..2048 | A token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPentests`

- Lists penetration tests in an Environment.
- HTTP: `GET /pentests` (success 200)
- CLI: `aws continuum list-pentests`
- boto3: `list_pentests` (client `continuum`)
- IAM actions: `continuum:ListPentests`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `pentestSummaries`
- Read-only

Request (`ListPentestsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of pentests to return in a single request. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Token for pagination. |
| `environmentId` | string | query `environmentId` | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |

Response (`ListPentestsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestSummaries` | list<[PentestSummary](shapes-2.md#pentestsummary)> | body |  | The list of pentest summaries. |
| `nextToken` | string | body | length 1..2048 | Token for pagination to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSupplyChainPolicies`

- Lists customer-managed and service-managed policies visible to the calling account in the current Region.
- HTTP: `GET /supplychain/policies` (success 200)
- CLI: `aws continuum list-supply-chain-policies`
- boto3: `list_supply_chain_policies` (client `continuum`)
- IAM actions: `continuum:ListSupplyChainPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `policies`
- Read-only

Request (`ListSupplyChainPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyType` | [SupplyChainPolicyType](shapes-3.md#supplychainpolicytype) | query `policyType` | no |  | Filters the response by policy ownership. When omitted, both customer-managed and service-managed policies are returned. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of policies to return, from 1 to 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The token returned by a previous call, to get the next page of policies. |

Response (`ListSupplyChainPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policies` | list<[PolicyListEntry](shapes-3.md#policylistentry)> | body | length ..100 | The policies, one entry per policy. |
| `nextToken` | string | body | length 1..2048 | The token to pass in the next call to get the next page of policies. Absent when there are no more policies. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSupplyChainPolicyExceptions`

- Lists policy exceptions owned by the calling account in the current Region.
- HTTP: `GET /supplychain/policy-exceptions` (success 200)
- CLI: `aws continuum list-supply-chain-policy-exceptions`
- boto3: `list_supply_chain_policy_exceptions` (client `continuum`)
- IAM actions: `continuum:ListSupplyChainPolicyExceptions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `exceptions`
- Read-only

Request (`ListSupplyChainPolicyExceptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of policy exceptions to return, from 1 to 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The token returned by a previous call, to get the next page of policy exceptions. |

Response (`ListSupplyChainPolicyExceptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `exceptions` | list<[PolicyExceptionSummary](shapes-3.md#policyexceptionsummary)> | body | length ..100 | The policy exceptions. |
| `nextToken` | string | body | length 1..2048 | The token to pass in the next call to get the next page of policy exceptions. Absent when there are no more policy exceptions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Returns the tags on a Continuum resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws continuum list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `continuum`)
- IAM actions: `continuum:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[a-z]+)*:continuum:[a-z0-9-]+:[0-9]{12}:[a-z][a-z-]*/.+$` | The ARN of the resource whose tags to return. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..53 | The tags on the resource, as a map of tag keys to tag values. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTargetDomains`

- Lists target domains.
- HTTP: `GET /target-domains` (success 200)
- CLI: `aws continuum list-target-domains`
- boto3: `list_target_domains` (client `continuum`)
- IAM actions: `continuum:ListTargetDomains`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `targetDomainSummaries`
- Read-only

Request (`ListTargetDomainsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Token for pagination. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of target domains to return. |

Response (`ListTargetDomainsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomainSummaries` | list<[TargetDomainSummary](shapes-3.md#targetdomainsummary)> | body |  | List of target domain summaries. |
| `nextToken` | string | body | length 1..2048 | Token for next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartPentestCodeRemediation`

- Start code remediation for the findings.
- HTTP: `POST /pentest-code-remediations` (success 200)
- CLI: `aws continuum start-pentest-code-remediation`
- boto3: `start_pentest_code_remediation` (client `continuum`)
- IAM actions: `continuum:StartPentestCodeRemediation`

Request (`StartPentestCodeRemediationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `pentestJobId` | string | body | yes |  | Identifier of the pentest job to start code remediation for. |
| `findingIds` | list<string> | body | yes |  | Identifiers of the findings to start code remediation for. |

Response (`StartPentestCodeRemediationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartPentestJob`

- Initiates the execution of a penetration test.
- HTTP: `POST /pentests/{pentestId}/jobs` (success 200)
- CLI: `aws continuum start-pentest-job`
- boto3: `start_pentest_job` (client `continuum`)
- IAM actions: `continuum:StartPentestJob`

Request (`StartPentestJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `pentestId` | string | uri | yes |  | Identifier of the pentest to execute. |
| `jobType` | [PentestJobType](shapes-2.md#pentestjobtype) | body | no |  | Type of job execution. Defaults to FULL if not specified. |
| `selectedFindingIds` | list<string> | body | no |  | List of finding IDs to revalidate. Required when jobType is REVALIDATION. |

Response (`StartPentestJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `title` | string | body |  | Title of the pentest job. |
| `status` | [PentestJobStatus](shapes-2.md#pentestjobstatus) | body |  | Current status of the pentest job. |
| `createdAt` | timestamp | body |  | Timestamp when the pentest job was created. |
| `updatedAt` | timestamp | body |  | Timestamp when the pentest job was last updated. |
| `pentestId` | string | body |  | Unique identifier of the pentest. |
| `pentestJobId` | string | body |  | Unique identifier of the pentest job. |
| `environmentId` | string | body |  | ID of the Continuum Environment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartPentestThreatModelRun`

- Starts a threat model run for a pentest.
- HTTP: `POST /pentests/{pentestId}/threat-model-runs` (success 200)
- CLI: `aws continuum start-pentest-threat-model-run`
- boto3: `start_pentest_threat_model_run` (client `continuum`)
- IAM actions: `continuum:StartPentestThreatModelRun`

Request (`StartPentestThreatModelRunInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `pentestId` | string | uri | yes |  | Identifier of the pentest to generate a threat model run for. |

Response (`StartPentestThreatModelRunOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestThreatModelRunId` | string | body |  | Unique identifier of the pentest threat model run. |
| `pentestId` | string | body |  | Identifier of the pentest. |
| `environmentId` | string | body |  | ID of the Continuum Environment. |
| `title` | string | body |  | Title of the pentest threat model run. |
| `status` | [PentestJobStatus](shapes-2.md#pentestjobstatus) | body |  | Current status of the pentest threat model run. |
| `createdAt` | timestamp | body |  | Timestamp when the pentest threat model run was created. |
| `updatedAt` | timestamp | body |  | Timestamp when the pentest threat model run was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StopPentestJob`

- Stops the execution of a running penetration test.
- HTTP: `POST /pentest-jobs/{pentestJobId}/stop` (success 200)
- CLI: `aws continuum stop-pentest-job`
- boto3: `stop_pentest_job` (client `continuum`)
- IAM actions: `continuum:StopPentestJob`

Request (`StopPentestJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `pentestJobId` | string | uri | yes |  | Identifier of the pentest job to stop. |

Response (`StopPentestJobOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StopPentestThreatModelRun`

- Stops a running pentest threat model run.
- HTTP: `POST /pentest-threat-model-runs/{pentestThreatModelRunId}/stop` (success 200)
- CLI: `aws continuum stop-pentest-threat-model-run`
- boto3: `stop_pentest_threat_model_run` (client `continuum`)
- IAM actions: `continuum:StopPentestThreatModelRun`

Request (`StopPentestThreatModelRunInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `pentestThreatModelRunId` | string | uri | yes |  | Unique identifier of the pentest threat model run to stop. |

Response (`StopPentestThreatModelRunOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Adds tags to a Continuum resource, or changes the values of tags that it already has. Tags that the request doesn't name stay as they are.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws continuum tag-resource`
- boto3: `tag_resource` (client `continuum`)
- IAM actions: `continuum:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[a-z]+)*:continuum:[a-z0-9-]+:[0-9]{12}:[a-z][a-z-]*/.+$` | The ARN of the resource to tag. |
| `tags` | map<string, string> | body | yes | length 0..53 | The tags to add, as a map of tag keys to tag values. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Removes tags from a Continuum resource. A key that the resource doesn't have is ignored.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws continuum untag-resource`
- boto3: `untag_resource` (client `continuum`)
- IAM actions: `continuum:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[a-z]+)*:continuum:[a-z0-9-]+:[0-9]{12}:[a-z][a-z-]*/.+$` | The ARN of the resource to untag. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The keys of the tags to remove. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdatePentest`

- Updates an existing penetration test with new configuration or settings.
- HTTP: `PATCH /pentests/{pentestId}` (success 200)
- CLI: `aws continuum update-pentest`
- boto3: `update_pentest` (client `continuum`)
- IAM actions: `continuum:UpdatePentest`

Request (`UpdatePentestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pentestId` | string | uri | yes |  | Identifier of the pentest to update. |
| `title` | string | body | no |  | New title for the pentest. |
| `assets` | [PentestAssets](shapes-2.md#pentestassets) | body | no |  | Updated assets to be tested. |
| `excludeRiskTypes` | list<[PentestRiskType](shapes-2.md#pentestrisktype)> | body | no |  | A list of risk types excluded from the pentest execution. |
| `serviceRole` | string | body | no | pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::[0-9]{12}:role/(service-role/)?[a-zA-Z0-9+=,.@_/-]{1,64}$` | Updated service role ARN for accessing customer resources. |
| `logConfig` | [PentestCloudWatchLog](shapes-2.md#pentestcloudwatchlog) | body | no |  | CloudWatch log group and stream prefix where pentest execution logs are stored. |
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `networkTrafficConfig` | [PentestNetworkTrafficConfig](shapes-2.md#pentestnetworktrafficconfig) | body | no |  | Configuration for network traffic filtering. |
| `codeRemediationStrategy` | [PentestCodeRemediationStrategy](shapes-2.md#pentestcoderemediationstrategy) | body | no |  | Strategy for code remediation on findings. |
| `threatModelingStrategy` | [PentestThreatModelingStrategy](shapes-2.md#pentestthreatmodelingstrategy) | body | no |  | Strategy for threat modeling when the pentest runs. |
| `cleanUpStrategy` | [PentestCleanUpStrategy](shapes-2.md#pentestcleanupstrategy) | body | no |  | Strategy for cleaning up resources after pentest job completion. |
| `disableManagedSkills` | list<[PentestSkillType](shapes-2.md#pentestskilltype)> | body | no |  | List of managed skills to disable for this pentest. |
| `vpcConfig` | [PentestVpcConfig](shapes-2.md#pentestvpcconfig) | body | no |  | VPC configuration that the security testing environment accesses. |
| `maxTaskHours` | double | body | no |  | Max billable agent-hours for jobs created from this pentest. |

Response (`UpdatePentestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestId` | string | body |  | Identifier of the updated pentest. |
| `title` | string | body |  | Title of the updated pentest. |
| `createdAt` | timestamp | body |  | Timestamp when the pentest was created. |
| `updatedAt` | timestamp | body |  | Timestamp when the pentest was last updated. |
| `assets` | [PentestAssets](shapes-2.md#pentestassets) | body |  | Assets to be tested in the updated pentest. |
| `excludeRiskTypes` | list<[PentestRiskType](shapes-2.md#pentestrisktype)> | body |  | A list of risk types excluded from the pentest execution. |
| `logConfig` | [PentestCloudWatchLog](shapes-2.md#pentestcloudwatchlog) | body |  | CloudWatch log group and stream prefix where pentest execution logs are stored. |
| `environmentId` | string | body |  | ID of the Continuum Environment. |
| `serviceRole` | string | body | pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::[0-9]{12}:role/(service-role/)?[a-zA-Z0-9+=,.@_/-]{1,64}$` | Service role ARN for accessing customer resources. |
| `cleanUpStrategy` | [PentestCleanUpStrategy](shapes-2.md#pentestcleanupstrategy) | body |  | Strategy for cleaning up resources after pentest job completion. |
| `maxTaskHours` | double | body |  | Max billable agent-hours for jobs created from this pentest. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdatePentestFinding`

- Updates an existing security finding with new details or status.
- HTTP: `PATCH /pentest-findings/{findingId}` (success 200)
- CLI: `aws continuum update-pentest-finding`
- boto3: `update_pentest_finding` (client `continuum`)
- IAM actions: `continuum:UpdatePentestFinding`

Request (`UpdatePentestFindingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingId` | string | uri | yes |  | Identifier of the finding to update. |
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `riskLevel` | [PentestRiskLevel](shapes-2.md#pentestrisklevel) | body | no |  | Updated severity level of the identified risk. |
| `status` | [PentestFindingStatus](shapes-2.md#pentestfindingstatus) | body | no |  | Updated status of the finding. |
| `customerNote` | string | body | no | sensitive | Optional customer note for the finding. |
| `name` | string | body | no |  | Updated name or title of the finding. |
| `description` | string | body | no | sensitive | Updated description of the security vulnerability. |
| `riskType` | string | body | no |  | Updated type of security risk identified. |
| `riskScore` | string | body | no |  | Updated risk score associated with the finding. |
| `attackScript` | string | body | no | sensitive | Updated proof-of-concept code demonstrating the vulnerability. |
| `reasoning` | string | body | no | sensitive | Updated justification or evidence for the assigned risk score. |

Response (`UpdatePentestFindingOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdatePentestIntegratedResources`

- Updates the integrated resources for an Environment.
- HTTP: `PATCH /pentest-integrated-resources` (success 200)
- CLI: `aws continuum update-pentest-integrated-resources`
- boto3: `update_pentest_integrated_resources` (client `continuum`)
- IAM actions: `continuum:UpdatePentestIntegratedResources`

Request (`UpdatePentestIntegratedResourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `integrationId` | string | body | yes |  | ID of the integration. |
| `items` | list<[PentestIntegratedResourceInputItem](shapes-2.md#pentestintegratedresourceinputitem)> | body | yes |  | List of integrated resources. |

Response (`UpdatePentestIntegratedResourcesOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateSupplyChainPolicy`

- Updates an existing policy. You can change the description, add rules, and change rules that have no active policy exception. The name can't be changed, existing rules can't be removed, and rules with an active policy exception can't be changed until the exception expires or is deleted. The policy's ID, ARN, and tags don't change.
- HTTP: `PATCH /supplychain/policies/{id}` (success 200)
- CLI: `aws continuum update-supply-chain-policy`
- boto3: `update_supply_chain_policy` (client `continuum`)
- IAM actions: `continuum:UpdateSupplyChainPolicy`

Request (`UpdateSupplyChainPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy to update. |
| `policy` | [SupplyChainPolicy](shapes-3.md#supplychainpolicy) | body | yes |  | The updated policy. The name must match the existing name, and the rules must include every existing rule ID. |

Response (`UpdateSupplyChainPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy. |
| `arn` | string | body | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy/[a-z0-9]{1,64}$` | The ARN of the policy. |
| `policy` | [SupplyChainPolicy](shapes-3.md#supplychainpolicy) | body |  | The policy as stored after the update. |
| `createdAt` | timestamp | body |  | The time the policy was created. |
| `updatedAt` | timestamp | body |  | The time of this update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateSupplyChainPolicyException`

- Replaces the mutable fields of an active policy exception: the rules it suppresses, the package it applies to, the justification, and the expiry time. The name and the referenced policy can't be changed, and an expired exception can't be updated. The exception's ID, ARN, and tags don't change.
- HTTP: `PATCH /supplychain/policy-exceptions/{id}` (success 200)
- CLI: `aws continuum update-supply-chain-policy-exception`
- boto3: `update_supply_chain_policy_exception` (client `continuum`)
- IAM actions: `continuum:UpdateSupplyChainPolicyException`

Request (`UpdateSupplyChainPolicyExceptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy exception to update. |
| `exception` | [SupplyChainPolicyException](shapes-3.md#supplychainpolicyexception) | body | yes |  | The updated policy exception. The name and policyArn must match the existing exception. |

Response (`UpdateSupplyChainPolicyExceptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy exception. |
| `arn` | string | body | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy-exception/[a-z0-9]{1,64}$` | The ARN of the policy exception. |
| `exception` | [SupplyChainPolicyException](shapes-3.md#supplychainpolicyexception) | body |  | The policy exception as stored after the update. |
| `status` | [ExceptionStatus](shapes-2.md#exceptionstatus) | body |  | Computed from expiresAt at read time. |
| `createdAt` | timestamp | body |  | The time the policy exception was created. |
| `updatedAt` | timestamp | body |  | The time of this update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateTargetDomain`

- Updates a target domain record.
- HTTP: `PATCH /target-domains/{targetDomainId}` (success 200)
- CLI: `aws continuum update-target-domain`
- boto3: `update_target_domain` (client `continuum`)
- IAM actions: `continuum:UpdateTargetDomain`

Request (`UpdateTargetDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetDomainId` | string | uri | yes |  | Unique identifier of the created target domain. |
| `verificationMethod` | [DomainVerificationMethod](shapes-2.md#domainverificationmethod) | body | yes |  | Verification method for the target domain. |

Response (`UpdateTargetDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | body |  | Unique identifier of the target domain. |
| `domainName` | string | body |  | Name of the target domain. |
| `verificationStatus` | [TargetDomainStatus](shapes-3.md#targetdomainstatus) | body |  | Current verification status of the registered target domain. |
| `verificationStatusReason` | string | body |  | Reason for the current target domain verification status. |
| `verificationDetails` | [TargetDomainVerificationDetails](shapes-3.md#targetdomainverificationdetails) | body |  | Verification details to verify registered target domain. |
| `createdAt` | timestamp | body |  | Timestamp when the target domain was registered. |
| `verifiedAt` | timestamp | body |  | Timestamp when the target domain was last successfully verified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `VerifyTargetDomain`

- Verify ownership for a registered target domain.
- HTTP: `POST /target-domains/verify` (success 200)
- CLI: `aws continuum verify-target-domain`
- boto3: `verify_target_domain` (client `continuum`)
- IAM actions: `continuum:VerifyTargetDomain`

Request (`VerifyTargetDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetDomainId` | string | body | yes |  | Unique identifier of the target domain. |

Response (`VerifyTargetDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | body |  | Unique identifier of the target domain. |
| `domainName` | string | body |  | Name of the registered target domain. |
| `createdAt` | timestamp | body |  | Timestamp when the target domain was registered. |
| `updatedAt` | timestamp | body |  | Timestamp when the target domain was last updated. |
| `verifiedAt` | timestamp | body |  | Timestamp when the target domain was last successfully verified. |
| `status` | [TargetDomainStatus](shapes-3.md#targetdomainstatus) | body |  | Current verification status of the registered target domain. |
| `verificationStatusReason` | string | body |  | Reason for the current target domain verification status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_continuum.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `GetVulnerability`: `continuum:GetVulnerability` (linked to https://docs.aws.amazon.com/continuum/latest/APIReference/API_GetVulnerability.html) | `ListDecisionEvidence`: `continuum:ListDecisionEvidence` (linked to https://docs.aws.amazon.com/continuum/latest/APIReference/API_ListDecisionEvidence.html) | `ListPackageDecisions`: `continuum:ListPackageDecisions` (linked to https://docs.aws.amazon.com/continuum/latest/APIReference/API_ListPackageDecisions.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/continuum/2022-07-26/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/continuum/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json
---

# AWS Security Agent operations (securityagent) (part 2/2)

## Signature / Usage

Operations of `securityagent` (sdkId `SecurityAgent`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListCodeReviews`, built from the `smithy.api#http` trait; no values or body.

```http
POST /ListCodeReviews HTTP/1.1
```

## Options / Props

### `ListCodeReviews`

- Returns a paginated list of code review summaries for the specified agent space.
- HTTP: `POST /ListCodeReviews`
- CLI: `aws securityagent list-code-reviews`
- boto3: `list_code_reviews` (client `securityagent`)
- IAM actions: `securityagent:ListCodeReviews`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `codeReviewSummaries`

Request (`ListCodeReviewsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to list code reviews for. |

Response (`ListCodeReviewsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeReviewSummaries` | list<[CodeReviewSummary](shapes-1.md#codereviewsummary)> | body |  | The list of code review summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListDiscoveredEndpoints`

- Returns a paginated list of endpoints discovered during a pentest job execution.
- HTTP: `POST /ListDiscoveredEndpoints`
- CLI: `aws securityagent list-discovered-endpoints`
- boto3: `list_discovered_endpoints` (client `securityagent`)
- IAM actions: `securityagent:ListDiscoveredEndpoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `discoveredEndpoints`

Request (`ListDiscoveredEndpointsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `pentestJobId` | string | body | yes |  | The unique identifier of the pentest job to list discovered endpoints for. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `prefix` | string | body | no |  | A prefix to filter discovered endpoints by URI. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

Response (`ListDiscoveredEndpointsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `discoveredEndpoints` | list<[DiscoveredEndpoint](shapes-1.md#discoveredendpoint)> | body |  | The list of discovered endpoints. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListFindings`

- Lists the security findings for a pentest job.
- HTTP: `POST /ListFindings`
- CLI: `aws securityagent list-findings`
- boto3: `list_findings` (client `securityagent`)
- IAM actions: `securityagent:ListFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findingsSummaries`

Request (`ListFindingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `pentestJobId` | string | body | no |  | The unique identifier of the pentest job to list findings for. |
| `codeReviewJobId` | string | body | no |  | The unique identifier of the code review job to list findings for. Mutually exclusive with pentestJobId. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `riskType` | string | body | no |  | Filter findings by risk type. |
| `riskLevel` | [RiskLevel](shapes-1.md#risklevel) | body | no |  | Filter findings by risk level. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | body | no |  | Filter findings by status. |
| `confidence` | [ConfidenceLevel](shapes-1.md#confidencelevel) | body | no |  | Filter findings by confidence level. |
| `name` | string | body | no |  | Filter findings by name. |

Response (`ListFindingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingsSummaries` | list<[FindingSummary](shapes-2.md#findingsummary)> | body |  | The list of finding summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListIntegratedResources`

- Lists the integrated resources for an agent space, optionally filtered by integration or resource type.
- HTTP: `POST /ListIntegratedResources` (success 200)
- CLI: `aws securityagent list-integrated-resources`
- boto3: `list_integrated_resources` (client `securityagent`)
- IAM actions: `securityagent:ListIntegratedResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `integratedResourceSummaries`

Request (`ListIntegratedResourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to list integrated resources for. |
| `integrationId` | string | body | no |  | The unique identifier of the integration to filter by. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | body | no |  | The type of resource to filter by. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |

Response (`ListIntegratedResourcesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integratedResourceSummaries` | list<[IntegratedResourceSummary](shapes-2.md#integratedresourcesummary)> | body |  | The list of integrated resource summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListIntegrations`

- Lists the integrations in your account, optionally filtered by provider or provider type.
- HTTP: `POST /ListIntegrations` (success 200)
- CLI: `aws securityagent list-integrations`
- boto3: `list_integrations` (client `securityagent`)
- IAM actions: `securityagent:ListIntegrations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `integrationSummaries`
- Read-only

Request (`ListIntegrationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filter` | [IntegrationFilter](shapes-1.md#integrationfilter) | body | no |  | A filter to apply to the list of integrations. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |

Response (`ListIntegrationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationSummaries` | list<[IntegrationSummary](shapes-1.md#integrationsummary)> | body |  | The list of integration summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListMemberships`

- Returns a paginated list of membership summaries for the specified agent space within an application.
- HTTP: `POST /ListMemberships`
- CLI: `aws securityagent list-memberships`
- boto3: `list_memberships` (client `securityagent`)
- IAM actions: `securityagent:ListMemberships`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `membershipSummaries`

Request (`ListMembershipsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | body | yes |  | The unique identifier of the application that contains the agent space. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to list memberships for. |
| `memberType` | [MembershipTypeFilter](shapes-1.md#membershiptypefilter) | body | no |  | Filter memberships by member type. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

Response (`ListMembershipsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membershipSummaries` | list<[MembershipSummary](shapes-2.md#membershipsummary)> | body |  | The list of membership summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListPentestJobTasks`

- Returns a paginated list of task summaries for the specified pentest job, optionally filtered by step name or category.
- HTTP: `POST /ListPentestJobTasks`
- CLI: `aws securityagent list-pentest-job-tasks`
- boto3: `list_pentest_job_tasks` (client `securityagent`)
- IAM actions: `securityagent:ListPentestJobTasks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `taskSummaries`

Request (`ListPentestJobTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `pentestJobId` | string | body | no |  | The unique identifier of the pentest job to list tasks for. |
| `stepName` | [StepName](shapes-2.md#stepname) | body | no |  | Filter tasks by step name. Valid values include PREFLIGHT, STATIC_ANALYSIS, PENTEST, VALIDATION, and FINALIZING. |
| `categoryName` | string | body | no |  | Filter tasks by category name. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

Response (`ListPentestJobTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `taskSummaries` | list<[TaskSummary](shapes-2.md#tasksummary)> | body |  | The list of task summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListPentestJobsForPentest`

- Returns a paginated list of pentest job summaries for the specified pentest configuration.
- HTTP: `POST /ListPentestJobsForPentest`
- CLI: `aws securityagent list-pentest-jobs-for-pentest`
- boto3: `list_pentest_jobs_for_pentest` (client `securityagent`)
- IAM actions: `securityagent:ListPentestJobsForPentest`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `pentestJobSummaries`

Request (`ListPentestJobsForPentestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `pentestId` | string | body | yes |  | The unique identifier of the pentest to list jobs for. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `jobType` | [JobType](shapes-1.md#jobtype) | body | no |  | Filters the returned pentest jobs to only those of the specified job type. |

Response (`ListPentestJobsForPentestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestJobSummaries` | list<[PentestJobSummary](shapes-1.md#pentestjobsummary)> | body |  | The list of pentest job summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListPentests`

- Returns a paginated list of pentest summaries for the specified agent space.
- HTTP: `POST /ListPentests`
- CLI: `aws securityagent list-pentests`
- boto3: `list_pentests` (client `securityagent`)
- IAM actions: `securityagent:ListPentests`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `pentestSummaries`

Request (`ListPentestsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to list pentests for. |

Response (`ListPentestsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestSummaries` | list<[PentestSummary](shapes-1.md#pentestsummary)> | body |  | The list of pentest summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListPrivateConnections`

- Lists the private connections in your account.
- HTTP: `POST /ListPrivateConnections`
- CLI: `aws securityagent list-private-connections`
- boto3: `list_private_connections` (client `securityagent`)
- IAM actions: `securityagent:ListPrivateConnections`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `privateConnections`
- Read-only

Request (`ListPrivateConnectionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of private connections to return in a single response. |
| `nextToken` | string | body | no |  | The token for the next page of results. |

Response (`ListPrivateConnectionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `privateConnections` | list<[PrivateConnectionSummary](shapes-1.md#privateconnectionsummary)> | body |  | The list of private connections. |
| `nextToken` | string | body |  | The token to use to retrieve the next page of results, if more results are available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSecurityRequirementPacks`

- Lists all security requirement packs in the caller's account.
- HTTP: `POST /ListSecurityRequirementPacks`
- CLI: `aws securityagent list-security-requirement-packs`
- boto3: `list_security_requirement_packs` (client `securityagent`)
- IAM actions: `securityagent:ListSecurityRequirementPacks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `securityRequirementPackSummaries`
- Read-only

Request (`ListSecurityRequirementPacksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filter` | [ListSecurityRequirementPackFilter](shapes-1.md#listsecurityrequirementpackfilter) | body | no |  | The filter criteria for listing security requirement packs. |
| `nextToken` | string | body | no |  | The pagination token from a previous request to retrieve the next page of results. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single request. |

Response (`ListSecurityRequirementPacksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `securityRequirementPackSummaries` | list<[SecurityRequirementPackSummary](shapes-1.md#securityrequirementpacksummary)> | body |  | The list of security requirement pack summaries. |
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSecurityRequirements`

- Lists security requirements within a pack.
- HTTP: `POST /ListSecurityRequirements`
- CLI: `aws securityagent list-security-requirements`
- boto3: `list_security_requirements` (client `securityagent`)
- IAM actions: `securityagent:ListSecurityRequirements`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `securityRequirementSummaries`
- Read-only

Request (`ListSecurityRequirementsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `packId` | string | body | yes |  | The unique identifier of the security requirement pack to list requirements for. |
| `nextToken` | string | body | no |  | The pagination token from a previous request to retrieve the next page of results. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single request. |

Response (`ListSecurityRequirementsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `securityRequirementSummaries` | list<[SecurityRequirementSummary](shapes-2.md#securityrequirementsummary)> | body |  | The list of security requirement summaries. |
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Returns the tags associated with the specified resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws securityagent list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `securityagent`)
- IAM actions: `securityagent:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource to list tags for. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The tags associated with the resource. |

### `ListTargetDomains`

- Returns a paginated list of target domain summaries in your account.
- HTTP: `POST /ListTargetDomains`
- CLI: `aws securityagent list-target-domains`
- boto3: `list_target_domains` (client `securityagent`)
- IAM actions: `securityagent:ListTargetDomains`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `targetDomainSummaries`
- Read-only

Request (`ListTargetDomainsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |

Response (`ListTargetDomainsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomainSummaries` | list<[TargetDomainSummary](shapes-2.md#targetdomainsummary)> | body |  | The list of target domain summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListThreatModelJobTasks`

- Returns a paginated list of task summaries for the specified threat model job.
- HTTP: `POST /ListThreatModelJobTasks`
- CLI: `aws securityagent list-threat-model-job-tasks`
- boto3: `list_threat_model_job_tasks` (client `securityagent`)
- IAM actions: `securityagent:ListThreatModelJobTasks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `threatModelJobTaskSummaries`
- Read-only

Request (`ListThreatModelJobTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `threatModelJobId` | string | body | yes |  | The unique identifier of the threat model job to list tasks for. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. |

Response (`ListThreatModelJobTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threatModelJobTaskSummaries` | list<[ThreatModelJobTaskSummary](shapes-2.md#threatmodeljobtasksummary)> | body |  | The list of threat model job task summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. |

### `ListThreatModelJobs`

- Returns a paginated list of threat model job summaries for the specified threat model.
- HTTP: `POST /ListThreatModelJobs`
- CLI: `aws securityagent list-threat-model-jobs`
- boto3: `list_threat_model_jobs` (client `securityagent`)
- IAM actions: `securityagent:ListThreatModelJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `threatModelJobSummaries`
- Read-only

Request (`ListThreatModelJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `threatModelId` | string | body | yes |  | The unique identifier of the threat model to list jobs for. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. |

Response (`ListThreatModelJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threatModelJobSummaries` | list<[ThreatModelJobSummary](shapes-2.md#threatmodeljobsummary)> | body |  | The list of threat model job summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. |

### `ListThreatModels`

- Returns a paginated list of threat model summaries for the specified agent space.
- HTTP: `POST /ListThreatModels`
- CLI: `aws securityagent list-threat-models`
- boto3: `list_threat_models` (client `securityagent`)
- IAM actions: `securityagent:ListThreatModels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `threatModelSummaries`
- Read-only

Request (`ListThreatModelsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to list threat models for. |

Response (`ListThreatModelsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threatModelSummaries` | list<[ThreatModelSummary](shapes-2.md#threatmodelsummary)> | body |  | The list of threat model summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. |

### `ListThreats`

- Returns a paginated list of threats for a threat model job.
- HTTP: `POST /ListThreats`
- CLI: `aws securityagent list-threats`
- boto3: `list_threats` (client `securityagent`)
- IAM actions: `securityagent:ListThreats`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `threats`
- Read-only

Request (`ListThreatsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `threatJobId` | string | body | yes |  | The unique identifier of the threat model job to list threats for. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |

Response (`ListThreatsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threats` | list<[ThreatSummary](shapes-2.md#threatsummary)> | body |  | The list of threat summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. |

### `ResumePentestJob`

- Resumes a stopped or paused pentest job from its last saved checkpoint. The job keeps its pentest job identifier and continues as a new version, keeping the findings and progress from earlier runs. You can resume a job within 7 days of when it was created.
- HTTP: `POST /ResumePentestJob`
- CLI: `aws securityagent resume-pentest-job`
- boto3: `resume_pentest_job` (client `securityagent`)
- IAM actions: `securityagent:ResumePentestJob`

Request (`ResumePentestJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | no |  | The unique identifier of the agent space. |
| `pentestJobId` | string | body | no |  | The unique identifier of the pentest job to resume. |
| `actors` | list<[Actor](shapes-1.md#actor)> | body | no |  | The actors to use for the resumed job. When specified, replaces the actors the job used before it stopped. |
| `networkTrafficConfig` | [NetworkTrafficConfig](shapes-1.md#networktrafficconfig) | body | no |  | The network traffic configuration to use for the resumed job. When specified, replaces the configuration the job used before it stopped. |
| `vpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | body | no |  | The VPC configuration to use for the resumed job. When specified, replaces the configuration the job used before it stopped. |
| `maxTaskHours` | double | body | no |  | The maximum number of task hours for the resumed job. To resume a job that stopped because it reached its task hours limit, specify a higher value. |
| `copyConfigFromPentest` | boolean | body | no |  | Specifies whether to copy the current actors, network traffic configuration, VPC configuration, and maximum task hours from the pentest to the resumed job. The job's scope, such as its target endpoints, is never changed. Values you specify in this request take precedence over copied values. |

Response (`ResumePentestJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `title` | string | body |  | The title of the pentest job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | body |  | The current status of the pentest job. |
| `createdAt` | timestamp | body |  | The date and time the pentest job was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the pentest job was last updated, in UTC format. |
| `pentestId` | string | body |  | The unique identifier of the pentest. |
| `pentestJobId` | string | body |  | The unique identifier of the resumed pentest job. |
| `version` | string | body |  | The version of the pentest job that the resume started. The version increases each time the job is resumed. |

### `StartCodeRemediation`

- Initiates code remediation for one or more security findings. This creates pull requests in integrated repositories to fix the identified vulnerabilities.
- HTTP: `POST /StartCodeRemediation`
- CLI: `aws securityagent start-code-remediation`
- boto3: `start_code_remediation` (client `securityagent`)
- IAM actions: `securityagent:StartCodeRemediation`

Request (`StartCodeRemediationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `pentestJobId` | string | body | no |  | The unique identifier of the pentest job that produced the findings. Mutually exclusive with `codeReviewJobId`. |
| `codeReviewJobId` | string | body | no |  | The unique identifier of the code review job that produced the findings. Mutually exclusive with `pentestJobId`. |
| `findingIds` | list<string> | body | yes |  | The list of finding identifiers to initiate code remediation for. |

Response (`StartCodeRemediationOutput`):

(no members)

### `StartCodeReviewJob`

- Starts a new code review job for a code review configuration. The job executes the security-focused code analysis defined in the code review.
- HTTP: `POST /StartCodeReviewJob`
- CLI: `aws securityagent start-code-review-job`
- boto3: `start_code_review_job` (client `securityagent`)
- IAM actions: `securityagent:StartCodeReviewJob`

Request (`StartCodeReviewJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `codeReviewId` | string | body | yes |  | The unique identifier of the code review to start a job for. |
| `diffSource` | [DiffSource](shapes-1.md#diffsource) | body | no |  | Source of the diff for a differential scan. When present, the job analyzes only the changed lines instead of performing a full scan. |

Response (`StartCodeReviewJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `title` | string | body |  | The title of the code review job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | body |  | The current status of the code review job. |
| `createdAt` | timestamp | body |  | The date and time the code review job was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the code review job was last updated, in UTC format. |
| `codeReviewId` | string | body |  | The unique identifier of the code review. |
| `codeReviewJobId` | string | body |  | The unique identifier of the started code review job. |
| `agentSpaceId` | string | body |  | The unique identifier of the agent space. |

### `StartPentestJob`

- Starts a new pentest job for a pentest configuration. The job executes the security tests defined in the pentest.
- HTTP: `POST /StartPentestJob`
- CLI: `aws securityagent start-pentest-job`
- boto3: `start_pentest_job` (client `securityagent`)
- IAM actions: `securityagent:StartPentestJob`

Request (`StartPentestJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `pentestId` | string | body | yes |  | The unique identifier of the pentest to start a job for. |
| `jobType` | [JobType](shapes-1.md#jobtype) | body | no |  | The type of pentest job to start. Valid values are FULL, REVALIDATION, and CICD. When set to REVALIDATION, the selectedFindingIds parameter is required. When set to CICD, the scopeChanges parameter defines the code changes to test. |
| `selectedFindingIds` | list<string> | body | no |  | The list of finding identifiers to revalidate. Required when jobType is REVALIDATION. Each finding must belong to the same agent space and pentest. |
| `scopeChanges` | list<[ScopeChange](shapes-1.md#scopechange)> | body | no |  | The code changes that define the scope of a CI/CD pentest job. Provide this when starting a job with jobType CICD to test only the changes in the current pipeline run. |

Response (`StartPentestJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `title` | string | body |  | The title of the pentest job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | body |  | The current status of the pentest job. |
| `createdAt` | timestamp | body |  | The date and time the pentest job was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the pentest job was last updated, in UTC format. |
| `pentestId` | string | body |  | The unique identifier of the pentest. |
| `pentestJobId` | string | body |  | The unique identifier of the started pentest job. |
| `agentSpaceId` | string | body |  | The unique identifier of the agent space. |

### `StartThreatModelJob`

- Starts a new threat model job for a threat model configuration.
- HTTP: `POST /StartThreatModelJob`
- CLI: `aws securityagent start-threat-model-job`
- boto3: `start_threat_model_job` (client `securityagent`)
- IAM actions: `securityagent:StartThreatModelJob`

Request (`StartThreatModelJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `threatModelId` | string | body | yes |  | The unique identifier of the threat model to start a job for. |

Response (`StartThreatModelJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `title` | string | body |  | The title of the threat model job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | body |  | The current status of the threat model job. |
| `createdAt` | timestamp | body |  | The date and time the threat model job was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the threat model job was last updated, in UTC format. |
| `threatModelId` | string | body |  | The unique identifier of the threat model. |
| `threatModelJobId` | string | body |  | The unique identifier of the started threat model job. |
| `agentSpaceId` | string | body |  | The unique identifier of the agent space. |

### `StopCodeReviewJob`

- Stops a running code review job. The job transitions to a stopping state and then to stopped after cleanup completes.
- HTTP: `POST /StopCodeReviewJob`
- CLI: `aws securityagent stop-code-review-job`
- boto3: `stop_code_review_job` (client `securityagent`)
- IAM actions: `securityagent:StopCodeReviewJob`

Request (`StopCodeReviewJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `codeReviewJobId` | string | body | yes |  | The unique identifier of the code review job to stop. |

Response (`StopCodeReviewJobOutput`):

(no members)

### `StopPentestJob`

- Stops a running pentest job. The job transitions to a stopping state and then to stopped after cleanup completes.
- HTTP: `POST /StopPentestJob`
- CLI: `aws securityagent stop-pentest-job`
- boto3: `stop_pentest_job` (client `securityagent`)
- IAM actions: `securityagent:StopPentestJob`

Request (`StopPentestJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `pentestJobId` | string | body | yes |  | The unique identifier of the pentest job to stop. |
| `pause` | boolean | body | no |  | Specifies whether to pause the job instead of stopping it. A paused job moves to `PAUSING` and then to `PAUSED`, and you can resume it later with `ResumePentestJob`. You can pause only a job that is `IN_PROGRESS`. The default is false. |

Response (`StopPentestJobOutput`):

(no members)

### `StopThreatModelJob`

- Stops a running threat model job.
- HTTP: `POST /StopThreatModelJob`
- CLI: `aws securityagent stop-threat-model-job`
- boto3: `stop_threat_model_job` (client `securityagent`)
- IAM actions: `securityagent:StopThreatModelJob`

Request (`StopThreatModelJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `threatModelJobId` | string | body | yes |  | The unique identifier of the threat model job to stop. |

Response (`StopThreatModelJobOutput`):

(no members)

### `TagResource`

- Adds tags to a resource.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws securityagent tag-resource`
- boto3: `tag_resource` (client `securityagent`)
- IAM actions: `securityagent:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource to tag. |
| `tags` | map<string, string> | body | yes |  | The tags to add to the resource. |

Response (`TagResourceOutput`):

(no members)

### `UntagResource`

- Removes tags from a resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws securityagent untag-resource`
- boto3: `untag_resource` (client `securityagent`)
- IAM actions: `securityagent:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource to remove tags from. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | The list of tag keys to remove from the resource. |

Response (`UntagResourceOutput`):

(no members)

### `UpdateAgentSpace`

- Updates the configuration of an existing agent space, including its name, description, AWS resources, target domains, and code review settings.
- HTTP: `POST /UpdateAgentSpace`
- CLI: `aws securityagent update-agent-space`
- boto3: `update_agent_space` (client `securityagent`)
- IAM actions: `securityagent:UpdateAgentSpace`, `iam:PassRole`

Request (`UpdateAgentSpaceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to update. |
| `name` | string | body | no |  | The updated name of the agent space. |
| `description` | string | body | no |  | The updated description of the agent space. |
| `awsResources` | [AWSResources](shapes-2.md#awsresources) | body | no |  | The updated AWS resources to associate with the agent space. |
| `targetDomainIds` | list<string> | body | no |  | The updated list of target domain identifiers to associate with the agent space. |
| `codeReviewSettings` | [CodeReviewSettings](shapes-1.md#codereviewsettings) | body | no |  | The updated code review settings for the agent space. |

Response (`UpdateAgentSpaceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | body |  | The unique identifier of the updated agent space. |
| `name` | string | body |  | The name of the agent space. |
| `description` | string | body |  | The description of the agent space. |
| `awsResources` | [AWSResources](shapes-2.md#awsresources) | body |  | The AWS resources associated with the agent space. |
| `targetDomainIds` | list<string> | body |  | The list of target domain identifiers associated with the agent space. |
| `codeReviewSettings` | [CodeReviewSettings](shapes-1.md#codereviewsettings) | body |  | The code review settings for the agent space. |
| `createdAt` | timestamp | body |  | The date and time the agent space was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the agent space was last updated, in UTC format. |

### `UpdateApplication`

- Updates the configuration of an existing application, including the IAM role and default KMS key.
- HTTP: `POST /UpdateApplication`
- CLI: `aws securityagent update-application`
- boto3: `update_application` (client `securityagent`)
- IAM actions: `securityagent:UpdateApplication`, `iam:PassRole`
- Idempotent

Request (`UpdateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | body | yes |  | The unique identifier of the application to update. |
| `roleArn` | string | body | no |  | The updated Amazon Resource Name (ARN) of the IAM role for the application. |
| `defaultKmsKeyId` | string | body | no |  | The updated identifier of the default AWS KMS key for the application. |

Response (`UpdateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body |  | The unique identifier of the updated application. |

### `UpdateCodeReview`

- Updates an existing code review configuration.
- HTTP: `POST /UpdateCodeReview`
- CLI: `aws securityagent update-code-review`
- boto3: `update_code_review` (client `securityagent`)
- IAM actions: `securityagent:UpdateCodeReview`

Request (`UpdateCodeReviewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `codeReviewId` | string | body | yes |  | The unique identifier of the code review to update. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the code review. |
| `title` | string | body | no |  | The updated title of the code review. |
| `assets` | [Assets](shapes-2.md#assets) | body | no |  | The updated assets for the code review. |
| `serviceRole` | string | body | no |  | The updated IAM service role for the code review. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | body | no |  | The updated CloudWatch Logs configuration for the code review. |
| `codeRemediationStrategy` | [CodeRemediationStrategy](shapes-1.md#coderemediationstrategy) | body | no |  | The updated code remediation strategy for the code review. |
| `validationMode` | [ValidationMode](shapes-2.md#validationmode) | body | no |  | The updated validation mode for the code review. Valid values are SIMULATED and DISABLED. |
| `maxTaskHours` | double | body | no |  | The updated maximum number of billable task hours allowed for jobs started from this code review. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | body | no |  | The destination for publishing scan reports to an integrated document provider. |
| `reportFilters` | [ReportFilters](shapes-2.md#reportfilters) | body | no |  | The report-generation filters applied when the report is exported. |

Response (`UpdateCodeReviewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeReviewId` | string | body |  | The unique identifier of the code review. |
| `title` | string | body |  | The title of the code review. |
| `createdAt` | timestamp | body |  | The date and time the code review was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the code review was last updated, in UTC format. |
| `assets` | [Assets](shapes-2.md#assets) | body |  | The assets included in the code review. |
| `serviceRole` | string | body |  | The IAM service role used for the code review. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | body |  | The CloudWatch Logs configuration for the code review. |
| `agentSpaceId` | string | body |  | The unique identifier of the agent space that contains the code review. |
| `codeRemediationStrategy` | [CodeRemediationStrategy](shapes-1.md#coderemediationstrategy) | body |  | The code remediation strategy for the code review. |
| `validationMode` | [ValidationMode](shapes-2.md#validationmode) | body |  | The validation mode for the code review. |
| `maxTaskHours` | double | body |  | The maximum number of billable task hours configured for jobs started from this code review. Null if no budget cap is set. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | body |  | The destination for publishing scan reports to an integrated document provider. |
| `reportFilters` | [ReportFilters](shapes-2.md#reportfilters) | body |  | The report-generation filters applied when the report is exported. |

### `UpdateFinding`

- Updates the status or risk level of a security finding.
- HTTP: `POST /UpdateFinding`
- CLI: `aws securityagent update-finding`
- boto3: `update_finding` (client `securityagent`)
- IAM actions: `securityagent:UpdateFinding`, `iam:PassRole`

Request (`UpdateFindingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingId` | string | body | yes |  | The unique identifier of the finding to update. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the finding. |
| `name` | string | body | no |  | The updated name for the finding. |
| `description` | string | body | no |  | The updated description for the finding. |
| `riskType` | string | body | no |  | The updated risk type for the finding. |
| `riskLevel` | [RiskLevel](shapes-1.md#risklevel) | body | no |  | The updated risk level for the finding. |
| `riskScore` | string | body | no |  | The updated numerical risk score for the finding. |
| `attackScript` | string | body | no |  | The updated attack script for the finding. |
| `reasoning` | string | body | no |  | The updated reasoning for the finding. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | body | no |  | The updated status for the finding. |
| `customerNote` | string | body | no |  | A customer-provided note on the finding. |

Response (`UpdateFindingOutput`):

(no members)

### `UpdateIntegratedResources`

- Updates the integrated resources for an agent space, including their capabilities.
- HTTP: `POST /UpdateIntegratedResources`
- CLI: `aws securityagent update-integrated-resources`
- boto3: `update_integrated_resources` (client `securityagent`)
- IAM actions: `securityagent:UpdateIntegratedResources`

Request (`UpdateIntegratedResourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `integrationId` | string | body | yes |  | The unique identifier of the integration. |
| `items` | list<[IntegratedResourceInputItem](shapes-2.md#integratedresourceinputitem)> | body | yes |  | The list of integrated resource items to update. |

Response (`UpdateIntegratedResourcesOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateIntegration`

- Creates an integration's webhook, or rotates the HMAC signing secret of an existing one. The secret is returned only once, in this response, and cannot be retrieved again.
- HTTP: `POST /UpdateIntegration` (success 200)
- CLI: `aws securityagent update-integration`
- boto3: `update_integration` (client `securityagent`)
- IAM actions: `securityagent:UpdateIntegration`

Request (`UpdateIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `integrationId` | string | body | yes |  | The ID of the integration whose webhook you want to create or rotate. |
| `webhookAction` | [WebhookAction](shapes-2.md#webhookaction) | body | yes |  | The action to perform on the integration's webhook. |

Response (`UpdateIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | body |  | The ID of the integration. |
| `webhookUrl` | string | body |  | The payload URL to configure on your provider instance. Returned when a webhook is created; unchanged by a rotate. |
| `secret` | string | body | sensitive | The HMAC signing secret for the webhook. Returned only once, in this response; it is never returned again. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdatePentest`

- Updates an existing pentest configuration.
- HTTP: `POST /UpdatePentest`
- CLI: `aws securityagent update-pentest`
- boto3: `update_pentest` (client `securityagent`)
- IAM actions: `securityagent:UpdatePentest`

Request (`UpdatePentestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pentestId` | string | body | yes |  | The unique identifier of the pentest to update. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the pentest. |
| `title` | string | body | no |  | The updated title of the pentest. |
| `assets` | [Assets](shapes-2.md#assets) | body | no |  | The updated assets for the pentest. |
| `excludeRiskTypes` | list<[RiskType](shapes-1.md#risktype)> | body | no |  | The updated list of risk types to exclude from the pentest. |
| `serviceRole` | string | body | no |  | The updated IAM service role for the pentest. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | body | no |  | The updated CloudWatch Logs configuration for the pentest. |
| `vpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | body | no |  | The updated VPC configuration for the pentest. |
| `networkTrafficConfig` | [NetworkTrafficConfig](shapes-1.md#networktrafficconfig) | body | no |  | The updated network traffic configuration for the pentest. |
| `codeRemediationStrategy` | [CodeRemediationStrategy](shapes-1.md#coderemediationstrategy) | body | no |  | The updated code remediation strategy for the pentest. |
| `cleanUpStrategy` | [CleanUpStrategy](shapes-1.md#cleanupstrategy) | body | no |  | The updated strategy for cleaning up resources after pentest job completion. |
| `disableManagedSkills` | list<[SkillType](shapes-2.md#skilltype)> | body | no |  | The updated list of managed skills to disable for this pentest. Valid values include FINDING_PERSONALIZATION and LOGIN_OPTIMIZATION. |
| `maxTaskHours` | double | body | no |  | The updated maximum number of billable task hours allowed for jobs started from this pentest. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | body | no |  | The destination for publishing scan reports to an integrated document provider. |
| `reportFilters` | [ReportFilters](shapes-2.md#reportfilters) | body | no |  | The report-generation filters applied when the report is exported. |
| `cicdConfiguration` | [CiCdConfiguration](shapes-1.md#cicdconfiguration) | body | no |  | The updated CI/CD pentesting configuration to apply to the pentest. |
| `testScope` | [TestScope](shapes-2.md#testscope) | body | no |  |  |

Response (`UpdatePentestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestId` | string | body |  | The unique identifier of the pentest. |
| `title` | string | body |  | The title of the pentest. |
| `createdAt` | timestamp | body |  | The date and time the pentest was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the pentest was last updated, in UTC format. |
| `assets` | [Assets](shapes-2.md#assets) | body |  | The assets included in the pentest. |
| `excludeRiskTypes` | list<[RiskType](shapes-1.md#risktype)> | body |  | The list of risk types excluded from the pentest. |
| `serviceRole` | string | body |  | The IAM service role used for the pentest. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | body |  | The CloudWatch Logs configuration for the pentest. |
| `agentSpaceId` | string | body |  | The unique identifier of the agent space that contains the pentest. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | body |  | The destination for publishing scan reports to an integrated document provider. |
| `reportFilters` | [ReportFilters](shapes-2.md#reportfilters) | body |  | The report-generation filters applied when the report is exported. |
| `cicdConfiguration` | [CiCdConfiguration](shapes-1.md#cicdconfiguration) | body |  | The CI/CD pentesting configuration applied to the pentest. |
| `testScope` | [TestScope](shapes-2.md#testscope) | body |  |  |

### `UpdatePrivateConnectionCertificate`

- Updates the certificate associated with a private connection. Certificates can be added or replaced but not removed.
- HTTP: `POST /UpdatePrivateConnectionCertificate`
- CLI: `aws securityagent update-private-connection-certificate`
- boto3: `update_private_connection_certificate` (client `securityagent`)
- IAM actions: `securityagent:UpdatePrivateConnectionCertificate`

Request (`UpdatePrivateConnectionCertificateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `privateConnectionName` | string | body | yes |  | The name of the private connection to update. |
| `certificate` | string | body | yes | sensitive | The PEM-encoded certificate chain for the private connection. |

Response (`UpdatePrivateConnectionCertificateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body |  | The name of the private connection. |
| `type` | [PrivateConnectionType](shapes-1.md#privateconnectiontype) | body |  | The type of the private connection, indicating whether it is service-managed or self-managed. |
| `status` | [PrivateConnectionStatus](shapes-1.md#privateconnectionstatus) | body |  | The current status of the private connection. |
| `resourceGatewayId` | string | body |  | The identifier or ARN of the VPC Lattice resource gateway. |
| `hostAddress` | string | body |  | The IP address or DNS name of the target resource. |
| `vpcId` | string | body |  | The identifier of the VPC the resource gateway is created in. |
| `resourceConfigurationId` | string | body |  | The identifier or ARN of the VPC Lattice resource configuration. |
| `certificateExpiryTime` | timestamp | body |  | The date and time the connection's certificate expires, in UTC format. |
| `dnsResolution` | [ResourceConfigDnsResolution](shapes-1.md#resourceconfigdnsresolution) | body |  | The DNS resolution mode for the resource gateway. |
| `failureMessage` | string | body |  | A message describing why the private connection entered a failed state, if applicable. |
| `tags` | map<string, string> | body |  | The tags attached to the private connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateSecurityRequirementPack`

- Updates a security requirement pack. For customer managed packs, both metadata and status can be updated. For AWS managed packs, only status can be updated.
- HTTP: `POST /UpdateSecurityRequirementPack`
- CLI: `aws securityagent update-security-requirement-pack`
- boto3: `update_security_requirement_pack` (client `securityagent`)
- IAM actions: `securityagent:UpdateSecurityRequirementPack`

Request (`UpdateSecurityRequirementPackInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `packId` | string | body | yes |  | The unique identifier of the security requirement pack to update. |
| `name` | string | body | no |  | The updated name of the security requirement pack. |
| `description` | string | body | no |  | The updated description of the security requirement pack. |
| `status` | [SecurityRequirementPackStatus](shapes-1.md#securityrequirementpackstatus) | body | no |  | The updated status of the security requirement pack. |

Response (`UpdateSecurityRequirementPackOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packId` | string | body |  | The unique identifier of the security requirement pack. |
| `name` | string | body |  | The name of the security requirement pack. |
| `description` | string | body |  | The description of the security requirement pack. |
| `status` | [SecurityRequirementPackStatus](shapes-1.md#securityrequirementpackstatus) | body |  | The status of the security requirement pack. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateTargetDomain`

- Updates the verification method for a target domain.
- HTTP: `POST /UpdateTargetDomain`
- CLI: `aws securityagent update-target-domain`
- boto3: `update_target_domain` (client `securityagent`)
- IAM actions: `securityagent:UpdateTargetDomain`

Request (`UpdateTargetDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetDomainId` | string | body | yes |  | The unique identifier of the target domain to update. |
| `verificationMethod` | [DomainVerificationMethod](shapes-1.md#domainverificationmethod) | body | yes |  | The updated verification method for the target domain. |

Response (`UpdateTargetDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | body |  | The unique identifier of the target domain. |
| `domainName` | string | body |  | The domain name of the target domain. |
| `verificationStatus` | [TargetDomainStatus](shapes-2.md#targetdomainstatus) | body |  | The current verification status of the target domain. |
| `verificationStatusReason` | string | body |  | The reason for the current target domain verification status. |
| `verificationDetails` | [VerificationDetails](shapes-2.md#verificationdetails) | body |  | The updated verification details for the target domain. |
| `createdAt` | timestamp | body |  | The date and time the target domain was created, in UTC format. |
| `verifiedAt` | timestamp | body |  | The date and time the target domain was verified, in UTC format. |

### `UpdateThreat`

- Updates a threat.
- HTTP: `POST /UpdateThreat`
- CLI: `aws securityagent update-threat`
- boto3: `update_threat` (client `securityagent`)
- IAM actions: `securityagent:UpdateThreat`

Request (`UpdateThreatInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `threatId` | string | body | yes |  | The unique identifier of the threat to update. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `title` | string | body | no |  | A short title summarizing the threat. |
| `status` | [ThreatStatus](shapes-2.md#threatstatus) | body | no |  | The updated status of the threat. |
| `comments` | string | body | no |  | Optional customer comment. |
| `statement` | string | body | no |  | The updated natural-language threat statement. |
| `severity` | [ThreatSeverity](shapes-2.md#threatseverity) | body | no |  | The updated severity level of the threat. |
| `threatSource` | string | body | no |  | The updated actor or origin of the threat. |
| `prerequisites` | string | body | no |  | The updated conditions required for the threat to be exploitable. |
| `threatAction` | string | body | no |  | The updated description of what the threat source can do. |
| `threatImpact` | string | body | no |  | The updated direct consequence of the threat action. |
| `impactedGoal` | list<string> | body | no |  | The updated security goals affected by the threat. |
| `impactedAssets` | list<string> | body | no |  | The updated list of specific assets affected by the threat. |
| `anchor` | [ThreatAnchorShape](shapes-2.md#threatanchorshape) | body | no |  | The updated DFD element this threat is anchored to. |
| `evidence` | list<[ThreatEvidenceShape](shapes-2.md#threatevidenceshape)> | body | no |  | The updated source code files supporting the threat. |
| `recommendation` | string | body | no |  | The updated recommended mitigation guidance for this threat. |

Response (`UpdateThreatOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threatId` | string | body |  | The unique identifier of the threat. |
| `threatJobId` | string | body |  | The unique identifier of the threat model job the threat belongs to. |
| `title` | string | body |  | A short title summarizing the threat. |
| `statement` | string | body |  | The natural-language threat statement. |
| `severity` | [ThreatSeverity](shapes-2.md#threatseverity) | body |  | The severity level of the threat. |
| `status` | [ThreatStatus](shapes-2.md#threatstatus) | body |  | The current status of the threat. |
| `comments` | string | body |  | Optional customer comment on the threat. |
| `stride` | list<[StrideCategory](shapes-2.md#stridecategory)> | body |  | The STRIDE categories applicable to this threat. |
| `threatSource` | string | body |  | The actor or origin of the threat. |
| `prerequisites` | string | body |  | The conditions required for the threat to be exploitable. |
| `threatAction` | string | body |  | What the threat source can do. |
| `threatImpact` | string | body |  | The direct consequence of the threat action. |
| `impactedGoal` | list<string> | body |  | The security goals affected by the threat. |
| `impactedAssets` | list<string> | body |  | The specific assets affected by the threat. |
| `anchor` | [ThreatAnchorShape](shapes-2.md#threatanchorshape) | body |  | The DFD element this threat is anchored to. |
| `evidence` | list<[ThreatEvidenceShape](shapes-2.md#threatevidenceshape)> | body |  | The source code files supporting the threat. |
| `recommendation` | string | body |  | The recommended mitigation guidance for this threat. |
| `createdBy` | [ThreatActor](shapes-2.md#threatactor) | body |  | Who created this threat. |
| `updatedBy` | [ThreatActor](shapes-2.md#threatactor) | body |  | Who last updated this threat. |
| `createdAt` | timestamp | body |  | The date and time the threat was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the threat was last updated, in UTC format. |

### `UpdateThreatModel`

- Updates an existing threat model configuration.
- HTTP: `POST /UpdateThreatModel`
- CLI: `aws securityagent update-threat-model`
- boto3: `update_threat_model` (client `securityagent`)
- IAM actions: `securityagent:UpdateThreatModel`

Request (`UpdateThreatModelInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `threatModelId` | string | body | yes |  | The unique identifier of the threat model to update. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the threat model. |
| `title` | string | body | no |  | The updated title of the threat model. |
| `description` | string | body | no |  | The updated description of the application or system being threat modeled. |
| `assets` | [Assets](shapes-2.md#assets) | body | no |  | The updated assets for the threat model. |
| `scopeDocs` | list<[DocumentInfo](shapes-1.md#documentinfo)> | body | no |  | The updated scoped documents for the agent to focus on during threat modeling. |
| `serviceRole` | string | body | no |  | The updated IAM service role for the threat model. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | body | no |  | The updated CloudWatch Logs configuration for the threat model. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | body | no |  | The destination for publishing scan reports to an integrated document provider. |

Response (`UpdateThreatModelOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threatModelId` | string | body |  | The unique identifier of the threat model. |
| `title` | string | body |  | The title of the threat model. |
| `agentSpaceId` | string | body |  | The unique identifier of the agent space that contains the threat model. |
| `description` | string | body |  | A description of the application or system being threat modeled. |
| `assets` | [Assets](shapes-2.md#assets) | body |  | The assets included in the threat model. |
| `scopeDocs` | list<[DocumentInfo](shapes-1.md#documentinfo)> | body |  | The scoped documents for the agent to focus on during threat modeling. |
| `serviceRole` | string | body |  | The IAM service role used for the threat model. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | body |  | The CloudWatch Logs configuration for the threat model. |
| `createdAt` | timestamp | body |  | The date and time the threat model was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the threat model was last updated, in UTC format. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | body |  | The destination for publishing scan reports to an integrated document provider. |

### `VerifyTargetDomain`

- Initiates verification of a target domain. This checks whether the domain ownership verification token has been properly configured.
- HTTP: `POST /VerifyTargetDomain`
- CLI: `aws securityagent verify-target-domain`
- boto3: `verify_target_domain` (client `securityagent`)
- IAM actions: `securityagent:VerifyTargetDomain`

Request (`VerifyTargetDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetDomainId` | string | body | yes |  | The unique identifier of the target domain to verify. |

Response (`VerifyTargetDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | body |  | The unique identifier of the target domain. |
| `domainName` | string | body |  | The domain name of the target domain. |
| `createdAt` | timestamp | body |  | The date and time the target domain was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the target domain was last updated, in UTC format. |
| `verifiedAt` | timestamp | body |  | The date and time the target domain was verified, in UTC format. |
| `status` | [TargetDomainStatus](shapes-2.md#targetdomainstatus) | body |  | The verification status of the target domain. |
| `verificationStatusReason` | string | body |  | The reason for the current target domain verification status. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityagent.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/securityagent/2025-09-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/securityagent/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

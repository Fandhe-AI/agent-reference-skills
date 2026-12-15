---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json
---

# AWS Security Agent operations (securityagent) (part 1/2)

## Signature / Usage

Operations of `securityagent` (sdkId `SecurityAgent`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddArtifact`, built from the `smithy.api#http` trait; no values or body.

```http
POST /AddArtifact HTTP/1.1
```

## Options / Props

### `AddArtifact`

- Uploads an artifact to an agent space. Artifacts provide additional context for security testing, such as architecture diagrams, API specifications, or configuration files.
- HTTP: `POST /AddArtifact` (success 201)
- CLI: `aws securityagent add-artifact`
- boto3: `add_artifact` (client `securityagent`)
- IAM actions: `securityagent:AddArtifact`

Request (`AddArtifactInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to add the artifact to. |
| `artifactContent` | blob | body | yes |  | The binary content of the artifact to upload. |
| `artifactType` | [ArtifactType](shapes-1.md#artifacttype) | body | yes |  | The file type of the artifact. Valid values include TXT, PNG, JPEG, MD, PDF, DOCX, DOC, JSON, and YAML. |
| `fileName` | string | body | yes |  | The file name of the artifact. |

Response (`AddArtifactOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `artifactId` | string | body |  | The unique identifier assigned to the uploaded artifact. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchCreateSecurityRequirements`

- Batch creates security requirements in a customer managed pack.
- HTTP: `POST /BatchCreateSecurityRequirements` (success 201)
- CLI: `aws securityagent batch-create-security-requirements`
- boto3: `batch_create_security_requirements` (client `securityagent`)
- IAM actions: `securityagent:BatchCreateSecurityRequirements`

Request (`BatchCreateSecurityRequirementsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `packId` | string | body | yes |  | The unique identifier of the security requirement pack to add requirements to. |
| `securityRequirements` | list<[CreateSecurityRequirementEntry](shapes-1.md#createsecurityrequiremententry)> | body | yes |  | The list of security requirements to create. |

Response (`BatchCreateSecurityRequirementsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `securityRequirements` | list<[BatchCreateSecurityRequirementResult](shapes-1.md#batchcreatesecurityrequirementresult)> | body |  | The list of security requirements that were successfully created. |
| `errors` | list<[BatchSecurityRequirementError](shapes-1.md#batchsecurityrequirementerror)> | body |  | The list of errors for security requirements that failed to be created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchDeleteCodeReviews`

- Deletes one or more code reviews from an agent space.
- HTTP: `POST /BatchDeleteCodeReviews`
- CLI: `aws securityagent batch-delete-code-reviews`
- boto3: `batch_delete_code_reviews` (client `securityagent`)
- IAM actions: `securityagent:BatchDeleteCodeReviews`

Request (`BatchDeleteCodeReviewsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `codeReviewIds` | list<string> | body | yes |  | The list of code review identifiers to delete. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the code reviews to delete. |

Response (`BatchDeleteCodeReviewsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `deleted` | list<string> | body |  | The list of identifiers of the code reviews that were successfully deleted. |
| `failed` | list<[DeleteCodeReviewFailure](shapes-1.md#deletecodereviewfailure)> | body |  | The list of code reviews that failed to delete, including the reason for each failure. |

### `BatchDeletePentests`

- Deletes one or more pentests from an agent space.
- HTTP: `POST /BatchDeletePentests`
- CLI: `aws securityagent batch-delete-pentests`
- boto3: `batch_delete_pentests` (client `securityagent`)
- IAM actions: `securityagent:BatchDeletePentests`

Request (`BatchDeletePentestsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pentestIds` | list<string> | body | yes |  | The list of pentest identifiers to delete. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the pentests to delete. |

Response (`BatchDeletePentestsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `deleted` | list<[Pentest](shapes-2.md#pentest)> | body |  | The list of pentests that were successfully deleted. |
| `failed` | list<[DeletePentestFailure](shapes-1.md#deletepentestfailure)> | body |  | The list of pentests that failed to delete, including the reason for each failure. |

### `BatchDeleteSecurityRequirements`

- Batch deletes security requirements from a customer managed pack.
- HTTP: `POST /BatchDeleteSecurityRequirements`
- CLI: `aws securityagent batch-delete-security-requirements`
- boto3: `batch_delete_security_requirements` (client `securityagent`)
- IAM actions: `securityagent:BatchDeleteSecurityRequirements`

Request (`BatchDeleteSecurityRequirementsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `packId` | string | body | yes |  | The unique identifier of the security requirement pack to remove requirements from. |
| `securityRequirementNames` | list<string> | body | yes |  | The list of security requirement names to delete. |

Response (`BatchDeleteSecurityRequirementsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `deletedSecurityRequirementNames` | list<string> | body |  | The list of security requirement names that were successfully deleted. |
| `errors` | list<[BatchSecurityRequirementError](shapes-1.md#batchsecurityrequirementerror)> | body |  | The list of errors for security requirements that failed to be deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchDeleteThreatModels`

- Deletes one or more threat models from an agent space.
- HTTP: `POST /BatchDeleteThreatModels`
- CLI: `aws securityagent batch-delete-threat-models`
- boto3: `batch_delete_threat_models` (client `securityagent`)
- IAM actions: `securityagent:BatchDeleteThreatModels`

Request (`BatchDeleteThreatModelsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `threatModelIds` | list<string> | body | yes |  | The list of threat model identifiers to delete. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the threat models to delete. |

Response (`BatchDeleteThreatModelsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `deleted` | list<string> | body |  | The list of threat model identifiers that were successfully deleted. |
| `failed` | list<[DeleteThreatModelFailure](shapes-1.md#deletethreatmodelfailure)> | body |  | The list of threat models that failed to delete, including the reason for each failure. |

### `BatchDisassociateFindingIssue`

- Disassociates a batch of findings from their linked issues.
- HTTP: `POST /BatchDisassociateFindingIssue`
- CLI: `aws securityagent batch-disassociate-finding-issue`
- boto3: `batch_disassociate_finding_issue` (client `securityagent`)
- IAM actions: `securityagent:BatchDisassociateFindingIssue`

Request (`BatchDisassociateFindingIssueInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The identifier of the agent space where the job exists. |
| `pentestJobId` | string | body | no |  | The identifier of the penetration test job. This parameter is mutually exclusive with `codeReviewJobId`. |
| `codeReviewJobId` | string | body | no |  | The identifier of the code review job. This parameter is mutually exclusive with `pentestJobId`. |
| `findingIds` | list<string> | body | yes |  | The identifiers of the findings to disassociate from their issues. Each must belong to the specified job. |

Response (`BatchDisassociateFindingIssueOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `errors` | list<[BatchDisassociateFindingIssueError](shapes-1.md#batchdisassociatefindingissueerror)> | body |  | The findings whose issue could not be disassociated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchExportFindings`

- Exports a batch of findings to the connected issue tracker as issues.
- HTTP: `POST /BatchExportFindings`
- CLI: `aws securityagent batch-export-findings`
- boto3: `batch_export_findings` (client `securityagent`)
- IAM actions: `securityagent:BatchExportFindings`

Request (`BatchExportFindingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The identifier of the agent space where the job exists. |
| `pentestJobId` | string | body | no |  | The identifier of the penetration test job. This parameter is mutually exclusive with `codeReviewJobId`. |
| `codeReviewJobId` | string | body | no |  | The identifier of the code review job. This parameter is mutually exclusive with `pentestJobId`. |
| `issueDestination` | [IssueDestination](shapes-1.md#issuedestination) | body | yes |  | The destination issue-tracker project the findings are exported to. Must be a connected capability of the agent space. |
| `findingIds` | list<string> | body | yes |  | The identifiers of the findings to export. Each must belong to the specified job. |

Response (`BatchExportFindingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `results` | list<[BatchExportFindingResult](shapes-1.md#batchexportfindingresult)> | body |  | The findings whose issue was created, each with its linked issue. |
| `errors` | list<[BatchExportFindingError](shapes-1.md#batchexportfindingerror)> | body |  | The findings whose issue could not be created, each with a customer-facing reason. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetAgentSpaces`

- Retrieves information about one or more agent spaces.
- HTTP: `POST /BatchGetAgentSpaces`
- CLI: `aws securityagent batch-get-agent-spaces`
- boto3: `batch_get_agent_spaces` (client `securityagent`)
- IAM actions: `securityagent:BatchGetAgentSpaces`
- Read-only

Request (`BatchGetAgentSpacesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceIds` | list<string> | body | yes |  | The list of agent space identifiers to retrieve. |

Response (`BatchGetAgentSpacesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpaces` | list<[AgentSpace](shapes-2.md#agentspace)> | body |  | The list of agent spaces that were found. |
| `notFound` | list<string> | body |  | The list of agent space identifiers that were not found. |

### `BatchGetArtifactMetadata`

- Retrieves metadata for one or more artifacts in an agent space.
- HTTP: `POST /BatchGetArtifactMetadata` (success 200)
- CLI: `aws securityagent batch-get-artifact-metadata`
- boto3: `batch_get_artifact_metadata` (client `securityagent`)
- IAM actions: `securityagent:BatchGetArtifactMetadata`

Request (`BatchGetArtifactMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the artifacts. |
| `artifactIds` | list<string> | body | yes |  | The list of artifact identifiers to retrieve metadata for. |

Response (`BatchGetArtifactMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `artifactMetadataList` | list<[ArtifactMetadataItem](shapes-1.md#artifactmetadataitem)> | body |  | The list of artifact metadata items that were found. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetCodeReviewJobTasks`

- Retrieves information about one or more tasks within a code review job.
- HTTP: `POST /BatchGetCodeReviewJobTasks`
- CLI: `aws securityagent batch-get-code-review-job-tasks`
- boto3: `batch_get_code_review_job_tasks` (client `securityagent`)
- IAM actions: `securityagent:BatchGetCodeReviewJobTasks`

Request (`BatchGetCodeReviewJobTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the tasks. |
| `codeReviewJobTaskIds` | list<string> | body | yes |  | The list of task identifiers to retrieve. |

Response (`BatchGetCodeReviewJobTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeReviewJobTasks` | list<[CodeReviewJobTask](shapes-2.md#codereviewjobtask)> | body |  | The list of code review job tasks that were found. |
| `notFound` | list<string> | body |  | The list of task identifiers that were not found. |

### `BatchGetCodeReviewJobs`

- Retrieves information about one or more code review jobs in an agent space.
- HTTP: `POST /BatchGetCodeReviewJobs`
- CLI: `aws securityagent batch-get-code-review-jobs`
- boto3: `batch_get_code_review_jobs` (client `securityagent`)
- IAM actions: `securityagent:BatchGetCodeReviewJobs`

Request (`BatchGetCodeReviewJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `codeReviewJobIds` | list<string> | body | yes |  | The list of code review job identifiers to retrieve. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the code review jobs. |

Response (`BatchGetCodeReviewJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeReviewJobs` | list<[CodeReviewJob](shapes-2.md#codereviewjob)> | body |  | The list of code review jobs that were found. |
| `notFound` | list<string> | body |  | The list of code review job identifiers that were not found. |

### `BatchGetCodeReviews`

- Retrieves information about one or more code reviews in an agent space.
- HTTP: `POST /BatchGetCodeReviews`
- CLI: `aws securityagent batch-get-code-reviews`
- boto3: `batch_get_code_reviews` (client `securityagent`)
- IAM actions: `securityagent:BatchGetCodeReviews`

Request (`BatchGetCodeReviewsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `codeReviewIds` | list<string> | body | yes |  | The list of code review identifiers to retrieve. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the code reviews. |

Response (`BatchGetCodeReviewsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeReviews` | list<[CodeReview](shapes-2.md#codereview)> | body |  | The list of code reviews that were found. |
| `notFound` | list<string> | body |  | The list of code review identifiers that were not found. |

### `BatchGetFindings`

- Retrieves information about one or more security findings in an agent space.
- HTTP: `POST /BatchGetFindings`
- CLI: `aws securityagent batch-get-findings`
- boto3: `batch_get_findings` (client `securityagent`)
- IAM actions: `securityagent:BatchGetFindings`

Request (`BatchGetFindingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingIds` | list<string> | body | yes |  | The list of finding identifiers to retrieve. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the findings. |

Response (`BatchGetFindingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[Finding](shapes-2.md#finding)> | body |  | The list of findings that were found. |
| `notFound` | list<string> | body |  | The list of finding identifiers that were not found. |

### `BatchGetPentestJobTasks`

- Retrieves information about one or more tasks within a pentest job.
- HTTP: `POST /BatchGetPentestJobTasks`
- CLI: `aws securityagent batch-get-pentest-job-tasks`
- boto3: `batch_get_pentest_job_tasks` (client `securityagent`)
- IAM actions: `securityagent:BatchGetPentestJobTasks`

Request (`BatchGetPentestJobTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the tasks. |
| `taskIds` | list<string> | body | yes |  | The list of task identifiers to retrieve. |

Response (`BatchGetPentestJobTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tasks` | list<[Task](shapes-2.md#task)> | body |  | The list of tasks that were found. |
| `notFound` | list<string> | body |  | The list of task identifiers that were not found. |

### `BatchGetPentestJobs`

- Retrieves information about one or more pentest jobs in an agent space.
- HTTP: `POST /BatchGetPentestJobs`
- CLI: `aws securityagent batch-get-pentest-jobs`
- boto3: `batch_get_pentest_jobs` (client `securityagent`)
- IAM actions: `securityagent:BatchGetPentestJobs`

Request (`BatchGetPentestJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pentestJobIds` | list<string> | body | yes |  | The list of pentest job identifiers to retrieve. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the pentest jobs. |

Response (`BatchGetPentestJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestJobs` | list<[PentestJob](shapes-2.md#pentestjob)> | body |  | The list of pentest jobs that were found. |
| `notFound` | list<string> | body |  | The list of pentest job identifiers that were not found. |

### `BatchGetPentests`

- Retrieves information about one or more pentests in an agent space.
- HTTP: `POST /BatchGetPentests`
- CLI: `aws securityagent batch-get-pentests`
- boto3: `batch_get_pentests` (client `securityagent`)
- IAM actions: `securityagent:BatchGetPentests`

Request (`BatchGetPentestsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pentestIds` | list<string> | body | yes |  | The list of pentest identifiers to retrieve. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the pentests. |

Response (`BatchGetPentestsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentests` | list<[Pentest](shapes-2.md#pentest)> | body |  | The list of pentests that were found. |
| `notFound` | list<string> | body |  | The list of pentest identifiers that were not found. |

### `BatchGetSecurityRequirements`

- Batch retrieves security requirements from a pack.
- HTTP: `POST /BatchGetSecurityRequirements`
- CLI: `aws securityagent batch-get-security-requirements`
- boto3: `batch_get_security_requirements` (client `securityagent`)
- IAM actions: `securityagent:BatchGetSecurityRequirements`
- Read-only

Request (`BatchGetSecurityRequirementsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `packId` | string | body | yes |  | The unique identifier of the security requirement pack to retrieve requirements from. |
| `securityRequirementNames` | list<string> | body | yes |  | The list of security requirement names to retrieve. |

Response (`BatchGetSecurityRequirementsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `securityRequirements` | list<[BatchGetSecurityRequirementResult](shapes-1.md#batchgetsecurityrequirementresult)> | body |  | The list of security requirements that were successfully retrieved. |
| `errors` | list<[BatchSecurityRequirementError](shapes-1.md#batchsecurityrequirementerror)> | body |  | The list of errors for security requirements that failed to be retrieved. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetTargetDomains`

- Retrieves information about one or more target domains.
- HTTP: `POST /BatchGetTargetDomains`
- CLI: `aws securityagent batch-get-target-domains`
- boto3: `batch_get_target_domains` (client `securityagent`)
- IAM actions: `securityagent:BatchGetTargetDomains`
- Read-only

Request (`BatchGetTargetDomainsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetDomainIds` | list<string> | body | yes |  | The list of target domain identifiers to retrieve. |

Response (`BatchGetTargetDomainsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomains` | list<[TargetDomain](shapes-2.md#targetdomain)> | body |  | The list of target domains that were found. |
| `notFound` | list<string> | body |  | The list of target domain identifiers that were not found. |

### `BatchGetThreatModelJobTasks`

- Retrieves information about one or more tasks within a threat model job.
- HTTP: `POST /BatchGetThreatModelJobTasks`
- CLI: `aws securityagent batch-get-threat-model-job-tasks`
- boto3: `batch_get_threat_model_job_tasks` (client `securityagent`)
- IAM actions: `securityagent:BatchGetThreatModelJobTasks`
- Read-only

Request (`BatchGetThreatModelJobTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the tasks. |
| `threatModelJobTaskIds` | list<string> | body | yes |  | The list of task identifiers to retrieve. |

Response (`BatchGetThreatModelJobTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threatModelJobTasks` | list<[ThreatModelJobTask](shapes-2.md#threatmodeljobtask)> | body |  | The list of threat model job tasks that were found. |
| `notFound` | list<string> | body |  | The list of task identifiers that were not found. |

### `BatchGetThreatModelJobs`

- Retrieves information about one or more threat model jobs in an agent space.
- HTTP: `POST /BatchGetThreatModelJobs`
- CLI: `aws securityagent batch-get-threat-model-jobs`
- boto3: `batch_get_threat_model_jobs` (client `securityagent`)
- IAM actions: `securityagent:BatchGetThreatModelJobs`

Request (`BatchGetThreatModelJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `threatModelJobIds` | list<string> | body | yes |  | The list of threat model job identifiers to retrieve. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the threat model jobs. |

Response (`BatchGetThreatModelJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threatModelJobs` | list<[ThreatModelJob](shapes-2.md#threatmodeljob)> | body |  | The list of threat model jobs that were found. |
| `notFound` | list<string> | body |  | The list of threat model job identifiers that were not found. |

### `BatchGetThreatModels`

- Retrieves information about one or more threat models in an agent space.
- HTTP: `POST /BatchGetThreatModels`
- CLI: `aws securityagent batch-get-threat-models`
- boto3: `batch_get_threat_models` (client `securityagent`)
- IAM actions: `securityagent:BatchGetThreatModels`

Request (`BatchGetThreatModelsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `threatModelIds` | list<string> | body | yes |  | The list of threat model identifiers to retrieve. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the threat models. |

Response (`BatchGetThreatModelsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threatModels` | list<[ThreatModel](shapes-2.md#threatmodel)> | body |  | The list of threat models that were found. |
| `notFound` | list<string> | body |  | The list of threat model identifiers that were not found. |

### `BatchGetThreats`

- Retrieves information about one or more threats.
- HTTP: `POST /BatchGetThreats`
- CLI: `aws securityagent batch-get-threats`
- boto3: `batch_get_threats` (client `securityagent`)
- IAM actions: `securityagent:BatchGetThreats`

Request (`BatchGetThreatsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `threatIds` | list<string> | body | yes |  | The list of threat identifiers to retrieve. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |

Response (`BatchGetThreatsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threats` | list<[Threat](shapes-2.md#threat)> | body |  | The list of threats that were found. |
| `notFound` | list<string> | body |  | The list of threat identifiers that were not found. |

### `BatchUpdateSecurityRequirements`

- Batch updates security requirements within a customer managed pack.
- HTTP: `POST /BatchUpdateSecurityRequirements`
- CLI: `aws securityagent batch-update-security-requirements`
- boto3: `batch_update_security_requirements` (client `securityagent`)
- IAM actions: `securityagent:BatchUpdateSecurityRequirements`

Request (`BatchUpdateSecurityRequirementsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `packId` | string | body | yes |  | The unique identifier of the security requirement pack containing the requirements to update. |
| `securityRequirements` | list<[UpdateSecurityRequirementEntry](shapes-2.md#updatesecurityrequiremententry)> | body | yes |  | The list of security requirement updates to apply. |

Response (`BatchUpdateSecurityRequirementsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `updatedSecurityRequirementNames` | list<string> | body |  | The list of security requirement names that were successfully updated. |
| `errors` | list<[BatchSecurityRequirementError](shapes-1.md#batchsecurityrequirementerror)> | body |  | The list of errors for security requirements that failed to be updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAgentSpace`

- Creates a new agent space. An agent space is a dedicated workspace for securing a specific application.
- HTTP: `POST /CreateAgentSpace`
- CLI: `aws securityagent create-agent-space`
- boto3: `create_agent_space` (client `securityagent`)
- IAM actions: `securityagent:CreateAgentSpace`, `securityagent:TagResource`, `iam:PassRole`

Request (`CreateAgentSpaceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes |  | The name of the agent space. |
| `description` | string | body | no |  | A description of the agent space. |
| `awsResources` | [AWSResources](shapes-2.md#awsresources) | body | no |  | The AWS resources to associate with the agent space. |
| `targetDomainIds` | list<string> | body | no |  | The list of target domain identifiers to associate with the agent space. |
| `codeReviewSettings` | [CodeReviewSettings](shapes-1.md#codereviewsettings) | body | no |  | The code review settings for the agent space. |
| `kmsKeyId` | string | body | no |  | The identifier of the AWS KMS key to use for encrypting data in the agent space. |
| `tags` | map<string, string> | body | no |  | The tags to associate with the agent space. |

Response (`CreateAgentSpaceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | body |  | The unique identifier of the created agent space. |
| `name` | string | body |  | The name of the agent space. |
| `description` | string | body |  | The description of the agent space. |
| `awsResources` | [AWSResources](shapes-2.md#awsresources) | body |  | The AWS resources associated with the agent space. |
| `targetDomainIds` | list<string> | body |  | The list of target domain identifiers associated with the agent space. |
| `codeReviewSettings` | [CodeReviewSettings](shapes-1.md#codereviewsettings) | body |  | The code review settings for the agent space. |
| `kmsKeyId` | string | body |  | The identifier of the AWS KMS key used to encrypt data in the agent space. |
| `createdAt` | timestamp | body |  | The date and time the agent space was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the agent space was last updated, in UTC format. |

### `CreateApplication`

- Creates a new application. An application is the top-level organizational unit that supports IAM Identity Center integration.
- HTTP: `POST /CreateApplication`
- CLI: `aws securityagent create-application`
- boto3: `create_application` (client `securityagent`)
- IAM actions: `securityagent:CreateApplication`, `securityagent:TagResource`, `iam:PassRole`

Request (`CreateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idcInstanceArn` | string | body | no |  | The Amazon Resource Name (ARN) of the IAM Identity Center instance to associate with the application. |
| `roleArn` | string | body | no |  | The Amazon Resource Name (ARN) of the IAM role to associate with the application. |
| `defaultKmsKeyId` | string | body | no |  | The identifier of the default AWS KMS key to use for encrypting data in the application. |
| `tags` | map<string, string> | body | no |  | The tags to associate with the application. |

Response (`CreateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body |  | The unique identifier of the created application. |

### `CreateCodeReview`

- Creates a new code review configuration in an agent space. A code review defines the parameters for automated security-focused code analysis.
- HTTP: `POST /CreateCodeReview`
- CLI: `aws securityagent create-code-review`
- boto3: `create_code_review` (client `securityagent`)
- IAM actions: `securityagent:CreateCodeReview`

Request (`CreateCodeReviewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `title` | string | body | yes |  | The title of the code review. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to create the code review in. |
| `assets` | [Assets](shapes-2.md#assets) | body | yes |  | The assets to include in the code review, such as documents and source code. |
| `serviceRole` | string | body | no |  | The IAM service role to use for the code review. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | body | no |  | The CloudWatch Logs configuration for the code review. |
| `codeRemediationStrategy` | [CodeRemediationStrategy](shapes-1.md#coderemediationstrategy) | body | no |  | The code remediation strategy for the code review. Valid values are AUTOMATIC and DISABLED. |
| `validationMode` | [ValidationMode](shapes-2.md#validationmode) | body | no |  | The validation mode for the code review. Valid values are SIMULATED and DISABLED. |
| `maxTaskHours` | double | body | no |  | The maximum number of billable task hours allowed for jobs started from this code review. Must be a positive number. If not set, jobs run to completion with no budget cap. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | body | no |  | The destination for publishing scan reports to an integrated document provider. |
| `reportFilters` | [ReportFilters](shapes-2.md#reportfilters) | body | no |  | The report-generation filters applied when the report is exported. |

Response (`CreateCodeReviewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeReviewId` | string | body |  | The unique identifier of the created code review. |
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

### `CreateIntegration`

- Creates a new integration with a third-party provider, such as GitHub, for code review and remediation.
- HTTP: `POST /CreateIntegration` (success 201)
- CLI: `aws securityagent create-integration`
- boto3: `create_integration` (client `securityagent`)
- IAM actions: `securityagent:CreateIntegration`, `securityagent:TagResource`

Request (`CreateIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `provider` | [Provider](shapes-1.md#provider) | body | yes |  | The integration provider. |
| `input` | [ProviderInput](shapes-1.md#providerinput) | body | yes |  | The provider-specific input required to create the integration. |
| `integrationDisplayName` | string | body | yes |  | The display name for the integration. |
| `kmsKeyId` | string | body | no |  | The identifier of the AWS KMS key to use for encrypting data associated with the integration. |
| `tags` | map<string, string> | body | no |  | The tags to associate with the integration. |
| `privateConnectionName` | string | body | no |  | The name of an active private connection used to reach a self-hosted provider instance over private networking. Specify this when the instance is not publicly reachable. |

Response (`CreateIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | body |  | The unique identifier of the created integration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateMembership`

- Creates a new membership, granting a user or group access to an agent space within an application.
- HTTP: `POST /CreateMembership`
- CLI: `aws securityagent create-membership`
- boto3: `create_membership` (client `securityagent`)
- IAM actions: `securityagent:CreateMembership`

Request (`CreateMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | body | yes |  | The unique identifier of the application that contains the agent space. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to grant access to. |
| `membershipId` | string | body | yes |  | The unique identifier for the membership. |
| `memberType` | [MembershipType](shapes-1.md#membershiptype) | body | yes |  | The type of member. Use USER for an individual user or GROUP for an IAM Identity Center group. All members of a group have access to the agent space. |
| `config` | [MembershipConfig](shapes-2.md#membershipconfig) | body | no |  | The configuration for the membership, such as the user role. |

Response (`CreateMembershipResponse`):

(no members)

### `CreatePentest`

- Creates a new pentest configuration in an agent space. A pentest defines the security test parameters, including target assets, risk type exclusions, and logging configuration.
- HTTP: `POST /CreatePentest`
- CLI: `aws securityagent create-pentest`
- boto3: `create_pentest` (client `securityagent`)
- IAM actions: `securityagent:CreatePentest`

Request (`CreatePentestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `title` | string | body | yes |  | The title of the pentest. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to create the pentest in. |
| `assets` | [Assets](shapes-2.md#assets) | body | no |  | The assets to include in the pentest, such as endpoints, actors, documents, and source code. |
| `excludeRiskTypes` | list<[RiskType](shapes-1.md#risktype)> | body | no |  | The list of risk types to exclude from the pentest. |
| `serviceRole` | string | body | no |  | The IAM service role to use for the pentest. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | body | no |  | The CloudWatch Logs configuration for the pentest. |
| `vpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | body | no |  | The VPC configuration for the pentest. |
| `networkTrafficConfig` | [NetworkTrafficConfig](shapes-1.md#networktrafficconfig) | body | no |  | The network traffic configuration for the pentest, including custom headers and traffic rules. |
| `codeRemediationStrategy` | [CodeRemediationStrategy](shapes-1.md#coderemediationstrategy) | body | no |  | The code remediation strategy for the pentest. Valid values are AUTOMATIC and DISABLED. |
| `cleanUpStrategy` | [CleanUpStrategy](shapes-1.md#cleanupstrategy) | body | no |  | The strategy for cleaning up resources after pentest job completion. Valid values are BEST_EFFORT_DELETE and RETAIN_ALL. |
| `disableManagedSkills` | list<[SkillType](shapes-2.md#skilltype)> | body | no |  | A list of managed skills to disable for this pentest. Valid values include FINDING_PERSONALIZATION and LOGIN_OPTIMIZATION. |
| `maxTaskHours` | double | body | no |  | The maximum number of billable task hours allowed for jobs started from this pentest. Must be a positive number. If not set, jobs run to completion with no budget cap. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | body | no |  | The destination for publishing scan reports to an integrated document provider. |
| `reportFilters` | [ReportFilters](shapes-2.md#reportfilters) | body | no |  | The report-generation filters applied when the report is exported. |
| `cicdConfiguration` | [CiCdConfiguration](shapes-1.md#cicdconfiguration) | body | no |  | The CI/CD pentesting configuration to apply to the pentest. |
| `testScope` | [TestScope](shapes-2.md#testscope) | body | no |  |  |

Response (`CreatePentestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestId` | string | body |  | The unique identifier of the created pentest. |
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

### `CreatePrivateConnection`

- Creates a private connection for reaching a self-hosted provider instance over private networking using Amazon VPC Lattice.
- HTTP: `POST /CreatePrivateConnection` (success 201)
- CLI: `aws securityagent create-private-connection`
- boto3: `create_private_connection` (client `securityagent`)
- IAM actions: `securityagent:CreatePrivateConnection`, `securityagent:TagResource`

Request (`CreatePrivateConnectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `privateConnectionName` | string | body | yes |  | A unique name for the private connection within your account. |
| `mode` | [PrivateConnectionMode](shapes-2.md#privateconnectionmode) | body | yes |  | The configuration for the private connection. Specify either a service-managed or a self-managed mode. |
| `tags` | map<string, string> | body | no |  | The tags to attach to the private connection. |

Response (`CreatePrivateConnectionOutput`):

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

### `CreateSecurityRequirementPack`

- Creates a customer managed security requirement pack.
- HTTP: `POST /CreateSecurityRequirementPack` (success 201)
- CLI: `aws securityagent create-security-requirement-pack`
- boto3: `create_security_requirement_pack` (client `securityagent`)
- IAM actions: `securityagent:CreateSecurityRequirementPack`, `securityagent:TagResource`

Request (`CreateSecurityRequirementPackInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes |  | The name of the security requirement pack. |
| `description` | string | body | no |  | A description of the security requirement pack. |
| `status` | [SecurityRequirementPackStatus](shapes-1.md#securityrequirementpackstatus) | body | no |  | The status of the pack. Defaults to ENABLED if not provided. |
| `kmsKeyId` | string | body | no |  | The identifier of the AWS KMS key used to encrypt pack contents. |
| `tags` | map<string, string> | body | no |  | The tags to associate with the security requirement pack. |

Response (`CreateSecurityRequirementPackOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packId` | string | body |  | The unique identifier of the created security requirement pack. |
| `status` | [SecurityRequirementPackStatus](shapes-1.md#securityrequirementpackstatus) | body |  | The status of the created security requirement pack. |
| `kmsKeyId` | string | body |  | The identifier of the AWS KMS key used to encrypt pack contents. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateTargetDomain`

- Creates a new target domain for penetration testing. A target domain is a web domain that must be registered and verified before it can be tested.
- HTTP: `POST /CreateTargetDomain`
- CLI: `aws securityagent create-target-domain`
- boto3: `create_target_domain` (client `securityagent`)
- IAM actions: `securityagent:CreateTargetDomain`, `securityagent:TagResource`

Request (`CreateTargetDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetDomainName` | string | body | yes |  | The domain name to register as a target domain. |
| `verificationMethod` | [DomainVerificationMethod](shapes-1.md#domainverificationmethod) | body | yes |  | The method to use for verifying domain ownership. Valid values are DNS_TXT, HTTP_ROUTE, and PRIVATE_VPC. |
| `tags` | map<string, string> | body | no |  | The tags to associate with the target domain. |

Response (`CreateTargetDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | body |  | The unique identifier of the created target domain. |
| `domainName` | string | body |  | The domain name of the target domain. |
| `verificationStatus` | [TargetDomainStatus](shapes-2.md#targetdomainstatus) | body |  | The current verification status of the target domain. |
| `verificationStatusReason` | string | body |  | The reason for the current target domain verification status. |
| `verificationDetails` | [VerificationDetails](shapes-2.md#verificationdetails) | body |  | The verification details for the target domain, including the verification token and instructions. |
| `createdAt` | timestamp | body |  | The date and time the target domain was created, in UTC format. |
| `verifiedAt` | timestamp | body |  | The date and time the target domain was verified, in UTC format. |

### `CreateThreat`

- Creates a new threat under a threat model job.
- HTTP: `POST /CreateThreat`
- CLI: `aws securityagent create-threat`
- boto3: `create_threat` (client `securityagent`)
- IAM actions: `securityagent:CreateThreat`

Request (`CreateThreatInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `threatJobId` | string | body | yes |  | The unique identifier of the threat model job the threat belongs to. |
| `title` | string | body | no |  | A short title summarizing the threat. |
| `statement` | string | body | no |  | The natural-language threat statement. |
| `severity` | [ThreatSeverity](shapes-2.md#threatseverity) | body | no |  | The severity level of the threat. |
| `comments` | string | body | no |  | Optional customer comment on the threat. |
| `stride` | list<[StrideCategory](shapes-2.md#stridecategory)> | body | no |  | The STRIDE categories applicable to this threat. |
| `threatSource` | string | body | no |  | The actor or origin of the threat. |
| `prerequisites` | string | body | no |  | The conditions required for the threat to be exploitable. |
| `threatAction` | string | body | no |  | What the threat source can do. |
| `threatImpact` | string | body | no |  | The direct consequence of the threat action. |
| `impactedGoal` | list<string> | body | no |  | The security goals affected by the threat. |
| `impactedAssets` | list<string> | body | no |  | The specific assets affected by the threat. |
| `anchor` | [ThreatAnchorShape](shapes-2.md#threatanchorshape) | body | no |  | The DFD element this threat is anchored to. |
| `evidence` | list<[ThreatEvidenceShape](shapes-2.md#threatevidenceshape)> | body | no |  | The source code files supporting the threat. |
| `recommendation` | string | body | no |  | The recommended mitigation guidance for this threat. |

Response (`CreateThreatOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threatId` | string | body |  | The unique identifier of the created threat. |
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

### `CreateThreatModel`

- Creates a new threat model configuration in an agent space. A threat model defines the parameters for automated threat analysis.
- HTTP: `POST /CreateThreatModel`
- CLI: `aws securityagent create-threat-model`
- boto3: `create_threat_model` (client `securityagent`)
- IAM actions: `securityagent:CreateThreatModel`

Request (`CreateThreatModelInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `title` | string | body | yes |  | The title of the threat model. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to create the threat model in. |
| `description` | string | body | no |  | A description of the application or system being threat modeled. |
| `assets` | [Assets](shapes-2.md#assets) | body | no |  | The assets to include in the threat model. |
| `scopeDocs` | list<[DocumentInfo](shapes-1.md#documentinfo)> | body | no |  | The scoped documents for the agent to focus on during threat modeling. |
| `serviceRole` | string | body | yes |  | The IAM service role to use for the threat model. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | body | no |  | The CloudWatch Logs configuration for the threat model. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | body | no |  | The destination for publishing scan reports to an integrated document provider. |

Response (`CreateThreatModelOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threatModelId` | string | body |  | The unique identifier of the created threat model. |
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

### `DeleteAgentSpace`

- Deletes an agent space and all of its associated resources, including pentests, findings, and artifacts.
- HTTP: `POST /DeleteAgentSpace`
- CLI: `aws securityagent delete-agent-space`
- boto3: `delete_agent_space` (client `securityagent`)
- IAM actions: `securityagent:DeleteAgentSpace`
- Idempotent

Request (`DeleteAgentSpaceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to delete. |

Response (`DeleteAgentSpaceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | body |  | The unique identifier of the deleted agent space. |

### `DeleteApplication`

- Deletes an application and its associated configuration, including IAM Identity Center settings.
- HTTP: `POST /DeleteApplication`
- CLI: `aws securityagent delete-application`
- boto3: `delete_application` (client `securityagent`)
- IAM actions: `securityagent:DeleteApplication`
- Idempotent

Request (`DeleteApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | body | yes |  | The unique identifier of the application to delete. |

Response: none

### `DeleteArtifact`

- Deletes an artifact from an agent space.
- HTTP: `POST /DeleteArtifact` (success 200)
- CLI: `aws securityagent delete-artifact`
- boto3: `delete_artifact` (client `securityagent`)
- IAM actions: `securityagent:DeleteArtifact`

Request (`DeleteArtifactInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the artifact. |
| `artifactId` | string | body | yes |  | The unique identifier of the artifact to delete. |

Response (`DeleteArtifactOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteIntegration`

- Deletes an integration with a third-party provider.
- HTTP: `POST /DeleteIntegration` (success 200)
- CLI: `aws securityagent delete-integration`
- boto3: `delete_integration` (client `securityagent`)
- IAM actions: `securityagent:DeleteIntegration`
- Idempotent

Request (`DeleteIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `integrationId` | string | body | yes |  | The unique identifier of the integration to delete. |

Response (`DeleteIntegrationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteMembership`

- Deletes a membership, revoking a user's or group's access to an agent space.
- HTTP: `POST /DeleteMembership`
- CLI: `aws securityagent delete-membership`
- boto3: `delete_membership` (client `securityagent`)
- IAM actions: `securityagent:DeleteMembership`

Request (`DeleteMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | body | yes |  | The unique identifier of the application that contains the agent space. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to revoke access from. |
| `membershipId` | string | body | yes |  | The unique identifier of the membership to delete. |
| `memberType` | [MembershipType](shapes-1.md#membershiptype) | body | no |  | The type of member to remove. |

Response (`DeleteMembershipResponse`):

(no members)

### `DeletePrivateConnection`

- Deletes a private connection.
- HTTP: `POST /DeletePrivateConnection`
- CLI: `aws securityagent delete-private-connection`
- boto3: `delete_private_connection` (client `securityagent`)
- IAM actions: `securityagent:DeletePrivateConnection`
- Idempotent

Request (`DeletePrivateConnectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `privateConnectionName` | string | body | yes |  | The name of the private connection to delete. |

Response (`DeletePrivateConnectionOutput`):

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

### `DeleteSecurityRequirementPack`

- Deletes a customer managed security requirement pack and all its associated security requirements.
- HTTP: `POST /DeleteSecurityRequirementPack`
- CLI: `aws securityagent delete-security-requirement-pack`
- boto3: `delete_security_requirement_pack` (client `securityagent`)
- IAM actions: `securityagent:DeleteSecurityRequirementPack`
- Idempotent

Request (`DeleteSecurityRequirementPackInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `packId` | string | body | yes |  | The unique identifier of the security requirement pack to delete. |

Response (`DeleteSecurityRequirementPackOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteTargetDomain`

- Deletes a target domain registration. After deletion, the domain can no longer be used for penetration testing.
- HTTP: `POST /DeleteTargetDomain`
- CLI: `aws securityagent delete-target-domain`
- boto3: `delete_target_domain` (client `securityagent`)
- IAM actions: `securityagent:DeleteTargetDomain`
- Idempotent

Request (`DeleteTargetDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetDomainId` | string | body | yes |  | The unique identifier of the target domain to delete. |

Response (`DeleteTargetDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | body |  | The unique identifier of the deleted target domain. |

### `DescribePrivateConnection`

- Retrieves the details of a private connection.
- HTTP: `POST /DescribePrivateConnection`
- CLI: `aws securityagent describe-private-connection`
- boto3: `describe_private_connection` (client `securityagent`)
- IAM actions: `securityagent:DescribePrivateConnection`
- Read-only

Request (`DescribePrivateConnectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `privateConnectionName` | string | body | yes |  | The name of the private connection to describe. |

Response (`DescribePrivateConnectionOutput`):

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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetApplication`

- Retrieves information about an application.
- HTTP: `POST /GetApplication`
- CLI: `aws securityagent get-application`
- boto3: `get_application` (client `securityagent`)
- IAM actions: `securityagent:GetApplication`
- Read-only

Request (`GetApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | body | yes |  | The unique identifier of the application to retrieve. |

Response (`GetApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body |  | The unique identifier of the application. |
| `domain` | string | body |  | The domain associated with the application. |
| `applicationName` | string | body |  | The name of the application. |
| `idcConfiguration` | [IdCConfiguration](shapes-1.md#idcconfiguration) | body |  | The IAM Identity Center configuration for the application. |
| `roleArn` | string | body |  | The Amazon Resource Name (ARN) of the IAM role associated with the application. |
| `defaultKmsKeyId` | string | body |  | The identifier of the default AWS KMS key used to encrypt data for the application. |

### `GetArtifact`

- Retrieves an artifact from an agent space.
- HTTP: `POST /GetArtifact` (success 200)
- CLI: `aws securityagent get-artifact`
- boto3: `get_artifact` (client `securityagent`)
- IAM actions: `securityagent:GetArtifact`

Request (`GetArtifactInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that contains the artifact. |
| `artifactId` | string | body | yes |  | The unique identifier of the artifact to retrieve. |

Response (`GetArtifactOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | body |  | The unique identifier of the agent space that contains the artifact. |
| `artifactId` | string | body |  | The unique identifier of the artifact. |
| `artifact` | [Artifact](shapes-1.md#artifact) | body |  | The artifact content and type. |
| `fileName` | string | body |  | The file name of the artifact. |
| `updatedAt` | timestamp | body |  | The date and time the artifact was last updated, in UTC format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetIntegration`

- Retrieves information about an integration.
- HTTP: `POST /GetIntegration` (success 200)
- CLI: `aws securityagent get-integration`
- boto3: `get_integration` (client `securityagent`)
- IAM actions: `securityagent:GetIntegration`
- Read-only

Request (`GetIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `integrationId` | string | body | yes |  | The unique identifier of the integration to retrieve. |

Response (`GetIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | body |  | The unique identifier of the integration. |
| `installationId` | string | body |  | The installation identifier from the integration provider. |
| `provider` | [Provider](shapes-1.md#provider) | body |  | The integration provider. |
| `providerType` | [ProviderType](shapes-1.md#providertype) | body |  | The type of the integration provider. |
| `displayName` | string | body |  | The display name of the integration. |
| `kmsKeyId` | string | body |  | The identifier of the AWS KMS key used to encrypt data associated with the integration. |
| `targetUrl` | string | body |  | The HTTPS URL of the customer self-hosted instance, such as a GitHub Enterprise Server or self-managed GitLab instance. This value is absent for SaaS integrations. |
| `siteUrl` | string | body |  | The Atlassian Cloud site URL for Atlassian integrations. |
| `webhookUrl` | string | body |  | The payload URL of the integration's webhook, once it has been created. The signing secret is never returned on a read. |
| `privateConnectionName` | string | body |  | The name of the private connection used to reach the integration's self-hosted instance over private networking, if one is configured. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetSecurityRequirementPack`

- Retrieves information about a security requirement pack.
- HTTP: `POST /GetSecurityRequirementPack`
- CLI: `aws securityagent get-security-requirement-pack`
- boto3: `get_security_requirement_pack` (client `securityagent`)
- IAM actions: `securityagent:GetSecurityRequirementPack`
- Read-only

Request (`GetSecurityRequirementPackInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `packId` | string | body | yes |  | The unique identifier of the security requirement pack to retrieve. |

Response (`GetSecurityRequirementPackOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packId` | string | body |  | The unique identifier of the security requirement pack. |
| `name` | string | body |  | The name of the security requirement pack. |
| `description` | string | body |  | A description of the security requirement pack. |
| `vendorName` | string | body |  | The vendor name for AWS managed packs, such as ISO or NIST. |
| `managementType` | [ManagementType](shapes-1.md#managementtype) | body |  | The management type of the pack. Valid values are AWS_MANAGED and CUSTOMER_MANAGED. |
| `status` | [SecurityRequirementPackStatus](shapes-1.md#securityrequirementpackstatus) | body |  | The status of the security requirement pack. |
| `importStatus` | [SecurityRequirementPackImportStatus](shapes-1.md#securityrequirementpackimportstatus) | body |  | The status of the security requirements import workflow for this pack. |
| `createdAt` | timestamp | body |  | The date and time the security requirement pack was created, in UTC format. |
| `updatedAt` | timestamp | body |  | The date and time the security requirement pack was last updated, in UTC format. |
| `kmsKeyId` | string | body |  | The identifier of the AWS KMS key used to encrypt pack contents. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ImportSecurityRequirements`

- Imports security requirements from uploaded documents into a customer managed security requirement pack. The import process asynchronously extracts and generates structured security requirements from the provided source files.
- HTTP: `POST /ImportSecurityRequirements` (success 201)
- CLI: `aws securityagent import-security-requirements`
- boto3: `import_security_requirements` (client `securityagent`)
- IAM actions: `securityagent:ImportSecurityRequirements`

Request (`ImportSecurityRequirementsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `packId` | string | body | yes |  | The unique identifier of the security requirement pack to import requirements into. |
| `input` | [ImportSource](shapes-1.md#importsource) | body | yes |  | The import source containing the documents to extract security requirements from. |

Response (`ImportSecurityRequirementsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packId` | string | body |  | The unique identifier of the security requirement pack. |
| `importStatus` | [SecurityRequirementPackImportStatus](shapes-1.md#securityrequirementpackimportstatus) | body |  | The status of the import workflow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `InitiateProviderRegistration`

- Initiates the OAuth registration flow with a third-party provider. Returns a redirect URL and CSRF state token for completing the authorization.
- HTTP: `POST /oauth2/provider/register` (success 200)
- CLI: `aws securityagent initiate-provider-registration`
- boto3: `initiate_provider_registration` (client `securityagent`)
- IAM actions: `securityagent:InitiateProviderRegistration`

Request (`InitiateProviderRegistrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `provider` | [Provider](shapes-1.md#provider) | body | yes |  | The provider to initiate registration with. |
| `targetUrl` | string | body | no |  | The HTTPS URL of a self-managed provider instance. Omit for SaaS providers. |
| `organizationName` | string | body | no |  | The name of the organization to connect. |
| `clientId` | string | body | no |  | The client ID of the OAuth application registered on your self-managed provider instance. |
| `clientSecret` | string | body | no | sensitive | The client secret of the OAuth application registered on your self-managed provider instance. |

Response (`InitiateProviderRegistrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `redirectTo` | string | body |  | The URL to redirect the user to for completing the OAuth authorization. |
| `csrfState` | string | body |  | The CSRF state token to use when completing the OAuth flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListActorMessages`

- Returns a paginated list of the email MFA messages received for an actor at its server-generated email address, most recent first.
- HTTP: `POST /ListActorMessages`
- CLI: `aws securityagent list-actor-messages`
- boto3: `list_actor_messages` (client `securityagent`)
- IAM actions: `securityagent:ListActorMessages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `messages`

Request (`ListActorMessagesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space that owns the pentest. |
| `pentestId` | string | body | yes |  | The unique identifier of the pentest that the actor belongs to. |
| `actorIdentifier` | string | body | yes |  | The identifier of the actor whose messages to list. The identifier is case-insensitive. |

Response (`ListActorMessagesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<[ActorMessage](shapes-1.md#actormessage)> | body |  | The list of messages received for the actor, most recent first. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListAgentSpaces`

- Returns a paginated list of agent space summaries in your account.
- HTTP: `POST /ListAgentSpaces`
- CLI: `aws securityagent list-agent-spaces`
- boto3: `list_agent_spaces` (client `securityagent`)
- IAM actions: `securityagent:ListAgentSpaces`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentSpaceSummaries`
- Read-only

Request (`ListAgentSpacesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |

Response (`ListAgentSpacesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceSummaries` | list<[AgentSpaceSummary](shapes-1.md#agentspacesummary)> | body |  | The list of agent space summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListApplications`

- Returns a paginated list of application summaries in your account.
- HTTP: `POST /ListApplications`
- CLI: `aws securityagent list-applications`
- boto3: `list_applications` (client `securityagent`)
- IAM actions: `securityagent:ListApplications`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `applicationSummaries`
- Read-only

Request (`ListApplicationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |

Response (`ListApplicationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationSummaries` | list<[ApplicationSummary](shapes-1.md#applicationsummary)> | body |  | The list of application summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListArtifacts`

- Returns a paginated list of artifact summaries for the specified agent space.
- HTTP: `POST /ListArtifacts` (success 200)
- CLI: `aws securityagent list-artifacts`
- boto3: `list_artifacts` (client `securityagent`)
- IAM actions: `securityagent:ListArtifacts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `artifactSummaries`
- Read-only

Request (`ListArtifactsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space to list artifacts for. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |

Response (`ListArtifactsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `artifactSummaries` | list<[ArtifactSummary](shapes-1.md#artifactsummary)> | body |  | The list of artifact summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCodeReviewJobTasks`

- Returns a paginated list of task summaries for the specified code review job, optionally filtered by step name or category.
- HTTP: `POST /ListCodeReviewJobTasks`
- CLI: `aws securityagent list-code-review-job-tasks`
- boto3: `list_code_review_job_tasks` (client `securityagent`)
- IAM actions: `securityagent:ListCodeReviewJobTasks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `codeReviewJobTaskSummaries`

Request (`ListCodeReviewJobTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `codeReviewJobId` | string | body | no |  | The unique identifier of the code review job to list tasks for. |
| `stepName` | [StepName](shapes-2.md#stepname) | body | no |  | Filter tasks by step name. |
| `categoryName` | string | body | no |  | Filter tasks by category name. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

Response (`ListCodeReviewJobTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeReviewJobTaskSummaries` | list<[CodeReviewJobTaskSummary](shapes-2.md#codereviewjobtasksummary)> | body |  | The list of code review job task summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

### `ListCodeReviewJobsForCodeReview`

- Returns a paginated list of code review job summaries for the specified code review configuration.
- HTTP: `POST /ListCodeReviewJobsForCodeReview`
- CLI: `aws securityagent list-code-review-jobs-for-code-review`
- boto3: `list_code_review_jobs_for_code_review` (client `securityagent`)
- IAM actions: `securityagent:ListCodeReviewJobsForCodeReview`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `codeReviewJobSummaries`

Request (`ListCodeReviewJobsForCodeReviewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. |
| `codeReviewId` | string | body | yes |  | The unique identifier of the code review to list jobs for. |
| `agentSpaceId` | string | body | yes |  | The unique identifier of the agent space. |
| `nextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

Response (`ListCodeReviewJobsForCodeReviewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeReviewJobSummaries` | list<[CodeReviewJobSummary](shapes-1.md#codereviewjobsummary)> | body |  | The list of code review job summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityagent.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/securityagent/2025-09-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/securityagent/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

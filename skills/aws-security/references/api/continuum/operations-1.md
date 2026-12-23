---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json
---

# AWS Continuum operations (continuum) (part 1/2)

## Signature / Usage

Operations of `continuum` (sdkId `Continuum`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateCollector`, built from the `smithy.api#http` trait; no values or body.

```http
POST /environments/{environmentId}/collectors HTTP/1.1
```

## Options / Props

### `AssociateCollector`

- Associates one Collector with this Environment and configures the customer role Continuum uses to authorize access to associated Collector data. The caller must have permission on the Environment and permission to pass the role. Continuum assumes the supplied role and calls GetCollectorDataAccessAuthorization on the requested Collector; only a successful authorization response permits the association. The caller does not need Collector data-access permission. The Environment retains its other Collector associations. Calling again with an existing association is safe and does not create a duplicate.
- HTTP: `POST /environments/{environmentId}/collectors` (success 201)
- CLI: `aws continuum associate-collector`
- boto3: `associate_collector` (client `continuum`)
- IAM actions: `continuum:AssociateCollector`, `iam:PassRole`
- Idempotent

Request (`AssociateCollectorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]{1,128}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `collectorArn` | string | body | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the collector. |
| `collectorDataAccessRoleArn` | string | body | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the collector Data Access Role. |

Response (`AssociateCollectorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `environmentArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the environment. |
| `associatedCollector` | [AssociatedCollector](shapes-1.md#associatedcollector) | body |  | The associated Collector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchDeletePentests`

- Deletes multiple penetration tests in a single request.
- HTTP: `POST /pentests:batch-delete` (success 200)
- CLI: `aws continuum batch-delete-pentests`
- boto3: `batch_delete_pentests` (client `continuum`)
- IAM actions: `continuum:BatchDeletePentests`

Request (`BatchDeletePentestsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pentestIds` | list<string> | body | yes |  | List of pentest IDs to delete. |
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |

Response (`BatchDeletePentestsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `deleted` | list<[Pentest](shapes-2.md#pentest)> | body |  | List of successfully deleted pentests. |
| `failed` | list<[DeletePentestFailure](shapes-2.md#deletepentestfailure)> | body |  | List of pentests that could not be deleted and the reasons for failure. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetPentestFindings`

- Retrieves multiple security testing findings in a single request.
- HTTP: `POST /pentest-findings:batch-get` (success 200)
- CLI: `aws continuum batch-get-pentest-findings`
- boto3: `batch_get_pentest_findings` (client `continuum`)
- IAM actions: `continuum:BatchGetPentestFindings`
- Read-only

Request (`BatchGetPentestFindingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `findingIds` | list<string> | body | yes |  | List of finding IDs to retrieve. |

Response (`BatchGetPentestFindingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[PentestFinding](shapes-2.md#pentestfinding)> | body |  | List of successfully retrieved findings. |
| `notFound` | list<string> | body |  | List of finding IDs that could not be found. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetPentestJobTasks`

- Retrieves multiple security testing tasks for a pentest job in a single request.
- HTTP: `POST /pentest-job-tasks:batch-get` (success 200)
- CLI: `aws continuum batch-get-pentest-job-tasks`
- boto3: `batch_get_pentest_job_tasks` (client `continuum`)
- IAM actions: `continuum:BatchGetPentestJobTasks`
- Read-only

Request (`BatchGetPentestJobTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `taskIds` | list<string> | body | yes |  | List of task IDs to retrieve. |

Response (`BatchGetPentestJobTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tasks` | list<[PentestTask](shapes-2.md#pentesttask)> | body |  | List of successfully retrieved tasks. |
| `notFound` | list<string> | body |  | List of task IDs that could not be found. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetPentestJobs`

- Retrieves multiple security testing jobs in a single request.
- HTTP: `POST /pentest-jobs:batch-get` (success 200)
- CLI: `aws continuum batch-get-pentest-jobs`
- boto3: `batch_get_pentest_jobs` (client `continuum`)
- IAM actions: `continuum:BatchGetPentestJobs`
- Read-only

Request (`BatchGetPentestJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pentestJobIds` | list<string> | body | yes |  | List of pentest job IDs to retrieve. |
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |

Response (`BatchGetPentestJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestJobs` | list<[PentestJob](shapes-2.md#pentestjob)> | body |  | List of successfully retrieved pentests jobs. |
| `notFound` | list<string> | body |  | List of pentest job IDs that could not be found. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetPentestThreatModelRuns`

- Retrieves details for one or more pentest threat model runs.
- HTTP: `POST /pentest-threat-model-runs:batch-get` (success 200)
- CLI: `aws continuum batch-get-pentest-threat-model-runs`
- boto3: `batch_get_pentest_threat_model_runs` (client `continuum`)
- IAM actions: `continuum:BatchGetPentestThreatModelRuns`
- Read-only

Request (`BatchGetPentestThreatModelRunsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pentestThreatModelRunIds` | list<string> | body | yes |  | The list of pentest threat model run identifiers to retrieve. |
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |

Response (`BatchGetPentestThreatModelRunsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestThreatModelRuns` | list<[PentestThreatModelRun](shapes-2.md#pentestthreatmodelrun)> | body |  | The list of pentest threat model runs that were found. |
| `notFound` | list<string> | body |  | The list of pentest threat model run identifiers that were not found. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetPentestThreats`

- Retrieves details for one or more threats.
- HTTP: `POST /pentest-threats:batch-get` (success 200)
- CLI: `aws continuum batch-get-pentest-threats`
- boto3: `batch_get_pentest_threats` (client `continuum`)
- IAM actions: `continuum:BatchGetPentestThreats`
- Read-only

Request (`BatchGetPentestThreatsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `threatIds` | list<string> | body | yes |  | List of threat IDs to retrieve. |
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |

Response (`BatchGetPentestThreatsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `threats` | list<[PentestThreat](shapes-3.md#pentestthreat)> | body |  | The list of threats that were found. |
| `notFound` | list<string> | body |  | The list of threat identifiers that were not found. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetPentests`

- Retrieves multiple penetration tests in a single request.
- HTTP: `POST /pentests:batch-get` (success 200)
- CLI: `aws continuum batch-get-pentests`
- boto3: `batch_get_pentests` (client `continuum`)
- IAM actions: `continuum:BatchGetPentests`
- Read-only

Request (`BatchGetPentestsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pentestIds` | list<string> | body | yes |  | List of pentest IDs to retrieve. |
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |

Response (`BatchGetPentestsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentests` | list<[Pentest](shapes-2.md#pentest)> | body |  | List of successfully retrieved pentests. |
| `notFound` | list<string> | body |  | List of pentest IDs that could not be found. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetTargetDomains`

- Retrieves multiple target domains in a single request.
- HTTP: `POST /target-domains:batch-get` (success 200)
- CLI: `aws continuum batch-get-target-domains`
- boto3: `batch_get_target_domains` (client `continuum`)
- IAM actions: `continuum:BatchGetTargetDomains`
- Read-only

Request (`BatchGetTargetDomainsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetDomainIds` | list<string> | body | yes |  | List of target domain IDs to retrieve. |

Response (`BatchGetTargetDomainsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomains` | list<[TargetDomain](shapes-3.md#targetdomain)> | body |  | List of retrieved target domains. |
| `notFound` | list<string> | body |  | List of target domain IDs that could not be found. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateCodeFinding`

- Ingests a customer-supplied security finding into an environment. Continuum validates the document synchronously against the required overlay fields for the declared format; invalid documents are rejected with a ValidationException. The maximum accepted document size is 256 KB. The environment must have a source configured, and the finding must identify a code location so Continuum can tie it to a repository in the environment's build. Continuum assigns a findingId and stores the verbatim document. When no successful build yet contains the finding's repository, the finding stays SUBMITTED until the next successful build; if that build does not contain it either, the finding is DISCARDED with discardReason SOURCE_REPO_NOT_FOUND.
- HTTP: `POST /environments/{environmentId}/code-findings` (success 201)
- CLI: `aws continuum create-code-finding`
- boto3: `create_code_finding` (client `continuum`)
- IAM actions: `continuum:CreateCodeFinding`
- Idempotent

Request (`CreateCodeFindingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `ocsfDocument` | document | body | yes |  | The ocsf Document. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateCodeFindingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the finding. |
| `findingArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+/code-findings/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the finding. |
| `title` | string | body | length 1..2048 | The title. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | body |  | The lifecycle status of a finding as it moves through Continuum's processing pipeline. CONFIRMED, DISCARDED, and NOT_PURSUED are terminal states. A CONFIRMED finding is associated with an issue, which owns the subsequent remediation lifecycle. The finding's own status doesn't change after that. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateCodeScan`

- Creates an explicit scan request for one environment. CP creates durable work before any queue delivery occurs.<br>Retrying a request that succeeded, with the same clientToken on the same environment, returns the original scan instead of starting another one. Token handling is not yet atomic: requests with the same token that run at the same time, or a retry after a request that failed partway through, can leave an additional scan, which may end in the FAILED state with a message that it was superseded. Deleting the environment makes its tokens unusable; a later request with one of them returns ResourceNotFoundException.<br>Each environment can have a limited number of scans in progress at the same time. Once that limit is enforced, a request that would exceed it returns ServiceQuotaExceededException; wait for a scan to finish (ListCodeScans shows each scan's status), then retry.
- HTTP: `POST /environments/{environmentId}/code-scans` (success 201)
- CLI: `aws continuum create-code-scan`
- boto3: `create_code_scan` (client `continuum`)
- IAM actions: `continuum:CreateCodeScan`

Request (`CreateCodeScanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]{1,128}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateCodeScanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scan` | [CodeScanSummary](shapes-1.md#codescansummary) | body |  | The scan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateCollector`

- Creates the Collector for the caller's account. Provisions an AWS Config service-linked recorder using the caller's federated access session and begins recording infrastructure changes.
- HTTP: `POST /collectors` (success 201)
- CLI: `aws continuum create-collector`
- boto3: `create_collector` (client `continuum`)
- IAM actions: `continuum:CreateCollector`, `iam:PassRole`

Request (`CreateCollectorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `type` | [CollectorType](shapes-1.md#collectortype) | body | no |  | The type. |
| `kubernetesClusterRole` | [KubernetesClusterRoleConfiguration](shapes-1.md#kubernetesclusterroleconfiguration) | body | no |  | The kubernetes Cluster Role. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]{1,128}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `tags` | map<string, string> | body | no | length 0..53 | Tags to add to the Collector when it is created. |

Response (`CreateCollectorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collectorId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the collector. |
| `collectorArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the collector. |
| `type` | [CollectorType](shapes-1.md#collectortype) | body |  | The type. |
| `status` | [CollectorStatus](shapes-1.md#collectorstatus) | body |  | The current status of the resource. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `tags` | map<string, string> | body | length 0..53 | The tags on the Collector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateEnvironment`

- Creates an environment and starts its validation and any requested provisioning. Storage provisioning and dependency checks may continue after the initial 201 response; use GetEnvironment to observe completion.
- HTTP: `POST /environments` (success 201)
- CLI: `aws continuum create-environment`
- boto3: `create_environment` (client `continuum`)
- IAM actions: `continuum:CreateEnvironment`, `continuum:TagResource`, `iam:PassRole`

Request (`CreateEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The name of the resource. |
| `configuration` | [CreateEnvironmentConfiguration](shapes-1.md#createenvironmentconfiguration) | body | no |  | The configuration. |
| `tags` | map<string, string> | body | no | length 0..53 | Tags to add to the environment when it is created. |

Response (`CreateEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `environmentArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the environment. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | body |  | The current status of the resource. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `tags` | map<string, string> | body | length 0..53 | The tags on the environment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateIntegration`

- Creates a new integration with an external source provider. Repeating an identical request with the same clientToken returns the original integrationId, integrationArn, and createdAt. Token records are retained for eight hours after success or terminal failure, including after the integration is deleted; replaying a deleted integration's token does not recreate it. An identical request with a retained terminal failure returns the recorded error.<br>Reusing a token with different parameters returns ValidationException. A fresh token starts a new create attempt; if the name is already owned by another integration, ConflictException includes that integration's identifier. An attempt still in progress may return ThrottlingException with retryAfterSeconds set to 1; retry with the same token and identical parameters.<br>GitHub authorization codes are single use. Retry an unresolved attempt with its original token and unchanged parameters first. If the service reports a terminal failure, an expired attempt, or a successful token exchange whose integration could not be saved, restart GitHub authorization with a fresh token and authorization code. The service does not checkpoint provider results for recovery by another request.
- HTTP: `POST /integrations` (success 201)
- CLI: `aws continuum create-integration`
- boto3: `create_integration` (client `continuum`)
- IAM actions: `continuum:CreateIntegration`, `continuum:TagResource`, `iam:PassRole`

Request (`CreateIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `name` | string | body | yes | length 1..255 | The name of the resource. |
| `providerConfiguration` | [ProviderConfiguration](shapes-1.md#providerconfiguration) | body | yes |  | Provider-specific configuration. Exactly one union member is set. |
| `kmsKeyId` | string | body | no | length 1..2048 | Identifies a customer managed KMS key. On create, accepts a key ID, key ARN, alias name, or alias ARN. On read, the service returns the resolved key ARN. |
| `tags` | map<string, string> | body | no | length 0..53 | The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 `aws:cloudformation:` tags when a CloudFormation stack creates it. |

Response (`CreateIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | body | length 1..64; pattern `^[a-z0-9-]+$` | Unique identifier of a Continuum integration. |
| `integrationArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:integrations/[a-z0-9-]+$` | ARN of a Continuum integration, of the form `arn:{partition}:continuum:{region}:{account}:integrations/{integrationId}`. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `kmsKeyId` | string | body | length 1..2048 | Identifies a customer managed KMS key. On create, accepts a key ID, key ARN, alias name, or alias ARN. On read, the service returns the resolved key ARN. |
| `tags` | map<string, string> | body | length 0..53 | The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 `aws:cloudformation:` tags when a CloudFormation stack creates it. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreatePackageDecision`

- Evaluates one package against the service-managed malicious-package baseline and the calling account's policies, and records an immutable decision. Call it before installing a package to learn whether to allow or deny it.
- HTTP: `POST /supplychain/package-decisions` (success 200)
- CLI: `aws continuum create-package-decision`
- boto3: `create_package_decision` (client `continuum`)
- IAM actions: `continuum:CreatePackageDecision`

Request (`CreatePackageDecisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `purl` | string | body | yes | length 7..4096; pattern `^pkg:[a-z][a-z0-9-\.]+/.*$` | The package URL (purl) of the package version to evaluate, such as `pkg:npm/lodash@4.17.21`. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` | Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same parameters returns the original decision, and the same token with different parameters returns ValidationException. Requests without a token are rejected with ValidationException. |

Response (`CreatePackageDecisionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `decisionId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The ID of the decision. Use it with GetPackageDecision and ListDecisionEvidence. |
| `canonicalPurl` | string | body | length 7..4096; pattern `^pkg:[a-z][a-z0-9-\.]+/.*$` | The package URL (purl) that was evaluated, as accepted by the service. |
| `evaluatedAction` | [PackageAction](shapes-2.md#packageaction) | body |  | The result of policy evaluation: DENY when the malicious-package baseline or a deny rule matched and no policy exception suppressed it, otherwise ALLOW. |
| `enforcementAction` | [PackageAction](shapes-2.md#packageaction) | body |  | The action to take. It differs from evaluatedAction only when enforcementMode is AUDIT: evaluatedAction is then DENY and enforcementAction is ALLOW. |
| `enforcementMode` | [EnforcementMode](shapes-2.md#enforcementmode) | body |  | The strongest enforcement mode among matches that a policy exception didn't suppress: ENFORCE for the malicious-package baseline or an enforced rule, AUDIT for an audit-mode rule. NONE when there is no such match, including when policy exceptions suppressed every match. |
| `reason` | [DecisionReason](shapes-2.md#decisionreason) | body |  | Why the decision was made. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreatePentest`

- Creates a new penetration test configuration.
- HTTP: `POST /pentests` (success 200)
- CLI: `aws continuum create-pentest`
- boto3: `create_pentest` (client `continuum`)
- IAM actions: `continuum:CreatePentest`

Request (`CreatePentestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `title` | string | body | yes |  | Title of the penetration test. |
| `assets` | [PentestAssets](shapes-2.md#pentestassets) | body | no |  | Assets to be tested during the penetration test. |
| `excludeRiskTypes` | list<[PentestRiskType](shapes-2.md#pentestrisktype)> | body | no |  | A list of risk types excluded from the pentest execution. |
| `serviceRole` | string | body | no | pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::[0-9]{12}:role/(service-role/)?[a-zA-Z0-9+=,.@_/-]{1,64}$` | Service role ARN for accessing customer resources. |
| `logConfig` | [PentestCloudWatchLog](shapes-2.md#pentestcloudwatchlog) | body | no |  | CloudWatch log group and stream prefix where pentest execution logs are stored. |
| `environmentId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | ID of the Continuum Environment. |
| `networkTrafficConfig` | [PentestNetworkTrafficConfig](shapes-2.md#pentestnetworktrafficconfig) | body | no |  | Configuration for network traffic filtering. |
| `codeRemediationStrategy` | [PentestCodeRemediationStrategy](shapes-2.md#pentestcoderemediationstrategy) | body | no |  | Strategy for code remediation on findings. |
| `threatModelingStrategy` | [PentestThreatModelingStrategy](shapes-2.md#pentestthreatmodelingstrategy) | body | no |  | Strategy for threat modeling when the pentest runs. |
| `cleanUpStrategy` | [PentestCleanUpStrategy](shapes-2.md#pentestcleanupstrategy) | body | no |  | Strategy for cleaning up resources after pentest job completion. |
| `disableManagedSkills` | list<[PentestSkillType](shapes-2.md#pentestskilltype)> | body | no |  | List of managed skills to disable for this pentest. |
| `vpcConfig` | [PentestVpcConfig](shapes-2.md#pentestvpcconfig) | body | no |  | VPC configuration that the security testing environment accesses. |
| `maxTaskHours` | double | body | no |  | Max billable agent-hours for jobs created from this pentest. |

Response (`CreatePentestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pentestId` | string | body |  | Identifier of the created pentest. |
| `title` | string | body |  | Title of the created pentest. |
| `createdAt` | timestamp | body |  | Timestamp when the pentest was created. |
| `updatedAt` | timestamp | body |  | Timestamp when the pentest was last updated. |
| `assets` | [PentestAssets](shapes-2.md#pentestassets) | body |  | Assets to be tested in the created pentest. |
| `excludeRiskTypes` | list<[PentestRiskType](shapes-2.md#pentestrisktype)> | body |  | A list of risk types excluded from the pentest execution. |
| `logConfig` | [PentestCloudWatchLog](shapes-2.md#pentestcloudwatchlog) | body |  | CloudWatch log group and stream prefix where pentest execution logs are stored. |
| `serviceRole` | string | body | pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::[0-9]{12}:role/(service-role/)?[a-zA-Z0-9+=,.@_/-]{1,64}$` | Service role ARN for accessing customer resources. |
| `environmentId` | string | body |  | ID of the Continuum Environment. |
| `cleanUpStrategy` | [PentestCleanUpStrategy](shapes-2.md#pentestcleanupstrategy) | body |  | Strategy for cleaning up resources after pentest job completion. |
| `maxTaskHours` | double | body |  | Max billable agent-hours for jobs created from this pentest. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateSupplyChainPolicy`

- Creates a Supply Chain policy in the calling account and Region. A policy holds up to five deny rules, which CreatePackageDecision evaluates for every package.
- HTTP: `POST /supplychain/policies` (success 200)
- CLI: `aws continuum create-supply-chain-policy`
- boto3: `create_supply_chain_policy` (client `continuum`)
- IAM actions: `continuum:CreateSupplyChainPolicy`, `continuum:TagResource`

Request (`CreateSupplyChainPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policy` | [SupplyChainPolicy](shapes-3.md#supplychainpolicy) | body | yes |  | The policy to create: its name, description, and rules. |
| `tags` | map<string, string> | body | no | length 0..53 | Tags to add to the policy when it's created. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` | Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same policy returns the policy it created. The same token with a different policy, or after that policy was deleted, returns ConflictException. Tags are not compared, and a repeated create leaves the policy's tags unchanged. |

Response (`CreateSupplyChainPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[a-z0-9]+$` | Opaque identifier generated by the service. |
| `arn` | string | body | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy/[a-z0-9]{1,64}$` | The ARN of the policy. |
| `policy` | [SupplyChainPolicy](shapes-3.md#supplychainpolicy) | body |  | The policy as stored. |
| `createdAt` | timestamp | body |  | The time the policy was created. |
| `updatedAt` | timestamp | body |  | The time the policy was last updated. Equal to createdAt for a new policy. |
| `tags` | map<string, string> | body | length 0..53 | The tags on the policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateSupplyChainPolicyException`

- Creates a policy exception that suppresses specific rules of one policy, customer-managed or service-managed, for packages that match a package identity, until the exception expires. An exception never produces an allow decision on its own.
- HTTP: `POST /supplychain/policy-exceptions` (success 200)
- CLI: `aws continuum create-supply-chain-policy-exception`
- boto3: `create_supply_chain_policy_exception` (client `continuum`)
- IAM actions: `continuum:CreateSupplyChainPolicyException`, `continuum:TagResource`

Request (`CreateSupplyChainPolicyExceptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `exception` | [SupplyChainPolicyException](shapes-3.md#supplychainpolicyexception) | body | yes |  | The exception to create: the policy and rules it suppresses, the package it applies to, a justification, and an expiry time. |
| `tags` | map<string, string> | body | no | length 0..53 | Tags to add to the policy exception when it's created. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` | Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same exception returns the exception it created. The same token with a different exception, or after that exception was deleted, returns ConflictException. Tags are not compared, and a repeated create leaves the exception's tags unchanged. |

Response (`CreateSupplyChainPolicyExceptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[a-z0-9]+$` | Opaque identifier generated by the service. |
| `arn` | string | body | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy-exception/[a-z0-9]{1,64}$` | The ARN of the policy exception. |
| `exception` | [SupplyChainPolicyException](shapes-3.md#supplychainpolicyexception) | body |  | The policy exception as stored. |
| `status` | [ExceptionStatus](shapes-2.md#exceptionstatus) | body |  | Computed from expiresAt at read time. |
| `createdAt` | timestamp | body |  | The time the policy exception was created. |
| `updatedAt` | timestamp | body |  | The time the policy exception was last updated. Equal to createdAt for a new exception. |
| `tags` | map<string, string> | body | length 0..53 | The tags on the policy exception. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateTargetDomain`

- Creates a target domain.
- HTTP: `POST /target-domains` (success 200)
- CLI: `aws continuum create-target-domain`
- boto3: `create_target_domain` (client `continuum`)
- IAM actions: `continuum:CreateTargetDomain`, `continuum:TagResource`

Request (`CreateTargetDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetDomainName` | string | body | yes |  | Domain name of the target domain. |
| `verificationMethod` | [DomainVerificationMethod](shapes-2.md#domainverificationmethod) | body | yes |  | Verification method for the target domain. |
| `tags` | map<string, string> | body | no | length 0..53 | Tags to add to the target domain when it's created. |

Response (`CreateTargetDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | body |  | Unique identifier of the created target domain. |
| `domainName` | string | body |  | Name of the created target domain. |
| `verificationStatus` | [TargetDomainStatus](shapes-3.md#targetdomainstatus) | body |  | Current verification status of the registered target domain. |
| `verificationStatusReason` | string | body |  | Reason for the current target domain verification status. |
| `verificationDetails` | [TargetDomainVerificationDetails](shapes-3.md#targetdomainverificationdetails) | body |  | Verification details to verify registered target domain. |
| `createdAt` | timestamp | body |  | Timestamp when the target domain was registered. |
| `verifiedAt` | timestamp | body |  | Timestamp when the target domain was last successfully verified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteCollector`

- Deletes the Collector for the caller's account. The Collector first enters PENDING_DELETION, then the service removes its schedule, AWS Config service-linked recorder, versioned S3 bucket, KMS key, and persisted record.
- HTTP: `DELETE /collectors/{collectorId}` (success 204)
- CLI: `aws continuum delete-collector`
- boto3: `delete_collector` (client `continuum`)
- IAM actions: `continuum:DeleteCollector`
- Idempotent

Request (`DeleteCollectorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collectorId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the collector. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteEnvironment`

- Deletes an environment and its associated resources.
- HTTP: `DELETE /environments/{environmentId}` (success 204)
- CLI: `aws continuum delete-environment`
- boto3: `delete_environment` (client `continuum`)
- IAM actions: `continuum:DeleteEnvironment`
- Idempotent

Request (`DeleteEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteIntegration`

- Deletes an integration and releases its name and account quota. Its retained CreateIntegration token receipt can still replay the original result without recreating the integration. Shared provider registrations are retained: deleting one integration does not remove provider access used by another integration. A fresh GitHub CreateIntegration attempt requires a fresh OAuth authorization code and a new clientToken.
- HTTP: `DELETE /integrations/{integrationId}` (success 204)
- CLI: `aws continuum delete-integration`
- boto3: `delete_integration` (client `continuum`)
- IAM actions: `continuum:DeleteIntegration`
- Idempotent

Request (`DeleteIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `integrationId` | string | uri | yes | length 1..64; pattern `^[a-z0-9-]+$` | The identifier of the integration. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteSupplyChainPolicy`

- Deletes a policy and every policy exception that references it.
- HTTP: `DELETE /supplychain/policies/{id}` (success 204)
- CLI: `aws continuum delete-supply-chain-policy`
- boto3: `delete_supply_chain_policy` (client `continuum`)
- IAM actions: `continuum:DeleteSupplyChainPolicy`
- Idempotent

Request (`DeleteSupplyChainPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteSupplyChainPolicyException`

- Deletes a policy exception. Subsequent decisions no longer consider this exception.
- HTTP: `DELETE /supplychain/policy-exceptions/{id}` (success 204)
- CLI: `aws continuum delete-supply-chain-policy-exception`
- boto3: `delete_supply_chain_policy_exception` (client `continuum`)
- IAM actions: `continuum:DeleteSupplyChainPolicyException`
- Idempotent

Request (`DeleteSupplyChainPolicyExceptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy exception to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteTargetDomain`

- Deletes a target domain record.
- HTTP: `DELETE /target-domains/{targetDomainId}` (success 200)
- CLI: `aws continuum delete-target-domain`
- boto3: `delete_target_domain` (client `continuum`)
- IAM actions: `continuum:DeleteTargetDomain`
- Idempotent

Request (`DeleteTargetDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetDomainId` | string | uri | yes |  | Unique identifier of the target domain to delete. |

Response (`DeleteTargetDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | body |  | Unique identifier of the deleted target domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateCollector`

- Removes one Collector association from this Environment, preserving its other associations. The stored Collector data-access role is cleared when no Collector associations remain. The Environment owner must have permission to disassociate. A current Collector access grant is not required, and the Collector does not need to remain active or present, so stale or revoked associations can be cleaned up.
- HTTP: `POST /environments/{environmentId}/collectors/disassociate` (success 204)
- CLI: `aws continuum disassociate-collector`
- boto3: `disassociate_collector` (client `continuum`)
- IAM actions: `continuum:DisassociateCollector`
- Idempotent

Request (`DisassociateCollectorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `collectorArn` | string | body | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the collector. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCodeFinding`

- Retrieves the current state and details of a finding.
- HTTP: `GET /environments/{environmentId}/code-findings/{findingId}` (success 200)
- CLI: `aws continuum get-code-finding`
- boto3: `get_code_finding` (client `continuum`)
- IAM actions: `continuum:GetCodeFinding`
- Read-only

Request (`GetCodeFindingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `findingId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the finding. |

Response (`GetCodeFindingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `type` | [FindingType](shapes-1.md#findingtype) | body |  | What kind of finding this is, and who produced it. |
| `title` | string | body | length 1..2048 | The title. |
| `severity` | [FindingSeverityId](shapes-1.md#findingseverityid) | body |  | The severity. |
| `summary` | string | body | length 1..65536 | The summary. |
| `detailedDescription` | string | body | length 1..65536 | The detailed Description. |
| `category` | string | body | length 1..512 | The category. |
| `subCategory` | string | body | length 1..512 | The sub Category. |
| `cweIds` | list<string> | body | length 0..64 | The cwe Ids. |
| `owaspCategory` | string | body | length 1..512 | The owasp Category. |
| `mitigation` | string | body | length 1..65536 | The mitigation. |
| `filePath` | string | body | length 1..4096 | The file Path. |
| `lineNumber` | integer | body |  | The line Number. |
| `cveId` | string | body | length 1..64 | The identifier of the cve. |
| `cvssBaseScore` | double | body |  | The cvss Base Score. |
| `affectedPackages` | list<[AffectedPackage](shapes-1.md#affectedpackage)> | body | length 0..256 | The affected Packages. |
| `vulnerableCode` | string | body | length 1..32768 | The vulnerable Code. |
| `relevantInputs` | list<string> | body | length 0..256 | The relevant Inputs. |
| `stepsToReproduce` | list<string> | body | length 0..256 | The steps To Reproduce. |
| `validation` | [FindingValidation](shapes-1.md#findingvalidation) | body |  | The validator's assessment. Absent when no validation ran. |
| `endLine` | integer | body |  | The end Line. |
| `mitreTechniques` | list<string> | body | length 0..256 | The mitre Techniques. |
| `remediationReferences` | list<string> | body | length 0..256 | The remediation References. |
| `ocsfClass` | [FindingOcsfClass](shapes-1.md#findingocsfclass) | body |  | The ocsf Class. |
| `ocsfSchemaVersion` | string | body | length 1..512 | The ocsf Schema Version. |
| `productName` | string | body | length 1..512 | The product Name. |
| `productVendorName` | string | body | length 1..512 | The product Vendor Name. |
| `productVersion` | string | body | length 1..512 | The product Version. |
| `sourceStatus` | string | body | length 1..512 | The source Status. |
| `sourceStatusId` | integer | body |  | The identifier of the source Status. |
| `firstSeenAt` | timestamp | body |  | The first Seen At. |
| `findingTypes` | list<string> | body | length 0..256 | The finding Types. |
| `vulnerabilities` | list<[FindingVulnerability](shapes-1.md#findingvulnerability)> | body | length 0..256 | The vulnerabilities. |
| `resources` | list<[FindingResource](shapes-1.md#findingresource)> | body | length 0..256 | The resources. |
| `posture` | [FindingPosture](shapes-1.md#findingposture) | body |  | The compliance posture, for an Application Security Posture Finding. Absent for a vulnerability finding. |
| `findingId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the finding. |
| `findingArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+/code-findings/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the finding. |
| `environmentId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `source` | string | body | length 1..256 | The source. |
| `sourceFindingId` | string | body | length 1..1024 | The identifier of the source Finding. |
| `reportedAt` | timestamp | body |  | The reported At. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | body |  | The lifecycle status of a finding as it moves through Continuum's processing pipeline. CONFIRMED, DISCARDED, and NOT_PURSUED are terminal states. A CONFIRMED finding is associated with an issue, which owns the subsequent remediation lifecycle. The finding's own status doesn't change after that. |
| `statusUpdatedAt` | timestamp | body |  | The status Updated At. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `scanRunId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the scan Run. |
| `statusMessage` | string | body | length 1..1024 | The status Message. |
| `discardReason` | [FindingDiscardReason](shapes-1.md#findingdiscardreason) | body |  | Why a finding was not escalated into an issue. Present only when status is DISCARDED. |
| `discardReasoning` | string | body | length 1..1024 | The discard Reasoning. |
| `duplicateOfIssueId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the duplicate Of Issue. |
| `createdIssueId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the created Issue. |
| `completedAt` | timestamp | body |  | The completed At. |
| `sourceRepository` | [CodeSourceRepository](shapes-2.md#codesourcerepository) | body |  | The historical repository or archive this item came from. Absent when source lineage is not yet pinned, or when older records cannot be resolved. Absence means unknown, not the currently configured repository. An issue carries its primary finding's source; all sourced members must have compatible repository provenance. |
| `notPursuedReason` | [NotPursuedReason](shapes-2.md#notpursuedreason) | body |  | May be present when status is NOT_PURSUED: why Continuum did not pursue it. Only findings submitted with CreateCodeFinding are returned when not pursued, so in practice FOCUS_MODE. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCodeIssue`

- Retrieves the current state and details of an issue.
- HTTP: `GET /environments/{environmentId}/code-issues/{issueId}` (success 200)
- CLI: `aws continuum get-code-issue`
- boto3: `get_code_issue` (client `continuum`)
- IAM actions: `continuum:GetCodeIssue`
- Read-only

Request (`GetCodeIssueInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `issueId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the issue. |

Response (`GetCodeIssueOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceRepository` | [CodeSourceRepository](shapes-2.md#codesourcerepository) | body |  | The historical repository or archive this item came from. Absent when source lineage is not yet pinned, or when older records cannot be resolved. Absence means unknown, not the currently configured repository. An issue carries its primary finding's source; all sourced members must have compatible repository provenance. |
| `issueId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the issue. |
| `issueArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+/code-issues/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the issue. |
| `name` | string | body | length 1..255 | The name of the resource. |
| `synopsis` | string | body | length 1..4096 | The synopsis. |
| `severity` | [IssueSeverity](shapes-1.md#issueseverity) | body |  | The severity. |
| `confidence` | integer | body | range 0..100 | The confidence. |
| `severityReasoning` | string | body | length 1..4096 | The severity Reasoning. |
| `summary` | string | body | length 1..2048 | The summary. |
| `findingIds` | list<string> | body | length 1..50 | The finding Ids. |
| `status` | [IssueStatus](shapes-1.md#issuestatus) | body |  | The current status of the resource. |
| `phase` | [IssuePhase](shapes-1.md#issuephase) | body |  | The phase. |
| `statusReason` | [IssueStatusReason](shapes-1.md#issuestatusreason) | body |  | The status Reason. |
| `statusMessage` | string | body | length 1..1024 | The status Message. |
| `statusUpdatedAt` | timestamp | body |  | The status Updated At. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the resource was last updated. |
| `evidenceAvailability` | [IssueEvidenceAvailability](shapes-1.md#issueevidenceavailability) | body |  | The evidence Availability. |
| `patchDelivery` | [IssuePatchDelivery](shapes-1.md#issuepatchdelivery) | body |  | The patch Delivery. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCodeIssueArtifact`

- Retrieves one immutable artifact attached to an issue, including its content.
- HTTP: `GET /environments/{environmentId}/code-issues/{issueId}/artifacts/{artifactId}` (success 200)
- CLI: `aws continuum get-code-issue-artifact`
- boto3: `get_code_issue_artifact` (client `continuum`)
- IAM actions: `continuum:GetCodeIssueArtifact`
- Read-only

Request (`GetCodeIssueArtifactInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `issueId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the issue. |
| `artifactId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the artifact. |

Response (`GetCodeIssueArtifactOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `artifactId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the artifact. |
| `artifactType` | [IssueArtifactType](shapes-1.md#issueartifacttype) | body |  | The artifact Type. |
| `mediaType` | string | body | length 3..255 | The media Type. |
| `body` | [IssueArtifactBody](shapes-2.md#issueartifactbody) | body |  | The projected body of an artifact. The active member is selected by the artifact's artifactType, and for a type that carries more than one payload kind by the stored content's own discriminator; `raw` carries content for types with no defined shape yet and for content that did not match its shape. |
| `metadata` | document | body |  | The metadata. |
| `producer` | [IssueArtifactProducerSummary](shapes-1.md#issueartifactproducersummary) | body |  | The producer. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCodeScan`

- Retrieves one customer-visible environment scan.
- HTTP: `GET /environments/{environmentId}/code-scans/{scanRunId}` (success 200)
- CLI: `aws continuum get-code-scan`
- boto3: `get_code_scan` (client `continuum`)
- IAM actions: `continuum:GetCodeScan`
- Read-only

Request (`GetCodeScanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `scanRunId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the scan Run. |

Response (`GetCodeScanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scan` | [CodeScanData](shapes-1.md#codescandata) | body |  | The scan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCollector`

- Retrieves the current state of the Collector for the caller's account.
- HTTP: `GET /collectors/{collectorId}` (success 200)
- CLI: `aws continuum get-collector`
- boto3: `get_collector` (client `continuum`)
- IAM actions: `continuum:GetCollector`
- Read-only

Request (`GetCollectorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collectorId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the collector. |

Response (`GetCollectorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collectorId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the collector. |
| `collectorArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the collector. |
| `type` | [CollectorType](shapes-1.md#collectortype) | body |  | The type. |
| `status` | [CollectorStatus](shapes-1.md#collectorstatus) | body |  | The current status of the resource. |
| `configRecorderArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:config:[a-z0-9-]+:[0-9]{12}:config(uration)?-recorder/[a-zA-Z0-9_/-]+$` | The Amazon Resource Name (ARN) of the config Recorder. |
| `kubernetesClusterRoleArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the kubernetes Cluster Role. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the resource was last updated. |
| `tags` | map<string, string> | body | length 0..53 | The tags on the Collector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCollectorDataAccessAuthorization`

- Authorizes an Environment's access to a Collector's data. Continuum calls this operation with the Environment's Collector data-access role before it reads the Collector's inventory, so grant continuum:GetCollectorDataAccessAuthorization to that role and, for a Collector in another account, in the Collector's resource policy. The operation evaluates the action against the exact Collector ARN and the Collector's current resource policy using IAM and the caller's authenticated request context, with environmentArn as the continuum:EnvironmentArn condition key. A successful request returns HTTP 200 with no response members. If access is not granted, the operation returns AccessDeniedException without disclosing Collector existence, ownership, or the policy layer that denied access. The service does not reinterpret the policy using only an account ID.
- HTTP: `GET /collectors/{collectorId}/data-access-authorization` (success 200)
- CLI: `aws continuum get-collector-data-access-authorization`
- boto3: `get_collector_data_access_authorization` (client `continuum`)
- IAM actions: `continuum:GetCollectorDataAccessAuthorization`
- Read-only

Request (`GetCollectorDataAccessAuthorizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | query `accountId` | yes | length 12..12; pattern `^[0-9]{12}$` | The identifier of the account. |
| `collectorId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the collector. |
| `environmentArn` | string | query `environmentArn` | no | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the environment. |

Response (`GetCollectorDataAccessAuthorizationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetEnvironment`

- Retrieves the current state and configuration of an environment.
- HTTP: `GET /environments/{environmentId}` (success 200)
- CLI: `aws continuum get-environment`
- boto3: `get_environment` (client `continuum`)
- IAM actions: `continuum:GetEnvironment`
- Read-only

Request (`GetEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |

Response (`GetEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `environmentArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the environment. |
| `name` | string | body | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The name of the resource. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | body |  | The current status of the resource. |
| `statusMessage` | string | body | length 1..1024 | The status Message. |
| `statusUpdatedAt` | timestamp | body |  | The status Updated At. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the resource was last updated. |
| `configuration` | [EnvironmentConfigurationDetails](shapes-1.md#environmentconfigurationdetails) | body |  | The configuration. |
| `tags` | map<string, string> | body | length 0..53 | The tags on the environment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetIntegration`

- Retrieves information about an integration.
- HTTP: `GET /integrations/{integrationId}` (success 200)
- CLI: `aws continuum get-integration`
- boto3: `get_integration` (client `continuum`)
- IAM actions: `continuum:GetIntegration`
- Read-only

Request (`GetIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `integrationId` | string | uri | yes | length 1..64; pattern `^[a-z0-9-]+$` | The identifier of the integration. |

Response (`GetIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | body | length 1..64; pattern `^[a-z0-9-]+$` | The identifier of the integration. |
| `integrationArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:integrations/[a-z0-9-]+$` | The Amazon Resource Name (ARN) of the integration. |
| `name` | string | body | length 1..255 | The name of the resource. |
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | body |  | The immutable provider type for the integration. |
| `providerDetails` | [ProviderDetails](shapes-1.md#providerdetails) | body |  | Provider-specific details for an integration. Only one member will be present. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the resource was last updated. |
| `kmsKeyId` | string | body | length 1..2048 | Identifies a customer managed KMS key. On create, accepts a key ID, key ARN, alias name, or alias ARN. On read, the service returns the resolved key ARN. |
| `tags` | map<string, string> | body | length 0..53 | The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 `aws:cloudformation:` tags when a CloudFormation stack creates it. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetPackageDecision`

- Returns one package decision owned by the calling account. Never re-evaluates. Use ListDecisionEvidence to read the evidence recorded for the decision.
- HTTP: `GET /supplychain/package-decisions/{decisionId}` (success 200)
- CLI: `aws continuum get-package-decision`
- boto3: `get_package_decision` (client `continuum`)
- IAM actions: `continuum:GetPackageDecision`
- Read-only

Request (`GetPackageDecisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `decisionId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the decision, as returned by CreatePackageDecision. |

Response (`GetPackageDecisionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `decisionId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The ID of the decision. |
| `evaluatedAt` | timestamp | body |  | The time the package was evaluated. Policy exceptions are applied based on this time. |
| `completedAt` | timestamp | body |  | The time the decision was recorded. |
| `canonicalPurl` | string | body | length 7..4096; pattern `^pkg:[a-z][a-z0-9-\.]+/.*$` | The package URL (purl) that was evaluated, as accepted by the service. |
| `evaluatedAction` | [PackageAction](shapes-2.md#packageaction) | body |  | The result of policy evaluation: DENY when the malicious-package baseline or a deny rule matched and no policy exception suppressed it, otherwise ALLOW. |
| `enforcementAction` | [PackageAction](shapes-2.md#packageaction) | body |  | The action the caller was told to take. It differs from evaluatedAction only when enforcementMode is AUDIT. |
| `enforcementMode` | [EnforcementMode](shapes-2.md#enforcementmode) | body |  | The strongest enforcement mode among matches that a policy exception didn't suppress: ENFORCE for the malicious-package baseline or an enforced rule, AUDIT for an audit-mode rule. NONE when there is no such match, including when policy exceptions suppressed every match. |
| `reason` | [DecisionReason](shapes-2.md#decisionreason) | body |  | Why the decision was made. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetResourcePolicy`

- Retrieves the resource policy attached to a Continuum resource.
- HTTP: `GET /resourcepolicy` (success 200)
- CLI: `aws continuum get-resource-policy`
- boto3: `get_resource_policy` (client `continuum`)
- IAM actions: `continuum:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | query `arn` | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:[a-z-]+/[a-z0-9]+(/[a-z-]+/[a-z0-9]+)*$` | The Amazon Resource Name (ARN) of the resource. |

Response (`GetResourcePolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:[a-z-]+/[a-z0-9]+(/[a-z-]+/[a-z0-9]+)*$` | The Amazon Resource Name (ARN) of the resource. |
| `policy` | string | body | length 0..131072; sensitive | The policy. |
| `revisionId` | string | body | length 1..64 | The identifier of the revision. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetSupplyChainManagedPolicy`

- Returns one read-only policy created and managed by an AWS service, such as the malicious-package baseline. You can read a service-managed policy and create policy exceptions for it, but you can't change or delete it.
- HTTP: `GET /supplychain/managed-policies/{id}` (success 200)
- CLI: `aws continuum get-supply-chain-managed-policy`
- boto3: `get_supply_chain_managed_policy` (client `continuum`)
- IAM actions: `continuum:GetSupplyChainManagedPolicy`
- Read-only

Request (`GetSupplyChainManagedPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the service-managed policy. ListSupplyChainPolicies returns the IDs. |

Response (`GetSupplyChainManagedPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The ID of the service-managed policy. |
| `arn` | string | body | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-managed-policy/[a-z0-9]{1,64}$` | The ARN of the service-managed policy. |
| `managedBy` | string | body | length 1..128; pattern `^[a-z0-9-]+(\.[a-z0-9-]+)*\.amazonaws\.com$` | The AWS service that manages the policy, as a service principal. |
| `policy` | [SupplyChainPolicy](shapes-3.md#supplychainpolicy) | body |  | The name, description, and rules of the policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetSupplyChainPolicy`

- Returns one policy owned by the calling account. The path identifier is the opaque ID returned by CreateSupplyChainPolicy.
- HTTP: `GET /supplychain/policies/{id}` (success 200)
- CLI: `aws continuum get-supply-chain-policy`
- boto3: `get_supply_chain_policy` (client `continuum`)
- IAM actions: `continuum:GetSupplyChainPolicy`
- Read-only

Request (`GetSupplyChainPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy. |

Response (`GetSupplyChainPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy. |
| `arn` | string | body | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy/[a-z0-9]{1,64}$` | The ARN of the policy. |
| `policy` | [SupplyChainPolicy](shapes-3.md#supplychainpolicy) | body |  | The name, description, and rules of the policy. |
| `createdAt` | timestamp | body |  | The time the policy was created. |
| `updatedAt` | timestamp | body |  | The time the policy was last updated. |
| `tags` | map<string, string> | body | length 0..53 | The tags on the policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAssociatedCollectors`

- Lists the Collectors currently associated with one Environment in ascending collectorId order. Each entry carries the Collector ARN, so a listed association can be passed straight to DisassociateCollector, including when the Collector belongs to another account. An association recorded before Continuum persisted the ARN is omitted from the response, because without the ARN it cannot be acted on.
- HTTP: `GET /environments/{environmentId}/collectors` (success 200)
- CLI: `aws continuum list-associated-collectors`
- boto3: `list_associated_collectors` (client `continuum`)
- IAM actions: `continuum:ListAssociatedCollectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `associatedCollectors`
- Read-only

Request (`ListAssociatedCollectorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of associated Collectors to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token returned by a prior request. |

Response (`ListAssociatedCollectorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `associatedCollectors` | list<[AssociatedCollector](shapes-1.md#associatedcollector)> | body | length 0..100 | The associated Collectors. |
| `nextToken` | string | body | length 1..2048 | Pagination token for the next page, if present. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAssociatedEnvironments`

- Lists the Environments currently associated with one Collector in lexicographically ascending environmentArn order. The ARN identifies each Environment across accounts within the Collector's Region.
- HTTP: `GET /collectors/{collectorId}/environments` (success 200)
- CLI: `aws continuum list-associated-environments`
- boto3: `list_associated_environments` (client `continuum`)
- IAM actions: `continuum:ListAssociatedEnvironments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `associatedEnvironments`
- Read-only

Request (`ListAssociatedEnvironmentsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collectorId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the collector. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of Environment associations to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token returned by a prior request. |

Response (`ListAssociatedEnvironmentsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `associatedEnvironments` | list<[AssociatedEnvironment](shapes-1.md#associatedenvironment)> | body | length 0..100 | The associated Environments. |
| `nextToken` | string | body | length 1..2048 | Pagination token for the next page, if present. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCodeFindings`

- Lists the findings in an environment in descending findingId order.
- HTTP: `GET /environments/{environmentId}/code-findings` (success 200)
- CLI: `aws continuum list-code-findings`
- boto3: `list_code_findings` (client `continuum`)
- IAM actions: `continuum:ListCodeFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListCodeFindingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls. |

Response (`ListCodeFindingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[FindingSummary](shapes-1.md#findingsummary)> | body |  | The items. |
| `nextToken` | string | body | length 1..2048 | A pagination token to retrieve the next page of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCodeIssueArtifacts`

- Lists the artifacts attached to an issue in descending artifactId order. Content is returned by GetCodeIssueArtifact.
- HTTP: `GET /environments/{environmentId}/code-issues/{issueId}/artifacts` (success 200)
- CLI: `aws continuum list-code-issue-artifacts`
- boto3: `list_code_issue_artifacts` (client `continuum`)
- IAM actions: `continuum:ListCodeIssueArtifacts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListCodeIssueArtifactsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `issueId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the issue. |
| `artifactType` | [IssueArtifactType](shapes-1.md#issueartifacttype) | query `artifactType` | no |  | The artifact Type. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls. |

Response (`ListCodeIssueArtifactsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[IssueArtifactItem](shapes-1.md#issueartifactitem)> | body |  | The items. |
| `nextToken` | string | body | length 1..2048 | A pagination token to retrieve the next page of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCodeIssues`

- Lists the issues in an environment in descending issueId order.
- HTTP: `GET /environments/{environmentId}/code-issues` (success 200)
- CLI: `aws continuum list-code-issues`
- boto3: `list_code_issues` (client `continuum`)
- IAM actions: `continuum:ListCodeIssues`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListCodeIssuesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls. |

Response (`ListCodeIssuesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[IssueSummary](shapes-1.md#issuesummary)> | body |  | The items. |
| `nextToken` | string | body | length 1..2048 | A pagination token to retrieve the next page of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCodeScans`

- Lists customer-visible scans for one environment in descending scanRunId order.
- HTTP: `GET /environments/{environmentId}/code-scans` (success 200)
- CLI: `aws continuum list-code-scans`
- boto3: `list_code_scans` (client `continuum`)
- IAM actions: `continuum:ListCodeScans`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `scans`
- Read-only

Request (`ListCodeScansInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of scans to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token returned by a prior request. |

Response (`ListCodeScansOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scans` | list<[CodeScanSummary](shapes-1.md#codescansummary)> | body |  | The scans. |
| `nextToken` | string | body | length 1..2048 | Pagination token for the next page, if present. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCollectors`

- Lists the Collectors owned by the authenticated caller's account, including a Collector whose deletion is in progress. A Collector that is still being created is omitted. The account-scoped Collector quota currently permits at most one result, so no result ordering applies.
- HTTP: `GET /collectors` (success 200)
- CLI: `aws continuum list-collectors`
- boto3: `list_collectors` (client `continuum`)
- IAM actions: `continuum:ListCollectors`
- Read-only

Request (`ListCollectorsInput`):

(no members)

Response (`ListCollectorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[CollectorSummary](shapes-1.md#collectorsummary)> | body | length 0..1 | The items. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListEnvironments`

- Lists all environments in your account in descending environmentId order.
- HTTP: `GET /environments` (success 200)
- CLI: `aws continuum list-environments`
- boto3: `list_environments` (client `continuum`)
- IAM actions: `continuum:ListEnvironments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListEnvironmentsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls. |

Response (`ListEnvironmentsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[EnvironmentListEntry](shapes-1.md#environmentlistentry)> | body |  | The items. |
| `nextToken` | string | body | length 1..2048 | A pagination token to retrieve the next page of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListIntegrations`

- Lists the integrations in your account in descending integrationId order.
- HTTP: `GET /integrations` (success 200)
- CLI: `aws continuum list-integrations`
- boto3: `list_integrations` (client `continuum`)
- IAM actions: `continuum:ListIntegrations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListIntegrationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Must be between 1 and 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token returned by a previous call, used to retrieve the next page of results. |

Response (`ListIntegrationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[IntegrationSummary](shapes-1.md#integrationsummary)> | body |  | The items. |
| `nextToken` | string | body | length 1..2048 | A pagination token returned by a previous call, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutResourcePolicy`

- Creates or replaces the resource policy attached to a Continuum resource.
- HTTP: `PUT /resourcepolicy` (success 200)
- CLI: `aws continuum put-resource-policy`
- boto3: `put_resource_policy` (client `continuum`)
- IAM actions: `continuum:PutResourcePolicy`
- Idempotent

Request (`PutResourcePolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:[a-z-]+/[a-z0-9]+(/[a-z-]+/[a-z0-9]+)*$` | The Amazon Resource Name (ARN) of the resource. |
| `policy` | string | body | no | length 1..131072; sensitive | The resource policy document to attach.<br>The following example policy allows the specified AWS account (the environment account) to call `continuum:GetCollectorDataAccessAuthorization` on the collector identified by the resource ARN. This authorizes cross-account collector data access. |
| `expectedRevisionId` | string | body | no | length 1..64 | The identifier of the expected Revision. |

Response (`PutResourcePolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:[a-z-]+/[a-z0-9]+(/[a-z-]+/[a-z0-9]+)*$` | The Amazon Resource Name (ARN) of the resource. |
| `policy` | string | body | length 0..131072; sensitive | The policy. |
| `revisionId` | string | body | length 1..64 | The identifier of the revision. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartIntegrationAuthorization`

- Starts an OAuth authorization for a new integration and returns the values the caller sends to the provider's authorization endpoint. The authorization belongs to the calling AWS account, can be redeemed once by CreateIntegration from that same account, and expires after ten minutes.
- HTTP: `POST /integration-authorizations` (success 201)
- CLI: `aws continuum start-integration-authorization`
- boto3: `start_integration_authorization` (client `continuum`)
- IAM actions: `continuum:StartIntegrationAuthorization`

Request (`StartIntegrationAuthorizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `providerType` | [IntegrationAuthorizationProviderType](shapes-1.md#integrationauthorizationprovidertype) | body | yes |  | Provider to authorize. |
| `name` | string | body | no | length 1..255 | The name of the resource. |

Response (`StartIntegrationAuthorizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `state` | string | body | length 1..1024; sensitive | An opaque OAuth `state` value that binds the authorization callback to the request that started it. |
| `codeChallenge` | string | body | length 43..128; pattern `^[A-Za-z0-9_-]+$` | PKCE code challenge to send as the OAuth `code_challenge` parameter. |
| `codeChallengeMethod` | [OAuthCodeChallengeMethod](shapes-1.md#oauthcodechallengemethod) | body |  | The code Challenge Method. |
| `expiresAt` | timestamp | body |  | Time after which CreateIntegration no longer accepts this authorization. Uses the same date-time wire format as every other Continuum integration timestamp. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateCollector`

- Updates the customer-controlled mutable properties of a Collector. Only the name and Kubernetes cluster IAM role can be changed.
- HTTP: `PATCH /collectors/{collectorId}` (success 200)
- CLI: `aws continuum update-collector`
- boto3: `update_collector` (client `continuum`)
- IAM actions: `continuum:UpdateCollector`, `iam:PassRole`
- Idempotent

Request (`UpdateCollectorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collectorId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the collector. |
| `name` | string | body | no | length 1..255 | The name of the resource. |
| `kubernetesClusterRole` | [KubernetesClusterRoleUpdate](shapes-1.md#kubernetesclusterroleupdate) | body | no |  | The kubernetes Cluster Role. |

Response (`UpdateCollectorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collectorId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the collector. |
| `collectorArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the collector. |
| `type` | [CollectorType](shapes-1.md#collectortype) | body |  | The type. |
| `status` | [CollectorStatus](shapes-1.md#collectorstatus) | body |  | The current status of the resource. |
| `configRecorderArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:config:[a-z0-9-]+:[0-9]{12}:config(uration)?-recorder/[a-zA-Z0-9_/-]+$` | The Amazon Resource Name (ARN) of the config Recorder. |
| `kubernetesClusterRoleArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the kubernetes Cluster Role. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateEnvironment`

- Updates the customer-controlled mutable properties of an environment. Only the name, the environment's S3 integration source and repository selections, its scan frequency, its network policy, and its patch creation policy can be changed.
- HTTP: `PATCH /environments/{environmentId}` (success 200)
- CLI: `aws continuum update-environment`
- boto3: `update_environment` (client `continuum`)
- IAM actions: `continuum:UpdateEnvironment`, `iam:PassRole`
- Idempotent

Request (`UpdateEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `name` | string | body | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The name of the resource. |
| `configuration` | [UpdateEnvironmentConfiguration](shapes-1.md#updateenvironmentconfiguration) | body | no |  | The configuration. |

Response (`UpdateEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `environmentArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the environment. |
| `name` | string | body | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The name of the resource. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | body |  | The current status of the resource. |
| `statusMessage` | string | body | length 1..1024 | The status Message. |
| `statusUpdatedAt` | timestamp | body |  | The status Updated At. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `configuration` | [EnvironmentConfigurationDetails](shapes-1.md#environmentconfigurationdetails) | body |  | The configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateIntegration`

- Rotates the credentials used by an Amazon S3 integration. Only S3 integrations can be updated; GitHub integrations cannot be modified. The integration's name, provider type, and bucket remain fixed.<br>The caller must have iam:PassRole permission for the supplied role, including when only the external ID changes. Continuum verifies that the role can be assumed with the requested external ID and can access the existing bucket before saving both credentials atomically. Omitting externalId preserves its current value. Repeating both current credentials leaves updatedAt unchanged, but still requires authorization and access validation.
- HTTP: `PATCH /integrations/{integrationId}` (success 200)
- CLI: `aws continuum update-integration`
- boto3: `update_integration` (client `continuum`)
- IAM actions: `continuum:UpdateIntegration`, `iam:PassRole`
- Idempotent

Request (`UpdateIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `integrationId` | string | uri | yes | length 1..64; pattern `^[a-z0-9-]+$` | The identifier of the integration. |
| `providerConfiguration` | [UpdateProviderConfiguration](shapes-1.md#updateproviderconfiguration) | body | yes |  | Provider-specific changes to apply. The union member must match the integration's provider type, and only S3 integrations can be updated. |

Response (`UpdateIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | body | length 1..64; pattern `^[a-z0-9-]+$` | Unique identifier of a Continuum integration. |
| `integrationArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:integrations/[a-z0-9-]+$` | ARN of a Continuum integration, of the form `arn:{partition}:continuum:{region}:{account}:integrations/{integrationId}`. |
| `name` | string | body | length 1..255 | The name of the resource. |
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | body |  | The immutable provider type for the integration. |
| `providerDetails` | [ProviderDetails](shapes-1.md#providerdetails) | body |  | Provider-specific details for an integration. Only one member will be present. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_continuum.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreatePackageDecision`: `continuum:CreatePackageDecision` (linked to https://docs.aws.amazon.com/continuum/latest/APIReference/API_CreatePackageDecision.html) | `GetPackageDecision`: `continuum:GetPackageDecision` (linked to https://docs.aws.amazon.com/continuum/latest/APIReference/API_GetPackageDecision.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/continuum/2022-07-26/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/continuum/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

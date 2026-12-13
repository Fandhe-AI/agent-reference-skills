---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/continuum/service/2022-07-26/continuum-2022-07-26.json
---

# AWS Continuum operations (continuum)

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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Environment making the association. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]{1,128}$` | Caller-provided token that makes retried association requests idempotent. The first successful request binds the token to the complete Collector ARN, supplied role, and result for at least 24 hours. During that retry window, reusing it with a different request fails with ConflictException. A matching replay still requires the supplied role to have current Collector access. Once authorized, a matching replay returns the stored result without changing association state. Revocation can deny a replay; it does not remove the stored association or its original result. |
| `collectorArn` | string | body | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The ARN of the Collector to associate with this Environment. |
| `collectorDataAccessRoleArn` | string | body | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | IAM role in the Environment account that Continuum assumes before authorizing access to associated Collector inventory. Every association, including a same-account association, requires this role. The supplied ARN replaces the Environment's previously stored role. The customer is responsible for granting the role access to every Collector that should contribute data. |

Response (`AssociateCollectorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Environment making the association. |
| `environmentArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The ARN of the Environment making the association. |
| `associatedCollector` | [AssociatedCollector](shapes-1.md#associatedcollector) | body |  | The Collector identifier and ARN validated by this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The environment to ingest the finding into. |
| `ocsfDocument` | document | body | yes |  | The OCSF finding document to ingest, verbatim. Must declare a class_uid Continuum supports (2002 Vulnerability Finding, or 2007 Application Security Posture Finding) and validate against the vendored OCSF JSON Schema for that class, including the Continuum overlay requirements that finding_info.uid be present and that vulnerabilities[0].affected_code[0].file identify the code location. With several repositories in the environment, the file path must begin with the repository name. Maximum size 256 KB. Stored verbatim and normalized into the typed Finding members returned by GetCodeFinding. GetCodeFinding does not return the document itself. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` | Caller-provided idempotency token. A retry with the same token and an identical finding document replays the original result; the same token with different content is rejected. |

Response (`CreateCodeFindingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier assigned to the finding. |
| `findingArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+/code-findings/[a-z0-9]+$` | The ARN of the ingested finding. |
| `title` | string | body | length 1..2048 | The title extracted from the submitted document. Always populated at ingestion. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | body |  | The finding's current lifecycle status -- SUBMITTED for a newly ingested finding, or the finding's present status when an idempotent retry replays an already-processed finding. |
| `createdAt` | timestamp | body |  | The timestamp when the finding was ingested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateCodeScan`

- Creates an explicit scan request for one environment. CP creates durable work before any queue delivery occurs. Retrying a request that succeeded, with the same clientToken on the same environment, returns the original scan instead of starting another one. Token handling is not yet atomic: requests with the same token that run at the same time, or a retry after a request that failed partway through, can leave an additional scan, which may end in the FAILED state with a message that it was superseded. Deleting the environment makes its tokens unusable; a later request with one of them returns ResourceNotFoundException. Each environment can have a limited number of scans in progress at the same time. Once that limit is enforced, a request that would exceed it returns ServiceQuotaExceededException; wait for a scan to finish (ListCodeScans shows each scan's status), then retry.
- HTTP: `POST /environments/{environmentId}/code-scans` (success 201)
- CLI: `aws continuum create-code-scan`
- boto3: `create_code_scan` (client `continuum`)
- IAM actions: `continuum:CreateCodeScan`

Request (`CreateCodeScanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | Environment to scan. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]{1,128}$` | An optional token identifying one scan request for this environment. SDKs generate a token when omitted. If a request reaches the service without a token, the service generates one for that request, so each request without a token starts a new scan. To retry a request after a lost response, supply the same token on the same environment; once a request with that token has succeeded, a retry returns the original scan. Concurrent requests with the same token, or a retry after a request that failed partway through, can leave an additional scan, which may end FAILED as superseded. A token is bound to its scan for as long as the service retains the scan's build record, with no shorter expiry. Deleting the environment makes the binding inaccessible: a later request with the token returns ResourceNotFoundException. |

Response (`CreateCodeScanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scan` | [CodeScanSummary](shapes-1.md#codescansummary) | body |  | The scan run this request created, or the scan run a previous request with the same clientToken already accepted. |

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
| `type` | [CollectorType](shapes-1.md#collectortype) | body | no |  | Source to collect. Defaults to AWS_COLLECTOR when omitted. |
| `kubernetesClusterRole` | [KubernetesClusterRoleConfiguration](shapes-1.md#kubernetesclusterroleconfiguration) | body | no |  | IAM role configuration used to collect Kubernetes cluster metadata. The authenticated caller must be allowed to pass its exact roleArn to Continuum. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]{1,128}$` | Caller-provided token that makes retried create requests return the original Collector rather than creating a duplicate. |

Response (`CreateCollectorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collectorId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier assigned to the Collector. |
| `collectorArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The ARN of the created Collector. |
| `type` | [CollectorType](shapes-1.md#collectortype) | body |  | The source collected by this Collector. |
| `status` | [CollectorStatus](shapes-1.md#collectorstatus) | body |  | The current lifecycle status. |
| `createdAt` | timestamp | body |  | The timestamp when the Collector was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateEnvironment`

- Creates an environment and starts its validation and any requested provisioning. Storage provisioning and dependency checks may continue after the initial 201 response; use GetEnvironment to observe completion.
- HTTP: `POST /environments` (success 201)
- CLI: `aws continuum create-environment`
- boto3: `create_environment` (client `continuum`)
- IAM actions: `continuum:CreateEnvironment`, `iam:PassRole`

Request (`CreateEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The customer-visible name of the environment. |
| `configuration` | [CreateEnvironmentConfiguration](shapes-1.md#createenvironmentconfiguration) | body | no |  | Type-specific configuration. Omission creates a code environment with the default operating policy and no sources. |

Response (`CreateEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier assigned to the environment. |
| `environmentArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The ARN of the created environment. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | body |  | The initial status of the environment. Always ACTIVE on successful creation. |
| `createdAt` | timestamp | body |  | The timestamp when the environment was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateIntegration`

- Creates a new integration with an external source provider. Repeating an identical request with the same clientToken returns the original integrationId, integrationArn, and createdAt. Token records are retained for eight hours after success or terminal failure, including after the integration is deleted; replaying a deleted integration's token does not recreate it. An identical request with a retained terminal failure returns the recorded error. Reusing a token with different parameters returns ValidationException. A fresh token starts a new create attempt; if the name is already owned by another integration, ConflictException includes that integration's identifier. An attempt still in progress may return ThrottlingException with retryAfterSeconds set to 1; retry with the same token and identical parameters. GitHub authorization codes are single use. Retry an unresolved attempt with its original token and unchanged parameters first. If the service reports a terminal failure, an expired attempt, or a successful token exchange whose integration could not be saved, restart GitHub authorization with a fresh token and authorization code. The service does not checkpoint provider results for recovery by another request.
- HTTP: `POST /integrations` (success 201)
- CLI: `aws continuum create-integration`
- boto3: `create_integration` (client `continuum`)
- IAM actions: `continuum:CreateIntegration`, `iam:PassRole`

Request (`CreateIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | An optional token identifying one create attempt within the caller's account, Region, and operation. SDKs generate a token when omitted. If a request reaches the service without a token, the service generates one for that request. Each request without a token starts a new attempt. To replay an attempt, supply the same token and identical input. Authorized users and roles in the same account can retry an attempt this way. Token records are retained for eight hours after success or terminal failure, including after deletion of a successfully created integration. Different input with the same token returns ValidationException. |
| `name` | string | body | yes | length 1..255 | The name for the integration. |
| `providerConfiguration` | [ProviderConfiguration](shapes-1.md#providerconfiguration) | body | yes |  | The provider-specific configuration required to create the integration. Only one member may be specified. |

Response (`CreateIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the created integration. |
| `integrationArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:integrations/[a-z0-9]+$` | The ARN of the created integration. |
| `createdAt` | timestamp | body |  | The timestamp when the integration was created. |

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
| `collectorId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Collector to delete. |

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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the environment to delete. |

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
| `integrationId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the integration to delete. |

Response: none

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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Environment whose associations are updated. |
| `collectorArn` | string | body | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The ARN of the Collector to disassociate from this Environment. |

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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The environment that owns the finding. |
| `findingId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the finding to retrieve. |

Response (`GetCodeFindingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `type` | [FindingType](shapes-1.md#findingtype) | body |  | What kind of finding this is. Determines which of the type-specific members below are populated. |
| `title` | string | body | length 1..2048 | The producer's title for the finding. |
| `severity` | [FindingSeverityId](shapes-1.md#findingseverityid) | body |  | The finding's severity. |
| `summary` | string | body | length 1..65536 | A one-paragraph description. |
| `detailedDescription` | string | body | length 1..65536 | The full analysis. |
| `category` | string | body | length 1..512 | The producer's vulnerability category. Not a stable filter key across finding types -- see FindingCategory. |
| `subCategory` | string | body | length 1..512 | A more specific classification within `category`. |
| `cweIds` | list<string> | body | length 0..64 | CWE identifiers classifying the finding. |
| `owaspCategory` | string | body | length 1..512 | The OWASP Top 10 category, when the producer supplies one. |
| `mitigation` | string | body | length 1..65536 | How to fix the finding. |
| `filePath` | string | body | length 1..4096 | The file the finding is about. |
| `lineNumber` | integer | body |  | The 1-indexed line the finding is about. Bounds are enforced server-side rather than by a constraint trait: a numeric constraint generates a distinct newtype per enclosing structure, so the same concept would not share a type across the create input and the read output. |
| `cveId` | string | body | length 1..64 | The CVE this finding reports, for software-composition findings. Both code types can carry one: a customer document supplies it under vulnerabilities[].cve, and Continuum's scanner reports CVEs for dependency-manifest findings. |
| `cvssBaseScore` | double | body |  | The CVSS base score accompanying `cveId`, when the producer supplies one, from 0.0 to 10.0. Not computed by Continuum. The range is enforced server-side, not by a @range trait -- the smithy-rs server SDK does not support range constraints on double shapes (smithy-rs#2007). |
| `affectedPackages` | list<[AffectedPackage](shapes-1.md#affectedpackage)> | body | length 0..256 | Packages implicated by the finding. |
| `vulnerableCode` | string | body | length 1..32768 | The vulnerable code fragment. |
| `relevantInputs` | list<string> | body | length 0..256 | User-controlled inputs that reach the vulnerability. |
| `stepsToReproduce` | list<string> | body | length 0..256 | Steps to reproduce or exploit the finding. |
| `validation` | [FindingValidation](shapes-1.md#findingvalidation) | body |  | The validator's assessment. Absent when no validation ran. |
| `endLine` | integer | body |  | The last line of the affected range, from the document's affected_code[].end_line. |
| `mitreTechniques` | list<string> | body | length 0..256 | MITRE ATT&CK technique identifiers, from the document's finding_info.attacks[].technique.uid. |
| `remediationReferences` | list<string> | body | length 0..256 | Remediation references, from the document's vulnerabilities[].remediation.references. |
| `ocsfClass` | [FindingOcsfClass](shapes-1.md#findingocsfclass) | body |  | The OCSF class the document declared. Determines whether `posture` is populated. |
| `ocsfSchemaVersion` | string | body | length 1..512 | The OCSF schema version the producer wrote against (metadata.version). |
| `productName` | string | body | length 1..512 | The producing product and vendor (metadata.product). |
| `productVendorName` | string | body | length 1..512 |  |
| `productVersion` | string | body | length 1..512 |  |
| `sourceStatus` | string | body | length 1..512 | The producer's own status for the finding, and the enum value behind it. Distinct from `status`, which is Continuum's lifecycle state -- a producer may call a finding "New" while Continuum has it SUBMITTED. |
| `sourceStatusId` | integer | body |  | The producer's numeric enum value for `sourceStatus`. |
| `firstSeenAt` | timestamp | body |  | When the producer first observed the finding (finding_info.first_seen_time). The producer's own clock, not Continuum's. |
| `findingTypes` | list<string> | body | length 0..256 | The producer's own classification of the finding (finding_info.types). |
| `vulnerabilities` | list<[FindingVulnerability](shapes-1.md#findingvulnerability)> | body | length 0..256 | Every vulnerability the document reported. A document may report several; the flat `cveId`/`cvssBaseScore`/`filePath`/`lineNumber` members above carry the first one's identity so a caller that only needs "what and where" does not have to walk this list. |
| `resources` | list<[FindingResource](shapes-1.md#findingresource)> | body | length 0..256 | Resources the document named (resources[]). |
| `posture` | [FindingPosture](shapes-1.md#findingposture) | body |  | The compliance posture, for an Application Security Posture Finding. Absent for a vulnerability finding. |
| `findingId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the finding. |
| `findingArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+/code-findings/[a-z0-9]+$` | The ARN of the finding. |
| `environmentId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The environment that owns the finding. |
| `source` | string | body | length 1..256 | The system that produced the finding. |
| `sourceFindingId` | string | body | length 1..1024 | The producer's own identifier for the finding. |
| `reportedAt` | timestamp | body |  | When the producer reported the finding -- its own clock, which is not Continuum's ingestion time. `createdAt` is when Continuum accepted it; these are genuinely different instants and a reader usually wants this one. For CreateCodeFinding, this is the submitted OCSF document's own top-level `time`. For findings Continuum's scanner produces, it is the finding's own creation time. Continuum does not validate it for plausibility: a producer's value is echoed as given, so a `timestamp` here asserts the unit and format, not that the instant is genuine. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | body |  | The current lifecycle status of the finding. |
| `statusUpdatedAt` | timestamp | body |  | The timestamp when the status last transitioned. |
| `createdAt` | timestamp | body |  | The timestamp when the finding was ingested. |
| `scanRunId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The scan that produced the finding, when it came from one. For a finding Continuum's scanner produced, this is the Continuum scan run (see GetCodeScan). For a finding submitted with CreateCodeFinding, it is the OCSF document's `metadata.correlation_uid`, when that value is a valid ScanRunId. Absent when the finding did not come from a scan. |
| `statusMessage` | string | body | length 1..1024 | Human-readable context about the current status. |
| `discardReason` | [FindingDiscardReason](shapes-1.md#findingdiscardreason) | body |  | Why the finding was not escalated. Present only when status is DISCARDED. |
| `discardReasoning` | string | body | length 1..1024 | Customer-facing explanation accompanying `discardReason`. |
| `duplicateOfIssueId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The existing issue this finding duplicates. Present only for the DUPLICATE_OF\_\* discard reasons. |
| `createdIssueId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The issue Continuum created from this finding. |
| `completedAt` | timestamp | body |  | When processing finished, whether by creating an issue or discarding. Absent while the finding is still in flight. |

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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The environment that owns the issue. |
| `issueId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the issue to retrieve. |

Response (`GetCodeIssueOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `issueId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the issue. |
| `issueArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+/code-issues/[a-z0-9]+$` | The ARN of the issue. |
| `name` | string | body | length 1..255 | The name of the issue. |
| `synopsis` | string | body | length 1..4096 | A free-form synopsis of the issue. |
| `severity` | [IssueSeverity](shapes-1.md#issueseverity) | body |  | Current severity: the FindingSeverity seed at create, overwritten by the authoritative severity that prioritization assigns after validation. |
| `confidence` | integer | body | range 0..100 | The likelihood that this issue is a true positive, expressed as a percentage (0-100). |
| `severityReasoning` | string | body | length 1..4096 | The justification for the current severity. Always leads with a customer-facing basis clause synthesized from how the severity was determined (e.g. "Severity from finding.", "Severity from Continuum system."); when prioritization has run, its own reasoning follows. Issues created before the basis clause was introduced return their original reasoning without it. |
| `summary` | string | body | length 1..2048 | The remediation completion summary, when the green stage has run. |
| `findingIds` | list<string> | body | length 1..50 | The findings that motivated this issue. Bare identifiers only -- a caller authorized for GetCodeIssue is not necessarily authorized to read finding detail; call GetCodeFinding for that. Every referenced finding is included regardless of origin (both CustomerUploaded and ContinuumScanner). |
| `status` | [IssueStatus](shapes-1.md#issuestatus) | body |  | The current lifecycle status of the issue. |
| `phase` | [IssuePhase](shapes-1.md#issuephase) | body |  | The part of the workflow the issue is in. Present when status is IN_PROGRESS, and when status is FAILED and the failing phase is known. |
| `statusReason` | [IssueStatusReason](shapes-1.md#issuestatusreason) | body |  | Why the issue failed. Present only when status is FAILED. |
| `statusMessage` | string | body | length 1..1024 | Customer-facing explanation of statusReason. Present only when status is FAILED. |
| `statusUpdatedAt` | timestamp | body |  | The timestamp when the status or phase last changed. |
| `createdAt` | timestamp | body |  | The timestamp when the issue was created. |
| `updatedAt` | timestamp | body |  | The timestamp when any field of the issue last changed. Advances on every mutation (including score-only updates that do not transition status), so it is greater than or equal to statusUpdatedAt. |
| `evidenceAvailability` | [IssueEvidenceAvailability](shapes-1.md#issueevidenceavailability) | body |  | Whether the issue has any attached evidence (formerly 'artifacts': tool output, remediation proposals, patches). NONE = no evidence; AVAILABLE = at least one evidence item exists. Computed at read time. |
| `patchDelivery` | [IssuePatchDelivery](shapes-1.md#issuepatchdelivery) | body |  | Customer delivery of the issue's patches, summarized from its PATCH artifacts at read time. Absent when no patch has a destination delivery. |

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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The environment that owns the issue. |
| `issueId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The issue the artifact is attached to. |
| `artifactId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the artifact to retrieve. |

Response (`GetCodeIssueArtifactOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `artifactId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the artifact. |
| `artifactType` | [IssueArtifactType](shapes-1.md#issueartifacttype) | body |  | Semantic category of the artifact. |
| `mediaType` | string | body | length 3..255 | MIME type the producer declared for its content. |
| `body` | [IssueArtifactBody](shapes-2.md#issueartifactbody) | body |  | The artifact body, projected against the shape defined for its artifactType. A type with a defined shape is returned as that structure, and anything else through `IssueArtifactBody.raw`. |
| `metadata` | document | body |  | Producer-defined structured metadata, when the producer supplied any. Returned only for an artifactType whose content has no defined shape, so that the artifact stays inspectable. For an artifactType with a defined shape, `body` carries the content and this member is omitted. |
| `producer` | [IssueArtifactProducerSummary](shapes-1.md#issueartifactproducersummary) | body |  | The agent that produced the artifact. |
| `createdAt` | timestamp | body |  | The timestamp when the artifact was created. |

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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | Environment that owns the scan. |
| `scanRunId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | Scan to retrieve. |

Response (`GetCodeScanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scan` | [CodeScanData](shapes-1.md#codescandata) | body |  | Complete customer-visible scan data. |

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
| `collectorId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Collector to retrieve. |

Response (`GetCollectorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collectorId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Collector. |
| `collectorArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The ARN of the Collector. |
| `type` | [CollectorType](shapes-1.md#collectortype) | body |  | The source collected by this Collector. |
| `status` | [CollectorStatus](shapes-1.md#collectorstatus) | body |  | The current lifecycle status. |
| `configRecorderArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:config:[a-z0-9-]+:[0-9]{12}:config(uration)?-recorder/[a-zA-Z0-9_/-]+$` | The ARN of the provisioned AWS Config Recorder. |
| `kubernetesClusterRoleArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | IAM role used to collect Kubernetes cluster metadata. |
| `createdAt` | timestamp | body |  | The timestamp when the Collector was created. |
| `updatedAt` | timestamp | body |  | The time of the last successful UpdateCollector call, returned at whole-second precision in the same date-time format as createdAt. |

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
| `accountId` | string | query `accountId` | yes | length 12..12; pattern `^[0-9]{12}$` | The AWS account that owns the Collector. |
| `collectorId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Collector. |
| `environmentArn` | string | query `environmentArn` | no | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The full ARN of the Environment requesting the Collector's data. The Environment must be in the caller's account. Continuum supplies this value as the continuum:EnvironmentArn condition key. |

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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the environment to retrieve. |

Response (`GetEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the environment. |
| `environmentArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The ARN of the environment. |
| `name` | string | body | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The customer-visible name of the environment. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | body |  | The current operational status of the environment. |
| `statusMessage` | string | body | length 1..1024 | Human-readable details about the current status. Present when the status requires additional context (e.g., failure reason). |
| `statusUpdatedAt` | timestamp | body |  | The timestamp when the status last transitioned. |
| `createdAt` | timestamp | body |  | The timestamp when the environment was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the environment's properties were last updated. |
| `configuration` | [EnvironmentConfigurationDetails](shapes-1.md#environmentconfigurationdetails) | body |  | Type-specific configuration and state, including code sources, operating policy, Collector details, and the latest scan. |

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
| `integrationId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the integration to retrieve. |

Response (`GetIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the integration. |
| `integrationArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:integrations/[a-z0-9]+$` | The ARN of the integration. |
| `name` | string | body | length 1..255 | The name of the integration. |
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | body |  | The immutable provider type for the integration. |
| `providerDetails` | [ProviderDetails](shapes-1.md#providerdetails) | body |  | Provider-specific details for the integration. |
| `createdAt` | timestamp | body |  | The timestamp when the integration was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the integration was last updated. |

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
| `arn` | string | query `arn` | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:[a-z-]+/[a-z0-9]+(/[a-z-]+/[a-z0-9]+)*$` | The ARN of a resource in the caller's account. |

Response (`GetResourcePolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:[a-z-]+/[a-z0-9]+(/[a-z-]+/[a-z0-9]+)*$` |  |
| `policy` | string | body | length 0..131072; sensitive |  |
| `revisionId` | string | body | length 1..64 |  |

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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Environment whose associations to list. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of associated Collectors to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token returned by a prior request. |

Response (`ListAssociatedCollectorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `associatedCollectors` | list<[AssociatedCollector](shapes-1.md#associatedcollector)> | body | length 0..100 | The Collectors associated with this Environment, ordered by collectorId ascending. Empty when the Environment has no associations, and also when every association on the page predates Continuum persisting the ARN — the page is still advanced by `nextToken` in that case. |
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
| `collectorId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Collector whose associations to list. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of Environment associations to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token returned by a prior request. |

Response (`ListAssociatedEnvironmentsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `associatedEnvironments` | list<[AssociatedEnvironment](shapes-1.md#associatedenvironment)> | body | length 0..100 | Summaries of the Environments associated with this Collector, ordered by environmentArn lexicographically ascending. Each summary has the same fields as a ListEnvironments item but uses an independent model shape. Empty when the Collector has no associations. |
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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The environment whose findings to list. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls. |

Response (`ListCodeFindingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[FindingSummary](shapes-1.md#findingsummary)> | body |  | The findings in the environment, ordered by findingId descending. |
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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The environment that owns the issue. |
| `issueId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The issue whose artifacts to list. |
| `artifactType` | [IssueArtifactType](shapes-1.md#issueartifacttype) | query `artifactType` | no |  | Optional filter for a semantic artifact category. Omit to list all artifacts attached to the issue. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls. |

Response (`ListCodeIssueArtifactsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[IssueArtifactItem](shapes-1.md#issueartifactitem)> | body |  | The artifacts attached to the issue, ordered by artifactId descending. |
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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The environment whose issues to list. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls. |

Response (`ListCodeIssuesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[IssueSummary](shapes-1.md#issuesummary)> | body |  | The issues in the environment, ordered by issueId descending. |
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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | Environment whose scans to list. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of scans to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token returned by a prior request. |

Response (`ListCodeScansOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scans` | list<[CodeScanSummary](shapes-1.md#codescansummary)> | body |  | Customer-visible scans ordered by scanRunId descending. |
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
| `items` | list<[CollectorSummary](shapes-1.md#collectorsummary)> | body | length 0..1 | The Collectors owned by the authenticated caller's account. At most one result is currently returned, so no result ordering applies. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListEnvironments`

- Lists all environments in your account in descending environmentId order. This complete-inventory operation intentionally has no response filters; see the input documentation for the API standards justification.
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
| `items` | list<[EnvironmentListEntry](shapes-1.md#environmentlistentry)> | body |  | Common metadata for the environments in the account, ordered by environmentId descending. |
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
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls. |

Response (`ListIntegrationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[IntegrationSummary](shapes-1.md#integrationsummary)> | body |  | The integrations in the account, ordered by integrationId descending. |
| `nextToken` | string | body | length 1..2048 | A pagination token to retrieve the next page of results. Absent when there are no more results. |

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
| `arn` | string | body | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:[a-z-]+/[a-z0-9]+(/[a-z-]+/[a-z0-9]+)*$` | The ARN of a resource in the caller's account. |
| `policy` | string | body | no | length 1..131072; sensitive | Omit or supply an empty Statement array to clear resource-policy grants and store the canonical empty-statement policy. Cross-account access is denied; same-account access remains subject to identity policies. Use an explicit Deny statement to deny same-account principals too. |
| `expectedRevisionId` | string | body | no | length 1..64 | Optional optimistic-concurrency token for the currently observed policy. |

Response (`PutResourcePolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:[a-z-]+/[a-z0-9]+(/[a-z-]+/[a-z0-9]+)*$` |  |
| `policy` | string | body | length 0..131072; sensitive |  |
| `revisionId` | string | body | length 1..64 |  |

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
| `providerType` | [IntegrationAuthorizationProviderType](shapes-1.md#integrationauthorizationprovidertype) | body | yes |  | The provider to authorize. Only GITHUB is supported. |
| `name` | string | body | no | length 1..255 | The name the integration will be created with. When specified, the request fails with ConflictException if an integration with this name already exists in the account, before the caller leaves for the provider. The name is only checked: it is not reserved, stored, or authorized. CreateIntegration requires its own name, checks it again, and may use a different one. |

Response (`StartIntegrationAuthorizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `state` | string | body | length 1..1024; sensitive | An opaque value to send as the OAuth `state` parameter. Pass the value the provider returns in its callback to CreateIntegration as `authorization.state`. |
| `codeChallenge` | string | body | length 43..128; pattern `^[A-Za-z0-9_-]+$` | The PKCE code challenge to send as the OAuth `code_challenge` parameter. |
| `codeChallengeMethod` | [OAuthCodeChallengeMethod](shapes-1.md#oauthcodechallengemethod) | body |  | The PKCE challenge method to send as the OAuth `code_challenge_method` parameter. |
| `expiresAt` | timestamp | body |  | The time after which CreateIntegration no longer accepts this authorization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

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
| `collectorId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Collector to update. |
| `name` | string | body | no | length 1..255 | The new customer-visible name. |
| `kubernetesClusterRole` | [KubernetesClusterRoleUpdate](shapes-1.md#kubernetesclusterroleupdate) | body | no |  | Atomic update to the IAM role configuration used to collect Kubernetes cluster metadata. The set variant requires a complete configuration; the authenticated caller must be allowed to pass its exact roleArn to Continuum. The remove variant clears both the role and external ID. |

Response (`UpdateCollectorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collectorId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the updated Collector. |
| `collectorArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The ARN of the updated Collector. |
| `type` | [CollectorType](shapes-1.md#collectortype) | body |  | The source collected by this Collector. |
| `status` | [CollectorStatus](shapes-1.md#collectorstatus) | body |  | The current lifecycle status. |
| `configRecorderArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:config:[a-z0-9-]+:[0-9]{12}:config(uration)?-recorder/[a-zA-Z0-9_/-]+$` | The ARN of the provisioned AWS Config Recorder. |
| `kubernetesClusterRoleArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | IAM role used to collect Kubernetes cluster metadata. |
| `createdAt` | timestamp | body |  | The timestamp when the Collector was created. |
| `updatedAt` | timestamp | body |  | The time of the last successful UpdateCollector call, returned at whole-second precision in the same date-time format as createdAt. |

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
| `environmentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the environment to update. |
| `name` | string | body | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The new customer-visible name. |
| `configuration` | [UpdateEnvironmentConfiguration](shapes-1.md#updateenvironmentconfiguration) | body | no |  | Type-specific configuration changes. Omission preserves the configuration. |

Response (`UpdateEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the updated environment. |
| `environmentArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The ARN of the updated environment. |
| `name` | string | body | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The current customer-visible name of the environment. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | body |  | The current operational status of the environment. |
| `statusMessage` | string | body | length 1..1024 | Human-readable details about the current status. |
| `statusUpdatedAt` | timestamp | body |  | The timestamp when the status last transitioned. Uses the existing GetEnvironment/ListEnvironments ISO-8601 wire format for this field. |
| `createdAt` | timestamp | body |  | The timestamp when the environment was created. Uses the existing GetEnvironment/ListEnvironments ISO-8601 wire format for this field. |
| `configuration` | [EnvironmentConfigurationDetails](shapes-1.md#environmentconfigurationdetails) | body |  | Type-specific state, including Collector details and the latest scan. Read source and operating-policy settings through GetEnvironment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateIntegration`

- Rotates the credentials used by an Amazon S3 integration. Only S3 integrations can be updated; GitHub integrations cannot be modified. The integration's name, provider type, and bucket remain fixed. The caller must have iam:PassRole permission for the supplied role, including when only the external ID changes. Continuum verifies that the role can be assumed with the requested external ID and can access the existing bucket before saving both credentials atomically. Omitting externalId preserves its current value. Repeating both current credentials leaves updatedAt unchanged, but still requires authorization and access validation.
- HTTP: `PATCH /integrations/{integrationId}` (success 200)
- CLI: `aws continuum update-integration`
- boto3: `update_integration` (client `continuum`)
- IAM actions: `continuum:UpdateIntegration`, `iam:PassRole`
- Idempotent

Request (`UpdateIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `integrationId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the S3 integration to update. |
| `providerConfiguration` | [UpdateProviderConfiguration](shapes-1.md#updateproviderconfiguration) | body | yes |  | The provider-specific changes to apply. The member must match the integration's provider type, and only S3 integrations can be updated. |

Response (`UpdateIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | body | length 1..64; pattern `^[a-z0-9]+$` |  |
| `integrationArn` | string | body | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:integrations/[a-z0-9]+$` |  |
| `name` | string | body | length 1..255 |  |
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | body |  |  |
| `providerDetails` | [ProviderDetails](shapes-1.md#providerdetails) | body |  |  |
| `createdAt` | timestamp | body |  | When the integration was created. |
| `updatedAt` | timestamp | body |  | When the integration was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/continuum/service/2022-07-26/continuum-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_continuum.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/continuum/2022-07-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/continuum/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json
---

# AWS Continuum data types (continuum) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `continuum`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json#L17895-L17901 (shape `RemoveKubernetesClusterRole`, lines 17895-17901 of the model file, verbatim):

```json
    "com.amazonaws.continuum#RemoveKubernetesClusterRole": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The remove Kubernetes Cluster Role.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |

### AffectedPackage

- Kind: structure
- A software package implicated by a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..512 | The package name. |
| `version` | string | no | length 1..256 | The affected version. |
| `fixedInVersion` | string | no | length 1..256 | The earliest version that resolves the issue, when one is known. |
| `packageManager` | string | no | length 1..128 | The package Manager. |

### ArtifactHttpMethod

- Kind: enum
- HTTP method recorded on an exploit artifact. An enum rather than a pattern-constrained string: callers branch on the method, so the full set belongs in the generated SDKs. A producer value outside this set omits the exploit artifact rather than surfacing an unmodeled method.

| Value | Description |
|---|---|
| `GET` |  |
| `HEAD` |  |
| `POST` |  |
| `PUT` |  |
| `PATCH` |  |
| `DELETE` |  |
| `OPTIONS` |  |

### AssociatedCollector

- Kind: structure
- The associated Collector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectorId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the collector. |
| `collectorArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the collector. |

### AssociatedEnvironment

- Kind: structure
- The associated Environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `environmentArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the environment. |
| `name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The name of the resource. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | yes |  | The current status of the resource. |
| `createdAt` | timestamp | yes |  | The timestamp when the resource was created. |

### CodeConfigurationDetails

- Kind: structure
- The code Configuration Details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectorDetails` | [CollectorDetails](shapes-1.md#collectordetails) | no |  | Collector data access configuration returned for an environment. |
| `sourceConfiguration` | [EnvironmentSourceConfiguration](shapes-1.md#environmentsourceconfiguration) | no |  | GA source configuration for code and customer-authored context. |
| `environmentConfiguration` | [EnvironmentConfiguration](shapes-1.md#environmentconfiguration) | no |  | Environment-level operating policy. |
| `latestScan` | [CodeScanSummary](shapes-1.md#codescansummary) | no |  | The latest Scan. |

### CodeScanData

- Kind: structure
- The code Scan Data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanRunId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the scan Run. |
| `status` | [ScanStatus](shapes-1.md#scanstatus) | yes |  | The current status of the resource. |
| `origin` | [ScanOrigin](shapes-1.md#scanorigin) | yes |  | The origin. |
| `createdAt` | timestamp | yes |  | The timestamp when the resource was created. |
| `completedAt` | timestamp | no |  | The completed At. |
| `failureMessage` | string | no | length 1..1024 | The failure Message. |
| `failureStage` | [ScanFailureStage](shapes-1.md#scanfailurestage) | no |  | The failure Stage. |

### CodeScanSummary

- Kind: structure
- The code Scan Summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanRunId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the scan Run. |
| `status` | [ScanStatus](shapes-1.md#scanstatus) | yes |  | The current status of the resource. |
| `origin` | [ScanOrigin](shapes-1.md#scanorigin) | yes |  | The origin. |
| `createdAt` | timestamp | yes |  | The timestamp when the resource was created. |
| `completedAt` | timestamp | no |  | The completed At. |
| `failureMessage` | string | no | length 1..1024 | The failure Message. |
| `failureStage` | [ScanFailureStage](shapes-1.md#scanfailurestage) | no |  | The failure Stage. |

### CollectorDetails

- Kind: structure
- Collector data access configuration returned for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectorDataAccessRoleArn` | string | no | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the collector Data Access Role. |

### CollectorStatus

- Kind: enum
- The lifecycle status of a Collector.

| Value | Description |
|---|---|
| `ACTIVE` | The Collector is available for reads, updates, and associations. |
| `PENDING_DELETION` | Deletion has started. New Collectors for the same account and Region remain blocked until cleanup completes and the record is removed. |

### CollectorSummary

- Kind: structure
- The collector Summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectorId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the collector. |
| `collectorArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the collector. |
| `type` | [CollectorType](shapes-1.md#collectortype) | yes |  | The type. |
| `status` | [CollectorStatus](shapes-1.md#collectorstatus) | yes |  | The current status of the resource. |
| `createdAt` | timestamp | yes |  | The timestamp when the resource was created. |

### CollectorType

- Kind: enum
- The source collected by a Collector. Additional kinds can be added as they become supported; recorder provisioning remains a service detail.

| Value | Description |
|---|---|
| `AWS_COLLECTOR` | Collect AWS resource configuration. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. Check the state of the resource and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |

### CreateCodeConfiguration

- Kind: structure
- The create Code Configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceConfiguration` | [EnvironmentSourceConfiguration](shapes-1.md#environmentsourceconfiguration) | no |  | GA source configuration for code and customer-authored context. |
| `environmentConfiguration` | [EnvironmentConfiguration](shapes-1.md#environmentconfiguration) | no |  | Environment-level operating policy. |

### CreateEnvironmentConfiguration

- Kind: structure
- The create Environment Configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeConfiguration` | [CreateCodeConfiguration](shapes-1.md#createcodeconfiguration) | no |  | The code Configuration. |
| `pentestConfiguration` | [PentestConfigurationInput](shapes-2.md#pentestconfigurationinput) | no |  | Configuration for pentesting. An empty object is rejected. |

### DeliveryReason

- Kind: enum
- Cause of a PATCH delivery's current state. Stored on DeliveryState.reason and summarized on IssuePatchDelivery for failed and skipped deliveries. These are outcomes of one delivery lifecycle, not shared operation error enums. The two existing skip-code wire values are retained for compatibility.

| Value | Description |
|---|---|
| `ARTIFACT_READ_FAILED` |  |
| `ARTIFACT_SOURCE_MISMATCH` |  |
| `ARTIFACT_SOURCE_MISSING` |  |
| `BUILD_NOT_FOUND` |  |
| `BUILD_READ_FAILED` |  |
| `BUILD_RESULT_SCOPE_MISMATCH` |  |
| `DELIVERY_NOT_CONFIGURED` |  |
| `DELIVERY_SOURCE_KIND_CHANGED` |  |
| `DUPLICATE_LOGICAL_REPOSITORY` |  |
| `DUPLICATE_OR_INVALID_REPOSITORY` |  |
| `ENVIRONMENT_DELETED` |  |
| `ENVIRONMENT_NOT_ACTIVE` |  |
| `ENVIRONMENT_NOT_FOUND` |  |
| `ENVIRONMENT_READ_FAILED` |  |
| `S3_ACCESS_DENIED` |  |
| `S3_SOURCE_PREFIX_OVERLAP` |  |
| `SOURCE_INTEGRATION_UNRESOLVED` |  |
| `SOURCE_INTEGRATION_READ_FAILED` |  |
| `SOURCE_INTEGRATION_INVALID` |  |
| `SOURCE_INTEGRATION_CHANGED` |  |
| `EXPORT_CREDENTIALS_MISSING` |  |
| `EXPORT_CREDENTIAL_EXPIRY_INVALID` |  |
| `EXPORT_DESTINATION_INVALID` |  |
| `EXPORT_EXISTING_OBJECT_MISMATCH` |  |
| `EXPORT_PUT_FAILED` |  |
| `EXPORT_RECONCILIATION_READ_FAILED` |  |
| `EXPORT_ROLE_ASSUMPTION_FAILED` |  |
| `GITHUB_ACCESS_DENIED` |  |
| `GITHUB_BASE_NOT_FOUND` | The pinned Build commit or one of its trees is no longer readable. |
| `GITHUB_BRANCH_CONFLICT` | The deterministic delivery branch or its pull request names different content. |
| `GITHUB_NOT_FOUND` |  |
| `GITHUB_RATE_LIMITED` |  |
| `GITHUB_REPOSITORY_CHANGED` |  |
| `GITHUB_REPOSITORY_NOT_FOUND` |  |
| `GITHUB_REQUEST_FAILED` |  |
| `GITHUB_REQUEST_REJECTED` |  |
| `GITHUB_RESPONSE_INVALID` |  |
| `GREEN_ATTEMPT_NOT_SUCCESSFUL` | The GREEN attempt that staged the patch ended without PatchDelivered, or a later attempt superseded it. |
| `GREEN_COMPLETION_NOT_OBSERVED` | The staging GREEN attempt never completed within the delivery wait bound. |
| `PATCH_NOT_SELECTED` | The GREEN attempt completed with PATCH_STAGED and did not select this patch. |
| `INCOMPLETE_SOURCE_REFERENCE` |  |
| `INVALID_ARCHIVE_DIGEST` |  |
| `INVALID_ARTIFACT_SOURCE` |  |
| `INVALID_COMPLETED_MANIFEST` |  |
| `INVALID_EXPORT_RECEIPT` |  |
| `INVALID_GITHUB_PROVENANCE` |  |
| `INVALID_S3_DESTINATION` |  |
| `INVALID_SERVICE_RECEIPT` |  |
| `INVALID_SOURCE_INVENTORY` |  |
| `INVALID_SOURCE_MANIFEST` |  |
| `INVALID_SOURCE_REFERENCE` |  |
| `ISSUE_INTEGRITY_FAILURE` |  |
| `ISSUE_NOT_FOUND` |  |
| `MANIFEST_INVENTORY_MISMATCH` |  |
| `MANIFEST_PROVENANCE_CHANGED` |  |
| `MANIFEST_REPOSITORY_SET_MISMATCH` |  |
| `MANIFEST_SCOPE_OR_VERSION_MISMATCH` |  |
| `MISSING_BUILD_RESULT` |  |
| `MISSING_COMPLETED_MANIFEST` |  |
| `MISSING_RESULT_DIGEST` |  |
| `MISSING_SOURCE_MANIFEST` |  |
| `MISSING_SOURCE_TARGET` |  |
| `PATCH_NOT_APPLICABLE` | A hunk does not match the exact pinned file bytes it was generated against. |
| `PATCH_STORAGE_IDENTITY_MISSING` |  |
| `PATCH_UNSUPPORTED` | Rename, mode change, binary content, workflow file, unsafe path, or a symlink or submodule at a patched path. |
| `PUBLICATION_OUTCOME_UNKNOWN_AFTER_RETRY_LIMIT` |  |
| `PUBLISHER_DEADLINE_EXCEEDED` |  |
| `RESULT_COMPLETED_MANIFEST_MISMATCH` |  |
| `RESULT_SOURCE_BINDING_MISMATCH` |  |
| `SERVICE_COPY_DIGEST_MISMATCH` |  |
| `SERVICE_OBJECT_READ_FAILED` |  |
| `SERVICE_OBJECT_TOO_LARGE` |  |
| `SERVICE_RECEIPT_OUTSIDE_ISSUE` |  |
| `SOURCE_OBJECT_DIGEST_MISMATCH` |  |
| `SOURCE_REFERENCE_OUTSIDE_BUILD` |  |
| `SOURCE_TARGET_BUILD_MISMATCH` |  |
| `UNKNOWN_REPOSITORY` |  |
| `UNKNOWN_SOURCE_PROVIDER` |  |
| `UNSUPPORTED_ENVIRONMENT_SCHEMA` |  |
| `github_destination_not_enabled` |  |
| `patch_creation_policy_disabled` |  |
| `GITHUB_ACCESS_LOST` | Continuum's GitHub App installation no longer has access to the repository. |
| `GITHUB_INSTALLATION_NOT_FOUND` | Miyu reported that the GitHub App installation no longer exists. |
| `GITLAB_ACCESS_DENIED` |  |
| `GITLAB_BASE_NOT_FOUND` |  |
| `GITLAB_BRANCH_CONFLICT` |  |
| `GITLAB_BRANCH_PROTECTED` | A protected-branch rule of the project covers the delivery branch, whose pipelines would get protected CI/CD variables and runners. |
| `GITLAB_NOT_FOUND` |  |
| `GITLAB_PROJECT_CHANGED` |  |
| `GITLAB_PROJECT_NOT_FOUND` |  |
| `GITLAB_RATE_LIMITED` |  |
| `GITLAB_REQUEST_FAILED` |  |
| `GITLAB_REQUEST_REJECTED` |  |
| `GITLAB_RESPONSE_INVALID` |  |
| `INVALID_GITLAB_PROVENANCE` |  |
| `gitlab_destination_not_enabled` |  |
| `GITHUB_BRANCH_CREATION_REFUSED` | GitHub refused to create the branch used to deliver the patch. |

### DeliveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `SKIPPED` |  |
| `ABANDONED` | Retry budget exhausted after a retryable failure; no automatic retry remains. |

### DestinationTarget

- Kind: union
- The destination Target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Target](shapes-1.md#s3target) | no |  | The s3. |
| `github` | [GitHubTarget](shapes-1.md#githubtarget) | no |  | The github. |
| `gitlab` | [GitLabTarget](shapes-2.md#gitlabtarget) | no |  | The GitLab project the patch is delivered to, including the merge request once it is opened. |

### EnvironmentConfiguration

- Kind: structure
- Environment-level operating policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `network` | [EnvironmentNetworkConfiguration](shapes-1.md#environmentnetworkconfiguration) | no |  | Network policy for agent execution. |
| `scanFrequency` | string | no | length 3..64; pattern `^P([0-9]+Y([0-9]+M)?([0-9]+D)?(T([0-9]+H([0-9]+M)?([0-9]+S)?\|[0-9]+M([0-9]+S)?\|[0-9]+S))?\|[0-9]+M([0-9]+D)?(T([0-9]+H([0-9]+M)?([0-9]+S)?\|[0-9]+M([0-9]+S)?\|[0-9]+S))?\|[0-9]+D(T([0-9]+H([0-9]+M)?([0-9]+S)?\|[0-9]+M([0-9]+S)?\|[0-9]+S))?\|T([0-9]+H([0-9]+M)?([0-9]+S)?\|[0-9]+M([0-9]+S)?\|[0-9]+S))$` | The scan Frequency. |
| `patchCreationPolicy` | [PatchCreationPolicy](shapes-1.md#patchcreationpolicy) | no |  | The patch Creation Policy. |
| `focusMode` | [FocusMode](shapes-2.md#focusmode) | no |  | Which findings Continuum pursues, by the severity reported when the finding is created. Defaults to COMPREHENSIVE. |
| `issueBudget` | [IssueBudget](shapes-2.md#issuebudget) | no |  | Caps the new issues each scan may start. Absent, or maxIssuesPerScan 0, means no cap. A change takes effect at the next scan. |

### EnvironmentConfigurationDetails

- Kind: structure
- The environment Configuration Details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeConfiguration` | [CodeConfigurationDetails](shapes-1.md#codeconfigurationdetails) | no |  | The code Configuration. |
| `pentestConfiguration` | [PentestConfigurationDetails](shapes-2.md#pentestconfigurationdetails) | no |  | The environment's pentest configuration. Omitted when the environment has no pentest configuration. |

### EnvironmentListEntry

- Kind: structure
- The environment List Entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `environmentArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the environment. |
| `name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The name of the resource. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | yes |  | The current status of the resource. |
| `createdAt` | timestamp | yes |  | The timestamp when the resource was created. |

### EnvironmentNetworkConfiguration

- Kind: structure
- Network policy for agent execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedDomains` | list<string> | no | length 1..50 | The allowed Domains. |

### EnvironmentRepositorySource

- Kind: structure
- One repository selected from a previously-created integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes | length 1..64; pattern `^[a-z0-9-]+$` | Integration that provides the selected repository. |
| `repository` | string | yes | length 1..1024; pattern `^[a-zA-Z0-9_\-\.]+(/[a-zA-Z0-9_\-\.]+)+$` | The repository. |
| `defaultBranch` | string | no | length 1..255 | The default Branch. |

### EnvironmentS3IntegrationSource

- Kind: structure
- An S3 source for one environment, backed by a previously-created S3 integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes | length 1..64; pattern `^[a-z0-9-]+$` | Identifier of an S3 integration in the caller's account. The integration supplies the bucket, the read role, and the external ID Continuum uses to read the prefixes. |
| `codePrefix` | string | no | length 1..1024; pattern `^.*/$` | The code Prefix. |
| `contextPrefix` | string | no | length 1..1024; pattern `^.*/$` | The context Prefix. |

### EnvironmentSourceConfiguration

- Kind: structure
- GA source configuration for code and customer-authored context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Sources` | list<[EnvironmentS3IntegrationSource](shapes-1.md#environments3integrationsource)> | no | length 1..1 | The s3 Sources. |
| `repositorySources` | list<[EnvironmentRepositorySource](shapes-1.md#environmentrepositorysource)> | no | length 1..100 | The repository Sources. |

### EnvironmentStatus

- Kind: enum
- The operational status of an environment.

| Value | Description |
|---|---|
| `ACTIVE` | The environment is fully operational and Continuum is actively scanning. |

### ExploitEffect

- Kind: enum
- The effect validation observed from an exploit payload.

| Value | Description |
|---|---|
| `DATA_LEAKED` |  |
| `ERROR_REVEALED` |  |
| `BEHAVIOR_CHANGED` |  |
| `NO_EFFECT` |  |

### ExploitabilityVerdict

- Kind: enum
- Whether validation confirmed the vulnerability is exploitable.

| Value | Description |
|---|---|
| `EXPLOITABLE` |  |
| `NOT_EXPLOITABLE` |  |
| `UNCERTAIN` |  |

### FindingBlockingReason

- Kind: enum
- Why a validator rejected a finding. NONE accompanies a true positive.

| Value | Description |
|---|---|
| `UNREACHABLE` | The code path is not reachable. |
| `PROTECTED` | A mitigating control is already in place. |
| `MISCLASSIFIED` | The vulnerability category is wrong. |
| `EXCLUDED` | In an excluded location (test code, dead code). |
| `NOT_FEASIBLE` | Exploitation is not feasible. |
| `RISK_MITIGATED` | Real, but compensating controls cap the risk. Accompanies BENIGN_TRUE_POSITIVE. |
| `NONE` | No blocking reason. |

### FindingComplianceCheck

- Kind: structure
- One compliance check behind a posture finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uid` | string | no | length 1..512 | The identifier of the uid. |
| `name` | string | no | length 1..512 | The name of the resource. |
| `description` | string | no | length 1..65536 | The description. |

### FindingDiscardReason

- Kind: enum
- Why a finding was not escalated into an issue. Present only when status is DISCARDED.

| Value | Description |
|---|---|
| `SCANNER_VALIDATED_FALSE_POSITIVE` | Continuum's validator determined at ingestion that the reported behavior is not actually present. |
| `SCANNER_NEEDS_REVIEW` | The validator could not reach a confident verdict at ingestion, so the finding was set aside rather than escalated. |
| `FALSE_POSITIVE_VALIDATED_AGAINST_CONTEXT` | After deeper analysis against the environment's context, Continuum concluded the finding is not a real, exploitable issue here. |
| `DUPLICATE_OF_OPEN_ISSUE` | The finding describes the same problem as an already-open issue and was folded into it. `duplicateOfIssueId` names that issue. |
| `DUPLICATE_OF_CLOSED_ISSUE` | The finding matches an issue that was already reviewed and closed. `duplicateOfIssueId` names that issue. |
| `COMPENSATING_CONTROL_PRESENT` | The weakness is real, but an existing control in the environment makes it non-actionable in practice. |
| `OUT_OF_SCOPE` | Real, but not in the assets Continuum is responsible for. |
| `INSUFFICIENT_EVIDENCE` | Continuum could not confidently judge the finding; a re-scan is recommended. |
| `PROCESSING_FAILED` | Continuum could not complete processing for this finding. |
| `SOURCE_REPO_NOT_FOUND` | The finding's file path does not belong to any repository in the environment's latest successful build, so Continuum cannot tie it to source code. Configure the repository as an environment source, then submit the finding again. |

### FindingEvidence

- Kind: structure
- A code citation supporting a validation verdict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `file` | string | no | length 1..4096 | The file. |
| `line` | integer | no |  | The line. |
| `snippet` | string | no | length 1..32768 | The snippet. |

### FindingLocation

- Kind: structure
- A code location a finding points at.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | string | no | length 1..4096 | The file Path. |
| `startLine` | integer | no |  | The start Line. |
| `endLine` | integer | no |  | The end Line. |

### FindingOcsfClass

- Kind: enum
- The OCSF Finding class a submitted document declared. Continuum validates against, and accepts, only these classes; a document declaring any other class_uid is rejected at CreateCodeFinding, so this is a closed set rather than a pass-through of OCSF's full class registry.

| Value | Description |
|---|---|
| `VULNERABILITY_FINDING` | OCSF class_uid 2002. |
| `APPLICATION_SECURITY_POSTURE_FINDING` | OCSF class_uid 2007. Findings of this class populate `posture`. |

### FindingPosture

- Kind: structure
- The compliance posture a finding reports, for the Application Security Posture Finding class. Absent for a vulnerability finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `application` | string | no | length 1..512 | The application. |
| `applicationUid` | string | no | length 1..512 | The identifier of the application Uid. |
| `applicationVersion` | string | no | length 1..512 | The application Version. |
| `control` | string | no | length 1..512 | The control. |
| `description` | string | no | length 1..65536 | The description. |
| `standards` | list<string> | no | length 0..256 | The standards. |
| `requirements` | list<string> | no | length 0..256 | The requirements. |
| `checks` | list<[FindingComplianceCheck](shapes-1.md#findingcompliancecheck)> | no | length 0..256 | The checks. |
| `status` | string | no | length 1..512 | The current status of the resource. |
| `statusId` | integer | no |  | The identifier of the status. |
| `remediation` | string | no | length 1..65536 | The remediation. |
| `remediationReferences` | list<string> | no | length 0..256 | The remediation References. |

### FindingResource

- Kind: structure
- A cloud or application resource a finding concerns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uid` | string | no | length 1..2048 | The identifier of the uid. |
| `name` | string | no | length 1..512 | The name of the resource. |
| `type` | string | no | length 1..512 | The type. |
| `region` | string | no | length 1..512 | The region. |

### FindingSeverityAdjustment

- Kind: enum
- A validator's severity conclusion. UNCHANGED means the producer's reported severity stands.

| Value | Description |
|---|---|
| `CRITICAL` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `INFORMATIONAL` |  |
| `UNCHANGED` |  |

### FindingSeverityId

- Kind: enum
- A finding's severity, on the canonical numeric scale OCSF defines (UNKNOWN=0, INFORMATIONAL=1, LOW=2, MEDIUM=3, HIGH=4, CRITICAL=5, FATAL=6, OTHER=99). Named rather than numeric so callers never map the scale themselves, and identical across producers.

| Value | Description |
|---|---|
| `UNKNOWN` |  |
| `INFORMATIONAL` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `CRITICAL` |  |
| `FATAL` |  |
| `OTHER` |  |

### FindingStatus

- Kind: enum
- The lifecycle status of a finding as it moves through Continuum's processing pipeline. CONFIRMED, DISCARDED, and NOT_PURSUED are terminal states. A CONFIRMED finding is associated with an issue, which owns the subsequent remediation lifecycle. The finding's own status doesn't change after that. Clients must tolerate status values added in the future.

| Value | Description |
|---|---|
| `SUBMITTED` | The finding has been submitted and is queued for processing. |
| `VALIDATING` | Continuum is actively checking exploitability. |
| `CONFIRMED` | The finding has been confirmed as real and actionable. |
| `DISCARDED` | The finding is not actionable (false positive, not applicable, or customer-discarded). |
| `NOT_PURSUED` | The environment's focus mode excluded the finding's reported severity when it was created, so Continuum did not pursue it: no issue is created and no exploitability validation, severity scoring or remediation runs. The finding remains readable with the severity its producer assigned. A later focus mode change does not revisit it. |

### FindingSummary

- Kind: structure
- A summary of a finding returned in list responses. Shares FindingLifecycleFields with the read operations so the list and get projections cannot drift. Carries a lean content subset — fetch the finding for its full contents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the finding. |
| `findingArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+/code-findings/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the finding. |
| `environmentId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the environment. |
| `source` | string | yes | length 1..256 | The source. |
| `sourceFindingId` | string | yes | length 1..1024 | The identifier of the source Finding. |
| `reportedAt` | timestamp | yes |  | The reported At. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | yes |  | The lifecycle status of a finding as it moves through Continuum's processing pipeline. CONFIRMED, DISCARDED, and NOT_PURSUED are terminal states. A CONFIRMED finding is associated with an issue, which owns the subsequent remediation lifecycle. The finding's own status doesn't change after that. |
| `statusUpdatedAt` | timestamp | yes |  | The status Updated At. |
| `createdAt` | timestamp | yes |  | The timestamp when the resource was created. |
| `scanRunId` | string | no | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the scan Run. |
| `statusMessage` | string | no | length 1..1024 | The status Message. |
| `discardReason` | [FindingDiscardReason](shapes-1.md#findingdiscardreason) | no |  | Why a finding was not escalated into an issue. Present only when status is DISCARDED. |
| `discardReasoning` | string | no | length 1..1024 | The discard Reasoning. |
| `duplicateOfIssueId` | string | no | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the duplicate Of Issue. |
| `createdIssueId` | string | no | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the created Issue. |
| `completedAt` | timestamp | no |  | The completed At. |
| `sourceRepository` | [CodeSourceRepository](shapes-2.md#codesourcerepository) | no |  | The historical repository or archive this item came from. Absent when source lineage is not yet pinned, or when older records cannot be resolved. Absence means unknown, not the currently configured repository. An issue carries its primary finding's source; all sourced members must have compatible repository provenance. |
| `type` | [FindingType](shapes-1.md#findingtype) | yes |  | What kind of finding this is, and who produced it. |
| `title` | string | yes | length 1..2048 | The title. |
| `severity` | [FindingSeverityId](shapes-1.md#findingseverityid) | yes |  | The severity. |
| `category` | string | no | length 1..512 | The category. |
| `filePath` | string | no | length 1..4096 | The file Path. |
| `notPursuedReason` | [NotPursuedReason](shapes-2.md#notpursuedreason) | no |  | May be present when status is NOT_PURSUED: why Continuum did not pursue it. Only findings submitted with CreateCodeFinding are listed when not pursued, so in practice FOCUS_MODE. |

### FindingType

- Kind: enum
- What kind of finding this is, and who produced it.

| Value | Description |
|---|---|
| `CONTINUUM_CODE_VULN` | Continuum's own scanner found a source-code vulnerability. |
| `CUSTOMER_CODE_VULN` | A customer or customer integration supplied the finding as an OCSF document (class_uid 2002 or 2007), normalized into Continuum's shape at ingestion. Continuum retains the verbatim document. |

### FindingValidation

- Kind: structure
- A validator's assessment of a finding. Present only when validation actually ran — absent for finding types that are ingested untested, rather than reporting a verdict Continuum did not reach.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `verdict` | [FindingVerdict](shapes-1.md#findingverdict) | yes |  | A validator's conclusion about whether a finding is real. |
| `blockingReason` | [FindingBlockingReason](shapes-1.md#findingblockingreason) | no |  | Why a validator rejected a finding. NONE accompanies a true positive. |
| `confidence` | double | no |  | The confidence. |
| `rationale` | string | no | length 1..65536 | The rationale. |
| `severityAdjustment` | [FindingSeverityAdjustment](shapes-1.md#findingseverityadjustment) | no |  | A validator's severity conclusion. UNCHANGED means the producer's reported severity stands. |
| `mitigatingControls` | list<string> | no | length 0..256 | The mitigating Controls. |
| `preconditions` | list<string> | no | length 0..256 | The preconditions. |
| `evidence` | list<[FindingEvidence](shapes-1.md#findingevidence)> | no | length 0..64 | The evidence. |

### FindingVerdict

- Kind: enum
- A validator's conclusion about whether a finding is real.

| Value | Description |
|---|---|
| `TRUE_POSITIVE` | Real and actionable. |
| `FALSE_POSITIVE` | Not real -- the reported behavior is not present. |
| `BENIGN_TRUE_POSITIVE` | Real, but compensating controls cap the risk. |
| `NEEDS_REVIEW` | The validator could not reach a confident verdict. |

### FindingVulnerability

- Kind: structure
- One vulnerability reported by a finding. A customer document may report several; each carries its own identity, locations and remediation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | no | length 1..2048 | The title. |
| `description` | string | no | length 1..65536 | The description. |
| `cweId` | string | no | length 1..64 | The identifier of the cwe. |
| `cweCaption` | string | no | length 1..512 | The cwe Caption. |
| `additionalCweIds` | list<string> | no | length 0..64 | The additional Cwe Ids. |
| `cveId` | string | no | length 1..64 | The identifier of the cve. |
| `cvssBaseScore` | double | no |  | The cvss Base Score. |
| `fixCoverage` | string | no | length 1..512 | The fix Coverage. |
| `fixCoverageId` | integer | no |  | The identifier of the fix Coverage. |
| `locations` | list<[FindingLocation](shapes-1.md#findinglocation)> | no | length 0..64 | The locations. |
| `remediation` | string | no | length 1..65536 | The remediation. |
| `remediationReferences` | list<string> | no | length 0..256 | The remediation References. |
| `code` | string | no | length 1..32768 | The code. |
| `details` | string | no | length 1..65536 | The details. |
| `affectedPackages` | list<[AffectedPackage](shapes-1.md#affectedpackage)> | no | length 0..256 | The affected Packages. |

### FlowVerdict

- Kind: structure
- Validation's verdict for one attack flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `flowId` | string | yes | length 1..256 | The identifier of the flow. |
| `verdict` | [FlowVerdictValue](shapes-1.md#flowverdictvalue) | yes |  | The verdict. |
| `confidence` | double | no |  | The confidence. |
| `evidence` | list<string> | no | length 1..50 | The evidence. |

### FlowVerdictValue

- Kind: enum
- Outcome recorded for one attack flow.

| Value | Description |
|---|---|
| `CONFIRMED` |  |
| `DENIED` |  |
| `INCONCLUSIVE` |  |

### GitHubAuthorizationConfiguration

- Kind: structure
- Write-only OAuth credentials used to authorize a GitHub.com integration. Not stored or returned after creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationCode` | string | yes | length 1..512; sensitive | OAuth authorization code returned by GitHub after the user authorizes the application. |
| `state` | string | yes | length 1..1024; sensitive | Opaque `state` echoed back by GitHub in its OAuth callback. Must match the state that StartIntegrationAuthorization returned to the same AWS account; the authorization request must have sent that call's codeChallenge. The state can be redeemed once. |
| `redirectUrl` | string | no | length 9..2083; pattern `^https://(.*)$`; sensitive | Optional redirect URL used to obtain the authorization code. Must match one of the redirect URLs registered on the GitHub App. If omitted, the App's default redirect URL is used. Not stored or returned. |

### GitHubConfiguration

- Kind: structure
- Configuration for a GitHub.com integration. Authorize it with either an OAuth authorization code or an organization owner's access token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorization` | [GitHubAuthorizationConfiguration](shapes-1.md#githubauthorizationconfiguration) | no |  | OAuth authorization used to establish the integration. Optional when `accessToken` is set. Set exactly one of `authorization` and `accessToken`. Not returned on read operations. |
| `organizationName` | string | no | length 1..39; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?$` | Optional name of the GitHub organization to associate with the integration. If omitted, the integration is associated with the authenticated user's personal account. |
| `accessToken` | string | no | length 1..4096; sensitive | A GitHub access token used to establish the integration in place of `authorization`. Set exactly one of `authorization` and `accessToken`. Requires `organizationName`. Write-only; not stored or returned after creation.<br>Use a fine-grained personal access token that an owner of the GitHub organization created, with read access to Organization Administration. The Continuum GitHub App must be installed on the organization. |

### GitHubDetails

- Kind: structure
- Details for a GitHub.com integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationName` | string | no | length 1..39; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?$` | The name of the GitHub organization associated with the integration. |

### GitHubTarget

- Kind: structure
- The git Hub Target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `owner` | string | yes | length 1..100 | The owner. |
| `repository` | string | yes | length 1..100 | The repository. |
| `pullRequestNumber` | long | no | range 1.. | The pull Request Number. |
| `headSha` | string | no | length 40..40; pattern `^[a-fA-F0-9]{40}$` | The head Sha. |

### GitLabConfiguration

- Kind: structure
- Configuration for a GitLab integration using a pasted access token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 9..2083; pattern `^https://\S+$` | HTTPS base URL of the GitLab instance (gitlab.com or self-managed). |
| `targetType` | [GitLabTargetType](shapes-1.md#gitlabtargettype) | yes |  | Whether the integration targets a group or a single project. |
| `targetPath` | string | yes | length 1..1024; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]*(/[A-Za-z0-9][A-Za-z0-9._\-]*)*$` | Group or project path the integration targets. |
| `accessToken` | string | yes | length 1..512; sensitive | GitLab access token. Write-only; not stored or returned after creation. |

### GitLabDetails

- Kind: structure
- Details for a GitLab integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 9..2083; pattern `^https://\S+$` | The HTTPS base URL of the GitLab instance. |
| `targetType` | [GitLabTargetType](shapes-1.md#gitlabtargettype) | yes |  | Whether the integration targets a group or a single project. |
| `targetPath` | string | yes | length 1..1024; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]*(/[A-Za-z0-9][A-Za-z0-9._\-]*)*$` | The group or project path the integration targets. |
| `tokenRotation` | [GitLabTokenRotation](shapes-1.md#gitlabtokenrotation) | yes |  | How the integration's access token is rotated. AUTOMATIC only when the pasted token had the self-rotate scope and rotation was opted in at installation time. |
| `expiresAt` | timestamp | no |  | The expiry of the stored access token, for non-rotating tokens only. A rotated token's original expiry is stale, so this is omitted when tokenRotation is AUTOMATIC. |

### GitLabTargetType

- Kind: enum
- Whether a GitLab integration targets an entire group or a single project.

| Value | Description |
|---|---|
| `GROUP` | The integration targets an entire GitLab group. |
| `PROJECT` | The integration targets a single GitLab project. |

### GitLabTokenRotation

- Kind: enum
- How a GitLab integration's access token is rotated.

| Value | Description |
|---|---|
| `AUTOMATIC` | Continuum rotates the token before it expires. |
| `NONE` | The token is not rotated and stops working at its expiry. |

### IntegrationAuthorizationProviderType

- Kind: enum
- Provider accepted by StartIntegrationAuthorization. The authorization code the provider returns is redeemed by CreateIntegration's matching arm.

| Value | Description |
|---|---|
| `GITHUB` | GitHub.com. The authorization code is exchanged by a GitHub CreateIntegration. |

### IntegrationSummary

- Kind: structure
- A summary of an integration returned in list responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes | length 1..64; pattern `^[a-z0-9-]+$` | The identifier of the integration. |
| `integrationArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:integrations/[a-z0-9-]+$` | The Amazon Resource Name (ARN) of the integration. |
| `name` | string | yes | length 1..255 | The name of the resource. |
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | yes |  | The immutable provider type for the integration. |
| `providerDetails` | [ProviderDetails](shapes-1.md#providerdetails) | yes |  | Provider-specific details for an integration. Only one member will be present. |
| `createdAt` | timestamp | yes |  | The timestamp when the resource was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the resource was last updated. |
| `kmsKeyId` | string | no | length 1..2048 | ARN of the customer managed KMS key, if the integration was created with one. |

### IntegrationType

- Kind: enum
- Provider type for a Continuum integration.

| Value | Description |
|---|---|
| `GITHUB` | A GitHub.com integration. |
| `GITLAB` | A GitLab integration. |
| `S3` | A customer-managed Amazon S3 integration. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred on the server. Try the request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |

### IssueArtifactItem

- Kind: structure
- A summary of an artifact returned in list responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `artifactId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the artifact. |
| `artifactType` | [IssueArtifactType](shapes-1.md#issueartifacttype) | yes |  | The artifact Type. |
| `mediaType` | string | yes | length 3..255 | The media Type. |
| `producer` | [IssueArtifactProducerSummary](shapes-1.md#issueartifactproducersummary) | yes |  | The producer. |
| `contentSizeBytes` | long | yes |  | The content Size Bytes. |
| `createdAt` | timestamp | yes |  | The timestamp when the resource was created. |

### IssueArtifactProducerSummary

- Kind: structure
- The issue Artifact Producer Summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agent` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_.-]{0,127}$` | The agent. |

### IssueArtifactType

- Kind: enum
- The category of an artifact attached to an issue, such as evidence, validation evidence, a remediation proposal, a decision, or a patch.

| Value | Description |
|---|---|
| `EVIDENCE` |  |
| `AGENT_COMMUNICATION` |  |
| `VALIDATION_EVIDENCE` |  |
| `REMEDIATION_PROPOSAL` |  |
| `DECISION` |  |
| `PATCH` |  |

### IssueEvidenceAvailability

- Kind: enum
- Whether this issue has any evidence (formerly 'artifacts') attached. NONE = no evidence; AVAILABLE = at least one evidence item exists -- call ListCodeIssueArtifacts to retrieve.

| Value | Description |
|---|---|
| `NONE` |  |
| `AVAILABLE` |  |

### IssuePatchDelivery

- Kind: structure
- The issue Patch Delivery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [IssuePatchDeliveryStatus](shapes-1.md#issuepatchdeliverystatus) | yes |  | The current status of the resource. |
| `patchCount` | integer | yes | range 0.. | The patch Count. |
| `succeededCount` | integer | yes | range 0.. | The succeeded Count. |
| `failedCount` | integer | yes | range 0.. | The failed Count. |
| `failureReasons` | list<[DeliveryReason](shapes-1.md#deliveryreason)> | no |  | The failure Reasons. |
| `skippedReasons` | list<[DeliveryReason](shapes-1.md#deliveryreason)> | no |  | Distinct modeled reasons of the skipped deliveries, in ascending order. Absent when no skipped delivery has a reason. |

### IssuePatchDeliveryStatus

- Kind: enum
- Overall customer delivery result of an issue's patches.

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `SKIPPED` |  |

### IssuePhase

- Kind: enum
- The part of Continuum's workflow an issue is in (IN_PROGRESS) or failed in (FAILED, when known).

| Value | Description |
|---|---|
| `VALIDATION` | Continuum is confirming the issue is real and exploitable. |
| `PRIORITIZATION` | Continuum is assigning the issue's severity. |
| `REMEDIATION` | Continuum is preparing a fix for the issue. |

### IssueSeverity

- Kind: enum
- Scanner-derived severity assigned to an issue.

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `CRITICAL` |  |

### IssueStatus

- Kind: enum
- The customer-facing lifecycle status of an issue. Coarse by design: `phase` says which part of Continuum's workflow an IN_PROGRESS (or FAILED) issue is in, and `statusReason` says why a FAILED issue failed. Distinct from FindingStatus. Continuum sets this value; callers can't set it.

| Value | Description |
|---|---|
| `CREATED` | Accepted; Continuum has not started working on the issue yet. |
| `IN_PROGRESS` | Continuum is working on the issue. `phase` names the current part of the workflow. |
| `COMPLETED` | Continuum finished its workflow for the issue. |
| `FAILED` | Continuum stopped working on the issue without finishing. `statusReason` and `statusMessage` explain why; `phase`, when present, names the part of the workflow that failed. |

### IssueStatusReason

- Kind: enum
- Why an issue is FAILED. Present only when `status` is FAILED.

| Value | Description |
|---|---|
| `INTERNAL_ERROR` | Continuum hit an internal error it could not recover from. |
| `REMEDIATION_FAILED` | Continuum could not produce a fix for the issue. |

### IssueSummary

- Kind: structure
- A summary of an issue returned in list responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceRepository` | [CodeSourceRepository](shapes-2.md#codesourcerepository) | no |  | The historical repository or archive this item came from. Absent when source lineage is not yet pinned, or when older records cannot be resolved. Absence means unknown, not the currently configured repository. An issue carries its primary finding's source; all sourced members must have compatible repository provenance. |
| `issueId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the issue. |
| `issueArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+/code-issues/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the issue. |
| `name` | string | yes | length 1..255 | The name of the resource. |
| `severity` | [IssueSeverity](shapes-1.md#issueseverity) | no |  | The severity. |
| `confidence` | integer | no | range 0..100 | The confidence. |
| `status` | [IssueStatus](shapes-1.md#issuestatus) | yes |  | The current status of the resource. |
| `phase` | [IssuePhase](shapes-1.md#issuephase) | no |  | The phase. |
| `statusReason` | [IssueStatusReason](shapes-1.md#issuestatusreason) | no |  | The status Reason. |
| `statusMessage` | string | no | length 1..1024 | The status Message. |
| `statusUpdatedAt` | timestamp | yes |  | The status Updated At. |
| `createdAt` | timestamp | yes |  | The timestamp when the resource was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the resource was last updated. |

### KubernetesClusterRoleConfiguration

- Kind: structure
- The kubernetes Cluster Role Configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the role. |
| `externalId` | string | no | length 2..1224; pattern `^[\w+=,.@:\/-]+$`; sensitive | The identifier of the external. |

### KubernetesClusterRoleUpdate

- Kind: union
- The kubernetes Cluster Role Update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `set` | [KubernetesClusterRoleConfiguration](shapes-1.md#kubernetesclusterroleconfiguration) | no |  | The set. |
| `remove` | [RemoveKubernetesClusterRole](shapes-1.md#removekubernetesclusterrole) | no |  | The remove. |

### OAuthCodeChallengeMethod

- Kind: enum
- PKCE code challenge method.

| Value | Description |
|---|---|
| `S256` | The challenge is BASE64URL(SHA256(code verifier)), without padding. |

### PatchBody

- Kind: structure
- Projected content for a PATCH artifact: the remediation patch for one repository, with the descriptors needed to verify and apply it and the state of its delivery to the customer's own bucket or repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `patch` | string | yes | length 1..5242880 | The patch. |
| `format` | [PatchFormat](shapes-1.md#patchformat) | no |  | The format. |
| `repositoryName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | The repository Name. |
| `patchSha256` | string | yes | length 64..64; pattern `^[0-9a-f]{64}$` | The patch Sha256. |
| `sizeBytes` | long | yes |  | The size Bytes. |
| `delivery` | [PatchDelivery](shapes-1.md#patchdelivery) | no |  | Delivery of a patch to a destination the customer owns: an object in the environment's source bucket or a pull request in the source repository. |

### PatchCreationPolicy

- Kind: enum
- Policy governing whether Continuum creates a patch for a proposed remediation.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### PatchDelivery

- Kind: structure
- Delivery of a patch to a destination the customer owns: an object in the environment's source bucket or a pull request in the source repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [DeliveryStatus](shapes-1.md#deliverystatus) | yes |  | The current status of the resource. |
| `target` | [DestinationTarget](shapes-1.md#destinationtarget) | no |  | The target. |
| `updatedAt` | timestamp | yes |  | The timestamp when the resource was last updated. |
| `changeRequest` | [DeliveredChangeRequest](shapes-2.md#deliveredchangerequest) | no |  | The pull request (GitHub) or merge request (GitLab) this patch was delivered as, as Continuum last read it from the provider. Absent until Continuum first reads it, and for deliveries that are not a pull or merge request. |

### PatchFormat

- Kind: enum
- How a patch is encoded, which determines the command that applies it.

| Value | Description |
|---|---|
| `GIT_MAILBOX_PATCH` | A git mailbox patch, as produced by `git format-patch`. Applied with `git am`. |
| `GIT_BINARY_DIFF` | A git diff carrying binary deltas. Applied with `git apply`. |
| `GIT_DIFF` | A text git diff, as produced by `git diff`, with no mailbox header and no binary deltas. Applied with `git apply`. |

### ProviderConfiguration

- Kind: union
- Provider-specific configuration for a Continuum integration. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `github` | [GitHubConfiguration](shapes-1.md#githubconfiguration) | no |  | Configuration for a GitHub.com integration. Authorize it with either an OAuth authorization code or an organization owner's access token. |
| `gitlab` | [GitLabConfiguration](shapes-1.md#gitlabconfiguration) | no |  | Configuration for a GitLab integration using a pasted access token. |
| `s3` | [S3Configuration](shapes-1.md#s3configuration) | no |  | Configuration for a customer-managed S3 integration. |

### ProviderDetails

- Kind: union
- Provider-specific details for an integration. Only one member will be present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `github` | [GitHubDetails](shapes-1.md#githubdetails) | no |  | Details for a GitHub.com integration. |
| `gitlab` | [GitLabDetails](shapes-1.md#gitlabdetails) | no |  | Details for a GitLab integration. |
| `s3` | [S3Details](shapes-1.md#s3details) | no |  | Public details for a customer-managed S3 integration. The sensitive external ID is intentionally omitted. |

### ReasoningStep

- Kind: structure
- One step in the validation agent's reasoning chain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `step` | integer | yes |  | The step. |
| `claim` | string | yes | length 1..8192 | The claim. |
| `source` | string | yes | length 1..1024 | The source. |
| `confidence` | double | no |  | The confidence. |

### RemediationProposalBody

- Kind: structure
- Projected content for a REMEDIATION_PROPOSAL artifact: the patch the remediation agent produced, with the descriptors needed to apply and verify it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `patch` | string | yes | length 1..5242880 | The patch. |
| `format` | [PatchFormat](shapes-1.md#patchformat) | no |  | The format. |
| `filename` | string | no | length 1..1024 | The filename. |
| `patchSha256` | string | no | length 64..64; pattern `^[0-9a-f]{64}$` | The patch Sha256. |

### RemoveKubernetesClusterRole

- Kind: structure
- The remove Kubernetes Cluster Role.

(no members)

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource you requested doesn't exist. Check the identifier and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |

### S3Configuration

- Kind: structure
- Configuration for a customer-managed S3 integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^[a-z0-9][a-z0-9.\-]{1,61}[a-z0-9]$` | The bucket. |
| `roleArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the role. |
| `externalId` | string | yes | length 2..1224; pattern `^[\w+=,.@:\/-]+$`; sensitive | The identifier of the external. |

### S3Details

- Kind: structure
- Public details for a customer-managed S3 integration. The sensitive external ID is intentionally omitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^[a-z0-9][a-z0-9.\-]{1,61}[a-z0-9]$` | The bucket. |
| `roleArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the role. |

### S3Target

- Kind: structure
- The s3 Target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^[a-z0-9][a-z0-9.\-]{1,61}[a-z0-9]$` | The bucket. |
| `key` | string | yes | length 1..1024 | The key. |
| `version` | string | no | length 1..1024 | The version. |

### ScanFailureStage

- Kind: enum
- The phase a failed scan was in when it failed. Present only on a FAILED scan, and absent on one that failed before this field existed. Shares its vocabulary with the non-terminal ScanStatus values so a failure reads directly against the phase sequence, with no mapping.

| Value | Description |
|---|---|
| `SUBMITTED` | The scan's build was never accepted for execution. |
| `WAITING_FOR_BUILD` | Failed while the build was waiting for capacity. |
| `BUILDING` | The build itself failed, so no trustworthy source exists to analyze. |
| `WAITING_FOR_SCAN` | The build succeeded, but the scan's execution inputs could not be prepared from it. |
| `SCANNING` | Analysis of the built source failed. |

### ScanOrigin

- Kind: enum
- Identifies why a scan run was created.

| Value | Description |
|---|---|
| `MANUAL` | A customer explicitly requested the scan. |
| `SCHEDULED` | Continuum created the scan from a schedule or during environment bootstrap. |

### ScanStatus

- Kind: enum
- The phase of a scan. A scan always builds the selected source first and then analyzes the verified result, so the phases below span both halves of the work. These values are labels, not an ordered sequence for clients to compare. A scan does not necessarily observe every phase — phases are short-lived and a poll can miss one entirely.

| Value | Description |
|---|---|
| `SUBMITTED` | Continuum accepted the scan request. Its build has not started yet. |
| `WAITING_FOR_BUILD` | The scan's build is waiting for capacity to run. |
| `BUILDING` | The scan's build is running. |
| `WAITING_FOR_SCAN` | The build finished and the scan is waiting for capacity to analyze it. |
| `SCANNING` | Continuum is analyzing the built source. |
| `SUCCEEDED` | The scan completed successfully. |
| `FAILED` | The scan completed unsuccessfully. `failureStage` reports the phase it failed in. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |
| `quotaCode` | string | no |  | Code identifying the quota that would be exceeded. |
| `serviceCode` | string | no |  | Code identifying the service that owns the quota. |

### SignalAccessLevel

- Kind: enum
- The level of access exploitation requires.

| Value | Description |
|---|---|
| `NONE` | No authentication: an unauthenticated entry point. |
| `ANY_AUTHENTICATED` | Any ordinary organisational credential. |
| `PRIVILEGED` | A privileged credential. |

### SignalAccessPrecondition

- Kind: structure
- The assessed access-level precondition with the basis behind it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [SignalAccessLevel](shapes-1.md#signalaccesslevel) | no |  | The value. |
| `basis` | [SignalBasis](shapes-1.md#signalbasis) | no |  | The basis. |
| `reason` | string | no | length 1..8192 | The reason. |
| `missingInfo` | string | no | length 1..8192 | The missing Info. |

### SignalAttackerGains

- Kind: enum
- What an attacker gains from exploitation, strongest capability first.

| Value | Description |
|---|---|
| `EXECUTE` | Arbitrary code execution. |
| `MODIFY_PRIVILEGED` | Modification of data that governs privilege. |
| `MODIFY_DATA` | Modification of business data. |
| `MODIFY_COSMETIC` | Modification with no security consequence. |
| `READ` | Read access only. |
| `NEITHER` | Neither read nor modification. |

### SignalAttackerGainsDimension

- Kind: structure
- The assessed attacker-gains dimension with the basis behind it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [SignalAttackerGains](shapes-1.md#signalattackergains) | no |  | The value. |
| `basis` | [SignalBasis](shapes-1.md#signalbasis) | no |  | The basis. |
| `reason` | string | no | length 1..8192 | The reason. |
| `missingInfo` | string | no | length 1..8192 | The missing Info. |

### SignalBand

- Kind: enum
- A likelihood or impact band on prioritization's shared four-value scale.

| Value | Description |
|---|---|
| `VERY_LOW` |  |
| `LOW` |  |
| `MODERATE` |  |
| `HIGH` |  |

### SignalBasis

- Kind: enum
- Where an assessed value came from, strongest evidence first. A customer weighing an assessment reads this to tell a fact read out of their own code from the producer's inference. The first three values name a source that states the value directly. The last two do not: INFERRED means the producer reasoned its way to the value, and NO_EVIDENCE_DEFAULT means it had nothing to reason from and used a default.

| Value | Description |
|---|---|
| `CODE` | Read directly from the customer's source code. |
| `GRAPH` | Stated by a claim or node attribute in the environment's context graph. |
| `FINDING` | Stated explicitly by the originating finding. |
| `INFERRED` | Reasoned from indirect evidence, such as context clues, several sources read together, or known behavior of the framework involved. No single source states the value, but the producer had grounds for it. |
| `NO_EVIDENCE_DEFAULT` | No evidence either way, so the producer used a default value. The weakest basis: read the value as a default, not as something established about the customer's system, and check it first. |

### SignalBlastRadius

- Kind: enum
- How far the consequences of exploitation reach, widest first.

| Value | Description |
|---|---|
| `CROSS_TENANT` | Beyond this tenant. |
| `OTHER_USERS_IN_TENANT` | Other users within this tenant. |
| `OWN_SCOPE` | Only the attacker's own scope. |

### SignalBlastRadiusDimension

- Kind: structure
- The assessed blast-radius dimension with the basis behind it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [SignalBlastRadius](shapes-1.md#signalblastradius) | no |  | The value. |
| `basis` | [SignalBasis](shapes-1.md#signalbasis) | no |  | The basis. |
| `reason` | string | no | length 1..8192 | The reason. |
| `missingInfo` | string | no | length 1..8192 | The missing Info. |

### SignalComputation

- Kind: structure
- Deterministic values the producer computed from its assessment, as distinct from the assessment itself.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `likelihoodBand` | [SignalBand](shapes-1.md#signalband) | no |  | The likelihood Band. |
| `impactBand` | [SignalBand](shapes-1.md#signalband) | no |  | The impact Band. |
| `barriers` | integer | no |  | The barriers. |

### SignalConfidenceReasoning

- Kind: structure
- A producer's structured rationale for a signal's confidence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summary` | string | yes | length 1..8192 | The summary. |
| `factors` | list<string> | no | length 1..50 | The factors. |

### SignalDimension

- Kind: enum
- The scoring axis a signal speaks to.

| Value | Description |
|---|---|
| `EXPLOITABILITY` |  |
| `BLAST_RADIUS` |  |
| `NETWORK_EXPOSURE` |  |
| `PRECONDITION` |  |
| `CODE_CONTEXT` |  |
| `LIKELIHOOD_ASSESSMENT` |  |
| `IMPACT_ASSESSMENT` |  |

### SignalImpactDimensions

- Kind: structure
- The three impact dimensions an impact signal assessed. The computed impact band is derived from attackerGains and blastRadius, then shifted by targetValue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attackerGains` | [SignalAttackerGainsDimension](shapes-1.md#signalattackergainsdimension) | no |  | The assessed attacker-gains dimension with the basis behind it. |
| `blastRadius` | [SignalBlastRadiusDimension](shapes-1.md#signalblastradiusdimension) | no |  | The assessed blast-radius dimension with the basis behind it. |
| `targetValue` | [SignalTargetValueDimension](shapes-1.md#signaltargetvaluedimension) | no |  | The assessed target-value dimension with the basis behind it. |

### SignalPrecondition

- Kind: structure
- One assessed precondition with the basis behind it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | boolean | no |  | The value. |
| `basis` | [SignalBasis](shapes-1.md#signalbasis) | no |  | The basis. |
| `reason` | string | no | length 1..8192 | The reason. |
| `missingInfo` | string | no | length 1..8192 | The missing Info. |

### SignalPreconditions

- Kind: structure
- The four preconditions a likelihood signal assessed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reachableFromAttacker` | [SignalPrecondition](shapes-1.md#signalprecondition) | no |  | One assessed precondition with the basis behind it. |
| `configurationNeeded` | [SignalPrecondition](shapes-1.md#signalprecondition) | no |  | One assessed precondition with the basis behind it. |
| `accessLevel` | [SignalAccessPrecondition](shapes-1.md#signalaccessprecondition) | no |  | The assessed access-level precondition with the basis behind it. |
| `userInteractionRequired` | [SignalPrecondition](shapes-1.md#signalprecondition) | no |  | One assessed precondition with the basis behind it. |

### SignalStrength

- Kind: enum
- A signal's own rating, an input to scoring rather than a finding severity.

| Value | Description |
|---|---|
| `NONE` |  |
| `WEAK` |  |
| `MODERATE` |  |
| `STRONG` |  |

### SignalTargetValue

- Kind: enum
- How valuable the exploited target is.

| Value | Description |
|---|---|
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |

### SignalTargetValueDimension

- Kind: structure
- The assessed target-value dimension with the basis behind it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [SignalTargetValue](shapes-1.md#signaltargetvalue) | no |  | The value. |
| `basis` | [SignalBasis](shapes-1.md#signalbasis) | no |  | The basis. |
| `reason` | string | no | length 1..8192 | The reason. |
| `missingInfo` | string | no | length 1..8192 | The missing Info. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the throttling error. |

### UpdateCodeConfiguration

- Kind: structure
- The update Code Configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceConfiguration` | [EnvironmentSourceConfiguration](shapes-1.md#environmentsourceconfiguration) | no |  | GA source configuration for code and customer-authored context. |
| `environmentConfiguration` | [EnvironmentConfiguration](shapes-1.md#environmentconfiguration) | no |  | Environment-level operating policy. |

### UpdateEnvironmentConfiguration

- Kind: structure
- The update Environment Configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeConfiguration` | [UpdateCodeConfiguration](shapes-1.md#updatecodeconfiguration) | no |  | The code Configuration. |
| `pentestConfiguration` | [PentestConfigurationInput](shapes-2.md#pentestconfigurationinput) | no |  | Changes to the pentest configuration. Omission or null preserves it. An empty object, or an object whose members are all null, removes it. Each member that is set replaces the stored member; unset members keep their stored values. |

### UpdateProviderConfiguration

- Kind: union
- The update Provider Configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [UpdateS3Configuration](shapes-1.md#updates3configuration) | no |  | Replacement credentials for a customer-managed S3 integration. The bucket cannot be changed. |

### UpdateS3Configuration

- Kind: structure
- Replacement credentials for a customer-managed S3 integration. The bucket cannot be changed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the role. |
| `externalId` | string | no | length 2..1224; pattern `^[\w+=,.@:\/-]+$`; sensitive | The identifier of the external. |

### ValidationConfidenceTier

- Kind: enum
- How strong the evidence behind an exploitability verdict is, weakest first. Modeled as named tiers rather than the producer's 1-4 ordinal: the number alone carries no meaning outside Continuum's own table, and a customer branching on "was this actually run" needs the distinction by name. The declaration order is the ordering.

| Value | Description |
|---|---|
| `SOURCE_READ` | Concluded from reading source only; nothing was executed. |
| `STATIC_PROVEN` | Proven by static analysis. |
| `BUILD_PROVEN` | Proven against a build of the customer's code. |
| `RUNTIME_PROVEN` | Proven against a running target. The strongest tier. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)

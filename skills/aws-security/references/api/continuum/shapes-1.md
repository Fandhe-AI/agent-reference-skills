---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/continuum/service/2022-07-26/continuum-2022-07-26.json
---

# AWS Continuum data types (continuum) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `continuum`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/continuum/service/2022-07-26/continuum-2022-07-26.json#L8490-L8496 (shape `RemoveKubernetesClusterRole`, lines 8490-8496 of the model file, verbatim):

```json
    "com.amazonaws.continuum#RemoveKubernetesClusterRole": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "Empty marker selecting removal in KubernetesClusterRoleUpdate."
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The request is not authorized. Verify that your credentials and request signature are valid and that you have permission to perform this action.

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
| `packageManager` | string | no | length 1..128 | The ecosystem supplying the package. |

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
- One Collector associated with an Environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectorId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the associated Collector. |
| `collectorArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The ARN of the associated Collector. The account and Region encoded in this ARN identify cross-account and cross-Region associations. |

### AssociatedEnvironment

- Kind: structure
- A summary of one Environment associated with a Collector. This shape intentionally remains distinct from EnvironmentSummary so the two list operations can evolve independently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the associated Environment. |
| `environmentArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The ARN of the associated Environment. The account encoded in this ARN identifies cross-account associations; association mutations require its Region to match the Collector's Region. |
| `name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The customer-visible name of the associated Environment. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | yes |  | The current operational status of the associated Environment. |
| `createdAt` | timestamp | yes |  | The timestamp when the associated Environment was created. |

### CodeConfigurationDetails

- Kind: structure
- Code-specific environment properties. GetEnvironment returns the source and operating policy; UpdateEnvironment returns Collector details and the latest scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectorDetails` | [CollectorDetails](shapes-1.md#collectordetails) | no |  | Collector data access configuration. Omitted when no Collector data access role is configured. |
| `sourceConfiguration` | [EnvironmentSourceConfiguration](shapes-1.md#environmentsourceconfiguration) | no |  | Sources in the shape accepted by CreateEnvironment and UpdateEnvironment. |
| `environmentConfiguration` | [EnvironmentConfiguration](shapes-1.md#environmentconfiguration) | no |  | Operating policy in the shape accepted by CreateEnvironment and UpdateEnvironment. |
| `latestScan` | [CodeScanSummary](shapes-1.md#codescansummary) | no |  | The newest scan requested for this environment, if one exists. |

### CodeScanData

- Kind: structure
- Complete customer-visible data for one environment scan. Kept distinct from CodeScanSummary so GetCodeScan can grow independently of ListCodeScans without changing its response contract.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanRunId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique scan identifier. |
| `status` | [ScanStatus](shapes-1.md#scanstatus) | yes |  | Current customer-visible status. |
| `origin` | [ScanOrigin](shapes-1.md#scanorigin) | yes |  | Why the scan was created. Always present. |
| `createdAt` | timestamp | yes |  | Time at which Continuum accepted the scan request. |
| `completedAt` | timestamp | no |  | Time at which a terminal result was recorded. |
| `failureMessage` | string | no | length 1..1024 | Failure detail present for unsuccessful scans. |
| `failureStage` | [ScanFailureStage](shapes-1.md#scanfailurestage) | no |  | Phase this scan failed in. Present only when `status` is FAILED, and absent for a scan that failed before this field existed. |

### CodeScanSummary

- Kind: structure
- Customer-visible summary of one environment scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanRunId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique scan identifier. |
| `status` | [ScanStatus](shapes-1.md#scanstatus) | yes |  | Current customer-visible status. |
| `origin` | [ScanOrigin](shapes-1.md#scanorigin) | yes |  | Why the scan was created. Always present. |
| `createdAt` | timestamp | yes |  | Time at which Continuum accepted the scan request. |
| `completedAt` | timestamp | no |  | Time at which a terminal result was recorded. |
| `failureMessage` | string | no | length 1..1024 | Failure detail present for unsuccessful scans. |
| `failureStage` | [ScanFailureStage](shapes-1.md#scanfailurestage) | no |  | Phase this scan failed in. Present only when `status` is FAILED, and absent for a scan that failed before this field existed. |

### CollectorDetails

- Kind: structure
- Collector data access configuration returned for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectorDataAccessRoleArn` | string | no | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | IAM role that Continuum assumes to authorize its access to associated Collector inventory. Required for nonempty Collector inventory resolution, in the same account or across accounts. This is independent from any S3 source role. |

### CollectorStatus

- Kind: enum
- The lifecycle status of a Collector.

| Value | Description |
|---|---|
| `ACTIVE` | The Collector is available for reads, updates, and associations. |
| `PENDING_DELETION` | Deletion has started. New Collectors for the same account and Region remain blocked until cleanup completes and the record is removed. |

### CollectorSummary

- Kind: structure
- A summary of a Collector returned in list responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectorId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Collector. |
| `collectorArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+$` | The ARN of the Collector. |
| `type` | [CollectorType](shapes-1.md#collectortype) | yes |  | The source collected by this Collector. |
| `status` | [CollectorStatus](shapes-1.md#collectorstatus) | yes |  | The current lifecycle status. |
| `createdAt` | timestamp | yes |  | The timestamp when the Collector was created. |

### CollectorType

- Kind: enum
- The source collected by a Collector. Additional kinds can be added as they become supported; recorder provisioning remains a service detail.

| Value | Description |
|---|---|
| `AWS_COLLECTOR` | Collect AWS resource configuration. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be completed due to a conflict with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the conflict. |

### CreateCodeConfiguration

- Kind: structure
- Source and operating-policy settings for a new code environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceConfiguration` | [EnvironmentSourceConfiguration](shapes-1.md#environmentsourceconfiguration) | no |  | Source configuration for the environment. |
| `environmentConfiguration` | [EnvironmentConfiguration](shapes-1.md#environmentconfiguration) | no |  | Environment-level operating policy. |

### CreateEnvironmentConfiguration

- Kind: structure
- Type-specific configuration for a new environment. Omission creates a code environment with the default operating policy and no sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeConfiguration` | [CreateCodeConfiguration](shapes-1.md#createcodeconfiguration) | no |  | Configuration for a code-scanning environment. |

### DeliveryReason

- Kind: enum
- Cause of a PATCH delivery's current state; used only by DeliveryState.reason. These are outcomes of one delivery lifecycle, not shared operation error enums. The two existing skip-code wire values are retained for compatibility.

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
| `PATCH_UNSUPPORTED` | Rename, mode change, binary content, workflow file or unsafe path. |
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
- Identity only. Future providers may add union members without duplicating state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Target](shapes-1.md#s3target) | no |  | The S3 object the patch is delivered to. |
| `github` | [GitHubTarget](shapes-1.md#githubtarget) | no |  | The GitHub repository the patch is delivered to, including the pull request once it is opened. |

### EnvironmentConfiguration

- Kind: structure
- Environment-level operating policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `network` | [EnvironmentNetworkConfiguration](shapes-1.md#environmentnetworkconfiguration) | no |  | Network policy for agent execution. |
| `scanFrequency` | string | no | length 3..64; pattern `^P([0-9]+Y([0-9]+M)?([0-9]+D)?(T([0-9]+H([0-9]+M)?([0-9]+S)?\|[0-9]+M([0-9]+S)?\|[0-9]+S))?\|[0-9]+M([0-9]+D)?(T([0-9]+H([0-9]+M)?([0-9]+S)?\|[0-9]+M([0-9]+S)?\|[0-9]+S))?\|[0-9]+D(T([0-9]+H([0-9]+M)?([0-9]+S)?\|[0-9]+M([0-9]+S)?\|[0-9]+S))?\|T([0-9]+H([0-9]+M)?([0-9]+S)?\|[0-9]+M([0-9]+S)?\|[0-9]+S))$` | Recurring scan interval: P1D (1 day), P2D (2 days), or P7D (7 days). PT0H disables recurring scans. Defaults to P1D when creating an environment. |
| `patchCreationPolicy` | [PatchCreationPolicy](shapes-1.md#patchcreationpolicy) | no |  | Whether Continuum creates a patch for a proposed remediation. Defaults to DISABLED. |

### EnvironmentConfigurationDetails

- Kind: structure
- Type-specific configuration and state returned by GetEnvironment and UpdateEnvironment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeConfiguration` | [CodeConfigurationDetails](shapes-1.md#codeconfigurationdetails) | no |  | Configuration and scan state for a code-scanning environment. |

### EnvironmentListEntry

- Kind: structure
- Summary of an environment returned in list responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the environment. |
| `environmentArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+$` | The ARN of the environment. |
| `name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}$` | The customer-visible name of the environment. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | yes |  | The current operational status of the environment. |
| `createdAt` | timestamp | yes |  | The timestamp when the environment was created. Preserve the existing EnvironmentSummary.createdAt date-time wire format. |

### EnvironmentNetworkConfiguration

- Kind: structure
- Network policy for agent execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedDomains` | list<string> | no | length 1..50 | Domains that an environment's agent execution may contact. |

### EnvironmentRepositorySource

- Kind: structure
- One repository selected from a previously-created integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | Integration that provides the selected repository. |
| `repository` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_\-\.]+/[a-zA-Z0-9_\-\.]+$` | Repository selected from that integration in owner/repository form. |
| `defaultBranch` | string | no | length 1..255 | Branch used when a scan does not choose a more specific revision. |

### EnvironmentS3IntegrationSource

- Kind: structure
- An S3 source for one environment, backed by a previously-created S3 integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | Identifier of an S3 integration in the caller's account. The integration supplies the bucket, the read role, and the external ID Continuum uses to read the prefixes. |
| `codePrefix` | string | no | length 1..1024; pattern `^.*/$` | Prefix containing source code. Defaults to code/ when omitted. |
| `contextPrefix` | string | no | length 1..1024; pattern `^.*/$` | Prefix containing customer-authored context. Defaults to context/ when omitted. |

### EnvironmentSourceConfiguration

- Kind: structure
- GA source configuration for code and customer-authored context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Sources` | list<[EnvironmentS3IntegrationSource](shapes-1.md#environments3integrationsource)> | no | length 1..1 | S3 sources backed by previously-created S3 integrations. |
| `repositorySources` | list<[EnvironmentRepositorySource](shapes-1.md#environmentrepositorysource)> | no | length 1..100 | Explicit repository selections from previously-created integrations. |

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
| `uid` | string | no | length 1..512 |  |
| `name` | string | no | length 1..512 |  |
| `description` | string | no | length 1..65536 |  |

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
| `file` | string | no | length 1..4096 | The file the evidence was found in. |
| `line` | integer | no |  | The 1-indexed line, when known. |
| `snippet` | string | no | length 1..32768 | The cited excerpt. |

### FindingLocation

- Kind: structure
- A code location a finding points at.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | string | no | length 1..4096 | Repository-relative path. |
| `startLine` | integer | no |  | 1-indexed first line of the affected range. |
| `endLine` | integer | no |  | 1-indexed last line, when the producer reported a range. |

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
| `application` | string | no | length 1..512 | The application the posture was assessed against. |
| `applicationUid` | string | no | length 1..512 |  |
| `applicationVersion` | string | no | length 1..512 |  |
| `control` | string | no | length 1..512 | The control assessed, and the producer's description of it. |
| `description` | string | no | length 1..65536 |  |
| `standards` | list<string> | no | length 0..256 | Standards and requirements the control maps to. |
| `requirements` | list<string> | no | length 0..256 |  |
| `checks` | list<[FindingComplianceCheck](shapes-1.md#findingcompliancecheck)> | no | length 0..256 | The individual checks performed. |
| `status` | string | no | length 1..512 | The producer's compliance status, and the enum value behind it. |
| `statusId` | integer | no |  | The producer's numeric enum value for `status`. |
| `remediation` | string | no | length 1..65536 |  |
| `remediationReferences` | list<string> | no | length 0..256 |  |

### FindingResource

- Kind: structure
- A cloud or application resource a finding concerns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uid` | string | no | length 1..2048 |  |
| `name` | string | no | length 1..512 |  |
| `type` | string | no | length 1..512 |  |
| `region` | string | no | length 1..512 |  |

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
- The lifecycle status of a finding as it moves through Continuum's processing pipeline. CONFIRMED and DISCARDED are terminal states -- a CONFIRMED finding is promoted into a separate Issue (not yet implemented), which owns the subsequent remediation lifecycle; the finding's own status does not change after that.

| Value | Description |
|---|---|
| `SUBMITTED` | The finding has been submitted and is queued for processing. |
| `VALIDATING` | Continuum is actively checking exploitability. |
| `CONFIRMED` | The finding has been confirmed as real and actionable. |
| `DISCARDED` | The finding is not actionable (false positive, not applicable, or customer-discarded). |

### FindingSummary

- Kind: structure
- A summary of a finding returned in list responses. Shares FindingLifecycleFields with the read operations so the list and get projections cannot drift. Carries a lean content subset -- fetch the finding for its full contents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the finding. |
| `findingArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+/code-findings/[a-z0-9]+$` | The ARN of the finding. |
| `environmentId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The environment that owns the finding. |
| `source` | string | yes | length 1..256 | The system that produced the finding. |
| `sourceFindingId` | string | yes | length 1..1024 | The producer's own identifier for the finding. |
| `reportedAt` | timestamp | yes |  | When the producer reported the finding -- its own clock, which is not Continuum's ingestion time. `createdAt` is when Continuum accepted it; these are genuinely different instants and a reader usually wants this one. For CreateCodeFinding, this is the submitted OCSF document's own top-level `time`. For findings Continuum's scanner produces, it is the finding's own creation time. Continuum does not validate it for plausibility: a producer's value is echoed as given, so a `timestamp` here asserts the unit and format, not that the instant is genuine. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | yes |  | The current lifecycle status of the finding. |
| `statusUpdatedAt` | timestamp | yes |  | The timestamp when the status last transitioned. |
| `createdAt` | timestamp | yes |  | The timestamp when the finding was ingested. |
| `scanRunId` | string | no | length 1..64; pattern `^[a-z0-9]+$` | The scan that produced the finding, when it came from one. For a finding Continuum's scanner produced, this is the Continuum scan run (see GetCodeScan). For a finding submitted with CreateCodeFinding, it is the OCSF document's `metadata.correlation_uid`, when that value is a valid ScanRunId. Absent when the finding did not come from a scan. |
| `statusMessage` | string | no | length 1..1024 | Human-readable context about the current status. |
| `discardReason` | [FindingDiscardReason](shapes-1.md#findingdiscardreason) | no |  | Why the finding was not escalated. Present only when status is DISCARDED. |
| `discardReasoning` | string | no | length 1..1024 | Customer-facing explanation accompanying `discardReason`. |
| `duplicateOfIssueId` | string | no | length 1..64; pattern `^[a-z0-9]+$` | The existing issue this finding duplicates. Present only for the DUPLICATE_OF\_\* discard reasons. |
| `createdIssueId` | string | no | length 1..64; pattern `^[a-z0-9]+$` | The issue Continuum created from this finding. |
| `completedAt` | timestamp | no |  | When processing finished, whether by creating an issue or discarding. Absent while the finding is still in flight. |
| `type` | [FindingType](shapes-1.md#findingtype) | yes |  | What kind of finding this is. |
| `title` | string | yes | length 1..2048 | The producer's title for the finding. |
| `severity` | [FindingSeverityId](shapes-1.md#findingseverityid) | yes |  | The finding's severity. |
| `category` | string | no | length 1..512 | The producer's vulnerability category. |
| `filePath` | string | no | length 1..4096 | The file the finding is about, when it has a code location. |

### FindingType

- Kind: enum
- What kind of finding this is, and who produced it.

| Value | Description |
|---|---|
| `CONTINUUM_CODE_VULN` | Continuum's own scanner found a source-code vulnerability. |
| `CUSTOMER_CODE_VULN` | A customer or customer integration supplied the finding as an OCSF document (class_uid 2002 or 2007), normalized into Continuum's shape at ingestion. Continuum retains the verbatim document. |

### FindingValidation

- Kind: structure
- A validator's assessment of a finding. Present only when validation actually ran -- absent for finding types that are ingested untested, rather than reporting a verdict Continuum did not reach.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `verdict` | [FindingVerdict](shapes-1.md#findingverdict) | yes |  | The validator's conclusion. |
| `blockingReason` | [FindingBlockingReason](shapes-1.md#findingblockingreason) | no |  | Why the validator reached that verdict. |
| `confidence` | double | no |  | The validator's confidence, from 0.0 to 1.0 inclusive. Advisory: it does not drive Continuum's own routing decisions. The range is enforced server-side, not by a @range trait -- the smithy-rs server SDK does not support range constraints on double shapes (smithy-rs#2007). |
| `rationale` | string | no | length 1..65536 | The validator's reasoning. |
| `severityAdjustment` | [FindingSeverityAdjustment](shapes-1.md#findingseverityadjustment) | no |  | The validator's severity conclusion. |
| `mitigatingControls` | list<string> | no | length 0..256 | Controls the validator found that reduce exploitability. |
| `preconditions` | list<string> | no | length 0..256 | Conditions exploitation depends on, which bound the severity. |
| `evidence` | list<[FindingEvidence](shapes-1.md#findingevidence)> | no | length 0..64 | Code citations supporting the verdict. |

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
| `title` | string | no | length 1..2048 |  |
| `description` | string | no | length 1..65536 |  |
| `cweId` | string | no | length 1..64 | Primary CWE for this vulnerability, e.g. "CWE-89". |
| `cweCaption` | string | no | length 1..512 | The producer's human-readable caption for `cweId`. |
| `additionalCweIds` | list<string> | no | length 0..64 | Further CWEs the producer attributed to this same vulnerability. |
| `cveId` | string | no | length 1..64 |  |
| `cvssBaseScore` | double | no |  | The CVSS base score for `cveId`, when the producer supplies one, from 0.0 to 10.0. |
| `fixCoverage` | string | no | length 1..512 | The producer's description of how completely a fix is available. |
| `fixCoverageId` | integer | no |  | The producer's enum value behind `fixCoverage`. |
| `locations` | list<[FindingLocation](shapes-1.md#findinglocation)> | no | length 0..64 | Every location this vulnerability was reported at. |
| `remediation` | string | no | length 1..65536 |  |
| `remediationReferences` | list<string> | no | length 0..256 |  |
| `code` | string | no | length 1..32768 | The vulnerable fragment, when the producer supplied one. |
| `details` | string | no | length 1..65536 | The producer's extended analysis for this vulnerability. |
| `affectedPackages` | list<[AffectedPackage](shapes-1.md#affectedpackage)> | no | length 0..256 |  |

### FlowVerdict

- Kind: structure
- Validation's verdict for one attack flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `flowId` | string | yes | length 1..256 | Identifier of the attack flow assessed. |
| `verdict` | [FlowVerdictValue](shapes-1.md#flowverdictvalue) | yes |  | Outcome for this flow. |
| `confidence` | double | no |  | Confidence in this flow's verdict. Absent when out of range. |
| `evidence` | list<string> | no | length 1..50 | Citations supporting the verdict. |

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
| `authorizationCode` | string | yes | length 1..512; sensitive | The OAuth authorization code returned by GitHub after the user authorizes the application. |
| `state` | string | yes | length 1..1024; sensitive | The `state` returned by GitHub in the OAuth callback. It must be the state that StartIntegrationAuthorization returned to the same AWS account, and the authorization request must have sent that call's codeChallenge. The state can be redeemed once. A stage that enforces authorization sessions rejects a missing, expired, already used, or other-account state with ValidationException; restart the authorization with StartIntegrationAuthorization. |
| `redirectUrl` | string | no | length 9..2083; pattern `^https://` | The redirect URL used to obtain the authorization code. Must match one of the redirect URLs registered on the GitHub App. If omitted, the App's default redirect URL is used. Not stored or returned after creation. |

### GitHubConfiguration

- Kind: structure
- Configuration for a GitHub.com integration using the OAuth authorization code flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorization` | [GitHubAuthorizationConfiguration](shapes-1.md#githubauthorizationconfiguration) | yes |  | OAuth authorization used to establish the integration. Required on create; not returned on read operations. |
| `organizationName` | string | no | length 1..39; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?$` | The name of the GitHub organization to associate with the integration. If not specified, the integration is associated with the authenticated user's personal account. |

### GitHubDetails

- Kind: structure
- Details for a GitHub.com integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationName` | string | no | length 1..39; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?$` | The name of the GitHub organization associated with the integration. |

### GitHubTarget

- Kind: structure
- The GitHub repository a patch is delivered to, and the pull request that carries it once opened.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `owner` | string | yes | length 1..100 | The GitHub user or organization that owns the repository. |
| `repository` | string | yes | length 1..100 | The repository name. |
| `pullRequestNumber` | long | no | range 1.. | Repository-scoped pull request number assigned by GitHub. |
| `headSha` | string | no | length 40..40; pattern `^[a-fA-F0-9]{40}$` | The head commit SHA of the pull request. Absent until the pull request is opened. |

### GitLabConfiguration

- Kind: structure
- Configuration for a GitLab integration using a pasted access token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 9..2083; pattern `^https://\S+$` | The HTTPS base URL of the GitLab instance (gitlab.com or self-managed). |
| `targetType` | [GitLabTargetType](shapes-1.md#gitlabtargettype) | yes |  | Whether the integration targets a group or a single project. |
| `targetPath` | string | yes | length 1..1024; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]*(/[A-Za-z0-9][A-Za-z0-9._\-]*)*$` | The group or project path the integration targets. |
| `accessToken` | string | yes | length 1..512; sensitive | The GitLab access token (personal, group or project). Write-only; not stored or returned after creation. If the token carries the self-rotate scope, rotation is opted in and Continuum manages the token thereafter. |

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
- Whether the GitLab integration targets an entire group or a single project.

| Value | Description |
|---|---|
| `GROUP` |  |
| `PROJECT` |  |

### GitLabTokenRotation

- Kind: enum
- How a GitLab integration's access token is rotated.

| Value | Description |
|---|---|
| `AUTOMATIC` | Continuum rotates the token before it expires. |
| `NONE` | The token is not rotated and stops working at its expiry. |

### IntegrationAuthorizationProviderType

- Kind: enum
- A provider whose OAuth authorization can be started with StartIntegrationAuthorization.

| Value | Description |
|---|---|
| `GITHUB` | GitHub.com. The authorization code is exchanged by a GitHub CreateIntegration. |

### IntegrationSummary

- Kind: structure
- A summary of an integration returned in list responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the integration. |
| `integrationArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:integrations/[a-z0-9]+$` | The ARN of the integration. |
| `name` | string | yes | length 1..255 | The name of the integration. |
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | yes |  | The immutable provider type for the integration. |
| `providerDetails` | [ProviderDetails](shapes-1.md#providerdetails) | yes |  | Provider-specific details for the integration. |
| `createdAt` | timestamp | yes |  | The timestamp when the integration was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the integration was last updated. |

### IntegrationType

- Kind: enum
- The immutable provider type for an integration.

| Value | Description |
|---|---|
| `GITHUB` |  |
| `GITLAB` |  |
| `S3` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request couldn't be processed because of an internal server issue. Try again later. If the problem persists, contact AWS Support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |

### IssueArtifactItem

- Kind: structure
- A summary of an artifact returned in list responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `artifactId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the artifact. |
| `artifactType` | [IssueArtifactType](shapes-1.md#issueartifacttype) | yes |  | Semantic category of the artifact. |
| `mediaType` | string | yes | length 3..255 | MIME type of the artifact content. |
| `producer` | [IssueArtifactProducerSummary](shapes-1.md#issueartifactproducersummary) | yes |  | The agent that produced the artifact. |
| `contentSizeBytes` | long | yes |  | Size of the artifact content in bytes. The content itself is returned by GetCodeIssueArtifact. |
| `createdAt` | timestamp | yes |  | The timestamp when the artifact was created. |

### IssueArtifactProducerSummary

- Kind: structure
- The agent that produced an artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agent` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_.-]{0,127}$` | Stable producer name, such as ContinuumValidation. |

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
- Customer delivery of the patches Continuum produced for an issue, summarized across the issue's PATCH artifacts when the issue is read. Each artifact keeps its own `delivery.destination` with the full detail; this summary lets a caller see a failed delivery without listing artifacts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [IssuePatchDeliveryStatus](shapes-1.md#issuepatchdeliverystatus) | yes |  | The overall result, in priority order: FAILED when any patch's destination delivery failed or exhausted its retries; otherwise PENDING while any is still in progress; otherwise SUCCEEDED when at least one was delivered; otherwise SKIPPED. |
| `patchCount` | integer | yes | range 0.. | Number of the issue's patches that have a destination delivery. |
| `succeededCount` | integer | yes | range 0.. | Number of those patches delivered to their destination. |
| `failedCount` | integer | yes | range 0.. | Number of those patches whose delivery failed or exhausted its retries. |
| `failureReasons` | list<[DeliveryReason](shapes-1.md#deliveryreason)> | no |  | Distinct reasons of the failed deliveries, in ascending order. Present only when failedCount is greater than zero. |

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
| `issueId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the issue. |
| `issueArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+/code-issues/[a-z0-9]+$` | The ARN of the issue. |
| `name` | string | yes | length 1..255 | The name of the issue. |
| `severity` | [IssueSeverity](shapes-1.md#issueseverity) | no |  | Scanner-derived severity assigned to the issue. |
| `confidence` | integer | no | range 0..100 | The likelihood that this issue is a true positive, expressed as a percentage (0-100). |
| `status` | [IssueStatus](shapes-1.md#issuestatus) | yes |  | The current lifecycle status of the issue. |
| `phase` | [IssuePhase](shapes-1.md#issuephase) | no |  | The part of the workflow the issue is in. Present when status is IN_PROGRESS, and when status is FAILED and the failing phase is known. |
| `statusReason` | [IssueStatusReason](shapes-1.md#issuestatusreason) | no |  | Why the issue failed. Present only when status is FAILED. |
| `statusMessage` | string | no | length 1..1024 | Customer-facing explanation of statusReason. Present only when status is FAILED. |
| `statusUpdatedAt` | timestamp | yes |  | The timestamp when the status or phase last changed. |
| `createdAt` | timestamp | yes |  | The timestamp when the issue was created. |
| `updatedAt` | timestamp | no |  | The timestamp when any field of the issue last changed. Advances on every mutation (including score-only updates that do not transition status), so it is greater than or equal to statusUpdatedAt. |

### KubernetesClusterRoleConfiguration

- Kind: structure
- Complete configuration for the IAM role Continuum assumes to collect Kubernetes cluster metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | IAM role the authenticated caller passes to Continuum. |
| `externalId` | string | no | length 2..1224; pattern `^[\w+=,.@:\/-]+$`; sensitive | Optional external ID Continuum supplies when assuming roleArn. This must match the role trust policy when configured and does not replace the caller's iam:PassRole permission. |

### KubernetesClusterRoleUpdate

- Kind: union
- One complete mutation of the Collector's Kubernetes IAM role configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `set` | [KubernetesClusterRoleConfiguration](shapes-1.md#kubernetesclusterroleconfiguration) | no |  | Replace the complete role configuration. |
| `remove` | [RemoveKubernetesClusterRole](shapes-1.md#removekubernetesclusterrole) | no |  | Remove the configured role and external ID. |

### OAuthCodeChallengeMethod

- Kind: enum
- The PKCE code challenge method (RFC 7636).

| Value | Description |
|---|---|
| `S256` | The challenge is BASE64URL(SHA256(code verifier)), without padding. |

### PatchBody

- Kind: structure
- Projected content for a PATCH artifact: the remediation patch for one repository, with the descriptors needed to verify and apply it and the state of its delivery to the customer's own bucket or repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `patch` | string | yes | length 1..5242880 | The patch exactly as stored, unmodified. Control Plane accepted it only as a text unified diff, so `git apply` applies it. |
| `format` | [PatchFormat](shapes-1.md#patchformat) | no |  | The patch's wire format, read from the patch itself, which determines how to apply it. Absent when the patch starts with neither a git mailbox header nor a `diff --git` header. |
| `repositoryName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | The repository the patch applies to, as named in the source snapshot it was generated against. |
| `patchSha256` | string | yes | length 64..64; pattern `^[0-9a-f]{64}$` | SHA-256 of the patch's UTF-8 bytes in lowercase hex, computed by Control Plane when it stored the patch. Lets a caller confirm the patch it applies is byte-for-byte the one that was reviewed. Computed over the patch bytes, so it is verifiable against `patch` without trusting this value. |
| `sizeBytes` | long | yes |  | Size of the patch in UTF-8 bytes, the unit the digest is computed over. |
| `delivery` | [PatchDelivery](shapes-1.md#patchdelivery) | no |  | Delivery of the patch to the customer's bucket or repository. Absent when the artifact has no delivery destination. |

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
| `status` | [DeliveryStatus](shapes-1.md#deliverystatus) | yes |  | How far delivery to the destination has progressed. |
| `target` | [DestinationTarget](shapes-1.md#destinationtarget) | no |  | Where the patch was or will be delivered. Absent while the destination is still being resolved, or when delivery was skipped before a destination was known. |
| `updatedAt` | timestamp | yes |  | When the delivery status last changed. |

### PatchFormat

- Kind: enum
- How a patch is encoded, which determines the command that applies it.

| Value | Description |
|---|---|
| `GIT_MAILBOX_PATCH` | A git mailbox patch, as produced by `git format-patch`. Applied with `git am`. |
| `GIT_BINARY_DIFF` | A git diff carrying binary deltas. Applied with `git apply`. |
| `GIT_DIFF` | A text git diff, as produced by `git diff`, with no mailbox header and no binary deltas. Applied with `git apply`. |

### PrevalidationSignal

- Kind: structure
- One producer's conclusion about one subject on one scoring dimension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subjectRef` | string | no | length 1..1024 | What this signal is about, such as a finding or issue reference. |
| `dimension` | [SignalDimension](shapes-1.md#signaldimension) | no |  | The axis this signal speaks to. Absent when the producer reported a dimension with no mapping yet. |
| `signalStrength` | [SignalStrength](shapes-1.md#signalstrength) | no |  | The signal's own rating. This is an input to scoring and is NOT the finding's severity. |
| `conclusion` | string | no | length 1..8192 | The producer's conclusion. |
| `producerId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_.-]{0,127}$` | Stable name of the producer that emitted this signal. |
| `producerVersion` | string | no | length 1..1024 | Version of that producer. |
| `confidence` | double | no |  | The producer's confidence in this conclusion, on its native 0-1 scale. Absent when the stored value falls outside 0-1. |
| `confidenceReasoning` | [SignalConfidenceReasoning](shapes-1.md#signalconfidencereasoning) | no |  | Why the producer is or is not sure, kept structured rather than prose. |
| `computed` | [SignalComputation](shapes-1.md#signalcomputation) | no |  | The deterministic values the producer computed from its assessment. |
| `preconditions` | [SignalPreconditions](shapes-1.md#signalpreconditions) | no |  | The four exploit preconditions a likelihood signal assessed, each with the basis the producer had for it. |
| `impactDimensions` | [SignalImpactDimensions](shapes-1.md#signalimpactdimensions) | no |  | The three impact dimensions an impact signal assessed, each with the basis the producer had for it. These are what the computed impact band is derived from. |
| `exploitability` | [SignalExploitability](shapes-1.md#signalexploitability) | no |  | What validation established about exploitability, on an exploitability signal. This summarizes the verdict the signal was derived from; the proof itself is the VALIDATION_EVIDENCE artifact it cites. |

### ProviderConfiguration

- Kind: union
- Provider-specific configuration for creating an integration. Only one member may be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `github` | [GitHubConfiguration](shapes-1.md#githubconfiguration) | no |  | Configuration for a GitHub.com integration. |
| `gitlab` | [GitLabConfiguration](shapes-1.md#gitlabconfiguration) | no |  | Configuration for a GitLab integration. |
| `s3` | [S3Configuration](shapes-1.md#s3configuration) | no |  | Configuration for a customer-managed S3 integration. |

### ProviderDetails

- Kind: union
- Provider-specific details for an integration. Only one member will be present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `github` | [GitHubDetails](shapes-1.md#githubdetails) | no |  | Details for a GitHub.com integration. |
| `gitlab` | [GitLabDetails](shapes-1.md#gitlabdetails) | no |  | Details for a GitLab integration. |
| `s3` | [S3Details](shapes-1.md#s3details) | no |  | Public details for a customer-managed S3 integration. |

### ReasoningStep

- Kind: structure
- One step in the validation agent's reasoning chain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `step` | integer | yes |  | Position of this step in the chain. |
| `claim` | string | yes | length 1..8192 | The claim or conclusion reached at this step. |
| `source` | string | yes | length 1..1024 | Citation supporting the claim. |
| `confidence` | double | no |  | Confidence in this individual claim, on the producer's native 0-1 scale. |

### RemediationProposalBody

- Kind: structure
- Projected content for a REMEDIATION_PROPOSAL artifact: the patch the remediation agent produced, with the descriptors needed to apply and verify it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `patch` | string | yes | length 1..5242880 | The patch exactly as the remediation agent produced it, unmodified. |
| `format` | [PatchFormat](shapes-1.md#patchformat) | no |  | The patch's wire format, which determines how to apply it. Absent when the producer recorded a format with no mapping yet. |
| `filename` | string | no | length 1..1024 | Filename the producer suggests for the patch, when it named one. |
| `patchSha256` | string | no | length 64..64; pattern `^[0-9a-f]{64}$` | SHA-256 of the patch bytes in lowercase hex, as recorded by the producer. Lets a caller confirm the patch it applies is byte-for-byte the one that was reviewed. Computed over the patch bytes, so it is verifiable against `patch` without trusting this value. |

### RemoveKubernetesClusterRole

- Kind: structure
- Empty marker selecting removal in KubernetesClusterRoleUpdate.

(no members)

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found. Verify that the resource identifier is correct and that the resource exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the resource that was not found. |

### S3Configuration

- Kind: structure
- Configuration for a customer-managed S3 integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^[a-z0-9][a-z0-9.\-]{1,61}[a-z0-9]$` | Customer-managed source bucket name. |
| `roleArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | Role Continuum will assume to read from the source bucket. |
| `externalId` | string | yes | length 2..1224; pattern `^[\w+=,.@:\/-]+$`; sensitive | Caller-provided external ID required by the role trust policy. |

### S3Details

- Kind: structure
- Public details for a customer-managed S3 integration. The sensitive external ID is intentionally omitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^[a-z0-9][a-z0-9.\-]{1,61}[a-z0-9]$` |  |
| `roleArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` |  |

### S3Target

- Kind: structure
- The S3 object a patch is delivered to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^[a-z0-9][a-z0-9.\-]{1,61}[a-z0-9]$` |  |
| `key` | string | yes | length 1..1024 | The object key of the delivered patch. |
| `version` | string | no | length 1..1024 | The S3 version ID of the delivered object, when the bucket is versioned. |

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
- The request would exceed a service quota. Review your quota and request an increase if needed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the quota that was exceeded. |
| `quotaCode` | string | no |  | The quota code for the exceeded limit. |
| `serviceCode` | string | no |  | The service code for the exceeded limit. |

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
| `value` | [SignalAccessLevel](shapes-1.md#signalaccesslevel) | no |  | The level of access exploitation requires. Absent when the producer reported a level with no mapping yet. |
| `basis` | [SignalBasis](shapes-1.md#signalbasis) | no |  | Where the producer's determination came from. |
| `reason` | string | no | length 1..8192 | The producer's explanation. |
| `missingInfo` | string | no | length 1..8192 | What the producer could not determine, when anything was missing. |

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
| `value` | [SignalAttackerGains](shapes-1.md#signalattackergains) | no |  | The capability exploitation grants. Absent when the producer reported a value with no mapping yet. |
| `basis` | [SignalBasis](shapes-1.md#signalbasis) | no |  | Where the producer's determination came from. |
| `reason` | string | no | length 1..8192 | The producer's explanation. |
| `missingInfo` | string | no | length 1..8192 | What the producer could not determine, when anything was missing. |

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
| `value` | [SignalBlastRadius](shapes-1.md#signalblastradius) | no |  | How far the consequences reach. Absent when the producer reported a value with no mapping yet. |
| `basis` | [SignalBasis](shapes-1.md#signalbasis) | no |  | Where the producer's determination came from. |
| `reason` | string | no | length 1..8192 | The producer's explanation. |
| `missingInfo` | string | no | length 1..8192 | What the producer could not determine, when anything was missing. |

### SignalComputation

- Kind: structure
- Deterministic values the producer computed from its assessment, as distinct from the assessment itself.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `likelihoodBand` | [SignalBand](shapes-1.md#signalband) | no |  | Computed likelihood band, on a likelihood signal. |
| `impactBand` | [SignalBand](shapes-1.md#signalband) | no |  | Computed impact band, on an impact signal. |
| `barriers` | integer | no |  | How many of the four exploit preconditions act as barriers (0-4). |

### SignalConfidenceReasoning

- Kind: structure
- A producer's structured rationale for a signal's confidence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summary` | string | yes | length 1..8192 | One-line rationale. |
| `factors` | list<string> | no | length 1..50 | The individual factors behind it. |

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

### SignalExploitability

- Kind: structure
- What validation established about exploitability, as summarized onto the scoring signal derived from it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `verdict` | [ExploitabilityVerdict](shapes-1.md#exploitabilityverdict) | no |  | Validation's verdict. `UNCERTAIN` covers a run that was inconclusive — out of budget, an ambiguous failure, or no decisive layer reached — and is never a refutation. |
| `reachedCrownJewels` | boolean | no |  | Whether validation reached the high-value sink the attack path posited. A Boolean rather than an enum: the sink was either reached or it was not, and how far the walk got when it was not is already carried, with more precision, by `highestLayerReached`. An unknown is the absent member. |
| `highestLayerReached` | integer | no |  | The highest impact layer validation reached, 1-5, as a measure of how far the attack path was walked. |
| `confidenceTier` | [ValidationConfidenceTier](shapes-1.md#validationconfidencetier) | no |  | How strong the evidence behind the verdict is. |
| `scriptable` | boolean | no |  | Whether the proven exploit is automatable rather than one-off. A Boolean for the same reason as `SignalPrecondition.value`: validation records a bool, and an unknown is the absent member. |
| `sourceValidationArtifactId` | string | no | length 1..64; pattern `^[a-z0-9]+$` | The VALIDATION_EVIDENCE artifact on this same issue holding the proof this verdict summarizes. Fetch it with GetCodeIssueArtifact for the full reasoning chain and exploit artifact. |

### SignalImpactDimensions

- Kind: structure
- The three impact dimensions an impact signal assessed. The computed impact band is derived from attackerGains and blastRadius, then shifted by targetValue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attackerGains` | [SignalAttackerGainsDimension](shapes-1.md#signalattackergainsdimension) | no |  | What the attacker gains from exploitation. |
| `blastRadius` | [SignalBlastRadiusDimension](shapes-1.md#signalblastradiusdimension) | no |  | How far the consequences reach. |
| `targetValue` | [SignalTargetValueDimension](shapes-1.md#signaltargetvaluedimension) | no |  | How valuable the target is, which can shift the band off its base value. |

### SignalPrecondition

- Kind: structure
- One assessed precondition with the basis behind it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | boolean | no |  | The producer's determination. A Boolean rather than an enum, against the Common Terms preference for enums on extensibility grounds. The question each precondition answers is closed — is the code reachable, is configuration required, must a user other than the attacker interact — and the only third state, "not determined", is already expressed by omitting this member, which the projection does whenever the stored value is not a bool. An enum would give two ways to say the same thing, while `basis` and `missingInfo` already qualify how firm the answer is. |
| `basis` | [SignalBasis](shapes-1.md#signalbasis) | no |  | Where the producer's determination came from. |
| `reason` | string | no | length 1..8192 | The producer's explanation. |
| `missingInfo` | string | no | length 1..8192 | What the producer could not determine, when anything was missing. |

### SignalPreconditions

- Kind: structure
- The four preconditions a likelihood signal assessed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reachableFromAttacker` | [SignalPrecondition](shapes-1.md#signalprecondition) | no |  | Whether the vulnerable code path is reachable by an attacker. |
| `configurationNeeded` | [SignalPrecondition](shapes-1.md#signalprecondition) | no |  | Whether exploitation depends on a non-default configuration. |
| `accessLevel` | [SignalAccessPrecondition](shapes-1.md#signalaccessprecondition) | no |  | What level of access exploitation requires. |
| `userInteractionRequired` | [SignalPrecondition](shapes-1.md#signalprecondition) | no |  | Whether exploitation requires a user other than the attacker to take part, for example by opening a link or a file (CVSS User Interaction). |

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
| `value` | [SignalTargetValue](shapes-1.md#signaltargetvalue) | no |  | How valuable the target is. Absent when the producer reported a value with no mapping yet. |
| `basis` | [SignalBasis](shapes-1.md#signalbasis) | no |  | Where the producer's determination came from. |
| `reason` | string | no | length 1..8192 | The producer's explanation. |
| `missingInfo` | string | no | length 1..8192 | What the producer could not determine, when anything was missing. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the throttling error. |

### UpdateCodeConfiguration

- Kind: structure
- Mutable source and operating-policy settings for a code environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceConfiguration` | [EnvironmentSourceConfiguration](shapes-1.md#environmentsourceconfiguration) | no |  | Source changes. s3Sources replaces the environment's S3 source, and repositorySources replaces its repository selections. |
| `environmentConfiguration` | [EnvironmentConfiguration](shapes-1.md#environmentconfiguration) | no |  | Operating-policy changes. network replaces the environment's network policy; a network without allowedDomains allows no domains. Builds accepted before the change keep the domains they were accepted with. patchCreationPolicy replaces the patch creation policy. scanFrequency updates scan cadence. Omitted members preserve their stored values. |

### UpdateEnvironmentConfiguration

- Kind: structure
- Type-specific changes to an environment. Omitted members preserve stored values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeConfiguration` | [UpdateCodeConfiguration](shapes-1.md#updatecodeconfiguration) | no |  | Changes to a code-scanning environment. |

### UpdateProviderConfiguration

- Kind: union
- Provider-specific changes for updating an integration. Only S3 integrations can be updated, so S3 is the only member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [UpdateS3Configuration](shapes-1.md#updates3configuration) | no |  | Replacement credentials for a customer-managed S3 integration. |

### UpdateS3Configuration

- Kind: structure
- Replacement credentials for a customer-managed S3 integration. The bucket cannot be changed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes | length 1..1011; pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+$` | The role to use. Supply the current role when rotating only the external ID. The caller must be allowed to pass this exact role to Continuum. |
| `externalId` | string | no | length 2..1224; pattern `^[\w+=,.@:\/-]+$`; sensitive | The replacement external ID used when assuming the supplied role. If omitted, the existing external ID is preserved. This value is sensitive and is never included in the public integration response. |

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

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/continuum/service/2022-07-26/continuum-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

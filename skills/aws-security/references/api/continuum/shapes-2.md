---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json
---

# AWS Continuum data types (continuum) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `continuum`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json#L14190-L14203 (shape `PentestDocumentInfo`, lines 14190-14203 of the model file, verbatim):

```json
    "com.amazonaws.continuum#PentestDocumentInfo": {
      "type": "structure",
      "members": {
        "s3Location": {
          "target": "smithy.api#String",
          "traits": {
            "smithy.api#documentation": "<p>S3 storage location of the document.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Information about a document relevant to security testing.</p>"
      }
    },
```

## Options / Props

### CodeSourceRepository

- Kind: structure
- The historical code source selected for a finding or issue. This is provenance, not the environment's current configuration. The referenced integration may have been removed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes | length 1..64; pattern `^[a-z0-9-]+$` | The integration that supplied this repository when its source was pinned. |
| `provider` | [CodeSourceRepositoryProvider](shapes-2.md#codesourcerepositoryprovider) | yes |  | The provider that supplied this repository. |
| `repository` | string | yes | length 1..1024 | GitHub owner/repo, GitLab full project path, or S3 logical archive name. |
| `workspaceName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | The Build workspace directory used in workspace-qualified code paths. |
| `commitSha` | string | no | length 40..40; pattern `^[a-fA-F0-9]{40}$` | Optional pinned GitHub or GitLab commit captured from the verified manifest when the finding is pinned or released, then inherited by its issue. Absent for S3 and for older or backfilled records whose manifest has expired or did not record a commit. Read operations never fetch the manifest. The repository can be known even when this member is absent. |
| `branch` | string | no | length 1..255 | Optional pinned GitHub or GitLab branch captured with the finding's source. Absent for S3 and for older or backfilled records whose manifest has expired or did not record a branch. Read operations never fetch the manifest. |

### CodeSourceRepositoryProvider

- Kind: enum
- The provider that supplied the historical code source.

| Value | Description |
|---|---|
| `GITHUB` |  |
| `GITLAB` |  |
| `S3` |  |

### ConditionValue

- Kind: union
- The value of a condition. Specify exactly one member, matching the signal and operator: `packageIdentity` for PACKAGE_IDENTITY with MATCHES, `severity` for INSPECTOR_SEVERITY with AT_LEAST, EQUALS, or NOT_EQUALS, and `stringSet` for INSPECTOR_SEVERITY with IN. No signal takes `stringValue`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `packageIdentity` | [PackageIdentity](shapes-2.md#packageidentity) | no |  | The package to match, for the PACKAGE_IDENTITY signal. |
| `severity` | [InspectorSeverity](shapes-2.md#inspectorseverity) | no |  | An Amazon Inspector severity, for the INSPECTOR_SEVERITY signal. |
| `stringValue` | string | no | length 1..256 | A single string value. No signal accepts it, so a condition that sets `stringValue` returns `ValidationException`. For one severity, use `severity`. |
| `stringSet` | list<string> | no | length 1..20 | A set of up to 20 values, for the IN operator. |

### DecisionReason

- Kind: enum
- Why a decision was made.

| Value | Description |
|---|---|
| `NO_DENY_MATCH` | No baseline or deny rule match applied to the package: nothing matched, or policy exceptions suppressed every match. |
| `MALICIOUS_PACKAGE` | The service-managed malicious-package baseline matched the package and no policy exception suppressed it. |
| `POLICY_RULE_MATCHED` | A rule in one of your policies matched the package and no policy exception suppressed it. |

### DeletePentestFailure

- Kind: structure
- Information about a failed pentest deletion attempt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pentestId` | string | no |  | Identifier of the pentest that failed to delete. |
| `reason` | string | no |  | Reason for the deletion failure. |

### DeliveredChangeRequest

- Kind: structure
- The state of a delivered pull or merge request, as Continuum last read it from GitHub or GitLab. Continuum reads it again each time a scan of the environment is queued.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [DeliveredChangeRequestState](shapes-2.md#deliveredchangerequeststate) | yes |  | Whether the pull or merge request is still open, was merged, or was closed without being merged. |
| `mergedAt` | timestamp | no |  | When it was merged. Present only when `state` is MERGED and the provider reported the time. |
| `closedAt` | timestamp | no |  | When it was closed, merged or not. Absent while it is open. |
| `checkedAt` | timestamp | yes |  | When Continuum last read it from the provider. |

### DeliveredChangeRequestState

- Kind: enum
- The state of a delivered pull or merge request.

| Value | Description |
|---|---|
| `OPEN` | Open and waiting for review. |
| `MERGED` | Merged. |
| `CLOSED` | Closed without being merged. |

### DomainVerificationMethod

- Kind: enum
- The method used to verify ownership of a target domain.

| Value | Description |
|---|---|
| `DNS_TXT` |  |
| `HTTP_ROUTE` |  |
| `PRIVATE_VPC` |  |

### EnforcementMode

- Kind: enum
- The enforcement mode that applied to a decision.

| Value | Description |
|---|---|
| `NONE` | No match applied: nothing matched, or policy exceptions suppressed every match. |
| `AUDIT` | An audit-mode rule matched and no policy exception suppressed it. The match is recorded and the package is allowed. |
| `ENFORCE` | The malicious-package baseline or an enforced rule matched, and no policy exception suppressed it. The package is denied. |

### ExceptionStatus

- Kind: enum
- The lifecycle status of a policy exception, computed from expiresAt when the exception is read.

| Value | Description |
|---|---|
| `ACTIVE` | The exception hasn't expired. It applies to a decision only when the package, policy, and rules of the decision match the exception. |
| `EXPIRED` | The exception has expired and is no longer applied. |

### FocusMode

- Kind: enum
- Policy governing which findings Continuum pursues. This selects promotion scope, not finding visibility. In FOCUSED a finding that is not pursued is still created and still readable through GetCodeFinding and ListCodeFindings, reporting the severity its producer assigned, with status NOT_PURSUED. Continuum does not create an issue for it, so no exploitability validation, severity scoring or remediation runs. The policy is applied once, when a finding is created, using the environment's focus mode at that moment and the severity reported on the finding. It is never reapplied to existing findings: a finding not pursued under FOCUSED is not pursued later after a change to COMPREHENSIVE, and a finding waiting for a successful build follows the focus mode in force when it was created. A change affects only findings created after it.

| Value | Description |
|---|---|
| `COMPREHENSIVE` | Pursue every finding Continuum would otherwise pursue. |
| `FOCUSED` | Do not pursue findings whose reported severity is INFORMATIONAL, LOW or MEDIUM. Every other finding is pursued, including findings whose severity is UNKNOWN or OTHER. |

### GitLabTarget

- Kind: structure
- The GitLab project a patch is delivered to, and the merge request that carries it once opened.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectPath` | string | yes | length 1..1024; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]*(/[A-Za-z0-9][A-Za-z0-9._\-]*)*$` | The project's full path (for example `group/subgroup/project`) as the Build recorded it. |
| `mergeRequestNumber` | long | no | range 1.. | Project-scoped merge request number assigned by GitLab (the `!N` it shows; its API calls it the IID). |
| `mergeRequestUri` | string | no | length 1..8192; pattern `^https://[^\s]+$` | Canonical HTTPS URL returned by GitLab for the opened merge request. Absent until publication has returned a merge request. |
| `headSha` | string | no | length 40..40; pattern `^[a-fA-F0-9]{40}$` | The head commit SHA of the merge request. Absent until the merge request is opened. |

### InspectorSeverity

- Kind: enum
- An Amazon Inspector severity. UNTRIAGED is valid only with EQUALS and IN; it is rejected with AT_LEAST and NOT_EQUALS.

| Value | Description |
|---|---|
| `LOW` | Low severity. |
| `MEDIUM` | Medium severity. |
| `HIGH` | High severity. |
| `CRITICAL` | Critical severity. |
| `UNTRIAGED` | Amazon Inspector hasn't assigned a severity yet. |

### IssueArtifactBody

- Kind: union
- The projected body of an artifact. The active member is selected by the artifact's artifactType, and for a type that carries more than one payload kind by the stored content's own discriminator; `raw` carries content for types with no defined shape yet and for content that did not match its shape.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `validationEvidence` | [ValidationEvidenceBody](shapes-2.md#validationevidencebody) | no |  | Projected content for a VALIDATION_EVIDENCE artifact: the validation agent's durable proof of exploitability. |
| `prevalidationSignals` | [PrevalidationSignalsBody](shapes-2.md#prevalidationsignalsbody) | no |  | Projected content for an EVIDENCE artifact carrying prioritization's prevalidation signals. |
| `remediationProposal` | [RemediationProposalBody](shapes-1.md#remediationproposalbody) | no |  | Projected content for a REMEDIATION_PROPOSAL artifact: the patch the remediation agent produced, with the descriptors needed to apply and verify it. |
| `patch` | [PatchBody](shapes-1.md#patchbody) | no |  | Projected content for a PATCH artifact: the remediation patch for one repository, with the descriptors needed to verify and apply it and the state of its delivery to the customer's own bucket or repository. |
| `raw` | string | no | length 1..5242880 | The raw. |

### IssueBudget

- Kind: structure
- Per-scan cap on new issues. When a scan produces more pursued findings than the cap, Continuum starts issues for the highest-ranked findings (severity, then CVSS base score) after the scan completes, and records the rest as NOT_PURSUED with notPursuedReason ISSUE_BUDGET. Like scan-produced findings not pursued because of the focus mode, those findings are retained by the service but are not returned by GetCodeFinding or ListCodeFindings. The cap applies only to findings a scan produces, never to findings submitted with CreateCodeFinding. 0 removes the cap. The cap in force when a scan starts applies to that scan; a change takes effect at the next scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxIssuesPerScan` | integer | yes | range 0..1000 | Maximum new issues per scan, 1 to 1000. 0 removes the cap. |

### MandatoryBaselineEvidence

- Kind: structure
- Evidence that the service-managed malicious-package baseline matched the package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baselineArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-managed-policy/[a-z0-9]{1,64}$` | The ARN of the service-managed policy that matched. |
| `vulnerabilityIds` | list<string> | no | length 1..1024 | The vulnerability IDs that Amazon Inspector associated with the package at evaluation time, returned unchanged. The list doesn't say which ID caused the malicious verdict. Pass any of them to GetVulnerability. |

### NotPursuedReason

- Kind: enum
- Why Continuum did not pursue a finding. Present only on findings that are returned, so in practice on a finding submitted with CreateCodeFinding, with reason FOCUS_MODE. Clients must tolerate values added in the future.

| Value | Description |
|---|---|
| `FOCUS_MODE` | The finding's reported severity is below the environment's focus mode. |
| `ISSUE_BUDGET` | The scan that produced the finding reached its issue budget. Never applies to a finding submitted with CreateCodeFinding. A finding with this reason is not returned by GetCodeFinding or ListCodeFindings. |

### Operator

- Kind: enum
- How a condition compares a signal with its value.

| Value | Description |
|---|---|
| `MATCHES` | The package matches the package identity. |
| `AT_LEAST` | The severity is at least the value. |
| `EQUALS` | The signal equals the value. |
| `NOT_EQUALS` | The signal doesn't equal the value. |
| `IN` | The signal is one of the values in the set. |
| `PRESENT` | The signal is present. Takes no value. |

### PackageAction

- Kind: enum
- An action on a package.

| Value | Description |
|---|---|
| `ALLOW` | Allow the package. |
| `DENY` | Deny the package. |

### PackageDecisionSummary

- Kind: structure
- A package decision returned by ListPackageDecisions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `decisionId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the decision. |
| `evaluatedAt` | timestamp | yes |  | The time the package was evaluated. Policy exceptions are applied based on this time. |
| `completedAt` | timestamp | yes |  | The time the decision was recorded. |
| `canonicalPurl` | string | yes | length 7..4096; pattern `^pkg:[a-z][a-z0-9-\.]+/.*$` | The package URL (purl) that was evaluated, as accepted by the service. |
| `evaluatedAction` | [PackageAction](shapes-2.md#packageaction) | yes |  | The result of policy evaluation: DENY when the malicious-package baseline or a deny rule matched and no policy exception suppressed it, otherwise ALLOW. |
| `enforcementAction` | [PackageAction](shapes-2.md#packageaction) | yes |  | The action the caller was told to take. It differs from evaluatedAction only when enforcementMode is AUDIT. |
| `enforcementMode` | [EnforcementMode](shapes-2.md#enforcementmode) | yes |  | The strongest enforcement mode among matches that a policy exception didn't suppress: ENFORCE for the malicious-package baseline or an enforced rule, AUDIT for an audit-mode rule. NONE when there is no such match, including when policy exceptions suppressed every match. |
| `reason` | [DecisionReason](shapes-2.md#decisionreason) | yes |  | Why the decision was made. |

### PackageIdentity

- Kind: structure
- Identifies a package or a set of versions of a package. The ecosystem and name are required; the version members narrow the match when present. Omitting both version members matches every version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ecosystem` | string | yes | length 1..64; pattern `^[a-z][a-z0-9-]*$` | The package ecosystem, such as `npm` or `pypi`. |
| `name` | string | yes | length 1..512 | The package name, as used in its ecosystem. |
| `version` | string | no | length 1..256 | Exact version. Mutually exclusive with versionRange, validated server-side. |
| `versionRange` | string | no | length 1..256 | A version range as one or more comparisons separated by commas, such as `>=1.0, <2.0`. Each comparison is `=`, `>`, `>=`, `<`, or `<=` followed by a version in the ecosystem's own format. Ecosystem shorthands such as `^1.0` or `~=1.2` aren't accepted. Mutually exclusive with version. |

### Pentest

- Kind: structure
- Represents a penetration test configuration and execution details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pentestId` | string | yes |  | Unique identifier for the pentest. |
| `title` | string | yes |  | Title or name of the penetration test. |
| `createdAt` | timestamp | no |  | Timestamp when the pentest was created. |
| `updatedAt` | timestamp | no |  | Timestamp when the pentest was last updated. |
| `assets` | [PentestAssets](shapes-2.md#pentestassets) | yes |  | Collection of assets to be tested or used during the penetration test. |
| `excludeRiskTypes` | list<[PentestRiskType](shapes-2.md#pentestrisktype)> | no |  | A list of risk types excluded from the pentest execution. |
| `serviceRole` | string | no | pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::[0-9]{12}:role/(service-role/)?[a-zA-Z0-9+=,.@_/-]{1,64}$` | Service role ARN for accessing customer resources. |
| `logConfig` | [PentestCloudWatchLog](shapes-2.md#pentestcloudwatchlog) | no |  | CloudWatch log group and stream prefix where pentest execution logs are stored. |
| `vpcConfig` | [PentestVpcConfig](shapes-2.md#pentestvpcconfig) | no |  | VPC configuration that the security testing environment accesses. |
| `environmentId` | string | yes |  | ID of the Continuum Environment. |
| `networkTrafficConfig` | [PentestNetworkTrafficConfig](shapes-2.md#pentestnetworktrafficconfig) | no |  | Configuration for network traffic filtering. |
| `codeRemediationStrategy` | [PentestCodeRemediationStrategy](shapes-2.md#pentestcoderemediationstrategy) | no |  | Strategy for code remediation on findings. |
| `threatModelingStrategy` | [PentestThreatModelingStrategy](shapes-2.md#pentestthreatmodelingstrategy) | no |  | Strategy for threat modeling when the pentest runs. |
| `cleanUpStrategy` | [PentestCleanUpStrategy](shapes-2.md#pentestcleanupstrategy) | no |  | Strategy for cleaning up resources after pentest job completion. |
| `disableManagedSkills` | list<[PentestSkillType](shapes-2.md#pentestskilltype)> | no |  | List of managed skills to disable for this pentest. |
| `maxTaskHours` | double | no |  | Max billable hours for jobs created from this pentest. |

### PentestActor

- Kind: structure
- Represents an entity that interacts with the system during security testing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no |  | Unique identifier for the actor (case-insensitive). |
| `uris` | list<string> | no |  | List of URIs accessible with the actor's credentials. |
| `authentication` | [PentestAuthentication](shapes-2.md#pentestauthentication) | no |  | Authentication information used by the actor to access resources. |
| `description` | string | no |  | Additional description or details about the actor. |
| `enableEmailMfa` | boolean | no |  | Whether email-based MFA is enabled for this actor. |
| `mfaForwardingAddress` | string | no | sensitive | Server-generated email address that receives this actor's MFA codes, by forwarding or by direct sign-up on the target application. |

### PentestActorMessage

- Kind: structure
- An MFA message received for an actor on a delivery channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sender` | string | no | sensitive | Address the message was sent from: an email address, or an E.164 phone number for SMS. |
| `subject` | string | no | sensitive | Subject line of the message; present for email, absent for channels without a subject. |
| `body` | string | no | sensitive | Plain-text body of the message, containing the MFA code or verification link. |
| `receivedAt` | timestamp | no |  | Time the message was received. |

### PentestAssets

- Kind: structure
- Collection of assets to be tested or used during a penetration test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoints` | list<[PentestEndpoint](shapes-2.md#pentestendpoint)> | no |  | List of web application endpoints to test. |
| `actors` | list<[PentestActor](shapes-2.md#pentestactor)> | no |  | List of actors that interact with the system. |
| `documents` | list<[PentestDocumentInfo](shapes-2.md#pentestdocumentinfo)> | no |  | List of documents providing context for testing. |
| `sourceCode` | list<[PentestSourceCodeRepository](shapes-2.md#pentestsourcecoderepository)> | no |  | List of source code repositories for static analysis. |
| `integratedRepositories` | list<[PentestIntegratedRepository](shapes-2.md#pentestintegratedrepository)> | no |  | List of integrated code repositories. |
| `trustedCaCertificates` | list<[PentestTrustedCaCertificate](shapes-2.md#pentesttrustedcacertificate)> | no |  | Trust anchors for validating target endpoint TLS certificates, for endpoints served by a private/internal CA, an intermediate CA, or a self-signed certificate. |
| `clientCertificates` | list<[PentestClientCertificate](shapes-2.md#pentestclientcertificate)> | no | length ..10 | Client certificates for mTLS authentication to target hosts. |

### PentestAuthentication

- Kind: structure
- Authentication information used to access protected resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerType` | [PentestAuthenticationProviderType](shapes-2.md#pentestauthenticationprovidertype) | no |  | Provider type for the authentication credentials. |
| `value` | string | no | sensitive | Authentication credential value or reference. |

### PentestAuthenticationProviderType

- Kind: enum
- The source of the credentials that an actor uses to sign in to the target application.

| Value | Description |
|---|---|
| `SECRETS_MANAGER` |  |
| `AWS_LAMBDA` |  |
| `AWS_IAM_ROLE` |  |

### PentestAwsResources

- Kind: structure
- AWS resource configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcs` | list<[PentestVpc](shapes-2.md#pentestvpc)> | no | length 0..5 | VPC configurations. |
| `logGroups` | list<string> | no | length 0..10 | CloudWatch log group ARNs. |
| `s3Buckets` | list<string> | no | length 0..10 | S3 bucket ARNs. |
| `secretArns` | list<string> | no | length 0..100 | SecretsManager secret ARNs used to store tester credentials for pentests. |
| `lambdaFunctionArns` | list<string> | no | length 0..100 | Lambda function ARNs used to retrieve tester credentials for pentests. |
| `iamRoles` | list<string> | no | length 0..5 | IAM role ARNs. The caller must have `iam:PassRole` permission for every role supplied. |

### PentestCaCertificateSource

- Kind: union
- Source of a trusted CA certificate. Exactly one member must be set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inlinePem` | string | no | length 1..16384; sensitive | PEM-encoded X.509 certificate supplied inline. |
| `s3Location` | string | no |  | S3 location URI string of a customer-staged certificate. |

### PentestCategory

- Kind: structure
- Represents a category classification for tasks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | Name of the category. |
| `isPrimary` | boolean | no |  | Whether this is the primary category for the task. |

### PentestCleanUpStrategy

- Kind: enum
- The strategy for handling the resources that a pentest job creates in the target application during testing.

| Value | Description |
|---|---|
| `BEST_EFFORT_DELETE` |  |
| `RETAIN_ALL` |  |

### PentestClientCertificate

- Kind: structure
- Client certificate for mTLS authentication to target hosts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]*$` | Customer-chosen name for this client certificate, used in error messages. |
| `secretArn` | string | yes |  | Secrets Manager ARN containing the certificate and private key. |
| `origins` | list<string> | yes | length 1..10 | Origins (scheme + host + optional port) this certificate applies to. Paths are rejected. Matched to assets.endpoints by hostname. One cert per hostname. |

### PentestCloudWatchLog

- Kind: structure
- Reference to logs stored in CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroup` | string | no |  | Name of the CloudWatch log group. |
| `logStream` | string | no |  | Name of the CloudWatch log stream. |

### PentestCodeRemediationJobStatus

- Kind: enum
- Status of a code remediation job for one repository.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `NO_CHANGE_REQUIRED` |  |
| `UNKNOWN` |  |

### PentestCodeRemediationStrategy

- Kind: enum
- Whether the service generates code fixes for the findings of a pentest.

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `DISABLED` |  |

### PentestCodeRemediationTask

- Kind: structure
- Code remediation task for a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [PentestCodeRemediationTaskStatus](shapes-2.md#pentestcoderemediationtaskstatus) | yes |  | Code remediation task status. |
| `statusReason` | string | no |  | Reason of the code remediation task status. |
| `taskDetails` | list<[PentestCodeRemediationTaskDetails](shapes-2.md#pentestcoderemediationtaskdetails)> | no |  | Code remediation task details. |

### PentestCodeRemediationTaskDetails

- Kind: structure
- Code remediation details for a single repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repoName` | string | no |  | The name of an associated repository where the remediation was applied. |
| `codeDiffLink` | string | no | sensitive | The link to the code diff for the remediation. |
| `pullRequestLink` | string | no |  | The link to the pull request created for the remediation. |
| `status` | [PentestCodeRemediationJobStatus](shapes-2.md#pentestcoderemediationjobstatus) | no |  | Status of the code remediation job for this repository. |
| `statusCode` | string | no |  | Code that classifies the code remediation job status. |
| `statusReason` | string | no |  | Reason for the code remediation job status. |

### PentestCodeRemediationTaskStatus

- Kind: enum
- The status of a code remediation task.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### PentestConfidenceLevel

- Kind: enum
- The confidence level of a pentest finding.

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `UNCONFIRMED` |  |
| `FALSE_POSITIVE` |  |

### PentestConfigurationDetails

- Kind: structure
- Pentest settings stored for an environment. Returned only when the environment has a pentest configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsResources` | [PentestAwsResources](shapes-2.md#pentestawsresources) | no |  | AWS resource configurations. |
| `targetDomainIds` | list<string> | no | length 0..20 | List of target domain IDs that can be used in pentests. |
| `updatedAt` | timestamp | no |  | The timestamp when the pentest configuration was last updated. |

### PentestConfigurationInput

- Kind: structure
- Pentest settings for an environment. Every member is optional. On `UpdateEnvironment`, an empty object removes the environment's pentest configuration, and each member that is set replaces the stored member while unset members keep their stored values. On `CreateEnvironment`, an empty object is rejected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsResources` | [PentestAwsResources](shapes-2.md#pentestawsresources) | no |  | AWS resource configurations. |
| `targetDomainIds` | list<string> | no | length 0..20 | List of target domain IDs that can be used in pentests. Each ID names a target domain in the caller's account, with the ARN `arn:{partition}:continuum:{region}:{account}:pentest-target-domain/{targetDomainId}`. |

### PentestContextType

- Kind: enum
- The category of an execution context entry of a pentest job.

| Value | Description |
|---|---|
| `ERROR` |  |
| `CLIENT_ERROR` |  |
| `WARNING` |  |
| `INFO` |  |

### PentestCustomHeader

- Kind: structure
- Custom headers to be set for network requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | Name of header to set value for. |
| `value` | string | no | sensitive | Value to set for header. |

### PentestDiscoveredEndpoint

- Kind: structure
- Represents a discovered endpoint during pentest execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes |  | The URI of the discovered endpoint. |
| `pentestJobId` | string | yes |  | Identifier of the pentest job that discovered this endpoint. |
| `taskId` | string | yes |  | Identifier of the task that discovered this endpoint. |
| `environmentId` | string | yes |  | ID of the Continuum Environment. |
| `evidence` | string | no | sensitive | Optional evidence or additional information about the endpoint. |
| `operation` | string | no |  | Operation or action associated with the endpoint. |
| `description` | string | no |  | Additional description of the endpoint. |

### PentestDocumentInfo

- Kind: structure
- Information about a document relevant to security testing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Location` | string | no |  | S3 storage location of the document. |

### PentestEndpoint

- Kind: structure
- Represents a web application endpoint to be tested.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | no |  | URI of the endpoint to test. |

### PentestErrorCode

- Kind: enum
- The error code that explains why a pentest job ended without completing.

| Value | Description |
|---|---|
| `CLIENT_ERROR` |  |
| `INTERNAL_ERROR` |  |
| `STOPPED_BY_USER` |  |

### PentestErrorInformation

- Kind: structure
- Error information regarding the pentest job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [PentestErrorCode](shapes-2.md#pentesterrorcode) | no |  | Pentest job failure error code. |
| `message` | string | no |  | Pentest job failure error message. |

### PentestExecutionContext

- Kind: structure
- Additional context about a pentest or task execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contextType` | [PentestContextType](shapes-2.md#pentestcontexttype) | no |  | The category of context. |
| `context` | string | no | sensitive | Context associated with a pentest or task execution. |
| `timestamp` | timestamp | no |  | Timestamp associated with a pentest or task execution. |

### PentestFinding

- Kind: structure
- Represents a security vulnerability or issue discovered during testing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes |  | ID of the Continuum Environment. |
| `findingId` | string | yes |  | Unique identifier for the finding. |
| `pentestId` | string | no |  | Identifier of the parent penetration test. |
| `pentestJobId` | string | no |  | Identifier of the pentest job ID. |
| `taskId` | string | no |  | Identifier of the associated task. |
| `name` | string | no |  | Name or title of the finding. |
| `description` | string | no | sensitive | Detailed description of the security vulnerability. |
| `status` | [PentestFindingStatus](shapes-2.md#pentestfindingstatus) | no |  | Current status of the finding. |
| `riskType` | string | no |  | Type of security risk identified. |
| `riskLevel` | [PentestRiskLevel](shapes-2.md#pentestrisklevel) | no |  | Severity level of the identified risk. |
| `riskScore` | string | no |  | Risk score associated with the finding. |
| `reasoning` | string | no | sensitive | Justification for the assigned risk score. |
| `confidence` | [PentestConfidenceLevel](shapes-2.md#pentestconfidencelevel) | no |  | Confidence level of the finding. |
| `attackScript` | string | no | sensitive | Proof-of-concept code demonstrating the vulnerability. |
| `codeRemediationTask` | [PentestCodeRemediationTask](shapes-2.md#pentestcoderemediationtask) | no |  | Code Remediation Task. |
| `lastUpdatedBy` | string | no |  | Identifier of the task or agent that last updated this finding. |
| `createdAt` | timestamp | no |  | Timestamp when the finding was created. |
| `updatedAt` | timestamp | no |  | Timestamp when the finding was last updated. |
| `remediationCode` | string | no | sensitive | Suggested code changes to fix the vulnerability. |
| `customerNote` | string | no | sensitive | Optional customer note for the finding. |
| `verificationScript` | [PentestVerificationScript](shapes-2.md#pentestverificationscript) | no |  | Verification script metadata for reproducing the finding. |
| `validationStatus` | [PentestFindingValidationStatus](shapes-2.md#pentestfindingvalidationstatus) | no |  | Sandbox validation status of the finding. |
| `alignmentRationale` | string | no | sensitive | Summary of automatic adjustments applied to this finding based on learned preferences. Not yet set for pentest findings: the pentest runtime does not send it when it stores the finding. |
| `originalFindingId` | string | no |  | Identifier of the original finding that this revalidation finding is linked to. |
| `revalidationJobIds` | list<string> | no |  | Identifier of the revalidation jobs that retested this finding. |

### PentestFindingStatus

- Kind: enum
- The status of a pentest finding.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `RESOLVED` |  |
| `ACCEPTED` |  |
| `FALSE_POSITIVE` |  |

### PentestFindingSummary

- Kind: structure
- Summary information for a security finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | yes |  | Unique identifier for the finding. |
| `environmentId` | string | yes |  | ID of the Continuum Environment the finding is in. |
| `pentestId` | string | no |  | Identifier of the parent penetration test. |
| `pentestJobId` | string | no |  | Identifier of the pentest job ID. |
| `name` | string | no |  | Name or title of the finding. |
| `status` | [PentestFindingStatus](shapes-2.md#pentestfindingstatus) | no |  | Current status of the finding. |
| `riskType` | string | no |  | Type of security risk identified. |
| `riskLevel` | [PentestRiskLevel](shapes-2.md#pentestrisklevel) | no |  | Severity level of the identified risk. |
| `confidence` | [PentestConfidenceLevel](shapes-2.md#pentestconfidencelevel) | no |  | Confidence level of the finding. |
| `createdAt` | timestamp | no |  | Timestamp when the finding was created. |
| `updatedAt` | timestamp | no |  | Timestamp when the finding was last updated. |
| `validationStatus` | [PentestFindingValidationStatus](shapes-2.md#pentestfindingvalidationstatus) | no |  | Sandbox validation status of the finding. |

### PentestFindingValidationStatus

- Kind: enum
- Per-finding sandbox validation status.

| Value | Description |
|---|---|
| `CONFIRMED` |  |
| `NOT_REPRODUCED` |  |
| `VALIDATION_FAILED` |  |
| `VALIDATING` |  |
| `NOT_VALIDATED` |  |

### PentestGitHubRepositoryMetadata

- Kind: structure
- Metadata about an integrated GitHub repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9._-]+$` | Name of the resource, such as the repository name. |
| `providerResourceId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9._-]+$` | Unique resource identifier from the vendor |
| `owner` | string | yes | length 1..40; pattern `^[a-zA-Z0-9._-]+$` | Owner of the repository. |
| `reference` | string | no | length 1..244; pattern `^[a-zA-Z0-9/._-]+$` | Reference branch e.g. main. |
| `instanceUrl` | string | no | length 8..2048; pattern `^https://[a-zA-Z0-9]([a-zA-Z0-9.-]*[a-zA-Z0-9])?(?::[0-9]{1,5})?(/[a-zA-Z0-9._-]+)?/?$` | Base URL of the self-hosted GitHub Enterprise Server instance hosting this repository. Absent for GitHub.com. |
| `accessType` | [PentestRepositoryAccessType](shapes-2.md#pentestrepositoryaccesstype) | no |  | Access / Visibility Type of the integrated resource. |

### PentestGitHubRepositoryResource

- Kind: structure
- A GitHub repository to integrate as a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9._-]+$` | Name of the resource, such as the repository name. |
| `providerResourceId` | string | no | length 1..200; pattern `^[a-zA-Z0-9._-]+$`; deprecated: Will be removed from frontend service once console no longer uses it. (We may still use it internally for storage and mediation service. Don't blindly deprecate it completely.) The user has no knowledge on this id, this comes directly from the Provider, e.g: GitHub | Unique resource identifier from the vendor |
| `owner` | string | yes | length 1..40; pattern `^[a-zA-Z0-9._-]+$` | Owner of the repository. |

### PentestGitHubResourceCapabilities

- Kind: structure
- Capabilities for GitHub repositories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `remediateCode` | boolean | no |  | Create pull requests with automated fixes. |

### PentestGitLabRepositoryMetadata

- Kind: structure
- Metadata about an integrated GitLab project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9._-]+$` | Name of the resource, such as the project name. |
| `providerResourceId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9._-]+$` | Unique resource identifier from the vendor |
| `namespace` | string | yes | length 1..255; pattern `^[a-zA-Z0-9/._-]+$` | Namespace (group or user path) that owns the project. |
| `reference` | string | no | length 1..244; pattern `^[a-zA-Z0-9/._-]+$` | Reference branch e.g. main. |
| `instanceUrl` | string | no | length 8..2048; pattern `^https://[a-zA-Z0-9]([a-zA-Z0-9.-]*[a-zA-Z0-9])?(?::[0-9]{1,5})?(/[a-zA-Z0-9._-]+)?/?$` | Base URL of the self-managed GitLab instance hosting this project. Absent for GitLab.com. |
| `accessType` | [PentestRepositoryAccessType](shapes-2.md#pentestrepositoryaccesstype) | no |  | Access / Visibility Type of the integrated resource. |

### PentestGitLabRepositoryResource

- Kind: structure
- A GitLab project to integrate as a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9._-]+$` | Name of the resource, such as the project name. |
| `providerResourceId` | string | no | length 1..200; pattern `^[a-zA-Z0-9._-]+$`; deprecated: Will be removed from frontend service once console no longer uses it. (We may still use it internally for storage and mediation service. Don't blindly deprecate it completely.) The user has no knowledge on this id, this comes directly from the Provider, e.g: GitHub | Unique resource identifier from the vendor |
| `namespace` | string | yes | length 1..255; pattern `^[a-zA-Z0-9/._-]+$` | Namespace (group or user path) that owns the project. |

### PentestGitLabResourceCapabilities

- Kind: structure
- Capabilities for GitLab repositories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `remediateCode` | boolean | no |  | Create merge requests with automated fixes. |

### PentestIntegratedRepository

- Kind: structure
- Information about an integrated repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes |  | Integration identifier. |
| `providerResourceId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9._-]+$` | External provider resource identifier, e.g., Github repository identifier. |
| `branch` | string | no |  | An optional override for the repository branch. |

### PentestIntegratedResource

- Kind: union
- A resource from a third-party provider. Set exactly one member, for the provider of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `githubRepository` | [PentestGitHubRepositoryResource](shapes-2.md#pentestgithubrepositoryresource) | no |  | The GitHub repository resource information. |
| `gitlabRepository` | [PentestGitLabRepositoryResource](shapes-2.md#pentestgitlabrepositoryresource) | no |  | The GitLab repository resource information. |

### PentestIntegratedResourceInputItem

- Kind: structure
- A resource to integrate, with the capabilities to enable for it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resource` | [PentestIntegratedResource](shapes-2.md#pentestintegratedresource) | yes |  | Configuration of the resource. |
| `capabilities` | [PentestProviderResourceCapabilities](shapes-2.md#pentestproviderresourcecapabilities) | no |  | Provider-specific capabilities for the resource. |

### PentestIntegratedResourceMetadata

- Kind: union
- Provider-specific metadata about an integrated resource. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `githubRepository` | [PentestGitHubRepositoryMetadata](shapes-2.md#pentestgithubrepositorymetadata) | no |  | The GitHub repository metadata. |
| `gitlabRepository` | [PentestGitLabRepositoryMetadata](shapes-2.md#pentestgitlabrepositorymetadata) | no |  | The GitLab repository metadata. |

### PentestIntegratedResourceSummary

- Kind: structure
- Summary information about an integrated resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes |  | The unique identifier of the integration that provides access to the resource. |
| `resource` | [PentestIntegratedResourceMetadata](shapes-2.md#pentestintegratedresourcemetadata) | yes |  | The metadata for the integrated resource. |
| `capabilities` | [PentestProviderResourceCapabilities](shapes-2.md#pentestproviderresourcecapabilities) | no |  | The capabilities enabled for the integrated resource. |

### PentestJob

- Kind: structure
- Represents a pentest job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoints` | list<[PentestEndpoint](shapes-2.md#pentestendpoint)> | no |  | List of web application endpoints to test. |
| `actors` | list<[PentestActor](shapes-2.md#pentestactor)> | no |  | List of actors that interact with the system. |
| `documents` | list<[PentestDocumentInfo](shapes-2.md#pentestdocumentinfo)> | no |  | List of documents providing context for testing. |
| `sourceCode` | list<[PentestSourceCodeRepository](shapes-2.md#pentestsourcecoderepository)> | no |  | List of source code repositories for static analysis. |
| `executionContext` | list<[PentestExecutionContext](shapes-2.md#pentestexecutioncontext)> | no |  | A list of execution context messages associated with the pentest job. |
| `trustedCaCertificates` | list<[PentestTrustedCaCertificate](shapes-2.md#pentesttrustedcacertificate)> | no |  | Trust anchors for validating target endpoint TLS certificates, for endpoints served by a private/internal CA, an intermediate CA, or a self-signed certificate. |
| `clientCertificates` | list<[PentestClientCertificate](shapes-2.md#pentestclientcertificate)> | no | length ..10 | Client certificates for mTLS authentication to target hosts. |
| `steps` | list<[PentestStep](shapes-2.md#penteststep)> | no |  | List of execution steps for the pentest job. |
| `pentestJobId` | string | no |  | Unique identifier of the pentest job. |
| `pentestId` | string | no |  | Identifier of the parent penetration test. |
| `status` | [PentestJobStatus](shapes-2.md#pentestjobstatus) | no |  | Current status of the pentest job. |
| `createdAt` | timestamp | no |  | Timestamp when the pentest job was created. |
| `updatedAt` | timestamp | no |  | Timestamp when the pentest job was last updated. |
| `title` | string | no |  | Title or name of the penetration test. |
| `excludeRiskTypes` | list<[PentestRiskType](shapes-2.md#pentestrisktype)> | no |  | A list of risk types excluded from the pentest job. |
| `serviceRole` | string | no | pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::[0-9]{12}:role/(service-role/)?[a-zA-Z0-9+=,.@_/-]{1,64}$` | Service role ARN for accessing customer resources. |
| `logConfig` | [PentestCloudWatchLog](shapes-2.md#pentestcloudwatchlog) | no |  | CloudWatch log group and stream prefix where pentest job logs are stored. |
| `vpcConfig` | [PentestVpcConfig](shapes-2.md#pentestvpcconfig) | no |  | VPC configuration that the security testing environment accesses. |
| `networkTrafficConfig` | [PentestNetworkTrafficConfig](shapes-2.md#pentestnetworktrafficconfig) | no |  | Configuration for network traffic filtering. |
| `overview` | string | no | sensitive | Overview or description of the pentest job. |
| `errorInformation` | [PentestErrorInformation](shapes-2.md#pentesterrorinformation) | no |  | Error information regarding the pentest job. |
| `integratedRepositories` | list<[PentestIntegratedRepository](shapes-2.md#pentestintegratedrepository)> | no |  | List of integrated code repositories. |
| `codeRemediationStrategy` | [PentestCodeRemediationStrategy](shapes-2.md#pentestcoderemediationstrategy) | no |  | Strategy for code remediation on findings. |
| `cleanUpStrategy` | [PentestCleanUpStrategy](shapes-2.md#pentestcleanupstrategy) | no |  | Strategy for cleaning up resources after pentest job completion. |
| `maxTaskHours` | double | no |  | Max billable hours for the pentest job. |
| `disableManagedSkills` | list<[PentestSkillType](shapes-2.md#pentestskilltype)> | no |  | List of managed skills to disable for this pentest job. |
| `jobType` | [PentestJobType](shapes-2.md#pentestjobtype) | no |  | Type of pentest job execution (FULL or REVALIDATION). Defaults to FULL. |
| `selectedFindingIds` | list<string> | no |  | List of finding IDs to revalidate. Required when jobType is REVALIDATION. |
| `pentestThreatModelRunId` | string | no |  | Identifier of the threat model run this pentest job triggered. |

### PentestJobStatus

- Kind: enum
- Status of a pentest job.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `FAILED` |  |
| `COMPLETED` |  |

### PentestJobSummary

- Kind: structure
- Summary information for a pentest job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pentestJobId` | string | yes |  | Unique identifier of the pentest job. |
| `pentestId` | string | yes |  | Identifier of the parent penetration test. |
| `title` | string | no |  | Title or name of the penetration test. |
| `status` | [PentestJobStatus](shapes-2.md#pentestjobstatus) | no |  | Current status of the pentest job. |
| `createdAt` | timestamp | no |  | Timestamp when the pentest job was created. |
| `updatedAt` | timestamp | no |  | Timestamp when the pentest job was last updated. |
| `jobType` | [PentestJobType](shapes-2.md#pentestjobtype) | no |  | Type of pentest job execution. |

### PentestJobType

- Kind: enum
- The type of a pentest job run.

| Value | Description |
|---|---|
| `FULL` |  |
| `REVALIDATION` |  |

### PentestLogLocation

- Kind: structure
- Location information for execution logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logType` | [PentestLogType](shapes-2.md#pentestlogtype) | no |  | Type of log storage. |
| `cloudWatchLog` | [PentestCloudWatchLog](shapes-2.md#pentestcloudwatchlog) | no |  | CloudWatch log information if logs are stored in CloudWatch. |

### PentestLogType

- Kind: enum
- The type of log storage.

| Value | Description |
|---|---|
| `CLOUDWATCH` |  |

### PentestNetworkTrafficConfig

- Kind: structure
- Configuration for network traffic filtering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rules` | list<[PentestNetworkTrafficRule](shapes-2.md#pentestnetworktrafficrule)> | no |  | The list of network traffic rules that control which URLs are allowed or denied during testing. |
| `customHeaders` | list<[PentestCustomHeader](shapes-2.md#pentestcustomheader)> | no |  | The list of custom HTTP headers to include in network traffic during testing. |

### PentestNetworkTrafficRule

- Kind: structure
- Network traffic filtering rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `effect` | [PentestNetworkTrafficRuleEffect](shapes-2.md#pentestnetworktrafficruleeffect) | no |  | Action to take when the rule matches. |
| `pattern` | string | no |  | Pattern to match against. |
| `networkTrafficRuleType` | [PentestNetworkTrafficRuleType](shapes-2.md#pentestnetworktrafficruletype) | no |  | Type of network traffic rule. |

### PentestNetworkTrafficRuleEffect

- Kind: enum
- Whether a network traffic rule allows or denies the traffic that it matches.

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### PentestNetworkTrafficRuleType

- Kind: enum
- The type of match that a network traffic rule uses.

| Value | Description |
|---|---|
| `URL` |  |

### PentestProviderResourceCapabilities

- Kind: union
- Provider-specific capabilities for integrated resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `github` | [PentestGitHubResourceCapabilities](shapes-2.md#pentestgithubresourcecapabilities) | no |  | The capabilities of a GitHub repository. |
| `gitlab` | [PentestGitLabResourceCapabilities](shapes-2.md#pentestgitlabresourcecapabilities) | no |  | The capabilities of a GitLab project. |

### PentestRepositoryAccessType

- Kind: enum
- Defines the visibility level of provider resources. PRIVATE indicates restricted access (e.g., private GitHub repositories), while PUBLIC indicates open access (e.g., public GitHub repositories).

| Value | Description |
|---|---|
| `PRIVATE` | Resource is private and has restricted access. |
| `PUBLIC` | Resource is public and openly accessible. |

### PentestResourceType

- Kind: enum
- Type of resource.

| Value | Description |
|---|---|
| `CODE_REPOSITORY` |  |

### PentestRiskLevel

- Kind: enum
- The severity level of a risk.

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `CRITICAL` |  |
| `INFORMATIONAL` |  |
| `UNKNOWN` |  |

### PentestRiskType

- Kind: enum
- The type of a security risk.

| Value | Description |
|---|---|
| `CROSS_SITE_SCRIPTING` |  |
| `DEFAULT_CREDENTIALS` |  |
| `INSECURE_DIRECT_OBJECT_REFERENCE` |  |
| `PRIVILEGE_ESCALATION` |  |
| `SERVER_SIDE_TEMPLATE_INJECTION` |  |
| `COMMAND_INJECTION` |  |
| `CODE_INJECTION` |  |
| `SQL_INJECTION` |  |
| `ARBITRARY_FILE_UPLOAD` |  |
| `INSECURE_DESERIALIZATION` |  |
| `LOCAL_FILE_INCLUSION` |  |
| `INFORMATION_DISCLOSURE` |  |
| `PATH_TRAVERSAL` |  |
| `SERVER_SIDE_REQUEST_FORGERY` |  |
| `JSON_WEB_TOKEN_VULNERABILITIES` |  |
| `XML_EXTERNAL_ENTITY` |  |
| `FILE_DELETION` |  |
| `OTHER` |  |
| `GRAPHQL_VULNERABILITIES` |  |
| `BUSINESS_LOGIC_VULNERABILITIES` |  |
| `CRYPTOGRAPHIC_VULNERABILITIES` |  |
| `DENIAL_OF_SERVICE` |  |
| `FILE_ACCESS` |  |
| `FILE_CREATION` |  |
| `DATABASE_MODIFICATION` |  |
| `DATABASE_ACCESS` |  |
| `OUTBOUND_SERVICE_REQUEST` |  |
| `UNKNOWN` |  |

### PentestSkillType

- Kind: enum
- Skill types that can be disabled per pentest.

| Value | Description |
|---|---|
| `FINDING_PERSONALIZATION` | Finding personalization skill that learns from customer edits. |
| `LOGIN_OPTIMIZATION` | Login optimization skill that learns authentication patterns. |

### PentestSourceCodeRepository

- Kind: structure
- Information about a source code repository for static analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Location` | string | no |  | S3 storage location of the repository. |

### PentestStep

- Kind: structure
- Represents a single step in pentest job execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [PentestStepName](shapes-2.md#penteststepname) | no |  | Name of the execution step. |
| `status` | [PentestStepStatus](shapes-2.md#penteststepstatus) | no |  | Current status of the step. |
| `createdAt` | timestamp | no |  | Timestamp when the step was created. |
| `updatedAt` | timestamp | no |  | Timestamp when the step was last updated. |

### PentestStepName

- Kind: enum
- Pentest job step names.

| Value | Description |
|---|---|
| `PREFLIGHT` |  |
| `STATIC_ANALYSIS` |  |
| `PENTEST` |  |
| `FINALIZING` |  |

### PentestStepStatus

- Kind: enum
- Pentest job step status.

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `STOPPED` |  |

### PentestSummary

- Kind: structure
- Summary information for a penetration test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pentestId` | string | yes |  | Unique identifier for the pentest. |
| `environmentId` | string | yes |  | ID of the Continuum Environment the pentest is in. |
| `title` | string | yes |  | Title or name of the penetration test. |
| `createdAt` | timestamp | no |  | Timestamp when the pentest was created. |
| `updatedAt` | timestamp | no |  | Timestamp when the pentest was last updated. |

### PentestTask

- Kind: structure
- Represents a specific security testing task within a penetration test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `categories` | list<[PentestCategory](shapes-2.md#pentestcategory)> | no |  | List of categories associated with this task. |
| `taskId` | string | yes |  | Unique identifier for the task. |
| `environmentId` | string | no |  | ID of the Continuum Environment. |
| `pentestId` | string | no |  | Identifier of the parent penetration test. |
| `pentestJobId` | string | no |  | Identifier of the pentest job that ran this task. |
| `title` | string | no |  | Title or name of the task. |
| `description` | string | no | sensitive | Detailed description of the task's purpose and scope. |
| `riskType` | [PentestRiskType](shapes-2.md#pentestrisktype) | no |  | Type of security risk this task is designed to test. |
| `createdAt` | timestamp | no |  | Timestamp when the task was created. |
| `updatedAt` | timestamp | no |  | Timestamp when the task was last updated. |
| `executionStatus` | [PentestTaskExecutionStatus](shapes-2.md#pentesttaskexecutionstatus) | no |  | Current status of the task execution. |
| `logsLocation` | [PentestLogLocation](shapes-2.md#pentestloglocation) | no |  | Location of execution logs for auditing and review. |
| `taskHours` | double | no |  | Active work hours for the task. |

### PentestTaskExecutionStatus

- Kind: enum
- The execution status of a pentest task.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `ABORTED` |  |
| `COMPLETED` |  |
| `INTERNAL_ERROR` |  |
| `FAILED` |  |

### PentestTaskSummary

- Kind: structure
- Summary information for a security testing task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | yes |  | Unique identifier for the task. |
| `pentestId` | string | no |  | Identifier of the parent penetration test. |
| `pentestJobId` | string | no |  | Identifier of the pentest job that ran this task. |
| `environmentId` | string | no |  | ID of the Continuum Environment. |
| `title` | string | no |  | Title or name of the task. |
| `riskType` | [PentestRiskType](shapes-2.md#pentestrisktype) | no |  | Type of security risk this task is designed to test. |
| `executionStatus` | [PentestTaskExecutionStatus](shapes-2.md#pentesttaskexecutionstatus) | no |  | Current status of the task execution. |
| `createdAt` | timestamp | no |  | Timestamp when the task was created. |
| `updatedAt` | timestamp | no |  | Timestamp when the task was last updated. |
| `taskHours` | double | no |  | Active work hours for the task. |

### PentestThreatActor

- Kind: enum
- Indicates whether a threat was created or updated by a customer or an agent.

| Value | Description |
|---|---|
| `CUSTOMER` |  |
| `AGENT` |  |

### PentestThreatAnchorShape

- Kind: structure
- The data flow diagram element that a threat is anchored to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kind` | string | no |  | The kind of data flow diagram element. |
| `id` | string | no |  | The identifier of the data flow diagram element. |

### PentestThreatEvidenceShape

- Kind: structure
- A source code file that supports a threat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `packageId` | string | no |  | The package identifier containing the evidence file. |
| `path` | string | no | sensitive | A short statement citing the files that support the threat. |

### PentestThreatModelRun

- Kind: structure
- A pentest threat model run, which identifies the threats to the application under test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pentestThreatModelRunId` | string | no |  | The unique identifier of the pentest threat model run. |
| `pentestId` | string | no |  | The unique identifier of the pentest that the threat model run belongs to. |
| `environmentId` | string | no |  | ID of the Continuum Environment the threat model run is in. |
| `title` | string | no |  | The title of the pentest threat model run. |
| `status` | [PentestJobStatus](shapes-2.md#pentestjobstatus) | no |  | The status of the pentest threat model run. |
| `createdAt` | timestamp | no |  | The date and time the pentest threat model run was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the pentest threat model run was last updated, in UTC format. |
| `executionStartTime` | timestamp | no |  | The date and time the pentest threat model run execution started, in UTC format. |
| `executionEndTime` | timestamp | no |  | The date and time the pentest threat model run execution ended, in UTC format. |
| `sourceCode` | list<[PentestSourceCodeRepository](shapes-2.md#pentestsourcecoderepository)> | no |  | List of source code repositories for threat modeling. |
| `integratedRepositories` | list<[PentestIntegratedRepository](shapes-2.md#pentestintegratedrepository)> | no |  | List of integrated code repositories for threat modeling. |
| `documents` | list<[PentestDocumentInfo](shapes-2.md#pentestdocumentinfo)> | no |  | List of documents used for threat modeling. |
| `errorInformation` | [PentestErrorInformation](shapes-2.md#pentesterrorinformation) | no |  | Details of why the pentest threat model run ended without completing. |
| `systemOverview` | string | no | sensitive | System overview generated during threat modeling. |

### PentestThreatModelRunSummary

- Kind: structure
- Summary information about a pentest threat model run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pentestThreatModelRunId` | string | yes |  | The unique identifier of the pentest threat model run. |
| `pentestId` | string | yes |  | The unique identifier of the pentest that the threat model run belongs to. |
| `environmentId` | string | no |  | ID of the Continuum Environment the threat model run is in. |
| `title` | string | no |  | The title of the pentest threat model run. |
| `status` | [PentestJobStatus](shapes-2.md#pentestjobstatus) | no |  | The status of the pentest threat model run. |
| `createdAt` | timestamp | no |  | The date and time the pentest threat model run was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the pentest threat model run was last updated, in UTC format. |

### PentestThreatModelingStrategy

- Kind: enum
- When the service runs threat modeling for a pentest.

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ONCE` |  |
| `EVERY_RUN` |  |

### PentestThreatSeverity

- Kind: enum
- Severity level for a threat.

| Value | Description |
|---|---|
| `CRITICAL` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `INFO` |  |

### PentestThreatStatus

- Kind: enum
- Status of a threat.

| Value | Description |
|---|---|
| `OPEN` |  |
| `RESOLVED` |  |
| `DISMISSED` |  |

### PentestTrustedCaCertificate

- Kind: structure
- Trust anchor used when validating a target endpoint's TLS certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [PentestCaCertificateSource](shapes-2.md#pentestcacertificatesource) | yes |  | Where to read the certificate from. |

### PentestVerificationScript

- Kind: structure
- Verification script metadata for reproducing a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scriptType` | string | no |  | Type of script: python or bash. |
| `scriptUrl` | string | no | sensitive | Script URL. |
| `instructions` | string | no | sensitive | Instructions for running the script. |
| `envVars` | list<[PentestVerificationScriptEnvVar](shapes-2.md#pentestverificationscriptenvvar)> | no |  | Environment variables required to run the script (redacted values). |

### PentestVerificationScriptEnvVar

- Kind: structure
- Environment variable for a verification script.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | Environment variable name. |
| `value` | string | no | sensitive | Environment variable value. |

### PentestVpc

- Kind: structure
- Customer VPC configuration that the security testing environment accesses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcArn` | string | yes | length 1..256; pattern `^arn:[a-z0-9-]+:ec2:[a-z0-9-]+:[0-9]{12}:vpc/vpc-[a-z0-9]{8,17}$` | ARN of the customer VPC. |
| `securityGroupArns` | list<string> | yes | length 1..5 | List of security group ARNs in the customer VPC. |
| `subnetArns` | list<string> | yes | length 1..16 | List of subnet ARNs in the customer VPC. |

### PentestVpcConfig

- Kind: structure
- Customer VPC configuration that the security testing environment accesses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcArn` | string | no |  | ARN of the customer VPC. |
| `securityGroupArns` | list<string> | no |  | List of security group ARNs in the customer VPC. |
| `subnetArns` | list<string> | no |  | List of subnet ARNs in the customer VPC. |

### PerFindingResult

- Kind: structure
- Validation's result for one finding within a multi-finding bundle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the finding. |
| `exploitable` | [ExploitabilityVerdict](shapes-1.md#exploitabilityverdict) | yes |  | The exploitable. |
| `confidence` | double | no |  | The confidence. |
| `flowVerdicts` | list<[FlowVerdict](shapes-1.md#flowverdict)> | no | length 1..50 | The flow Verdicts. |
| `reasoningChain` | list<[ReasoningStep](shapes-1.md#reasoningstep)> | no | length 1..50 | The reasoning Chain. |
| `exploitArtifact` | [ValidationExploitArtifact](shapes-2.md#validationexploitartifact) | no |  | A concrete exploit payload and the effect validation observed from it. |

### PrevalidationSignal

- Kind: structure
- One producer's conclusion about one subject on one scoring dimension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subjectRef` | string | no | length 1..1024 | The subject Ref. |
| `dimension` | [SignalDimension](shapes-1.md#signaldimension) | no |  | The dimension. |
| `signalStrength` | [SignalStrength](shapes-1.md#signalstrength) | no |  | The signal Strength. |
| `conclusion` | string | no | length 1..8192 | The conclusion. |
| `producerId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_.-]{0,127}$` | The identifier of the producer. |
| `producerVersion` | string | no | length 1..1024 | The producer Version. |
| `confidence` | double | no |  | The confidence. |
| `confidenceReasoning` | [SignalConfidenceReasoning](shapes-1.md#signalconfidencereasoning) | no |  | A producer's structured rationale for a signal's confidence. |
| `computed` | [SignalComputation](shapes-1.md#signalcomputation) | no |  | Deterministic values the producer computed from its assessment, as distinct from the assessment itself. |
| `preconditions` | [SignalPreconditions](shapes-1.md#signalpreconditions) | no |  | The four preconditions a likelihood signal assessed. |
| `impactDimensions` | [SignalImpactDimensions](shapes-1.md#signalimpactdimensions) | no |  | The three impact dimensions an impact signal assessed. The computed impact band is derived from attackerGains and blastRadius, then shifted by targetValue. |
| `exploitability` | [SignalExploitability](shapes-2.md#signalexploitability) | no |  | What validation established about exploitability, as summarized onto the scoring signal derived from it. |

### PrevalidationSignalsBody

- Kind: structure
- Projected content for an EVIDENCE artifact carrying prioritization's prevalidation signals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `producedBy` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_.-]{0,127}$` | The produced By. |
| `signals` | list<[PrevalidationSignal](shapes-2.md#prevalidationsignal)> | no | length 1..50 | The signals. |

### SignalExploitability

- Kind: structure
- What validation established about exploitability, as summarized onto the scoring signal derived from it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `verdict` | [ExploitabilityVerdict](shapes-1.md#exploitabilityverdict) | no |  | The verdict. |
| `reachedCrownJewels` | boolean | no |  | The reached Crown Jewels. |
| `highestLayerReached` | integer | no |  | The highest Layer Reached. |
| `confidenceTier` | [ValidationConfidenceTier](shapes-1.md#validationconfidencetier) | no |  | The confidence Tier. |
| `scriptable` | boolean | no |  | The scriptable. |
| `sourceValidationArtifactId` | string | no | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the source Validation Artifact. |

### ValidationEvidenceBody

- Kind: structure
- Projected content for a VALIDATION_EVIDENCE artifact: the validation agent's durable proof of exploitability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exploitable` | [ExploitabilityVerdict](shapes-1.md#exploitabilityverdict) | yes |  | The exploitable. |
| `terminalStatus` | [ValidationTerminalStatus](shapes-2.md#validationterminalstatus) | no |  | The terminal Status. |
| `flowVerdicts` | list<[FlowVerdict](shapes-1.md#flowverdict)> | no | length 1..50 | The flow Verdicts. |
| `attackFlowsConfirmed` | list<string> | no | length 1..50 | The attack Flows Confirmed. |
| `exploitArtifact` | [ValidationExploitArtifact](shapes-2.md#validationexploitartifact) | no |  | A concrete exploit payload and the effect validation observed from it. |
| `executedProof` | [ValidationExecutedProof](shapes-2.md#validationexecutedproof) | no |  | Proof of exploitability the validation agent produced by executing code against the repository under test, with the output that execution produced. |
| `sourceAnalysis` | [ValidationSourceAnalysis](shapes-2.md#validationsourceanalysis) | no |  | Proof of exploitability the validation agent produced by reading the repository's source, with nothing built or run. Further members, such as diagram and references, can be added later as optional details. |
| `perFindingResults` | list<[PerFindingResult](shapes-2.md#perfindingresult)> | no | length 1..50 | The per Finding Results. |

### ValidationException

- Kind: structure (error, client)
- The request isn't valid. Check the request parameters and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |
| `fieldList` | list<[ValidationExceptionField](shapes-2.md#validationexceptionfield)> | no |  | The fields that failed validation, if the failure is about specific fields. |

### ValidationExceptionField

- Kind: structure
- A field that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | The path to the field that failed validation. |
| `message` | string | yes |  | Why the field failed validation. |

### ValidationExecutedProof

- Kind: structure
- Proof of exploitability the validation agent produced by executing code against the repository under test, with the output that execution produced.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [ValidationProofCode](shapes-2.md#validationproofcode) | yes |  | The code. |
| `output` | [ValidationProofOutput](shapes-2.md#validationproofoutput) | no |  | The output. |
| `observedEffect` | [ExploitEffect](shapes-1.md#exploiteffect) | no |  | The observed Effect. |
| `setting` | [ValidationProofSetting](shapes-3.md#validationproofsetting) | no |  | Agent-declared real boundary, conditions and substitutions. Absent: not recorded. |
| `resultMaterials` | list<[ValidationProofResultMaterial](shapes-3.md#validationproofresultmaterial)> | no | length 0..32 | Runtime before/after states of paths declared before the gate. Empty means none declared. Absent: result materials were not recorded. |

### ValidationExploitArtifact

- Kind: structure
- A concrete exploit payload and the effect validation observed from it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `payload` | string | yes | length 1..8192 | The payload. |
| `targetUrl` | string | yes | length 1..1024 | The target Url. |
| `httpMethod` | [ArtifactHttpMethod](shapes-1.md#artifacthttpmethod) | yes |  | The http Method. |
| `headers` | map<string, string> | no | length 0..50 | The headers. |
| `responseStatus` | integer | no |  | The response Status. |
| `responseSnippet` | string | no | length 1..16384 | The response Snippet. |
| `effect` | [ExploitEffect](shapes-1.md#exploiteffect) | yes |  | The effect. |

### ValidationProofCode

- Kind: structure
- The validation Proof Code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proofCode` | list<[ValidationProofMaterial](shapes-2.md#validationproofmaterial)> | yes | length 1..64 | The proof Code. |
| `command` | string | no | length 1..131072; pattern `^[\s\S]*\S[\s\S]*$` | Exact command the existing gate ran. Absent: invocation was not recorded. |
| `workingDirectory` | string | no | length 1..1024 | Repository-relative gate directory; a single dot means root. Absent: not recorded. |

### ValidationProofMaterial

- Kind: structure
- The validation Proof Material.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | string | yes | length 1..131072 | The content. |
| `path` | string | no | length 1..1024 | Where the file lived, relative to the validation workspace root, e.g. ".scanner/harness/ctxmod.py". Absent on command-only entries or when not recorded. |

### ValidationProofOutput

- Kind: structure
- The validation Proof Output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `consoleOutput` | string | yes | length 0..131072 | The console Output. |

### ValidationSourceAnalysis

- Kind: structure
- Proof of exploitability the validation agent produced by reading the repository's source, with nothing built or run. Further members, such as diagram and references, can be added later as optional details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summary` | string | yes | length 1..16384 | The summary. |
| `inferredEffect` | [ExploitEffect](shapes-1.md#exploiteffect) | no |  | The inferred Effect. |
| `diagram` | string | no | length 1..16384 | Mermaid flowchart of the entry-to-sink path. Absent: none produced. |
| `references` | list<[ValidationSourceReference](shapes-3.md#validationsourcereference)> | no | length 1..64 | Exact source lines cited by diagram nodes. Absent: none retained. |

### ValidationTerminalStatus

- Kind: enum
- How a validation run ended. Producer statuses map onto these; an unmapped status omits `terminalStatus` while the rest of the body still projects.

| Value | Description |
|---|---|
| `COMPLETED` | The run finished and assessed every layer it attempted. |
| `FAILED` | The run did not finish. |
| `NO_SOURCE_AVAILABLE` | The run finished without testing anything, because the environment exposed no source substrate to assess. Distinct from `COMPLETED`: a reader has to be able to tell "assessed and concluded" from "had nothing to assess", and this is the single most common outcome in practice. |
| `PARTIAL` | The run finished but assessed only some of what it set out to. The evidence present is sound; it is not the whole intended assessment. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `PentestGitHubRepositoryResource`: `providerResourceId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Will be removed from frontend service once console no longer uses it. (We may still use it internally for storage and mediation service. Don't blindly deprecate it completely.) The user has no knowledge on this id, this comes directly from the Provider, e.g: GitHub", since "2026-03-24").
- Deprecated: members of the data type `PentestGitLabRepositoryResource`: `providerResourceId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Will be removed from frontend service once console no longer uses it. (We may still use it internally for storage and mediation service. Don't blindly deprecate it completely.) The user has no knowledge on this id, this comes directly from the Provider, e.g: GitHub", since "2026-03-24").

## Related

- [README](README.md)

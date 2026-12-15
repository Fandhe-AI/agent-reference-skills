---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json
---

# AWS Security Agent data types (securityagent) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securityagent`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json#L10907-L10920 (shape `MembershipConfig`, lines 10907-10920 of the model file, verbatim):

```json
    "com.amazonaws.securityagent#MembershipConfig": {
      "type": "union",
      "members": {
        "user": {
          "target": "com.amazonaws.securityagent#UserConfig",
          "traits": {
            "smithy.api#documentation": "<p>The user configuration for the membership.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The configuration for a membership. This is a union type that contains member-type-specific configuration.</p>"
      }
    },
```

## Options / Props

### AWSResources

- Kind: structure
- The AWS resources associated with an agent space, including VPCs, log groups, S3 buckets, secrets, Lambda functions, and IAM roles.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcs` | list<[VpcConfig](shapes-2.md#vpcconfig)> | no |  | The VPC configurations associated with the agent space. |
| `logGroups` | list<string> | no |  | The Amazon Resource Names (ARNs) of the CloudWatch log groups associated with the agent space. |
| `s3Buckets` | list<string> | no |  | The Amazon Resource Names (ARNs) of the S3 buckets associated with the agent space. |
| `secretArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the Secrets Manager secrets associated with the agent space. |
| `lambdaFunctionArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the Lambda functions associated with the agent space. |
| `iamRoles` | list<string> | no |  | The IAM roles associated with the agent space. |

### AgentSpace

- Kind: structure
- Represents an agent space, which is a dedicated workspace for securing a specific application. An agent space contains the configuration, resources, and settings needed for security testing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space. |
| `name` | string | yes |  | The name of the agent space. |
| `description` | string | no |  | A description of the agent space. |
| `awsResources` | [AWSResources](shapes-2.md#awsresources) | no |  | The AWS resources associated with the agent space. |
| `targetDomainIds` | list<string> | no |  | The list of target domain identifiers associated with the agent space. |
| `codeReviewSettings` | [CodeReviewSettings](shapes-1.md#codereviewsettings) | no |  | The code review settings for the agent space. |
| `kmsKeyId` | string | no |  | The identifier of the AWS KMS key used to encrypt data in the agent space. |
| `createdAt` | timestamp | no |  | The date and time the agent space was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the agent space was last updated, in UTC format. |

### Assets

- Kind: structure
- The collection of assets used in a pentest configuration, including endpoints, actors, documents, source code repositories, and integrated repositories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoints` | list<[Endpoint](shapes-1.md#endpoint)> | no |  | The list of endpoints to test during the pentest. |
| `actors` | list<[Actor](shapes-1.md#actor)> | no |  | The list of actors used during penetration testing. |
| `documents` | list<[DocumentInfo](shapes-1.md#documentinfo)> | no |  | The list of documents that provide context for the pentest. |
| `sourceCode` | list<[SourceCodeRepository](shapes-2.md#sourcecoderepository)> | no |  | The list of source code repositories to analyze during the pentest. |
| `integratedRepositories` | list<[IntegratedRepository](shapes-1.md#integratedrepository)> | no |  | The list of integrated repositories associated with the pentest. |
| `trustedCaCertificates` | list<[TrustedCaCertificate](shapes-2.md#trustedcacertificate)> | no |  | The trust anchors used to validate target endpoint TLS certificates. Provide these for endpoints served by a private or internal certificate authority (CA), an intermediate CA, or a self-signed certificate. |
| `clientCertificates` | list<[ClientCertificate](shapes-1.md#clientcertificate)> | no | length ..10 | The client certificates for mutual TLS (mTLS) authentication to target hosts. Each certificate is stored in Secrets Manager and scoped to specific target origins. |

### AzureDevOpsResourceCapabilities

- Kind: structure
- Capabilities for an integrated Azure DevOps repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerFilterGroups` | list<[TriggerFilterGroup](shapes-2.md#triggerfiltergroup)> | no | length 1..5 | The filter groups that control which pull request events start an automatic code review when `leaveComments` is enabled. A review starts when any group matches. If you omit this, a review starts on `PULL_REQUEST_READY_FOR_REVIEW` events. |
| `leaveComments` | boolean | no |  | Whether to post code review comments on pull requests. |
| `remediateCode` | boolean | no |  | Whether to create pull requests with automated fixes. |

### BitbucketResourceCapabilities

- Kind: structure
- Capabilities for an integrated Bitbucket repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerFilterGroups` | list<[TriggerFilterGroup](shapes-2.md#triggerfiltergroup)> | no | length 1..5 | The filter groups that control which pull request events start an automatic code review when `leaveComments` is enabled. A review starts when any group matches. If you omit this, a review starts on `PULL_REQUEST_READY_FOR_REVIEW` events. |
| `leaveComments` | boolean | no |  | Whether to post code review comments on pull requests. |
| `remediateCode` | boolean | no |  | Whether to create pull requests with automated fixes. |

### CodeReview

- Kind: structure
- Represents a code review configuration that defines the parameters for automated security-focused code analysis, including target assets and logging configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeReviewId` | string | yes |  | The unique identifier of the code review. |
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space that contains the code review. |
| `title` | string | yes |  | The title of the code review. |
| `assets` | [Assets](shapes-2.md#assets) | yes |  | The assets included in the code review. |
| `serviceRole` | string | no |  | The IAM service role used for the code review. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | no |  | The CloudWatch Logs configuration for the code review. |
| `codeRemediationStrategy` | [CodeRemediationStrategy](shapes-1.md#coderemediationstrategy) | no |  | The code remediation strategy for the code review. |
| `validationMode` | [ValidationMode](shapes-2.md#validationmode) | no |  | The validation mode for the code review. Valid values are SIMULATED and DISABLED. |
| `maxTaskHours` | double | no |  | The maximum number of billable task hours allowed for jobs started from this code review. If a job reaches the configured limit, it is gracefully stopped. If not set, jobs run to completion with no budget cap. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | no |  | The destination for publishing scan reports to an integrated document provider. |
| `reportFilters` | [ReportFilters](shapes-2.md#reportfilters) | no |  | The report-generation filters applied when the report is exported. |
| `createdAt` | timestamp | no |  | The date and time the code review was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the code review was last updated, in UTC format. |

### CodeReviewJob

- Kind: structure
- Represents a code review job, which is an execution instance of a code review. A code review job progresses through preflight, static analysis, and finalizing steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeReviewJobId` | string | no |  | The unique identifier of the code review job. |
| `codeReviewId` | string | no |  | The unique identifier of the code review associated with the job. |
| `title` | string | no |  | The title of the code review job. |
| `overview` | string | no |  | An overview of the code review job results. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the code review job. |
| `documents` | list<[DocumentInfo](shapes-1.md#documentinfo)> | no |  | The list of documents providing context for the code review job. |
| `sourceCode` | list<[SourceCodeRepository](shapes-2.md#sourcecoderepository)> | no |  | The list of source code repositories analyzed during the code review job. |
| `steps` | list<[Step](shapes-2.md#step)> | no |  | The list of steps in the code review job execution. |
| `executionContext` | list<[ExecutionContext](shapes-1.md#executioncontext)> | no |  | The execution context messages for the code review job. |
| `serviceRole` | string | no |  | The IAM service role used for the code review job. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | no |  | The CloudWatch Logs configuration for the code review job. |
| `errorInformation` | [ErrorInformation](shapes-1.md#errorinformation) | no |  | Error information if the code review job encountered an error. |
| `integratedRepositories` | list<[IntegratedRepository](shapes-1.md#integratedrepository)> | no |  | The list of integrated repositories associated with the code review job. |
| `codeRemediationStrategy` | [CodeRemediationStrategy](shapes-1.md#coderemediationstrategy) | no |  | The code remediation strategy for the code review job. |
| `maxTaskHours` | double | no |  | The maximum number of billable task hours allowed for this code review job. If the cumulative task hours reach this limit, the job is gracefully stopped. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | no |  | The destination for publishing scan reports to an integrated document provider. |
| `createdAt` | timestamp | no |  | The date and time the code review job was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the code review job was last updated, in UTC format. |

### CodeReviewJobTask

- Kind: structure
- Represents an individual security test task within a code review job. Each task targets a specific risk type and executes independently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | yes |  | The unique identifier of the task. |
| `codeReviewId` | string | no |  | The unique identifier of the code review associated with the task. |
| `codeReviewJobId` | string | no |  | The unique identifier of the code review job that contains the task. |
| `agentSpaceId` | string | no |  | The unique identifier of the agent space. |
| `title` | string | no |  | The title of the task. |
| `description` | string | no |  | A description of the task. |
| `categories` | list<[Category](shapes-1.md#category)> | no |  | The list of categories assigned to the task. |
| `riskType` | [RiskType](shapes-1.md#risktype) | no |  | The type of security risk the task is testing for. |
| `executionStatus` | [TaskExecutionStatus](shapes-2.md#taskexecutionstatus) | no |  | The current execution status of the task. |
| `logsLocation` | [LogLocation](shapes-1.md#loglocation) | no |  | The location of the task execution logs. |
| `createdAt` | timestamp | no |  | The date and time the task was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the task was last updated, in UTC format. |

### CodeReviewJobTaskSummary

- Kind: structure
- Contains summary information about a code review job task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | yes |  | The unique identifier of the task. |
| `codeReviewId` | string | no |  | The unique identifier of the code review associated with the task. |
| `codeReviewJobId` | string | no |  | The unique identifier of the code review job that contains the task. |
| `agentSpaceId` | string | no |  | The unique identifier of the agent space. |
| `title` | string | no |  | The title of the task. |
| `riskType` | [RiskType](shapes-1.md#risktype) | no |  | The type of security risk the task is testing for. |
| `executionStatus` | [TaskExecutionStatus](shapes-2.md#taskexecutionstatus) | no |  | The current execution status of the task. |
| `createdAt` | timestamp | no |  | The date and time the task was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the task was last updated, in UTC format. |

### Finding

- Kind: structure
- Represents a security finding discovered during a pentest job. A finding contains details about a vulnerability, including its risk level, confidence, and remediation status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | yes |  | The unique identifier of the finding. |
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space associated with the finding. |
| `pentestId` | string | no |  | The unique identifier of the pentest associated with the finding. |
| `pentestJobId` | string | no |  | The unique identifier of the pentest job that produced the finding. |
| `codeReviewId` | string | no |  | The unique identifier of the code review associated with the finding. |
| `codeReviewJobId` | string | no |  | The unique identifier of the code review job that produced the finding. |
| `taskId` | string | no |  | The unique identifier of the task that produced the finding. |
| `name` | string | no |  | The name of the finding. |
| `description` | string | no |  | A description of the finding. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | no |  | The current status of the finding. Valid values include ACTIVE, RESOLVED, ACCEPTED, and FALSE_POSITIVE. |
| `riskType` | string | no |  | The type of security risk identified by the finding. |
| `riskLevel` | [RiskLevel](shapes-1.md#risklevel) | no |  | The risk level of the finding. Valid values include UNKNOWN, INFORMATIONAL, LOW, MEDIUM, HIGH, and CRITICAL. |
| `riskScore` | string | no |  | The numerical risk score of the finding. |
| `reasoning` | string | no |  | The reasoning behind the finding, explaining why it was identified as a vulnerability. |
| `confidence` | [ConfidenceLevel](shapes-1.md#confidencelevel) | no |  | The confidence level of the finding. Valid values include FALSE_POSITIVE, UNCONFIRMED, LOW, MEDIUM, and HIGH. |
| `validationStatus` | [ValidationStatus](shapes-2.md#validationstatus) | no |  | The simulated validation status of the finding. Valid values are NOT_VALIDATED, VALIDATING, CONFIRMED, NOT_REPRODUCED, and VALIDATION_FAILED. |
| `attackScript` | string | no |  | The attack script used to reproduce the finding. |
| `remediationCode` | string | no |  | The suggested fix for the finding, describing the changes recommended to remediate the vulnerability, with example code or configuration. |
| `codeRemediationTask` | [CodeRemediationTask](shapes-1.md#coderemediationtask) | no |  | The code remediation task associated with the finding, if code remediation was initiated. |
| `lastUpdatedBy` | string | no |  | The identifier of the entity that last updated the finding. |
| `customerNote` | string | no |  | A customer-provided note on the finding. |
| `codeLocations` | list<[CodeLocation](shapes-1.md#codelocation)> | no |  | The file locations involved in the vulnerability, as reported by the code scanner. |
| `verificationScript` | [VerificationScript](shapes-2.md#verificationscript) | no |  | The verification script metadata for reproducing the finding, including download URL, instructions, and required environment variables. |
| `alignmentRationale` | string | no |  | The rationale provided by the alignment agent explaining how the finding was adjusted based on customer preferences. |
| `revalidationJobIds` | list<string> | no |  | The list of pentest job identifiers for revalidation jobs that retested this finding. |
| `originalFindingId` | string | no |  | The identifier of the original finding that this revalidation finding was produced from. |
| `linkedIssue` | [LinkedIssue](shapes-1.md#linkedissue) | no |  | The issue in a third-party issue tracker that this finding has been exported to. |
| `createdAt` | timestamp | no |  | The date and time the finding was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the finding was last updated, in UTC format. |

### FindingSummary

- Kind: structure
- Contains summary information about a security finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | yes |  | The unique identifier of the finding. |
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space associated with the finding. |
| `pentestId` | string | no |  | The unique identifier of the pentest associated with the finding. |
| `pentestJobId` | string | no |  | The unique identifier of the pentest job that produced the finding. |
| `codeReviewId` | string | no |  | The unique identifier of the code review associated with the finding. |
| `codeReviewJobId` | string | no |  | The unique identifier of the code review job that produced the finding. |
| `name` | string | no |  | The name of the finding. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | no |  | The current status of the finding. |
| `riskType` | string | no |  | The type of security risk identified by the finding. |
| `riskLevel` | [RiskLevel](shapes-1.md#risklevel) | no |  | The risk level of the finding. |
| `confidence` | [ConfidenceLevel](shapes-1.md#confidencelevel) | no |  | The confidence level of the finding. |
| `validationStatus` | [ValidationStatus](shapes-2.md#validationstatus) | no |  | The simulated validation status of the finding. |
| `createdAt` | timestamp | no |  | The date and time the finding was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the finding was last updated, in UTC format. |

### GitHubResourceCapabilities

- Kind: structure
- The capabilities enabled for a GitHub resource integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerFilterGroups` | list<[TriggerFilterGroup](shapes-2.md#triggerfiltergroup)> | no | length 1..5 | The filter groups that control which pull request events start an automatic code review when `leaveComments` is enabled. A review starts when any group matches. If you omit this, a review starts on `PULL_REQUEST_READY_FOR_REVIEW` events. |
| `leaveComments` | boolean | no |  | Indicates whether the integration can leave comments on pull requests. |
| `remediateCode` | boolean | no |  | Indicates whether the integration can create code remediation pull requests. |

### GitLabResourceCapabilities

- Kind: structure
- Capabilities for an integrated GitLab repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerFilterGroups` | list<[TriggerFilterGroup](shapes-2.md#triggerfiltergroup)> | no | length 1..5 | The filter groups that control which merge request events start an automatic code review when `leaveComments` is enabled. A review starts when any group matches. If you omit this, a review starts on `PULL_REQUEST_READY_FOR_REVIEW` events. |
| `leaveComments` | boolean | no |  | Whether to post code review comments on merge request discussions. |
| `remediateCode` | boolean | no |  | Whether to create merge requests with automated fixes. |

### IntegratedResourceInputItem

- Kind: structure
- Represents an input item for updating integrated resources, including the resource and its capabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resource` | [IntegratedResource](shapes-1.md#integratedresource) | yes |  | The integrated resource to update. |
| `capabilities` | [ProviderResourceCapabilities](shapes-2.md#providerresourcecapabilities) | no |  | The capabilities to enable for the integrated resource. |

### IntegratedResourceSummary

- Kind: structure
- Contains summary information about an integrated resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes |  | The unique identifier of the integration that provides access to the resource. |
| `resource` | [IntegratedResourceMetadata](shapes-1.md#integratedresourcemetadata) | yes |  | The metadata for the integrated resource. |
| `capabilities` | [ProviderResourceCapabilities](shapes-2.md#providerresourcecapabilities) | no |  | The capabilities enabled for the integrated resource. |

### MemberMetadata

- Kind: union
- Contains metadata about a member. This is a union type that contains member-type-specific metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `user` | [UserMetadata](shapes-2.md#usermetadata) | no |  | The user metadata for the member. |
| `group` | [GroupMetadata](shapes-1.md#groupmetadata) | no |  | The group metadata for the member. |

### MembershipConfig

- Kind: union
- The configuration for a membership. This is a union type that contains member-type-specific configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `user` | [UserConfig](shapes-2.md#userconfig) | no |  | The user configuration for the membership. |

### MembershipSummary

- Kind: structure
- Contains summary information about a membership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `membershipId` | string | yes |  | The unique identifier of the membership. |
| `applicationId` | string | yes |  | The unique identifier of the application. |
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space. |
| `memberType` | [MembershipType](shapes-1.md#membershiptype) | yes |  | The type of member. |
| `config` | [MembershipConfig](shapes-2.md#membershipconfig) | no |  | The configuration for the membership. |
| `metadata` | [MemberMetadata](shapes-2.md#membermetadata) | no |  | The metadata for the member. |
| `createdAt` | timestamp | yes |  | The date and time the membership was created, in UTC format. |
| `updatedAt` | timestamp | yes |  | The date and time the membership was last updated, in UTC format. |
| `createdBy` | string | yes |  | The identifier of the entity that created the membership. |
| `updatedBy` | string | yes |  | The identifier of the entity that last updated the membership. |

### Pentest

- Kind: structure
- Represents a pentest configuration that defines the parameters for security testing, including target assets, risk type exclusions, and infrastructure settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pentestId` | string | yes |  | The unique identifier of the pentest. |
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space that contains the pentest. |
| `title` | string | yes |  | The title of the pentest. |
| `assets` | [Assets](shapes-2.md#assets) | yes |  | The assets included in the pentest. |
| `excludeRiskTypes` | list<[RiskType](shapes-1.md#risktype)> | no |  | The list of risk types excluded from the pentest. |
| `serviceRole` | string | no |  | The IAM service role used for the pentest. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | no |  | The CloudWatch Logs configuration for the pentest. |
| `vpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | The VPC configuration for the pentest. |
| `networkTrafficConfig` | [NetworkTrafficConfig](shapes-1.md#networktrafficconfig) | no |  | The network traffic configuration for the pentest. |
| `codeRemediationStrategy` | [CodeRemediationStrategy](shapes-1.md#coderemediationstrategy) | no |  | The code remediation strategy for the pentest. |
| `cleanUpStrategy` | [CleanUpStrategy](shapes-1.md#cleanupstrategy) | no |  | Strategy for cleaning up resources after pentest job completion. |
| `disableManagedSkills` | list<[SkillType](shapes-2.md#skilltype)> | no |  | A list of managed skills to disable for this pentest. Valid values include FINDING_PERSONALIZATION and LOGIN_OPTIMIZATION. |
| `maxTaskHours` | double | no |  | The maximum number of billable task hours allowed for jobs started from this pentest. If a job reaches the configured limit, it is gracefully stopped. If not set, jobs run to completion with no budget cap. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | no |  | The destination for publishing scan reports to an integrated document provider. |
| `reportFilters` | [ReportFilters](shapes-2.md#reportfilters) | no |  | The report-generation filters applied when the report is exported. |
| `cicdConfiguration` | [CiCdConfiguration](shapes-1.md#cicdconfiguration) | no |  | The CI/CD pentesting configuration for this pentest. Present when the pentest is set up to run from a CI/CD pipeline. |
| `testScope` | [TestScope](shapes-2.md#testscope) | no |  |  |
| `createdAt` | timestamp | no |  | The date and time the pentest was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the pentest was last updated, in UTC format. |

### PentestJob

- Kind: structure
- Represents a pentest job, which is an execution instance of a pentest. A pentest job progresses through preflight, static analysis, pentest, and finalizing steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pentestJobId` | string | no |  | The unique identifier of the pentest job. |
| `pentestId` | string | no |  | The unique identifier of the pentest associated with the job. |
| `title` | string | no |  | The title of the pentest job. |
| `overview` | string | no |  | An overview of the pentest job results. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the pentest job. |
| `endpoints` | list<[Endpoint](shapes-1.md#endpoint)> | no |  | The list of endpoints being tested in the pentest job. |
| `actors` | list<[Actor](shapes-1.md#actor)> | no |  | The list of actors used during the pentest job. |
| `documents` | list<[DocumentInfo](shapes-1.md#documentinfo)> | no |  | The list of documents providing context for the pentest job. |
| `sourceCode` | list<[SourceCodeRepository](shapes-2.md#sourcecoderepository)> | no |  | The list of source code repositories analyzed during the pentest job. |
| `excludePaths` | list<[Endpoint](shapes-1.md#endpoint)> | no |  | The list of paths excluded from the pentest job. |
| `allowedDomains` | list<[Endpoint](shapes-1.md#endpoint)> | no |  | The list of domains allowed during the pentest job. |
| `excludeRiskTypes` | list<[RiskType](shapes-1.md#risktype)> | no |  | The list of risk types excluded from the pentest job. |
| `steps` | list<[Step](shapes-2.md#step)> | no |  | The list of steps in the pentest job execution. |
| `executionContext` | list<[ExecutionContext](shapes-1.md#executioncontext)> | no |  | The execution context messages for the pentest job. |
| `serviceRole` | string | no |  | The IAM service role used for the pentest job. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | no |  | The CloudWatch Logs configuration for the pentest job. |
| `vpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | The VPC configuration for the pentest job. |
| `networkTrafficConfig` | [NetworkTrafficConfig](shapes-1.md#networktrafficconfig) | no |  | The network traffic configuration for the pentest job. |
| `errorInformation` | [ErrorInformation](shapes-1.md#errorinformation) | no |  | Error information if the pentest job encountered an error. |
| `integratedRepositories` | list<[IntegratedRepository](shapes-1.md#integratedrepository)> | no |  | The list of integrated repositories associated with the pentest job. |
| `trustedCaCertificates` | list<[TrustedCaCertificate](shapes-2.md#trustedcacertificate)> | no |  | The trust anchors used to validate target endpoint TLS certificates during the pentest job. |
| `clientCertificates` | list<[ClientCertificate](shapes-1.md#clientcertificate)> | no | length ..10 | The client certificates for mutual TLS (mTLS) authentication to target hosts during the pentest job. |
| `codeRemediationStrategy` | [CodeRemediationStrategy](shapes-1.md#coderemediationstrategy) | no |  | The code remediation strategy for the pentest job. |
| `cleanUpStrategy` | [CleanUpStrategy](shapes-1.md#cleanupstrategy) | no |  | Strategy for cleaning up resources after pentest job completion. |
| `disableManagedSkills` | list<[SkillType](shapes-2.md#skilltype)> | no |  | A list of managed skills disabled for this pentest job. Valid values include FINDING_PERSONALIZATION and LOGIN_OPTIMIZATION. |
| `maxTaskHours` | double | no |  | The maximum number of billable task hours allowed for this pentest job. If the cumulative task hours reach this limit, the job is gracefully stopped. |
| `jobType` | [JobType](shapes-1.md#jobtype) | no |  | The type of the pentest job. Valid values are FULL, REVALIDATION, and CICD. |
| `selectedFindingIds` | list<string> | no |  | The list of finding identifiers selected for revalidation. Present only when jobType is REVALIDATION. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | no |  | The destination for publishing scan reports to an integrated document provider. |
| `reportUrl` | string | no |  | The URL to view this pentest job's findings report in the console. |
| `scopeResult` | [ScopeResult](shapes-1.md#scoperesult) | no |  | The scoping outcome for this CI/CD pentest job. Present only for jobs of type CICD. |
| `scopeChanges` | list<[ScopeChange](shapes-1.md#scopechange)> | no |  | The code changes that defined the scope of this CI/CD pentest job. Present only for jobs of type CICD. |
| `cicdConfiguration` | [CiCdConfiguration](shapes-1.md#cicdconfiguration) | no |  |  |
| `testScope` | [TestScope](shapes-2.md#testscope) | no |  |  |
| `version` | string | no |  | The version of the pentest job. The version increases each time the job is resumed. This value is absent for jobs created before versions were recorded. |
| `createdAt` | timestamp | no |  | The date and time the pentest job was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the pentest job was last updated, in UTC format. |

### PrivateConnectionMode

- Kind: union
- The configuration for a private connection. Specify either a service-managed or a self-managed mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceManaged` | [ServiceManagedInput](shapes-2.md#servicemanagedinput) | no |  | The configuration for a service-managed private connection, where the service manages the resource gateway lifecycle. |
| `selfManaged` | [SelfManagedInput](shapes-2.md#selfmanagedinput) | no |  | The configuration for a self-managed private connection, where you manage your own resource configuration. |

### ProviderResourceCapabilities

- Kind: union
- The capabilities for an integrated resource from a third-party provider. This is a union type that contains provider-specific capabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `github` | [GitHubResourceCapabilities](shapes-2.md#githubresourcecapabilities) | no |  | The GitHub-specific resource capabilities. |
| `gitlab` | [GitLabResourceCapabilities](shapes-2.md#gitlabresourcecapabilities) | no |  |  |
| `bitbucket` | [BitbucketResourceCapabilities](shapes-2.md#bitbucketresourcecapabilities) | no |  |  |
| `confluence` | [ConfluenceResourceCapabilities](shapes-1.md#confluenceresourcecapabilities) | no |  |  |
| `azureDevOps` | [AzureDevOpsResourceCapabilities](shapes-2.md#azuredevopsresourcecapabilities) | no |  | The Azure DevOps-specific resource capabilities. |
| `jira` | [JiraResourceCapabilities](shapes-1.md#jiraresourcecapabilities) | no |  | The Jira-specific resource capabilities. |

### ReportFilters

- Kind: structure
- The report-generation filters applied when a pentest or code review report is exported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `riskLevels` | list<[RiskLevel](shapes-1.md#risklevel)> | no | length ..50 | The severity levels to include in the report. |
| `confidenceLevels` | list<[ConfidenceLevel](shapes-1.md#confidencelevel)> | no | length ..50 | The confidence levels to include in the report. |
| `statuses` | list<[FindingStatus](shapes-1.md#findingstatus)> | no | length ..50 | The finding statuses to include in the report. |
| `riskTypes` | list<[RiskType](shapes-1.md#risktype)> | no | length ..50 | The risk types to include in the report. |
| `findingTypes` | list<string> | no | length ..50 | The finding types to include in the report. |
| `taskStatuses` | list<[TaskExecutionStatus](shapes-2.md#taskexecutionstatus)> | no | length ..50 | The task execution statuses to include in the report's task table. |
| `annotationNotes` | boolean | no |  | Whether to include reviewer annotation notes under each finding. |
| `complianceReport` | boolean | no |  | Whether to include the compliance-ready report additions. |

### SecurityRequirementSummary

- Kind: structure
- Contains summary information about a security requirement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `packId` | string | yes |  | The unique identifier of the pack containing the security requirement. |
| `name` | string | yes |  | The name of the security requirement. |
| `description` | string | yes |  | A description of the security requirement. |
| `createdAt` | timestamp | yes |  | The date and time the security requirement was created, in UTC format. |
| `updatedAt` | timestamp | yes |  | The date and time the security requirement was last updated, in UTC format. |

### SelfManagedInput

- Kind: structure
- The configuration for a self-managed private connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceConfigurationId` | string | yes |  | The identifier or ARN of the resource configuration. |
| `certificate` | string | no | sensitive | The certificate for the private connection. |

### ServiceManagedInput

- Kind: structure
- The configuration for a service-managed private connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostAddress` | string | yes |  | The IP address or DNS name of the target resource. |
| `vpcId` | string | yes |  | The VPC to create the service-managed resource gateway in. |
| `subnetIds` | list<string> | yes |  | The subnets that the service-managed resource gateway spans. |
| `securityGroupIds` | list<string> | no |  | The security groups to attach to the service-managed resource gateway. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type of the service-managed resource gateway. |
| `ipv4AddressesPerEni` | integer | no |  | The number of IPv4 addresses in each elastic network interface for the service-managed resource gateway. |
| `portRanges` | list<string> | no |  | The TCP port ranges that a consumer can use to access the resource. |
| `certificate` | string | no | sensitive | The certificate for the private connection. |
| `dnsResolution` | [ResourceConfigDnsResolution](shapes-1.md#resourceconfigdnsresolution) | no |  | The DNS resolution mode for the resource gateway. Defaults to PUBLIC when not set. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request exceeds a service quota. Review your current usage and request a quota increase if needed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### SkillType

- Kind: enum
- Type of managed skill that can be enabled or disabled for a pentest.

| Value | Description |
|---|---|
| `FINDING_PERSONALIZATION` | The finding personalization skill learns customer preferences from finding edits and aligns future findings accordingly. |
| `LOGIN_OPTIMIZATION` | The login optimization skill learns application login flows to improve authentication success across runs. |

### SourceCodeRepository

- Kind: structure
- Represents a source code repository used for security analysis during a pentest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Location` | string | no |  | The Amazon S3 location of the source code repository archive. |

### Step

- Kind: structure
- Represents a step in the pentest job execution pipeline. Steps include preflight, static analysis, pentest, and finalizing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [StepName](shapes-2.md#stepname) | no |  | The name of the step. Valid values include PREFLIGHT, STATIC_ANALYSIS, PENTEST, VALIDATION, and FINALIZING. |
| `status` | [StepStatus](shapes-2.md#stepstatus) | no |  | The current status of the step. |
| `createdAt` | timestamp | no |  | The date and time the step was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the step was last updated, in UTC format. |

### StepName

- Kind: enum
- Pentest job step names.

| Value | Description |
|---|---|
| `PREFLIGHT` | Pre-flight validation and setup step. |
| `STATIC_ANALYSIS` | Static code and network scan analysis step. |
| `PENTEST` | Active pentest step. |
| `FINALIZING` | Cleanup of infrastructure and resources created by the agent. |
| `VALIDATION` | Simulated validation step that dynamically confirms vulnerability exploitability. |

### StepStatus

- Kind: enum
- Pentest job step status.

| Value | Description |
|---|---|
| `NOT_STARTED` | Step has not started yet. |
| `IN_PROGRESS` | Step is currently running. |
| `COMPLETED` | Step completed successfully. |
| `FAILED` | Step failed during execution. |
| `STOPPED` | Step was stopped by the user. |

### StrideCategory

- Kind: enum
- STRIDE threat classification category.

| Value | Description |
|---|---|
| `SPOOFING` |  |
| `TAMPERING` |  |
| `REPUDIATION` |  |
| `INFORMATION_DISCLOSURE` |  |
| `DENIAL_OF_SERVICE` |  |
| `ELEVATION_OF_PRIVILEGE` |  |

### TargetDomain

- Kind: structure
- Represents a target domain registered for penetration testing. A target domain must be verified through DNS TXT or HTTP route verification before it can be used in pentests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | yes |  | The unique identifier of the target domain. |
| `domainName` | string | yes |  | The domain name of the target domain. |
| `verificationStatus` | [TargetDomainStatus](shapes-2.md#targetdomainstatus) | no |  | The current verification status of the target domain. |
| `verificationStatusReason` | string | no |  | The reason for the current target domain verification status. |
| `verificationDetails` | [VerificationDetails](shapes-2.md#verificationdetails) | no |  | The verification details for the target domain. |
| `createdAt` | timestamp | no |  | The date and time the target domain was created, in UTC format. |
| `verifiedAt` | timestamp | no |  | The date and time the target domain was verified, in UTC format. |

### TargetDomainStatus

- Kind: enum
- Verification status of a target domain.

| Value | Description |
|---|---|
| `PENDING` | Domain verification is pending. |
| `VERIFIED` | Domain ownership has been verified. |
| `FAILED` | Domain verification failed. |
| `UNREACHABLE` | Domain is unreachable for verification. |

### TargetDomainSummary

- Kind: structure
- Contains summary information about a target domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | yes |  | The unique identifier of the target domain. |
| `domainName` | string | yes |  | The domain name of the target domain. |
| `verificationStatus` | [TargetDomainStatus](shapes-2.md#targetdomainstatus) | no |  | The current verification status of the target domain. |

### Task

- Kind: structure
- Represents an individual security test task within a pentest job. Each task targets a specific risk type or endpoint and executes independently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | yes |  | The unique identifier of the task. |
| `pentestId` | string | no |  | The unique identifier of the pentest associated with the task. |
| `pentestJobId` | string | no |  | The unique identifier of the pentest job that contains the task. |
| `agentSpaceId` | string | no |  | The unique identifier of the agent space. |
| `title` | string | no |  | The title of the task. |
| `description` | string | no |  | A description of the task. |
| `categories` | list<[Category](shapes-1.md#category)> | no |  | The list of categories assigned to the task. |
| `riskType` | [RiskType](shapes-1.md#risktype) | no |  | The type of security risk the task is testing for. |
| `targetEndpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The target endpoint being tested by the task. |
| `executionStatus` | [TaskExecutionStatus](shapes-2.md#taskexecutionstatus) | no |  | The current execution status of the task. |
| `logsLocation` | [LogLocation](shapes-1.md#loglocation) | no |  | The location of the task execution logs. |
| `taskHours` | double | no |  | The number of active work hours consumed by the task during execution. |
| `createdAt` | timestamp | no |  | The date and time the task was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the task was last updated, in UTC format. |

### TaskExecutionStatus

- Kind: enum
- Execution status of a task.

| Value | Description |
|---|---|
| `IN_PROGRESS` | Task is currently running. |
| `ABORTED` | Task was aborted. |
| `COMPLETED` | Task completed successfully. |
| `INTERNAL_ERROR` | Task failed due to an internal error. |
| `FAILED` | Task failed during execution. |

### TaskSummary

- Kind: structure
- Contains summary information about a task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | yes |  | The unique identifier of the task. |
| `pentestId` | string | no |  | The unique identifier of the pentest associated with the task. |
| `pentestJobId` | string | no |  | The unique identifier of the pentest job that contains the task. |
| `agentSpaceId` | string | no |  | The unique identifier of the agent space. |
| `title` | string | no |  | The title of the task. |
| `riskType` | [RiskType](shapes-1.md#risktype) | no |  | The type of security risk the task is testing for. |
| `executionStatus` | [TaskExecutionStatus](shapes-2.md#taskexecutionstatus) | no |  | The current execution status of the task. |
| `taskHours` | double | no |  | The number of active work hours consumed by the task during execution. |
| `createdAt` | timestamp | no |  | The date and time the task was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the task was last updated, in UTC format. |

### TestScope

- Kind: structure
- The category of application a pentest targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [TestScopeType](shapes-2.md#testscopetype) | yes |  | The category of application under test. |

### TestScopeType

- Kind: enum
- The category of application a pentest targets.

| Value | Description |
|---|---|
| `WEB_APP` | A traditional web application. |
| `GENERATIVE_AI_APP` | A generative AI application. |

### Threat

- Kind: structure
- Represents a threat identified during threat modeling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `threatId` | string | no |  | The unique identifier of the threat. |
| `threatJobId` | string | no |  | The unique identifier of the threat model job that produced the threat. |
| `title` | string | no |  | A short title summarizing the threat. |
| `statement` | string | no |  | The natural-language threat statement. |
| `severity` | [ThreatSeverity](shapes-2.md#threatseverity) | no |  | The severity level of the threat. |
| `status` | [ThreatStatus](shapes-2.md#threatstatus) | no |  | The current status of the threat. |
| `comments` | string | no |  | Optional customer comment on the threat. |
| `threatSource` | string | no |  | The actor or origin of the threat. |
| `prerequisites` | string | no |  | The conditions required for the threat to be exploitable. |
| `threatAction` | string | no |  | What the threat source can do. |
| `threatImpact` | string | no |  | The direct consequence of the threat action. |
| `impactedGoal` | list<string> | no |  | The security goals affected by the threat. |
| `impactedAssets` | list<string> | no |  | The specific assets affected by the threat. |
| `anchor` | [ThreatAnchorShape](shapes-2.md#threatanchorshape) | no |  | The DFD element this threat is anchored to. |
| `evidence` | list<[ThreatEvidenceShape](shapes-2.md#threatevidenceshape)> | no |  | The source code files supporting the threat. |
| `stride` | list<[StrideCategory](shapes-2.md#stridecategory)> | no |  | The STRIDE categories applicable to this threat. |
| `recommendation` | string | no |  | The recommended mitigation guidance for this threat. |
| `createdBy` | [ThreatActor](shapes-2.md#threatactor) | no |  | Who created this threat. |
| `updatedBy` | [ThreatActor](shapes-2.md#threatactor) | no |  | Who last updated this threat. |
| `createdAt` | timestamp | no |  | The date and time the threat was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the threat was last updated, in UTC format. |

### ThreatActor

- Kind: enum
- Indicates whether a threat was created or updated by a customer or an agent.

| Value | Description |
|---|---|
| `CUSTOMER` | Threat was created or updated by a customer. |
| `AGENT` | Threat was created or updated by an agent. |

### ThreatAnchorShape

- Kind: structure
- DFD element that a threat is anchored to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kind` | string | no |  | The kind of DFD element. |
| `id` | string | no |  | The identifier of the DFD element. |
| `packageId` | string | no |  | The package identifier containing the DFD element. |

### ThreatEvidenceShape

- Kind: structure
- Source code file supporting a threat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `packageId` | string | no |  | The package identifier containing the evidence file. |
| `path` | string | no |  | The file path of the evidence. |

### ThreatModel

- Kind: structure
- Represents a threat model configuration that defines the parameters for automated threat analysis, including target assets and logging configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `threatModelId` | string | yes |  | The unique identifier of the threat model. |
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space that contains the threat model. |
| `title` | string | yes |  | The title of the threat model. |
| `description` | string | no |  | A description of the application or system being threat modeled. |
| `assets` | [Assets](shapes-2.md#assets) | yes |  | The assets included in the threat model. |
| `scopeDocs` | list<[DocumentInfo](shapes-1.md#documentinfo)> | no |  | The scoped documents for the agent to focus on during threat modeling. |
| `serviceRole` | string | no |  | The IAM service role used for the threat model. |
| `logConfig` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | no |  | The CloudWatch Logs configuration for the threat model. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | no |  | The destination for publishing scan reports to an integrated document provider. |
| `createdAt` | timestamp | no |  | The date and time the threat model was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the threat model was last updated, in UTC format. |

### ThreatModelJob

- Kind: structure
- Represents a threat model job, which is an execution instance of a threat model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `threatModelJobId` | string | no |  | The unique identifier of the threat model job. |
| `threatModelId` | string | no |  | The unique identifier of the threat model associated with the job. |
| `agentSpaceId` | string | no |  | The unique identifier of the agent space. |
| `title` | string | no |  | The title of the threat model job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the threat model job. |
| `createdAt` | timestamp | no |  | The date and time the threat model job was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the threat model job was last updated, in UTC format. |
| `executionStartTime` | timestamp | no |  | The date and time the threat model job execution started, in UTC format. |
| `executionEndTime` | timestamp | no |  | The date and time the threat model job execution ended, in UTC format. |
| `sourceCode` | list<[SourceCodeRepository](shapes-2.md#sourcecoderepository)> | no |  | The list of source code repositories used for threat modeling. |
| `integratedRepositories` | list<[IntegratedRepository](shapes-1.md#integratedrepository)> | no |  | The list of integrated repositories used for threat modeling. |
| `documents` | list<[DocumentInfo](shapes-1.md#documentinfo)> | no |  | The list of documents used for threat modeling. |
| `scopeDocs` | list<[DocumentInfo](shapes-1.md#documentinfo)> | no |  | The scoped documents for the agent to focus on during threat modeling. |
| `errorInformation` | [ErrorInformation](shapes-1.md#errorinformation) | no |  | Error information if the threat model job encountered an error. |
| `systemOverview` | string | no |  | The system overview generated during threat modeling. |
| `reportDestination` | [ReportDestination](shapes-1.md#reportdestination) | no |  | The destination for publishing scan reports to an integrated document provider. |

### ThreatModelJobSummary

- Kind: structure
- Contains summary information about a threat model job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `threatModelJobId` | string | yes |  | The unique identifier of the threat model job. |
| `threatModelId` | string | yes |  | The unique identifier of the threat model associated with the job. |
| `agentSpaceId` | string | no |  | The unique identifier of the agent space. |
| `title` | string | no |  | The title of the threat model job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the threat model job. |
| `createdAt` | timestamp | no |  | The date and time the threat model job was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the threat model job was last updated, in UTC format. |

### ThreatModelJobTask

- Kind: structure
- Represents an individual task within a threat model job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | yes |  | The unique identifier of the task. |
| `threatModelId` | string | no |  | The unique identifier of the threat model associated with the task. |
| `threatModelJobId` | string | no |  | The unique identifier of the threat model job that contains the task. |
| `agentSpaceId` | string | no |  | The unique identifier of the agent space. |
| `title` | string | no |  | The title of the task. |
| `description` | string | no |  | A description of the task. |
| `executionStatus` | [TaskExecutionStatus](shapes-2.md#taskexecutionstatus) | no |  | The current execution status of the task. |
| `logsLocation` | [LogLocation](shapes-1.md#loglocation) | no |  | The location of the task execution logs. |
| `createdAt` | timestamp | no |  | The date and time the task was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the task was last updated, in UTC format. |

### ThreatModelJobTaskSummary

- Kind: structure
- Contains summary information about a threat model job task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | yes |  | The unique identifier of the task. |
| `threatModelId` | string | no |  | The unique identifier of the threat model associated with the task. |
| `threatModelJobId` | string | no |  | The unique identifier of the threat model job that contains the task. |
| `agentSpaceId` | string | no |  | The unique identifier of the agent space. |
| `title` | string | no |  | The title of the task. |
| `executionStatus` | [TaskExecutionStatus](shapes-2.md#taskexecutionstatus) | no |  | The current execution status of the task. |
| `createdAt` | timestamp | no |  | The date and time the task was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the task was last updated, in UTC format. |

### ThreatModelSummary

- Kind: structure
- Contains summary information about a threat model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `threatModelId` | string | yes |  | The unique identifier of the threat model. |
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space that contains the threat model. |
| `title` | string | yes |  | The title of the threat model. |
| `createdAt` | timestamp | no |  | The date and time the threat model was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the threat model was last updated, in UTC format. |

### ThreatSeverity

- Kind: enum
- Severity level for a threat.

| Value | Description |
|---|---|
| `CRITICAL` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `INFO` |  |

### ThreatStatus

- Kind: enum
- Status of a threat.

| Value | Description |
|---|---|
| `OPEN` |  |
| `RESOLVED` |  |
| `DISMISSED` |  |

### ThreatSummary

- Kind: structure
- Contains summary information about a threat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `threatId` | string | no |  | The unique identifier of the threat. |
| `threatJobId` | string | no |  | The unique identifier of the threat model job that produced the threat. |
| `title` | string | no |  | A short title summarizing the threat. |
| `statement` | string | no |  | The natural-language threat statement. |
| `severity` | [ThreatSeverity](shapes-2.md#threatseverity) | no |  | The severity level of the threat. |
| `status` | [ThreatStatus](shapes-2.md#threatstatus) | no |  | The current status of the threat. |
| `stride` | list<[StrideCategory](shapes-2.md#stridecategory)> | no |  | The STRIDE categories applicable to this threat. |
| `createdBy` | [ThreatActor](shapes-2.md#threatactor) | no |  | Who created this threat. |
| `updatedBy` | [ThreatActor](shapes-2.md#threatactor) | no |  | Who last updated this threat. |
| `createdAt` | timestamp | no |  | The date and time the threat was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the threat was last updated, in UTC format. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |
| `serviceCode` | string | no |  | Service code for throttling limit. |
| `quotaCode` | string | no |  | Quota code for throttling limit. |

### TriggerEvent

- Kind: enum
- A pull request event that can start an automatic code review. For GitLab repositories, pull request refers to a merge request.

| Value | Description |
|---|---|
| `PULL_REQUEST_READY_FOR_REVIEW` | A pull request that isn't a draft is opened, updated, or marked ready for review. |
| `PULL_REQUEST_DRAFT` | A draft pull request is opened or updated. |
| `PULL_REQUEST_LABEL_ADDED` | A label is added to a pull request. A filter group that selects this event must include a `LABEL` filter with the `INCLUDE` match mode, and a review starts only when the added label matches it. |

### TriggerFilter

- Kind: structure
- A condition on a pull request value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [TriggerFilterType](shapes-2.md#triggerfiltertype) | yes |  | The pull request value to match. |
| `patterns` | list<string> | yes | length 1..20 | The regular expressions to match against the value. |
| `matchMode` | [TriggerFilterMatchMode](shapes-2.md#triggerfiltermatchmode) | no |  | Whether the value must match the patterns. The default is `INCLUDE`. |

### TriggerFilterGroup

- Kind: structure
- A set of conditions that start an automatic code review when they all pass. A filter group must include `events`, `filters`, or both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `events` | list<[TriggerEvent](shapes-2.md#triggerevent)> | no | length 1..10 | Passes when the pull request event is one of the listed events. If you omit this, the group matches `PULL_REQUEST_READY_FOR_REVIEW` and `PULL_REQUEST_DRAFT` events only. |
| `filters` | list<[TriggerFilter](shapes-2.md#triggerfilter)> | no | length 1..5 | Passes when every filter passes. If you omit this, the group matches its events on any target branch and with any labels. |

### TriggerFilterMatchMode

- Kind: enum
- Whether a filter's value must match its patterns.

| Value | Description |
|---|---|
| `INCLUDE` | The filter passes when a value fully matches at least one pattern. |
| `EXCLUDE` | The filter passes when no value fully matches any pattern. |

### TriggerFilterType

- Kind: enum
- A pull request value that a filter matches.

| Value | Description |
|---|---|
| `TARGET_BRANCH` | The name of the pull request's target branch, for example `main`. |
| `LABEL` | The labels on the pull request. |

### TrustedCaCertificate

- Kind: structure
- A trust anchor used when validating a target endpoint's TLS certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [CaCertificateSource](shapes-1.md#cacertificatesource) | yes |  | The source that Security Agent reads the certificate from. |

### UpdateSecurityRequirementEntry

- Kind: structure
- Contains the details for updating an existing security requirement within a pack. The name is an immutable identifier used to locate the requirement and cannot be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the security requirement to update. This is an immutable identifier and cannot be changed once the requirement is created. |
| `description` | string | no |  | The updated description of the security requirement. |
| `domain` | string | no |  | The updated security domain the requirement belongs to. |
| `evaluation` | string | no |  | The updated evaluation criteria used to assess compliance with this requirement. |
| `remediation` | string | no |  | The updated remediation steps when the requirement is not met. |

### UserConfig

- Kind: structure
- The configuration for a user membership, including the role assigned to the user within the agent space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | [UserRole](shapes-2.md#userrole) | no |  | The role assigned to the user. Currently, only MEMBER is supported. |

### UserMetadata

- Kind: structure
- Contains metadata about a user member, including the username and email address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `username` | string | yes |  | The username of the user. |
| `email` | string | yes |  | The email address of the user. |

### UserRole

- Kind: enum
- Role of a user member associated to an agent space.

| Value | Description |
|---|---|
| `MEMBER` | Default member role with standard permissions. |

### ValidationException

- Kind: structure (error, client)
- The input fails to satisfy the constraints specified by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A summary of the validation failure. |
| `fieldList` | list<[ValidationExceptionField](shapes-2.md#validationexceptionfield)> | no |  | A list of specific failures encountered during validation. |

### ValidationExceptionField

- Kind: structure
- Describes one specific validation failure for an input member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | A JSONPointer expression to the structure member whose value failed to satisfy the modeled constraint. |
| `message` | string | yes |  | A detailed description of the validation failure. |

### ValidationMode

- Kind: enum
- Mode of validation to perform on findings

| Value | Description |
|---|---|
| `DISABLED` |  |
| `SIMULATED` |  |

### ValidationStatus

- Kind: enum
- Per-finding sandbox validation status

| Value | Description |
|---|---|
| `CONFIRMED` |  |
| `NOT_REPRODUCED` |  |
| `VALIDATION_FAILED` |  |
| `VALIDATING` |  |
| `NOT_VALIDATED` |  |

### VerificationDetails

- Kind: structure
- Contains the verification details for a target domain, including the verification method and provider-specific details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `method` | [DomainVerificationMethod](shapes-1.md#domainverificationmethod) | no |  | The verification method used for the target domain. |
| `dnsTxt` | [DnsVerification](shapes-1.md#dnsverification) | no |  | The DNS TXT verification details. |
| `httpRoute` | [HttpVerification](shapes-1.md#httpverification) | no |  | The HTTP route verification details. |

### VerificationScript

- Kind: structure
- Contains metadata for a verification script that can be used to reproduce a security finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scriptType` | string | no |  | The type of script. Valid values are python and bash. |
| `scriptUrl` | string | no |  | URL to download the verification script. |
| `instructions` | string | no |  | Instructions for running the verification script, including prerequisites and how to interpret results. |
| `envVars` | list<[VerificationScriptEnvVar](shapes-2.md#verificationscriptenvvar)> | no |  | The list of environment variables required to run the verification script. |

### VerificationScriptEnvVar

- Kind: structure
- Represents an environment variable required to run a verification script.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the environment variable. |
| `value` | string | no |  | The value of the environment variable. |

### VpcConfig

- Kind: structure
- The VPC configuration for a pentest, specifying the VPC, security groups, and subnets to use during testing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcArn` | string | no |  | The Amazon Resource Name (ARN) or ID of the VPC. |
| `securityGroupArns` | list<string> | no |  | The Amazon Resource Names (ARNs) or IDs of the security groups for the VPC configuration. |
| `subnetArns` | list<string> | no |  | The Amazon Resource Names (ARNs) or IDs of the subnets for the VPC configuration. |

### WebhookAction

- Kind: enum
- The action to perform on an integration's webhook.

| Value | Description |
|---|---|
| `CREATE_IF_ABSENT` | Create the webhook if one does not already exist. Returns the payload URL and the signing secret. |
| `ROTATE` | Generate a new signing secret for the existing webhook, keeping the same payload URL. Returns the new secret. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

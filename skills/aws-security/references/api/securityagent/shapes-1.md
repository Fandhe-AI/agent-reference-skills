---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json
---

# AWS Security Agent data types (securityagent) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securityagent`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json#L3040-L3053 (shape `CiCdConfiguration`, lines 3040-3053 of the model file, verbatim):

```json
    "com.amazonaws.securityagent#CiCdConfiguration": {
      "type": "structure",
      "members": {
        "enabled": {
          "target": "smithy.api#Boolean",
          "traits": {
            "smithy.api#documentation": "<p>Whether CI/CD pentesting is enabled for this pentest.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The configuration that enables a pentest to run as part of a CI/CD pipeline, scoped to the code changes in each pipeline run.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |

### AccessType

- Kind: enum
- Defines the visibility level of provider resources. PRIVATE indicates restricted access, while PUBLIC indicates open access.

| Value | Description |
|---|---|
| `PRIVATE` | Resource is private and has restricted access. |
| `PUBLIC` | Resource is public and openly accessible. |

### Actor

- Kind: structure
- Represents an actor used during penetration testing. An actor defines a user or entity that interacts with the target application, including authentication credentials and target URIs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no |  | The unique identifier for the actor. |
| `uris` | list<string> | no |  | The list of URIs that the actor targets during testing. |
| `authentication` | [Authentication](shapes-1.md#authentication) | no |  | The authentication configuration for the actor. |
| `description` | string | no |  | A description of the actor. |
| `enableEmailMfa` | boolean | no |  | Whether email-based MFA is enabled for this actor. |
| `mfaForwardingAddress` | string | no | sensitive | Server-generated email forwarding address for receiving MFA codes. |

### ActorMessage

- Kind: structure
- A message received at an actor's server-generated email MFA address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sender` | string | no | sensitive | The address the message was sent from. |
| `subject` | string | no | sensitive | The subject line of the message. |
| `body` | string | no | sensitive | The plain-text body of the message, containing the MFA code or verification link. |
| `receivedAt` | timestamp | no |  | The time the message was received. |

### AgentSpaceSummary

- Kind: structure
- Contains summary information about an agent space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space. |
| `name` | string | yes |  | The name of the agent space. |
| `createdAt` | timestamp | no |  | The date and time the agent space was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the agent space was last updated, in UTC format. |

### ApplicationSummary

- Kind: structure
- Contains summary information about an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | yes |  | The unique identifier of the application. |
| `applicationName` | string | yes |  | The name of the application. |
| `domain` | string | yes |  | The domain associated with the application. |
| `defaultKmsKeyId` | string | no |  | The identifier of the default AWS KMS key used to encrypt data for the application. |

### Artifact

- Kind: structure
- Represents an artifact that provides context for security testing, such as documentation, diagrams, or configuration files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contents` | string | yes |  | The content of the artifact. |
| `type` | [ArtifactType](shapes-1.md#artifacttype) | yes |  | The file type of the artifact. |

### ArtifactMetadataItem

- Kind: structure
- Contains metadata about an artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space that contains the artifact. |
| `artifactId` | string | yes |  | The unique identifier of the artifact. |
| `fileName` | string | yes |  | The file name of the artifact. |
| `updatedAt` | timestamp | yes |  | The date and time the artifact was last updated, in UTC format. |

### ArtifactSummary

- Kind: structure
- Contains summary information about an artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `artifactId` | string | yes |  | The unique identifier of the artifact. |
| `fileName` | string | yes |  | The file name of the artifact. |
| `artifactType` | [ArtifactType](shapes-1.md#artifacttype) | yes |  | The file type of the artifact. |

### ArtifactType

- Kind: enum
- Supported file extension types for artifacts.

| Value | Description |
|---|---|
| `TXT` |  |
| `PNG` |  |
| `JPEG` |  |
| `MD` |  |
| `PDF` |  |
| `DOCX` |  |
| `DOC` |  |
| `JSON` |  |
| `YAML` |  |

### Authentication

- Kind: structure
- The authentication configuration for an actor, specifying the provider type and credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerType` | [AuthenticationProviderType](shapes-1.md#authenticationprovidertype) | no |  | The type of authentication provider. Valid values include SECRETS_MANAGER, AWS_LAMBDA, AWS_IAM_ROLE, and AWS_INTERNAL. |
| `value` | string | no |  | The authentication value, such as a secret ARN, Lambda function ARN, or IAM role ARN, depending on the provider type. |

### AuthenticationProviderType

- Kind: enum
- Type of authentication provider.

| Value | Description |
|---|---|
| `SECRETS_MANAGER` | Credentials stored in AWS Secrets Manager. |
| `AWS_LAMBDA` | Credentials retrieved via AWS Lambda function. |
| `AWS_IAM_ROLE` | Authentication using an AWS IAM role. |
| `AWS_INTERNAL` | Internal AWS authentication. |

### AzureDevOpsIntegrationInput

- Kind: structure
- Connection details for an Azure DevOps integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes |  | The OAuth 2.0 authorization code returned to your redirect URL after the connection is authorized. |
| `state` | string | yes |  | The CSRF state value returned by `InitiateProviderRegistration` and echoed back on the authorization redirect. |
| `organizationName` | string | yes |  | The name of the Azure DevOps organization to connect, for example `my-org`. |

### AzureDevOpsRepositoryMetadata

- Kind: structure
- Metadata for an integrated Azure DevOps repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `providerResourceId` | string | yes |  |  |
| `organization` | string | yes |  | The name of the Azure DevOps organization that owns the repository. |
| `project` | string | no |  | The name of the Azure DevOps project that contains the repository. |
| `projectId` | string | no |  | The GUID of the Azure DevOps project that contains the repository. |
| `accessType` | [AccessType](shapes-1.md#accesstype) | no |  |  |

### AzureDevOpsRepositoryResource

- Kind: structure
- An Azure DevOps repository integrated as a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `organization` | string | yes |  | The name of the Azure DevOps organization that owns the repository. |
| `project` | string | no |  | The name of the Azure DevOps project that contains the repository. |

### BatchCreateSecurityRequirementResult

- Kind: structure
- Contains information about a successfully created security requirement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `packId` | string | yes |  | The unique identifier of the pack containing the security requirement. |
| `name` | string | yes |  | The name of the security requirement. |
| `description` | string | yes |  | A description of the security requirement. |
| `domain` | string | yes |  | The security domain the requirement belongs to. |
| `evaluation` | string | yes |  | The evaluation criteria used to assess compliance with this requirement. |
| `remediation` | string | no |  | The recommended remediation steps when the requirement is not met. |
| `createdAt` | timestamp | yes |  | The date and time the security requirement was created, in UTC format. |
| `updatedAt` | timestamp | yes |  | The date and time the security requirement was last updated, in UTC format. |

### BatchDisassociateFindingIssueError

- Kind: structure
- A finding that failed to disassociate, with the cause of the failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | yes |  | The identifier of the finding that failed to disassociate. |
| `code` | [ErrorCode](shapes-1.md#errorcode) | yes |  | The machine-readable failure category. |
| `message` | string | yes | length ..300 | A customer-facing explanation of the failure. |

### BatchExportFindingError

- Kind: structure
- A finding whose issue could not be created, with the cause of the failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | yes |  | The identifier of the finding this error corresponds to. |
| `code` | [ErrorCode](shapes-1.md#errorcode) | yes |  | The machine-readable failure category. |
| `message` | string | yes | length ..300 | A customer-facing explanation of why the issue could not be created. |

### BatchExportFindingResult

- Kind: structure
- A finding whose issue was created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | yes |  | The identifier of the finding this result corresponds to. |
| `linkedIssue` | [LinkedIssue](shapes-1.md#linkedissue) | yes |  | The issue that was created for the finding. |

### BatchGetSecurityRequirementResult

- Kind: structure
- Contains information about a successfully retrieved security requirement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `packId` | string | yes |  | The unique identifier of the pack containing the security requirement. |
| `name` | string | yes |  | The name of the security requirement. |
| `description` | string | yes |  | A description of the security requirement. |
| `domain` | string | yes |  | The security domain the requirement belongs to. |
| `evaluation` | string | yes |  | The evaluation criteria used to assess compliance with this requirement. |
| `remediation` | string | no |  | The recommended remediation steps when the requirement is not met. |
| `createdAt` | timestamp | yes |  | The date and time the security requirement was created, in UTC format. |
| `updatedAt` | timestamp | yes |  | The date and time the security requirement was last updated, in UTC format. |

### BatchSecurityRequirementError

- Kind: structure
- Contains information about an error that occurred for a specific security requirement during a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `securityRequirementName` | string | yes |  | The name of the security requirement that caused the error. |
| `code` | string | yes |  | The error code. |
| `message` | string | yes |  | The error message. |

### BitbucketDataCenterIntegrationInput

- Kind: structure
- Connection details for a self-managed Bitbucket Data Center integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetUrl` | string | yes |  | The HTTPS URL of your Bitbucket Data Center instance, for example `https://bitbucket.example.com`. |
| `code` | string | yes |  | The OAuth 2.0 authorization code returned to your redirect URL after the connection is authorized. |
| `state` | string | yes |  | The CSRF state value returned by `InitiateProviderRegistration` and echoed back on the authorization redirect. |

### BitbucketIntegrationInput

- Kind: structure
- The configuration for creating a Bitbucket integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `installationId` | string | yes |  | The Atlassian installation identifier, available from the Atlassian administration console. |
| `workspace` | string | yes |  | The Bitbucket workspace slug that identifies the workspace to integrate, for example acme-corp. |
| `code` | string | yes |  | The OAuth 2.0 authorization code returned from the consent redirect. |
| `state` | string | yes |  | The CSRF state token echoed back from the OAuth redirect. |

### BitbucketRepositoryMetadata

- Kind: structure
- Metadata for an integrated Bitbucket repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `providerResourceId` | string | yes |  |  |
| `workspace` | string | yes |  | The workspace slug that owns the repository. |
| `accessType` | [AccessType](shapes-1.md#accesstype) | no |  |  |

### BitbucketRepositoryResource

- Kind: structure
- A Bitbucket repository integrated as a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `workspace` | string | yes |  | The workspace slug that owns the repository. |

### CaCertificateSource

- Kind: union
- The source of a trusted CA certificate. Exactly one member must be set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inlinePem` | string | no | length 1..8192; sensitive | A PEM-encoded X.509 certificate supplied inline. |
| `artifactId` | string | no |  | The artifact ID of an uploaded certificate file. |
| `s3Location` | string | no |  | The Amazon S3 location URI of a customer-staged certificate. |

### Category

- Kind: structure
- Represents a category assigned to a security testing task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the category. |
| `isPrimary` | boolean | no |  | Indicates whether this is the primary category for the task. |

### CiCdConfiguration

- Kind: structure
- The configuration that enables a pentest to run as part of a CI/CD pipeline, scoped to the code changes in each pipeline run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Whether CI/CD pentesting is enabled for this pentest. |

### CleanUpStrategy

- Kind: enum
- Strategy for handling resources created during a pentest.

| Value | Description |
|---|---|
| `BEST_EFFORT_DELETE` | Attempt to delete resources created during the pentest on a best-effort basis. |
| `RETAIN_ALL` | Retain all resources created during the pentest. |

### ClientCertificate

- Kind: structure
- A client certificate for mutual TLS (mTLS) authentication to target hosts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]*$` | A customer-chosen name for this client certificate, used in error messages and console display. |
| `secretArn` | string | yes |  | The ARN of the Secrets Manager secret containing the certificate and private key. |
| `origins` | list<string> | yes | length 1..10 | The origins (scheme://host[:port]) this certificate applies to. Paths are not supported. Each hostname can have at most one client certificate. |

### CloudWatchLog

- Kind: structure
- The Amazon CloudWatch Logs configuration for pentest job logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroup` | string | no |  | The name of the CloudWatch log group. |
| `logStream` | string | no |  | The name of the CloudWatch log stream. |

### CodeLocation

- Kind: structure
- Represents a location in source code associated with a security finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | string | yes |  | The absolute path to the file containing the code location. |
| `lineStart` | integer | no |  | The starting line number of the code location. |
| `lineEnd` | integer | no |  | The ending line number of the code location. |
| `label` | string | no |  | The role of this location in the vulnerability, such as source or sink. |

### CodeRemediationJobStatus

- Kind: enum
- Code remediation status for a particular repository.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `NO_CHANGE_REQUIRED` |  |
| `UNKNOWN` |  |

### CodeRemediationStrategy

- Kind: enum
- Strategy for automated code remediation.

| Value | Description |
|---|---|
| `AUTOMATIC` | Automatically generate code remediation for findings. |
| `DISABLED` | Code remediation is disabled. |

### CodeRemediationTask

- Kind: structure
- Represents a code remediation task that was initiated to fix a security finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [CodeRemediationTaskStatus](shapes-1.md#coderemediationtaskstatus) | yes |  | The current status of the overall code remediation task. |
| `statusReason` | string | no |  | The reason for the current status of the overall code remediation task. |
| `taskDetails` | list<[CodeRemediationTaskDetails](shapes-1.md#coderemediationtaskdetails)> | no |  | The list of details for a code remediation task, including repository names, status of code remediation for each associated repository, and generated code diff or pull request links. |

### CodeRemediationTaskDetails

- Kind: structure
- Contains details about a code remediation task, including links to the code diff and pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repoName` | string | no |  | The name of an associated repository where the remediation was applied. |
| `codeDiffLink` | string | no |  | The link to the code diff for the remediation. |
| `pullRequestLink` | string | no |  | The link to the pull request created for the remediation. |
| `status` | [CodeRemediationJobStatus](shapes-1.md#coderemediationjobstatus) | no |  | The current status of the code remediation task for the particular repository. |
| `statusCode` | string | no |  | A category classifier if a repository's code remediation fails. |
| `statusReason` | string | no |  | A descriptive reason when a repository's code remediation fails. |

### CodeRemediationTaskStatus

- Kind: enum
- Code remediation task status.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### CodeReviewJobSummary

- Kind: structure
- Contains summary information about a code review job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeReviewJobId` | string | yes |  | The unique identifier of the code review job. |
| `codeReviewId` | string | yes |  | The unique identifier of the code review associated with the job. |
| `title` | string | no |  | The title of the code review job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the code review job. |
| `createdAt` | timestamp | no |  | The date and time the code review job was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the code review job was last updated, in UTC format. |

### CodeReviewSettings

- Kind: structure
- The code review settings for an agent space, controlling which types of scanning are enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `controlsScanning` | boolean | yes |  | Indicates whether controls scanning is enabled for code reviews. |
| `generalPurposeScanning` | boolean | yes |  | Indicates whether general-purpose scanning is enabled for code reviews. |

### CodeReviewSummary

- Kind: structure
- Contains summary information about a code review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeReviewId` | string | yes |  | The unique identifier of the code review. |
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space that contains the code review. |
| `title` | string | yes |  | The title of the code review. |
| `createdAt` | timestamp | no |  | The date and time the code review was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the code review was last updated, in UTC format. |

### ConfidenceLevel

- Kind: enum
- Finding confidence level.

| Value | Description |
|---|---|
| `FALSE_POSITIVE` |  |
| `UNCONFIRMED` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be completed due to a conflict with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |

### ConfluenceDocumentMetadata

- Kind: structure
- Metadata for an integrated Confluence document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `providerResourceId` | string | yes |  |  |
| `spaceKey` | string | yes |  | The Confluence space key containing the document. |
| `pageId` | string | yes |  | The Confluence page identifier. |
| `title` | string | no |  | The display title of the Confluence page. |
| `spaceTitle` | string | no |  | The display title of the Confluence space. |

### ConfluenceDocumentResource

- Kind: structure
- A Confluence document (page) integrated as a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `spaceKey` | string | yes |  | The Confluence space key containing the document. |
| `pageId` | string | yes |  | The Confluence page identifier. |
| `title` | string | no |  | The display title of the Confluence page. |
| `spaceTitle` | string | no |  | The display title of the Confluence space. |

### ConfluenceIntegrationInput

- Kind: structure
- The configuration for creating a Confluence integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `installationId` | string | yes |  | The Atlassian installation identifier, available from the Atlassian administration console. |
| `code` | string | yes |  | The OAuth 2.0 authorization code returned from the consent redirect. |
| `state` | string | yes |  | The CSRF state token echoed back from the OAuth redirect. |
| `siteUrl` | string | yes |  | The Confluence Cloud site URL, for example https://mysite.atlassian.net. |

### ConfluenceResourceCapabilities

- Kind: structure
- Capabilities for an integrated Confluence space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fetchDocument` | boolean | no |  | Whether to fetch documents from this space. |
| `createDocument` | boolean | no |  | Whether to create documents in this space. |
| `updateDocument` | boolean | no |  | Whether to update documents in this space. |

### ContextType

- Kind: enum
- Category of execution context.

| Value | Description |
|---|---|
| `ERROR` | Error encountered during execution. |
| `CLIENT_ERROR` | Client-side error encountered during execution. |
| `WARNING` | Warning encountered during execution. |
| `INFO` | Informational message during execution. |

### CreateSecurityRequirementEntry

- Kind: structure
- Contains the details for a security requirement to create within a pack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the security requirement. |
| `description` | string | yes |  | A description of the security requirement. |
| `domain` | string | yes |  | The security domain the requirement belongs to. |
| `evaluation` | string | yes |  | The evaluation criteria used to assess compliance with this requirement. |
| `remediation` | string | no |  | The recommended remediation steps when the requirement is not met. |

### CustomHeader

- Kind: structure
- A custom HTTP header to include in network traffic during penetration testing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the custom header. |
| `value` | string | no |  | The value of the custom header. |

### DNSRecordType

- Kind: enum
- Type of DNS record.

| Value | Description |
|---|---|
| `TXT` | DNS TXT record. |

### DeleteCodeReviewFailure

- Kind: structure
- Contains information about a code review that failed to delete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeReviewId` | string | no |  | The unique identifier of the code review that failed to delete. |
| `reason` | string | no |  | The reason the code review failed to delete. |

### DeletePentestFailure

- Kind: structure
- Contains information about a pentest that failed to delete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pentestId` | string | no |  | The unique identifier of the pentest that failed to delete. |
| `reason` | string | no |  | The reason the pentest failed to delete. |

### DeleteThreatModelFailure

- Kind: structure
- Contains information about a threat model that failed to delete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `threatModelId` | string | no |  | The unique identifier of the threat model that failed to delete. |
| `reason` | string | no |  | The reason the threat model failed to delete. |

### DiffSource

- Kind: union
- Source of the diff for a differential code scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | no |  | S3 URI pointing to a unified diff file. The file must be in standard unified diff format and stored in an S3 bucket connected to your Agent Space. |

### DiscoveredEndpoint

- Kind: structure
- Represents an endpoint discovered during a pentest job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes |  | The URI of the discovered endpoint. |
| `pentestJobId` | string | yes |  | The unique identifier of the pentest job that discovered the endpoint. |
| `taskId` | string | yes |  | The unique identifier of the task that discovered the endpoint. |
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space associated with the discovered endpoint. |
| `evidence` | string | no |  | The evidence that led to the discovery of the endpoint. |
| `operation` | string | no |  | The HTTP operation associated with the discovered endpoint. |
| `description` | string | no |  | A description of the discovered endpoint. |

### DnsVerification

- Kind: structure
- Contains DNS verification details for a target domain, including the DNS record to create for domain ownership verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `token` | string | no |  | The verification token to include in the DNS record value. |
| `dnsRecordName` | string | no |  | The name of the DNS record to create for verification. |
| `dnsRecordType` | [DNSRecordType](shapes-1.md#dnsrecordtype) | no |  | The type of DNS record to create. Currently, only TXT is supported. |

### DocumentInfo

- Kind: structure
- Represents a document that provides context for security testing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Location` | string | no |  | The Amazon S3 location of the document. |
| `artifactId` | string | no |  | The unique identifier of the artifact associated with the document. |
| `integratedDocument` | [IntegratedDocument](shapes-1.md#integrateddocument) | no |  | A reference to a document in an integrated third-party provider. |

### DomainVerificationMethod

- Kind: enum
- Method used to verify domain ownership.

| Value | Description |
|---|---|
| `DNS_TXT` | Verify ownership via DNS TXT record. |
| `HTTP_ROUTE` | Verify ownership via HTTP route. |
| `PRIVATE_VPC` | Verify ownership via IP for private VPC pentests. |

### Endpoint

- Kind: structure
- Represents a target endpoint for penetration testing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | no |  | The URI of the endpoint. |

### ErrorCode

- Kind: enum
- Error code for pentest job failure.

| Value | Description |
|---|---|
| `CLIENT_ERROR` | Failure caused by a client-side error. |
| `INTERNAL_ERROR` | Failure caused by an internal error. |
| `STOPPED_BY_USER` | Pentest job was stopped by the user. |
| `PAUSED_BY_USER` | Pentest job was paused by the user. |

### ErrorInformation

- Kind: structure
- Contains error information for a pentest job that encountered an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [ErrorCode](shapes-1.md#errorcode) | no |  | The error code. Valid values include CLIENT_ERROR, INTERNAL_ERROR, and STOPPED_BY_USER. |
| `message` | string | no |  | A message describing the error. |

### ExecutionContext

- Kind: structure
- Contains contextual information about the execution of a pentest job, such as errors, warnings, or informational messages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contextType` | [ContextType](shapes-1.md#contexttype) | no |  | The type of context. Valid values include ERROR, CLIENT_ERROR, WARNING, and INFO. |
| `context` | string | no |  | The context message. |
| `timestamp` | timestamp | no |  | The date and time the context was recorded, in UTC format. |

### FindingStatus

- Kind: enum
- Finding status.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `RESOLVED` |  |
| `ACCEPTED` |  |
| `FALSE_POSITIVE` |  |

### GitHubIntegrationInput

- Kind: structure
- The input required to create a GitHub integration, including the OAuth authorization code and CSRF state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes |  | The OAuth authorization code received from GitHub. |
| `state` | string | yes |  | The CSRF state token for validating the OAuth flow. |
| `organizationName` | string | no |  | The name of the GitHub organization to integrate with. |
| `targetUrl` | string | no |  | The HTTPS URL of a self-hosted GitHub Enterprise Server instance. Omit this value for GitHub.com. |
| `installationId` | string | no |  | The installation identifier provided by GitHub Enterprise Server on the install callback. Required for GitHub Enterprise Server integrations and ignored for GitHub.com. |

### GitHubRepositoryMetadata

- Kind: structure
- Contains metadata about a GitHub repository that is integrated with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the GitHub repository. |
| `providerResourceId` | string | yes |  | The provider-specific resource identifier for the GitHub repository. |
| `owner` | string | yes |  | The owner of the GitHub repository. |
| `accessType` | [AccessType](shapes-1.md#accesstype) | no |  | The access type of the GitHub repository. Valid values are PRIVATE and PUBLIC. |

### GitHubRepositoryResource

- Kind: structure
- Represents a GitHub repository resource used in an integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the GitHub repository. |
| `owner` | string | yes |  | The owner of the GitHub repository. |

### GitLabIntegrationInput

- Kind: structure
- The configuration for creating a GitLab integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessToken` | string | yes | sensitive | The GitLab access token used to authenticate. This can be a personal access token or a group access token. |
| `targetUrl` | string | no |  | The HTTPS URL of a self-managed GitLab instance. Omit this value for GitLab SaaS (gitlab.com). |
| `tokenType` | [GitLabTokenType](shapes-1.md#gitlabtokentype) | yes |  | The type of GitLab access token provided in accessToken. |
| `groupId` | string | no |  | The identifier of the GitLab group. Required when tokenType is group and ignored for personal tokens. |

### GitLabRepositoryMetadata

- Kind: structure
- Metadata for an integrated GitLab repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `providerResourceId` | string | yes |  |  |
| `namespace` | string | yes |  | The namespace (group or user path) that owns the project. |
| `accessType` | [AccessType](shapes-1.md#accesstype) | no |  |  |

### GitLabRepositoryResource

- Kind: structure
- A GitLab repository integrated as a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `namespace` | string | yes |  | The namespace (group or user path) that owns the project. |

### GitLabTokenType

- Kind: enum
- The type of GitLab access token.

| Value | Description |
|---|---|
| `PERSONAL` |  |
| `GROUP` |  |

### GroupMetadata

- Kind: structure
- Contains metadata about an IAM Identity Center group member, including the group display name and description.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | no |  | The display name of the group. |
| `description` | string | no |  | The description of the group. |

### HttpVerification

- Kind: structure
- Contains HTTP route verification details for a target domain, including the route path and token to serve for domain ownership verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `token` | string | no |  | The verification token to serve at the specified route path. |
| `routePath` | string | no |  | The HTTP route path where the verification token must be served. |

### IdCConfiguration

- Kind: structure
- The IAM Identity Center configuration for an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idcApplicationArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM Identity Center application. |
| `idcInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM Identity Center instance. |

### ImportSource

- Kind: union
- The source from which to import security requirements. Currently supports document uploads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documents` | list<[SecurityRequirementArtifact](shapes-1.md#securityrequirementartifact)> | no |  | The list of documents to extract security requirements from. |

### IntegratedDocument

- Kind: structure
- A reference to a document in a third-party provider, such as a Confluence page linked via an integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes |  | The identifier of the integration that provides access to the document. |
| `resourceId` | string | yes |  | The provider-specific resource identifier for the document. |

### IntegratedRepository

- Kind: structure
- Represents a code repository that is integrated with the service through a third-party provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes |  | The unique identifier of the integration that provides access to the repository. |
| `providerResourceId` | string | yes |  | The provider-specific resource identifier for the repository. |
| `branch` | string | no |  | An optional override for the repository branch. |

### IntegratedResource

- Kind: union
- Represents an integrated resource from a third-party provider. This is a union type that contains provider-specific resource information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `githubRepository` | [GitHubRepositoryResource](shapes-1.md#githubrepositoryresource) | no |  | The GitHub repository resource information. |
| `gitlabRepository` | [GitLabRepositoryResource](shapes-1.md#gitlabrepositoryresource) | no |  |  |
| `bitbucketRepository` | [BitbucketRepositoryResource](shapes-1.md#bitbucketrepositoryresource) | no |  |  |
| `confluenceDocument` | [ConfluenceDocumentResource](shapes-1.md#confluencedocumentresource) | no |  |  |
| `azureDevOpsRepository` | [AzureDevOpsRepositoryResource](shapes-1.md#azuredevopsrepositoryresource) | no |  | The Azure DevOps repository resource information. |
| `jiraProject` | [JiraProjectResource](shapes-1.md#jiraprojectresource) | no |  | The Jira project resource information. |

### IntegratedResourceMetadata

- Kind: union
- Contains metadata about an integrated resource. This is a union type that contains provider-specific metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `githubRepository` | [GitHubRepositoryMetadata](shapes-1.md#githubrepositorymetadata) | no |  | The GitHub repository metadata. |
| `gitlabRepository` | [GitLabRepositoryMetadata](shapes-1.md#gitlabrepositorymetadata) | no |  |  |
| `bitbucketRepository` | [BitbucketRepositoryMetadata](shapes-1.md#bitbucketrepositorymetadata) | no |  |  |
| `confluenceDocument` | [ConfluenceDocumentMetadata](shapes-1.md#confluencedocumentmetadata) | no |  |  |
| `azureDevOpsRepository` | [AzureDevOpsRepositoryMetadata](shapes-1.md#azuredevopsrepositorymetadata) | no |  | The Azure DevOps repository metadata. |
| `jiraProject` | [JiraProjectMetadata](shapes-1.md#jiraprojectmetadata) | no |  | The Jira project metadata. |

### IntegrationFilter

- Kind: union
- A filter for listing integrations. This is a union type where you can filter by provider or provider type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provider` | [Provider](shapes-1.md#provider) | no |  | Filter integrations by provider. |
| `providerType` | [ProviderType](shapes-1.md#providertype) | no |  | Filter integrations by provider type. |

### IntegrationSummary

- Kind: structure
- Contains summary information about an integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes |  | The unique identifier of the integration. |
| `installationId` | string | yes |  | The installation identifier from the integration provider. |
| `provider` | [Provider](shapes-1.md#provider) | yes |  | The integration provider. |
| `providerType` | [ProviderType](shapes-1.md#providertype) | yes |  | The type of the integration provider. |
| `displayName` | string | yes |  | The display name of the integration. |
| `targetUrl` | string | no |  | The HTTPS URL of the customer self-hosted instance, such as a GitHub Enterprise Server or self-managed GitLab instance. This value is absent for SaaS integrations. |
| `webhookUrl` | string | no |  | The payload URL of the integration's webhook, once it has been created. The signing secret is never returned on a read. |
| `privateConnectionName` | string | no |  | The name of the private connection used to reach the integration's self-hosted instance over private networking, if one is configured. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred during the processing of your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |

### IpAddressType

- Kind: enum
- The IP address type of a resource gateway.

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |
| `DUAL_STACK` |  |

### IssueDestination

- Kind: structure
- The destination for filing findings as issues in an integrated issue tracker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes |  | The integration identifier for the issue-tracker provider. |
| `projectKey` | string | yes |  | The identifier of the project the issues are filed under. |

### JiraIntegrationInput

- Kind: structure
- The configuration for creating a Jira integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `installationId` | string | yes |  | The Atlassian installation identifier, available from the Atlassian administration console. |
| `code` | string | yes |  | The OAuth 2.0 authorization code returned from the consent redirect. |
| `state` | string | yes |  | The CSRF state token echoed back from the OAuth redirect. |
| `siteUrl` | string | yes | length 1..512; pattern `^https://[a-zA-Z0-9\-]+\.atlassian\.net$` | The Jira Cloud site URL, for example https://mysite.atlassian.net. |

### JiraProjectMetadata

- Kind: structure
- Contains metadata about a Jira project that is integrated with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `providerResourceId` | string | yes |  |  |
| `projectKey` | string | yes |  | The Jira project key, for example PROJ. |
| `projectId` | string | yes |  | The Jira project identifier. |
| `projectName` | string | no | length 1..255 | The display name of the Jira project. |

### JiraProjectResource

- Kind: structure
- Represents a Jira project resource used in an integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `projectKey` | string | yes |  | The Jira project key, for example PROJ. |
| `projectId` | string | yes |  | The Jira project identifier. |
| `projectName` | string | no | length 1..255 | The display name of the Jira project. |

### JiraResourceCapabilities

- Kind: structure
- Capabilities for an integrated Jira project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createIssue` | boolean | no |  | Whether to create issues in the integrated jira project. |
| `commentIssue` | boolean | no |  | Whether to post comments on issues in the integrated jira project. |

### JobStatus

- Kind: enum
- Status of a pentest job.

| Value | Description |
|---|---|
| `IN_PROGRESS` | Pentest job is currently running. |
| `STOPPING` | Pentest job is being stopped. |
| `STOPPED` | Pentest job was stopped by the user. |
| `PAUSING` | Pentest job is being paused. |
| `PAUSED` | Pentest job is paused. A paused job can be resumed from its last saved checkpoint within 7 days of the job's creation. |
| `FAILED` | Pentest job failed during execution. |
| `COMPLETED` | Pentest job completed successfully. |

### JobType

- Kind: enum
- The type of pentest job execution.

| Value | Description |
|---|---|
| `FULL` | A full pentest job that executes all phases including scanning, managed execution, and guided exploration. |
| `REVALIDATION` | A targeted revalidation job that retests specific findings to determine whether they are still exploitable. |
| `CICD` | A CI/CD pentest job that tests only the code changes in a single pipeline run, as determined by the scope changes supplied when the job is started. |

### LinkedIssue

- Kind: structure
- A reference to an issue created for a finding in a third-party issue tracker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provider` | [Provider](shapes-1.md#provider) | no |  | The issue-tracker provider. |
| `integrationId` | string | no |  | The integration identifier for the issue-tracker provider. |
| `projectKey` | string | no |  | The key of the project the issue belongs to. |
| `issueKey` | string | no |  | The issue key. |
| `issueId` | string | no |  | The stable numeric issue identifier. |
| `issueUrl` | string | no |  | The issue URL. |
| `siteUrl` | string | no |  | The Atlassian Cloud site URL. |

### ListSecurityRequirementPackFilter

- Kind: structure
- Filter criteria for listing security requirement packs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `managementType` | [ManagementType](shapes-1.md#managementtype) | no |  | Filter packs by management type. Valid values are AWS_MANAGED and CUSTOMER_MANAGED. |
| `status` | [SecurityRequirementPackStatus](shapes-1.md#securityrequirementpackstatus) | no |  | Filter packs by status. Valid values are ENABLED and DISABLED. |

### LogLocation

- Kind: structure
- The log location for a task, specifying where task execution logs are stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logType` | [LogType](shapes-1.md#logtype) | no |  | The type of log storage. Currently, only CLOUDWATCH is supported. |
| `cloudWatchLog` | [CloudWatchLog](shapes-1.md#cloudwatchlog) | no |  | The CloudWatch Logs location for the task logs. |

### LogType

- Kind: enum
- Type of log storage.

| Value | Description |
|---|---|
| `CLOUDWATCH` | Logs stored in CloudWatch. |

### ManagementType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_MANAGED` |  |
| `CUSTOMER_MANAGED` |  |

### MembershipType

- Kind: enum
- Type of membership.

| Value | Description |
|---|---|
| `USER` | Human user member. |
| `GROUP` | IAM Identity Center group member. All members of the group have access to the agent space. |

### MembershipTypeFilter

- Kind: enum
- Filter for member type in list operations.

| Value | Description |
|---|---|
| `USER` | Show only user members. |
| `GROUP` | Show only group members. |
| `ALL` | Show all member types. |

### NetworkTrafficConfig

- Kind: structure
- The network traffic configuration for a pentest, including custom headers and traffic rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rules` | list<[NetworkTrafficRule](shapes-1.md#networktrafficrule)> | no |  | The list of network traffic rules that control which URLs are allowed or denied during testing. |
| `customHeaders` | list<[CustomHeader](shapes-1.md#customheader)> | no |  | The list of custom HTTP headers to include in network traffic during testing. |

### NetworkTrafficRule

- Kind: structure
- A rule that controls network traffic during penetration testing by allowing or denying traffic to specific URL patterns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `effect` | [NetworkTrafficRuleEffect](shapes-1.md#networktrafficruleeffect) | no |  | The effect of the rule. Valid values are ALLOW and DENY. |
| `pattern` | string | no |  | The URL pattern to match for the rule. |
| `networkTrafficRuleType` | [NetworkTrafficRuleType](shapes-1.md#networktrafficruletype) | no |  | The type of the network traffic rule. Currently, only URL is supported. |

### NetworkTrafficRuleEffect

- Kind: enum
- Effect of a network traffic rule.

| Value | Description |
|---|---|
| `ALLOW` | Allow matching traffic. |
| `DENY` | Deny matching traffic. |

### NetworkTrafficRuleType

- Kind: enum
- Type of network traffic rule.

| Value | Description |
|---|---|
| `URL` | URL-based traffic rule. |

### PentestJobSummary

- Kind: structure
- Contains summary information about a pentest job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pentestJobId` | string | yes |  | The unique identifier of the pentest job. |
| `pentestId` | string | yes |  | The unique identifier of the pentest associated with the job. |
| `title` | string | no |  | The title of the pentest job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the pentest job. |
| `createdAt` | timestamp | no |  | The date and time the pentest job was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the pentest job was last updated, in UTC format. |
| `jobType` | [JobType](shapes-1.md#jobtype) | no |  | The type of the pentest job. Valid values are FULL, REVALIDATION, and CICD. |
| `reportUrl` | string | no |  | The URL to view this pentest job's findings report in the console. |
| `version` | string | no |  | The version of the pentest job. The version increases each time the job is resumed. This value is absent for jobs created before versions were recorded. |

### PentestSummary

- Kind: structure
- Contains summary information about a pentest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pentestId` | string | yes |  | The unique identifier of the pentest. |
| `agentSpaceId` | string | yes |  | The unique identifier of the agent space that contains the pentest. |
| `title` | string | yes |  | The title of the pentest. |
| `createdAt` | timestamp | no |  | The date and time the pentest was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the pentest was last updated, in UTC format. |

### PrivateConnectionStatus

- Kind: enum
- The status of a private connection.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |

### PrivateConnectionSummary

- Kind: structure
- Summarizes a private connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the private connection. |
| `type` | [PrivateConnectionType](shapes-1.md#privateconnectiontype) | yes |  | The type of the private connection, indicating whether it is service-managed or self-managed. |
| `status` | [PrivateConnectionStatus](shapes-1.md#privateconnectionstatus) | yes |  | The current status of the private connection. |
| `resourceGatewayId` | string | no |  | The identifier or ARN of the VPC Lattice resource gateway. |
| `hostAddress` | string | no |  | The IP address or DNS name of the target resource. |
| `vpcId` | string | no |  | The identifier of the VPC the resource gateway is created in. |
| `resourceConfigurationId` | string | no |  | The identifier or ARN of the VPC Lattice resource configuration. |
| `certificateExpiryTime` | timestamp | no |  | The date and time the connection's certificate expires, in UTC format. |
| `dnsResolution` | [ResourceConfigDnsResolution](shapes-1.md#resourceconfigdnsresolution) | no |  | The DNS resolution mode for the resource gateway. |
| `failureMessage` | string | no |  | A message describing why the private connection entered a failed state, if applicable. |
| `tags` | map<string, string> | no |  | The tags attached to the private connection. |

### PrivateConnectionType

- Kind: enum
- The type of a private connection, indicating whether it is service-managed or self-managed.

| Value | Description |
|---|---|
| `SERVICE_MANAGED` |  |
| `SELF_MANAGED` |  |

### Provider

- Kind: enum
- Third-party provider type.

| Value | Description |
|---|---|
| `GITHUB` |  |
| `GITLAB` |  |
| `BITBUCKET` |  |
| `CONFLUENCE` |  |
| `AZURE_DEVOPS` |  |
| `JIRA` |  |

### ProviderInput

- Kind: union
- The provider-specific input for creating an integration. This is a union type that contains provider-specific configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `github` | [GitHubIntegrationInput](shapes-1.md#githubintegrationinput) | no |  | The GitHub-specific input for creating an integration. |
| `gitlab` | [GitLabIntegrationInput](shapes-1.md#gitlabintegrationinput) | no |  | The configuration for a GitLab integration. |
| `bitbucket` | [BitbucketIntegrationInput](shapes-1.md#bitbucketintegrationinput) | no |  | The configuration for a Bitbucket integration. |
| `confluence` | [ConfluenceIntegrationInput](shapes-1.md#confluenceintegrationinput) | no |  | The configuration for a Confluence integration. |
| `azureDevOps` | [AzureDevOpsIntegrationInput](shapes-1.md#azuredevopsintegrationinput) | no |  | The Azure DevOps-specific input for creating an integration. |
| `bitbucketDataCenter` | [BitbucketDataCenterIntegrationInput](shapes-1.md#bitbucketdatacenterintegrationinput) | no |  | The Bitbucket Data Center-specific input for creating an integration. |
| `jira` | [JiraIntegrationInput](shapes-1.md#jiraintegrationinput) | no |  | The configuration for a Jira integration. |

### ProviderType

- Kind: enum
- Type of provider integration.

| Value | Description |
|---|---|
| `SOURCE_CODE` |  |
| `DOCUMENTATION` |  |
| `ISSUE_TRACKING` |  |

### ReportDestination

- Kind: structure
- Destination for publishing scan reports to an integrated document provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes |  | The integration identifier for the document provider. |
| `containerId` | string | yes |  | The container identifier where the report will be published. |
| `parentId` | string | no |  | The parent document identifier under which the report will be created. |
| `documentId` | string | no |  | The existing document identifier to update instead of creating a new document. |

### ResourceConfigDnsResolution

- Kind: enum
- The DNS resolution mode for a resource gateway.

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `IN_VPC` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found. Verify that the resource identifier is correct and that the resource exists in the specified agent space or account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Error description. |

### ResourceType

- Kind: enum
- Type of resource.

| Value | Description |
|---|---|
| `CODE_REPOSITORY` |  |
| `DOCUMENT` |  |
| `PROJECT` |  |

### RiskLevel

- Kind: enum
- Risk severity level.

| Value | Description |
|---|---|
| `UNKNOWN` |  |
| `INFORMATIONAL` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `CRITICAL` |  |

### RiskType

- Kind: enum
- Type of security risk.

| Value | Description |
|---|---|
| `CROSS_SITE_SCRIPTING` | Cross-site scripting vulnerability. |
| `DEFAULT_CREDENTIALS` | Default or weak credentials detected. |
| `INSECURE_DIRECT_OBJECT_REFERENCE` | Insecure direct object reference vulnerability. |
| `PRIVILEGE_ESCALATION` | Privilege escalation vulnerability. |
| `SERVER_SIDE_TEMPLATE_INJECTION` | Server-side template injection vulnerability. |
| `COMMAND_INJECTION` | Command injection vulnerability. |
| `CODE_INJECTION` | Code injection vulnerability. |
| `SQL_INJECTION` | SQL injection vulnerability. |
| `ARBITRARY_FILE_UPLOAD` | Arbitrary file upload vulnerability. |
| `INSECURE_DESERIALIZATION` | Insecure deserialization vulnerability. |
| `LOCAL_FILE_INCLUSION` | Local file inclusion vulnerability. |
| `INFORMATION_DISCLOSURE` | Information disclosure vulnerability. |
| `PATH_TRAVERSAL` | Path traversal vulnerability. |
| `SERVER_SIDE_REQUEST_FORGERY` | Server-side request forgery vulnerability. |
| `JSON_WEB_TOKEN_VULNERABILITIES` | JSON Web Token vulnerability. |
| `XML_EXTERNAL_ENTITY` | XML external entity vulnerability. |
| `FILE_DELETION` | File deletion vulnerability. |
| `OTHER` | Other risk type not covered by specific categories. |
| `GRAPHQL_VULNERABILITIES` | GraphQL-specific vulnerability. |
| `BUSINESS_LOGIC_VULNERABILITIES` | Business logic vulnerability. |
| `CRYPTOGRAPHIC_VULNERABILITIES` | Cryptographic vulnerability. |
| `DENIAL_OF_SERVICE` | Denial of service vulnerability. |
| `FILE_ACCESS` | Unauthorized file access vulnerability. |
| `FILE_CREATION` | Unauthorized file creation vulnerability. |
| `DATABASE_MODIFICATION` | Unauthorized database modification. |
| `DATABASE_ACCESS` | Unauthorized database access. |
| `OUTBOUND_SERVICE_REQUEST` | Outbound service request vulnerability. |
| `UNKNOWN` | Unknown risk type. |

### ScopeChange

- Kind: structure
- A code change in a CI/CD pipeline run that defines what a CI/CD pentest job tests. Each scope change identifies an integrated repository and the commit range for the change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes |  | The identifier of the integration for the source-code provider that hosts the repository. |
| `providerResourceId` | string | yes |  | The provider-specific identifier of the repository the change belongs to. |
| `baseCommitSha` | string | no |  | The commit SHA that the change is compared against. When omitted, the change is evaluated against the head commit alone. |
| `headCommitSha` | string | yes |  | The commit SHA at the tip of the change to be tested. |
| `triggerRunId` | string | no |  | The identifier of the CI/CD pipeline run that triggered this pentest job. |

### ScopeDecision

- Kind: enum
- The scoping decision for a CI/CD pentest job, indicating whether the supplied code changes are tested.

| Value | Description |
|---|---|
| `IN_SCOPE` | The code changes are in scope and are tested by the pentest job. |
| `SCOPED_OUT` | The code changes are out of scope and are not tested. No pentest is run for the changes. |
| `SCOPE_CONFLICT` | The code changes could not be conclusively scoped because of a conflict in the scoping inputs. |

### ScopeResult

- Kind: structure
- The outcome of scoping a CI/CD pentest job's code changes, including the decision and the reason for it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `decision` | [ScopeDecision](shapes-1.md#scopedecision) | yes |  | The scoping decision for the job's code changes. |
| `reason` | string | yes |  | A human-readable explanation of the scoping decision. |

### SecurityRequirementArtifact

- Kind: structure
- A document used as source material for importing security requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The file name of the document. |
| `format` | [SecurityRequirementArtifactFormat](shapes-1.md#securityrequirementartifactformat) | yes |  | The format of the document. Valid values are MD, PDF, TXT, DOCX, and DOC. |
| `content` | blob | yes | sensitive | The binary content of the document. |

### SecurityRequirementArtifactFormat

- Kind: enum

| Value | Description |
|---|---|
| `MD` |  |
| `PDF` |  |
| `TXT` |  |
| `DOCX` |  |
| `DOC` |  |

### SecurityRequirementPackImportStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETED` |  |

### SecurityRequirementPackStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### SecurityRequirementPackSummary

- Kind: structure
- Contains summary information about a security requirement pack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `packId` | string | yes |  | The unique identifier of the security requirement pack. |
| `name` | string | yes |  | The name of the security requirement pack. |
| `description` | string | no |  | A description of the security requirement pack. |
| `vendorName` | string | no |  | The vendor name for AWS managed packs. |
| `managementType` | [ManagementType](shapes-1.md#managementtype) | yes |  | The management type of the pack. |
| `status` | [SecurityRequirementPackStatus](shapes-1.md#securityrequirementpackstatus) | yes |  | The status of the security requirement pack. |
| `createdAt` | timestamp | yes |  | The date and time the security requirement pack was created, in UTC format. |
| `updatedAt` | timestamp | yes |  | The date and time the security requirement pack was last updated, in UTC format. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

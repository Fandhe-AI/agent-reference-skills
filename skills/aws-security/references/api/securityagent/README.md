# AWS Security Agent API (securityagent)

| Name | Description | Path |
|---|---|---|
| `AddArtifact` | Uploads an artifact to an agent space. | [operations-1.md](operations-1.md#addartifact) |
| `BatchCreateSecurityRequirements` | Batch creates security requirements in a customer managed pack. | [operations-1.md](operations-1.md#batchcreatesecurityrequirements) |
| `BatchDeleteCodeReviews` | Deletes one or more code reviews from an agent space. | [operations-1.md](operations-1.md#batchdeletecodereviews) |
| `BatchDeletePentests` | Deletes one or more pentests from an agent space. | [operations-1.md](operations-1.md#batchdeletepentests) |
| `BatchDeleteSecurityRequirements` | Batch deletes security requirements from a customer managed pack. | [operations-1.md](operations-1.md#batchdeletesecurityrequirements) |
| `BatchDeleteThreatModels` | Deletes one or more threat models from an agent space. | [operations-1.md](operations-1.md#batchdeletethreatmodels) |
| `BatchDisassociateFindingIssue` | Disassociates a batch of findings from their linked issues. | [operations-1.md](operations-1.md#batchdisassociatefindingissue) |
| `BatchExportFindings` | Exports a batch of findings to the connected issue tracker as issues. | [operations-1.md](operations-1.md#batchexportfindings) |
| `BatchGetAgentSpaces` | Retrieves information about one or more agent spaces. | [operations-1.md](operations-1.md#batchgetagentspaces) |
| `BatchGetArtifactMetadata` | Retrieves metadata for one or more artifacts in an agent space. | [operations-1.md](operations-1.md#batchgetartifactmetadata) |
| `BatchGetCodeReviewJobTasks` | Retrieves information about one or more tasks within a code review job. | [operations-1.md](operations-1.md#batchgetcodereviewjobtasks) |
| `BatchGetCodeReviewJobs` | Retrieves information about one or more code review jobs in an agent space. | [operations-1.md](operations-1.md#batchgetcodereviewjobs) |
| `BatchGetCodeReviews` | Retrieves information about one or more code reviews in an agent space. | [operations-1.md](operations-1.md#batchgetcodereviews) |
| `BatchGetFindings` | Retrieves information about one or more security findings in an agent space. | [operations-1.md](operations-1.md#batchgetfindings) |
| `BatchGetPentestJobTasks` | Retrieves information about one or more tasks within a pentest job. | [operations-1.md](operations-1.md#batchgetpentestjobtasks) |
| `BatchGetPentestJobs` | Retrieves information about one or more pentest jobs in an agent space. | [operations-1.md](operations-1.md#batchgetpentestjobs) |
| `BatchGetPentests` | Retrieves information about one or more pentests in an agent space. | [operations-1.md](operations-1.md#batchgetpentests) |
| `BatchGetSecurityRequirements` | Batch retrieves security requirements from a pack. | [operations-1.md](operations-1.md#batchgetsecurityrequirements) |
| `BatchGetTargetDomains` | Retrieves information about one or more target domains. | [operations-1.md](operations-1.md#batchgettargetdomains) |
| `BatchGetThreatModelJobTasks` | Retrieves information about one or more tasks within a threat model job. | [operations-1.md](operations-1.md#batchgetthreatmodeljobtasks) |
| `BatchGetThreatModelJobs` | Retrieves information about one or more threat model jobs in an agent space. | [operations-1.md](operations-1.md#batchgetthreatmodeljobs) |
| `BatchGetThreatModels` | Retrieves information about one or more threat models in an agent space. | [operations-1.md](operations-1.md#batchgetthreatmodels) |
| `BatchGetThreats` | Retrieves information about one or more threats. | [operations-1.md](operations-1.md#batchgetthreats) |
| `BatchUpdateSecurityRequirements` | Batch updates security requirements within a customer managed pack. | [operations-1.md](operations-1.md#batchupdatesecurityrequirements) |
| `CreateAgentSpace` | Creates a new agent space. | [operations-1.md](operations-1.md#createagentspace) |
| `CreateApplication` | Creates a new application. | [operations-1.md](operations-1.md#createapplication) |
| `CreateCodeReview` | Creates a new code review configuration in an agent space. | [operations-1.md](operations-1.md#createcodereview) |
| `CreateIntegration` | Creates a new integration with a third-party provider, such as GitHub, for code review and remediation. | [operations-1.md](operations-1.md#createintegration) |
| `CreateMembership` | Creates a new membership, granting a user or group access to an agent space within an application. | [operations-1.md](operations-1.md#createmembership) |
| `CreatePentest` | Creates a new pentest configuration in an agent space. | [operations-1.md](operations-1.md#createpentest) |
| `CreatePrivateConnection` | Creates a private connection for reaching a self-hosted provider instance over private networking using Amazon VPC ... | [operations-1.md](operations-1.md#createprivateconnection) |
| `CreateSecurityRequirementPack` | Creates a customer managed security requirement pack. | [operations-1.md](operations-1.md#createsecurityrequirementpack) |
| `CreateTargetDomain` | Creates a new target domain for penetration testing. | [operations-1.md](operations-1.md#createtargetdomain) |
| `CreateThreat` | Creates a new threat under a threat model job. | [operations-1.md](operations-1.md#createthreat) |
| `CreateThreatModel` | Creates a new threat model configuration in an agent space. | [operations-1.md](operations-1.md#createthreatmodel) |
| `DeleteAgentSpace` | Deletes an agent space and all of its associated resources, including pentests, findings, and artifacts. | [operations-1.md](operations-1.md#deleteagentspace) |
| `DeleteApplication` | Deletes an application and its associated configuration, including IAM Identity Center settings. | [operations-1.md](operations-1.md#deleteapplication) |
| `DeleteArtifact` | Deletes an artifact from an agent space. | [operations-1.md](operations-1.md#deleteartifact) |
| `DeleteIntegration` | Deletes an integration with a third-party provider. | [operations-1.md](operations-1.md#deleteintegration) |
| `DeleteMembership` | Deletes a membership, revoking a user's or group's access to an agent space. | [operations-1.md](operations-1.md#deletemembership) |
| `DeletePrivateConnection` | Deletes a private connection. | [operations-1.md](operations-1.md#deleteprivateconnection) |
| `DeleteSecurityRequirementPack` | Deletes a customer managed security requirement pack and all its associated security requirements. | [operations-1.md](operations-1.md#deletesecurityrequirementpack) |
| `DeleteTargetDomain` | Deletes a target domain registration. | [operations-1.md](operations-1.md#deletetargetdomain) |
| `DescribePrivateConnection` | Retrieves the details of a private connection. | [operations-1.md](operations-1.md#describeprivateconnection) |
| `GetApplication` | Retrieves information about an application. | [operations-1.md](operations-1.md#getapplication) |
| `GetArtifact` | Retrieves an artifact from an agent space. | [operations-1.md](operations-1.md#getartifact) |
| `GetIntegration` | Retrieves information about an integration. | [operations-1.md](operations-1.md#getintegration) |
| `GetSecurityRequirementPack` | Retrieves information about a security requirement pack. | [operations-1.md](operations-1.md#getsecurityrequirementpack) |
| `ImportSecurityRequirements` | Imports security requirements from uploaded documents into a customer managed security requirement pack. | [operations-1.md](operations-1.md#importsecurityrequirements) |
| `InitiateProviderRegistration` | Initiates the OAuth registration flow with a third-party provider. | [operations-1.md](operations-1.md#initiateproviderregistration) |
| `ListActorMessages` | Returns a paginated list of the email MFA messages received for an actor at its server-generated email address, most ... | [operations-1.md](operations-1.md#listactormessages) |
| `ListAgentSpaces` | Returns a paginated list of agent space summaries in your account. | [operations-1.md](operations-1.md#listagentspaces) |
| `ListApplications` | Returns a paginated list of application summaries in your account. | [operations-1.md](operations-1.md#listapplications) |
| `ListArtifacts` | Returns a paginated list of artifact summaries for the specified agent space. | [operations-1.md](operations-1.md#listartifacts) |
| `ListCodeReviewJobTasks` | Returns a paginated list of task summaries for the specified code review job, optionally filtered by step name or ... | [operations-1.md](operations-1.md#listcodereviewjobtasks) |
| `ListCodeReviewJobsForCodeReview` | Returns a paginated list of code review job summaries for the specified code review configuration. | [operations-1.md](operations-1.md#listcodereviewjobsforcodereview) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `securityagent`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `securityagent`. | [shapes-2.md](shapes-2.md) |

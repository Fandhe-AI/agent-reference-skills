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
| `ListCodeReviews` | Returns a paginated list of code review summaries for the specified agent space. | [operations-2.md](operations-2.md#listcodereviews) |
| `ListDiscoveredEndpoints` | Returns a paginated list of endpoints discovered during a pentest job execution. | [operations-2.md](operations-2.md#listdiscoveredendpoints) |
| `ListFindings` | Lists the security findings for a pentest job. | [operations-2.md](operations-2.md#listfindings) |
| `ListIntegratedResources` | Lists the integrated resources for an agent space, optionally filtered by integration or resource type. | [operations-2.md](operations-2.md#listintegratedresources) |
| `ListIntegrations` | Lists the integrations in your account, optionally filtered by provider or provider type. | [operations-2.md](operations-2.md#listintegrations) |
| `ListMemberships` | Returns a paginated list of membership summaries for the specified agent space within an application. | [operations-2.md](operations-2.md#listmemberships) |
| `ListPentestJobTasks` | Returns a paginated list of task summaries for the specified pentest job, optionally filtered by step name or category. | [operations-2.md](operations-2.md#listpentestjobtasks) |
| `ListPentestJobsForPentest` | Returns a paginated list of pentest job summaries for the specified pentest configuration. | [operations-2.md](operations-2.md#listpentestjobsforpentest) |
| `ListPentests` | Returns a paginated list of pentest summaries for the specified agent space. | [operations-2.md](operations-2.md#listpentests) |
| `ListPrivateConnections` | Lists the private connections in your account. | [operations-2.md](operations-2.md#listprivateconnections) |
| `ListSecurityRequirementPacks` | Lists all security requirement packs in the caller's account. | [operations-2.md](operations-2.md#listsecurityrequirementpacks) |
| `ListSecurityRequirements` | Lists security requirements within a pack. | [operations-2.md](operations-2.md#listsecurityrequirements) |
| `ListTagsForResource` | Returns the tags associated with the specified resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTargetDomains` | Returns a paginated list of target domain summaries in your account. | [operations-2.md](operations-2.md#listtargetdomains) |
| `ListThreatModelJobTasks` | Returns a paginated list of task summaries for the specified threat model job. | [operations-2.md](operations-2.md#listthreatmodeljobtasks) |
| `ListThreatModelJobs` | Returns a paginated list of threat model job summaries for the specified threat model. | [operations-2.md](operations-2.md#listthreatmodeljobs) |
| `ListThreatModels` | Returns a paginated list of threat model summaries for the specified agent space. | [operations-2.md](operations-2.md#listthreatmodels) |
| `ListThreats` | Returns a paginated list of threats for a threat model job. | [operations-2.md](operations-2.md#listthreats) |
| `ResumePentestJob` | Resumes a stopped or paused pentest job from its last saved checkpoint. | [operations-2.md](operations-2.md#resumepentestjob) |
| `StartCodeRemediation` | Initiates code remediation for one or more security findings. | [operations-2.md](operations-2.md#startcoderemediation) |
| `StartCodeReviewJob` | Starts a new code review job for a code review configuration. | [operations-2.md](operations-2.md#startcodereviewjob) |
| `StartPentestJob` | Starts a new pentest job for a pentest configuration. | [operations-2.md](operations-2.md#startpentestjob) |
| `StartThreatModelJob` | Starts a new threat model job for a threat model configuration. | [operations-2.md](operations-2.md#startthreatmodeljob) |
| `StopCodeReviewJob` | Stops a running code review job. | [operations-2.md](operations-2.md#stopcodereviewjob) |
| `StopPentestJob` | Stops a running pentest job. | [operations-2.md](operations-2.md#stoppentestjob) |
| `StopThreatModelJob` | Stops a running threat model job. | [operations-2.md](operations-2.md#stopthreatmodeljob) |
| `TagResource` | Adds tags to a resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAgentSpace` | Updates the configuration of an existing agent space, including its name, description, AWS resources, target domains, ... | [operations-2.md](operations-2.md#updateagentspace) |
| `UpdateApplication` | Updates the configuration of an existing application, including the IAM role and default KMS key. | [operations-2.md](operations-2.md#updateapplication) |
| `UpdateCodeReview` | Updates an existing code review configuration. | [operations-2.md](operations-2.md#updatecodereview) |
| `UpdateFinding` | Updates the status or risk level of a security finding. | [operations-2.md](operations-2.md#updatefinding) |
| `UpdateIntegratedResources` | Updates the integrated resources for an agent space, including their capabilities. | [operations-2.md](operations-2.md#updateintegratedresources) |
| `UpdateIntegration` | Creates an integration's webhook, or rotates the HMAC signing secret of an existing one. | [operations-2.md](operations-2.md#updateintegration) |
| `UpdatePentest` | Updates an existing pentest configuration. | [operations-2.md](operations-2.md#updatepentest) |
| `UpdatePrivateConnectionCertificate` | Updates the certificate associated with a private connection. | [operations-2.md](operations-2.md#updateprivateconnectioncertificate) |
| `UpdateSecurityRequirementPack` | Updates a security requirement pack. | [operations-2.md](operations-2.md#updatesecurityrequirementpack) |
| `UpdateTargetDomain` | Updates the verification method for a target domain. | [operations-2.md](operations-2.md#updatetargetdomain) |
| `UpdateThreat` | Updates a threat. | [operations-2.md](operations-2.md#updatethreat) |
| `UpdateThreatModel` | Updates an existing threat model configuration. | [operations-2.md](operations-2.md#updatethreatmodel) |
| `VerifyTargetDomain` | Initiates verification of a target domain. | [operations-2.md](operations-2.md#verifytargetdomain) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `securityagent`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `securityagent`. | [shapes-2.md](shapes-2.md) |

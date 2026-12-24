---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityagent.html
---

# AWS Security Agent IAM actions, resources and condition keys (`securityagent`)

## Signature / Usage

Use `securityagent:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `securityagent` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/securityagent/latest/userguide/create-iam-role.html (lines 382-397 of its Markdown twin https://docs.aws.amazon.com/securityagent/latest/userguide/create-iam-role.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "TriggerSecurityAgentJobsForAgentSpace",
      "Effect": "Allow",
      "Action": [
        "securityagent:StartPentestJob",
        "securityagent:StartCodeReviewJob",
        "securityagent:StartThreatModelJob",
        "securityagent:CreateDesignReview"
      ],
      "Resource": "arn:aws:securityagent:us-east-1:111122223333:agent-space/as-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `securityagent:AddArtifact` | Grants permission to add an Artifact for the given Agent Space | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchCreateSecurityRequirements` | Grants permission to batch create security requirements in a customer managed pack | Write | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchDeleteCodeReviews` | Grants permission to delete multiple code reviews in a single request | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchDeletePentests` | Grants permission to delete multiple penetration tests in a single request | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchDeleteSecurityRequirements` | Grants permission to batch delete security requirements from a customer managed pack | Write | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchDeleteThreatModels` | Grants permission to delete multiple threat models in a single request | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchDisassociateFindingIssue` | Grants permission to disassociate issues from findings | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchExportFindings` | Grants permission to create issues for the findings | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetAgentSpaces` | Grants permission to retrieve multiple agent spaces in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetArtifactMetadata` | Grants permission to retrieve one or more Artifact Metadata records for the given Agent Space | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetCodeReviewJobTasks` | Grants permission to retrieve multiple code review job tasks in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetCodeReviewJobs` | Grants permission to retrieve multiple code review jobs in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetCodeReviews` | Grants permission to retrieve multiple code reviews in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetFindings` | Grants permission to retrieve multiple security testing findings in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetPentestJobContentMetadata` | Grants permission to retrieve multiple pentest job contents metadata in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetPentestJobTasks` | Grants permission to retrieve multiple pentest job tasks in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetPentestJobs` | Grants permission to retrieve multiple security testing jobs in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetPentests` | Grants permission to retrieve multiple penetration tests in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetSecurityRequirements` | Grants permission to retrieve multiple security requirements in a single request | Read | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetTargetDomains` | Grants permission to retrieve multiple target domains in a single request | Read | TargetDomain\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetThreatModelJobTasks` | Grants permission to retrieve multiple tasks for a threat model job in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetThreatModelJobs` | Grants permission to retrieve details for one or more threat model jobs | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetThreatModels` | Grants permission to retrieve multiple threat models in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetThreats` | Grants permission to retrieve details for one or more threats | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchGetValidationRuns` | Grants permission to retrieve multiple validation runs in a single request | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:BatchUpdateSecurityRequirements` | Grants permission to batch update security requirements within a customer managed pack | Write | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:CreateAgentSpace` | Grants permission to create an agent space record | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityagent:CreateApplication` | Grants permission to create a new application | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityagent:CreateCodeReview` | Grants permission to create a new code review configuration | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:CreateDesignReview` | Grants permission to create a design review | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:CreateIntegration` | Grants permission to create a security testing integration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityagent:CreateMembership` | Grants permission to add a single member to a agent space with specified role | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:CreateOneTimeLoginSession` | Grants permission to create a one time login session | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:CreatePentest` | Grants permission to create a new penetration test configuration | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:CreatePrivateConnection` | Grants permission to create a private connection for VPC Lattice integration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityagent:CreateSecurityRequirement` | Grants permission to add a customer managed Security Requirement | Write | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:CreateSecurityRequirementPack` | Grants permission to create a customer managed security requirement pack | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityagent:CreateTargetDomain` | Grants permission to create a target domain record | Write | not listed | not listed |
| `securityagent:CreateThreat` | Grants permission to create a threat in a threat model | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:CreateThreatModel` | Grants permission to create a new threat model configuration | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:DeleteAgentSpace` | Grants permission to delete an agent space record | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:DeleteApplication` | Grants permission to delete application | Write | Application\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:DeleteArtifact` | Grants permission to delete an Artifact | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:DeleteDesignReview` | Grants permission to delete a design review | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:DeleteIntegration` | Grants permission to delete the integration of an application | Write | Integration\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:DeleteMembership` | Grants permission to remove a single member associated to an agent space | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:DeletePrivateConnection` | Grants permission to delete a private connection | Write | PrivateConnection\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:DeleteSecurityRequirement` | Grants permission to delete a customer managed Security Requirement | Write | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:DeleteSecurityRequirementPack` | Grants permission to delete a customer managed security requirement pack and all its associated security requirements | Write | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:DeleteTargetDomain` | Grants permission to delete a target domain record | Write | TargetDomain\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:DescribePrivateConnection` | Grants permission to describe a private connection | Read | PrivateConnection\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:GetApplication` | Grants permission to get application details by application ID | Read | Application\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:GetArtifact` | Grants permission to retrieve an Artifact for the given Agent Space | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:GetDesignReview` | Grants permission to get the status of the associated agent space design review | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:GetDesignReviewArtifact` | Grants permission to get design review artifact for a specific document | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:GetDesignReviewFeedback` | Grants permission to get feedback for a design review comment | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:GetIntegration` | Grants permission to get the integration metadata by ID | Read | Integration\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:GetPentestEstimate` | Grants permission to retrieve the latest cost estimate for a penetration test | Read | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:GetProviderRegistrationManifest` | Grants permission to retrieve the provider registration manifest used for browser-based integration registration | Read | not listed | not listed |
| `securityagent:GetSecurityRequirement` | Grants permission to retrieve a Security Requirement | Read | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:GetSecurityRequirementPack` | Grants permission to retrieve a security requirement pack | Read | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:HandleProviderCallback` | Grants permission to handle the provider OAuth registration callback that completes integration setup | Write | not listed | not listed |
| `securityagent:HandleProviderRegistrationCallback` | Grants permission to handle the provider OAuth registration callback that completes integration setup | Write | not listed | not listed |
| `securityagent:ImportSecurityRequirements` | Grants permission to import security requirements from uploaded documents for a customer managed security requirement pack | Write | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:InitiateProviderRegistration` | Grants permission to initiate the registration of Security Agent App for the given provider (eg: GitHub) | Write | not listed | not listed |
| `securityagent:ListActorMessages` | Grants permission to list the MFA messages received for an actor at its server-generated address | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListAgentSpaces` | Grants permission to list agent spaces | List | not listed | not listed |
| `securityagent:ListApplications` | Grants permission to list all applications in the account | List | not listed | not listed |
| `securityagent:ListArtifacts` | Grants permission to list all artifacts for the given agent space | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListCodeReviewJobTasks` | Grants permission to list tasks associated with a code review job | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListCodeReviewJobsForCodeReview` | Grants permission to list code review jobs associated with a code review | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListCodeReviews` | Grants permission to list code reviews with optional filtering by status | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListDesignReviewComments` | Grants permission to list design review comments | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListDesignReviews` | Grants permission to list all design reviews for the given agent space | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListDiscoveredDomains` | Grants permission to list discovered domains associated with a pentest | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListDiscoveredEndpoints` | Grants permission to list discovered endpoints associated with a pentest job with optional URI prefix filtering | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListFindings` | Grants permission to list findings with filtering and pagination support | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListIntegratedResources` | Grants permission to list integrated resources for an agent space | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListIntegrations` | Grants permission to get the integrations owned by the caller's AWS account | List | not listed | not listed |
| `securityagent:ListMemberships` | Grants permission to list all members associated to an agent space with pagination support | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListPentestJobTasks` | Grants permission to list pentest job tasks associated with a pentest job | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListPentestJobsForPentest` | Grants permission to list penetration test jobs associated with a penetration test | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListPentests` | Grants permission to list penetration tests with optional filtering by status | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListPrivateConnections` | Grants permission to list private connections in the account | List | not listed | not listed |
| `securityagent:ListResourcesFromIntegration` | Grants permission to list resources from Integration | List | Integration\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListSecurityRequirementPacks` | Grants permission to list all security requirement packs in the account | List | not listed | not listed |
| `securityagent:ListSecurityRequirements` | Grants permission to list all Security Requirements | List | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListTagsForResource` | Grants permission to list the tags for a resource | Read | AgentSpace, Application, Integration, PrivateConnection, SecurityRequirementPack, TargetDomain | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListTargetDomains` | Grants permission to list target domains | List | not listed | not listed |
| `securityagent:ListThreatModelJobTasks` | Grants permission to list tasks associated with a specific threat model job | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListThreatModelJobs` | Grants permission to list threat model jobs for a threat model | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListThreatModels` | Grants permission to list threat models for an agent space | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ListThreats` | Grants permission to list threats for a threat model job with filtering and pagination support | List | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:PutDesignReviewFeedback` | Grants permission to submit feedback for a design review comment | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:ResumePentestJob` | Grants permission to resume a stopped or paused penetration test | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:StartCodeRemediation` | Grants permission to start code remediation for the findings | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:StartCodeReviewJob` | Grants permission to initiate the execution of a code review | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:StartPentestEstimationRun` | Grants permission to start a cost estimation run for a penetration test | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:StartPentestJob` | Grants permission to initiate the execution of a penetration test | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:StartThreatModelJob` | Grants permission to initiate the execution of a threat model job | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:StartValidationRun` | Grants permission to initiate the execution of a validation run | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:StopCodeReviewJob` | Grants permission to stop the execution of a running code review | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:StopPentestEstimationRun` | Grants permission to stop a running cost estimation run for a penetration test | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:StopPentestJob` | Grants permission to stop the execution of a running penetration test | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:StopThreatModelJob` | Grants permission to stop a running threat model job | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:TagResource` | Grants permission to add tags to a resource | Tagging, Write | AgentSpace, Application, Integration, PrivateConnection, SecurityRequirementPack, TargetDomain | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `securityagent:ToggleManagedSecurityRequirement` | Grants permission to toggle the status of a managed Security Requirement | Write | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | AgentSpace, Application, Integration, PrivateConnection, SecurityRequirementPack, TargetDomain | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `securityagent:UpdateAgentSpace` | Grants permission to update an agent space record | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdateApplication` | Grants permission to update application configuration | Write | Application\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdateCodeReview` | Grants permission to update an existing code review with new configuration or settings | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdateDiscoveredDomains` | Grants permission to update classification of multiple discovered domain in a single request | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdateFinding` | Grants permission to update an existing security finding with new details or status | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdateIntegratedResources` | Grants permission to update integrated resources for an agent space | Write | AgentSpace\*, Integration\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdateIntegration` | Grants permission to update an integration | Write | Integration\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdatePentest` | Grants permission to update an existing penetration test with new configuration or settings | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdatePrivateConnectionCertificate` | Grants permission to update the certificate associated with a private connection | Write | PrivateConnection\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdateSecurityRequirement` | Grants permission to update a customer managed Security Requirement | Write | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdateSecurityRequirementPack` | Grants permission to update a security requirement pack | Write | SecurityRequirementPack\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdateTargetDomain` | Grants permission to update a target domain record | Write | TargetDomain\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdateThreat` | Grants permission to update a threat | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:UpdateThreatModel` | Grants permission to update an existing threat model with new configuration | Write | AgentSpace\* | `aws:ResourceTag/${TagKey}` |
| `securityagent:VerifyTargetDomain` | Grants permission to verify ownership for a registered target domain | Write | TargetDomain\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `AgentSpace` | `arn:${Partition}:securityagent:${Region}:${Account}:agent-space/${AgentId}` | `aws:ResourceTag/${TagKey}` |
| `Application` | `arn:${Partition}:securityagent:${Region}:${Account}:application/${ApplicationId}` | `aws:ResourceTag/${TagKey}` |
| `Integration` | `arn:${Partition}:securityagent:${Region}:${Account}:integration/${IntegrationId}` | `aws:ResourceTag/${TagKey}` |
| `PrivateConnection` | `arn:${Partition}:securityagent:${Region}:${Account}:private-connection/${PrivateConnectionName}` | `aws:ResourceTag/${TagKey}` |
| `SecurityRequirementPack` | `arn:${Partition}:securityagent:${Region}:${Account}:security-requirement-pack/${SecurityRequirementPackId}` | `aws:ResourceTag/${TagKey}` |
| `TargetDomain` | `arn:${Partition}:securityagent:${Region}:${Account}:target-domain/${TargetDomainId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddArtifact` | not listed | `securityagent:AddArtifact` |
| `BatchCreateSecurityRequirements` | not listed | `securityagent:BatchCreateSecurityRequirements` |
| `BatchDeleteCodeReviews` | not listed | `securityagent:BatchDeleteCodeReviews` |
| `BatchDeletePentests` | not listed | `securityagent:BatchDeletePentests` |
| `BatchDeleteSecurityRequirements` | not listed | `securityagent:BatchDeleteSecurityRequirements` |
| `BatchDeleteThreatModels` | not listed | `securityagent:BatchDeleteThreatModels` |
| `BatchDisassociateFindingIssue` | not listed | `securityagent:BatchDisassociateFindingIssue` |
| `BatchExportFindings` | not listed | `securityagent:BatchExportFindings` |
| `BatchGetAgentSpaces` | not listed | `securityagent:BatchGetAgentSpaces` |
| `BatchGetArtifactMetadata` | not listed | `securityagent:BatchGetArtifactMetadata` |
| `BatchGetCodeReviewJobTasks` | not listed | `securityagent:BatchGetCodeReviewJobTasks` |
| `BatchGetCodeReviewJobs` | not listed | `securityagent:BatchGetCodeReviewJobs` |
| `BatchGetCodeReviews` | not listed | `securityagent:BatchGetCodeReviews` |
| `BatchGetFindings` | not listed | `securityagent:BatchGetFindings` |
| `BatchGetPentestJobTasks` | not listed | `securityagent:BatchGetPentestJobTasks` |
| `BatchGetPentestJobs` | not listed | `securityagent:BatchGetPentestJobs` |
| `BatchGetPentests` | not listed | `securityagent:BatchGetPentests` |
| `BatchGetSecurityRequirements` | not listed | `securityagent:BatchGetSecurityRequirements` |
| `BatchGetTargetDomains` | not listed | `securityagent:BatchGetTargetDomains` |
| `BatchGetThreatModelJobTasks` | not listed | `securityagent:BatchGetThreatModelJobTasks` |
| `BatchGetThreatModelJobs` | not listed | `securityagent:BatchGetThreatModelJobs` |
| `BatchGetThreatModels` | not listed | `securityagent:BatchGetThreatModels` |
| `BatchGetThreats` | not listed | `securityagent:BatchGetThreats` |
| `BatchUpdateSecurityRequirements` | not listed | `securityagent:BatchUpdateSecurityRequirements` |
| `CreateAgentSpace` | not listed | `securityagent:CreateAgentSpace`, `securityagent:TagResource`, `iam:PassRole` |
| `CreateApplication` | not listed | `securityagent:CreateApplication`, `securityagent:TagResource`, `iam:PassRole` |
| `CreateCodeReview` | not listed | `securityagent:CreateCodeReview` |
| `CreateIntegration` | not listed | `securityagent:CreateIntegration`, `securityagent:TagResource` |
| `CreateMembership` | not listed | `securityagent:CreateMembership` |
| `CreatePentest` | not listed | `securityagent:CreatePentest` |
| `CreatePrivateConnection` | not listed | `securityagent:CreatePrivateConnection`, `securityagent:TagResource` |
| `CreateSecurityRequirementPack` | not listed | `securityagent:CreateSecurityRequirementPack`, `securityagent:TagResource` |
| `CreateTargetDomain` | not listed | `securityagent:CreateTargetDomain`, `securityagent:TagResource` |
| `CreateThreat` | not listed | `securityagent:CreateThreat` |
| `CreateThreatModel` | not listed | `securityagent:CreateThreatModel` |
| `DeleteAgentSpace` | not listed | `securityagent:DeleteAgentSpace` |
| `DeleteApplication` | not listed | `securityagent:DeleteApplication` |
| `DeleteArtifact` | not listed | `securityagent:DeleteArtifact` |
| `DeleteIntegration` | not listed | `securityagent:DeleteIntegration` |
| `DeleteMembership` | not listed | `securityagent:DeleteMembership` |
| `DeletePrivateConnection` | not listed | `securityagent:DeletePrivateConnection` |
| `DeleteSecurityRequirementPack` | not listed | `securityagent:DeleteSecurityRequirementPack` |
| `DeleteTargetDomain` | not listed | `securityagent:DeleteTargetDomain` |
| `DescribePrivateConnection` | not listed | `securityagent:DescribePrivateConnection` |
| `GetApplication` | not listed | `securityagent:GetApplication` |
| `GetArtifact` | not listed | `securityagent:GetArtifact` |
| `GetIntegration` | not listed | `securityagent:GetIntegration` |
| `GetSecurityRequirementPack` | not listed | `securityagent:GetSecurityRequirementPack` |
| `ImportSecurityRequirements` | not listed | `securityagent:ImportSecurityRequirements` |
| `InitiateProviderRegistration` | not listed | `securityagent:InitiateProviderRegistration` |
| `ListActorMessages` | not listed | `securityagent:ListActorMessages` |
| `ListAgentSpaces` | not listed | `securityagent:ListAgentSpaces` |
| `ListApplications` | not listed | `securityagent:ListApplications` |
| `ListArtifacts` | not listed | `securityagent:ListArtifacts` |
| `ListCodeReviewJobTasks` | not listed | `securityagent:ListCodeReviewJobTasks` |
| `ListCodeReviewJobsForCodeReview` | not listed | `securityagent:ListCodeReviewJobsForCodeReview` |
| `ListCodeReviews` | not listed | `securityagent:ListCodeReviews` |
| `ListDiscoveredEndpoints` | not listed | `securityagent:ListDiscoveredEndpoints` |
| `ListFindings` | not listed | `securityagent:ListFindings` |
| `ListIntegratedResources` | not listed | `securityagent:ListIntegratedResources` |
| `ListIntegrations` | not listed | `securityagent:ListIntegrations` |
| `ListMemberships` | not listed | `securityagent:ListMemberships` |
| `ListPentestJobTasks` | not listed | `securityagent:ListPentestJobTasks` |
| `ListPentestJobsForPentest` | not listed | `securityagent:ListPentestJobsForPentest` |
| `ListPentests` | not listed | `securityagent:ListPentests` |
| `ListPrivateConnections` | not listed | `securityagent:ListPrivateConnections` |
| `ListSecurityRequirementPacks` | not listed | `securityagent:ListSecurityRequirementPacks` |
| `ListSecurityRequirements` | not listed | `securityagent:ListSecurityRequirements` |
| `ListTagsForResource` | not listed | `securityagent:ListTagsForResource` |
| `ListTargetDomains` | not listed | `securityagent:ListTargetDomains` |
| `ListThreatModelJobTasks` | not listed | `securityagent:ListThreatModelJobTasks` |
| `ListThreatModelJobs` | not listed | `securityagent:ListThreatModelJobs` |
| `ListThreatModels` | not listed | `securityagent:ListThreatModels` |
| `ListThreats` | not listed | `securityagent:ListThreats` |
| `ResumePentestJob` | not listed | `securityagent:ResumePentestJob` |
| `StartCodeRemediation` | not listed | `securityagent:StartCodeRemediation` |
| `StartCodeReviewJob` | not listed | `securityagent:StartCodeReviewJob` |
| `StartPentestJob` | not listed | `securityagent:StartPentestJob` |
| `StartThreatModelJob` | not listed | `securityagent:StartThreatModelJob` |
| `StopCodeReviewJob` | not listed | `securityagent:StopCodeReviewJob` |
| `StopPentestJob` | not listed | `securityagent:StopPentestJob` |
| `StopThreatModelJob` | not listed | `securityagent:StopThreatModelJob` |
| `TagResource` | not listed | `securityagent:TagResource` |
| `UntagResource` | not listed | `securityagent:UntagResource` |
| `UpdateAgentSpace` | not listed | `securityagent:UpdateAgentSpace`, `iam:PassRole` |
| `UpdateApplication` | not listed | `securityagent:UpdateApplication`, `iam:PassRole` |
| `UpdateCodeReview` | not listed | `securityagent:UpdateCodeReview` |
| `UpdateFinding` | not listed | `securityagent:UpdateFinding`, `iam:PassRole` |
| `UpdateIntegratedResources` | not listed | `securityagent:UpdateIntegratedResources` |
| `UpdateIntegration` | not listed | `securityagent:UpdateIntegration` |
| `UpdatePentest` | not listed | `securityagent:UpdatePentest` |
| `UpdatePrivateConnectionCertificate` | not listed | `securityagent:UpdatePrivateConnectionCertificate` |
| `UpdateSecurityRequirementPack` | not listed | `securityagent:UpdateSecurityRequirementPack` |
| `UpdateTargetDomain` | not listed | `securityagent:UpdateTargetDomain` |
| `UpdateThreat` | not listed | `securityagent:UpdateThreat` |
| `UpdateThreatModel` | not listed | `securityagent:UpdateThreatModel` |
| `VerifyTargetDomain` | not listed | `securityagent:VerifyTargetDomain` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityagent.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/securityagent/latest/userguide/create-iam-role.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/securityagent/latest/userguide/create-iam-role.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

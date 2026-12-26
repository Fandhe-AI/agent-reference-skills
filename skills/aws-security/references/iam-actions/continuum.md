---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_continuum.html
---

# AWS Continuum IAM actions, resources and condition keys (`continuum`)

## Signature / Usage

Use `continuum:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `continuum` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/continuum/latest/userguide/sc-cli-security.html (lines 43-52 of its Markdown twin https://docs.aws.amazon.com/continuum/latest/userguide/sc-cli-security.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "continuum:CreatePackageDecision",
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `continuum:AssociateCollector` | Grants permission to associate a collector with an environment | Write | environments\* | `aws:ResourceTag/${TagKey}`, `continuum:CollectorArn` |
| `continuum:BatchDeletePentests` | Grants permission to delete multiple penetration tests in a single request | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:BatchGetPentestFindings` | Grants permission to retrieve multiple penetration test findings in a single request | Read | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:BatchGetPentestJobContentMetadata` | Grants permission to retrieve the content metadata of multiple penetration test jobs in a single request | Read | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:BatchGetPentestJobTasks` | Grants permission to retrieve multiple penetration test job tasks in a single request | Read | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:BatchGetPentestJobs` | Grants permission to retrieve multiple penetration test jobs in a single request | Read | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:BatchGetPentestLoginValidationRuns` | Grants permission to retrieve multiple login validation runs in a single request | Read | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:BatchGetPentestThreatModelRuns` | Grants permission to retrieve multiple threat model runs in a single request | Read | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:BatchGetPentestThreats` | Grants permission to retrieve multiple threats in a single request | Read | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:BatchGetPentests` | Grants permission to retrieve multiple penetration tests in a single request | Read | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:BatchGetTargetDomains` | Grants permission to retrieve multiple target domains in a single request | Read | target-domain\* | `aws:ResourceTag/${TagKey}` |
| `continuum:CreateCodeFinding` | Grants permission to create a code finding in an environment | Write | code-findings\*, environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:CreateCodeScan` | Grants permission to start a code scan of an environment | Write | code-scans\*, environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:CreateCollector` | Grants permission to create a collector | Write | collectors\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `continuum:CreateEnvironment` | Grants permission to create an environment | Write | environments\*, integrations | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `continuum:RepositoryName` |
| `continuum:CreateIntegration` | Grants permission to create an integration with an external source provider | Write | integrations\*, private-connections | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `continuum:S3BucketName` |
| `continuum:CreatePackageDecision` | Grants permission to create a Supply Chain package decision | Write | not listed | not listed |
| `continuum:CreatePentest` | Grants permission to create a penetration test in an environment | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:CreatePrivateConnection` | Grants permission to create a private connection | Write | private-connections\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `continuum:CreateSupplyChainPolicy` | Grants permission to create a Supply Chain policy | Write | supply-chain-policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `continuum:CreateSupplyChainPolicyException` | Grants permission to create a Supply Chain policy exception | Write | supply-chain-policy-exception\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `continuum:CreateTargetDomain` | Grants permission to register a target domain | Write | target-domain\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `continuum:DeleteCollector` | Grants permission to delete a collector | Write | collectors\* | `aws:ResourceTag/${TagKey}` |
| `continuum:DeleteEnvironment` | Grants permission to delete an environment | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:DeleteIntegration` | Grants permission to delete an integration | Write | integrations\* | `aws:ResourceTag/${TagKey}` |
| `continuum:DeletePrivateConnection` | Grants permission to delete a private connection | Write | private-connections\* | `aws:ResourceTag/${TagKey}` |
| `continuum:DeleteSupplyChainPolicy` | Grants permission to delete a Supply Chain policy | Write | supply-chain-policy\* | `aws:ResourceTag/${TagKey}` |
| `continuum:DeleteSupplyChainPolicyException` | Grants permission to delete a Supply Chain policy exception | Write | supply-chain-policy-exception\* | `aws:ResourceTag/${TagKey}` |
| `continuum:DeleteTargetDomain` | Grants permission to delete a target domain | Write | target-domain\* | `aws:ResourceTag/${TagKey}` |
| `continuum:DisassociateCollector` | Grants permission to disassociate a collector from an environment | Write | environments\* | `aws:ResourceTag/${TagKey}`, `continuum:CollectorArn` |
| `continuum:GetCodeFinding` | Grants permission to get a code finding | Read | code-findings\* | not listed |
| `continuum:GetCodeIssue` | Grants permission to get a code issue | Read | code-issues\* | not listed |
| `continuum:GetCodeIssueArtifact` | Grants permission to get an artifact of a code issue | Read | code-issues\* | not listed |
| `continuum:GetCodeScan` | Grants permission to get a code scan | Read | code-scans\* | not listed |
| `continuum:GetCollector` | Grants permission to get a collector | Read | collectors\* | `aws:ResourceTag/${TagKey}` |
| `continuum:GetCollectorDataAccessAuthorization` | Grants permission to access the data of a collector from an environment | Read | collectors\* | `aws:ResourceTag/${TagKey}`, `continuum:EnvironmentArn` |
| `continuum:GetEnvironment` | Grants permission to get an environment | Read | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:GetIntegration` | Grants permission to get an integration | Read | integrations\* | `aws:ResourceTag/${TagKey}` |
| `continuum:GetPackageDecision` | Grants permission to retrieve a Supply Chain package decision | Read | not listed | not listed |
| `continuum:GetPentestEstimate` | Grants permission to get the estimate for a penetration test | Read | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:GetPrivateConnection` | Grants permission to get a private connection | Read | private-connections\* | `aws:ResourceTag/${TagKey}` |
| `continuum:GetProviderRegistrationManifest` | Grants permission to retrieve the provider registration manifest used for browser-based integration registration | Read | integrations\* | `aws:ResourceTag/${TagKey}` |
| `continuum:GetResourcePolicy` | Grants permission to get the resource policy attached to a resource | Read | collectors\* | `aws:ResourceTag/${TagKey}` |
| `continuum:GetSupplyChainManagedPolicy` | Grants permission to retrieve a service-managed Supply Chain policy | Read | supply-chain-managed-policy\* | not listed |
| `continuum:GetSupplyChainPolicy` | Grants permission to retrieve a Supply Chain policy | Read | supply-chain-policy\* | `aws:ResourceTag/${TagKey}` |
| `continuum:GetSupplyChainPolicyException` | Grants permission to retrieve a Supply Chain policy exception | Read | supply-chain-policy-exception\* | `aws:ResourceTag/${TagKey}` |
| `continuum:GetVulnerability` | Grants permission to retrieve Supply Chain vulnerability metadata | Read | not listed | not listed |
| `continuum:ListAssociatedCollectors` | Grants permission to list the collectors associated with an environment | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListAssociatedEnvironments` | Grants permission to list the environments associated with a collector | List | collectors\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListCodeFindings` | Grants permission to list the code findings in an environment | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListCodeIssueArtifacts` | Grants permission to list the artifacts of a code issue | List | code-issues\* | not listed |
| `continuum:ListCodeIssues` | Grants permission to list the code issues in an environment | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListCodeScans` | Grants permission to list the code scans of an environment | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListCollectors` | Grants permission to list collectors | List | collectors\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListDecisionEvidence` | Grants permission to list the evidence recorded for a Supply Chain package decision | Read | not listed | not listed |
| `continuum:ListEnvironments` | Grants permission to list environments | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListIntegrations` | Grants permission to list integrations | List | integrations\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPackageDecisions` | Grants permission to list Supply Chain package decisions | Read | not listed | not listed |
| `continuum:ListPentestActorMessages` | Grants permission to list the MFA messages received for a penetration test actor at its service-generated address | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPentestDiscoveredDomains` | Grants permission to list the domains discovered by a penetration test | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPentestDiscoveredEndpoints` | Grants permission to list the endpoints discovered by a penetration test job | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPentestFindings` | Grants permission to list penetration test findings | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPentestIntegratedResources` | Grants permission to list the integrated resources of an environment | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPentestJobTasks` | Grants permission to list the tasks of a penetration test job | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPentestJobs` | Grants permission to list penetration test jobs | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPentestResourcesFromIntegration` | Grants permission to list the resources available from an integration | List | integrations\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPentestThreatModelRuns` | Grants permission to list threat model runs | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPentestThreats` | Grants permission to list the threats found by a threat model run | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPentests` | Grants permission to list penetration tests | List | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListPrivateConnections` | Grants permission to list private connections | List | private-connections\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListSupplyChainPolicies` | Grants permission to list Supply Chain policies | List | supply-chain-policy\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListSupplyChainPolicyExceptions` | Grants permission to list Supply Chain policy exceptions | List | supply-chain-policy-exception\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ListTagsForResource` | Grants permission to list tags for a Continuum resource | Read | collectors, environments, integrations, private-connections, supply-chain-policy, supply-chain-policy-exception, target-domain | `aws:ResourceTag/${TagKey}` |
| `continuum:ListTargetDomains` | Grants permission to list target domains | List | target-domain\* | `aws:ResourceTag/${TagKey}` |
| `continuum:PutResourcePolicy` | Grants permission to attach a resource policy to a resource | Write | collectors\* | `aws:ResourceTag/${TagKey}` |
| `continuum:ResumePentestJob` | Grants permission to resume a paused or stopped penetration test job | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:StartIntegrationAuthorization` | Grants permission to start an OAuth authorization for a new integration | Write | private-connections | `aws:ResourceTag/${TagKey}` |
| `continuum:StartPentestCodeRemediation` | Grants permission to start code remediation for penetration test findings | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:StartPentestEstimationRun` | Grants permission to start an estimation run for a penetration test | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:StartPentestJob` | Grants permission to start a penetration test job | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:StartPentestLoginValidationRun` | Grants permission to start a login validation run for a penetration test | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:StartPentestThreatModelRun` | Grants permission to start a threat model run for a penetration test | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:StopPentestEstimationRun` | Grants permission to stop a running estimation run for the penetration test | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:StopPentestJob` | Grants permission to stop a running penetration test job | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:StopPentestThreatModelRun` | Grants permission to stop a running threat model run | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:TagResource` | Grants permission to add tags to a Continuum resource | Tagging, Write | collectors, environments, integrations, private-connections, supply-chain-policy, supply-chain-policy-exception, target-domain | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `continuum:UntagResource` | Grants permission to remove tags from a Continuum resource | Tagging, Write | collectors, environments, integrations, private-connections, supply-chain-policy, supply-chain-policy-exception, target-domain | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `continuum:UpdateCollector` | Grants permission to update a collector | Write | collectors\* | `aws:ResourceTag/${TagKey}` |
| `continuum:UpdateEnvironment` | Grants permission to update an environment | Write | environments\*, integrations | `aws:ResourceTag/${TagKey}`, `continuum:RepositoryName` |
| `continuum:UpdateIntegration` | Grants permission to update the IAM role of an Amazon S3 integration | Write | integrations\* | `aws:ResourceTag/${TagKey}` |
| `continuum:UpdatePentest` | Grants permission to update a penetration test | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:UpdatePentestDiscoveredDomains` | Grants permission to update the classification of domains discovered by a penetration test | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:UpdatePentestFinding` | Grants permission to update a penetration test finding | Write | environments\* | `aws:ResourceTag/${TagKey}` |
| `continuum:UpdatePentestIntegratedResources` | Grants permission to update the integrated resources of an environment | Write | environments\*, integrations\* | `aws:ResourceTag/${TagKey}` |
| `continuum:UpdatePrivateConnectionCertificate` | Grants permission to update the certificate of a private connection | Write | private-connections\* | `aws:ResourceTag/${TagKey}` |
| `continuum:UpdateSupplyChainPolicy` | Grants permission to update a Supply Chain policy | Write | supply-chain-policy\* | `aws:ResourceTag/${TagKey}` |
| `continuum:UpdateSupplyChainPolicyException` | Grants permission to update a Supply Chain policy exception | Write | supply-chain-policy-exception\* | `aws:ResourceTag/${TagKey}` |
| `continuum:UpdateTargetDomain` | Grants permission to update a target domain | Write | target-domain\* | `aws:ResourceTag/${TagKey}` |
| `continuum:VerifyTargetDomain` | Grants permission to verify ownership of a target domain | Write | target-domain\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `code-findings` | `arn:${Partition}:continuum:${Region}:${Account}:environments/${EnvironmentId}/code-findings/${FindingId}` | not listed |
| `code-issues` | `arn:${Partition}:continuum:${Region}:${Account}:environments/${EnvironmentId}/code-issues/${IssueId}` | not listed |
| `code-scans` | `arn:${Partition}:continuum:${Region}:${Account}:environments/${EnvironmentId}/code-scans/${ScanRunId}` | not listed |
| `collectors` | `arn:${Partition}:continuum:${Region}:${Account}:collectors/${CollectorId}` | `aws:ResourceTag/${TagKey}` |
| `environments` | `arn:${Partition}:continuum:${Region}:${Account}:environments/${EnvironmentId}` | `aws:ResourceTag/${TagKey}` |
| `integrations` | `arn:${Partition}:continuum:${Region}:${Account}:integrations/${IntegrationId}` | `aws:ResourceTag/${TagKey}` |
| `private-connections` | `arn:${Partition}:continuum:${Region}:${Account}:private-connections/${PrivateConnectionId}` | `aws:ResourceTag/${TagKey}` |
| `supply-chain-managed-policy` | `arn:${Partition}:continuum:${Region}:${Account}:supply-chain-managed-policy/${ManagedPolicyId}` | not listed |
| `supply-chain-policy` | `arn:${Partition}:continuum:${Region}:${Account}:supply-chain-policy/${PolicyId}` | `aws:ResourceTag/${TagKey}` |
| `supply-chain-policy-exception` | `arn:${Partition}:continuum:${Region}:${Account}:supply-chain-policy-exception/${PolicyExceptionId}` | `aws:ResourceTag/${TagKey}` |
| `target-domain` | `arn:${Partition}:continuum:${Region}:${Account}:target-domain/${TargetDomainId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |
| `continuum:CollectorArn` | Filters access by the ARNs of the collectors in an AssociateCollector or DisassociateCollector request | ArrayOfARN |
| `continuum:EnvironmentArn` | Filters access by the ARN of the environment that requests access to the data of a collector | ARN |
| `continuum:RepositoryName` | Filters access by the repositories, as lowercase owner/repo values, that a CreateEnvironment or UpdateEnvironment request selects as sources | ArrayOfString |
| `continuum:S3BucketName` | Filters access by the name of the Amazon S3 bucket in a CreateIntegration request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateCollector` | not listed | `continuum:AssociateCollector`, `iam:PassRole` |
| `BatchDeletePentests` | not listed | `continuum:BatchDeletePentests` |
| `BatchGetPentestFindings` | not listed | `continuum:BatchGetPentestFindings` |
| `BatchGetPentestJobTasks` | not listed | `continuum:BatchGetPentestJobTasks` |
| `BatchGetPentestJobs` | not listed | `continuum:BatchGetPentestJobs` |
| `BatchGetPentestThreatModelRuns` | not listed | `continuum:BatchGetPentestThreatModelRuns` |
| `BatchGetPentestThreats` | not listed | `continuum:BatchGetPentestThreats` |
| `BatchGetPentests` | not listed | `continuum:BatchGetPentests` |
| `BatchGetTargetDomains` | not listed | `continuum:BatchGetTargetDomains` |
| `CreateCodeFinding` | not listed | `continuum:CreateCodeFinding` |
| `CreateCodeScan` | not listed | `continuum:CreateCodeScan` |
| `CreateCollector` | not listed | `continuum:CreateCollector`, `iam:PassRole` |
| `CreateEnvironment` | not listed | `continuum:CreateEnvironment`, `continuum:TagResource`, `iam:PassRole` |
| `CreateIntegration` | not listed | `continuum:CreateIntegration`, `continuum:TagResource`, `iam:PassRole` |
| `CreatePentest` | not listed | `continuum:CreatePentest` |
| `CreateSupplyChainPolicy` | not listed | `continuum:CreateSupplyChainPolicy`, `continuum:TagResource` |
| `CreateSupplyChainPolicyException` | not listed | `continuum:CreateSupplyChainPolicyException`, `continuum:TagResource` |
| `CreateTargetDomain` | not listed | `continuum:CreateTargetDomain`, `continuum:TagResource` |
| `DeleteCollector` | not listed | `continuum:DeleteCollector` |
| `DeleteEnvironment` | not listed | `continuum:DeleteEnvironment` |
| `DeleteIntegration` | not listed | `continuum:DeleteIntegration` |
| `DeleteSupplyChainPolicy` | not listed | `continuum:DeleteSupplyChainPolicy` |
| `DeleteSupplyChainPolicyException` | not listed | `continuum:DeleteSupplyChainPolicyException` |
| `DeleteTargetDomain` | not listed | `continuum:DeleteTargetDomain` |
| `DisassociateCollector` | not listed | `continuum:DisassociateCollector` |
| `GetCodeFinding` | not listed | `continuum:GetCodeFinding` |
| `GetCodeIssue` | not listed | `continuum:GetCodeIssue` |
| `GetCodeIssueArtifact` | not listed | `continuum:GetCodeIssueArtifact` |
| `GetCodeScan` | not listed | `continuum:GetCodeScan` |
| `GetCollector` | not listed | `continuum:GetCollector` |
| `GetCollectorDataAccessAuthorization` | not listed | `continuum:GetCollectorDataAccessAuthorization` |
| `GetEnvironment` | not listed | `continuum:GetEnvironment` |
| `GetIntegration` | not listed | `continuum:GetIntegration` |
| `GetResourcePolicy` | not listed | `continuum:GetResourcePolicy` |
| `GetSupplyChainManagedPolicy` | not listed | `continuum:GetSupplyChainManagedPolicy` |
| `GetSupplyChainPolicy` | not listed | `continuum:GetSupplyChainPolicy` |
| `GetSupplyChainPolicyException` | not listed | `continuum:GetSupplyChainPolicyException` |
| `ListAssociatedCollectors` | not listed | `continuum:ListAssociatedCollectors` |
| `ListAssociatedEnvironments` | not listed | `continuum:ListAssociatedEnvironments` |
| `ListCodeFindings` | not listed | `continuum:ListCodeFindings` |
| `ListCodeIssueArtifacts` | not listed | `continuum:ListCodeIssueArtifacts` |
| `ListCodeIssues` | not listed | `continuum:ListCodeIssues` |
| `ListCodeScans` | not listed | `continuum:ListCodeScans` |
| `ListCollectors` | not listed | `continuum:ListCollectors` |
| `ListEnvironments` | not listed | `continuum:ListEnvironments` |
| `ListIntegrations` | not listed | `continuum:ListIntegrations` |
| `ListPentestActorMessages` | not listed | `continuum:ListPentestActorMessages` |
| `ListPentestDiscoveredEndpoints` | not listed | `continuum:ListPentestDiscoveredEndpoints` |
| `ListPentestFindings` | not listed | `continuum:ListPentestFindings` |
| `ListPentestIntegratedResources` | not listed | `continuum:ListPentestIntegratedResources` |
| `ListPentestJobTasks` | not listed | `continuum:ListPentestJobTasks` |
| `ListPentestJobs` | not listed | `continuum:ListPentestJobs` |
| `ListPentestThreatModelRuns` | not listed | `continuum:ListPentestThreatModelRuns` |
| `ListPentestThreats` | not listed | `continuum:ListPentestThreats` |
| `ListPentests` | not listed | `continuum:ListPentests` |
| `ListSupplyChainPolicies` | not listed | `continuum:ListSupplyChainPolicies` |
| `ListSupplyChainPolicyExceptions` | not listed | `continuum:ListSupplyChainPolicyExceptions` |
| `ListTagsForResource` | not listed | `continuum:ListTagsForResource` |
| `ListTargetDomains` | not listed | `continuum:ListTargetDomains` |
| `PutResourcePolicy` | not listed | `continuum:PutResourcePolicy` |
| `StartIntegrationAuthorization` | not listed | `continuum:StartIntegrationAuthorization` |
| `StartPentestCodeRemediation` | not listed | `continuum:StartPentestCodeRemediation` |
| `StartPentestJob` | not listed | `continuum:StartPentestJob` |
| `StartPentestThreatModelRun` | not listed | `continuum:StartPentestThreatModelRun` |
| `StopPentestJob` | not listed | `continuum:StopPentestJob` |
| `StopPentestThreatModelRun` | not listed | `continuum:StopPentestThreatModelRun` |
| `TagResource` | not listed | `continuum:TagResource` |
| `UntagResource` | not listed | `continuum:UntagResource` |
| `UpdateCollector` | not listed | `continuum:UpdateCollector`, `iam:PassRole` |
| `UpdateEnvironment` | not listed | `continuum:UpdateEnvironment`, `iam:PassRole` |
| `UpdateIntegration` | not listed | `continuum:UpdateIntegration`, `iam:PassRole` |
| `UpdatePentest` | not listed | `continuum:UpdatePentest` |
| `UpdatePentestFinding` | not listed | `continuum:UpdatePentestFinding` |
| `UpdatePentestIntegratedResources` | not listed | `continuum:UpdatePentestIntegratedResources` |
| `UpdateSupplyChainPolicy` | not listed | `continuum:UpdateSupplyChainPolicy` |
| `UpdateSupplyChainPolicyException` | not listed | `continuum:UpdateSupplyChainPolicyException` |
| `UpdateTargetDomain` | not listed | `continuum:UpdateTargetDomain` |
| `VerifyTargetDomain` | not listed | `continuum:VerifyTargetDomain` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_continuum.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/continuum/latest/userguide/sc-cli-security.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/continuum/latest/userguide/sc-cli-security.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 78 entries for this prefix (the rows of "API operations and the actions they authorize"). For 5 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)

---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_continuum.html
---

# AWS Continuum IAM actions, resources and condition keys (`continuum`)

## Signature / Usage

Use `continuum:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `continuum` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `continuum:AssociateCollector` | Grants permission to associate a collector with an environment | Write | environments\* | `continuum:CollectorArn` |
| `continuum:CreateCodeFinding` | Grants permission to create a code finding in an environment | Write | code-findings\*, environments\* | not listed |
| `continuum:CreateCodeScan` | Grants permission to start a code scan of an environment | Write | code-scans\*, environments\* | not listed |
| `continuum:CreateCollector` | Grants permission to create a collector | Write | collectors\* | not listed |
| `continuum:CreateEnvironment` | Grants permission to create an environment | Write | environments\*, integrations | `continuum:RepositoryName` |
| `continuum:CreateIntegration` | Grants permission to create an integration with an external source provider | Write | integrations\* | `continuum:S3BucketName` |
| `continuum:DeleteCollector` | Grants permission to delete a collector | Write | collectors\* | not listed |
| `continuum:DeleteEnvironment` | Grants permission to delete an environment | Write | environments\* | not listed |
| `continuum:DeleteIntegration` | Grants permission to delete an integration | Write | integrations\* | not listed |
| `continuum:DisassociateCollector` | Grants permission to disassociate a collector from an environment | Write | environments\* | `continuum:CollectorArn` |
| `continuum:GetCodeFinding` | Grants permission to get a code finding | Read | code-findings\* | not listed |
| `continuum:GetCodeIssue` | Grants permission to get a code issue | Read | code-issues\* | not listed |
| `continuum:GetCodeIssueArtifact` | Grants permission to get an artifact of a code issue | Read | code-issues\* | not listed |
| `continuum:GetCodeScan` | Grants permission to get a code scan | Read | code-scans\* | not listed |
| `continuum:GetCollector` | Grants permission to get a collector | Read | collectors\* | not listed |
| `continuum:GetCollectorDataAccessAuthorization` | Grants permission to access the data of a collector from an environment | Read | collectors\* | `continuum:EnvironmentArn` |
| `continuum:GetEnvironment` | Grants permission to get an environment | Read | environments\* | not listed |
| `continuum:GetIntegration` | Grants permission to get an integration | Read | integrations\* | not listed |
| `continuum:GetResourcePolicy` | Grants permission to get the resource policy attached to a resource | Read | collectors\* | not listed |
| `continuum:ListAssociatedCollectors` | Grants permission to list the collectors associated with an environment | List | environments\* | not listed |
| `continuum:ListAssociatedEnvironments` | Grants permission to list the environments associated with a collector | List | collectors\* | not listed |
| `continuum:ListCodeFindings` | Grants permission to list the code findings in an environment | List | environments\* | not listed |
| `continuum:ListCodeIssueArtifacts` | Grants permission to list the artifacts of a code issue | List | code-issues\* | not listed |
| `continuum:ListCodeIssues` | Grants permission to list the code issues in an environment | List | environments\* | not listed |
| `continuum:ListCodeScans` | Grants permission to list the code scans of an environment | List | environments\* | not listed |
| `continuum:ListCollectors` | Grants permission to list collectors | List | collectors\* | not listed |
| `continuum:ListEnvironments` | Grants permission to list environments | List | environments\* | not listed |
| `continuum:ListIntegrations` | Grants permission to list integrations | List | integrations\* | not listed |
| `continuum:PutResourcePolicy` | Grants permission to attach a resource policy to a resource | Write | collectors\* | not listed |
| `continuum:StartIntegrationAuthorization` | Grants permission to start an OAuth authorization for a new integration | Write | not listed | not listed |
| `continuum:UpdateCollector` | Grants permission to update a collector | Write | collectors\* | not listed |
| `continuum:UpdateEnvironment` | Grants permission to update an environment | Write | environments\*, integrations | `continuum:RepositoryName` |
| `continuum:UpdateIntegration` | Grants permission to update the IAM role of an Amazon S3 integration | Write | integrations\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `code-findings` | `arn:${Partition}:continuum:${Region}:${Account}:environments/${EnvironmentId}/code-findings/${FindingId}` | not listed |
| `code-issues` | `arn:${Partition}:continuum:${Region}:${Account}:environments/${EnvironmentId}/code-issues/${IssueId}` | not listed |
| `code-scans` | `arn:${Partition}:continuum:${Region}:${Account}:environments/${EnvironmentId}/code-scans/${ScanRunId}` | not listed |
| `collectors` | `arn:${Partition}:continuum:${Region}:${Account}:collectors/${CollectorId}` | not listed |
| `environments` | `arn:${Partition}:continuum:${Region}:${Account}:environments/${EnvironmentId}` | not listed |
| `integrations` | `arn:${Partition}:continuum:${Region}:${Account}:integrations/${IntegrationId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `continuum:CollectorArn` | Filters access by the ARNs of the collectors in an AssociateCollector or DisassociateCollector request | ArrayOfARN |
| `continuum:EnvironmentArn` | Filters access by the ARN of the environment that requests access to the data of a collector | ARN |
| `continuum:RepositoryName` | Filters access by the repositories, as lowercase owner/repo values, that a CreateEnvironment or UpdateEnvironment request selects as sources | ArrayOfString |
| `continuum:S3BucketName` | Filters access by the name of the Amazon S3 bucket in a CreateIntegration request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateCollector` | not listed | `continuum:AssociateCollector`, `iam:PassRole` |
| `CreateCodeFinding` | not listed | `continuum:CreateCodeFinding` |
| `CreateCodeScan` | not listed | `continuum:CreateCodeScan` |
| `CreateCollector` | not listed | `continuum:CreateCollector`, `iam:PassRole` |
| `CreateEnvironment` | not listed | `continuum:CreateEnvironment`, `iam:PassRole` |
| `CreateIntegration` | not listed | `continuum:CreateIntegration`, `iam:PassRole` |
| `DeleteCollector` | not listed | `continuum:DeleteCollector` |
| `DeleteEnvironment` | not listed | `continuum:DeleteEnvironment` |
| `DeleteIntegration` | not listed | `continuum:DeleteIntegration` |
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
| `ListAssociatedCollectors` | not listed | `continuum:ListAssociatedCollectors` |
| `ListAssociatedEnvironments` | not listed | `continuum:ListAssociatedEnvironments` |
| `ListCodeFindings` | not listed | `continuum:ListCodeFindings` |
| `ListCodeIssueArtifacts` | not listed | `continuum:ListCodeIssueArtifacts` |
| `ListCodeIssues` | not listed | `continuum:ListCodeIssues` |
| `ListCodeScans` | not listed | `continuum:ListCodeScans` |
| `ListCollectors` | not listed | `continuum:ListCollectors` |
| `ListEnvironments` | not listed | `continuum:ListEnvironments` |
| `ListIntegrations` | not listed | `continuum:ListIntegrations` |
| `PutResourcePolicy` | not listed | `continuum:PutResourcePolicy` |
| `StartIntegrationAuthorization` | not listed | `continuum:StartIntegrationAuthorization` |
| `UpdateCollector` | not listed | `continuum:UpdateCollector`, `iam:PassRole` |
| `UpdateEnvironment` | not listed | `continuum:UpdateEnvironment`, `iam:PassRole` |
| `UpdateIntegration` | not listed | `continuum:UpdateIntegration`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_continuum.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `continuum:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

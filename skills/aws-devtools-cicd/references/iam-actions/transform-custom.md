---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_transform-custom.html
---

# AWS Transform custom IAM actions, resources and condition keys (`transform-custom`)

## Signature / Usage

Use `transform-custom:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `transform-custom` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/transform/latest/userguide/custom-sharing-policy-examples.html (lines 20-68 of its Markdown twin https://docs.aws.amazon.com/transform/latest/userguide/custom-sharing-policy-examples.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "CreateTdShares",
      "Effect": "Allow",
      "Action": "ram:CreateResourceShare",
      "Resource": "*",
      "Condition": {
        "ForAllValues:StringEquals": { "ram:RequestedResourceTypes": "transform-custom:Package" },
        "Null": { "ram:RequestedResourceTypes": "false" }
      }
    },
    {
      "Sid": "AddTdsOrTargetsToShares",
      "Effect": "Allow",
      "Action": "ram:AssociateResourceShare",
      "Resource": "*",
      "Condition": {
        "ForAllValues:StringEquals": { "ram:RequestedResourceTypes": "transform-custom:Package" }
      }
    },
    {
      "Sid": "ManageAndViewShares",
      "Effect": "Allow",
      "Action": [
        "ram:DisassociateResourceShare",
        "ram:DeleteResourceShare",
        "ram:AssociateResourceSharePermission",
        "ram:GetResourceShares",
        "ram:GetResourceShareAssociations",
        "ram:ListResources",
        "ram:ListResourceSharePermissions"
      ],
      "Resource": "*"
    },
    {
      "Sid": "FindTdsAndWriteSharePolicies",
      "Effect": "Allow",
      "Action": [
        "transform-custom:ListTransformationPackageMetadata",
        "transform-custom:PutResourcePolicy",
        "transform-custom:GetResourcePolicy",
        "transform-custom:DeleteResourcePolicy"
      ],
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `transform-custom:BatchCreateFindings` | Grants permission to invoke BatchCreateFindings on AWS Transform custom | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform-custom:BatchUpdateFindings` | Grants permission to invoke BatchUpdateFindings on AWS Transform custom | Write | not listed | not listed |
| `transform-custom:CancelSkillCreationJob` | Grants permission to invoke CancelSkillCreationJob on AWS Transform custom. Does not grant reporting a job's progress or result, which is UpdateSkillCreationJob | Write | skill-creation-job\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:CompleteTransformationPackageUpload` | Grants permission to invoke CompleteTransformationPackageUpload on AWS Transform custom | Write | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:ConnectSource` | Grants permission to invoke ConnectSource on AWS Transform custom | Write | source\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:ContributeKnowledgeItems` | Grants permission to contribute knowledge items to a Transformation Package on AWS Transform custom | Write | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:ConverseStream` | Grants permission to invoke ConverseStream on AWS Transform custom | Write | not listed | not listed |
| `transform-custom:CreateAnalysis` | Grants permission to invoke CreateAnalysis on AWS Transform custom | Write | analysis\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform-custom:CreateCampaign` | Grants permission to invoke CreateCampaign on AWS Transform custom | Write | campaign\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform-custom:CreateRemediation` | Grants permission to invoke CreateRemediation on AWS Transform custom | Write | remediation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform-custom:CreateRemediationPlan` | Grants permission to invoke CreateRemediationPlan on AWS Transform custom | Write | remediation-plan\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform-custom:CreateRepository` | Grants permission to invoke CreateRepository on AWS Transform custom | Write | repository\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform-custom:CreateSource` | Grants permission to invoke CreateSource on AWS Transform custom | Write | source\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform-custom:CreateTransformationPackageUrl` | Grants permission to invoke CreateTransformationPackageUrl on AWS Transform custom | Write | package\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform-custom:DeleteAnalysis` | Grants permission to invoke DeleteAnalysis on AWS Transform custom | Write | analysis\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:DeleteCampaign` | Grants permission to invoke DeleteCampaign on AWS Transform custom | Write | campaign\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:DeleteFinding` | Grants permission to invoke DeleteFinding on AWS Transform custom | Write | finding\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:DeleteKnowledgeItem` | Grants permission to invoke DeleteKnowledgeItem on AWS Transform custom | Write | knowledge-item\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:DeleteRemediation` | Grants permission to invoke DeleteRemediation on AWS Transform custom | Write | remediation\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:DeleteRemediationPlan` | Grants permission to invoke DeleteRemediationPlan on AWS Transform custom | Write | remediation-plan\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:DeleteRepository` | Grants permission to invoke DeleteRepository on AWS Transform custom | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:DeleteResourcePolicy` | Grants permission to delete the resource policy attached to a shareable resource | Permissions management, Write | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:DeleteSource` | Grants permission to invoke DeleteSource on AWS Transform custom | Write | source\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:DeleteTransformationPackage` | Grants permission to invoke DeleteTransformationPackage on AWS Transform custom | Write | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:ExecuteTransformation` | Grants permission to invoke ExecuteTransformation on AWS Transform custom | Write | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetAnalysis` | Grants permission to invoke GetAnalysis on AWS Transform custom | Read | analysis\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetAnalysisArtifactDownloadUrl` | Grants permission to invoke GetAnalysisArtifactDownloadUrl on AWS Transform custom | Read | analysis\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetCampaign` | Grants permission to invoke GetCampaign on AWS Transform custom | Read | campaign\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetFinding` | Grants permission to invoke GetFinding on AWS Transform custom | Read | finding\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetFindingGroups` | Grants permission to invoke GetFindingGroups on AWS Transform custom | Read | not listed | not listed |
| `transform-custom:GetIssueGroup` | Grants permission to invoke GetIssueGroup on AWS Transform custom | Read | issue-group\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetKnowledgeItem` | Grants permission to invoke GetKnowledgeItem on AWS Transform custom | Read | knowledge-item\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetRemediation` | Grants permission to invoke GetRemediation on AWS Transform custom | Read | remediation\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetRemediationPlan` | Grants permission to invoke GetRemediationPlan on AWS Transform custom | Read | remediation-plan\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetRepository` | Grants permission to invoke GetRepository on AWS Transform custom | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetResourcePolicy` | Grants permission to retrieve the resource policy attached to a shareable resource | Read | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetSkillCreationJob` | Grants permission to invoke GetSkillCreationJob on AWS Transform custom | Read | skill-creation-job\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetSource` | Grants permission to invoke GetSource on AWS Transform custom | Read | source\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:GetTransformationPackageUrl` | Grants permission to invoke GetTransformationPackageUrl on AWS Transform custom | Read | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:ListAnalyses` | Grants permission to invoke ListAnalyses on AWS Transform custom | List | not listed | not listed |
| `transform-custom:ListAnalysisArtifacts` | Grants permission to invoke ListAnalysisArtifacts on AWS Transform custom | Read | analysis\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:ListCampaignRepositories` | Grants permission to invoke ListCampaignRepositories on AWS Transform custom | Read | campaign\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:ListCampaigns` | Grants permission to invoke ListCampaign on AWS Transform custom | List | not listed | not listed |
| `transform-custom:ListFindings` | Grants permission to invoke ListFindings on AWS Transform custom | List | not listed | not listed |
| `transform-custom:ListIssueGroups` | Grants permission to invoke ListIssueGroups on AWS Transform custom | List | not listed | not listed |
| `transform-custom:ListKnowledgeItems` | Grants permission to invoke ListKnowledgeItems on AWS Transform custom | List | not listed | not listed |
| `transform-custom:ListRemediationPlans` | Grants permission to invoke ListRemediationPlans on AWS Transform custom | List | not listed | not listed |
| `transform-custom:ListRemediations` | Grants permission to invoke ListRemediations on AWS Transform custom | List | not listed | not listed |
| `transform-custom:ListRepositories` | Grants permission to invoke ListRepositories on AWS Transform custom | List | not listed | not listed |
| `transform-custom:ListSkillCreationJobs` | Grants permission to invoke ListSkillCreationJobs on AWS Transform custom | List | not listed | not listed |
| `transform-custom:ListSources` | Grants permission to invoke ListSources on AWS Transform custom | List | not listed | not listed |
| `transform-custom:ListTagsForResource` | Grants permission to invoke ListTagsForResource on AWS Transform custom | Read | not listed | not listed |
| `transform-custom:ListTransformationPackageMetadata` | Grants permission to invoke ListTransformationPackageMetadata on AWS Transform custom | List | not listed | not listed |
| `transform-custom:ListTransformationPackageShares` | Grants permission to list active shares of a Transformation Package | Read | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:PutResourcePolicy` | Grants permission to attach or replace the resource policy on a shareable resource | Permissions management, Write | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:SendTelemetryEvent` | Grants permission to send a CLI telemetry event | Write | not listed | not listed |
| `transform-custom:ShareTransformationPackage` | Grants permission to share a Transformation Package with another AWS account or AWS Organization | Write | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:StartSkillCreationJob` | Grants permission to invoke StartSkillCreationJob on AWS Transform custom | Write | skill-creation-job\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform-custom:TagResource` | Grants permission to invoke TagResource on AWS Transform custom | Tagging, Write | analysis, campaign, finding, issue-group, knowledge-item, package, remediation, remediation-plan, repository, skill-creation-job, source | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform-custom:UnshareTransformationPackage` | Grants permission to revoke an existing share of a Transformation Package | Write | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:UntagResource` | Grants permission to invoke UntagResource on AWS Transform custom | Tagging, Write | analysis, campaign, finding, issue-group, knowledge-item, package, remediation, remediation-plan, repository, skill-creation-job, source | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform-custom:UpdateAnalysis` | Grants permission to invoke UpdateAnalysis on AWS Transform custom | Write | analysis\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:UpdateCampaign` | Grants permission to invoke UpdateCampaign on AWS Transform custom | Write | campaign\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:UpdateCampaignRepositoryStatus` | Grants permission to invoke UpdateCampaignRepositories on AWS Transform custom | Write | campaign\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:UpdateIssueGroup` | Grants permission to invoke UpdateIssueGroup on AWS Transform custom | Write | issue-group\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:UpdateKnowledgeItemConfiguration` | Grants permission to invoke UpdateKnowledgeItemConfiguration on AWS Transform custom | Write | package\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:UpdateKnowledgeItemStatus` | Grants permission to invoke UpdateKnowledgeItemStatus on AWS Transform custom | Write | knowledge-item\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:UpdateRemediation` | Grants permission to invoke UpdateRemediation on AWS Transform custom | Write | remediation\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:UpdateRemediationPlan` | Grants permission to invoke UpdateRemediationPlan on AWS Transform custom | Write | remediation-plan\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:UpdateRepository` | Grants permission to invoke UpdateRepository on AWS Transform custom | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:UpdateSkillCreationJob` | Grants permission to invoke UpdateSkillCreationJob on AWS Transform custom. Granted to a skill-creation job's executor, which needs only this action and GetSkillCreationJob; it does not grant cancelling a job | Write | skill-creation-job\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:UpdateSource` | Grants permission to invoke UpdateSource on AWS Transform custom | Write | source\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:ReadRepositoryContent` | Grants permission to read the contents of a repository through its source | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `transform-custom:WriteRepositoryContent` | Grants permission to write to a repository through its source | Write | repository\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `analysis` | `arn:${Partition}:transform-custom:${Region}:${Account}:analysis/${AnalysisId}` | `aws:ResourceTag/${TagKey}` |
| `campaign` | `arn:${Partition}:transform-custom:${Region}:${Account}:campaign/${Name}` | `aws:ResourceTag/${TagKey}` |
| `finding` | `arn:${Partition}:transform-custom:${Region}:${Account}:finding/${FindingId}` | `aws:ResourceTag/${TagKey}` |
| `issue-group` | `arn:${Partition}:transform-custom:${Region}:${Account}:issue-group/${IssueGroupId}` | `aws:ResourceTag/${TagKey}` |
| `knowledge-item` | `arn:${Partition}:transform-custom:${Region}:${Account}:package/${TransformationPackageName}/knowledge-item/${Id}` | `aws:ResourceTag/${TagKey}` |
| `package` | `arn:${Partition}:transform-custom:${Region}:${Account}:package/${Name}` | `aws:ResourceTag/${TagKey}` |
| `remediation` | `arn:${Partition}:transform-custom:${Region}:${Account}:remediation/${RemediationId}` | `aws:ResourceTag/${TagKey}` |
| `remediation-plan` | `arn:${Partition}:transform-custom:${Region}:${Account}:remediation-plan/${RemediationPlanId}` | `aws:ResourceTag/${TagKey}` |
| `repository` | `arn:${Partition}:transform-custom:${Region}:${Account}:repository/${RepositoryId}` | `aws:ResourceTag/${TagKey}` |
| `skill-creation-job` | `arn:${Partition}:transform-custom:${Region}:${Account}:skill-creation-job/${SkillCreationJobId}` | `aws:ResourceTag/${TagKey}` |
| `source` | `arn:${Partition}:transform-custom:${Region}:${Account}:source/${Name}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_transform-custom.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/transform/latest/userguide/custom-sharing-policy-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/transform/latest/userguide/custom-sharing-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

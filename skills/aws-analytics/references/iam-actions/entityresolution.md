---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_entityresolution.html
---

# AWS Entity Resolution IAM actions, resources and condition keys (`entityresolution`)

## Signature / Usage

Use `entityresolution:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `entityresolution` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/entityresolution/latest/userguide/security_iam_service-with-iam.html (lines 77-80 of its Markdown twin https://docs.aws.amazon.com/entityresolution/latest/userguide/security_iam_service-with-iam.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a fragment, only the `Action` element of a policy and not a complete policy, from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```text
"Action": [
      "entityresolution:action1",
      "entityresolution:action2"
         ]
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `entityresolution:AddPolicyStatement` | Grants permission to give an AWS service or another account permission to use an AWS Entity Resolution resources | Permissions management, Write | not listed | not listed |
| `entityresolution:BatchDeleteUniqueId` | Grants permission to batch delete unique Id | Write | MatchingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:CreateIdMappingWorkflow` | Grants permission to create a idmapping workflow | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `entityresolution:CreateIdNamespace` | Grants permission to create a IdNamespace | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `entityresolution:CreateMatchingWorkflow` | Grants permission to create a matching workflow | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `entityresolution:CreateSchemaMapping` | Grants permission to create a schema mapping | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `entityresolution:DeleteIdMappingWorkflow` | Grants permission to delete a idmapping workflow | Write | IdMappingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:DeleteIdNamespace` | Grants permission to delete a IdNamespace | Write | IdNamespace\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:DeleteMatchingWorkflow` | Grants permission to delete a matching workflow | Write | MatchingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:DeletePolicyStatement` | Grants permission to delete permission given to an AWS service or another account permission to use an AWS Entity Resolution resources | Permissions management, Write | not listed | not listed |
| `entityresolution:DeleteSchemaMapping` | Grants permission to delete a schema mapping | Write | SchemaMapping\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:GenerateMatchId` | Grants permission to generate match Id | Write | MatchingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:GetIdMappingJob` | Grants permission to get a idmapping job | Read | IdMappingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:GetIdMappingWorkflow` | Grants permission to get a idmapping workflow | Read | IdMappingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:GetIdNamespace` | Grants permission to get a IdNamespace | Read | IdNamespace\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:GetMatchId` | Grants permission to get match Id | Read | MatchingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:GetMatchingJob` | Grants permission to get a matching job | Read | MatchingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:GetMatchingWorkflow` | Grants permission to get a matching workflow | Read | MatchingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:GetPolicy` | Grants permission to get a resource policy for an AWS Entity Resolution resources | Read | not listed | not listed |
| `entityresolution:GetProviderService` | Grants permission to get provider service | Read | ProviderService\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:GetSchemaMapping` | Grants permission to get a schema mapping | Read | SchemaMapping\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:ListIdMappingJobs` | Grants permission to list idmapping jobs | List | IdMappingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:ListIdMappingWorkflows` | Grants permission to list idmapping workflows | List | not listed | not listed |
| `entityresolution:ListIdNamespaces` | Grants permission to list IdNamespaces | List | not listed | not listed |
| `entityresolution:ListMatchingJobs` | Grants permission to list matching jobs | List | MatchingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:ListMatchingWorkflows` | Grants permission to list matching workflows | List | not listed | not listed |
| `entityresolution:ListProviderServices` | Grants permission to list provider service | List | not listed | not listed |
| `entityresolution:ListSchemaMappings` | Grants permission to list schema mappings | List | not listed | not listed |
| `entityresolution:ListTagsForResource` | Grants permission to List tags for a resource | Read | not listed | not listed |
| `entityresolution:PutPolicy` | Grants permission to put a resource policy for an AWS Entity Resolution resources | Permissions management, Write | not listed | not listed |
| `entityresolution:StartIdMappingJob` | Grants permission to start a idmapping job | Write | IdMappingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:StartMatchingJob` | Grants permission to start a matching job | Write | MatchingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:TagResource` | Grants permission to adds tags to a resource | Tagging, Write | IdMappingWorkflow, IdNamespace, MatchingWorkflow, ProviderService, SchemaMapping | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `entityresolution:UntagResource` | Grants permission to untag a resource | Tagging, Write | IdMappingWorkflow, IdNamespace, MatchingWorkflow, ProviderService, SchemaMapping | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `entityresolution:UpdateIdMappingWorkflow` | Grants permission to update a idmapping workflow | Write | IdMappingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:UpdateIdNamespace` | Grants permission to update a IdNamespace | Write | IdNamespace\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:UpdateMatchingWorkflow` | Grants permission to update a matching workflow | Write | MatchingWorkflow\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:UpdateSchemaMapping` | Grants permission to update a schema mapping | Write | SchemaMapping\* | `aws:ResourceTag/${TagKey}` |
| `entityresolution:UseIdNamespace` | Grants permission to give an AWS service or another account permission to use IdNamespace within a workflow | Permissions management, Write | not listed | not listed |
| `entityresolution:UseWorkflow` | Grants permission to give an AWS service or another account permission to use workflow within a IdNamespace | Permissions management, Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `IdMappingWorkflow` | `arn:${Partition}:entityresolution:${Region}:${Account}:idmappingworkflow/${WorkflowName}` | `aws:ResourceTag/${TagKey}` |
| `IdNamespace` | `arn:${Partition}:entityresolution:${Region}:${Account}:idnamespace/${IdNamespaceName}` | `aws:ResourceTag/${TagKey}` |
| `MatchingWorkflow` | `arn:${Partition}:entityresolution:${Region}:${Account}:matchingworkflow/${WorkflowName}` | `aws:ResourceTag/${TagKey}` |
| `ProviderService` | `arn:${Partition}:entityresolution:${Region}:${Account}:providerservice/${ProviderName}/${ProviderServiceName}` | `aws:ResourceTag/${TagKey}` |
| `SchemaMapping` | `arn:${Partition}:entityresolution:${Region}:${Account}:schemamapping/${SchemaName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a key that is present in the request the user makes to the entity resolution service | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair | String |
| `aws:TagKeys` | Filters access by the list of all the tag key names present in the request the user makes to the entity resolution service | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddPolicyStatement` | not listed | `entityresolution:AddPolicyStatement` |
| `BatchDeleteUniqueId` | not listed | `entityresolution:BatchDeleteUniqueId` |
| `CreateIdMappingWorkflow` | not listed | `entityresolution:CreateIdMappingWorkflow`, `entityresolution:TagResource`, `iam:PassRole` |
| `CreateIdNamespace` | not listed | `entityresolution:CreateIdNamespace`, `entityresolution:TagResource`, `iam:PassRole` |
| `CreateMatchingWorkflow` | not listed | `entityresolution:CreateMatchingWorkflow`, `entityresolution:TagResource`, `iam:PassRole` |
| `CreateSchemaMapping` | not listed | `entityresolution:CreateSchemaMapping`, `entityresolution:TagResource` |
| `DeleteIdMappingWorkflow` | not listed | `entityresolution:DeleteIdMappingWorkflow` |
| `DeleteIdNamespace` | not listed | `entityresolution:DeleteIdNamespace` |
| `DeleteMatchingWorkflow` | not listed | `entityresolution:DeleteMatchingWorkflow` |
| `DeletePolicyStatement` | not listed | `entityresolution:DeletePolicyStatement` |
| `DeleteSchemaMapping` | not listed | `entityresolution:DeleteSchemaMapping` |
| `GenerateMatchId` | not listed | `entityresolution:GenerateMatchId` |
| `GetIdMappingJob` | not listed | `entityresolution:GetIdMappingJob` |
| `GetIdMappingWorkflow` | not listed | `entityresolution:GetIdMappingWorkflow` |
| `GetIdNamespace` | not listed | `entityresolution:GetIdNamespace` |
| `GetMatchId` | not listed | `entityresolution:GetMatchId` |
| `GetMatchingJob` | not listed | `entityresolution:GetMatchingJob` |
| `GetMatchingWorkflow` | not listed | `entityresolution:GetMatchingWorkflow` |
| `GetPolicy` | not listed | `entityresolution:GetPolicy` |
| `GetProviderService` | not listed | `entityresolution:GetProviderService` |
| `GetSchemaMapping` | not listed | `entityresolution:GetSchemaMapping` |
| `ListIdMappingJobs` | not listed | `entityresolution:ListIdMappingJobs` |
| `ListIdMappingWorkflows` | not listed | `entityresolution:ListIdMappingWorkflows` |
| `ListIdNamespaces` | not listed | `entityresolution:ListIdNamespaces` |
| `ListMatchingJobs` | not listed | `entityresolution:ListMatchingJobs` |
| `ListMatchingWorkflows` | not listed | `entityresolution:ListMatchingWorkflows` |
| `ListProviderServices` | not listed | `entityresolution:ListProviderServices` |
| `ListSchemaMappings` | not listed | `entityresolution:ListSchemaMappings` |
| `ListTagsForResource` | not listed | `entityresolution:ListTagsForResource` |
| `PutPolicy` | not listed | `entityresolution:PutPolicy` |
| `StartIdMappingJob` | not listed | `entityresolution:StartIdMappingJob`, `entityresolution:UseIdNamespace`, `iam:PassRole` |
| `StartMatchingJob` | not listed | `entityresolution:StartMatchingJob` |
| `TagResource` | not listed | `entityresolution:TagResource` |
| `UntagResource` | not listed | `entityresolution:UntagResource` |
| `UpdateIdMappingWorkflow` | not listed | `entityresolution:UpdateIdMappingWorkflow`, `iam:PassRole` |
| `UpdateIdNamespace` | not listed | `entityresolution:UpdateIdNamespace`, `iam:PassRole` |
| `UpdateMatchingWorkflow` | not listed | `entityresolution:UpdateMatchingWorkflow`, `iam:PassRole` |
| `UpdateSchemaMapping` | not listed | `entityresolution:UpdateSchemaMapping` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_entityresolution.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/entityresolution/latest/userguide/security_iam_service-with-iam.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/entityresolution/latest/userguide/security_iam_service-with-iam.md). The policy example in Signature / Usage (a fragment, only the `Action` element of a policy and not a complete policy) is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 77-80 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{action1}}`); only the braces were removed, leaving the values unchanged.
- No complete policy example: the example above (https://docs.aws.amazon.com/entityresolution/latest/userguide/security_iam_service-with-iam.html) is only the `Action` element, and `action1` and `action2` are placeholders, not action names. No page of the AWS Entity Resolution User Guide and the AWS Entity Resolution API Reference (all pages searched, retrieved 2026-12-24) contains a complete JSON policy example whose `Action` or `NotAction` names `entityresolution:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

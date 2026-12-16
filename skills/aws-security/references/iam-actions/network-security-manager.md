---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-security-manager.html
---

# AWS Network Security Manager IAM actions, resources and condition keys (`network-security-manager`)

## Signature / Usage

Use `network-security-manager:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `network-security-manager` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/network-security-manager/latest/devguide/security_iam_id-based-policy-examples.html (lines 85-97 of its Markdown twin https://docs.aws.amazon.com/network-security-manager/latest/devguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "network-security-manager:Get*",
                "network-security-manager:List*"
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
| `network-security-manager:CreateDeployment` | Grants permission to create a deployment | Write | policy\*, policy-snapshot\*, scope\*, scope-snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:CreateDeploymentSnapshot` | Grants permission to create a snapshot of a deployment | Write | deployment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:CreatePolicy` | Grants permission to create a policy | Write | rule, rule-snapshot, template, template-snapshot | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:CreatePolicySnapshot` | Grants permission to create a snapshot of a policy | Write | policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:CreateRule` | Grants permission to create a rule | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:CreateRuleSnapshot` | Grants permission to create a snapshot of a rule | Write | rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:CreateScope` | Grants permission to create a scope | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:CreateScopeSnapshot` | Grants permission to create a snapshot of a scope | Write | scope\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:CreateTemplate` | Grants permission to create a template | Write | rule\*, rule-snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:CreateTemplateSnapshot` | Grants permission to create a snapshot of a template | Write | template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:DeleteAdminAccount` | Grants permission to remove a Network Security Manager administrator account | Write | not listed | not listed |
| `network-security-manager:DeleteDeployment` | Grants permission to delete a deployment | Write | deployment\*, deployment-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:DeletePolicy` | Grants permission to delete a policy | Write | policy\*, policy-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:DeleteRule` | Grants permission to delete a rule | Write | rule\*, rule-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:DeleteScope` | Grants permission to delete a scope | Write | scope\*, scope-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:DeleteTemplate` | Grants permission to delete a template | Write | template\*, template-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:GenerateRuleConfiguration` | Grants permission to generate a rule configuration from a natural-language prompt | Write | not listed | not listed |
| `network-security-manager:GetAdminAccount` | Grants permission to retrieve a Network Security Manager administrator account | Read | not listed | not listed |
| `network-security-manager:GetDeployment` | Grants permission to retrieve a deployment | Read | deployment\*, deployment-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:GetPolicy` | Grants permission to retrieve a policy | Read | policy\*, policy-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:GetRule` | Grants permission to retrieve a rule | Read | rule\*, rule-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:GetScope` | Grants permission to retrieve a scope | Read | scope\*, scope-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:GetTemplate` | Grants permission to retrieve a template | Read | template\*, template-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:ListAdminAccounts` | Grants permission to list Network Security Manager administrator accounts | List | not listed | not listed |
| `network-security-manager:ListAggregateResourceSynchronizationStatuses` | Grants permission to list aggregate resource synchronization statuses across the caller's deployments | Read | not listed | not listed |
| `network-security-manager:ListDeploymentSnapshots` | Grants permission to list the snapshots of a deployment | Read | deployment\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:ListDeployments` | Grants permission to list deployments | List | not listed | not listed |
| `network-security-manager:ListEntityCoverages` | Grants permission to list the protected resources covered by a Network Security Manager policy | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:ListPolicies` | Grants permission to list policies | List | not listed | not listed |
| `network-security-manager:ListPolicySnapshots` | Grants permission to list the snapshots of a policy | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:ListProtectedResourceCoverages` | Grants permission to list the Network Security Manager entities that cover a protected resource | Read | not listed | `network-security-manager:ProtectedResourceArn` |
| `network-security-manager:ListResourceAssociations` | Grants permission to list the associations of a Network Security Manager resource | Read | deployment\*, deployment-snapshot\*, policy\*, policy-snapshot\*, rule\*, rule-snapshot\*, scope\*, scope-snapshot\*, template\*, template-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:ListResourceSynchronizationStatuses` | Grants permission to list resource synchronization statuses for a deployment | Read | deployment\*, deployment-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:ListRuleSnapshots` | Grants permission to list the snapshots of a rule | Read | rule\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:ListRules` | Grants permission to list rules | List | not listed | not listed |
| `network-security-manager:ListScopeSnapshots` | Grants permission to list the snapshots of a scope | Read | scope\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:ListScopes` | Grants permission to list scopes | List | not listed | not listed |
| `network-security-manager:ListTagsForResource` | Grants permission to list the tags of a Network Security Manager resource | Read | deployment, deployment-snapshot, policy, policy-snapshot, rule, rule-snapshot, scope, scope-snapshot, template, template-snapshot | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:ListTemplateSnapshots` | Grants permission to list the snapshots of a template | Read | template\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:ListTemplates` | Grants permission to list templates | List | not listed | not listed |
| `network-security-manager:PutAdminAccount` | Grants permission to set a Network Security Manager administrator account | Write | not listed | not listed |
| `network-security-manager:TagResource` | Grants permission to add or overwrite tags on a Network Security Manager resource | Tagging, Write | deployment, deployment-snapshot, policy, policy-snapshot, rule, rule-snapshot, scope, scope-snapshot, template, template-snapshot | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:UntagResource` | Grants permission to remove tags from a Network Security Manager resource | Tagging, Write | deployment, deployment-snapshot, policy, policy-snapshot, rule, rule-snapshot, scope, scope-snapshot, template, template-snapshot | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-security-manager:UpdateDeployment` | Grants permission to update a deployment | Write | deployment\*, policy, policy-snapshot, scope, scope-snapshot | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:UpdatePolicy` | Grants permission to update a policy | Write | policy\*, rule, rule-snapshot, template, template-snapshot | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:UpdateRule` | Grants permission to update a rule | Write | rule\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:UpdateScope` | Grants permission to update a scope | Write | scope\* | `aws:ResourceTag/${TagKey}` |
| `network-security-manager:UpdateTemplate` | Grants permission to update a template | Write | rule, rule-snapshot, template\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `deployment` | `arn:${Partition}:network-security-manager:${Region}:${Account}:deployment:${DeploymentId}` | `aws:ResourceTag/${TagKey}` |
| `deployment-snapshot` | `arn:${Partition}:network-security-manager:${Region}:${Account}:deployment:${DeploymentId}:${VersionNumber}` | `aws:ResourceTag/${TagKey}` |
| `policy` | `arn:${Partition}:network-security-manager:${Region}:${Account}:policy:${PolicyId}` | `aws:ResourceTag/${TagKey}` |
| `policy-snapshot` | `arn:${Partition}:network-security-manager:${Region}:${Account}:policy:${PolicyId}:${VersionNumber}` | `aws:ResourceTag/${TagKey}` |
| `rule` | `arn:${Partition}:network-security-manager:${Region}:${Account}:rule:${RuleId}` | `aws:ResourceTag/${TagKey}` |
| `rule-snapshot` | `arn:${Partition}:network-security-manager:${Region}:${Account}:rule:${RuleId}:${VersionNumber}` | `aws:ResourceTag/${TagKey}` |
| `scope` | `arn:${Partition}:network-security-manager:${Region}:${Account}:scope:${ScopeId}` | `aws:ResourceTag/${TagKey}` |
| `scope-snapshot` | `arn:${Partition}:network-security-manager:${Region}:${Account}:scope:${ScopeId}:${VersionNumber}` | `aws:ResourceTag/${TagKey}` |
| `template` | `arn:${Partition}:network-security-manager:${Region}:${Account}:template:${TemplateId}` | `aws:ResourceTag/${TagKey}` |
| `template-snapshot` | `arn:${Partition}:network-security-manager:${Region}:${Account}:template:${TemplateId}:${VersionNumber}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `network-security-manager:ProtectedResourceArn` | Filters access by the ARN of the protected resource whose coverage is being listed | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateDeployment` | not listed | `network-security-manager:CreateDeployment`, `network-security-manager:TagResource` |
| `CreateDeploymentSnapshot` | not listed | `network-security-manager:CreateDeploymentSnapshot`, `network-security-manager:TagResource` |
| `CreatePolicy` | not listed | `network-security-manager:CreatePolicy`, `network-security-manager:TagResource` |
| `CreatePolicySnapshot` | not listed | `network-security-manager:CreatePolicySnapshot`, `network-security-manager:TagResource` |
| `CreateRule` | not listed | `network-security-manager:CreateRule`, `network-security-manager:TagResource` |
| `CreateRuleSnapshot` | not listed | `network-security-manager:CreateRuleSnapshot`, `network-security-manager:TagResource` |
| `CreateScope` | not listed | `network-security-manager:CreateScope`, `network-security-manager:TagResource` |
| `CreateScopeSnapshot` | not listed | `network-security-manager:CreateScopeSnapshot`, `network-security-manager:TagResource` |
| `CreateTemplate` | not listed | `network-security-manager:CreateTemplate`, `network-security-manager:TagResource` |
| `CreateTemplateSnapshot` | not listed | `network-security-manager:CreateTemplateSnapshot`, `network-security-manager:TagResource` |
| `DeleteAdminAccount` | not listed | `network-security-manager:DeleteAdminAccount` |
| `DeleteDeployment` | not listed | `network-security-manager:DeleteDeployment` |
| `DeletePolicy` | not listed | `network-security-manager:DeletePolicy` |
| `DeleteRule` | not listed | `network-security-manager:DeleteRule` |
| `DeleteScope` | not listed | `network-security-manager:DeleteScope` |
| `DeleteTemplate` | not listed | `network-security-manager:DeleteTemplate` |
| `GenerateRuleConfiguration` | not listed | `network-security-manager:GenerateRuleConfiguration` |
| `GetAdminAccount` | not listed | `network-security-manager:GetAdminAccount` |
| `GetDeployment` | not listed | `network-security-manager:GetDeployment` |
| `GetPolicy` | not listed | `network-security-manager:GetPolicy` |
| `GetRule` | not listed | `network-security-manager:GetRule` |
| `GetScope` | not listed | `network-security-manager:GetScope` |
| `GetTemplate` | not listed | `network-security-manager:GetTemplate` |
| `ListAdminAccounts` | not listed | `network-security-manager:ListAdminAccounts` |
| `ListAggregateResourceSynchronizationStatuses` | not listed | `network-security-manager:ListAggregateResourceSynchronizationStatuses` |
| `ListDeploymentSnapshots` | not listed | `network-security-manager:ListDeploymentSnapshots` |
| `ListDeployments` | not listed | `network-security-manager:ListDeployments` |
| `ListEntityCoverages` | not listed | `network-security-manager:ListEntityCoverages` |
| `ListPolicies` | not listed | `network-security-manager:ListPolicies` |
| `ListPolicySnapshots` | not listed | `network-security-manager:ListPolicySnapshots` |
| `ListProtectedResourceCoverages` | not listed | `network-security-manager:ListProtectedResourceCoverages` |
| `ListResourceAssociations` | not listed | `network-security-manager:ListResourceAssociations` |
| `ListResourceSynchronizationStatuses` | not listed | `network-security-manager:ListResourceSynchronizationStatuses` |
| `ListRuleSnapshots` | not listed | `network-security-manager:ListRuleSnapshots` |
| `ListRules` | not listed | `network-security-manager:ListRules` |
| `ListScopeSnapshots` | not listed | `network-security-manager:ListScopeSnapshots` |
| `ListScopes` | not listed | `network-security-manager:ListScopes` |
| `ListTagsForResource` | not listed | `network-security-manager:ListTagsForResource` |
| `ListTemplateSnapshots` | not listed | `network-security-manager:ListTemplateSnapshots` |
| `ListTemplates` | not listed | `network-security-manager:ListTemplates` |
| `PutAdminAccount` | not listed | `network-security-manager:PutAdminAccount` |
| `TagResource` | not listed | `network-security-manager:TagResource` |
| `UntagResource` | not listed | `network-security-manager:UntagResource` |
| `UpdateDeployment` | not listed | `network-security-manager:UpdateDeployment` |
| `UpdatePolicy` | not listed | `network-security-manager:UpdatePolicy` |
| `UpdateRule` | not listed | `network-security-manager:UpdateRule` |
| `UpdateScope` | not listed | `network-security-manager:UpdateScope` |
| `UpdateTemplate` | not listed | `network-security-manager:UpdateTemplate` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-security-manager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/network-security-manager/latest/devguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/network-security-manager/latest/devguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devops-agent.html
---

# AWS DevOps Agent Service IAM actions, resources and condition keys (`aidevops`)

## Signature / Usage

Use `aidevops:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `aidevops` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/devopsagent/latest/userguide/aws-devops-agent-security-devops-agent-iam-permissions.html (lines 370-386 of its Markdown twin https://docs.aws.amazon.com/devopsagent/latest/userguide/aws-devops-agent-security-devops-agent-iam-permissions.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AIDevOpsAgentReadOnlyAccess",
      "Effect": "Allow",
      "Action": [
        "aidevops:DescribePrivateConnection",
        "aidevops:DescribeServices",
        "aidevops:Get*",
        "aidevops:List*",
        "aidevops:SearchServiceAccessibleResource"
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
| `aidevops:AssociateService` | Grants permission to associate service | Write | agentspace\* | `aidevops:ServiceType`, `aws:ResourceTag/${TagKey}` |
| `aidevops:BatchCreateAccessProfileAssignment` | Grants permission to assign principals to an access profile | Write | access-profile\*, agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:BatchDeleteAccessProfileAssignment` | Grants permission to unassign principals from an access profile | Write | access-profile\*, agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:BatchDeleteAccessProfileEntitlement` | Grants permission to delete entitlements from an access profile | Write | access-profile\*, agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:BatchPutAccessProfileEntitlement` | Grants permission to put entitlements on an access profile | Write | access-profile\*, agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:CompleteUserAssociation` | Grants permission to complete the caller's per-user association connection | Write | agentspace\*, associations\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:CreateAccessProfile` | Grants permission to create an access profile | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:CreateAccessToken` | Grants permission to create an access token | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:CreateAgentSpace` | Grants permission to create agentspace | Write | agentspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aidevops:CreateAsset` | Grants permission to create an asset | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:CreateAssetFile` | Grants permission to create an asset file | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:CreateBacklogTask` | Grants permission to create a new backlog task | Write | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:CreateChat` | Grants permission to create a chat | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:CreateKnowledgeItem` | Grants permission to create a new knowledge item | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:CreateOneTimeLoginSession` | Grants permission to generate secure one-time session for initiating off-console Application login | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:CreatePrivateConnection` | Grants permission to create a private connection | Write | private-connection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aidevops:CreateTrigger` | Grants permission to create a trigger | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DeleteAccessProfile` | Grants permission to delete an access profile | Write | access-profile\*, agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DeleteAgentSpace` | Grants permission to delete agentspace | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DeleteAsset` | Grants permission to delete an asset | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DeleteAssetFile` | Grants permission to delete an asset file | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DeleteKnowledgeItem` | Grants permission to delete a knowledge item | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DeletePrivateConnection` | Grants permission to delete a private connection | Write | private-connection\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DeleteTrigger` | Grants permission to delete a trigger | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DeleteUserAssociation` | Grants permission to delete the caller's per-user association connection | Write | agentspace\*, associations\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DeregisterService` | Grants permission to deregister a service | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DescribePrivateConnection` | Grants permission to describe a private connection | Read | private-connection\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DescribeServices` | Grants permission to describe support services | Read | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DescribeSupportLevel` | Grants permission to describe customer support level | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DisableOperatorApp` | Grants permission to disable the Operator App access to the given AgentSpace | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:DisassociateService` | Grants permission to disassociate service | Write | agentspace\*, associations\* | `aidevops:ServiceType`, `aws:ResourceTag/${TagKey}` |
| `aidevops:DiscoverTopology` | Grants permission to discover topology information | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:EnableOperatorApp` | Grants permission to enable the Operator App to access the given AgentSpace | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:EndChatForCase` | Grants permission to end a chat for a case | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:GetAccessProfile` | Grants permission to get an access profile | Read | access-profile\*, agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:GetAccessToken` | Grants permission to get access token details | Read | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:GetAccountUsage` | Grants permission to retrieve account usage information | Read | not listed | not listed |
| `aidevops:GetAgentSpace` | Grants permission to get agentspace | Read | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:GetAsset` | Grants permission to get an asset | Read | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:GetAssetContent` | Grants permission to get asset content | Read | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:GetAssetFile` | Grants permission to get an asset file | Read | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:GetAssociation` | Grants permission to get association | Read | agentspace\*, associations\* | `aidevops:ServiceType`, `aws:ResourceTag/${TagKey}` |
| `aidevops:GetBacklogTask` | Grants permission to get a backlog task | Read | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:GetCatalogCapability` | Grants permission to get a capability from the catalog | Read | not listed | not listed |
| `aidevops:GetChat` | Grants permission to get a chat | Read | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:GetKnowledgeGraph` | Grants permission to get the knowledge graph of an agentspace | Read | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:GetKnowledgeItem` | Grants permission to get a knowledge item | Read | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:GetOperatorApp` | Grants permission to get operator auth config for any enabled auth flow | Read | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:GetPlan` | Grants permission to get a mitigation plan | Read | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:GetRecommendation` | Grants permission to get a recommendation | Read | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:GetService` | Grants permission to get services | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:GetTrigger` | Grants permission to get a trigger | Read | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:GetUserAssociation` | Grants permission to get the caller's per-user association connection | Read | agentspace\*, associations\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:InitiateChatForCase` | Grants permission to initiate a chat for a case | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:InitiateServiceRegistration` | Grants permission to initiate the OAuth registration flow for a third-party service | Write | not listed | not listed |
| `aidevops:InitiateUserAssociation` | Grants permission to initiate the caller's per-user association connection | Write | agentspace\*, associations\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListAccessProfileAssignments` | Grants permission to list the assignments of an access profile | List | access-profile\*, agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListAccessProfileEntitlements` | Grants permission to list the entitlements of an access profile | List | access-profile\*, agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListAccessProfiles` | Grants permission to list access profiles | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListAccessTokens` | Grants permission to list access tokens | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListAgentSpaceMetrics` | Grants permission to list the investigation metrics of an agent space | Read | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListAgentSpaces` | Grants permission to list agentspace | List | not listed | not listed |
| `aidevops:ListAssetChanges` | Grants permission to list asset changes | List | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:ListAssetFiles` | Grants permission to list asset files | List | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:ListAssetTypes` | Grants permission to list asset types | List | not listed | not listed |
| `aidevops:ListAssetVersions` | Grants permission to list asset versions | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListAssets` | Grants permission to list assets | List | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:ListAssociations` | Grants permission to list associations | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListBacklogTasks` | Grants permission to list backlog tasks | List | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:ListCatalogCapabilities` | Grants permission to list capabilities in the catalog | List | not listed | not listed |
| `aidevops:ListCatalogCapabilityFiles` | Grants permission to list the files in a capability from the catalog | List | not listed | not listed |
| `aidevops:ListCatalogCapabilityTypes` | Grants permission to list the capability types in the catalog | List | not listed | not listed |
| `aidevops:ListChats` | Grants permission to list chats | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListExecutions` | Grants permission to list executions | List | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:ListGoals` | Grants permission to list goals | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListJournalRecords` | Grants permission to list journal records | List | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:ListKnowledgeItemVersions` | Grants permission to list knowledge item versions | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListKnowledgeItems` | Grants permission to list knowledge items | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListPendingMessages` | Grants permission to list pending messages | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListPrivateConnections` | Grants permission to list private connections | List | not listed | not listed |
| `aidevops:ListRecommendations` | Grants permission to list recommendations | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListServices` | Grants permission to list services | List | not listed | not listed |
| `aidevops:ListTagsForResource` | Grants permission to list tags for a resource | Read | agentspace, private-connection, service | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aidevops:ListTriggers` | Grants permission to list triggers | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListUserAssociations` | Grants permission to list the caller's per-user association connections | List | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ListWebhooks` | Grants permission to list webhooks for association | List | agentspace\*, associations\* | `aidevops:ServiceType`, `aws:ResourceTag/${TagKey}` |
| `aidevops:RegisterService` | Grants permission to register specific service | Write | service\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aidevops:RevokeAccessToken` | Grants permission to revoke an access token | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:RotateAccessToken` | Grants permission to rotate an access token | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:SearchAssets` | Grants permission to search assets | Read | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:SearchServiceAccessibleResource` | Grants permission to look up a registered service accessible resources | Read | not listed | not listed |
| `aidevops:SendMessage` | Grants permission to send chat messages | Write | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:StopPlan` | Grants permission to stop a mitigation plan | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:TagResource` | Grants permission to tag a resource | Tagging, Write | agentspace, private-connection, service | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aidevops:UntagResource` | Grants permission to untag a resource | Tagging, Write | agentspace, private-connection, service | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aidevops:UpdateAccessProfile` | Grants permission to update an access profile | Write | access-profile\*, agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateAccessProfilesOrder` | Grants permission to update the order of access profiles | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateAgentSpace` | Grants permission to update agentspace | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateApprovalAction` | Grants permission to update an approval action (approve or reject) for an agent tool invocation | Write | agentspace\* | `aidevops:ApprovalTarget`, `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateAsset` | Grants permission to update an asset | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateAssetFile` | Grants permission to update an asset file | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateAssociation` | Grants permission to update association | Write | agentspace\*, associations\* | `aidevops:ServiceType`, `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateBacklogTask` | Grants permission to update a task | Write | agentspace\* | `aidevops:SourceAgentSpaceArn`, `aidevops:TargetAgentSpaceArn`, `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateChat` | Grants permission to update a chat | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateGoal` | Grants permission to update a goal | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateKnowledgeItem` | Grants permission to update a knowledge item | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateOperatorAppIdpConfig` | Grants permission to update the external Identity Provider configuration for the Operator App | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdatePrivateConnectionCertificate` | Grants permission to update a private connection certificate | Write | private-connection\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateRecommendation` | Grants permission to update a recommendation | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateTrigger` | Grants permission to update a trigger | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:UpdateUserAssociation` | Grants permission to update the caller's per-user association connection | Write | agentspace\*, associations\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:ValidateAwsAssociations` | Grants permission to validate aws association | Write | agentspace\* | `aws:ResourceTag/${TagKey}` |
| `aidevops:AllowVendedLogDeliveryForResource` | Grants permission to authorize vended logs | Permissions management, Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `access-profile` | `arn:${Partition}:aidevops:${Region}:${Account}:agentspace/${AgentSpaceId}/access-profile/${AccessProfileId}` | not listed |
| `agentspace` | `arn:${Partition}:aidevops:${Region}:${Account}:agentspace/${AgentSpaceId}` | `aws:ResourceTag/${TagKey}` |
| `asset` | `arn:${Partition}:aidevops:${Region}:${Account}:agentspace/${AgentSpaceId}/asset/${AssetId}` | not listed |
| `associations` | `arn:${Partition}:aidevops:${Region}:${Account}:agentspace/${AgentSpaceId}/association/${AssociationId}` | not listed |
| `private-connection` | `arn:${Partition}:aidevops:${Region}:${Account}:private-connection/${Name}` | `aws:ResourceTag/${TagKey}` |
| `service` | `arn:${Partition}:aidevops:${Region}:${Account}:service/${ServiceId}` | `aws:ResourceTag/${TagKey}` |
| `trigger` | `arn:${Partition}:aidevops:${Region}:${Account}:agentspace/${AgentSpaceId}/trigger/${TriggerId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aidevops:ApprovalTarget` | Filters access by the approvalTarget parameter in the request. TOOL\_CALL is an approval for a single agent tool call. PLAN is an approval for a mitigation plan stage or its rollback. Defaults to TOOL\_CALL | String |
| `aidevops:ServiceType` | Filters access by the type of service in the association, such as github, slack, aws or sourceAws. Set by the service from the association's configuration, not supplied by the caller | String |
| `aidevops:SourceAgentSpaceArn` | Filters access by the source AgentSpace ARN on the request. Set by the service from the request context, not supplied by the caller | ARN |
| `aidevops:TargetAgentSpaceArn` | Filters access by the target AgentSpace ARN on the request. Set by the service from the request context, not supplied by the caller | ARN |
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateService` | not listed | `aidevops:AssociateService`, `iam:PassRole` |
| `CreateAgentSpace` | not listed | `aidevops:CreateAgentSpace`, `aidevops:TagResource` |
| `CreatePrivateConnection` | not listed | `aidevops:CreatePrivateConnection`, `aidevops:TagResource` |
| `DeleteAgentSpace` | not listed | `aidevops:DeleteAgentSpace` |
| `DeletePrivateConnection` | not listed | `aidevops:DeletePrivateConnection` |
| `DeregisterService` | not listed | `aidevops:DeregisterService` |
| `DescribePrivateConnection` | not listed | `aidevops:DescribePrivateConnection` |
| `DisableOperatorApp` | not listed | `aidevops:DisableOperatorApp` |
| `DisassociateService` | not listed | `aidevops:DisassociateService` |
| `EnableOperatorApp` | not listed | `aidevops:EnableOperatorApp`, `iam:PassRole` |
| `GetAgentSpace` | not listed | `aidevops:GetAgentSpace` |
| `GetAssociation` | not listed | `aidevops:GetAssociation` |
| `GetOperatorApp` | not listed | `aidevops:GetOperatorApp` |
| `GetService` | not listed | `aidevops:GetService` |
| `ListAgentSpaces` | not listed | `aidevops:ListAgentSpaces` |
| `ListAssociations` | not listed | `aidevops:ListAssociations` |
| `ListPrivateConnections` | not listed | `aidevops:ListPrivateConnections` |
| `ListServices` | not listed | `aidevops:ListServices` |
| `ListTagsForResource` | not listed | `aidevops:ListTagsForResource` |
| `ListWebhooks` | not listed | `aidevops:ListWebhooks` |
| `RegisterService` | not listed | `aidevops:RegisterService`, `aidevops:TagResource`, `iam:PassRole` |
| `TagResource` | not listed | `aidevops:TagResource` |
| `UntagResource` | not listed | `aidevops:UntagResource` |
| `UpdateAgentSpace` | not listed | `aidevops:UpdateAgentSpace` |
| `UpdateAssociation` | not listed | `aidevops:UpdateAssociation`, `iam:PassRole` |
| `UpdateOperatorAppIdpConfig` | not listed | `aidevops:UpdateOperatorAppIdpConfig` |
| `UpdatePrivateConnectionCertificate` | not listed | `aidevops:UpdatePrivateConnectionCertificate` |
| `ValidateAwsAssociations` | not listed | `aidevops:ValidateAwsAssociations` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devops-agent.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/devopsagent/latest/userguide/aws-devops-agent-security-devops-agent-iam-permissions.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/devopsagent/latest/userguide/aws-devops-agent-security-devops-agent-iam-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 28 entries for this prefix (the rows of "API operations and the actions they authorize"). For 35 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)

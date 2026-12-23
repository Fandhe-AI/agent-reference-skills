---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_finops-agent.html
---

# AWS Ops Agent for FinOps IAM actions, resources and condition keys (`finops-agent`)

## Signature / Usage

Use `finops-agent:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `finops-agent` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/finops-agent/latest/userguide/setting-up.html (lines 601-619 of its Markdown twin https://docs.aws.amazon.com/finops-agent/latest/userguide/setting-up.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "OpsAgentFinOpsSpecialist",
      "Effect": "Allow",
      "Action": [
        "finops-agent:CreateConversation",
        "finops-agent:CreateTurn",
        "finops-agent:GetTurn",
        "finops-agent:CancelTurn"
      ],
      "Resource": [
        "finops-agent-space-arn",
        "finops-agent-space-arn/*"
      ]
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `finops-agent:AcceptAgentRequest` | Grants permission to accept a pending approval request from the agent | Write | agentspace\* | not listed |
| `finops-agent:CancelTask` | Grants permission to cancel a task | Write | agentspace\* | not listed |
| `finops-agent:CancelTurn` | Grants permission to cancel an in-progress conversation turn | Write | agentspace\* | not listed |
| `finops-agent:CreateAgentSpace` | Grants permission to create a new Ops Agent for FinOps workspace | Write | not listed | not listed |
| `finops-agent:CreateAutomation` | Grants permission to create a reusable automation | Write | agentspace\* | not listed |
| `finops-agent:CreateConnection` | Grants permission to create a connection | Write | agentspace\*, integration\* | not listed |
| `finops-agent:CreateConversation` | Grants permission to create a new conversation with the agent | Write | agentspace\* | not listed |
| `finops-agent:CreateDocument` | Grants permission to create a document | Write | agentspace\* | not listed |
| `finops-agent:CreateIntegration` | Grants permission to create a third-party integration | Write | not listed | not listed |
| `finops-agent:CreateOneTimeLoginSession` | Grants permission to create a one-time login session for the Ops Agent for FinOps web application | Write | agentspace\* | not listed |
| `finops-agent:CreateTask` | Grants permission to create a task | Write | agentspace\* | not listed |
| `finops-agent:CreateTurn` | Grants permission to create a new turn in a conversation | Write | agentspace\* | not listed |
| `finops-agent:DeleteAgentSpace` | Grants permission to delete an Ops Agent for FinOps workspace | Write | agentspace\* | not listed |
| `finops-agent:DeleteArtifact` | Grants permission to delete an artifact and its content | Write | agentspace\* | not listed |
| `finops-agent:DeleteAutomation` | Grants permission to delete an automation | Write | automation\* | not listed |
| `finops-agent:DeleteConnection` | Grants permission to delete a connection | Write | connection\* | not listed |
| `finops-agent:DeleteDocument` | Grants permission to delete a document | Write | document\* | not listed |
| `finops-agent:DeleteIntegration` | Grants permission to delete a third-party integration | Write | integration\* | not listed |
| `finops-agent:GetAgentRequest` | Grants permission to view details of a pending approval request from the agent | Read | agentspace\* | not listed |
| `finops-agent:GetAgentSpace` | Grants permission to view details of an Ops Agent for FinOps workspace | Read | agentspace\* | not listed |
| `finops-agent:GetArtifactContent` | Grants permission to download artifact content | Read | agentspace\* | not listed |
| `finops-agent:GetArtifactMetadata` | Grants permission to view artifact metadata | Read | agentspace\* | not listed |
| `finops-agent:GetAutomation` | Grants permission to view details of an automation | Read | automation\* | not listed |
| `finops-agent:GetConnection` | Grants permission to view details of a connection | Read | connection\* | not listed |
| `finops-agent:GetDocumentContent` | Grants permission to download document content | Read | document\* | not listed |
| `finops-agent:GetDocumentMetadata` | Grants permission to view document metadata | Read | document\* | not listed |
| `finops-agent:GetIntegration` | Grants permission to view details of a third-party integration | Read | integration\* | not listed |
| `finops-agent:GetOrganizationAccess` | Grants permission to view the organization-wide access setting in AWS Ops Agent for FinOps | Read | not listed | not listed |
| `finops-agent:GetTask` | Grants permission to view details of a task | Read | agentspace\* | not listed |
| `finops-agent:GetTurn` | Grants permission to view details of a conversation turn | Read | agentspace\* | not listed |
| `finops-agent:ListAgentSpaces` | Grants permission to list all Ops Agent for FinOps workspaces in the account | List | not listed | not listed |
| `finops-agent:ListArtifacts` | Grants permission to list artifacts | List | agentspace\* | not listed |
| `finops-agent:ListAutomations` | Grants permission to list automations | List | agentspace\* | not listed |
| `finops-agent:ListConnections` | Grants permission to list connections | List | agentspace\* | not listed |
| `finops-agent:ListConversations` | Grants permission to list conversations | List | agentspace\* | not listed |
| `finops-agent:ListDocuments` | Grants permission to list documents | List | agentspace\* | not listed |
| `finops-agent:ListIntegrations` | Grants permission to list third-party integrations | List | not listed | not listed |
| `finops-agent:ListRecords` | Grants permission to list records for real-time agent activity display | List | agentspace\* | not listed |
| `finops-agent:ListTasks` | Grants permission to list tasks | List | agentspace\* | not listed |
| `finops-agent:ListTurns` | Grants permission to list turns in a conversation | List | agentspace\* | not listed |
| `finops-agent:RejectAgentRequest` | Grants permission to reject a pending approval request from the agent | Write | agentspace\* | not listed |
| `finops-agent:RestoreDocument` | Grants permission to restore an archived document | Write | document\* | not listed |
| `finops-agent:SendFeedback` | Grants permission to submit feedback on agent responses | Write | agentspace\* | not listed |
| `finops-agent:UpdateAgentSpace` | Grants permission to update an Ops Agent for FinOps workspace configuration | Write | agentspace\* | not listed |
| `finops-agent:UpdateAutomation` | Grants permission to update an automation | Write | automation\* | not listed |
| `finops-agent:UpdateConnection` | Grants permission to update a connection | Write | connection\* | not listed |
| `finops-agent:UpdateDocument` | Grants permission to update a document's content and metadata | Write | document\* | not listed |
| `finops-agent:UpdateOrganizationAccess` | Grants permission to enable or disable organization-wide access in AWS Ops Agent for FinOps | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `agentspace` | `arn:${Partition}:finops-agent:${Region}:${Account}:agentspace/${AgentSpaceId}` | not listed |
| `automation` | `arn:${Partition}:finops-agent:${Region}:${Account}:agentspace/${AgentSpaceId}/automation/${AutomationId}` | not listed |
| `connection` | `arn:${Partition}:finops-agent:${Region}:${Account}:agentspace/${AgentSpaceId}/connection/${ConnectionId}` | not listed |
| `document` | `arn:${Partition}:finops-agent:${Region}:${Account}:agentspace/${AgentSpaceId}/document/${DocumentId}` | not listed |
| `integration` | `arn:${Partition}:finops-agent:${Region}:${Account}:integration/${IntegrationId}` | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_finops-agent.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/finops-agent/latest/userguide/setting-up.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/finops-agent/latest/userguide/setting-up.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 601-619 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{finops-agent-space-arn}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

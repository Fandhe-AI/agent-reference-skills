---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_aws-external-anthropic.html
---

# Claude Platform on AWS IAM actions, resources and condition keys (`aws-external-anthropic`)

## Signature / Usage

Use `aws-external-anthropic:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `aws-external-anthropic` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/claude-platform/latest/userguide/iam-policies.html (lines 107-119 of its Markdown twin https://docs.aws.amazon.com/claude-platform/latest/userguide/iam-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Deny",
      "Action": [
        "aws-external-anthropic:CreateBatchInference",
        "aws-external-anthropic:CreateFile"
      ],
      "Resource": "arn:aws:aws-external-anthropic:us-west-2:123456789012:workspace/wrkspc_01AbCdEf23GhIj"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `aws-external-anthropic:ArchiveAgent` | Grants permission to archive a managed agent | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ArchiveDeployment` | Grants permission to archive a managed agent deployment | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ArchiveEnvironment` | Grants permission to archive a managed agent environment | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ArchiveMemoryStore` | Grants permission to archive a memory store | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ArchiveSession` | Grants permission to archive a managed agent session | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ArchiveVault` | Grants permission to archive a credential vault | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ArchiveWorkspace` | Grants permission to archive a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:AssumeConsole` | Grants permission to assume console access on Claude Platform | Write | not listed | `aws-external-anthropic:Capability` |
| `aws-external-anthropic:CancelBatchInference` | Grants permission to cancel an in-progress batch inference request | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CountTokens` | Grants permission to count tokens for a message request | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateAgent` | Grants permission to create a managed agent in a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateBatchInference` | Grants permission to create a batch inference request | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateDeployment` | Grants permission to create a managed agent deployment in a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateEnvironment` | Grants permission to create a managed agent environment in a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateFile` | Grants permission to upload a file to a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateInference` | Grants permission to create a chat completion inference request | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateMemoryStore` | Grants permission to create a managed agent memory store in a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateSession` | Grants permission to create a managed agent session in a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateSkill` | Grants permission to create a skill in a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateUserProfile` | Grants permission to create a user profile | Write | not listed | not listed |
| `aws-external-anthropic:CreateUserProfileEnrollmentUrl` | Grants permission to create an enrollment URL for a user profile | Write | not listed | not listed |
| `aws-external-anthropic:CreateVault` | Grants permission to create a managed agent credential vault in a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateWebhook` | Grants permission to create a webhook in a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CreateWorkspace` | Grants permission to create a workspace in an organization | Write | not listed | `aws-external-anthropic:KeyArn`, `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `aws-external-anthropic:DeleteBatchInference` | Grants permission to delete a batch inference request | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:DeleteEnvironment` | Grants permission to delete a managed agent environment | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:DeleteFile` | Grants permission to delete a file from a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:DeleteMemoryStore` | Grants permission to delete a memory store | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:DeleteSession` | Grants permission to delete a managed agent session | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:DeleteSkill` | Grants permission to delete a skill from a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:DeleteVault` | Grants permission to delete a credential vault | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:DeleteWebhook` | Grants permission to delete a webhook | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:DisableKey` | Grants permission to disable an external encryption key | Write | not listed | `aws-external-anthropic:KeyArn` |
| `aws-external-anthropic:GetAccountStatus` | Grants permission to retrieve the status of account setup and AWS Marketplace registration | Read | not listed | not listed |
| `aws-external-anthropic:GetAgent` | Grants permission to retrieve details or versions of a managed agent | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:GetBatchInference` | Grants permission to retrieve details of a batch inference request | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:GetDeployment` | Grants permission to retrieve details of a managed agent deployment or its runs | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:GetEnvironment` | Grants permission to retrieve details of a managed agent environment | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:GetFile` | Grants permission to retrieve a file or its content from a workspace | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:GetKey` | Grants permission to get an external encryption key | Read | not listed | `aws-external-anthropic:KeyArn` |
| `aws-external-anthropic:GetMemoryStore` | Grants permission to retrieve details of a memory store, its memories, or its memory versions | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:GetModel` | Grants permission to retrieve information about a specific model | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:GetSession` | Grants permission to retrieve details, events, or resources of a managed agent session | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:GetSkill` | Grants permission to retrieve details of a skill or its versions | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:GetUserProfile` | Grants permission to retrieve details of a user profile | Read | not listed | not listed |
| `aws-external-anthropic:GetVault` | Grants permission to retrieve details of a credential vault or its credentials | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:GetWebhook` | Grants permission to retrieve details of a webhook | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:GetWorkspace` | Grants permission to retrieve details of a workspace | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListAgents` | Grants permission to list managed agents in a workspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListBatchInferences` | Grants permission to list batch inference requests in a workspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListDeployments` | Grants permission to list managed agent deployments in a workspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListEnvironments` | Grants permission to list managed agent environments in a workspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListFiles` | Grants permission to list files in a workspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListKeys` | Grants permission to list external encryption keys | List | not listed | not listed |
| `aws-external-anthropic:ListMemoryStores` | Grants permission to list managed agent memory stores in a workspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListModels` | Grants permission to list available models in a workspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListSessions` | Grants permission to list managed agent sessions in a workspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListSkills` | Grants permission to list skills in a workspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListTagsForResource` | Grants permission to list tags for a resource | Read | workspace | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListUserProfiles` | Grants permission to list user profiles | List | not listed | not listed |
| `aws-external-anthropic:ListVaults` | Grants permission to list managed agent credential vaults in a workspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListWebhooks` | Grants permission to list webhooks in a workspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ListWorkspaces` | Grants permission to list workspaces in an organization | List | not listed | not listed |
| `aws-external-anthropic:PauseDeployment` | Grants permission to pause a managed agent deployment | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:ProcessEnvironmentWork` | Grants permission to process work items in a self-hosted managed agent environment | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:RegisterKey` | Grants permission to register an external encryption key | Write | not listed | not listed |
| `aws-external-anthropic:RotateWebhookSecret` | Grants permission to rotate the signing secret of a webhook | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:RunDeployment` | Grants permission to trigger a managed agent deployment run | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:TagResource` | Grants permission to tag a resource | Tagging, Write | workspace | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aws-external-anthropic:UnpauseDeployment` | Grants permission to resume a paused managed agent deployment | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:UntagResource` | Grants permission to untag a resource | Tagging, Write | workspace | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aws-external-anthropic:UpdateAgent` | Grants permission to update a managed agent | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:UpdateDeployment` | Grants permission to update a managed agent deployment | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:UpdateEnvironment` | Grants permission to update a managed agent environment | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:UpdateKey` | Grants permission to update an external encryption key | Write | not listed | `aws-external-anthropic:KeyArn` |
| `aws-external-anthropic:UpdateMemoryStore` | Grants permission to update a memory store, mutate its memories, or redact a memory version | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:UpdateSession` | Grants permission to update a managed agent session, append session events, or manage its resources | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:UpdateSkill` | Grants permission to create or delete a skill version | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:UpdateUserProfile` | Grants permission to update a user profile | Write | not listed | not listed |
| `aws-external-anthropic:UpdateVault` | Grants permission to update a credential vault or manage its stored credentials | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:UpdateWebhook` | Grants permission to update a webhook | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:UpdateWorkspace` | Grants permission to update a workspace | Write | workspace\* | `aws-external-anthropic:KeyArn`, `aws:ResourceTag/${TagKey}` |
| `aws-external-anthropic:CallWithBearerToken` | Grants permission to make API calls using bearer token authentication | List | not listed | `aws-external-anthropic:BearerTokenType` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `workspace` | `arn:${Partition}:aws-external-anthropic:${Region}:${Account}:workspace/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws-external-anthropic:BearerTokenType` | Filters access by the Short-term or Long-term bearer tokens | String |
| `aws-external-anthropic:CalledViaConsole` | Filters access by the use of the Claude Platform console | Bool |
| `aws-external-anthropic:Capability` | Filters access by the Claude Platform role used for the console session | String |
| `aws-external-anthropic:KeyArn` | Filters access by the KMS key ARN associated with the external key | ARN |
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_aws-external-anthropic.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/claude-platform/latest/userguide/iam-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/claude-platform/latest/userguide/iam-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

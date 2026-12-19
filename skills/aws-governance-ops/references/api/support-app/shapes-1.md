---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support-app/service/2021-08-20/support-app-2021-08-20.json
---

# AWS Support App data types (support-app)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `support-app`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support-app/service/2021-08-20/support-app-2021-08-20.json#L4-L16 (shape `AccessDeniedException`, lines 4-16 of the model file, verbatim):

```json
    "com.amazonaws.supportapp#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.supportapp#errorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You don't have sufficient permission to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient permission to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Your request has a conflict. For example, you might receive this error if you try the following:<br>- Add, update, or delete a Slack channel configuration before you add a Slack workspace to your Amazon Web Services account.<br>- Add a Slack channel configuration that already exists in your Amazon Web Services account.<br>- Delete a Slack channel configuration for a live chat channel.<br>- Delete a Slack workspace from your Amazon Web Services account that has an active live chat channel.<br>- Call the `RegisterSlackWorkspaceForOrganization` API from an Amazon Web Services account that doesn't belong to an organization.<br>- Call the `RegisterSlackWorkspaceForOrganization` API from a member account, but the management account hasn't registered that workspace yet for the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource is missing or doesn't exist, such as an account alias, Slack channel configuration, or Slack workspace configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Your Service Quotas request exceeds the quota for the service. For example, your Service Quotas request to Amazon Web Services Support App might exceed the maximum number of workspaces or channels per account, or the maximum number of accounts per Slack channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SlackChannelConfiguration

- Kind: structure
- The configuration for a Slack channel that you added for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `teamId` | string | yes | length 1..256; pattern `^\S+$` | The team ID in Slack. This ID uniquely identifies a Slack workspace, such as `T012ABCDEFG`. |
| `channelId` | string | yes | length 1..256; pattern `^\S+$` | The channel ID in Slack. This ID identifies a channel within a Slack workspace. |
| `channelName` | string | no | length 1..256; pattern `^.+$` | The name of the Slack channel that you configured with the Amazon Web Services Support App for your Amazon Web Services account. |
| `notifyOnCreateOrReopenCase` | boolean | no |  | Whether you want to get notified when a support case is created or reopened. |
| `notifyOnAddCorrespondenceToCase` | boolean | no |  | Whether you want to get notified when a support case has a new correspondence. |
| `notifyOnResolveCase` | boolean | no |  | Whether you want to get notified when a support case is resolved. |
| `notifyOnCaseSeverity` | string | no |  | The case severity for a support case that you want to receive notifications. |
| `channelRoleArn` | string | no | length 31..2048; pattern `^arn:aws:iam::[0-9]{12}:role/(.+)$` | The Amazon Resource Name (ARN) of an IAM role that you want to use to perform operations on Amazon Web Services. For more information, see [Managing access to the Amazon Web Services Support App](https://docs.aws.amazon.com/awssupport/latest/user/support-app-permissions.html) in the Amazon Web Services Support User Guide. |

### SlackWorkspaceConfiguration

- Kind: structure
- The configuration for a Slack workspace that you added to an Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `teamId` | string | yes | length 1..256; pattern `^\S+$` | The team ID in Slack. This ID uniquely identifies a Slack workspace, such as `T012ABCDEFG`. |
| `teamName` | string | no | length 1..256; pattern `^.+$` | The name of the Slack workspace. |
| `allowOrganizationMemberAccount` | boolean | no |  | Whether to allow member accounts to authorize Slack workspaces. Member accounts must be part of an organization in Organizations. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Your request input doesn't meet the constraints that the Amazon Web Services Support App specifies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support-app/service/2021-08-20/support-app-2021-08-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

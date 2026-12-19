---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support-app/service/2021-08-20/support-app-2021-08-20.json
---

# AWS Support App operations (support-app)

## Signature / Usage

Operations of `support-app` (sdkId `Support App`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateSlackChannelConfiguration`, built from the `smithy.api#http` trait; no values or body.

```http
POST /control/create-slack-channel-configuration HTTP/1.1
```

## Options / Props

### `CreateSlackChannelConfiguration`

- Creates a Slack channel configuration for your Amazon Web Services account.<br>Note:<br>- You can add up to 5 Slack workspaces for your account.<br>- You can add up to 20 Slack channels for your account.<br>A Slack channel can have up to 100 Amazon Web Services accounts. This means that only 100 accounts can add the same Slack channel to the Amazon Web Services Support App. We recommend that you only add the accounts that you need to manage support cases for your organization. This can reduce the notifications about case updates that you receive in the Slack channel.<br>Note:<br>We recommend that you choose a private Slack channel so that only members in that channel have read and write access to your support cases. Anyone in your Slack channel can create, update, or resolve support cases for your account. Users require an invitation to join private channels.
- HTTP: `POST /control/create-slack-channel-configuration` (success 200)
- CLI: `aws support-app create-slack-channel-configuration`
- boto3: `create_slack_channel_configuration` (client `support-app`)
- IAM actions: `supportapp:CreateSlackChannelConfiguration`, `iam:PassRole`

Request (`CreateSlackChannelConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `teamId` | string | body | yes | length 1..256; pattern `^\S+$` | The team ID in Slack. This ID uniquely identifies a Slack workspace, such as `T012ABCDEFG`. |
| `channelId` | string | body | yes | length 1..256; pattern `^\S+$` | The channel ID in Slack. This ID identifies a channel within a Slack workspace. |
| `channelName` | string | body | no | length 1..256; pattern `^.+$` | The name of the Slack channel that you configure for the Amazon Web Services Support App. |
| `notifyOnCreateOrReopenCase` | boolean | body | no |  | Whether you want to get notified when a support case is created or reopened. |
| `notifyOnAddCorrespondenceToCase` | boolean | body | no |  | Whether you want to get notified when a support case has a new correspondence. |
| `notifyOnResolveCase` | boolean | body | no |  | Whether you want to get notified when a support case is resolved. |
| `notifyOnCaseSeverity` | string | body | yes |  | The case severity for a support case that you want to receive notifications.<br>If you specify `high` or `all`, you must specify `true` for at least one of the following parameters:<br>- `notifyOnAddCorrespondenceToCase`<br>- `notifyOnCreateOrReopenCase`<br>- `notifyOnResolveCase`<br>If you specify `none`, the following parameters must be null or `false`:<br>- `notifyOnAddCorrespondenceToCase`<br>- `notifyOnCreateOrReopenCase`<br>- `notifyOnResolveCase`<br>Note:<br>If you don't specify these parameters in your request, they default to `false`. |
| `channelRoleArn` | string | body | yes | length 31..2048; pattern `^arn:aws:iam::[0-9]{12}:role/(.+)$` | The Amazon Resource Name (ARN) of an IAM role that you want to use to perform operations on Amazon Web Services. For more information, see [Managing access to the Amazon Web Services Support App](https://docs.aws.amazon.com/awssupport/latest/user/support-app-permissions.html) in the Amazon Web Services Support User Guide. |

Response (`CreateSlackChannelConfigurationResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAccountAlias`

- Deletes an alias for an Amazon Web Services account ID. The alias appears in the Amazon Web Services Support App page of the Amazon Web Services Support Center. The alias also appears in Slack messages from the Amazon Web Services Support App.
- HTTP: `POST /control/delete-account-alias` (success 200)
- CLI: `aws support-app delete-account-alias`
- boto3: `delete_account_alias` (client `support-app`)
- IAM actions: `supportapp:DeleteAccountAlias`

Request (`DeleteAccountAliasRequest`):

(no members)

Response (`DeleteAccountAliasResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteSlackChannelConfiguration`

- Deletes a Slack channel configuration from your Amazon Web Services account. This operation doesn't delete your Slack channel.
- HTTP: `POST /control/delete-slack-channel-configuration` (success 200)
- CLI: `aws support-app delete-slack-channel-configuration`
- boto3: `delete_slack_channel_configuration` (client `support-app`)
- IAM actions: `supportapp:DeleteSlackChannelConfiguration`

Request (`DeleteSlackChannelConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `teamId` | string | body | yes | length 1..256; pattern `^\S+$` | The team ID in Slack. This ID uniquely identifies a Slack workspace, such as `T012ABCDEFG`. |
| `channelId` | string | body | yes | length 1..256; pattern `^\S+$` | The channel ID in Slack. This ID identifies a channel within a Slack workspace. |

Response (`DeleteSlackChannelConfigurationResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSlackWorkspaceConfiguration`

- Deletes a Slack workspace configuration from your Amazon Web Services account. This operation doesn't delete your Slack workspace.
- HTTP: `POST /control/delete-slack-workspace-configuration` (success 200)
- CLI: `aws support-app delete-slack-workspace-configuration`
- boto3: `delete_slack_workspace_configuration` (client `support-app`)
- IAM actions: `supportapp:DeleteSlackWorkspaceConfiguration`

Request (`DeleteSlackWorkspaceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `teamId` | string | body | yes | length 1..256; pattern `^\S+$` | The team ID in Slack. This ID uniquely identifies a Slack workspace, such as `T012ABCDEFG`. |

Response (`DeleteSlackWorkspaceConfigurationResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccountAlias`

- Retrieves the alias from an Amazon Web Services account ID. The alias appears in the Amazon Web Services Support App page of the Amazon Web Services Support Center. The alias also appears in Slack messages from the Amazon Web Services Support App.
- HTTP: `POST /control/get-account-alias` (success 200)
- CLI: `aws support-app get-account-alias`
- boto3: `get_account_alias` (client `support-app`)
- IAM actions: `supportapp:GetAccountAlias`
- Read-only

Request (`GetAccountAliasRequest`):

(no members)

Response (`GetAccountAliasResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountAlias` | string | body | length 1..30; pattern `^[\w\- ]+$` | An alias or short name for an Amazon Web Services account. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception)

### `ListSlackChannelConfigurations`

- Lists the Slack channel configurations for an Amazon Web Services account.
- HTTP: `POST /control/list-slack-channel-configurations` (success 200)
- CLI: `aws support-app list-slack-channel-configurations`
- boto3: `list_slack_channel_configurations` (client `support-app`)
- IAM actions: `supportapp:ListSlackChannelConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`
- Read-only

Request (`ListSlackChannelConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no | length 1..256; pattern `^\S+$` | If the results of a search are large, the API only returns a portion of the results and includes a `nextToken` pagination token in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When the API returns the last set of results, the response doesn't include a pagination token value. |

Response (`ListSlackChannelConfigurationsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..256; pattern `^\S+$` | The point where pagination should resume when the response returns only partial results. |
| `slackChannelConfigurations` | list<[SlackChannelConfiguration](shapes-1.md#slackchannelconfiguration)> | body |  | The configurations for a Slack channel. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `ListSlackWorkspaceConfigurations`

- Lists the Slack workspace configurations for an Amazon Web Services account.
- HTTP: `POST /control/list-slack-workspace-configurations` (success 200)
- CLI: `aws support-app list-slack-workspace-configurations`
- boto3: `list_slack_workspace_configurations` (client `support-app`)
- IAM actions: `supportapp:ListSlackWorkspaceConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`
- Read-only

Request (`ListSlackWorkspaceConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no | length 1..256; pattern `^\S+$` | If the results of a search are large, the API only returns a portion of the results and includes a `nextToken` pagination token in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When the API returns the last set of results, the response doesn't include a pagination token value. |

Response (`ListSlackWorkspaceConfigurationsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..256; pattern `^\S+$` | The point where pagination should resume when the response returns only partial results. |
| `slackWorkspaceConfigurations` | list<[SlackWorkspaceConfiguration](shapes-1.md#slackworkspaceconfiguration)> | body |  | The configurations for a Slack workspace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `PutAccountAlias`

- Creates or updates an individual alias for each Amazon Web Services account ID. The alias appears in the Amazon Web Services Support App page of the Amazon Web Services Support Center. The alias also appears in Slack messages from the Amazon Web Services Support App.
- HTTP: `POST /control/put-account-alias` (success 200)
- CLI: `aws support-app put-account-alias`
- boto3: `put_account_alias` (client `support-app`)
- IAM actions: `supportapp:PutAccountAlias`

Request (`PutAccountAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountAlias` | string | body | yes | length 1..30; pattern `^[\w\- ]+$` | An alias or short name for an Amazon Web Services account. |

Response (`PutAccountAliasResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `RegisterSlackWorkspaceForOrganization`

- Registers a Slack workspace for your Amazon Web Services account. To call this API, your account must be part of an organization in Organizations.<br>If you're the management account and you want to register Slack workspaces for your organization, you must complete the following tasks:<br>- Sign in to the [Amazon Web Services Support Center](https://console.aws.amazon.com/support/app) and authorize the Slack workspaces where you want your organization to have access to. See [Authorize a Slack workspace](https://docs.aws.amazon.com/awssupport/latest/user/authorize-slack-workspace.html) in the Amazon Web Services Support User Guide.<br>- Call the `RegisterSlackWorkspaceForOrganization` API to authorize each Slack workspace for the organization.<br>After the management account authorizes the Slack workspace, member accounts can call this API to authorize the same Slack workspace for their individual accounts. Member accounts don't need to authorize the Slack workspace manually through the [Amazon Web Services Support Center](https://console.aws.amazon.com/support/app).<br>To use the Amazon Web Services Support App, each account must then complete the following tasks:<br>- Create an Identity and Access Management (IAM) role with the required permission. For more information, see [Managing access to the Amazon Web Services Support App](https://docs.aws.amazon.com/awssupport/latest/user/support-app-permissions.html).<br>- Configure a Slack channel to use the Amazon Web Services Support App for support cases for that account. For more information, see [Configuring a Slack channel](https://docs.aws.amazon.com/awssupport/latest/user/add-your-slack-channel.html).
- HTTP: `POST /control/register-slack-workspace-for-organization` (success 200)
- CLI: `aws support-app register-slack-workspace-for-organization`
- boto3: `register_slack_workspace_for_organization` (client `support-app`)
- IAM actions: `supportapp:RegisterSlackWorkspaceForOrganization`

Request (`RegisterSlackWorkspaceForOrganizationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `teamId` | string | body | yes | length 1..256; pattern `^\S+$` | The team ID in Slack. This ID uniquely identifies a Slack workspace, such as `T012ABCDEFG`. Specify the Slack workspace that you want to use for your organization. |

Response (`RegisterSlackWorkspaceForOrganizationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `teamId` | string | body | length 1..256; pattern `^\S+$` | The team ID in Slack. This ID uniquely identifies a Slack workspace, such as `T012ABCDEFG`. |
| `teamName` | string | body | length 1..256; pattern `^.+$` | The name of the Slack workspace. |
| `accountType` | string | body |  | Whether the Amazon Web Services account is a management or member account that's part of an organization in Organizations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSlackChannelConfiguration`

- Updates the configuration for a Slack channel, such as case update notifications.
- HTTP: `POST /control/update-slack-channel-configuration` (success 200)
- CLI: `aws support-app update-slack-channel-configuration`
- boto3: `update_slack_channel_configuration` (client `support-app`)
- IAM actions: `supportapp:UpdateSlackChannelConfiguration`, `iam:PassRole`

Request (`UpdateSlackChannelConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `teamId` | string | body | yes | length 1..256; pattern `^\S+$` | The team ID in Slack. This ID uniquely identifies a Slack workspace, such as `T012ABCDEFG`. |
| `channelId` | string | body | yes | length 1..256; pattern `^\S+$` | The channel ID in Slack. This ID identifies a channel within a Slack workspace. |
| `channelName` | string | body | no | length 1..256; pattern `^.+$` | The Slack channel name that you want to update. |
| `notifyOnCreateOrReopenCase` | boolean | body | no |  | Whether you want to get notified when a support case is created or reopened. |
| `notifyOnAddCorrespondenceToCase` | boolean | body | no |  | Whether you want to get notified when a support case has a new correspondence. |
| `notifyOnResolveCase` | boolean | body | no |  | Whether you want to get notified when a support case is resolved. |
| `notifyOnCaseSeverity` | string | body | no |  | The case severity for a support case that you want to receive notifications.<br>If you specify `high` or `all`, at least one of the following parameters must be `true`:<br>- `notifyOnAddCorrespondenceToCase`<br>- `notifyOnCreateOrReopenCase`<br>- `notifyOnResolveCase`<br>If you specify `none`, any of the following parameters that you specify in your request must be `false`:<br>- `notifyOnAddCorrespondenceToCase`<br>- `notifyOnCreateOrReopenCase`<br>- `notifyOnResolveCase`<br>Note:<br>If you don't specify these parameters in your request, the Amazon Web Services Support App uses the current values by default. |
| `channelRoleArn` | string | body | no | length 31..2048; pattern `^arn:aws:iam::[0-9]{12}:role/(.+)$` | The Amazon Resource Name (ARN) of an IAM role that you want to use to perform operations on Amazon Web Services. For more information, see [Managing access to the Amazon Web Services Support App](https://docs.aws.amazon.com/awssupport/latest/user/support-app-permissions.html) in the Amazon Web Services Support User Guide. |

Response (`UpdateSlackChannelConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `teamId` | string | body | length 1..256; pattern `^\S+$` | The team ID in Slack. This ID uniquely identifies a Slack workspace, such as `T012ABCDEFG`. |
| `channelId` | string | body | length 1..256; pattern `^\S+$` | The channel ID in Slack. This ID identifies a channel within a Slack workspace. |
| `channelName` | string | body | length 1..256; pattern `^.+$` | The name of the Slack channel that you configure for the Amazon Web Services Support App. |
| `notifyOnCreateOrReopenCase` | boolean | body |  | Whether you want to get notified when a support case is created or reopened. |
| `notifyOnAddCorrespondenceToCase` | boolean | body |  | Whether you want to get notified when a support case has a new correspondence. |
| `notifyOnResolveCase` | boolean | body |  | Whether you want to get notified when a support case is resolved. |
| `notifyOnCaseSeverity` | string | body |  | The case severity for a support case that you want to receive notifications. |
| `channelRoleArn` | string | body | length 31..2048; pattern `^arn:aws:iam::[0-9]{12}:role/(.+)$` | The Amazon Resource Name (ARN) of an IAM role that you want to use to perform operations on Amazon Web Services. For more information, see [Managing access to the Amazon Web Services Support App](https://docs.aws.amazon.com/awssupport/latest/user/support-app-permissions.html) in the Amazon Web Services Support User Guide. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support-app/service/2021-08-20/support-app-2021-08-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_support-app.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/support-app/2021-08-20/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/support-app/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

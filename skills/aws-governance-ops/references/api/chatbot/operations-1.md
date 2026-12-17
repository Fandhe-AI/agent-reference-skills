---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chatbot/service/2017-10-11/chatbot-2017-10-11.json
---

# AWS Chatbot operations (chatbot)

## Signature / Usage

Operations of `chatbot` (sdkId `chatbot`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateToConfiguration`

- Links a resource (for example, a custom action) to a channel configuration.
- HTTP: `POST /associate-to-configuration` (success 201)
- CLI: `aws chatbot associate-to-configuration`
- boto3: `associate_to_configuration` (client `chatbot`)
- IAM actions: `chatbot:AssociateToConfiguration`
- Idempotent

Request (`AssociateToConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | string | body | yes | length 1..1011; pattern `^arn:aws:chatbot:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:custom-action/[a-zA-Z0-9_-]{1,64}$` | The resource Amazon Resource Name (ARN) to link. |
| `ChatConfiguration` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The channel configuration to associate with the resource. |

Response (`AssociateToConfigurationResult`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

Example from the model (`smithy.api#examples` of `AssociateToConfiguration`, lines 75-83 of the model file, verbatim): Associate a custom action to a configuration

```json
          {
            "title": "Associate a custom action to a configuration",
            "documentation": "Associate a custom action to a channel configuration, allowing it to be used in that channel",
            "input": {
              "Resource": "arn:aws:chatbot::1234567890:custom-action/my-custom-action",
              "ChatConfiguration": "arn:aws:chatbot::1234567890:chat-configuration/slack-channel/my-channel"
            },
            "output": {}
          }
```

### `CreateChimeWebhookConfiguration`

- Creates an AWS Chatbot configuration for Amazon Chime.
- HTTP: `POST /create-chime-webhook-configuration` (success 201)
- CLI: `aws chatbot create-chime-webhook-configuration`
- boto3: `create_chime_webhook_configuration` (client `chatbot`)
- IAM actions: `chatbot:CreateChimeWebhookConfiguration`, `chatbot:TagResource`, `iam:PassRole`

Request (`CreateChimeWebhookConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WebhookDescription` | string | body | yes | length 1..255; sensitive | A description of the webhook. We recommend using the convention `RoomName/WebhookName`.<br>For more information, see [Tutorial: Get started with Amazon Chime](https://docs.aws.amazon.com/chatbot/latest/adminguide/chime-setup.html) in the AWS Chatbot Administrator Guide. |
| `WebhookUrl` | string | body | yes | length 1..255; pattern `^https://hooks\.chime\.aws/incomingwebhooks/[A-Za-z0-9\-]+?\?token=[A-Za-z0-9\-]+$`; sensitive | The URL for the Amazon Chime webhook. |
| `SnsTopicArns` | list<string> | body | yes |  | The Amazon Resource Names (ARNs) of the SNS topics that deliver notifications to AWS Chatbot. |
| `IamRoleArn` | string | body | yes | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | A user-defined role that AWS Chatbot assumes. This is not the service-linked role.<br>For more information, see [IAM policies for AWS Chatbot](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-iam-policies.html) in the AWS Chatbot Administrator Guide. |
| `ConfigurationName` | string | body | yes | length 1..128; pattern `^[A-Za-z0-9-_]+$` | The name of the configuration. |
| `LoggingLevel` | string | body | no | length 4..5; pattern `^(ERROR\|INFO\|NONE)$` | Logging levels include `ERROR`, `INFO`, or `NONE`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs. |

Response (`CreateChimeWebhookConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WebhookConfiguration` | [ChimeWebhookConfiguration](shapes-1.md#chimewebhookconfiguration) | body |  | An Amazon Chime webhook configuration. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`CreateChimeWebhookConfigurationException`](shapes-1.md#createchimewebhookconfigurationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateCustomAction`

- Creates a custom action that can be invoked as an alias or as a button on a notification.
- HTTP: `POST /create-custom-action` (success 201)
- CLI: `aws chatbot create-custom-action`
- boto3: `create_custom_action` (client `chatbot`)
- IAM actions: `chatbot:CreateCustomAction`, `chatbot:TagResource`
- Idempotent

Request (`CreateCustomActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Definition` | [CustomActionDefinition](shapes-1.md#customactiondefinition) | body | yes |  | The definition of the command to run when invoked as an alias or as an action button. |
| `AliasName` | string | body | no | length 1..30; pattern `^[A-Za-z0-9-_]+$` | The name used to invoke this action in a chat channel. For example, `@aws run my-alias`. |
| `Attachments` | list<[CustomActionAttachment](shapes-1.md#customactionattachment)> | body | no |  | Defines when this custom action button should be attached to a notification. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs. |
| `ClientToken` | string | body | no | length 33..126; pattern `^[\x21-\x7F]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, subsequent retries with the same client token returns the result from the original successful request.<br>If you do not specify a client token, one is automatically generated by the SDK. |
| `ActionName` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9_-]{1,64}$` | The name of the custom action. This name is included in the Amazon Resource Name (ARN). |

Response (`CreateCustomActionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomActionArn` | string | body | length 1..1011; pattern `^arn:aws:chatbot:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:custom-action/[a-zA-Z0-9_-]{1,64}$` | The fully defined ARN of the custom action. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

Example from the model (`smithy.api#examples` of `CreateCustomAction`, lines 491-504 of the model file, verbatim): Create an alias that invokes a Lambda function

```json
          {
            "title": "Create an alias that invokes a Lambda function",
            "documentation": "Creates an alias that invokes a Lambda function from chat channels. You can use this alias by entering 'run invoke', after which you're prompted for the function name.",
            "input": {
              "ActionName": "my-custom-action",
              "Definition": {
                "CommandText": "lambda invoke $functionName"
              },
              "AliasName": "invoke"
            },
            "output": {
              "CustomActionArn": "arn:aws:chatbot::1234567890:custom-action/my-custom-action"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateCustomAction`, lines 505-523 of the model file, verbatim): Create a custom action to list alarms

```json
          {
            "title": "Create a custom action to list alarms",
            "documentation": "Creates a button on all Cloudwatch notifications that lists alarms in the \u2018ALARM\u2019 state.",
            "input": {
              "ActionName": "describe-alarms",
              "Definition": {
                "CommandText": "cloudwatch describe-alarms --state-value ALARM"
              },
              "Attachments": [
                {
                  "NotificationType": "CloudWatch",
                  "ButtonText": "List alarms"
                }
              ]
            },
            "output": {
              "CustomActionArn": "arn:aws:chatbot::1234567890:custom-action/describe-alarms"
            }
          }
```

### `CreateMicrosoftTeamsChannelConfiguration`

- Creates an AWS Chatbot configuration for Microsoft Teams.
- HTTP: `POST /create-ms-teams-channel-configuration` (success 201)
- CLI: `aws chatbot create-microsoft-teams-channel-configuration`
- boto3: `create_microsoft_teams_channel_configuration` (client `chatbot`)
- IAM actions: `chatbot:CreateMicrosoftTeamsChannelConfiguration`, `chatbot:TagResource`, `iam:PassRole`

Request (`CreateTeamsChannelConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChannelId` | string | body | yes | length 1..255; pattern `^([a-zA-Z0-9-_=+\/.,])*%3[aA]([a-zA-Z0-9-_=+\/.,])*%40([a-zA-Z0-9-_=+\/.,])*$` | The ID of the Microsoft Teams channel. |
| `ChannelName` | string | body | no | length 1..1000; pattern `^(.*)$`; sensitive | The name of the Microsoft Teams channel. |
| `TeamId` | string | body | yes | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The ID of the Microsoft Teams authorized with AWS Chatbot.<br>To get the team ID, you must perform the initial authorization flow with Microsoft Teams in the AWS Chatbot console. Then you can copy and paste the team ID from the console. For more information, see [Step 1: Configure a Microsoft Teams client](https://docs.aws.amazon.com/chatbot/latest/adminguide/teams-setup.html#teams-client-setup) in the AWS Chatbot Administrator Guide. |
| `TeamName` | string | body | no | length 1..255; pattern `^(.*)$`; sensitive | The name of the Microsoft Teams Team. |
| `TenantId` | string | body | yes | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The ID of the Microsoft Teams tenant. |
| `SnsTopicArns` | list<string> | body | no |  | The Amazon Resource Names (ARNs) of the SNS topics that deliver notifications to AWS Chatbot. |
| `IamRoleArn` | string | body | yes | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | A user-defined role that AWS Chatbot assumes. This is not the service-linked role.<br>For more information, see [IAM policies for AWS Chatbot](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-iam-policies.html) in the AWS Chatbot Administrator Guide. |
| `ConfigurationName` | string | body | yes | length 1..128; pattern `^[A-Za-z0-9-_]+$` | The name of the configuration. |
| `LoggingLevel` | string | body | no | length 4..5; pattern `^(ERROR\|INFO\|NONE)$` | Logging levels include `ERROR`, `INFO`, or `NONE`. |
| `GuardrailPolicyArns` | list<string> | body | no |  | The list of IAM policy ARNs that are applied as channel guardrails. The AWS managed `AdministratorAccess` policy is applied by default if this is not set. |
| `UserAuthorizationRequired` | boolean | body | no |  | Enables use of a user role requirement in your chat configuration. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs. |

Response (`CreateTeamsChannelConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChannelConfiguration` | [TeamsChannelConfiguration](shapes-1.md#teamschannelconfiguration) | body |  | The configuration for a Microsoft Teams channel configured with AWS Chatbot. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`CreateTeamsChannelConfigurationException`](shapes-1.md#createteamschannelconfigurationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateSlackChannelConfiguration`

- Creates an AWS Chatbot confugration for Slack.
- HTTP: `POST /create-slack-channel-configuration` (success 201)
- CLI: `aws chatbot create-slack-channel-configuration`
- boto3: `create_slack_channel_configuration` (client `chatbot`)
- IAM actions: `chatbot:CreateSlackChannelConfiguration`, `chatbot:TagResource`, `iam:PassRole`

Request (`CreateSlackChannelConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SlackTeamId` | string | body | yes | length 1..255; pattern `^[0-9A-Z]{1,255}$` | The ID of the Slack workspace authorized with AWS Chatbot. |
| `SlackChannelId` | string | body | yes | length 1..255; pattern `^[A-Za-z0-9]+$` | The ID of the Slack channel.<br>To get this ID, open Slack, right click on the channel name in the left pane, then choose Copy Link. The channel ID is the 9-character string at the end of the URL. For example, ABCBBLZZZ. |
| `SlackChannelName` | string | body | no | length 1..255; sensitive | The name of the Slack channel. |
| `SnsTopicArns` | list<string> | body | no |  | The Amazon Resource Names (ARNs) of the SNS topics that deliver notifications to AWS Chatbot. |
| `IamRoleArn` | string | body | yes | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | A user-defined role that AWS Chatbot assumes. This is not the service-linked role.<br>For more information, see [IAM policies for AWS Chatbot](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-iam-policies.html) in the AWS Chatbot Administrator Guide. |
| `ConfigurationName` | string | body | yes | length 1..128; pattern `^[A-Za-z0-9-_]+$` | The name of the configuration. |
| `LoggingLevel` | string | body | no | length 4..5; pattern `^(ERROR\|INFO\|NONE)$` | Logging levels include `ERROR`, `INFO`, or `NONE`. |
| `GuardrailPolicyArns` | list<string> | body | no |  | The list of IAM policy ARNs that are applied as channel guardrails. The AWS managed `AdministratorAccess` policy is applied by default if this is not set. |
| `UserAuthorizationRequired` | boolean | body | no |  | Enables use of a user role requirement in your chat configuration. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs. |

Response (`CreateSlackChannelConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChannelConfiguration` | [SlackChannelConfiguration](shapes-1.md#slackchannelconfiguration) | body |  | The configuration for a Slack channel configured with AWS Chatbot. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`CreateSlackChannelConfigurationException`](shapes-1.md#createslackchannelconfigurationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DeleteChimeWebhookConfiguration`

- Deletes a Amazon Chime webhook configuration for AWS Chatbot.
- HTTP: `POST /delete-chime-webhook-configuration` (success 204)
- CLI: `aws chatbot delete-chime-webhook-configuration`
- boto3: `delete_chime_webhook_configuration` (client `chatbot`)
- IAM actions: `chatbot:DeleteChimeWebhookConfiguration`

Request (`DeleteChimeWebhookConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfigurationArn` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the ChimeWebhookConfiguration to delete. |

Response (`DeleteChimeWebhookConfigurationResult`):

(no members)

Errors: [`DeleteChimeWebhookConfigurationException`](shapes-1.md#deletechimewebhookconfigurationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteCustomAction`

- Deletes a custom action.
- HTTP: `POST /delete-custom-action` (success 204)
- CLI: `aws chatbot delete-custom-action`
- boto3: `delete_custom_action` (client `chatbot`)
- IAM actions: `chatbot:DeleteCustomAction`
- Idempotent

Request (`DeleteCustomActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CustomActionArn` | string | body | yes | length 1..1011; pattern `^arn:aws:chatbot:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:custom-action/[a-zA-Z0-9_-]{1,64}$` | The fully defined ARN of the custom action. |

Response (`DeleteCustomActionResult`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

Example from the model (`smithy.api#examples` of `DeleteCustomAction`, lines 1310-1316 of the model file, verbatim): Delete a custom action

```json
          {
            "title": "Delete a custom action",
            "input": {
              "CustomActionArn": "arn:aws:chatbot::1234567890:custom-action/my-custom-action"
            },
            "output": {}
          }
```

### `DeleteMicrosoftTeamsChannelConfiguration`

- Deletes a Microsoft Teams channel configuration for AWS Chatbot
- HTTP: `POST /delete-ms-teams-channel-configuration` (success 204)
- CLI: `aws chatbot delete-microsoft-teams-channel-configuration`
- boto3: `delete_microsoft_teams_channel_configuration` (client `chatbot`)
- IAM actions: `chatbot:DeleteMicrosoftTeamsChannelConfiguration`

Request (`DeleteTeamsChannelConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfigurationArn` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the MicrosoftTeamsChannelConfiguration associated with the user identity to delete. |

Response (`DeleteTeamsChannelConfigurationResult`):

(no members)

Errors: [`DeleteTeamsChannelConfigurationException`](shapes-1.md#deleteteamschannelconfigurationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteMicrosoftTeamsConfiguredTeam`

- Deletes the Microsoft Teams team authorization allowing for channels to be configured in that Microsoft Teams team. Note that the Microsoft Teams team must have no channels configured to remove it.
- HTTP: `POST /delete-ms-teams-configured-teams` (success 204)
- CLI: `aws chatbot delete-microsoft-teams-configured-team`
- boto3: `delete_microsoft_teams_configured_team` (client `chatbot`)
- IAM actions: `chatbot:DeleteMicrosoftTeamsConfiguredTeam`

Request (`DeleteTeamsConfiguredTeamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TeamId` | string | body | yes | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The ID of the Microsoft Teams team authorized with AWS Chatbot.<br>To get the team ID, you must perform the initial authorization flow with Microsoft Teams in the AWS Chatbot console. Then you can copy and paste the team ID from the console. For more information, see [Step 1: Configure a Microsoft Teams client](https://docs.aws.amazon.com/chatbot/latest/adminguide/teams-setup.html#teams-client-setup) in the AWS Chatbot Administrator Guide. |

Response (`DeleteTeamsConfiguredTeamResult`):

(no members)

Errors: [`DeleteTeamsConfiguredTeamException`](shapes-1.md#deleteteamsconfiguredteamexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `DeleteMicrosoftTeamsUserIdentity`

- Identifes a user level permission for a channel configuration.
- HTTP: `POST /delete-ms-teams-user-identity` (success 204)
- CLI: `aws chatbot delete-microsoft-teams-user-identity`
- boto3: `delete_microsoft_teams_user_identity` (client `chatbot`)
- IAM actions: `chatbot:DeleteMicrosoftTeamsUserIdentity`

Request (`DeleteMicrosoftTeamsUserIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfigurationArn` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The ARN of the MicrosoftTeamsChannelConfiguration associated with the user identity to delete. |
| `UserId` | string | body | yes | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The Microsoft Teams user ID. |

Response (`DeleteMicrosoftTeamsUserIdentityResult`):

(no members)

Errors: [`DeleteMicrosoftTeamsUserIdentityException`](shapes-1.md#deletemicrosoftteamsuseridentityexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteSlackChannelConfiguration`

- Deletes a Slack channel configuration for AWS Chatbot
- HTTP: `POST /delete-slack-channel-configuration` (success 204)
- CLI: `aws chatbot delete-slack-channel-configuration`
- boto3: `delete_slack_channel_configuration` (client `chatbot`)
- IAM actions: `chatbot:DeleteSlackChannelConfiguration`

Request (`DeleteSlackChannelConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfigurationArn` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the SlackChannelConfiguration to delete. |

Response (`DeleteSlackChannelConfigurationResult`):

(no members)

Errors: [`DeleteSlackChannelConfigurationException`](shapes-1.md#deleteslackchannelconfigurationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteSlackUserIdentity`

- Deletes a user level permission for a Slack channel configuration.
- HTTP: `POST /delete-slack-user-identity` (success 204)
- CLI: `aws chatbot delete-slack-user-identity`
- boto3: `delete_slack_user_identity` (client `chatbot`)
- IAM actions: `chatbot:DeleteSlackUserIdentity`

Request (`DeleteSlackUserIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfigurationArn` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The ARN of the SlackChannelConfiguration associated with the user identity to delete. |
| `SlackTeamId` | string | body | yes | length 1..255; pattern `^[0-9A-Z]{1,255}$` | The ID of the Slack workspace authorized with AWS Chatbot. |
| `SlackUserId` | string | body | yes | length 1..255; pattern `^(.*)$` | The ID of the user in Slack |

Response (`DeleteSlackUserIdentityResult`):

(no members)

Errors: [`DeleteSlackUserIdentityException`](shapes-1.md#deleteslackuseridentityexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteSlackWorkspaceAuthorization`

- Deletes the Slack workspace authorization that allows channels to be configured in that workspace. This requires all configured channels in the workspace to be deleted.
- HTTP: `POST /delete-slack-workspace-authorization` (success 204)
- CLI: `aws chatbot delete-slack-workspace-authorization`
- boto3: `delete_slack_workspace_authorization` (client `chatbot`)
- IAM actions: `chatbot:DeleteSlackWorkspaceAuthorization`

Request (`DeleteSlackWorkspaceAuthorizationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SlackTeamId` | string | body | yes | length 1..255; pattern `^[0-9A-Z]{1,255}$` | The ID of the Slack workspace authorized with AWS Chatbot. |

Response (`DeleteSlackWorkspaceAuthorizationResult`):

(no members)

Errors: [`DeleteSlackWorkspaceAuthorizationFault`](shapes-1.md#deleteslackworkspaceauthorizationfault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `DescribeChimeWebhookConfigurations`

- Lists Amazon Chime webhook configurations optionally filtered by ChatConfigurationArn
- HTTP: `POST /describe-chime-webhook-configurations` (success 200)
- CLI: `aws chatbot describe-chime-webhook-configurations`
- boto3: `describe_chime_webhook_configurations` (client `chatbot`)
- IAM actions: `chatbot:DescribeChimeWebhookConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `WebhookConfigurations`
- Read-only

Request (`DescribeChimeWebhookConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to include in the response. If more results exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | body | no | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |
| `ChatConfigurationArn` | string | body | no | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | An optional Amazon Resource Name (ARN) of a ChimeWebhookConfiguration to describe. |

Response (`DescribeChimeWebhookConfigurationsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |
| `WebhookConfigurations` | list<[ChimeWebhookConfiguration](shapes-1.md#chimewebhookconfiguration)> | body |  | A list of Amazon Chime webhooks associated with the account. |

Errors: [`DescribeChimeWebhookConfigurationsException`](shapes-1.md#describechimewebhookconfigurationsexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeSlackChannelConfigurations`

- Lists Slack channel configurations optionally filtered by ChatConfigurationArn
- HTTP: `POST /describe-slack-channel-configurations` (success 200)
- CLI: `aws chatbot describe-slack-channel-configurations`
- boto3: `describe_slack_channel_configurations` (client `chatbot`)
- IAM actions: `chatbot:DescribeSlackChannelConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `SlackChannelConfigurations`
- Read-only

Request (`DescribeSlackChannelConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to include in the response. If more results exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | body | no | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |
| `ChatConfigurationArn` | string | body | no | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | An optional Amazon Resource Name (ARN) of a SlackChannelConfiguration to describe. |

Response (`DescribeSlackChannelConfigurationsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |
| `SlackChannelConfigurations` | list<[SlackChannelConfiguration](shapes-1.md#slackchannelconfiguration)> | body |  | A list of Slack channel configurations. |

Errors: [`DescribeSlackChannelConfigurationsException`](shapes-1.md#describeslackchannelconfigurationsexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeSlackUserIdentities`

- Lists all Slack user identities with a mapped role.
- HTTP: `POST /describe-slack-user-identities` (success 200)
- CLI: `aws chatbot describe-slack-user-identities`
- boto3: `describe_slack_user_identities` (client `chatbot`)
- IAM actions: `chatbot:DescribeSlackUserIdentities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `SlackUserIdentities`
- Read-only

Request (`DescribeSlackUserIdentitiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfigurationArn` | string | body | no | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the SlackChannelConfiguration associated with the user identities to describe. |
| `NextToken` | string | body | no | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to include in the response. If more results exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |

Response (`DescribeSlackUserIdentitiesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SlackUserIdentities` | list<[SlackUserIdentity](shapes-1.md#slackuseridentity)> | body |  | A list of Slack User Identities. |
| `NextToken` | string | body | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Errors: [`DescribeSlackUserIdentitiesException`](shapes-1.md#describeslackuseridentitiesexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeSlackWorkspaces`

- List all authorized Slack workspaces connected to the AWS Account onboarded with AWS Chatbot.
- HTTP: `POST /describe-slack-workspaces` (success 200)
- CLI: `aws chatbot describe-slack-workspaces`
- boto3: `describe_slack_workspaces` (client `chatbot`)
- IAM actions: `chatbot:DescribeSlackWorkspaces`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `SlackWorkspaces`
- Read-only

Request (`DescribeSlackWorkspacesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to include in the response. If more results exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | body | no | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Response (`DescribeSlackWorkspacesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SlackWorkspaces` | list<[SlackWorkspace](shapes-1.md#slackworkspace)> | body |  | A list of Slack workspaces registered with AWS Chatbot. |
| `NextToken` | string | body | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Errors: [`DescribeSlackWorkspacesException`](shapes-1.md#describeslackworkspacesexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DisassociateFromConfiguration`

- Unlink a resource, for example a custom action, from a channel configuration.
- HTTP: `POST /disassociate-from-configuration` (success 204)
- CLI: `aws chatbot disassociate-from-configuration`
- boto3: `disassociate_from_configuration` (client `chatbot`)
- IAM actions: `chatbot:DisassociateFromConfiguration`
- Idempotent

Request (`DisassociateFromConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | string | body | yes | length 1..1011; pattern `^arn:aws:chatbot:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:custom-action/[a-zA-Z0-9_-]{1,64}$` | The resource (for example, a custom action) Amazon Resource Name (ARN) to unlink. |
| `ChatConfiguration` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The channel configuration the resource is being disassociated from. |

Response (`DisassociateFromConfigurationResult`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

Example from the model (`smithy.api#examples` of `DisassociateFromConfiguration`, lines 2197-2204 of the model file, verbatim): Disassociate a custom action from a configuration

```json
          {
            "title": "Disassociate a custom action from a configuration",
            "input": {
              "Resource": "arn:aws:chatbot::1234567890:custom-action/my-custom-action",
              "ChatConfiguration": "arn:aws:chatbot::1234567890:chat-configuration/slack-channel/my-channel"
            },
            "output": {}
          }
```

### `GetAccountPreferences`

- Returns AWS Chatbot account preferences.
- HTTP: `POST /get-account-preferences` (success 200)
- CLI: `aws chatbot get-account-preferences`
- boto3: `get_account_preferences` (client `chatbot`)
- IAM actions: `chatbot:GetAccountPreferences`
- Read-only

Request (`GetAccountPreferencesRequest`):

(no members)

Response (`GetAccountPreferencesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountPreferences` | [AccountPreferences](shapes-1.md#accountpreferences) | body |  | The preferences related to AWS Chatbot usage in the calling AWS account. |

Errors: [`GetAccountPreferencesException`](shapes-1.md#getaccountpreferencesexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetCustomAction`

- Returns a custom action.
- HTTP: `POST /get-custom-action` (success 200)
- CLI: `aws chatbot get-custom-action`
- boto3: `get_custom_action` (client `chatbot`)
- IAM actions: `chatbot:GetCustomAction`
- Read-only

Request (`GetCustomActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CustomActionArn` | string | body | yes | length 1..1011; pattern `^arn:aws:chatbot:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:custom-action/[a-zA-Z0-9_-]{1,64}$` | Returns the fully defined Amazon Resource Name (ARN) of the custom action. |

Response (`GetCustomActionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomAction` | [CustomAction](shapes-1.md#customaction) | body |  | Returns the custom action. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

Example from the model (`smithy.api#examples` of `GetCustomAction`, lines 2337-2351 of the model file, verbatim): Get a custom action

```json
          {
            "title": "Get a custom action",
            "input": {
              "CustomActionArn": "arn:aws:chatbot::1234567890:custom-action/my-custom-action"
            },
            "output": {
              "CustomAction": {
                "CustomActionArn": "arn:aws:chatbot::1234567890:custom-action/my-custom-action",
                "ActionName": "my-custom-action",
                "Definition": {
                  "CommandText": "lambda invoke $functionName"
                }
              }
            }
          }
```

### `GetMicrosoftTeamsChannelConfiguration`

- Returns a Microsoft Teams channel configuration in an AWS account.
- HTTP: `POST /get-ms-teams-channel-configuration` (success 200)
- CLI: `aws chatbot get-microsoft-teams-channel-configuration`
- boto3: `get_microsoft_teams_channel_configuration` (client `chatbot`)
- IAM actions: `chatbot:GetMicrosoftTeamsChannelConfiguration`
- Read-only

Request (`GetTeamsChannelConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfigurationArn` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the MicrosoftTeamsChannelConfiguration to retrieve. |

Response (`GetTeamsChannelConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChannelConfiguration` | [TeamsChannelConfiguration](shapes-1.md#teamschannelconfiguration) | body |  | The configuration for a Microsoft Teams channel configured with AWS Chatbot. |

Errors: [`GetTeamsChannelConfigurationException`](shapes-1.md#getteamschannelconfigurationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListAssociations`

- Lists resources associated with a channel configuration.
- HTTP: `POST /list-associations` (success 200)
- CLI: `aws chatbot list-associations`
- boto3: `list_associations` (client `chatbot`)
- IAM actions: `chatbot:ListAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Associations`
- Read-only

Request (`ListAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfiguration` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The channel configuration to list associations for. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to include in the response. If more results exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | body | no | length 1..1024; pattern `^[\x20-\x7F]+$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Response (`ListAssociationsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Associations` | list<[AssociationListing](shapes-1.md#associationlisting)> | body |  | The resources associated with this channel configuration. |
| `NextToken` | string | body | length 1..1024; pattern `^[\x20-\x7F]+$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Example from the model (`smithy.api#examples` of `ListAssociations`, lines 2557-2569 of the model file, verbatim): List custom actions associated with a configuration

```json
          {
            "title": "List custom actions associated with a configuration",
            "input": {
              "ChatConfiguration": "arn:aws:chatbot::1234567890:chat-configuration/slack-channel/my-channel"
            },
            "output": {
              "Associations": [
                {
                  "Resource": "arn:aws:chatbot::1234567890:custom-action/my-custom-action"
                }
              ]
            }
          }
```

### `ListCustomActions`

- Lists custom actions defined in this account.
- HTTP: `POST /list-custom-actions` (success 200)
- CLI: `aws chatbot list-custom-actions`
- boto3: `list_custom_actions` (client `chatbot`)
- IAM actions: `chatbot:ListCustomActions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `CustomActions`
- Read-only

Request (`ListCustomActionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to include in the response. If more results exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | body | no | length 1..1024; pattern `^[\x20-\x7F]+$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Response (`ListCustomActionsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomActions` | list<string> | body |  | A list of custom actions. |
| `NextToken` | string | body | length 1..1024; pattern `^[\x20-\x7F]+$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

Example from the model (`smithy.api#examples` of `ListCustomActions`, lines 2672-2680 of the model file, verbatim): List custom actions

```json
          {
            "title": "List custom actions",
            "input": {},
            "output": {
              "CustomActions": [
                "arn:aws:chatbot::1234567890:custom-action/my-custom-action"
              ]
            }
          }
```

### `ListMicrosoftTeamsChannelConfigurations`

- Lists all AWS Chatbot Microsoft Teams channel configurations in an AWS account.
- HTTP: `POST /list-ms-teams-channel-configurations` (success 200)
- CLI: `aws chatbot list-microsoft-teams-channel-configurations`
- boto3: `list_microsoft_teams_channel_configurations` (client `chatbot`)
- IAM actions: `chatbot:ListMicrosoftTeamsChannelConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `TeamChannelConfigurations`
- Read-only

Request (`ListTeamsChannelConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to include in the response. If more results exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | body | no | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |
| `TeamId` | string | body | no | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The ID of the Microsoft Teams authorized with AWS Chatbot.<br>To get the team ID, you must perform the initial authorization flow with Microsoft Teams in the AWS Chatbot console. Then you can copy and paste the team ID from the console. For more information, see [Step 1: Configure a Microsoft Teams client](https://docs.aws.amazon.com/chatbot/latest/adminguide/teams-setup.html#teams-client-setup) in the AWS Chatbot Administrator Guide. |

Response (`ListTeamsChannelConfigurationsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |
| `TeamChannelConfigurations` | list<[TeamsChannelConfiguration](shapes-1.md#teamschannelconfiguration)> | body |  | A list of AWS Chatbot channel configurations for Microsoft Teams. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ListTeamsChannelConfigurationsException`](shapes-1.md#listteamschannelconfigurationsexception)

### `ListMicrosoftTeamsConfiguredTeams`

- Lists all authorized Microsoft Teams for an AWS Account
- HTTP: `POST /list-ms-teams-configured-teams` (success 200)
- CLI: `aws chatbot list-microsoft-teams-configured-teams`
- boto3: `list_microsoft_teams_configured_teams` (client `chatbot`)
- IAM actions: `chatbot:ListMicrosoftTeamsConfiguredTeams`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ConfiguredTeams`
- Read-only

Request (`ListMicrosoftTeamsConfiguredTeamsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to include in the response. If more results exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | body | no | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Response (`ListMicrosoftTeamsConfiguredTeamsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfiguredTeams` | list<[ConfiguredTeam](shapes-1.md#configuredteam)> | body |  | A list of teams in Microsoft Teams that are configured with AWS Chatbot. |
| `NextToken` | string | body | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ListMicrosoftTeamsConfiguredTeamsException`](shapes-1.md#listmicrosoftteamsconfiguredteamsexception)

### `ListMicrosoftTeamsUserIdentities`

- A list all Microsoft Teams user identities with a mapped role.
- HTTP: `POST /list-ms-teams-user-identities` (success 200)
- CLI: `aws chatbot list-microsoft-teams-user-identities`
- boto3: `list_microsoft_teams_user_identities` (client `chatbot`)
- IAM actions: `chatbot:ListMicrosoftTeamsUserIdentities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `TeamsUserIdentities`
- Read-only

Request (`ListMicrosoftTeamsUserIdentitiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfigurationArn` | string | body | no | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the MicrosoftTeamsChannelConfiguration associated with the user identities to list. |
| `NextToken` | string | body | no | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to include in the response. If more results exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |

Response (`ListMicrosoftTeamsUserIdentitiesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TeamsUserIdentities` | list<[TeamsUserIdentity](shapes-1.md#teamsuseridentity)> | body |  | User level permissions associated to a channel configuration. |
| `NextToken` | string | body | length 1..1276; pattern `^[a-zA-Z0-9=\/+_.\-,#:\\"{}]{4,1276}$` | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ListMicrosoftTeamsUserIdentitiesException`](shapes-1.md#listmicrosoftteamsuseridentitiesexception)

### `ListTagsForResource`

- Lists all of the tags associated with the Amazon Resource Name (ARN) that you specify. The resource can be a user, server, or role.
- HTTP: `POST /list-tags-for-resource` (success 200)
- CLI: `aws chatbot list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `chatbot`)
- IAM actions: `chatbot:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceARN` | string | body | yes | length 1..1011; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The ARN of the resource to list tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | Key-value pairs that are assigned to a resource, usually for the purpose of grouping and searching for items. Tags are metadata that you define. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `TagResource`

- Attaches a key-value pair to a resource, as identified by its Amazon Resource Name (ARN). Resources are users, servers, roles, and other entities.
- HTTP: `POST /tag-resource` (success 200)
- CLI: `aws chatbot tag-resource`
- boto3: `tag_resource` (client `chatbot`)
- IAM actions: `chatbot:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceARN` | string | body | yes | length 1..1011; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The ARN of the configuration. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes | length 0..200 | A list of tags to apply to the configuration. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UntagResource`

- Detaches a key-value pair from a resource, as identified by its Amazon Resource Name (ARN). Resources are users, servers, roles, and other entities.
- HTTP: `POST /untag-resource` (success 200)
- CLI: `aws chatbot untag-resource`
- boto3: `untag_resource` (client `chatbot`)
- IAM actions: `chatbot:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceARN` | string | body | yes | length 1..1011; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The value of the resource that will have the tag removed. An Amazon Resource Name (ARN) is an identifier for a specific AWS resource, such as a server, user, or role. |
| `TagKeys` | list<string> | body | yes | length 0..200 | TagKeys are key-value pairs assigned to ARNs that can be used to group and search for resources by type. This metadata can be attached to resources for any purpose. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateAccountPreferences`

- Updates AWS Chatbot account preferences.
- HTTP: `POST /update-account-preferences` (success 200)
- CLI: `aws chatbot update-account-preferences`
- boto3: `update_account_preferences` (client `chatbot`)
- IAM actions: `chatbot:UpdateAccountPreferences`

Request (`UpdateAccountPreferencesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UserAuthorizationRequired` | boolean | body | no |  | Enables use of a user role requirement in your chat configuration. |
| `TrainingDataCollectionEnabled` | boolean | body | no |  | Turns on training data collection.<br>This helps improve the AWS Chatbot experience by allowing AWS Chatbot to store and use your customer information, such as AWS Chatbot configurations, notifications, user inputs, AWS Chatbot generated responses, and interaction data. This data helps us to continuously improve and develop Artificial Intelligence (AI) technologies. Your data is not shared with any third parties and is protected using sophisticated controls to prevent unauthorized access and misuse. AWS Chatbot does not store or use interactions in chat channels with Amazon Q for training AI technologies for AWS Chatbot. |

Response (`UpdateAccountPreferencesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountPreferences` | [AccountPreferences](shapes-1.md#accountpreferences) | body |  | Preferences related to AWS Chatbot usage in the calling AWS account. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`UpdateAccountPreferencesException`](shapes-1.md#updateaccountpreferencesexception)

### `UpdateChimeWebhookConfiguration`

- Updates a Amazon Chime webhook configuration.
- HTTP: `POST /update-chime-webhook-configuration` (success 200)
- CLI: `aws chatbot update-chime-webhook-configuration`
- boto3: `update_chime_webhook_configuration` (client `chatbot`)
- IAM actions: `chatbot:UpdateChimeWebhookConfiguration`, `iam:PassRole`

Request (`UpdateChimeWebhookConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfigurationArn` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the ChimeWebhookConfiguration to update. |
| `WebhookDescription` | string | body | no | length 1..255; sensitive | A description of the webhook. We recommend using the convention `RoomName/WebhookName`.<br>For more information, see [Tutorial: Get started with Amazon Chime](https://docs.aws.amazon.com/chatbot/latest/adminguide/chime-setup.html) in the AWS Chatbot Administrator Guide. |
| `WebhookUrl` | string | body | no | length 1..255; pattern `^https://hooks\.chime\.aws/incomingwebhooks/[A-Za-z0-9\-]+?\?token=[A-Za-z0-9\-]+$`; sensitive | The URL for the Amazon Chime webhook. |
| `SnsTopicArns` | list<string> | body | no |  | The ARNs of the SNS topics that deliver notifications to AWS Chatbot. |
| `IamRoleArn` | string | body | no | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | A user-defined role that AWS Chatbot assumes. This is not the service-linked role.<br>For more information, see [IAM policies for AWS Chatbot](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-iam-policies.html) in the AWS Chatbot Administrator Guide. |
| `LoggingLevel` | string | body | no | length 4..5; pattern `^(ERROR\|INFO\|NONE)$` | Logging levels include `ERROR`, `INFO`, or `NONE`. |

Response (`UpdateChimeWebhookConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WebhookConfiguration` | [ChimeWebhookConfiguration](shapes-1.md#chimewebhookconfiguration) | body |  | A Amazon Chime webhook configuration. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UpdateChimeWebhookConfigurationException`](shapes-1.md#updatechimewebhookconfigurationexception)

### `UpdateCustomAction`

- Updates a custom action.
- HTTP: `POST /update-custom-action` (success 200)
- CLI: `aws chatbot update-custom-action`
- boto3: `update_custom_action` (client `chatbot`)
- IAM actions: `chatbot:UpdateCustomAction`

Request (`UpdateCustomActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CustomActionArn` | string | body | yes | length 1..1011; pattern `^arn:aws:chatbot:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:custom-action/[a-zA-Z0-9_-]{1,64}$` | The fully defined Amazon Resource Name (ARN) of the custom action. |
| `Definition` | [CustomActionDefinition](shapes-1.md#customactiondefinition) | body | yes |  | The definition of the command to run when invoked as an alias or as an action button. |
| `AliasName` | string | body | no | length 1..30; pattern `^[A-Za-z0-9-_]+$` | The name used to invoke this action in the chat channel. For example, `@aws run my-alias`. |
| `Attachments` | list<[CustomActionAttachment](shapes-1.md#customactionattachment)> | body | no |  | Defines when this custom action button should be attached to a notification. |

Response (`UpdateCustomActionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomActionArn` | string | body | length 1..1011; pattern `^arn:aws:chatbot:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:custom-action/[a-zA-Z0-9_-]{1,64}$` | The fully defined ARN of the custom action. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

Example from the model (`smithy.api#examples` of `UpdateCustomAction`, lines 4063-4075 of the model file, verbatim): Update the command definition of an existing action

```json
          {
            "title": "Update the command definition of an existing action",
            "documentation": "Updates the command text of a custom action without altering the existing alias name or attachment criteria",
            "input": {
              "CustomActionArn": "arn:aws:chatbot::1234567890:custom-action/my-custom-action",
              "Definition": {
                "CommandText": "lambda invoke MyNewFunction"
              }
            },
            "output": {
              "CustomActionArn": "arn:aws:chatbot::1234567890:custom-action/my-custom-action"
            }
          }
```

### `UpdateMicrosoftTeamsChannelConfiguration`

- Updates an Microsoft Teams channel configuration.
- HTTP: `POST /update-ms-teams-channel-configuration` (success 200)
- CLI: `aws chatbot update-microsoft-teams-channel-configuration`
- boto3: `update_microsoft_teams_channel_configuration` (client `chatbot`)
- IAM actions: `chatbot:UpdateMicrosoftTeamsChannelConfiguration`, `iam:PassRole`

Request (`UpdateTeamsChannelConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfigurationArn` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the TeamsChannelConfiguration to update. |
| `ChannelId` | string | body | yes | length 1..255; pattern `^([a-zA-Z0-9-_=+\/.,])*%3[aA]([a-zA-Z0-9-_=+\/.,])*%40([a-zA-Z0-9-_=+\/.,])*$` | The ID of the Microsoft Teams channel. |
| `ChannelName` | string | body | no | length 1..1000; pattern `^(.*)$`; sensitive | The name of the Microsoft Teams channel. |
| `SnsTopicArns` | list<string> | body | no |  | The Amazon Resource Names (ARNs) of the SNS topics that deliver notifications to AWS Chatbot. |
| `IamRoleArn` | string | body | no | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | A user-defined role that AWS Chatbot assumes. This is not the service-linked role.<br>For more information, see [IAM policies for AWS Chatbot](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-iam-policies.html) in the AWS Chatbot Administrator Guide. |
| `LoggingLevel` | string | body | no | length 4..5; pattern `^(ERROR\|INFO\|NONE)$` | Logging levels include `ERROR`, `INFO`, or `NONE`. |
| `GuardrailPolicyArns` | list<string> | body | no |  | The list of IAM policy ARNs that are applied as channel guardrails. The AWS managed `AdministratorAccess` policy is applied by default if this is not set. |
| `UserAuthorizationRequired` | boolean | body | no |  | Enables use of a user role requirement in your chat configuration. |

Response (`UpdateTeamsChannelConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChannelConfiguration` | [TeamsChannelConfiguration](shapes-1.md#teamschannelconfiguration) | body |  | The configuration for a Microsoft Teams channel configured with AWS Chatbot. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UpdateTeamsChannelConfigurationException`](shapes-1.md#updateteamschannelconfigurationexception)

### `UpdateSlackChannelConfiguration`

- Updates a Slack channel configuration.
- HTTP: `POST /update-slack-channel-configuration` (success 200)
- CLI: `aws chatbot update-slack-channel-configuration`
- boto3: `update_slack_channel_configuration` (client `chatbot`)
- IAM actions: `chatbot:UpdateSlackChannelConfiguration`, `iam:PassRole`

Request (`UpdateSlackChannelConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChatConfigurationArn` | string | body | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the SlackChannelConfiguration to update. |
| `SlackChannelId` | string | body | yes | length 1..255; pattern `^[A-Za-z0-9]+$` | The ID of the Slack channel.<br>To get this ID, open Slack, right click on the channel name in the left pane, then choose Copy Link. The channel ID is the 9-character string at the end of the URL. For example, ABCBBLZZZ. |
| `SlackChannelName` | string | body | no | length 1..255; sensitive | The name of the Slack channel. |
| `SnsTopicArns` | list<string> | body | no |  | The Amazon Resource Names (ARNs) of the SNS topics that deliver notifications to AWS Chatbot. |
| `IamRoleArn` | string | body | no | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | A user-defined role that AWS Chatbot assumes. This is not the service-linked role.<br>For more information, see [IAM policies for AWS Chatbot](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-iam-policies.html) in the AWS Chatbot Administrator Guide. |
| `LoggingLevel` | string | body | no | length 4..5; pattern `^(ERROR\|INFO\|NONE)$` | Logging levels include `ERROR`, `INFO`, or `NONE`. |
| `GuardrailPolicyArns` | list<string> | body | no |  | The list of IAM policy ARNs that are applied as channel guardrails. The AWS managed `AdministratorAccess` policy is applied by default if this is not set. |
| `UserAuthorizationRequired` | boolean | body | no |  | Enables use of a user role requirement in your chat configuration. |

Response (`UpdateSlackChannelConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChannelConfiguration` | [SlackChannelConfiguration](shapes-1.md#slackchannelconfiguration) | body |  | The configuration for a Slack channel configured with AWS Chatbot. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UpdateSlackChannelConfigurationException`](shapes-1.md#updateslackchannelconfigurationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chatbot/service/2017-10-11/chatbot-2017-10-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_chatbot.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/chatbot/2017-10-11/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/chatbot/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chatbot/service/2017-10-11/chatbot-2017-10-11.json
---

# AWS Chatbot data types (chatbot)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `chatbot`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chatbot/service/2017-10-11/chatbot-2017-10-11.json#L325-L337 (shape `ConflictException`, lines 325-337 of the model file, verbatim):

```json
    "com.amazonaws.chatbot#ConflictException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.chatbot#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>There was an issue processing your request.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 409
      }
    },
```

## Options / Props

### AccountPreferences

- Kind: structure
- Preferences related to AWS Chatbot usage in the calling AWS account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserAuthorizationRequired` | boolean | no |  | Enables use of a user role requirement in your chat configuration. |
| `TrainingDataCollectionEnabled` | boolean | no |  | Turns on training data collection.<br>This helps improve the AWS Chatbot experience by allowing AWS Chatbot to store and use your customer information, such as AWS Chatbot configurations, notifications, user inputs, AWS Chatbot generated responses, and interaction data. This data helps us to continuously improve and develop Artificial Intelligence (AI) technologies. Your data is not shared with any third parties and is protected using sophisticated controls to prevent unauthorized access and misuse. AWS Chatbot does not store or use interactions in chat channels with Amazon Q for training AI technologies for AWS Chatbot. |

### AssociationListing

- Kind: structure
- A listing of an association with a channel configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resource` | string | yes | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the resource (for example, a custom action). |

### ChimeWebhookConfiguration

- Kind: structure
- An AWS Chatbot configuration for Amazon Chime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebhookDescription` | string | yes | length 1..255; sensitive | A description of the webhook. We recommend using the convention `RoomName/WebhookName`.<br>For more information, see [Tutorial: Get started with Amazon Chime](https://docs.aws.amazon.com/chatbot/latest/adminguide/chime-setup.html) in the AWS Chatbot Administrator Guide. |
| `ChatConfigurationArn` | string | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the ChimeWebhookConfiguration. |
| `IamRoleArn` | string | yes | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | A user-defined role that AWS Chatbot assumes. This is not the service-linked role.<br>For more information, see [IAM policies for AWS Chatbot](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-iam-policies.html) in the AWS Chatbot Administrator Guide. |
| `SnsTopicArns` | list<string> | yes |  | The Amazon Resource Names (ARNs) of the SNS topics that deliver notifications to AWS Chatbot. |
| `ConfigurationName` | string | no | length 1..128; pattern `^[A-Za-z0-9-_]+$` | The name of the configuration. |
| `LoggingLevel` | string | no | length 4..5; pattern `^(ERROR\|INFO\|NONE)$` | Logging levels include `ERROR`, `INFO`, or `NONE`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs. |
| `State` | string | no | pattern `^(ENABLED\|DISABLED)$` | Either `ENABLED` or `DISABLED`. The resource returns `DISABLED` if the organization's AWS Chatbot policy has explicitly denied that configuration. For example, if Amazon Chime is disabled. |
| `StateReason` | string | no |  | Provided if State is `DISABLED`. Provides context as to why the resource is disabled. |

### ConfiguredTeam

- Kind: structure
- A Microsoft Teams team that is authorized with AWS Chatbot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantId` | string | yes | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The ID of the Microsoft Teams tenant. |
| `TeamId` | string | yes | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The ID of the Microsoft Teams authorized with AWS Chatbot.<br>To get the team ID, you must perform the initial authorization flow with Microsoft Teams in the AWS Chatbot console. Then you can copy and paste the team ID from the console. For more information, see [Step 1: Configure a Microsoft Teams client](https://docs.aws.amazon.com/chatbot/latest/adminguide/teams-setup.html#teams-client-setup) in the AWS Chatbot Administrator Guide. |
| `TeamName` | string | no | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The name of the Microsoft Teams Team. |
| `State` | string | no | pattern `^(ENABLED\|DISABLED)$` | Either `ENABLED` or `DISABLED`. The resource returns `DISABLED` if the organization's AWS Chatbot policy has explicitly denied that configuration. For example, if Amazon Chime is disabled. |
| `StateReason` | string | no |  | Provided if State is `DISABLED`. Provides context as to why the resource is disabled. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There was an issue processing your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CreateChimeWebhookConfigurationException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CreateSlackChannelConfigurationException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CreateTeamsChannelConfigurationException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CustomAction

- Kind: structure
- Represents a parameterized command that can be invoked as an alias or as a notification button in the chat client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomActionArn` | string | yes | length 1..1011; pattern `^arn:aws:chatbot:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:custom-action/[a-zA-Z0-9_-]{1,64}$` | The fully defined Amazon Resource Name (ARN) of the custom action. |
| `Definition` | [CustomActionDefinition](shapes-1.md#customactiondefinition) | yes |  | The definition of the command to run when invoked an alias or as an action button. |
| `AliasName` | string | no | length 1..30; pattern `^[A-Za-z0-9-_]+$` | The name used to invoke this action in the chat channel. For example, `@aws run my-alias`. |
| `Attachments` | list<[CustomActionAttachment](shapes-1.md#customactionattachment)> | no |  | Defines when this custom action button should be attached to a notification. |
| `ActionName` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]{1,64}$` | The name of the custom action that is included in the ARN. |

### CustomActionAttachment

- Kind: structure
- Defines when a custom action button should be attached to a notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotificationType` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]+$` | The type of notification that the custom action should be attached to. |
| `ButtonText` | string | no | length 1..50; pattern `^[\S\s]+$` | The text of the button that appears on the notification. |
| `Criteria` | list<[CustomActionAttachmentCriteria](shapes-1.md#customactionattachmentcriteria)> | no | length 1..5 | The criteria for when a button should be shown based on values in the notification. |
| `Variables` | map<string, string> | no | length 1..5 | The variables to extract from the notification. |

### CustomActionAttachmentCriteria

- Kind: structure
- A criteria for when a button should be shown based on values in the notification

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [CustomActionAttachmentCriteriaOperator](shapes-1.md#customactionattachmentcriteriaoperator) | yes |  | The operation to perform on the named variable. |
| `VariableName` | string | yes | length 1..100; pattern `^[A-Za-z0-9-_]+$` | The name of the variable to operate on. |
| `Value` | string | no | length 0..1024; pattern `^[\S\s]+$` | A value that is compared with the actual value of the variable based on the behavior of the operator. |

### CustomActionAttachmentCriteriaOperator

- Kind: enum

| Value | Description |
|---|---|
| `HAS_VALUE` |  |
| `EQUALS` |  |

### CustomActionDefinition

- Kind: structure
- The definition of the command to run when invoked as an alias or as an action button.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommandText` | string | yes | length 1..100; pattern `^[\S\s]+$` | The command string to run which may include variables by prefixing with a dollar sign ($). |

### DeleteChimeWebhookConfigurationException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DeleteMicrosoftTeamsUserIdentityException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DeleteSlackChannelConfigurationException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DeleteSlackUserIdentityException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DeleteSlackWorkspaceAuthorizationFault

- Kind: structure (error, server, HTTP 500)
- There was an issue deleting your Slack workspace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DeleteTeamsChannelConfigurationException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DeleteTeamsConfiguredTeamException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DescribeChimeWebhookConfigurationsException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DescribeSlackChannelConfigurationsException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DescribeSlackUserIdentitiesException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DescribeSlackWorkspacesException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### GetAccountPreferencesException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### GetTeamsChannelConfigurationException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InternalServiceError

- Kind: structure (error, server, HTTP 500)
- Unexpected error during processing of request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- Your request input doesn't meet the constraints required by AWS Chatbot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- Your request input doesn't meet the constraints required by AWS Chatbot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 403)
- You have exceeded a service limit for AWS Chatbot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ListMicrosoftTeamsConfiguredTeamsException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ListMicrosoftTeamsUserIdentitiesException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ListTeamsChannelConfigurationsException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- We were unable to find the resource for your request

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceUnavailableException

- Kind: structure (error, client, HTTP 429)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SlackChannelConfiguration

- Kind: structure
- An AWS Chatbot configuration for Slack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SlackTeamName` | string | yes | length 1..255 | Name of the Slack workspace. |
| `SlackTeamId` | string | yes | length 1..255; pattern `^[0-9A-Z]{1,255}$` | The ID of the Slack workspace authorized with Amazon Chime. |
| `SlackChannelId` | string | yes | length 1..255; pattern `^[A-Za-z0-9]+$` | The ID of the Slack channel.<br>To get this ID, open Slack, right click on the channel name in the left pane, then choose Copy Link. The channel ID is the 9-character string at the end of the URL. For example, ABCBBLZZZ. |
| `SlackChannelName` | string | yes | length 1..255; sensitive | The name of the Slack channel. |
| `ChatConfigurationArn` | string | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the SlackChannelConfiguration. |
| `IamRoleArn` | string | yes | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | A user-defined role that AWS Chatbot assumes. This is not the service-linked role.<br>For more information, see [IAM policies for AWS Chatbot](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-iam-policies.html) in the AWS Chatbot Administrator Guide. |
| `SnsTopicArns` | list<string> | yes |  | The ARNs of the SNS topics that deliver notifications to AWS Chatbot. |
| `ConfigurationName` | string | no | length 1..128; pattern `^[A-Za-z0-9-_]+$` | The name of the configuration. |
| `LoggingLevel` | string | no | length 4..5; pattern `^(ERROR\|INFO\|NONE)$` | Logging levels include `ERROR`, `INFO`, or `NONE`. |
| `GuardrailPolicyArns` | list<string> | no |  | The list of IAM policy ARNs that are applied as channel guardrails. The AWS managed `AdministratorAccess` policy is applied by default if this is not set. |
| `UserAuthorizationRequired` | boolean | no |  | Enables use of a user role requirement in your chat configuration. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs. |
| `State` | string | no | pattern `^(ENABLED\|DISABLED)$` | Either `ENABLED` or `DISABLED`. The resource returns `DISABLED` if the organization's AWS Chatbot policy has explicitly denied that configuration. For example, if Amazon Chime is disabled. |
| `StateReason` | string | no |  | Provided if State is `DISABLED`. Provides context as to why the resource is disabled. |

### SlackUserIdentity

- Kind: structure
- Identifes a user level permission for a channel configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamRoleArn` | string | yes | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | A user-defined role that AWS Chatbot assumes. This is not the service-linked role.<br>For more information, see [IAM policies for AWS Chatbot](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-iam-policies.html) in the AWS Chatbot Administrator Guide. |
| `ChatConfigurationArn` | string | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the SlackChannelConfiguration associated with the user identity to delete. |
| `SlackTeamId` | string | yes | length 1..255; pattern `^[0-9A-Z]{1,255}$` | The ID of the Slack workspace authorized with AWS Chatbot. |
| `SlackUserId` | string | yes | length 1..255; pattern `^(.*)$` | The ID of the user in Slack |
| `AwsUserIdentity` | string | no | length 15..1101; pattern `^arn:aws:(iam\|sts)::[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The AWS user identity ARN used to associate a Slack user ID with an IAM Role. |

### SlackWorkspace

- Kind: structure
- A Slack workspace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SlackTeamId` | string | yes | length 1..255; pattern `^[0-9A-Z]{1,255}$` | The ID of the Slack workspace authorized with AWS Chatbot. |
| `SlackTeamName` | string | yes | length 1..255 | The name of the Slack workspace. |
| `State` | string | no | pattern `^(ENABLED\|DISABLED)$` | Either `ENABLED` or `DISABLED`. The resource returns `DISABLED` if the organization's AWS Chatbot policy has explicitly denied that configuration. For example, if Amazon Chime is disabled. |
| `StateReason` | string | no |  | Provided if State is `DISABLED`. Provides context as to why the resource is disabled. |

### Tag

- Kind: structure
- A key-value pair. A tag consists of a tag key and a tag value. Tag keys and tag values are both required, but tag values can be empty (null) strings.<br>Important:<br>Do not include confidential or sensitive information in this field.<br>For more information, see [User-Defined Tag Restrictions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/allocation-tag-restrictions.html) in the AWS Billing and Cost Management User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKey` | string | yes | length 1..128 | The key of the tag. |
| `TagValue` | string | yes | length 0..256 | The value of the tag. |

### TeamsChannelConfiguration

- Kind: structure
- An AWS Chatbot configuration for Microsoft Teams.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelId` | string | yes | length 1..255; pattern `^([a-zA-Z0-9-_=+\/.,])*%3[aA]([a-zA-Z0-9-_=+\/.,])*%40([a-zA-Z0-9-_=+\/.,])*$` | The ID of the Microsoft Teams channel. |
| `ChannelName` | string | no | length 1..1000; pattern `^(.*)$`; sensitive | The name of the Microsoft Teams channel. |
| `TeamId` | string | yes | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The ID of the Microsoft Teams authorized with AWS Chatbot.<br>To get the team ID, you must perform the initial authorization flow with Microsoft Teams in the AWS Chatbot console. Then you can copy and paste the team ID from the console. For more information, see [Step 1: Configure a Microsoft Teams client](https://docs.aws.amazon.com/chatbot/latest/adminguide/teams-setup.html#teams-client-setup) in the AWS Chatbot Administrator Guide. |
| `TeamName` | string | no | length 1..255; pattern `^(.*)$`; sensitive | The name of the Microsoft Teams Team. |
| `TenantId` | string | yes | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The ID of the Microsoft Teams tenant. |
| `ChatConfigurationArn` | string | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the MicrosoftTeamsChannelConfiguration associated with the user identity to delete. |
| `IamRoleArn` | string | yes | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | A user-defined role that AWS Chatbot assumes. This is not the service-linked role.<br>For more information, see [IAM policies for AWS Chatbot](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-iam-policies.html) in the AWS Chatbot Administrator Guide. |
| `SnsTopicArns` | list<string> | yes |  | The Amazon Resource Names (ARNs) of the SNS topics that deliver notifications to AWS Chatbot. |
| `ConfigurationName` | string | no | length 1..128; pattern `^[A-Za-z0-9-_]+$` | The name of the configuration. |
| `LoggingLevel` | string | no | length 4..5; pattern `^(ERROR\|INFO\|NONE)$` | Logging levels include `ERROR`, `INFO`, or `NONE`. |
| `GuardrailPolicyArns` | list<string> | no |  | The list of IAM policy ARNs that are applied as channel guardrails. The AWS managed `AdministratorAccess` policy is applied by default if this is not set. |
| `UserAuthorizationRequired` | boolean | no |  | Enables use of a user role requirement in your chat configuration. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs. |
| `State` | string | no | pattern `^(ENABLED\|DISABLED)$` | Either `ENABLED` or `DISABLED`. The resource returns `DISABLED` if the organization's AWS Chatbot policy has explicitly denied that configuration. For example, if Amazon Chime is disabled. |
| `StateReason` | string | no |  | Provided if State is `DISABLED`. Provides context as to why the resource is disabled. |

### TeamsUserIdentity

- Kind: structure
- Identifes a user level permission for a channel configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamRoleArn` | string | yes | length 12..1224; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | A user-defined role that AWS Chatbot assumes. This is not the service-linked role.<br>For more information, see [IAM policies for AWS Chatbot](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-iam-policies.html) in the AWS Chatbot Administrator Guide. |
| `ChatConfigurationArn` | string | yes | length 19..1169; pattern `^arn:aws:(wheatley\|chatbot):[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the MicrosoftTeamsChannelConfiguration associated with the user identity to delete. |
| `TeamId` | string | yes | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The ID of the Microsoft Teams authorized with AWS Chatbot.<br>To get the team ID, you must perform the initial authorization flow with Microsoft Teams in the AWS Chatbot console. Then you can copy and paste the team ID from the console. For more information, see [Step 1: Configure a Microsoft Teams client](https://docs.aws.amazon.com/chatbot/latest/adminguide/teams-setup.html#teams-client-setup) in the AWS Chatbot Administrator Guide. |
| `UserId` | string | no | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The Microsoft Teams user ID. |
| `AwsUserIdentity` | string | no | length 15..1101; pattern `^arn:aws:(iam\|sts)::[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The AWS user identity ARN used to associate a Microsoft Teams user Identity with an IAM Role. |
| `TeamsChannelId` | string | no | length 1..255; pattern `^([a-zA-Z0-9-_=+\/.,])*%3[aA]([a-zA-Z0-9-_=+\/.,])*%40([a-zA-Z0-9-_=+\/.,])*$` | The ID of the Microsoft Teams channel. |
| `TeamsTenantId` | string | no | length 36..36; pattern `^[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}$` | The ID of the Microsoft Teams tenant. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The supplied list of tags contains too many tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 403)
- The request was rejected because it doesn't have valid credentials for the target resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UpdateAccountPreferencesException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UpdateChimeWebhookConfigurationException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UpdateSlackChannelConfigurationException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UpdateTeamsChannelConfigurationException

- Kind: structure (error, server, HTTP 500)
- We can’t process your request right now because of a server issue. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chatbot/service/2017-10-11/chatbot-2017-10-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

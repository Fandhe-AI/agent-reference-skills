---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-model-building-service/service/2017-04-19/lex-model-building-service-2017-04-19.json
---

# Amazon Lex Model Building Service data types (lex-model-building-service)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lex-model-building-service`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-model-building-service/service/2017-04-19/lex-model-building-service-2017-04-19.json#L1230-L1242 (shape `AccessDeniedException`, lines 1230-1242 of the model file, verbatim):

```json
    "com.amazonaws.lexmodelbuildingservice#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.lexmodelbuildingservice#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Your IAM user or role does not have permission to call the Amazon Lex V2 APIs\n      required to migrate your bot.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Your IAM user or role does not have permission to call the Amazon Lex V2 APIs required to migrate your bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request is not well formed. For example, a value is invalid or a required field is missing. Check the field values, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BotAliasMetadata

- Kind: structure
- Provides information about a bot alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the bot alias. |
| `description` | string | no | length 0..200 | A description of the bot alias. |
| `botVersion` | string | no | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the Amazon Lex bot to which the alias points. |
| `botName` | string | no | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot to which the alias points. |
| `lastUpdatedDate` | timestamp | no |  | The date that the bot alias was updated. When you create a resource, the creation date and last updated date are the same. |
| `createdDate` | timestamp | no |  | The date that the bot alias was created. |
| `checksum` | string | no |  | Checksum of the bot alias. |
| `conversationLogs` | [ConversationLogsResponse](shapes-1.md#conversationlogsresponse) | no |  | Settings that determine how Amazon Lex uses conversation logs for the alias. |

### BotChannelAssociation

- Kind: structure
- Represents an association between an Amazon Lex bot and an external messaging platform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the association between the bot and the channel. |
| `description` | string | no | length 0..200 | A text description of the association you are creating. |
| `botAlias` | string | no | length 1..100; pattern `^([A-Za-z]_?)+$` | An alias pointing to the specific version of the Amazon Lex bot to which this association is being made. |
| `botName` | string | no | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the Amazon Lex bot to which this association is being made.<br>Note:<br>Currently, Amazon Lex supports associations with Facebook and Slack, and Twilio. |
| `createdDate` | timestamp | no |  | The date that the association between the Amazon Lex bot and the channel was created. |
| `type` | [ChannelType](shapes-1.md#channeltype) | no |  | Specifies the type of association by indicating the type of channel being established between the Amazon Lex bot and the external messaging platform. |
| `botConfiguration` | map<string, string> | no | length 1..10; sensitive | Provides information necessary to communicate with the messaging platform. |
| `status` | [ChannelStatus](shapes-1.md#channelstatus) | no |  | The status of the bot channel.<br>- `CREATED` - The channel has been created and is ready for use.<br>- `IN_PROGRESS` - Channel creation is in progress.<br>- `FAILED` - There was an error creating the channel. For information about the reason for the failure, see the `failureReason` field. |
| `failureReason` | string | no |  | If `status` is `FAILED`, Amazon Lex provides the reason that it failed to create the association. |

### BotMetadata

- Kind: structure
- Provides information about a bot. .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot. |
| `description` | string | no | length 0..200 | A description of the bot. |
| `status` | [Status](shapes-1.md#status) | no |  | The status of the bot. |
| `lastUpdatedDate` | timestamp | no |  | The date that the bot was updated. When you create a bot, the creation date and last updated date are the same. |
| `createdDate` | timestamp | no |  | The date that the bot was created. |
| `version` | string | no | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the bot. For a new bot, the version is always `$LATEST`. |

### BuiltinIntentMetadata

- Kind: structure
- Provides metadata for a built-in intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `signature` | string | no |  | A unique identifier for the built-in intent. To find the signature for an intent, see [Standard Built-in Intents](https://developer.amazon.com/public/solutions/alexa/alexa-skills-kit/docs/built-in-intent-ref/standard-intents) in the Alexa Skills Kit. |
| `supportedLocales` | list<[Locale](shapes-1.md#locale)> | no |  | A list of identifiers for the locales that the intent supports. |

### BuiltinIntentSlot

- Kind: structure
- Provides information about a slot used in a built-in intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | A list of the slots defined for the intent. |

### BuiltinSlotTypeMetadata

- Kind: structure
- Provides information about a built in slot type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `signature` | string | no |  | A unique identifier for the built-in slot type. To find the signature for a slot type, see [Slot Type Reference](https://developer.amazon.com/public/solutions/alexa/alexa-skills-kit/docs/built-in-intent-ref/slot-type-reference) in the Alexa Skills Kit. |
| `supportedLocales` | list<[Locale](shapes-1.md#locale)> | no |  | A list of target locales for the slot. |

### ChannelStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `CREATED` |  |
| `FAILED` |  |

### ChannelType

- Kind: enum

| Value | Description |
|---|---|
| `Facebook` |  |
| `Slack` |  |
| `Twilio-Sms` |  |
| `Kik` |  |

### CodeHook

- Kind: structure
- Specifies a Lambda function that verifies requests to a bot or fulfills the user's request to a bot..

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:lambda:[a-z]+-[a-z]+(-[a-z]+)*-[0-9]:[0-9]{12}:function:[a-zA-Z0-9-_]+(\/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})?(:[a-zA-Z0-9-_]+)?$` | The Amazon Resource Name (ARN) of the Lambda function. |
| `messageVersion` | string | yes | length 1..5 | The version of the request-response that you want Amazon Lex to use to invoke your Lambda function. For more information, see using-lambda. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There was a conflict processing the request. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ContentType

- Kind: enum

| Value | Description |
|---|---|
| `PlainText` |  |
| `SSML` |  |
| `CustomPayload` |  |

### ConversationLogsRequest

- Kind: structure
- Provides the settings needed for conversation logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logSettings` | list<[LogSettingsRequest](shapes-1.md#logsettingsrequest)> | yes |  | The settings for your conversation logs. You can log the conversation text, conversation audio, or both. |
| `iamRoleArn` | string | yes | length 20..2048; pattern `^arn:[\w\-]+:iam::[\d]{12}:role/.+$` | The Amazon Resource Name (ARN) of an IAM role with permission to write to your CloudWatch Logs for text logs and your S3 bucket for audio logs. If audio encryption is enabled, this role also provides access permission for the AWS KMS key used for encrypting audio logs. For more information, see [Creating an IAM Role and Policy for Conversation Logs](https://docs.aws.amazon.com/lex/latest/dg/conversation-logs-role-and-policy.html). |

### ConversationLogsResponse

- Kind: structure
- Contains information about conversation log settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logSettings` | list<[LogSettingsResponse](shapes-1.md#logsettingsresponse)> | no |  | The settings for your conversation logs. You can log text, audio, or both. |
| `iamRoleArn` | string | no | length 20..2048; pattern `^arn:[\w\-]+:iam::[\d]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role used to write your logs to CloudWatch Logs or an S3 bucket. |

### Destination

- Kind: enum

| Value | Description |
|---|---|
| `CLOUDWATCH_LOGS` |  |
| `S3` |  |

### EnumerationValue

- Kind: structure
- Each slot type can have a set of values. Each enumeration value represents a value the slot type can take.<br>For example, a pizza ordering bot could have a slot type that specifies the type of crust that the pizza should have. The slot type could include the values<br>- thick<br>- thin<br>- stuffed

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..140 | The value of the slot type. |
| `synonyms` | list<string> | no |  | Additional values related to the slot type value. |

### ExportStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `READY` |  |
| `FAILED` |  |

### ExportType

- Kind: enum

| Value | Description |
|---|---|
| `ALEXA_SKILLS_KIT` |  |
| `LEX` |  |

### FollowUpPrompt

- Kind: structure
- A prompt for additional activity after an intent is fulfilled. For example, after the `OrderPizza` intent is fulfilled, you might prompt the user to find out whether the user wants to order drinks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prompt` | [Prompt](shapes-1.md#prompt) | yes |  | Prompts for information from the user. |
| `rejectionStatement` | [Statement](shapes-1.md#statement) | yes |  | If the user answers "no" to the question defined in the `prompt` field, Amazon Lex responds with this statement to acknowledge that the intent was canceled. |

### FulfillmentActivity

- Kind: structure
- Describes how the intent is fulfilled after the user provides all of the information required for the intent. You can provide a Lambda function to process the intent, or you can return the intent information to the client application. We recommend that you use a Lambda function so that the relevant logic lives in the Cloud and limit the client-side code primarily to presentation. If you need to update the logic, you only update the Lambda function; you don't need to upgrade your client application.<br>Consider the following examples:<br>- In a pizza ordering application, after the user provides all of the information for placing an order, you use a Lambda function to place an order with a pizzeria.<br>- In a gaming application, when a user says "pick up a rock," this information must go back to the client application so that it can perform the operation and update the graphics. In this case, you want Amazon Lex to return the intent data to the client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [FulfillmentActivityType](shapes-1.md#fulfillmentactivitytype) | yes |  | How the intent should be fulfilled, either by running a Lambda function or by returning the slot data to the client application. |
| `codeHook` | [CodeHook](shapes-1.md#codehook) | no |  | A description of the Lambda function that is run to fulfill the intent. |

### FulfillmentActivityType

- Kind: enum

| Value | Description |
|---|---|
| `ReturnIntent` |  |
| `CodeHook` |  |

### ImportStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `FAILED` |  |

### InputContext

- Kind: structure
- The name of a context that must be active for an intent to be selected by Amazon Lex.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the context. |

### Intent

- Kind: structure
- Identifies the specific version of an intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentName` | string | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the intent. |
| `intentVersion` | string | yes | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the intent. |

### IntentMetadata

- Kind: structure
- Provides information about an intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the intent. |
| `description` | string | no | length 0..200 | A description of the intent. |
| `lastUpdatedDate` | timestamp | no |  | The date that the intent was updated. When you create an intent, the creation date and last updated date are the same. |
| `createdDate` | timestamp | no |  | The date that the intent was created. |
| `version` | string | no | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the intent. |

### InternalFailureException

- Kind: structure (error, server, HTTP 500)
- An internal Amazon Lex error occurred. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KendraConfiguration

- Kind: structure
- Provides configuration information for the AMAZON.KendraSearchIntent intent. When you use this intent, Amazon Lex searches the specified Amazon Kendra index and returns documents from the index that match the user's utterance. For more information, see [AMAZON.KendraSearchIntent](http://docs.aws.amazon.com/lex/latest/dg/built-in-intent-kendra-search.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kendraIndex` | string | yes | length 20..2048; pattern `^arn:aws:kendra:[a-z]+-[a-z]+-[0-9]:[0-9]{12}:index\/[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The Amazon Resource Name (ARN) of the Amazon Kendra index that you want the AMAZON.KendraSearchIntent intent to search. The index must be in the same account and Region as the Amazon Lex bot. If the Amazon Kendra index does not exist, you get an exception when you call the `PutIntent` operation. |
| `queryFilterString` | string | no | length 0.. | A query filter that Amazon Lex sends to Amazon Kendra to filter the response from the query. The filter is in the format defined by Amazon Kendra. For more information, see [Filtering queries](http://docs.aws.amazon.com/kendra/latest/dg/filtering.html).<br>You can override this filter string with a new filter string at runtime. |
| `role` | string | yes | length 20..2048; pattern `^arn:aws:iam::[0-9]{12}:role/` | The Amazon Resource Name (ARN) of an IAM role that has permission to search the Amazon Kendra index. The role must be in the same account and Region as the Amazon Lex bot. If the role does not exist, you get an exception when you call the `PutIntent` operation. |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- The request exceeded a limit. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retryAfterSeconds` | string | no |  |  |
| `message` | string | no |  |  |

### Locale

- Kind: enum

| Value | Description |
|---|---|
| `de-DE` |  |
| `en-AU` |  |
| `en-GB` |  |
| `en-IN` |  |
| `en-US` |  |
| `es-419` |  |
| `es-ES` |  |
| `es-US` |  |
| `fr-FR` |  |
| `fr-CA` |  |
| `it-IT` |  |
| `ja-JP` |  |
| `ko-KR` |  |

### LogSettingsRequest

- Kind: structure
- Settings used to configure delivery mode and destination for conversation logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logType` | [LogType](shapes-1.md#logtype) | yes |  | The type of logging to enable. Text logs are delivered to a CloudWatch Logs log group. Audio logs are delivered to an S3 bucket. |
| `destination` | [Destination](shapes-1.md#destination) | yes |  | Where the logs will be delivered. Text logs are delivered to a CloudWatch Logs log group. Audio logs are delivered to an S3 bucket. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:[\w\-]+:kms:[\w\-]+:[\d]{12}:(?:key\/[\w\-]+\|alias\/[a-zA-Z0-9:\/_\-]{1,256})$` | The Amazon Resource Name (ARN) of the AWS KMS customer managed key for encrypting audio logs delivered to an S3 bucket. The key does not apply to CloudWatch Logs and is optional for S3 buckets. |
| `resourceArn` | string | yes | length 1..2048; pattern `^arn:[\w\-]+:(?:logs:[\w\-]+:[\d]{12}:log-group:[\.\-_/#A-Za-z0-9]{1,512}(?::\*)?\|s3:::[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9])$` | The Amazon Resource Name (ARN) of the CloudWatch Logs log group or S3 bucket where the logs should be delivered. |

### LogSettingsResponse

- Kind: structure
- The settings for conversation logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logType` | [LogType](shapes-1.md#logtype) | no |  | The type of logging that is enabled. |
| `destination` | [Destination](shapes-1.md#destination) | no |  | The destination where logs are delivered. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:[\w\-]+:kms:[\w\-]+:[\d]{12}:(?:key\/[\w\-]+\|alias\/[a-zA-Z0-9:\/_\-]{1,256})$` | The Amazon Resource Name (ARN) of the key used to encrypt audio logs in an S3 bucket. |
| `resourceArn` | string | no | length 1..2048; pattern `^arn:[\w\-]+:(?:logs:[\w\-]+:[\d]{12}:log-group:[\.\-_/#A-Za-z0-9]{1,512}(?::\*)?\|s3:::[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9])$` | The Amazon Resource Name (ARN) of the CloudWatch Logs log group or S3 bucket where the logs are delivered. |
| `resourcePrefix` | string | no | length 0..1024 | The resource prefix is the first part of the S3 object key within the S3 bucket that you specified to contain audio logs. For CloudWatch Logs it is the prefix of the log stream name within the log group that you specified. |

### LogType

- Kind: enum

| Value | Description |
|---|---|
| `AUDIO` |  |
| `TEXT` |  |

### MergeStrategy

- Kind: enum

| Value | Description |
|---|---|
| `OVERWRITE_LATEST` |  |
| `FAIL_ON_CONFLICT` |  |

### Message

- Kind: structure
- The message object that provides the message text and its type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentType` | [ContentType](shapes-1.md#contenttype) | yes |  | The content type of the message string. |
| `content` | string | yes | length 1..1000 | The text of the message. |
| `groupNumber` | integer | no | range 1..5 | Identifies the message group that the message belongs to. When a group is assigned to a message, Amazon Lex returns one message from each group in the response. |

### MigrationAlert

- Kind: structure
- Provides information about alerts and warnings that Amazon Lex sends during a migration. The alerts include information about how to resolve the issue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [MigrationAlertType](shapes-1.md#migrationalerttype) | no |  | The type of alert. There are two kinds of alerts:<br>- `ERROR` - There was an issue with the migration that can't be resolved. The migration stops.<br>- `WARN` - There was an issue with the migration that requires manual changes to the new Amazon Lex V2 bot. The migration continues. |
| `message` | string | no |  | A message that describes why the alert was issued. |
| `details` | list<string> | no |  | Additional details about the alert. |
| `referenceURLs` | list<string> | no |  | A link to the Amazon Lex documentation that describes how to resolve the alert. |

### MigrationAlertType

- Kind: enum

| Value | Description |
|---|---|
| `ERROR` |  |
| `WARN` |  |

### MigrationSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `V1_BOT_NAME` |  |
| `MIGRATION_DATE_TIME` |  |

### MigrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### MigrationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_NEW` |  |
| `UPDATE_EXISTING` |  |

### MigrationSummary

- Kind: structure
- Provides information about migrating a bot from Amazon Lex V1 to Amazon Lex V2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `migrationId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier that Amazon Lex assigned to the migration. |
| `v1BotName` | string | no | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the Amazon Lex V1 bot that is the source of the migration. |
| `v1BotVersion` | string | no | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the Amazon Lex V1 bot that is the source of the migration. |
| `v1BotLocale` | [Locale](shapes-1.md#locale) | no |  | The locale of the Amazon Lex V1 bot that is the source of the migration. |
| `v2BotId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the Amazon Lex V2 that is the destination of the migration. |
| `v2BotRole` | string | no | length 20..2048; pattern `^arn:[\w\-]+:iam::[\d]{12}:role/.+$` | The IAM role that Amazon Lex uses to run the Amazon Lex V2 bot. |
| `migrationStatus` | [MigrationStatus](shapes-1.md#migrationstatus) | no |  | The status of the operation. When the status is `COMPLETE` the bot is available in Amazon Lex V2. There may be alerts and warnings that need to be resolved to complete the migration. |
| `migrationStrategy` | [MigrationStrategy](shapes-1.md#migrationstrategy) | no |  | The strategy used to conduct the migration. |
| `migrationTimestamp` | timestamp | no |  | The date and time that the migration started. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource specified in the request was not found. Check the resource and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ObfuscationSetting

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `DEFAULT_OBFUSCATION` |  |

### OutputContext

- Kind: structure
- The specification of an output context that is set when an intent is fulfilled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the context. |
| `timeToLiveInSeconds` | integer | yes | range 5..86400 | The number of seconds that the context should be active after it is first sent in a `PostContent` or `PostText` response. You can set the value between 5 and 86,400 seconds (24 hours). |
| `turnsToLive` | integer | yes | range 1..20 | The number of conversation turns that the context should be active. A conversation turn is one `PostContent` or `PostText` request and the corresponding response from Amazon Lex. |

### PreconditionFailedException

- Kind: structure (error, client, HTTP 412)
- The checksum of the resource that you are trying to change does not match the checksum in the request. Check the resource's checksum and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ProcessBehavior

- Kind: enum

| Value | Description |
|---|---|
| `SAVE` |  |
| `BUILD` |  |

### Prompt

- Kind: structure
- Obtains information from the user. To define a prompt, provide one or more messages and specify the number of attempts to get information from the user. If you provide more than one message, Amazon Lex chooses one of the messages to use to prompt the user. For more information, see how-it-works.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<[Message](shapes-1.md#message)> | yes | length 1..15 | An array of objects, each of which provides a message string and its type. You can specify the message string in plain text or in Speech Synthesis Markup Language (SSML). |
| `maxAttempts` | integer | yes | range 1..5 | The number of times to prompt the user for information. |
| `responseCard` | string | no | length 1..50000 | A response card. Amazon Lex uses this prompt at runtime, in the `PostText` API response. It substitutes session attributes and slot values for placeholders in the response card. For more information, see ex-resp-card. |

### ReferenceType

- Kind: enum

| Value | Description |
|---|---|
| `Intent` |  |
| `Bot` |  |
| `BotAlias` |  |
| `BotChannel` |  |

### ResourceInUseException

- Kind: structure (error, client, HTTP 400)
- The resource that you are attempting to delete is referred to by another resource. Use this information to remove references to the resource that you are trying to delete.<br>The body of the exception contains a JSON object that describes the resource.<br>`{ "resourceType": BOT | BOTALIAS | BOTCHANNEL | INTENT,`<br>`"resourceReference": {`<br>`"name": string, "version": string } }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `referenceType` | [ReferenceType](shapes-1.md#referencetype) | no |  |  |
| `exampleReference` | [ResourceReference](shapes-1.md#resourcereference) | no |  |  |

### ResourceReference

- Kind: structure
- Describes the resource that refers to the resource that you are attempting to delete. This object is returned as part of the `ResourceInUseException` exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^[a-zA-Z_]+$` | The name of the resource that is using the resource that you are trying to delete. |
| `version` | string | no | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the resource that is using the resource that you are trying to delete. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `BOT` |  |
| `INTENT` |  |
| `SLOT_TYPE` |  |

### Slot

- Kind: structure
- Identifies the version of a specific slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^([A-Za-z](-\|_\|.)?)+$` | The name of the slot. |
| `description` | string | no | length 0..200 | A description of the slot. |
| `slotConstraint` | [SlotConstraint](shapes-1.md#slotconstraint) | yes |  | Specifies whether the slot is required or optional. |
| `slotType` | string | no | length 1..100; pattern `^((AMAZON\.)_?\|[A-Za-z]_?)+$` | The type of the slot, either a custom slot type that you defined or one of the built-in slot types. |
| `slotTypeVersion` | string | no | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the slot type. |
| `valueElicitationPrompt` | [Prompt](shapes-1.md#prompt) | no |  | The prompt that Amazon Lex uses to elicit the slot value from the user. |
| `priority` | integer | no | range 0..100 | Directs Amazon Lex the order in which to elicit this slot value from the user. For example, if the intent has two slots with priorities 1 and 2, AWS Amazon Lex first elicits a value for the slot with priority 1.<br>If multiple slots share the same priority, the order in which Amazon Lex elicits values is arbitrary. |
| `sampleUtterances` | list<string> | no | length 0..10 | If you know a specific pattern with which users might respond to an Amazon Lex request for a slot value, you can provide those utterances to improve accuracy. This is optional. In most cases, Amazon Lex is capable of understanding user utterances. |
| `responseCard` | string | no | length 1..50000 | A set of possible responses for the slot type used by text-based clients. A user chooses an option from the response card, instead of using text to reply. |
| `obfuscationSetting` | [ObfuscationSetting](shapes-1.md#obfuscationsetting) | no |  | Determines whether a slot is obfuscated in conversation logs and stored utterances. When you obfuscate a slot, the value is replaced by the slot name in curly braces ({}). For example, if the slot name is "full_name", obfuscated values are replaced with "{full_name}". For more information, see [Slot Obfuscation](https://docs.aws.amazon.com/lex/latest/dg/how-obfuscate.html). |
| `defaultValueSpec` | [SlotDefaultValueSpec](shapes-1.md#slotdefaultvaluespec) | no |  | A list of default values for the slot. Default values are used when Amazon Lex hasn't determined a value for a slot. You can specify default values from context variables, session attributes, and defined values. |

### SlotConstraint

- Kind: enum

| Value | Description |
|---|---|
| `Required` |  |
| `Optional` |  |

### SlotDefaultValue

- Kind: structure
- A default value for a slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultValue` | string | yes | length 1..202 | The default value for the slot. You can specify one of the following:<br>- `#context-name.slot-name` - The slot value "slot-name" in the context "context-name."<br>- `{attribute}` - The slot value of the session attribute "attribute."<br>- `'value'` - The discrete value "value." |

### SlotDefaultValueSpec

- Kind: structure
- Contains the default values for a slot. Default values are used when Amazon Lex hasn't determined a value for a slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultValueList` | list<[SlotDefaultValue](shapes-1.md#slotdefaultvalue)> | yes | length 0..10 | The default values for a slot. You can specify more than one default. For example, you can specify a default value to use from a matching context variable, a session attribute, or a fixed value.<br>The default value chosen is selected based on the order that you specify them in the list. For example, if you specify a context variable and a fixed value in that order, Amazon Lex uses the context variable if it is available, else it uses the fixed value. |

### SlotTypeConfiguration

- Kind: structure
- Provides configuration information for a slot type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `regexConfiguration` | [SlotTypeRegexConfiguration](shapes-1.md#slottyperegexconfiguration) | no |  | A regular expression used to validate the value of a slot. |

### SlotTypeMetadata

- Kind: structure
- Provides information about a slot type..

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the slot type. |
| `description` | string | no | length 0..200 | A description of the slot type. |
| `lastUpdatedDate` | timestamp | no |  | The date that the slot type was updated. When you create a resource, the creation date and last updated date are the same. |
| `createdDate` | timestamp | no |  | The date that the slot type was created. |
| `version` | string | no | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the slot type. |

### SlotTypeRegexConfiguration

- Kind: structure
- Provides a regular expression used to validate the value of a slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pattern` | string | yes | length 1..100 | A regular expression used to validate the value of a slot.<br>Use a standard regular expression. Amazon Lex supports the following characters in the regular expression:<br>- A-Z, a-z<br>- 0-9<br>- Unicode characters ("\ u\<Unicode>")<br>Represent Unicode characters with four digits, for example "\u0041" or "\u005A".<br>The following regular expression operators are not supported:<br>- Infinite repeaters: \*, +, or {x,} with no upper bound.<br>- Wild card (.) |

### SlotValueSelectionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `ORIGINAL_VALUE` |  |
| `TOP_RESOLUTION` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### Statement

- Kind: structure
- A collection of messages that convey information to the user. At runtime, Amazon Lex selects the message to convey.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<[Message](shapes-1.md#message)> | yes | length 1..15 | A collection of message objects. |
| `responseCard` | string | no | length 1..50000 | At runtime, if the client is using the [PostText](http://docs.aws.amazon.com/lex/latest/dg/API_runtime_PostText.html) API, Amazon Lex includes the response card in the response. It substitutes all of the session attributes and slot values for placeholders in the response card. |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `BUILDING` |  |
| `READY` |  |
| `READY_BASIC_TESTING` |  |
| `FAILED` |  |
| `NOT_BUILT` |  |

### StatusType

- Kind: enum

| Value | Description |
|---|---|
| `Detected` |  |
| `Missed` |  |

### Tag

- Kind: structure
- A list of key/value pairs that identify a bot, bot alias, or bot channel. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key for the tag. Keys are not case-sensitive and must be unique. |
| `value` | string | yes | length 0..256 | The value associated with a key. The value may be an empty string but it can't be null. |

### UtteranceData

- Kind: structure
- Provides information about a single utterance that was made to your bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `utteranceString` | string | no | length 1..2000 | The text that was entered by the user or the text representation of an audio clip. |
| `count` | integer | no |  | The number of times that the utterance was processed. |
| `distinctUsers` | integer | no |  | The total number of individuals that used the utterance. |
| `firstUtteredDate` | timestamp | no |  | The date that the utterance was first recorded. |
| `lastUtteredDate` | timestamp | no |  | The date that the utterance was last recorded. |

### UtteranceList

- Kind: structure
- Provides a list of utterances that have been made to a specific version of your bot. The list contains a maximum of 100 utterances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botVersion` | string | no | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the bot that processed the list. |
| `utterances` | list<[UtteranceData](shapes-1.md#utterancedata)> | no |  | One or more UtteranceData objects that contain information about the utterances that have been made to a bot. The maximum number of object is 100. |

## Notes

- End of support: every operation of this model is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08"). The Amazon Connect Customer Administrator Guide page "Add an Amazon Lex bot to Connect Customer" (https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html, retrieved 2026-12-17) states "On September 15, 2025, AWS will discontinue support for Amazon Lex V1. After September 15, 2025, you will no longer be able to access the Amazon Lex V1 console or Amazon Lex V1 resources." Amazon Lex V2 is the separate models `lex-models-v2` (Amazon Lex Model Building V2) and `lex-runtime-v2` (Amazon Lex Runtime V2).
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-model-building-service/service/2017-04-19/lex-model-building-service-2017-04-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

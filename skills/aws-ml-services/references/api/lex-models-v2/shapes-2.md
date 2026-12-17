---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json
---

# Amazon Lex Model Building V2 data types (lex-models-v2) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lex-models-v2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json#L12245-L12255 (shape `ExportFilterName`, lines 12245-12255 of the model file, verbatim):

```json
    "com.amazonaws.lexmodelsv2#ExportFilterName": {
      "type": "enum",
      "members": {
        "ExportResourceType": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ExportResourceType"
          }
        }
      }
    },
```

## Options / Props

### AgentTurnResult

- Kind: structure
- The information about the agent turn in a test set execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expectedAgentPrompt` | string | yes | length 1..1024 | The expected agent prompt for the agent turn in a test set execution. |
| `actualAgentPrompt` | string | no | length 1..1024 | The actual agent prompt for the agent turn in a test set execution. |
| `errorDetails` | [ExecutionErrorDetails](shapes-2.md#executionerrordetails) | no |  |  |
| `actualElicitedSlot` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_.-]?)+$` | The actual elicited slot for the agent turn in a test set execution. |
| `actualIntent` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The actual intent for the agent turn in a test set execution. |

### AudioLogDestination

- Kind: structure
- The location of audio log files collected when conversation logging is enabled for a bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Bucket` | [S3BucketLogDestination](shapes-2.md#s3bucketlogdestination) | yes |  | The Amazon S3 bucket where the audio log files are stored. The IAM role specified in the `roleArn` parameter of the [CreateBot](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateBot.html) operation must have permission to write to this bucket. |

### AudioLogSetting

- Kind: structure
- Settings for logging audio of conversations between Amazon Lex and a user. You specify whether to log audio and the Amazon S3 bucket where the audio file is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Determines whether audio logging in enabled for the bot. |
| `destination` | [AudioLogDestination](shapes-2.md#audiologdestination) | yes |  |  |
| `selectiveLoggingEnabled` | boolean | no |  | The option to enable selective conversation log capture for audio. |

### BotAliasLocaleSettings

- Kind: structure
- Specifies settings that are unique to a locale. For example, you can use different Lambda function depending on the bot's locale.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Determines whether the locale is enabled for the bot. If the value is `false`, the locale isn't available for use. |
| `codeHookSpecification` | [CodeHookSpecification](shapes-2.md#codehookspecification) | no |  | Specifies the Lambda function that should be used in the locale. |

### BotAnalyzerRecommendation

- Kind: structure
- Contains a recommendation for bot optimization identified by the Bot Analyzer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issueLocation` | [IssueLocation](shapes-2.md#issuelocation) | yes |  | The location information for the identified issue within the bot configuration. |
| `priority` | [Priority](shapes-2.md#priority) | yes |  | The priority level of the recommendation.<br>Valid Values: `High \| Medium \| Low` |
| `issueDescription` | string | yes | length 0..2000 | A detailed description of the identified configuration issue. |
| `proposedFix` | string | yes | length 0..2000 | The recommended solution to address the identified issue. |

### BotImportSpecification

- Kind: structure
- Provides the bot parameters required for importing a bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name that Amazon Lex should use for the bot. |
| `roleArn` | string | yes | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The Amazon Resource Name (ARN) of the IAM role used to build and run the bot. |
| `dataPrivacy` | [DataPrivacy](shapes-1.md#dataprivacy) | yes |  |  |
| `errorLogSettings` | [ErrorLogSettings](shapes-2.md#errorlogsettings) | no |  | Allows you to configure destinations where error logs will be published during the bot import process. |
| `idleSessionTTLInSeconds` | integer | no | range 60..86400 | The time, in seconds, that Amazon Lex should keep information about a user's conversation with the bot.<br>A user interaction remains active for the amount of time specified. If no conversation occurs during this time, the session expires and Amazon Lex deletes any data provided before the timeout.<br>You can specify between 60 (1 minute) and 86,400 (24 hours) seconds. |
| `botTags` | map<string, string> | no | length 0..200 | A list of tags to add to the bot. You can only add tags when you import a bot. You can't use the `UpdateBot` operation to update tags. To update tags, use the `TagResource` operation. |
| `testBotAliasTags` | map<string, string> | no | length 0..200 | A list of tags to add to the test alias for a bot. You can only add tags when you import a bot. You can't use the `UpdateAlias` operation to update tags. To update tags on the test alias, use the `TagResource` operation. |

### BotRecommendationResultStatistics

- Kind: structure
- A statistical summary of the bot recommendation results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intents` | [IntentStatistics](shapes-2.md#intentstatistics) | no |  | Statistical information about about the intents associated with the bot recommendation results. |
| `slotTypes` | [SlotTypeStatistics](shapes-2.md#slottypestatistics) | no |  | Statistical information about the slot types associated with the bot recommendation results. |

### BotRecommendationResults

- Kind: structure
- The object representing the URL of the bot definition, the URL of the associated transcript, and a statistical summary of the bot recommendation results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botLocaleExportUrl` | string | no | length 1..1024 | The presigned URL link of the recommended bot definition. |
| `associatedTranscriptsUrl` | string | no | length 1..1024 | The presigned url link of the associated transcript. |
| `statistics` | [BotRecommendationResultStatistics](shapes-2.md#botrecommendationresultstatistics) | no |  | The statistical summary of the bot recommendation results. |

### BuildtimeSettings

- Kind: structure
- Contains specifications about the Amazon Lex build time generative AI capabilities from Amazon Bedrock that you can turn on for your bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `descriptiveBotBuilder` | [DescriptiveBotBuilderSpecification](shapes-2.md#descriptivebotbuilderspecification) | no |  | An object containing specifications for the descriptive bot building feature. |
| `sampleUtteranceGeneration` | [SampleUtteranceGenerationSpecification](shapes-2.md#sampleutterancegenerationspecification) | no |  | Contains specifications for the sample utterance generation feature. |

### CodeHookSpecification

- Kind: structure
- Contains information about code hooks that Amazon Lex calls during a conversation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaCodeHook` | [LambdaCodeHook](shapes-2.md#lambdacodehook) | yes |  |  |

### ConditionalBranch

- Kind: structure
- A set of actions that Amazon Lex should run if the condition is matched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the branch. |
| `condition` | [Condition](shapes-1.md#condition) | yes |  | Contains the expression to evaluate. If the condition is true, the branch's actions are taken. |
| `nextStep` | [DialogState](shapes-2.md#dialogstate) | yes |  | The next step in the conversation. |
| `response` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |

### ConditionalSpecification

- Kind: structure
- Provides a list of conditional branches. Branches are evaluated in the order that they are entered in the list. The first branch with a condition that evaluates to true is executed. The last branch in the list is the default branch. The default branch should not have any condition expression. The default branch is executed if no other branch has a matching condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `active` | boolean | yes |  | Determines whether a conditional branch is active. When `active` is false, the conditions are not evaluated. |
| `conditionalBranches` | list<[ConditionalBranch](shapes-2.md#conditionalbranch)> | yes | length 1..4 | A list of conditional branches. A conditional branch is made up of a condition, a response and a next step. The response and next step are executed when the condition is true. |
| `defaultBranch` | [DefaultConditionalBranch](shapes-2.md#defaultconditionalbranch) | yes |  | The conditional branch that should be followed when the conditions for other branches are not satisfied. A conditional branch is made up of a condition, a response and a next step. |

### DataSourceConfiguration

- Kind: structure
- Contains details about the configuration of the knowledge store used for the `AMAZON.QnAIntent`. You must have already created the knowledge store and indexed the documents within it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `opensearchConfiguration` | [OpensearchConfiguration](shapes-2.md#opensearchconfiguration) | no |  | Contains details about the configuration of the Amazon OpenSearch Service database used for the `AMAZON.QnAIntent`. To create a domain, follow the steps at [Creating and managing Amazon OpenSearch Service domains](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/createupdatedomains.html). |
| `kendraConfiguration` | [QnAKendraConfiguration](shapes-2.md#qnakendraconfiguration) | no |  | Contains details about the configuration of the Amazon Kendra index used for the `AMAZON.QnAIntent`. To create a Amazon Kendra index, follow the steps at [Creating an index](https://docs.aws.amazon.com/kendra/latest/dg/create-index.html). |
| `bedrockKnowledgeStoreConfiguration` | [BedrockKnowledgeStoreConfiguration](shapes-1.md#bedrockknowledgestoreconfiguration) | no |  | Contains details about the configuration of the Amazon Bedrock knowledge base used for the `AMAZON.QnAIntent`. To set up a knowledge base, follow the steps at [Building a knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html). |

### DefaultConditionalBranch

- Kind: structure
- A set of actions that Amazon Lex should run if none of the other conditions are met.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | The next step in the conversation. |
| `response` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |

### DescriptiveBotBuilderSpecification

- Kind: structure
- Contains specifications for the descriptive bot building feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Specifies whether the descriptive bot building feature is activated or not. |
| `bedrockModelSpecification` | [BedrockModelSpecification](shapes-1.md#bedrockmodelspecification) | no |  | An object containing information about the Amazon Bedrock model used to interpret the prompt used in descriptive bot building. |

### DialogAction

- Kind: structure
- Defines the action that the bot executes at runtime when the conversation reaches this step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [DialogActionType](shapes-2.md#dialogactiontype) | yes |  | The action that the bot should execute. |
| `slotToElicit` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | If the dialog action is `ElicitSlot`, defines the slot to elicit from the user. |
| `suppressNextMessage` | boolean | no |  | When true the next message for the intent is not used. |

### DialogActionType

- Kind: enum

| Value | Description |
|---|---|
| `ElicitIntent` |  |
| `StartIntent` |  |
| `ElicitSlot` |  |
| `EvaluateConditional` |  |
| `InvokeDialogCodeHook` |  |
| `ConfirmIntent` |  |
| `FulfillIntent` |  |
| `CloseIntent` |  |
| `EndConversation` |  |

### DialogCodeHookInvocationSetting

- Kind: structure
- Settings that specify the dialog code hook that is called by Amazon Lex at a step of the conversation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enableCodeHookInvocation` | boolean | yes |  | Indicates whether a Lambda function should be invoked for the dialog. |
| `active` | boolean | yes |  | Determines whether a dialog code hook is used when the intent is activated. |
| `invocationLabel` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | A label that indicates the dialog step from which the dialog code hook is happening. |
| `postCodeHookSpecification` | [PostDialogCodeHookInvocationSpecification](shapes-2.md#postdialogcodehookinvocationspecification) | yes |  | Contains the responses and actions that Amazon Lex takes after the Lambda function is complete. |

### DialogCodeHookSettings

- Kind: structure
- Settings that determine the Lambda function that Amazon Lex uses for processing user responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Enables the dialog code hook so that it processes user requests. |

### DialogState

- Kind: structure
- The current state of the conversation with the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dialogAction` | [DialogAction](shapes-2.md#dialogaction) | no |  |  |
| `intent` | [IntentOverride](shapes-2.md#intentoverride) | no |  |  |
| `sessionAttributes` | map<string, string> | no |  | Map of key/value pairs representing session-specific context information. It contains application information passed between Amazon Lex and a client application. |

### Effect

- Kind: enum

| Value | Description |
|---|---|
| `Allow` |  |
| `Deny` |  |

### ElicitationCodeHookInvocationSetting

- Kind: structure
- Settings that specify the dialog code hook that is called by Amazon Lex between eliciting slot values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enableCodeHookInvocation` | boolean | yes |  | Indicates whether a Lambda function should be invoked for the dialog. |
| `invocationLabel` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | A label that indicates the dialog step from which the dialog code hook is happening. |

### EncryptionSetting

- Kind: structure
- The object representing the passwords that were used to encrypt the data related to the bot recommendation, as well as the KMS key ARN used to encrypt the associated metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:[\w\-]+:kms:[\w\-]+:[\d]{12}:(?:key\/[\w\-]+\|alias\/[a-zA-Z0-9:\/_\-]{1,256})$` | The KMS key ARN used to encrypt the metadata associated with the bot recommendation. |
| `botLocaleExportPassword` | string | no | length 0..1024; sensitive | The password used to encrypt the recommended bot recommendation file. |
| `associatedTranscriptsPassword` | string | no | length 0..1024; sensitive | The password used to encrypt the associated transcript file. |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `DUPLICATE_INPUT` |  |
| `RESOURCE_DOES_NOT_EXIST` |  |
| `RESOURCE_ALREADY_EXISTS` |  |
| `INTERNAL_SERVER_FAILURE` |  |

### ErrorLogSettings

- Kind: structure
- Settings parameters for the error logs, whether it is enabled or disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes |  | Settings parameters for the error logs, when it is enabled. |

### ExactResponseFields

- Kind: structure
- Contains the names of the fields used for an exact response to the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `questionField` | string | yes |  | The name of the field that contains the query made to the OpenSearch Service database. |
| `answerField` | string | yes |  | The name of the field that contains the answer to the query made to the OpenSearch Service database. |

### ExecutionErrorDetails

- Kind: structure
- Details about an error in an execution of a test set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes | length 1.. | The error code for the error. |
| `errorMessage` | string | yes | length 1.. | The message describing the error. |

### ExportFilter

- Kind: structure
- Filters the response form the [ListExports](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListExports.html) operation

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [ExportFilterName](shapes-2.md#exportfiltername) | yes |  | The name of the field to use for filtering. |
| `values` | list<string> | yes | length 1..1 | The values to use to filter the response. The values must be `Bot`, `BotLocale`, or `CustomVocabulary`. |
| `operator` | [ExportFilterOperator](shapes-2.md#exportfilteroperator) | yes |  | The operator to use for the filter. Specify EQ when the `ListExports` operation should return only resource types that equal the specified value. Specify CO when the `ListExports` operation should return resource types that contain the specified value. |

### ExportFilterName

- Kind: enum

| Value | Description |
|---|---|
| `ExportResourceType` |  |

### ExportFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `CO` |  |
| `EQ` |  |

### ExportSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `LastUpdatedDateTime` |  |

### ExportStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Deleting` |  |

### ExternalSourceSetting

- Kind: structure
- Provides information about the external source of the slot type's definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `grammarSlotTypeSetting` | [GrammarSlotTypeSetting](shapes-2.md#grammarslottypesetting) | no |  | Settings required for a slot type based on a grammar that you provide. |

### FailedCustomVocabularyItem

- Kind: structure
- The unique failed custom vocabulary item from the custom vocabulary list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemId` | string | no | length 1..32 | The unique item identifer for the failed custom vocabulary item from the custom vocabulary list. |
| `errorMessage` | string | no |  | The error message for the failed custom vocabulary item from the custom vocabulary list. |
| `errorCode` | [ErrorCode](shapes-2.md#errorcode) | no |  | The unique error code for the failed custom vocabulary item from the custom vocabulary list. |

### FulfillmentCodeHookSettings

- Kind: structure
- Determines if a Lambda function should be invoked for a specific intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Indicates whether a Lambda function should be invoked to fulfill a specific intent. |
| `postFulfillmentStatusSpecification` | [PostFulfillmentStatusSpecification](shapes-2.md#postfulfillmentstatusspecification) | no |  | Provides settings for messages sent to the user for after the Lambda fulfillment function completes. Post-fulfillment messages can be sent for both streaming and non-streaming conversations. |
| `fulfillmentUpdatesSpecification` | [FulfillmentUpdatesSpecification](shapes-2.md#fulfillmentupdatesspecification) | no |  | Provides settings for update messages sent to the user for long-running Lambda fulfillment functions. Fulfillment updates can be used only with streaming conversations. |
| `active` | boolean | no |  | Determines whether the fulfillment code hook is used. When `active` is false, the code hook doesn't run. |

### FulfillmentStartResponseSpecification

- Kind: structure
- Provides settings for a message that is sent to the user when a fulfillment Lambda function starts running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `delayInSeconds` | integer | yes | range 1..900 | The delay between when the Lambda fulfillment function starts running and the start message is played. If the Lambda function returns before the delay is over, the start message isn't played. |
| `messageGroups` | list<[MessageGroup](shapes-2.md#messagegroup)> | yes | length 1..5 | 1 - 5 message groups that contain start messages. Amazon Lex chooses one of the messages to play to the user. |
| `allowInterrupt` | boolean | no |  | Determines whether the user can interrupt the start message while it is playing. |

### FulfillmentUpdateResponseSpecification

- Kind: structure
- Provides settings for a message that is sent periodically to the user while a fulfillment Lambda function is running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `frequencyInSeconds` | integer | yes | range 1..900 | The frequency that a message is sent to the user. When the period ends, Amazon Lex chooses a message from the message groups and plays it to the user. If the fulfillment Lambda returns before the first period ends, an update message is not played to the user. |
| `messageGroups` | list<[MessageGroup](shapes-2.md#messagegroup)> | yes | length 1..5 | 1 - 5 message groups that contain update messages. Amazon Lex chooses one of the messages to play to the user. |
| `allowInterrupt` | boolean | no |  | Determines whether the user can interrupt an update message while it is playing. |

### FulfillmentUpdatesSpecification

- Kind: structure
- Provides information for updating the user on the progress of fulfilling an intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `active` | boolean | yes |  | Determines whether fulfillment updates are sent to the user. When this field is true, updates are sent.<br>If the `active` field is set to true, the `startResponse`, `updateResponse`, and `timeoutInSeconds` fields are required. |
| `startResponse` | [FulfillmentStartResponseSpecification](shapes-2.md#fulfillmentstartresponsespecification) | no |  | Provides configuration information for the message sent to users when the fulfillment Lambda functions starts running. |
| `updateResponse` | [FulfillmentUpdateResponseSpecification](shapes-2.md#fulfillmentupdateresponsespecification) | no |  | Provides configuration information for messages sent periodically to the user while the fulfillment Lambda function is running. |
| `timeoutInSeconds` | integer | no | range 1..900 | The length of time that the fulfillment Lambda function should run before it times out. |

### GenerationSortByAttribute

- Kind: enum

| Value | Description |
|---|---|
| `creationStartTime` |  |
| `lastUpdatedTime` |  |

### GenerationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Failed` |  |
| `Complete` |  |
| `InProgress` |  |

### GenerationSummary

- Kind: structure
- Contains information about a generation request made for the bot locale.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `generationId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the generation request. |
| `generationStatus` | [GenerationStatus](shapes-2.md#generationstatus) | no |  | The status of the generation request. |
| `creationDateTime` | timestamp | no |  | The date and time at which the generation request was made. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time at which the generation request was last updated. |

### GenerativeAISettings

- Kind: structure
- Contains specifications about the generative AI capabilities from Amazon Bedrock that you can turn on for your bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runtimeSettings` | [RuntimeSettings](shapes-2.md#runtimesettings) | no |  |  |
| `buildtimeSettings` | [BuildtimeSettings](shapes-2.md#buildtimesettings) | no |  |  |

### GrammarSlotTypeSetting

- Kind: structure
- Settings requried for a slot type based on a grammar that you provide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [GrammarSlotTypeSource](shapes-2.md#grammarslottypesource) | no |  | The source of the grammar used to create the slot type. |

### GrammarSlotTypeSource

- Kind: structure
- Describes the Amazon S3 bucket name and location for the grammar that is the source for the slot type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3BucketName` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the Amazon S3 bucket that contains the grammar source. |
| `s3ObjectKey` | string | yes | length 1..1024; pattern `^[\.\-\!\*\_\'\(\)a-zA-Z0-9][\.\-\!\*\_\'\(\)\/a-zA-Z0-9]*$` | The path to the grammar in the Amazon S3 bucket. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:[\w\-]+:kms:[\w\-]+:[\d]{12}:(?:key\/[\w\-]+\|alias\/[a-zA-Z0-9:\/_\-]{1,256})$` | The KMS key required to decrypt the contents of the grammar, if any. |

### ImageResponseCard

- Kind: structure
- A card that is shown to the user by a messaging platform. You define the contents of the card, the card is displayed by the platform.<br>When you use a response card, the response from the user is constrained to the text associated with a button on the card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length 1..250 | The title to display on the response card. The format of the title is determined by the platform displaying the response card. |
| `subtitle` | string | no | length 1..250 | The subtitle to display on the response card. The format of the subtitle is determined by the platform displaying the response card. |
| `imageUrl` | string | no | length 1..250 | The URL of an image to display on the response card. The image URL must be publicly available so that the platform displaying the response card has access to the image. |
| `buttons` | list<[Button](shapes-1.md#button)> | no | length 0..5 | A list of buttons that should be displayed on the response card. The arrangement of the buttons is determined by the platform that displays the button. |

### ImportExportFileFormat

- Kind: enum

| Value | Description |
|---|---|
| `LexJson` |  |
| `TSV` |  |
| `CSV` |  |

### ImportFilter

- Kind: structure
- Filters the response from the [ListImports](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListImports.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [ImportFilterName](shapes-2.md#importfiltername) | yes |  | The name of the field to use for filtering. |
| `values` | list<string> | yes | length 1..1 | The values to use to filter the response. The values must be `Bot`, `BotLocale`, or `CustomVocabulary`. |
| `operator` | [ImportFilterOperator](shapes-2.md#importfilteroperator) | yes |  | The operator to use for the filter. Specify EQ when the `ListImports` operation should return only resource types that equal the specified value. Specify CO when the `ListImports` operation should return resource types that contain the specified value. |

### ImportFilterName

- Kind: enum

| Value | Description |
|---|---|
| `ImportResourceType` |  |

### ImportFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `CO` |  |
| `EQ` |  |

### ImportResourceType

- Kind: enum

| Value | Description |
|---|---|
| `Bot` |  |
| `BotLocale` |  |
| `CustomVocabulary` |  |
| `TestSet` |  |

### ImportSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `LastUpdatedDateTime` |  |

### ImportStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Deleting` |  |

### ImportSummary

- Kind: structure
- Provides summary information about an import in an import list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `importId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier that Amazon Lex assigned to the import. |
| `importedResourceId` | string | no | length 5..10; pattern `^([0-9a-zA-Z_])+$` | The unique identifier that Amazon Lex assigned to the imported resource. |
| `importedResourceName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name that you gave the imported resource. |
| `importStatus` | [ImportStatus](shapes-2.md#importstatus) | no |  | The status of the resource. When the status is `Completed` the resource is ready to build. |
| `mergeStrategy` | [MergeStrategy](shapes-2.md#mergestrategy) | no |  | The strategy used to merge existing bot or bot locale definitions with the imported definition. |
| `creationDateTime` | timestamp | no |  | The date and time that the import was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time that the import was last updated. |
| `importedResourceType` | [ImportResourceType](shapes-2.md#importresourcetype) | no |  | The type of resource that was imported. |

### InitialResponseSetting

- Kind: structure
- Configuration setting for a response sent to the user before Amazon Lex starts eliciting slots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `initialResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |
| `nextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | The next step in the conversation. |
| `conditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  |  |
| `codeHook` | [DialogCodeHookInvocationSetting](shapes-2.md#dialogcodehookinvocationsetting) | no |  |  |

### InputContext

- Kind: structure
- A context that must be active for an intent to be selected by Amazon Lex.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the context. |

### InputSessionStateSpecification

- Kind: structure
- Specifications for the current state of the dialog between the user and the bot in the test set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionAttributes` | map<string, string> | no |  | Session attributes for the session state. |
| `activeContexts` | list<[ActiveContext](shapes-1.md#activecontext)> | no | length 0..20 | Active contexts for the session state. |
| `runtimeHints` | [RuntimeHints](shapes-2.md#runtimehints) | no |  | Runtime hints for the session state. |

### IntentClosingSetting

- Kind: structure
- Provides a statement the Amazon Lex conveys to the user when the intent is successfully fulfilled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `closingResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  | The response that Amazon Lex sends to the user when the intent is complete. |
| `active` | boolean | no |  | Specifies whether an intent's closing response is used. When this field is false, the closing response isn't sent to the user. If the `active` field isn't specified, the default is true. |
| `nextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | Specifies the next step that the bot executes after playing the intent's closing response. |
| `conditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  | A list of conditional branches associated with the intent's closing response. These branches are executed when the `nextStep` attribute is set to `EvalutateConditional`. |

### IntentDisambiguationSettings

- Kind: structure
- Configures the Intent Disambiguation feature that helps resolve ambiguous user inputs when multiple intents could match. When enabled, the system presents clarifying questions to users, helping them specify their exact intent for improved conversation accuracy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Determines whether the Intent Disambiguation feature is enabled. When set to `true`, Amazon Lex will present disambiguation options to users when multiple intents could match their input, with the default being `false`. |
| `maxDisambiguationIntents` | integer | no | range 2..5 | Specifies the maximum number of intent options (2-5) to present to users when disambiguation is needed. This setting determines how many intent options will be shown to users when the system detects ambiguous input. The default value is 3. |
| `customDisambiguationMessage` | string | no | length 1..1000 | Provides a custom message that will be displayed before presenting the disambiguation options to users. This message helps set the context for users and can be customized to match your bot's tone and brand. If not specified, a default message will be used. |

### IntentFilter

- Kind: structure
- Filters the response from the `ListIntents` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [IntentFilterName](shapes-2.md#intentfiltername) | yes |  | The name of the field to use for the filter. |
| `values` | list<string> | yes | length 1..1 | The value to use for the filter. |
| `operator` | [IntentFilterOperator](shapes-2.md#intentfilteroperator) | yes |  | The operator to use for the filter. Specify `EQ` when the `ListIntents` operation should return only aliases that equal the specified value. Specify `CO` when the `ListIntents` operation should return aliases that contain the specified value. |

### IntentFilterName

- Kind: enum

| Value | Description |
|---|---|
| `IntentName` |  |

### IntentFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `CO` |  |
| `EQ` |  |

### IntentOverride

- Kind: structure
- Override settings to configure the intent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the intent. Only required when you're switching intents. |
| `slots` | map<string, [SlotValueOverride](shapes-2.md#slotvalueoverride)> | no |  | A map of all of the slot value overrides for the intent. The name of the slot maps to the value of the slot. Slots that are not included in the map aren't overridden. |

### IntentSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `IntentName` |  |
| `LastUpdatedDateTime` |  |

### IntentState

- Kind: enum

| Value | Description |
|---|---|
| `Failed` |  |
| `Fulfilled` |  |
| `InProgress` |  |
| `ReadyForFulfillment` |  |
| `Waiting` |  |
| `FulfillmentInProgress` |  |

### IntentStatistics

- Kind: structure
- The object that contains the statistical summary of recommended intents associated with the bot recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `discoveredIntentCount` | integer | no |  | The number of recommended intents associated with the bot recommendation. |

### IntentSummary

- Kind: structure
- Summary information about an intent returned by the `ListIntents` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier assigned to the intent. Use this ID to get detailed information about the intent with the `DescribeIntent` operation. |
| `intentName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the intent. |
| `intentDisplayName` | string | no | length 1..100 | The display name of the intent. |
| `description` | string | no | length 0..2000 | The description of the intent. |
| `parentIntentSignature` | string | no |  | If this intent is derived from a built-in intent, the name of the parent intent. |
| `inputContexts` | list<[InputContext](shapes-2.md#inputcontext)> | no | length 0..5 | The input contexts that must be active for this intent to be considered for recognition. |
| `outputContexts` | list<[OutputContext](shapes-2.md#outputcontext)> | no | length 0..10 | The output contexts that are activated when this intent is fulfilled. |
| `lastUpdatedDateTime` | timestamp | no |  | The timestamp of the date and time that the intent was last updated. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The service encountered an unexpected condition. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvokedIntentSample

- Kind: structure
- An object containing the name of an intent that was invoked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of an intent that was invoked. |

### IssueLocation

- Kind: structure
- Specifies the location of an identified issue within the bot configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botLocale` | string | no |  | The locale identifier where the issue was found. |
| `intentId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The intent identifier where the issue was found, if applicable. |
| `slotId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The slot identifier where the issue was found, if applicable. |

### KendraConfiguration

- Kind: structure
- Provides configuration information for the `AMAZON.KendraSearchIntent` intent. When you use this intent, Amazon Lex searches the specified Amazon Kendra index and returns documents from the index that match the user's utterance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kendraIndex` | string | yes | length 32..2048; pattern `^arn:aws:kendra:[a-z]+-[a-z]+-[0-9]:[0-9]{12}:index\/[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The Amazon Resource Name (ARN) of the Amazon Kendra index that you want the `AMAZON.KendraSearchIntent` intent to search. The index must be in the same account and Region as the Amazon Lex bot. |
| `queryFilterStringEnabled` | boolean | no | model default `false` | Determines whether the `AMAZON.KendraSearchIntent` intent uses a custom query string to query the Amazon Kendra index. |
| `queryFilterString` | string | no | length 1..5000 | A query filter that Amazon Lex sends to Amazon Kendra to filter the response from a query. The filter is in the format defined by Amazon Kendra. For more information, see [Filtering queries](https://docs.aws.amazon.com/kendra/latest/dg/filtering.html). |

### LambdaCodeHook

- Kind: structure
- Specifies a Lambda function that verifies requests to a bot or fulfills the user's request to a bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaARN` | string | yes | length 20..2048; pattern `^arn:aws:lambda:[a-z]+-[a-z]+-[0-9]:[0-9]{12}:function:[a-zA-Z0-9-_]+(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})?(:[a-zA-Z0-9-_]+)?$` | The Amazon Resource Name (ARN) of the Lambda function. |
| `codeHookInterfaceVersion` | string | yes | length 1..5 | The version of the request-response that you want Amazon Lex to use to invoke your Lambda function. |

### LexTranscriptFilter

- Kind: structure
- The object that contains transcript filter details that are associated with a bot recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dateRangeFilter` | [DateRangeFilter](shapes-1.md#daterangefilter) | no |  | The object that contains a date range filter that will be applied to the transcript. Specify this object if you want Amazon Lex to only read the files that are within the date range. |

### MergeStrategy

- Kind: enum

| Value | Description |
|---|---|
| `Overwrite` |  |
| `FailOnConflict` |  |
| `Append` |  |

### Message

- Kind: structure
- The object that provides message text and its type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `plainTextMessage` | [PlainTextMessage](shapes-2.md#plaintextmessage) | no |  | A message in plain text format. |
| `customPayload` | [CustomPayload](shapes-1.md#custompayload) | no |  | A message in a custom format defined by the client application. |
| `ssmlMessage` | [SSMLMessage](shapes-2.md#ssmlmessage) | no |  | A message in Speech Synthesis Markup Language (SSML). |
| `imageResponseCard` | [ImageResponseCard](shapes-2.md#imageresponsecard) | no |  | A message that defines a response card that the client application can show to the user. |

### MessageGroup

- Kind: structure
- Provides one or more messages that Amazon Lex should send to the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | [Message](shapes-2.md#message) | yes |  | The primary message that Amazon Lex should send to the user. |
| `variations` | list<[Message](shapes-2.md#message)> | no | length 0..2 | Message variations to send to the user. When variations are defined, Amazon Lex chooses the primary message or one of the variations to send to the user. |

### MessageSelectionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `Random` |  |
| `Ordered` |  |

### MultipleValuesSetting

- Kind: structure
- Indicates whether a slot can return multiple values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowMultipleValues` | boolean | no | model default `false` | Indicates whether a slot can return multiple values. When `true`, the slot may return more than one value in a response. When `false`, the slot returns only a single value.<br>Multi-value slots are only available in the en-US locale. If you set this value to `true` in any other locale, Amazon Lex throws a `ValidationException`.<br>If the `allowMutlipleValues` is not set, the default value is `false`. |

### NewCustomVocabularyItem

- Kind: structure
- The new custom vocabulary item from the custom vocabulary list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `phrase` | string | yes | length 1..100 | The unique phrase for the new custom vocabulary item from the custom vocabulary list. |
| `weight` | integer | no | range 0..3 | The weight assigned to the new custom vocabulary item from the custom vocabulary list. |
| `displayAs` | string | no | length 1..100 | The display as value assigned to the new custom vocabulary item from the custom vocabulary list. |

### NluImprovementSpecification

- Kind: structure
- Configures the Assisted Natural Language Understanding (NLU) feature for your bot. This specification determines whether enhanced intent recognition and utterance understanding capabilities are active.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Determines whether the Assisted NLU feature is enabled for the bot. When set to `true`, Amazon Lex uses advanced models to improve intent recognition and slot resolution, with the default being `false`. |
| `assistedNluMode` | [AssistedNluMode](shapes-1.md#assistednlumode) | no |  | Specifies the mode for Assisted NLU operation. Use `Primary` to make Assisted NLU the primary intent recognition method, `Fallback` to use it only when standard NLU confidence is low, or `DialogManager` to use a large language model to manage the conversation, including intent recognition, slot elicitation, and confirmation. |
| `intentDisambiguationSettings` | [IntentDisambiguationSettings](shapes-2.md#intentdisambiguationsettings) | no |  | An object containing specifications for the Intent Disambiguation feature within the Assisted NLU settings. These settings determine how the bot handles ambiguous user inputs that could match multiple intents. |

### ObfuscationSetting

- Kind: structure
- Determines whether Amazon Lex obscures slot values in conversation logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `obfuscationSettingType` | [ObfuscationSettingType](shapes-2.md#obfuscationsettingtype) | yes |  | Value that determines whether Amazon Lex obscures slot values in conversation logs. The default is to obscure the values. |

### ObfuscationSettingType

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `DefaultObfuscation` |  |

### OpensearchConfiguration

- Kind: structure
- Contains details about the configuration of the Amazon OpenSearch Service database used for the `AMAZON.QnAIntent`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainEndpoint` | string | yes | pattern `^(http\|https):\/\/+[^\s]+[\w]$` | The endpoint of the Amazon OpenSearch Service domain. |
| `indexName` | string | yes | length 1..255; pattern `^(?![_-])[a-z0-9][a-z0-9_\-]{0,254}$` | The name of the Amazon OpenSearch Service index. |
| `exactResponse` | boolean | no | model default `false` | Specifies whether to return an exact response or to return an answer generated by the model using the fields you specify from the database. |
| `exactResponseFields` | [ExactResponseFields](shapes-2.md#exactresponsefields) | no |  | Contains the names of the fields used for an exact response to the user. |
| `includeFields` | list<string> | no | length 1..5 | Contains a list of fields from the Amazon OpenSearch Service that the model can use to generate the answer to the query. |

### OutputContext

- Kind: structure
- Describes a session context that is activated when an intent is fulfilled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the output context. |
| `timeToLiveInSeconds` | integer | yes | range 5..86400 | The amount of time, in seconds, that the output context should remain active. The time is figured from the first time the context is sent to the user. |
| `turnsToLive` | integer | yes | range 1..20 | The number of conversation turns that the output context should remain active. The number of turns is counted from the first time that the context is sent to the user. |

### ParentBotNetwork

- Kind: structure
- A network of bots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the network of bots assigned by Amazon Lex. |
| `botVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the network of bots. |

### PathFormat

- Kind: structure
- The object that contains a path format that will be applied when Amazon Lex reads the transcript file in the bucket you provide. Specify this object if you only want Lex to read a subset of files in your Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `objectPrefixes` | list<string> | no | length 1..2 | A list of Amazon S3 prefixes that points to sub-folders in the Amazon S3 bucket. Specify this list if you only want Lex to read the files under this set of sub-folders. |

### PlainTextMessage

- Kind: structure
- Defines an ASCII text message to send to the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..1000 | The message to send to the user. |

### PostDialogCodeHookInvocationSpecification

- Kind: structure
- Specifies next steps to run after the dialog code hook finishes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `successResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |
| `successNextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | Specifics the next step the bot runs after the dialog code hook finishes successfully. |
| `successConditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  | A list of conditional branches to evaluate after the dialog code hook finishes successfully. |
| `failureResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |
| `failureNextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | Specifies the next step the bot runs after the dialog code hook throws an exception or returns with the `State` field of the `Intent` object set to `Failed`. |
| `failureConditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  | A list of conditional branches to evaluate after the dialog code hook throws an exception or returns with the `State` field of the `Intent` object set to `Failed`. |
| `timeoutResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |
| `timeoutNextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | Specifies the next step that the bot runs when the code hook times out. |
| `timeoutConditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  | A list of conditional branches to evaluate if the code hook times out. |

### PostFulfillmentStatusSpecification

- Kind: structure
- Provides a setting that determines whether the post-fulfillment response is sent to the user. For more information, see [https://docs.aws.amazon.com/lexv2/latest/dg/streaming-progress.html#progress-complete](https://docs.aws.amazon.com/lexv2/latest/dg/streaming-progress.html#progress-complete)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `successResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |
| `failureResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |
| `timeoutResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |
| `successNextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | Specifies the next step in the conversation that Amazon Lex invokes when the fulfillment code hook completes successfully. |
| `successConditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  | A list of conditional branches to evaluate after the fulfillment code hook finishes successfully. |
| `failureNextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | Specifies the next step the bot runs after the fulfillment code hook throws an exception or returns with the `State` field of the `Intent` object set to `Failed`. |
| `failureConditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  | A list of conditional branches to evaluate after the fulfillment code hook throws an exception or returns with the `State` field of the `Intent` object set to `Failed`. |
| `timeoutNextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | Specifies the next step that the bot runs when the fulfillment code hook times out. |
| `timeoutConditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  | A list of conditional branches to evaluate if the fulfillment code hook times out. |

### PreconditionFailedException

- Kind: structure (error, client, HTTP 412)
- Your request couldn't be completed because one or more request fields aren't valid. Check the fields in your request and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Principal

- Kind: structure
- The IAM principal that you allowing or denying access to an Amazon Lex action. You must provide a `service` or an `arn`, but not both in the same statement. For more information, see [AWS JSON policy elements: Principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | string | no | length 15..1024; pattern `^[0-9a-zA-Z_.]+$` | The name of the Amazon Web Services service that should allowed or denied access to an Amazon Lex action. |
| `arn` | string | no | length 30..1024; pattern `^arn:aws:iam::[0-9]{12}:(root\|(user\|role)/.*)$` | The Amazon Resource Name (ARN) of the principal. |

### Priority

- Kind: enum
- The priority level of a recommendation.<br>Valid values include:<br>- `High`<br>- `Medium`<br>- `Low`

| Value | Description |
|---|---|
| `High` |  |
| `Medium` |  |
| `Low` |  |

### PromptAttempt

- Kind: enum
- The attempt name of attempts of a prompt.

| Value | Description |
|---|---|
| `Initial` |  |
| `Retry1` |  |
| `Retry2` |  |
| `Retry3` |  |
| `Retry4` |  |
| `Retry5` |  |

### QInConnectAssistantConfiguration

- Kind: structure
- The configuration details of the Qinconnect assistant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assistantArn` | string | yes | pattern `^arn:[a-z-]*?:wisdom:[a-z0-9-]*?:[0-9]{12}:[a-z-]*?/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}(?:/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}){0,2}$` | The assistant Arn details of the Qinconnect assistant configuration. |

### QInConnectIntentConfiguration

- Kind: structure
- The configuration details of the Qinconnect intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `qInConnectAssistantConfiguration` | [QInConnectAssistantConfiguration](shapes-2.md#qinconnectassistantconfiguration) | no |  | The Qinconnect assistant configuration details of the Qinconnect intent. |

### QnAIntentConfiguration

- Kind: structure
- Details about the the configuration of the built-in `Amazon.QnAIntent`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSourceConfiguration` | [DataSourceConfiguration](shapes-2.md#datasourceconfiguration) | no |  | Contains details about the configuration of the data source used for the `AMAZON.QnAIntent`. |
| `bedrockModelConfiguration` | [BedrockModelSpecification](shapes-1.md#bedrockmodelspecification) | no |  |  |

### QnAKendraConfiguration

- Kind: structure
- Contains details about the configuration of the Amazon Kendra index used for the `AMAZON.QnAIntent`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kendraIndex` | string | yes | length 32..2048; pattern `^arn:aws:kendra:[a-z]+-[a-z]+-[0-9]:[0-9]{12}:index\/[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The ARN of the Amazon Kendra index to use. |
| `queryFilterStringEnabled` | boolean | no | model default `false` | Specifies whether to enable an Amazon Kendra filter string or not. |
| `queryFilterString` | string | no | length 1..5000 | Contains the Amazon Kendra filter string to use if enabled. For more information on the Amazon Kendra search filter JSON format, see [Using document attributes to filter search results](https://docs.aws.amazon.com/kendra/latest/dg/filtering.html#search-filtering). |
| `exactResponse` | boolean | no | model default `false` | Specifies whether to return an exact response from the Amazon Kendra index or to let the Amazon Bedrock model you select generate a response based on the results. To use this feature, you must first add FAQ questions to your index by following the steps at [Adding frequently asked questions (FAQs) to an index](https://docs.aws.amazon.com/kendra/latest/dg/in-creating-faq.html). |

### RecommendedIntentSummary

- Kind: structure
- An object that contains a summary of a recommended intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of a recommended intent associated with the bot recommendation. |
| `intentName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of a recommended intent associated with the bot recommendation. |
| `sampleUtterancesCount` | integer | no |  | The count of sample utterances of a recommended intent that is associated with a bot recommendation. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- You asked to describe a resource that doesn't exist. Check the resource that you are requesting and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResponseSpecification

- Kind: structure
- Specifies a list of message groups that Amazon Lex uses to respond the user input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageGroups` | list<[MessageGroup](shapes-2.md#messagegroup)> | yes | length 1..5 | A collection of responses that Amazon Lex can send to the user. Amazon Lex chooses the actual response to send at runtime. |
| `allowInterrupt` | boolean | no |  | Indicates whether the user can interrupt a speech response from Amazon Lex. |

### RuntimeHintDetails

- Kind: structure
- Provides an array of phrases that should be given preference when resolving values for a slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runtimeHintValues` | list<[RuntimeHintValue](shapes-2.md#runtimehintvalue)> | no | length 1..100 | One or more strings that Amazon Lex should look for in the input to the bot. Each phrase is given preference when deciding on slot values. |
| `subSlotHints` | map<string, [RuntimeHintDetails](shapes-2.md#runtimehintdetails)> | no |  | A map of constituent sub slot names inside a composite slot in the intent and the phrases that should be added for each sub slot. Inside each composite slot hints, this structure provides a mechanism to add granular sub slot phrases. Only sub slot hints are supported for composite slots. The intent name, composite slot name and the constituent sub slot names must exist. |

### RuntimeHintValue

- Kind: structure
- Provides the phrase that Amazon Lex should look for in the user's input to the bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `phrase` | string | yes | length 1..140 | The phrase that Amazon Lex should look for in the user's input to the bot. |

### RuntimeHints

- Kind: structure
- You can provide Amazon Lex with hints to the phrases that a customer is likely to use for a slot. When a slot with hints is resolved, the phrases in the runtime hints are preferred in the resolution. You can provide hints for a maximum of 100 intents. You can provide a maximum of 100 slots.<br>Before you can use runtime hints with an existing bot, you must first rebuild the bot.<br>For more information, see [Using runtime hints to improve recognition of slot values](https://docs.aws.amazon.com/lexv2/latest/dg/using-hints.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slotHints` | map<string, map<string, [RuntimeHintDetails](shapes-2.md#runtimehintdetails)>> | no |  | A list of the slots in the intent that should have runtime hints added, and the phrases that should be added for each slot.<br>The first level of the `slotHints` map is the name of the intent. The second level is the name of the slot within the intent. For more information, see [Using hints to improve accuracy](https://docs.aws.amazon.com/lexv2/latest/dg/using-hints.html).<br>The intent name and slot name must exist. |

### RuntimeSettings

- Kind: structure
- Contains specifications about the Amazon Lex runtime generative AI capabilities from Amazon Bedrock that you can turn on for your bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slotResolutionImprovement` | [SlotResolutionImprovementSpecification](shapes-2.md#slotresolutionimprovementspecification) | no |  | An object containing specifications for the assisted slot resolution feature. |
| `nluImprovement` | [NluImprovementSpecification](shapes-2.md#nluimprovementspecification) | no |  | An object containing specifications for the Assisted NLU feature within the bot's runtime settings. These settings determine how the bot processes and interprets user utterances during conversations. |

### S3BucketLogDestination

- Kind: structure
- Specifies an Amazon S3 bucket for logging audio conversations

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:[\w\-]+:kms:[\w\-]+:[\d]{12}:(?:key\/[\w\-]+\|alias\/[a-zA-Z0-9:\/_\-]{1,256})$` | The Amazon Resource Name (ARN) of an Amazon Web Services Key Management Service (KMS) key for encrypting audio log files stored in an S3 bucket. |
| `s3BucketArn` | string | yes | length 1..2048; pattern `^arn:[\w\-]+:s3:::[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of an Amazon S3 bucket where audio log files are stored. |
| `logPrefix` | string | yes | length 0..1024 | The S3 prefix to assign to audio log files. |

### SSMLMessage

- Kind: structure
- Defines a Speech Synthesis Markup Language (SSML) prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..1000 | The SSML text that defines the prompt. |

### SampleUtterance

- Kind: structure
- A sample utterance that invokes an intent or respond to a slot elicitation prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `utterance` | string | yes |  | The sample utterance that Amazon Lex uses to build its machine-learning model to recognize intents. |

### SampleUtteranceGenerationSpecification

- Kind: structure
- Contains specifications for the sample utterance generation feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Specifies whether to enable sample utterance generation or not. |
| `bedrockModelSpecification` | [BedrockModelSpecification](shapes-1.md#bedrockmodelspecification) | no |  |  |

### SampleValue

- Kind: structure
- Defines one of the values for a slot type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..140 | The value that can be used for a slot type. |

### SearchOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### SentimentAnalysisSettings

- Kind: structure
- Determines whether Amazon Lex will use Amazon Comprehend to detect the sentiment of user utterances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectSentiment` | boolean | yes | model default `false` | Sets whether Amazon Lex uses Amazon Comprehend to detect the sentiment of user utterances. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have reached a quota for your bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SessionDataSortBy

- Kind: structure
- An object specifying the measure and method by which to sort the session analytics data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsSessionSortByName](shapes-1.md#analyticssessionsortbyname) | yes |  | The measure by which to sort the session analytics data.<br>- `conversationStartTime` – The date and time when the conversation began. A conversation is defined as a unique combination of a `sessionId` and an `originatingRequestId`.<br>- `numberOfTurns` – The number of turns that the session took.<br>- `conversationDurationSeconds` – The duration of the conversation in seconds. |
| `order` | [AnalyticsSortOrder](shapes-1.md#analyticssortorder) | yes |  | Specifies whether to sort the results in ascending or descending order. |

### SessionSpecification

- Kind: structure
- An object containing information about a specific session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botAliasId` | string | no | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The identifier of the alias of the bot that the session was held with. |
| `botVersion` | string | no | length 1..5; pattern `^[0-9]+$` | The version of the bot that the session was held with. |
| `localeId` | string | no |  | The locale of the bot that the session was held with. |
| `channel` | string | no | length 1..50 | The channel that is integrated with the bot that the session was held with. |
| `sessionId` | string | no | pattern `^[0-9a-zA-Z._:-]$` | The identifier of the session. |
| `conversationStartTime` | timestamp | no |  | The date and time when the conversation began. A conversation is defined as a unique combination of a `sessionId` and an `originatingRequestId`. |
| `conversationEndTime` | timestamp | no |  | The date and time when the conversation ended. A conversation is defined as a unique combination of a `sessionId` and an `originatingRequestId`. |
| `conversationDurationSeconds` | long | no |  | The duration of the conversation in seconds. A conversation is defined as a unique combination of a `sessionId` and an `originatingRequestId`. |
| `conversationEndState` | [ConversationEndState](shapes-1.md#conversationendstate) | no |  | The final state of the conversation. A conversation is defined as a unique combination of a `sessionId` and an `originatingRequestId`. |
| `mode` | [AnalyticsModality](shapes-1.md#analyticsmodality) | no |  | The mode of the session. The possible values are as follows:<br>- `Speech` – The session was spoken.<br>- `Text` – The session was written.<br>- `DTMF` – The session used a touch-tone keypad (Dual Tone Multi-Frequency).<br>- `MultiMode` – The session used multiple modes. |
| `numberOfTurns` | long | no |  | The number of turns that the session took. |
| `invokedIntentSamples` | list<[InvokedIntentSample](shapes-2.md#invokedintentsample)> | no |  | A list of objects containing the name of an intent that was invoked. |
| `originatingRequestId` | string | no |  | The identifier of the first request in a session. |

### SlotCaptureSetting

- Kind: structure
- Settings used when Amazon Lex successfully captures a slot value from a user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `captureResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |
| `captureNextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | Specifies the next step that the bot runs when the slot value is captured before the code hook times out. |
| `captureConditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  | A list of conditional branches to evaluate after the slot value is captured. |
| `failureResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |
| `failureNextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | Specifies the next step that the bot runs when the slot value code is not recognized. |
| `failureConditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  | A list of conditional branches to evaluate when the slot value isn't captured. |
| `codeHook` | [DialogCodeHookInvocationSetting](shapes-2.md#dialogcodehookinvocationsetting) | no |  | Code hook called after Amazon Lex successfully captures a slot value. |
| `elicitationCodeHook` | [ElicitationCodeHookInvocationSetting](shapes-2.md#elicitationcodehookinvocationsetting) | no |  | Code hook called when Amazon Lex doesn't capture a slot value. |

### SlotConstraint

- Kind: enum

| Value | Description |
|---|---|
| `Required` |  |
| `Optional` |  |

### SlotDefaultValue

- Kind: structure
- Specifies the default value to use when a user doesn't provide a value for a slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultValue` | string | yes | length 1..202 | The default value to use when a user doesn't provide a value for a slot. |

### SlotDefaultValueSpecification

- Kind: structure
- Defines a list of values that Amazon Lex should use as the default value for a slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultValueList` | list<[SlotDefaultValue](shapes-2.md#slotdefaultvalue)> | yes | length 0..10 | A list of default values. Amazon Lex chooses the default value to use in the order that they are presented in the list. |

### SlotFilter

- Kind: structure
- Filters the response from the `ListSlots` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SlotFilterName](shapes-2.md#slotfiltername) | yes |  | The name of the field to use for filtering. |
| `values` | list<string> | yes | length 1..1 | The value to use to filter the response. |
| `operator` | [SlotFilterOperator](shapes-2.md#slotfilteroperator) | yes |  | The operator to use for the filter. Specify `EQ` when the `ListSlots` operation should return only aliases that equal the specified value. Specify `CO` when the `ListSlots` operation should return aliases that contain the specified value. |

### SlotFilterName

- Kind: enum

| Value | Description |
|---|---|
| `SlotName` |  |

### SlotFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `CO` |  |
| `EQ` |  |

### SlotPriority

- Kind: structure
- Sets the priority that Amazon Lex should use when eliciting slot values from a user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `priority` | integer | yes | range 0..100 | The priority that Amazon Lex should apply to the slot. |
| `slotId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the slot. |

### SlotResolutionImprovementSpecification

- Kind: structure
- Contains specifications for the assisted slot resolution feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Specifies whether assisted slot resolution is turned on or off. |
| `bedrockModelSpecification` | [BedrockModelSpecification](shapes-1.md#bedrockmodelspecification) | no |  | An object containing information about the Amazon Bedrock model used to assist slot resolution. |

### SlotResolutionSetting

- Kind: structure
- Contains information about whether assisted slot resolution is turned on for the slot or not.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slotResolutionStrategy` | [SlotResolutionStrategy](shapes-2.md#slotresolutionstrategy) | yes |  | Specifies whether assisted slot resolution is turned on for the slot or not. If the value is `EnhancedFallback`, assisted slot resolution is activated when Amazon Lex V2 defaults to the `AMAZON.FallbackIntent`. If the value is `Default`, assisted slot resolution is turned off. |

### SlotResolutionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `EnhancedFallback` |  |
| `Default` |  |

### SlotShape

- Kind: enum

| Value | Description |
|---|---|
| `Scalar` |  |
| `List` |  |

### SlotSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `SlotName` |  |
| `LastUpdatedDateTime` |  |

### SlotTypeCategory

- Kind: enum

| Value | Description |
|---|---|
| `Custom` |  |
| `Extended` |  |
| `ExternalGrammar` |  |
| `Composite` |  |

### SlotTypeFilter

- Kind: structure
- Filters the response from the `ListSlotTypes` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SlotTypeFilterName](shapes-2.md#slottypefiltername) | yes |  | The name of the field to use for filtering. |
| `values` | list<string> | yes | length 1..1 | The value to use to filter the response. |
| `operator` | [SlotTypeFilterOperator](shapes-2.md#slottypefilteroperator) | yes |  | The operator to use for the filter. Specify `EQ` when the `ListSlotTypes` operation should return only aliases that equal the specified value. Specify `CO` when the `ListSlotTypes` operation should return aliases that contain the specified value. |

### SlotTypeFilterName

- Kind: enum

| Value | Description |
|---|---|
| `SlotTypeName` |  |
| `ExternalSourceType` |  |

### SlotTypeFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `CO` |  |
| `EQ` |  |

### SlotTypeSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `SlotTypeName` |  |
| `LastUpdatedDateTime` |  |

### SlotTypeStatistics

- Kind: structure
- The object that contains the statistical summary of the recommended slot type associated with the bot recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `discoveredSlotTypeCount` | integer | no |  | The number of recommended slot types associated with the bot recommendation. |

### SlotTypeSummary

- Kind: structure
- Provides summary information about a slot type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slotTypeId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier assigned to the slot type. |
| `slotTypeName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the slot type. |
| `description` | string | no | length 0..2000 | The description of the slot type. |
| `parentSlotTypeSignature` | string | no |  | If the slot type is derived from a built-on slot type, the name of the parent slot type. |
| `lastUpdatedDateTime` | timestamp | no |  | A timestamp of the date and time that the slot type was last updated. |
| `slotTypeCategory` | [SlotTypeCategory](shapes-2.md#slottypecategory) | no |  | Indicates the type of the slot type.<br>- `Custom` - A slot type that you created using custom values. For more information, see [Creating custom slot types](https://docs.aws.amazon.com/lexv2/latest/dg/custom-slot-types.html).<br>- `Extended` - A slot type created by extending the `AMAZON.AlphaNumeric` built-in slot type. For more information, see [`AMAZON.AlphaNumeric`](https://docs.aws.amazon.com/lexv2/latest/dg/built-in-slot-alphanumerice.html).<br>- `ExternalGrammar` - A slot type using a custom GRXML grammar to define values. For more information, see [Using a custom grammar slot type](https://docs.aws.amazon.com/lexv2/latest/dg/building-grxml.html). |

### SlotTypeValue

- Kind: structure
- Each slot type can have a set of values. Each `SlotTypeValue` represents a value that the slot type can take.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sampleValue` | [SampleValue](shapes-2.md#samplevalue) | no |  | The value of the slot type entry. |
| `synonyms` | list<[SampleValue](shapes-2.md#samplevalue)> | no | length 1..10000 | Additional values related to the slot type entry. |

### SlotValue

- Kind: structure
- The value to set in a slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `interpretedValue` | string | no | length 1.. | The value that Amazon Lex determines for the slot. The actual value depends on the setting of the value selection strategy for the bot. You can choose to use the value entered by the user, or you can have Amazon Lex choose the first value in the `resolvedValues` list. |

### SlotValueOverride

- Kind: structure
- The slot values that Amazon Lex uses when it sets slot values in a dialog step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `shape` | [SlotShape](shapes-2.md#slotshape) | no |  | When the shape value is `List`, it indicates that the `values` field contains a list of slot values. When the value is `Scalar`, it indicates that the `value` field contains a single value. |
| `value` | [SlotValue](shapes-2.md#slotvalue) | no |  | The current value of the slot. |
| `values` | list<[SlotValueOverride](shapes-2.md#slotvalueoverride)> | no |  | A list of one or more values that the user provided for the slot. For example, for a slot that elicits pizza toppings, the values might be "pepperoni" and "pineapple." |

### SlotValueRegexFilter

- Kind: structure
- Provides a regular expression used to validate the value of a slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pattern` | string | yes | length 1..300 | A regular expression used to validate the value of a slot.<br>Use a standard regular expression. Amazon Lex supports the following characters in the regular expression:<br>- A-Z, a-z<br>- 0-9<br>- Unicode characters ("\⁠u\<Unicode>")<br>Represent Unicode characters with four digits, for example "\⁠u0041" or "\⁠u005A".<br>The following regular expression operators are not supported:<br>- Infinite repeaters: \*, +, or {x,} with no upper bound.<br>- Wild card (.) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

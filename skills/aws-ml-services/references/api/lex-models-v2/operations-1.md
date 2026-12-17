---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json
---

# Amazon Lex Model Building V2 operations (lex-models-v2) (part 1/3)

## Signature / Usage

Operations of `lex-models-v2` (sdkId `Lex Models V2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchCreateCustomVocabularyItem`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/customvocabulary/DEFAULT/batchcreate HTTP/1.1
```

## Options / Props

### `BatchCreateCustomVocabularyItem`

- Create a batch of custom vocabulary items for a given bot locale's custom vocabulary.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/customvocabulary/DEFAULT/batchcreate` (success 200)
- CLI: `aws lexv2-models batch-create-custom-vocabulary-item`
- boto3: `batch_create_custom_vocabulary_item` (client `lexv2-models`)
- IAM actions: `lex:BatchCreateCustomVocabularyItem`

Request (`BatchCreateCustomVocabularyItemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with this custom vocabulary. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The identifier of the version of the bot associated with this custom vocabulary. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale where this custom vocabulary is used. The string must match one of the supported locales. For more information, see [Supported Languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `customVocabularyItemList` | list<[NewCustomVocabularyItem](shapes-2.md#newcustomvocabularyitem)> | body | yes | length 1..10 | A list of new custom vocabulary items. Each entry must contain a phrase and can optionally contain a displayAs and/or a weight. |

Response (`BatchCreateCustomVocabularyItemResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with this custom vocabulary. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The identifier of the version of the bot associated with this custom vocabulary. |
| `localeId` | string | body |  | The identifier of the language and locale where this custom vocabulary is used. The string must match one of the supported locales. For more information, see [Supported Languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `errors` | list<[FailedCustomVocabularyItem](shapes-2.md#failedcustomvocabularyitem)> | body |  | A list of custom vocabulary items that failed to create during the operation. The reason for the error is contained within each error object. |
| `resources` | list<[CustomVocabularyItem](shapes-1.md#customvocabularyitem)> | body |  | A list of custom vocabulary items that were successfully created during the operation. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchDeleteCustomVocabularyItem`

- Delete a batch of custom vocabulary items for a given bot locale's custom vocabulary.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/customvocabulary/DEFAULT/batchdelete` (success 200)
- CLI: `aws lexv2-models batch-delete-custom-vocabulary-item`
- boto3: `batch_delete_custom_vocabulary_item` (client `lexv2-models`)
- IAM actions: `lex:BatchDeleteCustomVocabularyItem`

Request (`BatchDeleteCustomVocabularyItemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with this custom vocabulary. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The identifier of the version of the bot associated with this custom vocabulary. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale where this custom vocabulary is used. The string must match one of the supported locales. For more information, see [Supported Languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `customVocabularyItemList` | list<[CustomVocabularyEntryId](shapes-1.md#customvocabularyentryid)> | body | yes | length 1..10 | A list of custom vocabulary items requested to be deleted. Each entry must contain the unique custom vocabulary entry identifier. |

Response (`BatchDeleteCustomVocabularyItemResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with this custom vocabulary. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The identifier of the version of the bot associated with this custom vocabulary. |
| `localeId` | string | body |  | The identifier of the language and locale where this custom vocabulary is used. The string must match one of the supported locales. For more information, see Supported languages (https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `errors` | list<[FailedCustomVocabularyItem](shapes-2.md#failedcustomvocabularyitem)> | body |  | A list of custom vocabulary items that failed to delete during the operation. The reason for the error is contained within each error object. |
| `resources` | list<[CustomVocabularyItem](shapes-1.md#customvocabularyitem)> | body |  | A list of custom vocabulary items that were successfully deleted during the operation. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchUpdateCustomVocabularyItem`

- Update a batch of custom vocabulary items for a given bot locale's custom vocabulary.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/customvocabulary/DEFAULT/batchupdate` (success 200)
- CLI: `aws lexv2-models batch-update-custom-vocabulary-item`
- boto3: `batch_update_custom_vocabulary_item` (client `lexv2-models`)
- IAM actions: `lex:BatchUpdateCustomVocabularyItem`

Request (`BatchUpdateCustomVocabularyItemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with this custom vocabulary |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The identifier of the version of the bot associated with this custom vocabulary. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale where this custom vocabulary is used. The string must match one of the supported locales. For more information, see [Supported Languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `customVocabularyItemList` | list<[CustomVocabularyItem](shapes-1.md#customvocabularyitem)> | body | yes | length 1..10 | A list of custom vocabulary items with updated fields. Each entry must contain a phrase and can optionally contain a displayAs and/or a weight. |

Response (`BatchUpdateCustomVocabularyItemResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with this custom vocabulary. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The identifier of the version of the bot associated with this custom vocabulary. |
| `localeId` | string | body |  | The identifier of the language and locale where this custom vocabulary is used. The string must match one of the supported locales. For more information, see [Supported Languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `errors` | list<[FailedCustomVocabularyItem](shapes-2.md#failedcustomvocabularyitem)> | body |  | A list of custom vocabulary items that failed to update during the operation. The reason for the error is contained within each error object. |
| `resources` | list<[CustomVocabularyItem](shapes-1.md#customvocabularyitem)> | body |  | A list of custom vocabulary items that were successfully updated during the operation. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BuildBotLocale`

- Builds a bot, its intents, and its slot types into a specific locale. A bot can be built into multiple locales. At runtime the locale is used to choose a specific build of the bot.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}` (success 202)
- CLI: `aws lexv2-models build-bot-locale`
- boto3: `build_bot_locale` (client `lexv2-models`)
- IAM actions: `lex:BuildBotLocale`

Request (`BuildBotLocaleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to build. The identifier is returned in the response from the [CreateBot](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateBot.html) operation. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot to build. This can only be the draft version of the bot. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale that the bot will be used in. The string must match one of the supported locales. All of the intents, slot types, and slots used in the bot must have the same locale. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |

Response (`BuildBotLocaleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the specified bot. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot that was built. This is only the draft version of the bot. |
| `localeId` | string | body |  | The language and locale specified of where the bot can be used. |
| `botLocaleStatus` | [BotLocaleStatus](shapes-1.md#botlocalestatus) | body |  | The bot's build status. When the status is `ReadyExpressTesting` you can test the bot using the utterances defined for the intents and slot types. When the status is `Built`, the bot is ready for use and can be tested using any utterance. |
| `lastBuildSubmittedDateTime` | timestamp | body |  | A timestamp indicating the date and time that the bot was last built for this locale. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateBot`

- Creates an Amazon Lex conversational bot.
- HTTP: `PUT /bots` (success 202)
- CLI: `aws lexv2-models create-bot`
- boto3: `create_bot` (client `lexv2-models`)
- IAM actions: `lex:CreateBot`, `lex:DescribeBotAlias`, `lex:DescribeBotVersion`, `lex:TagResource`, `iam:PassRole`

Request (`CreateBotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the bot. The bot name must be unique in the account that creates the bot. |
| `description` | string | body | no | length 0..2000 | A description of the bot. It appears in lists to help you identify a particular bot. |
| `roleArn` | string | body | yes | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The Amazon Resource Name (ARN) of an IAM role that has permission to access the bot. |
| `dataPrivacy` | [DataPrivacy](shapes-1.md#dataprivacy) | body | yes |  | Provides information on additional privacy protections Amazon Lex should use with the bot's data. |
| `idleSessionTTLInSeconds` | integer | body | yes | range 60..86400 | The time, in seconds, that Amazon Lex should keep information about a user's conversation with the bot.<br>A user interaction remains active for the amount of time specified. If no conversation occurs during this time, the session expires and Amazon Lex deletes any data provided before the timeout.<br>You can specify between 60 (1 minute) and 86,400 (24 hours) seconds. |
| `botTags` | map<string, string> | body | no | length 0..200 | A list of tags to add to the bot. You can only add tags when you create a bot. You can't use the `UpdateBot` operation to update tags. To update tags, use the `TagResource` operation. |
| `testBotAliasTags` | map<string, string> | body | no | length 0..200 | A list of tags to add to the test alias for a bot. You can only add tags when you create a bot. You can't use the `UpdateAlias` operation to update tags. To update tags on the test alias, use the `TagResource` operation. |
| `botType` | [BotType](shapes-1.md#bottype) | body | no |  | The type of a bot to create. |
| `botMembers` | list<[BotMember](shapes-1.md#botmember)> | body | no | length 0..10 | The list of bot members in a network to be created. |
| `errorLogSettings` | [ErrorLogSettings](shapes-2.md#errorlogsettings) | body | no |  | Specifies the configuration for error logging during bot creation. |

Response (`CreateBotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | A unique identifier for a particular bot. You use this to identify the bot when you call other Amazon Lex API operations. |
| `botName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name specified for the bot. |
| `description` | string | body | length 0..2000 | The description specified for the bot. |
| `roleArn` | string | body | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The IAM role specified for the bot. |
| `dataPrivacy` | [DataPrivacy](shapes-1.md#dataprivacy) | body |  | The data privacy settings specified for the bot. |
| `idleSessionTTLInSeconds` | integer | body | range 60..86400 | The session idle time specified for the bot. |
| `botStatus` | [BotStatus](shapes-1.md#botstatus) | body |  | Shows the current status of the bot. The bot is first in the `Creating` status. Once the bot is read for use, it changes to the `Available` status. After the bot is created, you can use the `DRAFT` version of the bot. |
| `creationDateTime` | timestamp | body |  | A timestamp indicating the date and time that the bot was created. |
| `botTags` | map<string, string> | body | length 0..200 | A list of tags associated with the bot. |
| `testBotAliasTags` | map<string, string> | body | length 0..200 | A list of tags associated with the test alias for the bot. |
| `botType` | [BotType](shapes-1.md#bottype) | body |  | The type of a bot that was created. |
| `botMembers` | list<[BotMember](shapes-1.md#botmember)> | body | length 0..10 | The list of bots in a network that was created. |
| `errorLogSettings` | [ErrorLogSettings](shapes-2.md#errorlogsettings) | body |  | Specifies configuration settings for delivering error logs to Cloudwatch Logs in an Amazon Lex bot response. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateBotAlias`

- Creates an alias for the specified version of a bot. Use an alias to enable you to change the version of a bot without updating applications that use the bot.<br>For example, you can create an alias called "PROD" that your applications use to call the Amazon Lex bot.
- HTTP: `PUT /bots/{botId}/botaliases` (success 202)
- CLI: `aws lexv2-models create-bot-alias`
- boto3: `create_bot_alias` (client `lexv2-models`)
- IAM actions: `lex:CreateBotAlias`, `lex:TagResource`

Request (`CreateBotAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botAliasName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The alias to create. The name must be unique for the bot. |
| `description` | string | body | no | length 0..2000 | A description of the alias. Use this description to help identify the alias. |
| `botVersion` | string | body | no | length 1..5; pattern `^[0-9]+$` | The version of the bot that this alias points to. You can use the [UpdateBotAlias](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_UpdateBotAlias.html) operation to change the bot version associated with the alias. |
| `botAliasLocaleSettings` | map<string, [BotAliasLocaleSettings](shapes-2.md#botaliaslocalesettings)> | body | no | length 1.. | Maps configuration information to a specific locale. You can use this parameter to specify a specific Lambda function to run different functions in different locales. |
| `conversationLogSettings` | [ConversationLogSettings](shapes-3.md#conversationlogsettings) | body | no |  | Specifies whether Amazon Lex logs text and audio for a conversation with the bot. When you enable conversation logs, text logs store text input, transcripts of audio input, and associated metadata in Amazon CloudWatch Logs. Audio logs store audio input in Amazon S3. |
| `sentimentAnalysisSettings` | [SentimentAnalysisSettings](shapes-2.md#sentimentanalysissettings) | body | no |  |  |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that the alias applies to. |
| `tags` | map<string, string> | body | no | length 0..200 | A list of tags to add to the bot alias. You can only add tags when you create an alias, you can't use the `UpdateBotAlias` operation to update the tags on a bot alias. To update tags, use the `TagResource` operation. |

Response (`CreateBotAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botAliasId` | string | body | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the bot alias. |
| `botAliasName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name specified for the bot alias. |
| `description` | string | body | length 0..2000 | The description specified for the bot alias. |
| `botVersion` | string | body | length 1..5; pattern `^[0-9]+$` | The version of the bot associated with this alias. |
| `botAliasLocaleSettings` | map<string, [BotAliasLocaleSettings](shapes-2.md#botaliaslocalesettings)> | body | length 1.. | Configuration information for a specific locale. |
| `conversationLogSettings` | [ConversationLogSettings](shapes-3.md#conversationlogsettings) | body |  | The conversation log settings specified for the alias. |
| `sentimentAnalysisSettings` | [SentimentAnalysisSettings](shapes-2.md#sentimentanalysissettings) | body |  |  |
| `botAliasStatus` | [BotAliasStatus](shapes-1.md#botaliasstatus) | body |  | The current status of the alias. The alias is first put into the `Creating` state. When the alias is ready to be used, it is put into the `Available` state. You can use the `DescribeBotAlias` operation to get the current state of an alias. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that this alias applies to. |
| `creationDateTime` | timestamp | body |  | A Unix timestamp indicating the date and time that the bot alias was created. |
| `tags` | map<string, string> | body | length 0..200 | A list of tags associated with the bot alias. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateBotLocale`

- Creates a locale in the bot. The locale contains the intents and slot types that the bot uses in conversations with users in the specified language and locale. You must add a locale to a bot before you can add intents and slot types to the bot.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales` (success 202)
- CLI: `aws lexv2-models create-bot-locale`
- boto3: `create_bot_locale` (client `lexv2-models`)
- IAM actions: `lex:CreateBotLocale`

Request (`CreateBotLocaleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to create the locale for. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot to create the locale for. This can only be the draft version of the bot. |
| `localeId` | string | body | yes |  | The identifier of the language and locale that the bot will be used in. The string must match one of the supported locales. All of the intents, slot types, and slots used in the bot must have the same locale. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `description` | string | body | no | length 0..2000 | A description of the bot locale. Use this to help identify the bot locale in lists. |
| `nluIntentConfidenceThreshold` | double | body | yes | range 0..1 | Determines the threshold where Amazon Lex will insert the `AMAZON.FallbackIntent`, `AMAZON.KendraSearchIntent`, or both when returning alternative intents. `AMAZON.FallbackIntent` and `AMAZON.KendraSearchIntent` are only inserted if they are configured for the bot.<br>For example, suppose a bot is configured with the confidence threshold of 0.80 and the `AMAZON.FallbackIntent`. Amazon Lex returns three alternative intents with the following confidence scores: IntentA (0.70), IntentB (0.60), IntentC (0.50). The response from the `RecognizeText` operation would be:<br>- AMAZON.FallbackIntent<br>- IntentA<br>- IntentB<br>- IntentC |
| `voiceSettings` | [VoiceSettings](shapes-3.md#voicesettings) | body | no |  | The Amazon Polly voice ID that Amazon Lex uses for voice interaction with the user. |
| `unifiedSpeechSettings` | [UnifiedSpeechSettings](shapes-3.md#unifiedspeechsettings) | body | no |  | Unified speech settings to configure for the new bot locale. |
| `audioFillerSettings` | [AudioFillerSettings](shapes-1.md#audiofillersettings) | body | no |  | Audio filler settings to configure for the new bot locale. When enabled, Amazon Lex plays a brief background audio filler during speech-to-speech interactions to mask processing delays. Requires `unifiedSpeechSettings` (speech-to-speech) to be configured on the bot locale. |
| `speechRecognitionSettings` | [SpeechRecognitionSettings](shapes-3.md#speechrecognitionsettings) | body | no |  | Speech-to-text settings to configure for the new bot locale. |
| `generativeAISettings` | [GenerativeAISettings](shapes-2.md#generativeaisettings) | body | no |  |  |
| `speechDetectionSensitivity` | [SpeechDetectionSensitivity](shapes-3.md#speechdetectionsensitivity) | body | no |  | The sensitivity level for voice activity detection (VAD) in the bot locale. This setting helps optimize speech recognition accuracy by adjusting how the system responds to background noise during voice interactions. |
| `speakerDiarizationSettings` | [SpeakerDiarizationSettings](shapes-3.md#speakerdiarizationsettings) | body | no |  | The speaker diarization settings to configure for the new bot locale. When enabled, Amazon Lex restricts speech detection to the primary (loudest) speaker during streaming audio conversations. |

Response (`CreateBotLocaleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The specified bot identifier. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The specified bot version. |
| `localeName` | string | body |  | The specified locale name. |
| `localeId` | string | body |  | The specified locale identifier. |
| `description` | string | body | length 0..2000 | The specified description of the bot locale. |
| `nluIntentConfidenceThreshold` | double | body | range 0..1 | The specified confidence threshold for inserting the `AMAZON.FallbackIntent` and `AMAZON.KendraSearchIntent` intents. |
| `voiceSettings` | [VoiceSettings](shapes-3.md#voicesettings) | body |  | The Amazon Polly voice ID that Amazon Lex uses for voice interaction with the user. |
| `unifiedSpeechSettings` | [UnifiedSpeechSettings](shapes-3.md#unifiedspeechsettings) | body |  | The unified speech settings configured for the created bot locale. |
| `audioFillerSettings` | [AudioFillerSettings](shapes-1.md#audiofillersettings) | body |  | The audio filler settings configured for the created bot locale. |
| `speechRecognitionSettings` | [SpeechRecognitionSettings](shapes-3.md#speechrecognitionsettings) | body |  | The speech-to-text settings configured for the created bot locale. |
| `botLocaleStatus` | [BotLocaleStatus](shapes-1.md#botlocalestatus) | body |  | The status of the bot.<br>When the status is `Creating` the bot locale is being configured. When the status is `Building` Amazon Lex is building the bot for testing and use.<br>If the status of the bot is `ReadyExpressTesting`, you can test the bot using the exact utterances specified in the bots' intents. When the bot is ready for full testing or to run, the status is `Built`.<br>If there was a problem with building the bot, the status is `Failed`. If the bot was saved but not built, the status is `NotBuilt`. |
| `creationDateTime` | timestamp | body |  | A timestamp specifying the date and time that the bot locale was created. |
| `generativeAISettings` | [GenerativeAISettings](shapes-2.md#generativeaisettings) | body |  |  |
| `speechDetectionSensitivity` | [SpeechDetectionSensitivity](shapes-3.md#speechdetectionsensitivity) | body |  | The sensitivity level for voice activity detection (VAD) that was specified for the bot locale. |
| `speakerDiarizationSettings` | [SpeakerDiarizationSettings](shapes-3.md#speakerdiarizationsettings) | body |  | The speaker diarization settings configured for the created bot locale. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateBotReplica`

- Action to create a replication of the source bot in the secondary region.
- HTTP: `PUT /bots/{botId}/replicas` (success 202)
- CLI: `aws lexv2-models create-bot-replica`
- boto3: `create_bot_replica` (client `lexv2-models`)
- IAM actions: `lex:CreateBotReplica`

Request (`CreateBotReplicaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The request for the unique bot ID of the source bot to be replicated in the secondary region. |
| `replicaRegion` | string | body | yes | length 2..25 | The request for the secondary region that will be used in the replication of the source bot. |

Response (`CreateBotReplicaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique bot ID of the replicated bot generated. |
| `replicaRegion` | string | body | length 2..25 | The region of the replicated bot generated. |
| `sourceRegion` | string | body | length 2..25 | The source region for the source bot used for the replicated bot generated. |
| `creationDateTime` | timestamp | body |  | The creation date and time of the replicated bot generated. |
| `botReplicaStatus` | [BotReplicaStatus](shapes-1.md#botreplicastatus) | body |  | The operational status of the replicated bot generated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateBotVersion`

- Creates an immutable version of the bot. When you create the first version of a bot, Amazon Lex sets the version number to 1. Subsequent bot versions increase in an increment of 1. The version number will always represent the total number of versions created of the bot, not the current number of versions. If a bot version is deleted, that bot version number will not be reused.
- HTTP: `PUT /bots/{botId}/botversions` (success 202)
- CLI: `aws lexv2-models create-bot-version`
- boto3: `create_bot_version` (client `lexv2-models`)
- IAM actions: `lex:CreateBotVersion`

Request (`CreateBotVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to create the version for. |
| `description` | string | body | no | length 0..2000 | A description of the version. Use the description to help identify the version in lists. |
| `botVersionLocaleSpecification` | map<string, [BotVersionLocaleDetails](shapes-1.md#botversionlocaledetails)> | body | yes | length 1.. | Specifies the locales that Amazon Lex adds to this version. You can choose the `Draft` version or any other previously published version for each locale. When you specify a source version, the locale data is copied from the source version to the new version. |

Response (`CreateBotVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The bot identifier specified in the request. |
| `description` | string | body | length 0..2000 | The description of the version specified in the request. |
| `botVersion` | string | body | length 1..5; pattern `^[0-9]+$` | The version number assigned to the version. |
| `botVersionLocaleSpecification` | map<string, [BotVersionLocaleDetails](shapes-1.md#botversionlocaledetails)> | body | length 1.. | The source versions used for each locale in the new version. |
| `botStatus` | [BotStatus](shapes-1.md#botstatus) | body |  | When you send a request to create or update a bot, Amazon Lex sets the status response element to `Creating`. After Amazon Lex builds the bot, it sets status to `Available`. If Amazon Lex can't build the bot, it sets status to `Failed`. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the version was created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateExport`

- Creates a zip archive containing the contents of a bot or a bot locale. The archive contains a directory structure that contains JSON files that define the bot.<br>You can create an archive that contains the complete definition of a bot, or you can specify that the archive contain only the definition of a single bot locale.<br>For more information about exporting bots, and about the structure of the export archive, see [Importing and exporting bots](https://docs.aws.amazon.com/lexv2/latest/dg/importing-exporting.html)
- HTTP: `PUT /exports` (success 202)
- CLI: `aws lexv2-models create-export`
- boto3: `create_export` (client `lexv2-models`)
- IAM actions: `lex:CreateExport`

Request (`CreateExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceSpecification` | [ExportResourceSpecification](shapes-3.md#exportresourcespecification) | body | yes |  | Specifies the type of resource to export, either a bot or a bot locale. You can only specify one type of resource to export. |
| `fileFormat` | [ImportExportFileFormat](shapes-2.md#importexportfileformat) | body | yes |  | The file format of the bot or bot locale definition files. |
| `filePassword` | string | body | no | length 1..1024; sensitive | An password to use to encrypt the exported archive. Using a password is optional, but you should encrypt the archive to protect the data in transit between Amazon Lex and your local computer. |

Response (`CreateExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `exportId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | An identifier for a specific request to create an export. |
| `resourceSpecification` | [ExportResourceSpecification](shapes-3.md#exportresourcespecification) | body |  | A description of the type of resource that was exported, either a bot or a bot locale. |
| `fileFormat` | [ImportExportFileFormat](shapes-2.md#importexportfileformat) | body |  | The file format used for the bot or bot locale definition files. |
| `exportStatus` | [ExportStatus](shapes-2.md#exportstatus) | body |  | The status of the export. When the status is `Completed`, you can use the [DescribeExport](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DescribeExport.html) operation to get the pre-signed S3 URL link to your exported bot or bot locale. |
| `creationDateTime` | timestamp | body |  | The date and time that the request to export a bot was created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateIntent`

- Creates an intent.<br>To define the interaction between the user and your bot, you define one or more intents. For example, for a pizza ordering bot you would create an `OrderPizza` intent.<br>When you create an intent, you must provide a name. You can optionally provide the following:<br>- Sample utterances. For example, "I want to order a pizza" and "Can I order a pizza." You can't provide utterances for built-in intents.<br>- Information to be gathered. You specify slots for the information that you bot requests from the user. You can specify standard slot types, such as date and time, or custom slot types for your application.<br>- How the intent is fulfilled. You can provide a Lambda function or configure the intent to return the intent information to your client application. If you use a Lambda function, Amazon Lex invokes the function when all of the intent information is available.<br>- A confirmation prompt to send to the user to confirm an intent. For example, "Shall I order your pizza?"<br>- A conclusion statement to send to the user after the intent is fulfilled. For example, "I ordered your pizza."<br>- A follow-up prompt that asks the user for additional activity. For example, "Do you want a drink with your pizza?"
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/intents` (success 200)
- CLI: `aws lexv2-models create-intent`
- boto3: `create_intent` (client `lexv2-models`)
- IAM actions: `lex:CreateIntent`

Request (`CreateIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `intentName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the intent. Intent names must be unique in the locale that contains the intent and cannot match the name of any built-in intent. |
| `intentDisplayName` | string | body | no | length 1..100 | A display name for the intent. If configured, This name will be shown to users during Intent Disambiguation instead of the intent name. Display names should be user-friendly, descriptive and match the intent's purpose to improve user experience during disambiguation. |
| `description` | string | body | no | length 0..2000 | A description of the intent. Use the description to help identify the intent in lists. |
| `parentIntentSignature` | string | body | no |  | A unique identifier for the built-in intent to base this intent on. |
| `sampleUtterances` | list<[SampleUtterance](shapes-2.md#sampleutterance)> | body | no |  | An array of strings that a user might say to signal the intent. For example, "I want a pizza", or "I want a {PizzaSize} pizza".<br>In an utterance, slot names are enclosed in curly braces ("{", "}") to indicate where they should be displayed in the utterance shown to the user.. |
| `dialogCodeHook` | [DialogCodeHookSettings](shapes-2.md#dialogcodehooksettings) | body | no |  | Specifies that Amazon Lex invokes the alias Lambda function for each user input. You can invoke this Lambda function to personalize user interaction.<br>For example, suppose that your bot determines that the user's name is John. You Lambda function might retrieve John's information from a backend database and prepopulate some of the values. For example, if you find that John is gluten intolerant, you might set the corresponding intent slot, `glutenIntolerant` to `true`. You might find John's phone number and set the corresponding session attribute. |
| `fulfillmentCodeHook` | [FulfillmentCodeHookSettings](shapes-2.md#fulfillmentcodehooksettings) | body | no |  | Specifies that Amazon Lex invokes the alias Lambda function when the intent is ready for fulfillment. You can invoke this function to complete the bot's transaction with the user.<br>For example, in a pizza ordering bot, the Lambda function can look up the closest pizza restaurant to the customer's location and then place an order on the customer's behalf. |
| `intentConfirmationSetting` | [IntentConfirmationSetting](shapes-3.md#intentconfirmationsetting) | body | no |  | Provides prompts that Amazon Lex sends to the user to confirm the completion of an intent. If the user answers "no," the settings contain a statement that is sent to the user to end the intent. |
| `intentClosingSetting` | [IntentClosingSetting](shapes-2.md#intentclosingsetting) | body | no |  | Sets the response that Amazon Lex sends to the user when the intent is closed. |
| `inputContexts` | list<[InputContext](shapes-2.md#inputcontext)> | body | no | length 0..5 | A list of contexts that must be active for this intent to be considered by Amazon Lex.<br>When an intent has an input context list, Amazon Lex only considers using the intent in an interaction with the user when the specified contexts are included in the active context list for the session. If the contexts are not active, then Amazon Lex will not use the intent.<br>A context can be automatically activated using the `outputContexts` property or it can be set at runtime.<br>For example, if there are two intents with different input contexts that respond to the same utterances, only the intent with the active context will respond.<br>An intent may have up to 5 input contexts. If an intent has multiple input contexts, all of the contexts must be active to consider the intent. |
| `outputContexts` | list<[OutputContext](shapes-2.md#outputcontext)> | body | no | length 0..10 | A lists of contexts that the intent activates when it is fulfilled.<br>You can use an output context to indicate the intents that Amazon Lex should consider for the next turn of the conversation with a customer.<br>When you use the `outputContextsList` property, all of the contexts specified in the list are activated when the intent is fulfilled. You can set up to 10 output contexts. You can also set the number of conversation turns that the context should be active, or the length of time that the context should be active. |
| `kendraConfiguration` | [KendraConfiguration](shapes-2.md#kendraconfiguration) | body | no |  | Configuration information required to use the `AMAZON.KendraSearchIntent` intent to connect to an Amazon Kendra index. The `AMAZON.KendraSearchIntent` intent is called when Amazon Lex can't determine another intent to invoke. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with this intent. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot associated with this intent. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale where this intent is used. All of the bots, slot types, and slots used by the intent must have the same locale. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `initialResponseSetting` | [InitialResponseSetting](shapes-2.md#initialresponsesetting) | body | no |  | Configuration settings for the response that is sent to the user at the beginning of a conversation, before eliciting slot values. |
| `qnAIntentConfiguration` | [QnAIntentConfiguration](shapes-2.md#qnaintentconfiguration) | body | no |  | Specifies the configuration of the built-in `Amazon.QnAIntent`. The `AMAZON.QnAIntent` intent is called when Amazon Lex V2 can't determine another intent to invoke. If you specify this field, you can't specify the `kendraConfiguration` field. |
| `qInConnectIntentConfiguration` | [QInConnectIntentConfiguration](shapes-2.md#qinconnectintentconfiguration) | body | no |  | Qinconnect intent configuration details for the create intent request. |

Response (`CreateIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `intentId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | A unique identifier for the intent. |
| `intentName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name specified for the intent. |
| `intentDisplayName` | string | body | length 1..100 | The display name specified for the intent. |
| `description` | string | body | length 0..2000 | The description specified for the intent. |
| `parentIntentSignature` | string | body |  | The signature of the parent intent specified for the intent. |
| `sampleUtterances` | list<[SampleUtterance](shapes-2.md#sampleutterance)> | body |  | The sample utterances specified for the intent. |
| `dialogCodeHook` | [DialogCodeHookSettings](shapes-2.md#dialogcodehooksettings) | body |  | The dialog Lambda function specified for the intent. |
| `fulfillmentCodeHook` | [FulfillmentCodeHookSettings](shapes-2.md#fulfillmentcodehooksettings) | body |  | The fulfillment Lambda function specified for the intent. |
| `intentConfirmationSetting` | [IntentConfirmationSetting](shapes-3.md#intentconfirmationsetting) | body |  | The confirmation setting specified for the intent. |
| `intentClosingSetting` | [IntentClosingSetting](shapes-2.md#intentclosingsetting) | body |  | The closing setting specified for the intent. |
| `inputContexts` | list<[InputContext](shapes-2.md#inputcontext)> | body | length 0..5 | The list of input contexts specified for the intent. |
| `outputContexts` | list<[OutputContext](shapes-2.md#outputcontext)> | body | length 0..10 | The list of output contexts specified for the intent. |
| `kendraConfiguration` | [KendraConfiguration](shapes-2.md#kendraconfiguration) | body |  | Configuration for searching a Amazon Kendra index specified for the intent. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the intent. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot associated with the intent. |
| `localeId` | string | body |  | The locale that the intent is specified to use. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the intent was created. |
| `initialResponseSetting` | [InitialResponseSetting](shapes-2.md#initialresponsesetting) | body |  | Configuration settings for the response that is sent to the user at the beginning of a conversation, before eliciting slot values. |
| `qnAIntentConfiguration` | [QnAIntentConfiguration](shapes-2.md#qnaintentconfiguration) | body |  | Details about the the configuration of the built-in `Amazon.QnAIntent`. |
| `qInConnectIntentConfiguration` | [QInConnectIntentConfiguration](shapes-2.md#qinconnectintentconfiguration) | body |  | Qinconnect intent configuration details for the create intent response. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateResourcePolicy`

- Creates a new resource policy with the specified policy statements.
- HTTP: `POST /policy/{resourceArn}` (success 200)
- CLI: `aws lexv2-models create-resource-policy`
- boto3: `create_resource_policy` (client `lexv2-models`)
- IAM actions: `lex:CreateResourcePolicy`

Request (`CreateResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy is attached to. |
| `policy` | string | body | yes | length 2.. | A resource policy to add to the resource. The policy is a JSON structure that contains one or more statements that define the policy. The policy must follow the IAM syntax. For more information about the contents of a JSON policy document, see [IAM JSON policy reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html).<br>If the policy isn't valid, Amazon Lex returns a validation exception. |

Response (`CreateResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy was attached to. |
| `revisionId` | string | body | length 1..5; pattern `^[0-9]+$` | The current revision of the resource policy. Use the revision ID to make sure that you are updating the most current version of a resource policy when you add a policy statement to a resource, delete a resource, or update a resource. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateResourcePolicyStatement`

- Adds a new resource policy statement to a bot or bot alias. If a resource policy exists, the statement is added to the current resource policy. If a policy doesn't exist, a new policy is created.<br>You can't create a resource policy statement that allows cross-account access.<br>You need to add the `CreateResourcePolicy` or `UpdateResourcePolicy` action to the bot role in order to call the API.
- HTTP: `POST /policy/{resourceArn}/statements` (success 200)
- CLI: `aws lexv2-models create-resource-policy-statement`
- boto3: `create_resource_policy_statement` (client `lexv2-models`)
- IAM actions: `lex:CreateResourcePolicy`, `lex:UpdateResourcePolicy`, `lex:CreateResourcePolicyStatement`

Request (`CreateResourcePolicyStatementRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy is attached to. |
| `statementId` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the statement. The ID is the same as the `Sid` IAM property. The statement name must be unique within the policy. For more information, see [IAM JSON policy elements: Sid](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_sid.html). |
| `effect` | [Effect](shapes-2.md#effect) | body | yes |  | Determines whether the statement allows or denies access to the resource. |
| `principal` | list<[Principal](shapes-2.md#principal)> | body | yes |  | An IAM principal, such as an IAM user, IAM role, or Amazon Web Services services that is allowed or denied access to a resource. For more information, see [Amazon Web Services JSON policy elements: Principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html). |
| `action` | list<string> | body | yes |  | The Amazon Lex action that this policy either allows or denies. The action must apply to the resource type of the specified ARN. For more information, see [Actions, resources, and condition keys for Amazon Lex V2](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonlexv2.html). |
| `condition` | map<string, map<string, string>> | body | no | length 0..10 | Specifies a condition when the policy is in effect. If the principal of the policy is a service principal, you must provide two condition blocks, one with a SourceAccount global condition key and one with a SourceArn global condition key.<br>For more information, see [IAM JSON policy elements: Condition](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition.html). |
| `expectedRevisionId` | string | query `expectedRevisionId` | no | length 1..5; pattern `^[0-9]+$` | The identifier of the revision of the policy to edit. If this revision ID doesn't match the current revision ID, Amazon Lex throws an exception.<br>If you don't specify a revision, Amazon Lex overwrites the contents of the policy with the new values. |

Response (`CreateResourcePolicyStatementResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy is attached to. |
| `revisionId` | string | body | length 1..5; pattern `^[0-9]+$` | The current revision of the resource policy. Use the revision ID to make sure that you are updating the most current version of a resource policy when you add a policy statement to a resource, delete a resource, or update a resource. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateSlot`

- Creates a slot in an intent. A slot is a variable needed to fulfill an intent. For example, an `OrderPizza` intent might need slots for size, crust, and number of pizzas. For each slot, you define one or more utterances that Amazon Lex uses to elicit a response from the user.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/intents/{intentId}/slots` (success 200)
- CLI: `aws lexv2-models create-slot`
- boto3: `create_slot` (client `lexv2-models`)
- IAM actions: `lex:CreateSlot`

Request (`CreateSlotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `slotName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the slot. Slot names must be unique within the bot that contains the slot. |
| `description` | string | body | no | length 0..2000 | A description of the slot. Use this to help identify the slot in lists. |
| `slotTypeId` | string | body | no | length 1..25; pattern `^((AMAZON\.)[a-zA-Z_]+?\|[0-9a-zA-Z]+)$` | The unique identifier for the slot type associated with this slot. The slot type determines the values that can be entered into the slot. |
| `valueElicitationSetting` | [SlotValueElicitationSetting](shapes-3.md#slotvalueelicitationsetting) | body | yes |  | Specifies prompts that Amazon Lex sends to the user to elicit a response that provides the value for the slot. |
| `obfuscationSetting` | [ObfuscationSetting](shapes-2.md#obfuscationsetting) | body | no |  | Determines how slot values are used in Amazon CloudWatch logs. If the value of the `obfuscationSetting` parameter is `DefaultObfuscation`, slot values are obfuscated in the log output. If the value is `None`, the actual value is present in the log output.<br>The default is to obfuscate values in the CloudWatch logs. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the slot. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot associated with the slot. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale that the slot will be used in. The string must match one of the supported locales. All of the bots, intents, slot types used by the slot must have the same locale. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `intentId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the intent that contains the slot. |
| `multipleValuesSetting` | [MultipleValuesSetting](shapes-2.md#multiplevaluessetting) | body | no |  | Indicates whether the slot returns multiple values in one response. Multi-value slots are only available in the `en-US` locale. If you set this value to `true` in any other locale, Amazon Lex throws a `ValidationException`.<br>If the `multipleValuesSetting` is not set, the default value is `false`. |
| `subSlotSetting` | [SubSlotSetting](shapes-3.md#subslotsetting) | body | no |  | Specifications for the constituent sub slots and the expression for the composite slot. |

Response (`CreateSlotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `slotId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier associated with the slot. Use this to identify the slot when you update or delete it. |
| `slotName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name specified for the slot. |
| `description` | string | body | length 0..2000 | The description associated with the slot. |
| `slotTypeId` | string | body | length 1..25; pattern `^((AMAZON\.)[a-zA-Z_]+?\|[0-9a-zA-Z]+)$` | The unique identifier of the slot type associated with this slot. |
| `valueElicitationSetting` | [SlotValueElicitationSetting](shapes-3.md#slotvalueelicitationsetting) | body |  | The value elicitation settings specified for the slot. |
| `obfuscationSetting` | [ObfuscationSetting](shapes-2.md#obfuscationsetting) | body |  | Indicates whether the slot is configured to obfuscate values in Amazon CloudWatch logs. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot associated with the slot. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot associated with the slot. |
| `localeId` | string | body |  | The language and local specified for the slot. |
| `intentId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the intent associated with the slot. |
| `creationDateTime` | timestamp | body |  | The timestamp of the date and time that the slot was created. |
| `multipleValuesSetting` | [MultipleValuesSetting](shapes-2.md#multiplevaluessetting) | body |  | Indicates whether the slot returns multiple values in one response. |
| `subSlotSetting` | [SubSlotSetting](shapes-3.md#subslotsetting) | body |  | Specifications for the constituent sub slots and the expression for the composite slot. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateSlotType`

- Creates a custom slot type<br>To create a custom slot type, specify a name for the slot type and a set of enumeration values, the values that a slot of this type can assume.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/slottypes` (success 200)
- CLI: `aws lexv2-models create-slot-type`
- boto3: `create_slot_type` (client `lexv2-models`)
- IAM actions: `lex:CreateSlotType`

Request (`CreateSlotTypeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `slotTypeName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name for the slot. A slot type name must be unique within the intent. |
| `description` | string | body | no | length 0..2000 | A description of the slot type. Use the description to help identify the slot type in lists. |
| `slotTypeValues` | list<[SlotTypeValue](shapes-2.md#slottypevalue)> | body | no | length 1..10000 | A list of `SlotTypeValue` objects that defines the values that the slot type can take. Each value can have a list of synonyms, additional values that help train the machine learning model about the values that it resolves for a slot. |
| `valueSelectionSetting` | [SlotValueSelectionSetting](shapes-3.md#slotvalueselectionsetting) | body | no |  | Determines the strategy that Amazon Lex uses to select a value from the list of possible values. The field can be set to one of the following values:<br>- `ORIGINAL_VALUE` - Returns the value entered by the user, if the user value is similar to the slot value.<br>- `TOP_RESOLUTION` - If there is a resolution list for the slot, return the first value in the resolution list. If there is no resolution list, return null.<br>If you don't specify the `valueSelectionSetting` parameter, the default is `ORIGINAL_VALUE`. |
| `parentSlotTypeSignature` | string | body | no |  | The built-in slot type used as a parent of this slot type. When you define a parent slot type, the new slot type has the configuration of the parent slot type.<br>Only `AMAZON.AlphaNumeric` is supported. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with this slot type. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The identifier of the bot version associated with this slot type. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale that the slot type will be used in. The string must match one of the supported locales. All of the bots, intents, and slots used by the slot type must have the same locale. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `externalSourceSetting` | [ExternalSourceSetting](shapes-2.md#externalsourcesetting) | body | no |  | Sets the type of external information used to create the slot type. |
| `compositeSlotTypeSetting` | [CompositeSlotTypeSetting](shapes-3.md#compositeslottypesetting) | body | no |  | Specifications for a composite slot type. |

Response (`CreateSlotTypeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `slotTypeId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier assigned to the slot type. Use this to identify the slot type in the `UpdateSlotType` and `DeleteSlotType` operations. |
| `slotTypeName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name specified for the slot type. |
| `description` | string | body | length 0..2000 | The description specified for the slot type. |
| `slotTypeValues` | list<[SlotTypeValue](shapes-2.md#slottypevalue)> | body | length 1..10000 | The list of values that the slot type can assume. |
| `valueSelectionSetting` | [SlotValueSelectionSetting](shapes-3.md#slotvalueselectionsetting) | body |  | The strategy that Amazon Lex uses to select a value from the list of possible values. |
| `parentSlotTypeSignature` | string | body |  | The signature of the base slot type specified for the slot type. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot associated with the slot type. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot associated with the slot type. |
| `localeId` | string | body |  | The specified language and local specified for the slot type. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the slot type was created. |
| `externalSourceSetting` | [ExternalSourceSetting](shapes-2.md#externalsourcesetting) | body |  | The type of external information used to create the slot type. |
| `compositeSlotTypeSetting` | [CompositeSlotTypeSetting](shapes-3.md#compositeslottypesetting) | body |  | Specifications for a composite slot type. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateTestSetDiscrepancyReport`

- Create a report that describes the differences between the bot and the test set.
- HTTP: `POST /testsets/{testSetId}/testsetdiscrepancy` (success 202)
- CLI: `aws lexv2-models create-test-set-discrepancy-report`
- boto3: `create_test_set_discrepancy_report` (client `lexv2-models`)
- IAM actions: `lex:CreateTestSetDiscrepancyReport`

Request (`CreateTestSetDiscrepancyReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testSetId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The test set Id for the test set discrepancy report. |
| `target` | [TestSetDiscrepancyReportResourceTarget](shapes-3.md#testsetdiscrepancyreportresourcetarget) | body | yes |  | The target bot for the test set discrepancy report. |

Response (`CreateTestSetDiscrepancyReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testSetDiscrepancyReportId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test set discrepancy report to describe. |
| `creationDateTime` | timestamp | body |  | The creation date and time for the test set discrepancy report. |
| `testSetId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The test set Id for the test set discrepancy report. |
| `target` | [TestSetDiscrepancyReportResourceTarget](shapes-3.md#testsetdiscrepancyreportresourcetarget) | body |  | The target bot for the test set discrepancy report. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateUploadUrl`

- Gets a pre-signed S3 write URL that you use to upload the zip archive when importing a bot or a bot locale.
- HTTP: `POST /createuploadurl` (success 200)
- CLI: `aws lexv2-models create-upload-url`
- boto3: `create_upload_url` (client `lexv2-models`)
- IAM actions: `lex:CreateUploadUrl`

Request (`CreateUploadUrlRequest`):

(no members)

Response (`CreateUploadUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `importId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | An identifier for a unique import job. Use it when you call the [StartImport](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_StartImport.html) operation. |
| `uploadUrl` | string | body | length 1..1024 | A pre-signed S3 write URL. Upload the zip archive file that contains the definition of your bot or bot locale. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteBot`

- Deletes all versions of a bot, including the `Draft` version. To delete a specific version, use the `DeleteBotVersion` operation.<br>When you delete a bot, all of the resources contained in the bot are also deleted. Deleting a bot removes all locales, intents, slot, and slot types defined for the bot.<br>If a bot has an alias, the `DeleteBot` operation returns a `ResourceInUseException` exception. If you want to delete the bot and the alias, set the `skipResourceInUseCheck` parameter to `true`.
- HTTP: `DELETE /bots/{botId}` (success 202)
- CLI: `aws lexv2-models delete-bot`
- boto3: `delete_bot` (client `lexv2-models`)
- IAM actions: `lex:DeleteBot`, `lex:DeleteBotAlias`, `lex:DeleteBotChannel`, `lex:DeleteBotLocale`, `lex:DeleteBotVersion`, `lex:DeleteCustomVocabulary`, `lex:DeleteIntent`, `lex:DeleteResourcePolicy`, `lex:DeleteSlot`, `lex:DeleteSlotType`

Request (`DeleteBotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to delete. |
| `skipResourceInUseCheck` | boolean | query `skipResourceInUseCheck` | no | model default `false` | By default, Amazon Lex checks if any other resource, such as an alias or bot network, is using the bot version before it is deleted and throws a `ResourceInUseException` exception if the bot is being used by another resource. Set this parameter to `true` to skip this check and remove the bot even if it is being used by another resource. |

Response (`DeleteBotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that Amazon Lex is deleting. |
| `botStatus` | [BotStatus](shapes-1.md#botstatus) | body |  | The current status of the bot. The status is `Deleting` while the bot and its associated resources are being deleted. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteBotAlias`

- Deletes the specified bot alias.
- HTTP: `DELETE /bots/{botId}/botaliases/{botAliasId}` (success 202)
- CLI: `aws lexv2-models delete-bot-alias`
- boto3: `delete_bot_alias` (client `lexv2-models`)
- IAM actions: `lex:DeleteBotAlias`, `lex:DeleteResourcePolicy`

Request (`DeleteBotAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botAliasId` | string | uri | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the bot alias to delete. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot associated with the alias to delete. |
| `skipResourceInUseCheck` | boolean | query `skipResourceInUseCheck` | no | model default `false` | By default, Amazon Lex checks if any other resource, such as a bot network, is using the bot alias before it is deleted and throws a `ResourceInUseException` exception if the alias is being used by another resource. Set this parameter to `true` to skip this check and remove the alias even if it is being used by another resource. |

Response (`DeleteBotAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botAliasId` | string | body | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the bot alias to delete. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that contains the alias to delete. |
| `botAliasStatus` | [BotAliasStatus](shapes-1.md#botaliasstatus) | body |  | The current status of the alias. The status is `Deleting` while the alias is in the process of being deleted. Once the alias is deleted, it will no longer appear in the list of aliases returned by the `ListBotAliases` operation. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteBotAnalyzerRecommendation`

- Permanently deletes the recommendations and analysis results for a specific bot analysis request. This operation is provided for GDPR compliance and cannot be undone.<br>After deletion, the analysis results cannot be retrieved. The analysis request ID will still appear in the history list, but attempting to describe the recommendations will return a `ResourceNotFoundException`.
- HTTP: `DELETE /bots/{botId}/botanalyzer/{botAnalyzerRequestId}` (success 204)
- CLI: `aws lexv2-models delete-bot-analyzer-recommendation`
- boto3: `delete_bot_analyzer_recommendation` (client `lexv2-models`)
- IAM actions: `lex:DeleteBotAnalyzerRecommendation`

Request (`DeleteBotAnalyzerRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot. |
| `botAnalyzerRequestId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the analysis request whose recommendations should be deleted. |

Response (`DeleteBotAnalyzerRecommendationResponse`):

(no members)

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteBotLocale`

- Removes a locale from a bot.<br>When you delete a locale, all intents, slots, and slot types defined for the locale are also deleted.
- HTTP: `DELETE /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}` (success 202)
- CLI: `aws lexv2-models delete-bot-locale`
- boto3: `delete_bot_locale` (client `lexv2-models`)
- IAM actions: `lex:DeleteBotLocale`, `lex:DeleteCustomVocabulary`, `lex:DeleteIntent`, `lex:DeleteSlot`, `lex:DeleteSlotType`

Request (`DeleteBotLocaleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that contains the locale. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the locale. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale that will be deleted. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |

Response (`DeleteBotLocaleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contained the deleted locale. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot that contained the deleted locale. |
| `localeId` | string | body |  | The language and locale of the deleted locale. |
| `botLocaleStatus` | [BotLocaleStatus](shapes-1.md#botlocalestatus) | body |  | The status of deleting the bot locale. The locale first enters the `Deleting` status. Once the locale is deleted it no longer appears in the list of locales for the bot. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteBotReplica`

- The action to delete the replicated bot in the secondary region.
- HTTP: `DELETE /bots/{botId}/replicas/{replicaRegion}` (success 202)
- CLI: `aws lexv2-models delete-bot-replica`
- boto3: `delete_bot_replica` (client `lexv2-models`)
- IAM actions: `lex:DeleteBotReplica`

Request (`DeleteBotReplicaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique ID of the replicated bot to be deleted from the secondary region |
| `replicaRegion` | string | uri | yes | length 2..25 | The secondary region of the replicated bot that will be deleted. |

Response (`DeleteBotReplicaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique bot ID of the replicated bot generated. |
| `replicaRegion` | string | body | length 2..25 | The region of the replicated bot generated. |
| `botReplicaStatus` | [BotReplicaStatus](shapes-1.md#botreplicastatus) | body |  | The operational status of the replicated bot generated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteBotVersion`

- Deletes a specific version of a bot. To delete all versions of a bot, use the [DeleteBot](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DeleteBot.html) operation.
- HTTP: `DELETE /bots/{botId}/botversions/{botVersion}` (success 202)
- CLI: `aws lexv2-models delete-bot-version`
- boto3: `delete_bot_version` (client `lexv2-models`)
- IAM actions: `lex:DeleteBotVersion`

Request (`DeleteBotVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the version. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^[0-9]+$` | The version of the bot to delete. |
| `skipResourceInUseCheck` | boolean | query `skipResourceInUseCheck` | no | model default `false` | By default, Amazon Lex checks if any other resource, such as an alias or bot network, is using the bot version before it is deleted and throws a `ResourceInUseException` exception if the version is being used by another resource. Set this parameter to `true` to skip this check and remove the version even if it is being used by another resource. |

Response (`DeleteBotVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that is being deleted. |
| `botVersion` | string | body | length 1..5; pattern `^[0-9]+$` | The version of the bot that is being deleted. |
| `botStatus` | [BotStatus](shapes-1.md#botstatus) | body |  | The current status of the bot. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteCustomVocabulary`

- Removes a custom vocabulary from the specified locale in the specified bot.
- HTTP: `DELETE /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/customvocabulary` (success 202)
- CLI: `aws lexv2-models delete-custom-vocabulary`
- boto3: `delete_custom_vocabulary` (client `lexv2-models`)
- IAM actions: `lex:DeleteCustomVocabulary`

Request (`DeleteCustomVocabularyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot to remove the custom vocabulary from. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot to remove the custom vocabulary from. |
| `localeId` | string | uri | yes |  | The locale identifier for the locale that contains the custom vocabulary to remove. |

Response (`DeleteCustomVocabularyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that the custom vocabulary was removed from. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot that the custom vocabulary was removed from. |
| `localeId` | string | body |  | The locale identifier for the locale that the custom vocabulary was removed from. |
| `customVocabularyStatus` | [CustomVocabularyStatus](shapes-1.md#customvocabularystatus) | body |  | The status of removing the custom vocabulary. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteExport`

- Removes a previous export and the associated files stored in an S3 bucket.
- HTTP: `DELETE /exports/{exportId}` (success 202)
- CLI: `aws lexv2-models delete-export`
- boto3: `delete_export` (client `lexv2-models`)
- IAM actions: `lex:DeleteExport`

Request (`DeleteExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `exportId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the export to delete. |

Response (`DeleteExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `exportId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the deleted export. |
| `exportStatus` | [ExportStatus](shapes-2.md#exportstatus) | body |  | The current status of the deletion. When the deletion is complete, the export will no longer be returned by the [ListExports](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListExports.html) operation and calls to the [DescribeExport](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DescribeExport.html) operation with the export identifier will fail. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteImport`

- Removes a previous import and the associated file stored in an S3 bucket.
- HTTP: `DELETE /imports/{importId}` (success 202)
- CLI: `aws lexv2-models delete-import`
- boto3: `delete_import` (client `lexv2-models`)
- IAM actions: `lex:DeleteImport`

Request (`DeleteImportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `importId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the import to delete. |

Response (`DeleteImportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `importId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the deleted import. |
| `importStatus` | [ImportStatus](shapes-2.md#importstatus) | body |  | The current status of the deletion. When the deletion is complete, the import will no longer be returned by the [ListImports](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListImports.html) operation and calls to the [DescribeImport](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DescribeImport.html) operation with the import identifier will fail. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteIntent`

- Removes the specified intent.<br>Deleting an intent also deletes the slots associated with the intent.
- HTTP: `DELETE /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/intents/{intentId}` (success 204)
- CLI: `aws lexv2-models delete-intent`
- boto3: `delete_intent` (client `lexv2-models`)
- IAM actions: `lex:DeleteIntent`

Request (`DeleteIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `intentId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the intent to delete. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the intent. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot associated with the intent. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale where the bot will be deleted. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteResourcePolicy`

- Removes an existing policy from a bot or bot alias. If the resource doesn't have a policy attached, Amazon Lex returns an exception.
- HTTP: `DELETE /policy/{resourceArn}` (success 204)
- CLI: `aws lexv2-models delete-resource-policy`
- boto3: `delete_resource_policy` (client `lexv2-models`)
- IAM actions: `lex:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that has the resource policy attached. |
| `expectedRevisionId` | string | query `expectedRevisionId` | no | length 1..5; pattern `^[0-9]+$` | The identifier of the revision to edit. If this ID doesn't match the current revision number, Amazon Lex returns an exception<br>If you don't specify a revision ID, Amazon Lex will delete the current policy. |

Response (`DeleteResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy was deleted from. |
| `revisionId` | string | body | length 1..5; pattern `^[0-9]+$` | The current revision of the resource policy. Use the revision ID to make sure that you are updating the most current version of a resource policy when you add a policy statement to a resource, delete a resource, or update a resource. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception)

### `DeleteResourcePolicyStatement`

- Deletes a policy statement from a resource policy. If you delete the last statement from a policy, the policy is deleted. If you specify a statement ID that doesn't exist in the policy, or if the bot or bot alias doesn't have a policy attached, Amazon Lex returns an exception.<br>You need to add the `DeleteResourcePolicy` or `UpdateResourcePolicy` action to the bot role in order to call the API.
- HTTP: `DELETE /policy/{resourceArn}/statements/{statementId}` (success 204)
- CLI: `aws lexv2-models delete-resource-policy-statement`
- boto3: `delete_resource_policy_statement` (client `lexv2-models`)
- IAM actions: `lex:DeleteResourcePolicy`, `lex:UpdateResourcePolicy`, `lex:DeleteResourcePolicyStatement`

Request (`DeleteResourcePolicyStatementRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy is attached to. |
| `statementId` | string | uri | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the statement (SID) to delete from the policy. |
| `expectedRevisionId` | string | query `expectedRevisionId` | no | length 1..5; pattern `^[0-9]+$` | The identifier of the revision of the policy to delete the statement from. If this revision ID doesn't match the current revision ID, Amazon Lex throws an exception.<br>If you don't specify a revision, Amazon Lex removes the current contents of the statement. |

Response (`DeleteResourcePolicyStatementResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy statement was removed from. |
| `revisionId` | string | body | length 1..5; pattern `^[0-9]+$` | The current revision of the resource policy. Use the revision ID to make sure that you are updating the most current version of a resource policy when you add a policy statement to a resource, delete a resource, or update a resource. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception)

### `DeleteSlot`

- Deletes the specified slot from an intent.
- HTTP: `DELETE /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/intents/{intentId}/slots/{slotId}` (success 204)
- CLI: `aws lexv2-models delete-slot`
- boto3: `delete_slot` (client `lexv2-models`)
- IAM actions: `lex:DeleteSlot`

Request (`DeleteSlotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `slotId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the slot to delete. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the slot to delete. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot associated with the slot to delete. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale that the slot will be deleted from. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `intentId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the intent associated with the slot. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteSlotType`

- Deletes a slot type from a bot locale.<br>If a slot is using the slot type, Amazon Lex throws a `ResourceInUseException` exception. To avoid the exception, set the `skipResourceInUseCheck` parameter to `true`.
- HTTP: `DELETE /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/slottypes/{slotTypeId}` (success 204)
- CLI: `aws lexv2-models delete-slot-type`
- boto3: `delete_slot_type` (client `lexv2-models`)
- IAM actions: `lex:DeleteSlotType`

Request (`DeleteSlotTypeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `slotTypeId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the slot type to delete. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the slot type. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot associated with the slot type. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale that the slot type will be deleted from. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `skipResourceInUseCheck` | boolean | query `skipResourceInUseCheck` | no | model default `false` | By default, the `DeleteSlotType` operations throws a `ResourceInUseException` exception if you try to delete a slot type used by a slot. Set the `skipResourceInUseCheck` parameter to `true` to skip this check and remove the slot type even if a slot uses it. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteTestSet`

- The action to delete the selected test set.
- HTTP: `DELETE /testsets/{testSetId}` (success 204)
- CLI: `aws lexv2-models delete-test-set`
- boto3: `delete_test_set` (client `lexv2-models`)
- IAM actions: `lex:DeleteTestSet`
- Idempotent

Request (`DeleteTestSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testSetId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The test set Id of the test set to be deleted. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteUtterances`

- Deletes stored utterances.<br>Amazon Lex stores the utterances that users send to your bot. Utterances are stored for 15 days for use with the [ListAggregatedUtterances](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListAggregatedUtterances.html) operation, and then stored indefinitely for use in improving the ability of your bot to respond to user input..<br>Use the `DeleteUtterances` operation to manually delete utterances for a specific session. When you use the `DeleteUtterances` operation, utterances stored for improving your bot's ability to respond to user input are deleted immediately. Utterances stored for use with the `ListAggregatedUtterances` operation are deleted after 15 days.
- HTTP: `DELETE /bots/{botId}/utterances` (success 204)
- CLI: `aws lexv2-models delete-utterances`
- boto3: `delete_utterances` (client `lexv2-models`)
- IAM actions: `lex:DeleteUtterances`

Request (`DeleteUtterancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that contains the utterances. |
| `localeId` | string | query `localeId` | no |  | The identifier of the language and locale where the utterances were collected. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `sessionId` | string | query `sessionId` | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the session with the user. The ID is returned in the response from the [RecognizeText](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_runtime_RecognizeText.html) and [RecognizeUtterance](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_runtime_RecognizeUtterance.html) operations. |

Response (`DeleteUtterancesResponse`):

(no members)

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeBot`

- Provides metadata information about a bot.
- HTTP: `GET /bots/{botId}` (success 200)
- CLI: `aws lexv2-models describe-bot`
- boto3: `describe_bot` (client `lexv2-models`)
- IAM actions: `lex:DescribeBot`, `lex:DescribeBotAlias`, `lex:DescribeBotVersion`

Request (`DescribeBotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot to describe. |

Response (`DescribeBotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot. |
| `botName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the bot. |
| `description` | string | body | length 0..2000 | The description of the bot. |
| `roleArn` | string | body | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The Amazon Resource Name (ARN) of an IAM role that has permission to access the bot. |
| `dataPrivacy` | [DataPrivacy](shapes-1.md#dataprivacy) | body |  | Settings for managing data privacy of the bot and its conversations with users. |
| `idleSessionTTLInSeconds` | integer | body | range 60..86400 | The maximum time in seconds that Amazon Lex retains the data gathered in a conversation. |
| `botStatus` | [BotStatus](shapes-1.md#botstatus) | body |  | The current status of the bot. When the status is `Available` the bot is ready to be used in conversations with users. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the bot was created. |
| `lastUpdatedDateTime` | timestamp | body |  | A timestamp of the date and time that the bot was last updated. |
| `botType` | [BotType](shapes-1.md#bottype) | body |  | The type of the bot that was described. |
| `botMembers` | list<[BotMember](shapes-1.md#botmember)> | body | length 0..10 | The list of bots in the network that was described. |
| `failureReasons` | list<string> | body |  | If the `botStatus` is `Failed`, this contains a list of reasons that the bot couldn't be built. |
| `errorLogSettings` | [ErrorLogSettings](shapes-2.md#errorlogsettings) | body |  | Contains the configuration for error logging that specifies where and how bot errors are recorded, including destinations like CloudWatch Logs. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeBotAlias`

- Get information about a specific bot alias.
- HTTP: `GET /bots/{botId}/botaliases/{botAliasId}` (success 200)
- CLI: `aws lexv2-models describe-bot-alias`
- boto3: `describe_bot_alias` (client `lexv2-models`)
- IAM actions: `lex:DescribeBotAlias`

Request (`DescribeBotAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botAliasId` | string | uri | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The identifier of the bot alias to describe. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the bot alias to describe. |

Response (`DescribeBotAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botAliasId` | string | body | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The identifier of the bot alias. |
| `botAliasName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the bot alias. |
| `description` | string | body | length 0..2000 | The description of the bot alias. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot associated with the bot alias. |
| `botAliasLocaleSettings` | map<string, [BotAliasLocaleSettings](shapes-2.md#botaliaslocalesettings)> | body | length 1.. | The locale settings that are unique to the alias. |
| `conversationLogSettings` | [ConversationLogSettings](shapes-3.md#conversationlogsettings) | body |  | Specifics of how Amazon Lex logs text and audio conversations with the bot associated with the alias. |
| `sentimentAnalysisSettings` | [SentimentAnalysisSettings](shapes-2.md#sentimentanalysissettings) | body |  |  |
| `botAliasHistoryEvents` | list<[BotAliasHistoryEvent](shapes-1.md#botaliashistoryevent)> | body |  | A list of events that affect a bot alias. For example, an event is recorded when the version that the alias points to changes. |
| `botAliasStatus` | [BotAliasStatus](shapes-1.md#botaliasstatus) | body |  | The current status of the alias. When the alias is `Available`, the alias is ready for use with your bot. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the bot alias. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the alias was created. |
| `lastUpdatedDateTime` | timestamp | body |  | A timestamp of the date and time that the alias was last updated. |
| `parentBotNetworks` | list<[ParentBotNetwork](shapes-2.md#parentbotnetwork)> | body | length 0..30 | A list of the networks to which the bot alias you described belongs. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeBotAnalyzerRecommendation`

- Retrieves the analysis results and recommendations for bot optimization. The analysis must be in `Available` status before recommendations can be retrieved.<br>Recommendations are returned with pagination support. Each recommendation includes the issue location, priority level, detailed description, and proposed fix.
- HTTP: `POST /bots/{botId}/botanalyzer/describe/{botAnalyzerRequestId}` (success 200)
- CLI: `aws lexv2-models describe-bot-analyzer-recommendation`
- boto3: `describe_bot_analyzer_recommendation` (client `lexv2-models`)
- IAM actions: `lex:DescribeBotAnalyzerRecommendation`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `botAnalyzerRecommendationList`, pageSize `maxResults`

Request (`DescribeBotAnalyzerRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot. |
| `botAnalyzerRequestId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the analysis request. |
| `nextToken` | string | body | no |  | If the response from a previous request was truncated, the `nextToken` value is used to retrieve the next page of recommendations. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of recommendations to return in the response. The default is 5. |

Response (`DescribeBotAnalyzerRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot that was analyzed. |
| `localeId` | string | body |  | The locale identifier of the bot locale that was analyzed. |
| `botAnalyzerStatus` | [BotAnalyzerStatus](shapes-1.md#botanalyzerstatus) | body |  | The current status of the analysis.<br>Valid Values: `Processing \| Available \| Failed \| Stopping \| Stopped` |
| `creationDateTime` | timestamp | body |  | The date and time when the analysis was initiated. |
| `botAnalyzerRecommendationList` | list<[BotAnalyzerRecommendation](shapes-2.md#botanalyzerrecommendation)> | body |  | A list of recommendations for optimizing your bot configuration. Each recommendation includes the issue location, priority, description, and proposed fix. |
| `nextToken` | string | body |  | If the response is truncated, this token can be used in a subsequent request to retrieve the next page of recommendations. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeBotLocale`

- Describes the settings that a bot has for a specific locale.
- HTTP: `GET /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}` (success 200)
- CLI: `aws lexv2-models describe-bot-locale`
- boto3: `describe_bot_locale` (client `lexv2-models`)
- IAM actions: `lex:DescribeBotLocale`

Request (`DescribeBotLocaleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the locale. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot associated with the locale. |
| `localeId` | string | uri | yes |  | The unique identifier of the locale to describe. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |

Response (`DescribeBotLocaleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the locale. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot associated with the locale. |
| `localeId` | string | body |  | The unique identifier of the described locale. |
| `localeName` | string | body |  | The name of the locale. |
| `description` | string | body | length 0..2000 | The description of the locale. |
| `nluIntentConfidenceThreshold` | double | body | range 0..1 | The confidence threshold where Amazon Lex inserts the `AMAZON.FallbackIntent` and `AMAZON.KendraSearchIntent` intents in the list of possible intents for an utterance. |
| `voiceSettings` | [VoiceSettings](shapes-3.md#voicesettings) | body |  | The Amazon Polly voice Amazon Lex uses for voice interaction with the user. |
| `unifiedSpeechSettings` | [UnifiedSpeechSettings](shapes-3.md#unifiedspeechsettings) | body |  | The unified speech settings configured for the bot locale. |
| `audioFillerSettings` | [AudioFillerSettings](shapes-1.md#audiofillersettings) | body |  | The audio filler settings configured for the bot locale. |
| `speechRecognitionSettings` | [SpeechRecognitionSettings](shapes-3.md#speechrecognitionsettings) | body |  | The speech-to-text settings configured for the bot locale. |
| `intentsCount` | integer | body |  | The number of intents defined for the locale. |
| `slotTypesCount` | integer | body |  | The number of slot types defined for the locale. |
| `botLocaleStatus` | [BotLocaleStatus](shapes-1.md#botlocalestatus) | body |  | The status of the bot. If the status is `Failed`, the reasons for the failure are listed in the `failureReasons` field. |
| `failureReasons` | list<string> | body |  | if `botLocaleStatus` is `Failed`, Amazon Lex explains why it failed to build the bot. |
| `creationDateTime` | timestamp | body |  | The date and time that the locale was created. |
| `lastUpdatedDateTime` | timestamp | body |  | The date and time that the locale was last updated. |
| `lastBuildSubmittedDateTime` | timestamp | body |  | The date and time that the locale was last submitted for building. |
| `botLocaleHistoryEvents` | list<[BotLocaleHistoryEvent](shapes-1.md#botlocalehistoryevent)> | body |  | History of changes, such as when a locale is used in an alias, that have taken place for the locale. |
| `recommendedActions` | list<string> | body |  | Recommended actions to take to resolve an error in the `failureReasons` field. |
| `generativeAISettings` | [GenerativeAISettings](shapes-2.md#generativeaisettings) | body |  | Contains settings for Amazon Bedrock's generative AI features for your bot locale. |
| `speechDetectionSensitivity` | [SpeechDetectionSensitivity](shapes-3.md#speechdetectionsensitivity) | body |  | The sensitivity level for voice activity detection (VAD) configured for the bot locale. |
| `speakerDiarizationSettings` | [SpeakerDiarizationSettings](shapes-3.md#speakerdiarizationsettings) | body |  | The speaker diarization settings configured for the bot locale. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeBotRecommendation`

- Provides metadata information about a bot recommendation. This information will enable you to get a description on the request inputs, to download associated transcripts after processing is complete, and to download intents and slot-types generated by the bot recommendation.
- HTTP: `GET /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/botrecommendations/{botRecommendationId}` (success 200)
- CLI: `aws lexv2-models describe-bot-recommendation`
- boto3: `describe_bot_recommendation` (client `lexv2-models`)
- IAM actions: `lex:DescribeBotRecommendation`

Request (`DescribeBotRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot associated with the bot recommendation. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot associated with the bot recommendation. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the bot recommendation to describe. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `botRecommendationId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot recommendation to describe. |

Response (`DescribeBotRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the bot recommendation. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot associated with the bot recommendation. |
| `localeId` | string | body |  | The identifier of the language and locale of the bot recommendation to describe. |
| `botRecommendationStatus` | [BotRecommendationStatus](shapes-1.md#botrecommendationstatus) | body |  | The status of the bot recommendation. If the status is Failed, then the reasons for the failure are listed in the failureReasons field. |
| `botRecommendationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot recommendation being described. |
| `failureReasons` | list<string> | body |  | If botRecommendationStatus is Failed, Amazon Lex explains why. |
| `creationDateTime` | timestamp | body |  | The date and time that the bot recommendation was created. |
| `lastUpdatedDateTime` | timestamp | body |  | The date and time that the bot recommendation was last updated. |
| `transcriptSourceSetting` | [TranscriptSourceSetting](shapes-3.md#transcriptsourcesetting) | body |  | The object representing the Amazon S3 bucket containing the transcript, as well as the associated metadata. |
| `encryptionSetting` | [EncryptionSetting](shapes-2.md#encryptionsetting) | body |  | The object representing the passwords that were used to encrypt the data related to the bot recommendation results, as well as the KMS key ARN used to encrypt the associated metadata. |
| `botRecommendationResults` | [BotRecommendationResults](shapes-2.md#botrecommendationresults) | body |  | The object representing the URL of the bot definition, the URL of the associated transcript and a statistical summary of the bot recommendation results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeBotReplica`

- Monitors the bot replication status through the UI console.
- HTTP: `GET /bots/{botId}/replicas/{replicaRegion}` (success 200)
- CLI: `aws lexv2-models describe-bot-replica`
- boto3: `describe_bot_replica` (client `lexv2-models`)
- IAM actions: `lex:DescribeBotAlias`, `lex:DescribeBotReplica`, `lex:DescribeBotVersion`

Request (`DescribeBotReplicaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The request for the unique bot ID of the replicated bot being monitored. |
| `replicaRegion` | string | uri | yes | length 2..25 | The request for the region of the replicated bot being monitored. |

Response (`DescribeBotReplicaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique bot ID of the replicated bot being monitored. |
| `replicaRegion` | string | body | length 2..25 | The region of the replicated bot being monitored. |
| `sourceRegion` | string | body | length 2..25 | The source region of the replicated bot being monitored. |
| `creationDateTime` | timestamp | body |  | The creation date and time of the replicated bot being monitored. |
| `botReplicaStatus` | [BotReplicaStatus](shapes-1.md#botreplicastatus) | body |  | The operational status of the replicated bot being monitored. |
| `failureReasons` | list<string> | body |  | The failure reasons the bot being monitored failed to replicate. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeBotResourceGeneration`

- Returns information about a request to generate a bot through natural language description, made through the `StartBotResource` API. Use the `generatedBotLocaleUrl` to retrieve the Amazon S3 object containing the bot locale configuration. You can then modify and import this configuration.
- HTTP: `GET /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/generations/{generationId}` (success 200)
- CLI: `aws lexv2-models describe-bot-resource-generation`
- boto3: `describe_bot_resource_generation` (client `lexv2-models`)
- IAM actions: `lex:DescribeBotResourceGeneration`

Request (`DescribeBotResourceGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot for which to return the generation details. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot for which to return the generation details. |
| `localeId` | string | uri | yes |  | The locale of the bot for which to return the generation details. |
| `generationId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the generation request for which to return the generation details. |

Response (`DescribeBotResourceGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot for which the generation request was made. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot for which the generation request was made. |
| `localeId` | string | body |  | The locale of the bot for which the generation request was made. |
| `generationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The generation ID for which to return the generation details. |
| `failureReasons` | list<string> | body |  | A list of reasons why the generation of bot resources through natural language description failed. |
| `generationStatus` | [GenerationStatus](shapes-2.md#generationstatus) | body |  | The status of the generation request. |
| `generationInputPrompt` | string | body | length 100..2000 | The prompt used in the generation request. |
| `generatedBotLocaleUrl` | string | body | length 1..1024 | The Amazon S3 location of the generated bot locale configuration. |
| `creationDateTime` | timestamp | body |  | The date and time at which the item was generated. |
| `modelArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model\/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}$` | The ARN of the model used to generate the bot resources. |
| `lastUpdatedDateTime` | timestamp | body |  | The date and time at which the generated item was updated. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeBotVersion`

- Provides metadata about a version of a bot.
- HTTP: `GET /bots/{botId}/botversions/{botVersion}` (success 200)
- CLI: `aws lexv2-models describe-bot-version`
- boto3: `describe_bot_version` (client `lexv2-models`)
- IAM actions: `lex:DescribeBotAlias`, `lex:DescribeBotVersion`

Request (`DescribeBotVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot containing the version to return metadata for. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^[0-9]+$` | The version of the bot to return metadata for. |

Response (`DescribeBotVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the version. |
| `botName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the bot that contains the version. |
| `botVersion` | string | body | length 1..5; pattern `^[0-9]+$` | The version of the bot that was described. |
| `description` | string | body | length 0..2000 | The description specified for the bot. |
| `roleArn` | string | body | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The Amazon Resource Name (ARN) of an IAM role that has permission to access the bot version. |
| `dataPrivacy` | [DataPrivacy](shapes-1.md#dataprivacy) | body |  | Data privacy settings for the bot version. |
| `idleSessionTTLInSeconds` | integer | body | range 60..86400 | The number of seconds that a session with the bot remains active before it is discarded by Amazon Lex. |
| `botStatus` | [BotStatus](shapes-1.md#botstatus) | body |  | The current status of the bot. When the status is `Available`, the bot version is ready for use. |
| `failureReasons` | list<string> | body |  | If the `botStatus` is `Failed`, this contains a list of reasons that the version couldn't be built. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the bot version was created. |
| `parentBotNetworks` | list<[ParentBotNetwork](shapes-2.md#parentbotnetwork)> | body | length 0..30 | A list of the networks to which the bot version you described belongs. |
| `botType` | [BotType](shapes-1.md#bottype) | body |  | The type of the bot in the version that was described. |
| `botMembers` | list<[BotMember](shapes-1.md#botmember)> | body | length 0..10 | The members of bot network in the version that was described. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeCustomVocabularyMetadata`

- Provides metadata information about a custom vocabulary.
- HTTP: `GET /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/customvocabulary/DEFAULT/metadata` (success 200)
- CLI: `aws lexv2-models describe-custom-vocabulary-metadata`
- boto3: `describe_custom_vocabulary_metadata` (client `lexv2-models`)
- IAM actions: `lex:DescribeCustomVocabularyMetadata`

Request (`DescribeCustomVocabularyMetadataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that contains the custom vocabulary. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The bot version of the bot to return metadata for. |
| `localeId` | string | uri | yes |  | The locale to return the custom vocabulary information for. The locale must be `en_GB`. |

Response (`DescribeCustomVocabularyMetadataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the custom vocabulary. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that contains the custom vocabulary to describe. |
| `localeId` | string | body |  | The locale that contains the custom vocabulary to describe. |
| `customVocabularyStatus` | [CustomVocabularyStatus](shapes-1.md#customvocabularystatus) | body |  | The status of the custom vocabulary. If the status is `Ready` the custom vocabulary is ready to use. |
| `creationDateTime` | timestamp | body |  | The date and time that the custom vocabulary was created. |
| `lastUpdatedDateTime` | timestamp | body |  | The date and time that the custom vocabulary was last updated. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeExport`

- Gets information about a specific export.
- HTTP: `GET /exports/{exportId}` (success 200)
- CLI: `aws lexv2-models describe-export`
- boto3: `describe_export` (client `lexv2-models`)
- IAM actions: `lex:DescribeBot`, `lex:DescribeBotLocale`, `lex:DescribeCustomVocabulary`, `lex:DescribeExport`, `lex:DescribeIntent`, `lex:DescribeSlot`, `lex:DescribeSlotType`, `lex:DescribeTestSet`, `lex:ListBotLocales`, `lex:ListIntents`, `lex:ListSlots`, `lex:ListSlotTypes`

Request (`DescribeExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `exportId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the export to describe. |

Response (`DescribeExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `exportId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the described export. |
| `resourceSpecification` | [ExportResourceSpecification](shapes-3.md#exportresourcespecification) | body |  | The bot, bot ID, and optional locale ID of the exported bot or bot locale. |
| `fileFormat` | [ImportExportFileFormat](shapes-2.md#importexportfileformat) | body |  | The file format used in the files that describe the resource. |
| `exportStatus` | [ExportStatus](shapes-2.md#exportstatus) | body |  | The status of the export. When the status is `Complete` the export archive file is available for download. |
| `failureReasons` | list<string> | body |  | If the `exportStatus` is failed, contains one or more reasons why the export could not be completed. |
| `downloadUrl` | string | body | length 1..1024 | A pre-signed S3 URL that points to the bot or bot locale archive. The URL is only available for 5 minutes after calling the `DescribeExport` operation. |
| `creationDateTime` | timestamp | body |  | The date and time that the export was created. |
| `lastUpdatedDateTime` | timestamp | body |  | The last date and time that the export was updated. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeImport`

- Gets information about a specific import.
- HTTP: `GET /imports/{importId}` (success 200)
- CLI: `aws lexv2-models describe-import`
- boto3: `describe_import` (client `lexv2-models`)
- IAM actions: `lex:DescribeImport`

Request (`DescribeImportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `importId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the import to describe. |

Response (`DescribeImportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `importId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the described import. |
| `resourceSpecification` | [ImportResourceSpecification](shapes-3.md#importresourcespecification) | body |  | The specifications of the imported bot, bot locale, or custom vocabulary. |
| `importedResourceId` | string | body | length 5..10; pattern `^([0-9a-zA-Z_])+$` | The unique identifier that Amazon Lex assigned to the resource created by the import. |
| `importedResourceName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the imported resource. |
| `mergeStrategy` | [MergeStrategy](shapes-2.md#mergestrategy) | body |  | The strategy used when there was a name conflict between the imported resource and an existing resource. When the merge strategy is `FailOnConflict` existing resources are not overwritten and the import fails. |
| `importStatus` | [ImportStatus](shapes-2.md#importstatus) | body |  | The status of the import process. When the status is `Completed` the resource is imported and ready for use. |
| `failureReasons` | list<string> | body |  | If the `importStatus` field is `Failed`, this provides one or more reasons for the failure. |
| `creationDateTime` | timestamp | body |  | The date and time that the import was created. |
| `lastUpdatedDateTime` | timestamp | body |  | The date and time that the import was last updated. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeIntent`

- Returns metadata about an intent.
- HTTP: `GET /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/intents/{intentId}` (success 200)
- CLI: `aws lexv2-models describe-intent`
- boto3: `describe_intent` (client `lexv2-models`)
- IAM actions: `lex:DescribeIntent`

Request (`DescribeIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `intentId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the intent to describe. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the intent. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot associated with the intent. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the intent to describe. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |

Response (`DescribeIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `intentId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier assigned to the intent when it was created. |
| `intentName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name specified for the intent. |
| `intentDisplayName` | string | body | length 1..100 | The display name specified for the intent. |
| `description` | string | body | length 0..2000 | The description of the intent. |
| `parentIntentSignature` | string | body |  | The identifier of the built-in intent that this intent is derived from, if any. |
| `sampleUtterances` | list<[SampleUtterance](shapes-2.md#sampleutterance)> | body |  | User utterances that trigger this intent. |
| `dialogCodeHook` | [DialogCodeHookSettings](shapes-2.md#dialogcodehooksettings) | body |  | The Lambda function called during each turn of a conversation with the intent. |
| `fulfillmentCodeHook` | [FulfillmentCodeHookSettings](shapes-2.md#fulfillmentcodehooksettings) | body |  | The Lambda function called when the intent is complete and ready for fulfillment. |
| `slotPriorities` | list<[SlotPriority](shapes-2.md#slotpriority)> | body |  | The list that determines the priority that slots should be elicited from the user. |
| `intentConfirmationSetting` | [IntentConfirmationSetting](shapes-3.md#intentconfirmationsetting) | body |  | Prompts that Amazon Lex sends to the user to confirm completion of an intent. |
| `intentClosingSetting` | [IntentClosingSetting](shapes-2.md#intentclosingsetting) | body |  | The response that Amazon Lex sends to when the intent is closed. |
| `inputContexts` | list<[InputContext](shapes-2.md#inputcontext)> | body | length 0..5 | A list of contexts that must be active for the intent to be considered for sending to the user. |
| `outputContexts` | list<[OutputContext](shapes-2.md#outputcontext)> | body | length 0..10 | A list of contexts that are activated when the intent is fulfilled. |
| `kendraConfiguration` | [KendraConfiguration](shapes-2.md#kendraconfiguration) | body |  | Configuration information required to use the `AMAZON.KendraSearchIntent` intent. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the intent. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot associated with the intent. |
| `localeId` | string | body |  | The language and locale specified for the intent. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the intent was created. |
| `lastUpdatedDateTime` | timestamp | body |  | A timestamp of the date and time that the intent was last updated. |
| `initialResponseSetting` | [InitialResponseSetting](shapes-2.md#initialresponsesetting) | body |  | Configuration setting for a response sent to the user before Amazon Lex starts eliciting slots. |
| `qnAIntentConfiguration` | [QnAIntentConfiguration](shapes-2.md#qnaintentconfiguration) | body |  | Details about the configuration of the built-in `Amazon.QnAIntent`. |
| `qInConnectIntentConfiguration` | [QInConnectIntentConfiguration](shapes-2.md#qinconnectintentconfiguration) | body |  | Qinconnect intent configuration details for the describe intent response. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeResourcePolicy`

- Gets the resource policy and policy revision for a bot or bot alias.
- HTTP: `GET /policy/{resourceArn}` (success 200)
- CLI: `aws lexv2-models describe-resource-policy`
- boto3: `describe_resource_policy` (client `lexv2-models`)
- IAM actions: `lex:DescribeResourcePolicy`

Request (`DescribeResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy is attached to. |

Response (`DescribeResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy is attached to. |
| `policy` | string | body | length 2.. | The JSON structure that contains the resource policy. For more information about the contents of a JSON policy document, see [IAM JSON policy reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html). |
| `revisionId` | string | body | length 1..5; pattern `^[0-9]+$` | The current revision of the resource policy. Use the revision ID to make sure that you are updating the most current version of a resource policy when you add a policy statement to a resource, delete a resource, or update a resource. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception)

### `DescribeSlot`

- Gets metadata information about a slot.
- HTTP: `GET /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/intents/{intentId}/slots/{slotId}` (success 200)
- CLI: `aws lexv2-models describe-slot`
- boto3: `describe_slot` (client `lexv2-models`)
- IAM actions: `lex:DescribeSlot`

Request (`DescribeSlotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `slotId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier for the slot. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the slot. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot associated with the slot. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the slot to describe. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `intentId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the intent that contains the slot. |

Response (`DescribeSlotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `slotId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier generated for the slot. |
| `slotName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name specified for the slot. |
| `description` | string | body | length 0..2000 | The description specified for the slot. |
| `slotTypeId` | string | body | length 1..25; pattern `^((AMAZON\.)[a-zA-Z_]+?\|[0-9a-zA-Z]+)$` | The identifier of the slot type that determines the values entered into the slot. |
| `valueElicitationSetting` | [SlotValueElicitationSetting](shapes-3.md#slotvalueelicitationsetting) | body |  | Prompts that Amazon Lex uses to elicit a value for the slot. |
| `obfuscationSetting` | [ObfuscationSetting](shapes-2.md#obfuscationsetting) | body |  | Whether slot values are shown in Amazon CloudWatch logs. If the value is `None`, the actual value of the slot is shown in logs. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the slot. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot associated with the slot. |
| `localeId` | string | body |  | The language and locale specified for the slot. |
| `intentId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the intent associated with the slot. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the slot was created. |
| `lastUpdatedDateTime` | timestamp | body |  | A timestamp of the date and time that the slot was last updated. |
| `multipleValuesSetting` | [MultipleValuesSetting](shapes-2.md#multiplevaluessetting) | body |  | Indicates whether the slot accepts multiple values in a single utterance.<br>If the `multipleValuesSetting` is not set, the default value is `false`. |
| `subSlotSetting` | [SubSlotSetting](shapes-3.md#subslotsetting) | body |  | Specifications for the constituent sub slots and the expression for the composite slot. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateResourcePolicyStatement`: `lex:CreateResourcePolicyStatement` (linked to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateResourcePolicyStatement.html) | `DeleteResourcePolicyStatement`: `lex:DeleteResourcePolicyStatement` (linked to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DeleteResourcePolicyStatement.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lexv2-models/2020-08-07/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

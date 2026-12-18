---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json
---

# Amazon Lex Model Building V2 operations (lex-models-v2) (part 3/3)

## Signature / Usage

Operations of `lex-models-v2` (sdkId `Lex Models V2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `StopBotRecommendation`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/botrecommendations/{botRecommendationId}/stopbotrecommendation HTTP/1.1
```

## Options / Props

### `StopBotRecommendation`

- Stop an already running Bot Recommendation request.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/botrecommendations/{botRecommendationId}/stopbotrecommendation` (success 202)
- CLI: `aws lexv2-models stop-bot-recommendation`
- boto3: `stop_bot_recommendation` (client `lexv2-models`)
- IAM actions: `lex:StopBotRecommendation`

Request (`StopBotRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot containing the bot recommendation to be stopped. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot containing the bot recommendation. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the bot recommendation to stop. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) |
| `botRecommendationId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot recommendation to be stopped. |

Response (`StopBotRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot containing the bot recommendation that is being stopped. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot containing the recommendation that is being stopped. |
| `localeId` | string | body |  | The identifier of the language and locale of the bot response to stop. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) |
| `botRecommendationStatus` | [BotRecommendationStatus](shapes-1.md#botrecommendationstatus) | body |  | The status of the bot recommendation. If the status is Failed, then the reasons for the failure are listed in the failureReasons field. |
| `botRecommendationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot recommendation that is being stopped. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `TagResource`

- Adds the specified tags to the specified resource. If a tag key already exists, the existing value is replaced with the new value.
- HTTP: `POST /tags/{resourceARN}` (success 200)
- CLI: `aws lexv2-models tag-resource`
- boto3: `tag_resource` (client `lexv2-models`)
- IAM actions: `lex:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the bot, bot alias, or bot channel to tag. |
| `tags` | map<string, string> | body | yes | length 0..200 | A list of tag keys to add to the resource. If a tag key already exists, the existing value is replaced with the new value. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UntagResource`

- Removes tags from a bot, bot alias, or bot channel.
- HTTP: `DELETE /tags/{resourceARN}` (success 200)
- CLI: `aws lexv2-models untag-resource`
- boto3: `untag_resource` (client `lexv2-models`)
- IAM actions: `lex:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to remove the tags from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | A list of tag keys to remove from the resource. If a tag key does not exist on the resource, it is ignored. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateBot`

- Updates the configuration of an existing bot.
- HTTP: `PUT /bots/{botId}` (success 202)
- CLI: `aws lexv2-models update-bot`
- boto3: `update_bot` (client `lexv2-models`)
- IAM actions: `lex:DescribeBotAlias`, `lex:DescribeBotVersion`, `lex:UpdateBot`, `iam:PassRole`

Request (`UpdateBotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot to update. This identifier is returned by the [CreateBot](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateBot.html) operation. |
| `botName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The new name of the bot. The name must be unique in the account that creates the bot. |
| `description` | string | body | no | length 0..2000 | A description of the bot. |
| `roleArn` | string | body | yes | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the bot. |
| `dataPrivacy` | [DataPrivacy](shapes-1.md#dataprivacy) | body | yes |  | Provides information on additional privacy protections Amazon Lex should use with the bot's data. |
| `idleSessionTTLInSeconds` | integer | body | yes | range 60..86400 | The time, in seconds, that Amazon Lex should keep information about a user's conversation with the bot.<br>A user interaction remains active for the amount of time specified. If no conversation occurs during this time, the session expires and Amazon Lex deletes any data provided before the timeout.<br>You can specify between 60 (1 minute) and 86,400 (24 hours) seconds. |
| `botType` | [BotType](shapes-1.md#bottype) | body | no |  | The type of the bot to be updated. |
| `botMembers` | list<[BotMember](shapes-1.md#botmember)> | body | no | length 0..10 | The list of bot members in the network associated with the update action. |
| `errorLogSettings` | [ErrorLogSettings](shapes-2.md#errorlogsettings) | body | no |  | Allows you to modify how Amazon Lex logs errors during bot interactions, including destinations for error logs and the types of errors to be captured. |

Response (`UpdateBotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that was updated. |
| `botName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the bot after the update. |
| `description` | string | body | length 0..2000 | The description of the bot after the update. |
| `roleArn` | string | body | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The Amazon Resource Name (ARN) of the IAM role used by the bot after the update. |
| `dataPrivacy` | [DataPrivacy](shapes-1.md#dataprivacy) | body |  | The data privacy settings for the bot after the update. |
| `idleSessionTTLInSeconds` | integer | body | range 60..86400 | The session timeout, in seconds, for the bot after the update. |
| `botStatus` | [BotStatus](shapes-1.md#botstatus) | body |  | Shows the current status of the bot. The bot is first in the `Creating` status. Once the bot is read for use, it changes to the `Available` status. After the bot is created, you can use the `DRAFT` version of the bot. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the bot was created. |
| `lastUpdatedDateTime` | timestamp | body |  | A timestamp of the date and time that the bot was last updated. |
| `botType` | [BotType](shapes-1.md#bottype) | body |  | The type of the bot that was updated. |
| `botMembers` | list<[BotMember](shapes-1.md#botmember)> | body | length 0..10 | The list of bot members in the network that was updated. |
| `errorLogSettings` | [ErrorLogSettings](shapes-2.md#errorlogsettings) | body |  | Settings for managing error logs within the response of an update bot operation. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateBotAlias`

- Updates the configuration of an existing bot alias.
- HTTP: `PUT /bots/{botId}/botaliases/{botAliasId}` (success 202)
- CLI: `aws lexv2-models update-bot-alias`
- boto3: `update_bot_alias` (client `lexv2-models`)
- IAM actions: `lex:UpdateBotAlias`

Request (`UpdateBotAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botAliasId` | string | uri | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the bot alias. |
| `botAliasName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The new name to assign to the bot alias. |
| `description` | string | body | no | length 0..2000 | The new description to assign to the bot alias. |
| `botVersion` | string | body | no | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The new bot version to assign to the bot alias. |
| `botAliasLocaleSettings` | map<string, [BotAliasLocaleSettings](shapes-2.md#botaliaslocalesettings)> | body | no | length 1.. | The new Lambda functions to use in each locale for the bot alias. |
| `conversationLogSettings` | [ConversationLogSettings](shapes-3.md#conversationlogsettings) | body | no |  | The new settings for storing conversation logs in Amazon CloudWatch Logs and Amazon S3 buckets. |
| `sentimentAnalysisSettings` | [SentimentAnalysisSettings](shapes-2.md#sentimentanalysissettings) | body | no |  |  |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot with the updated alias. |

Response (`UpdateBotAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botAliasId` | string | body | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The identifier of the updated bot alias. |
| `botAliasName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The updated name of the bot alias. |
| `description` | string | body | length 0..2000 | The updated description of the bot alias. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The updated version of the bot that the alias points to. |
| `botAliasLocaleSettings` | map<string, [BotAliasLocaleSettings](shapes-2.md#botaliaslocalesettings)> | body | length 1.. | The updated Lambda functions to use in each locale for the bot alias. |
| `conversationLogSettings` | [ConversationLogSettings](shapes-3.md#conversationlogsettings) | body |  | The updated settings for storing conversation logs in Amazon CloudWatch Logs and Amazon S3 buckets. |
| `sentimentAnalysisSettings` | [SentimentAnalysisSettings](shapes-2.md#sentimentanalysissettings) | body |  |  |
| `botAliasStatus` | [BotAliasStatus](shapes-1.md#botaliasstatus) | body |  | The current status of the bot alias. When the status is `Available` the alias is ready for use. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot with the updated alias. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the bot was created. |
| `lastUpdatedDateTime` | timestamp | body |  | A timestamp of the date and time that the bot was last updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateBotLocale`

- Updates the settings that a bot has for a specific locale.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}` (success 202)
- CLI: `aws lexv2-models update-bot-locale`
- boto3: `update_bot_locale` (client `lexv2-models`)
- IAM actions: `lex:UpdateBotLocale`

Request (`UpdateBotLocaleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that contains the locale. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the locale to be updated. The version can only be the `DRAFT` version. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale to update. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `description` | string | body | no | length 0..2000 | The new description of the locale. |
| `nluIntentConfidenceThreshold` | double | body | yes | range 0..1 | The new confidence threshold where Amazon Lex inserts the `AMAZON.FallbackIntent` and `AMAZON.KendraSearchIntent` intents in the list of possible intents for an utterance. |
| `voiceSettings` | [VoiceSettings](shapes-3.md#voicesettings) | body | no |  | The new Amazon Polly voice Amazon Lex should use for voice interaction with the user. |
| `unifiedSpeechSettings` | [UnifiedSpeechSettings](shapes-3.md#unifiedspeechsettings) | body | no |  | Updated unified speech settings to apply to the bot locale. |
| `audioFillerSettings` | [AudioFillerSettings](shapes-1.md#audiofillersettings) | body | no |  | Updated audio filler settings to apply to the bot locale. When enabled, requires `unifiedSpeechSettings` (speech-to-speech) to be configured on the bot locale. |
| `speechRecognitionSettings` | [SpeechRecognitionSettings](shapes-3.md#speechrecognitionsettings) | body | no |  | Updated speech-to-text settings to apply to the bot locale. |
| `generativeAISettings` | [GenerativeAISettings](shapes-2.md#generativeaisettings) | body | no |  | Contains settings for generative AI features powered by Amazon Bedrock for your bot locale. Use this object to turn generative AI features on and off. Pricing may differ if you turn a feature on. For more information, see LINK. |
| `speechDetectionSensitivity` | [SpeechDetectionSensitivity](shapes-3.md#speechdetectionsensitivity) | body | no |  | The new sensitivity level for voice activity detection (VAD) in the bot locale. This setting helps optimize speech recognition accuracy by adjusting how the system responds to background noise during voice interactions. |
| `speakerDiarizationSettings` | [SpeakerDiarizationSettings](shapes-3.md#speakerdiarizationsettings) | body | no |  | The updated speaker diarization settings to apply to the bot locale. If you omit this field, Amazon Lex keeps the setting currently stored on the bot locale. To turn speaker diarization off, set `enabled` to `false` explicitly. |

Response (`UpdateBotLocaleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the updated locale. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the updated locale. |
| `localeId` | string | body |  | The language and locale of the updated bot locale. |
| `localeName` | string | body |  | The updated locale name for the locale. |
| `description` | string | body | length 0..2000 | The updated description of the locale. |
| `nluIntentConfidenceThreshold` | double | body | range 0..1 | The updated confidence threshold for inserting the `AMAZON.FallbackIntent` and `AMAZON.KendraSearchIntent` intents in the list of possible intents for an utterance. |
| `voiceSettings` | [VoiceSettings](shapes-3.md#voicesettings) | body |  | The updated Amazon Polly voice to use for voice interaction with the user. |
| `unifiedSpeechSettings` | [UnifiedSpeechSettings](shapes-3.md#unifiedspeechsettings) | body |  | The updated unified speech settings for the bot locale. |
| `audioFillerSettings` | [AudioFillerSettings](shapes-1.md#audiofillersettings) | body |  | The updated audio filler settings for the bot locale. |
| `speechRecognitionSettings` | [SpeechRecognitionSettings](shapes-3.md#speechrecognitionsettings) | body |  | The updated speech-to-text settings for the bot locale. |
| `botLocaleStatus` | [BotLocaleStatus](shapes-1.md#botlocalestatus) | body |  | The current status of the locale. When the bot status is `Built` the locale is ready for use. |
| `failureReasons` | list<string> | body |  | If the `botLocaleStatus` is `Failed`, the `failureReasons` field lists the errors that occurred while building the bot. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the locale was created. |
| `lastUpdatedDateTime` | timestamp | body |  | A timestamp of the date and time that the locale was last updated. |
| `recommendedActions` | list<string> | body |  | Recommended actions to take to resolve an error in the `failureReasons` field. |
| `generativeAISettings` | [GenerativeAISettings](shapes-2.md#generativeaisettings) | body |  | Contains settings for generative AI features powered by Amazon Bedrock for your bot locale. |
| `speechDetectionSensitivity` | [SpeechDetectionSensitivity](shapes-3.md#speechdetectionsensitivity) | body |  | The updated sensitivity level for voice activity detection (VAD) in the bot locale. |
| `speakerDiarizationSettings` | [SpeakerDiarizationSettings](shapes-3.md#speakerdiarizationsettings) | body |  | The updated speaker diarization settings for the bot locale. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateBotRecommendation`

- Updates an existing bot recommendation request.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/botrecommendations/{botRecommendationId}` (success 202)
- CLI: `aws lexv2-models update-bot-recommendation`
- boto3: `update_bot_recommendation` (client `lexv2-models`)
- IAM actions: `lex:UpdateBotRecommendation`

Request (`UpdateBotRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot containing the bot recommendation to be updated. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot containing the bot recommendation to be updated. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the bot recommendation to update. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) |
| `botRecommendationId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot recommendation to be updated. |
| `encryptionSetting` | [EncryptionSetting](shapes-2.md#encryptionsetting) | body | yes |  | The object representing the passwords that will be used to encrypt the data related to the bot recommendation results, as well as the KMS key ARN used to encrypt the associated metadata. |

Response (`UpdateBotRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot containing the bot recommendation that has been updated. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot containing the bot recommendation that has been updated. |
| `localeId` | string | body |  | The identifier of the language and locale of the bot recommendation to update. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) |
| `botRecommendationStatus` | [BotRecommendationStatus](shapes-1.md#botrecommendationstatus) | body |  | The status of the bot recommendation.<br>If the status is Failed, then the reasons for the failure are listed in the failureReasons field. |
| `botRecommendationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot recommendation to be updated. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the bot recommendation was created. |
| `lastUpdatedDateTime` | timestamp | body |  | A timestamp of the date and time that the bot recommendation was last updated. |
| `transcriptSourceSetting` | [TranscriptSourceSetting](shapes-3.md#transcriptsourcesetting) | body |  | The object representing the Amazon S3 bucket containing the transcript, as well as the associated metadata. |
| `encryptionSetting` | [EncryptionSetting](shapes-2.md#encryptionsetting) | body |  | The object representing the passwords that were used to encrypt the data related to the bot recommendation results, as well as the KMS key ARN used to encrypt the associated metadata. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateExport`

- Updates the password used to protect an export zip archive.<br>The password is not required. If you don't supply a password, Amazon Lex generates a zip file that is not protected by a password. This is the archive that is available at the pre-signed S3 URL provided by the [DescribeExport](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DescribeExport.html) operation.
- HTTP: `PUT /exports/{exportId}` (success 202)
- CLI: `aws lexv2-models update-export`
- boto3: `update_export` (client `lexv2-models`)
- IAM actions: `lex:UpdateExport`

Request (`UpdateExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `exportId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier Amazon Lex assigned to the export. |
| `filePassword` | string | body | no | length 1..1024; sensitive | The new password to use to encrypt the export zip archive. |

Response (`UpdateExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `exportId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier Amazon Lex assigned to the export. |
| `resourceSpecification` | [ExportResourceSpecification](shapes-3.md#exportresourcespecification) | body |  | A description of the type of resource that was exported, either a bot or a bot locale. |
| `fileFormat` | [ImportExportFileFormat](shapes-2.md#importexportfileformat) | body |  | The file format used for the files that define the resource. The `TSV` format is required to export a custom vocabulary only; otherwise use `LexJson` format. |
| `exportStatus` | [ExportStatus](shapes-2.md#exportstatus) | body |  | The status of the export. When the status is `Completed` the export archive is available for download. |
| `creationDateTime` | timestamp | body |  | The date and time that the export was created. |
| `lastUpdatedDateTime` | timestamp | body |  | The date and time that the export was last updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateIntent`

- Updates the settings for an intent.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/intents/{intentId}` (success 200)
- CLI: `aws lexv2-models update-intent`
- boto3: `update_intent` (client `lexv2-models`)
- IAM actions: `lex:UpdateIntent`

Request (`UpdateIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `intentId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the intent to update. |
| `intentName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The new name for the intent. |
| `intentDisplayName` | string | body | no | length 1..100 | The new display name for the intent. |
| `description` | string | body | no | length 0..2000 | The new description of the intent. |
| `parentIntentSignature` | string | body | no |  | The signature of the new built-in intent to use as the parent of this intent. |
| `sampleUtterances` | list<[SampleUtterance](shapes-2.md#sampleutterance)> | body | no |  | New utterances used to invoke the intent. |
| `dialogCodeHook` | [DialogCodeHookSettings](shapes-2.md#dialogcodehooksettings) | body | no |  | The new Lambda function to use between each turn of the conversation with the bot. |
| `fulfillmentCodeHook` | [FulfillmentCodeHookSettings](shapes-2.md#fulfillmentcodehooksettings) | body | no |  | The new Lambda function to call when all of the intents required slots are provided and the intent is ready for fulfillment. |
| `slotPriorities` | list<[SlotPriority](shapes-2.md#slotpriority)> | body | no |  | A new list of slots and their priorities that are contained by the intent. |
| `intentConfirmationSetting` | [IntentConfirmationSetting](shapes-3.md#intentconfirmationsetting) | body | no |  | New prompts that Amazon Lex sends to the user to confirm the completion of an intent. |
| `intentClosingSetting` | [IntentClosingSetting](shapes-2.md#intentclosingsetting) | body | no |  | The new response that Amazon Lex sends the user when the intent is closed. |
| `inputContexts` | list<[InputContext](shapes-2.md#inputcontext)> | body | no | length 0..5 | A new list of contexts that must be active in order for Amazon Lex to consider the intent. |
| `outputContexts` | list<[OutputContext](shapes-2.md#outputcontext)> | body | no | length 0..10 | A new list of contexts that Amazon Lex activates when the intent is fulfilled. |
| `kendraConfiguration` | [KendraConfiguration](shapes-2.md#kendraconfiguration) | body | no |  | New configuration settings for connecting to an Amazon Kendra index. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the intent. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the intent. Must be `DRAFT`. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale where this intent is used. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `initialResponseSetting` | [InitialResponseSetting](shapes-2.md#initialresponsesetting) | body | no |  | Configuration settings for a response sent to the user before Amazon Lex starts eliciting slots. |
| `qnAIntentConfiguration` | [QnAIntentConfiguration](shapes-2.md#qnaintentconfiguration) | body | no |  | Specifies the configuration of the built-in `Amazon.QnAIntent`. The `AMAZON.QnAIntent` intent is called when Amazon Lex V2 can't determine another intent to invoke. If you specify this field, you can't specify the `kendraConfiguration` field. |
| `qInConnectIntentConfiguration` | [QInConnectIntentConfiguration](shapes-2.md#qinconnectintentconfiguration) | body | no |  | Qinconnect intent configuration details for the update intent request. |

Response (`UpdateIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `intentId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the intent that was updated. |
| `intentName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The updated name of the intent. |
| `intentDisplayName` | string | body | length 1..100 | The updated display name of the intent. |
| `description` | string | body | length 0..2000 | The updated description of the intent. |
| `parentIntentSignature` | string | body |  | The updated built-in intent that is the parent of this intent. |
| `sampleUtterances` | list<[SampleUtterance](shapes-2.md#sampleutterance)> | body |  | The updated list of sample utterances for the intent. |
| `dialogCodeHook` | [DialogCodeHookSettings](shapes-2.md#dialogcodehooksettings) | body |  | The updated Lambda function called during each turn of the conversation with the user. |
| `fulfillmentCodeHook` | [FulfillmentCodeHookSettings](shapes-2.md#fulfillmentcodehooksettings) | body |  | The updated Lambda function called when the intent is ready for fulfillment. |
| `slotPriorities` | list<[SlotPriority](shapes-2.md#slotpriority)> | body |  | The updated list of slots and their priorities that are elicited from the user for the intent. |
| `intentConfirmationSetting` | [IntentConfirmationSetting](shapes-3.md#intentconfirmationsetting) | body |  | The updated prompts that Amazon Lex sends to the user to confirm the completion of an intent. |
| `intentClosingSetting` | [IntentClosingSetting](shapes-2.md#intentclosingsetting) | body |  | The updated response that Amazon Lex sends the user when the intent is closed. |
| `inputContexts` | list<[InputContext](shapes-2.md#inputcontext)> | body | length 0..5 | The updated list of contexts that must be active for the intent to be considered by Amazon Lex. |
| `outputContexts` | list<[OutputContext](shapes-2.md#outputcontext)> | body | length 0..10 | The updated list of contexts that Amazon Lex activates when the intent is fulfilled. |
| `kendraConfiguration` | [KendraConfiguration](shapes-2.md#kendraconfiguration) | body |  | The updated configuration for connecting to an Amazon Kendra index with the `AMAZON.KendraSearchIntent` intent. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the intent. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the intent. Will always be `DRAFT`. |
| `localeId` | string | body |  | The updated language and locale of the intent. |
| `creationDateTime` | timestamp | body |  | A timestamp of when the intent was created. |
| `lastUpdatedDateTime` | timestamp | body |  | A timestamp of the last time that the intent was modified. |
| `initialResponseSetting` | [InitialResponseSetting](shapes-2.md#initialresponsesetting) | body |  | Configuration settings for a response sent to the user before Amazon Lex starts eliciting slots. |
| `qnAIntentConfiguration` | [QnAIntentConfiguration](shapes-2.md#qnaintentconfiguration) | body |  | Details about the configuration of the built-in `Amazon.QnAIntent`. |
| `qInConnectIntentConfiguration` | [QInConnectIntentConfiguration](shapes-2.md#qinconnectintentconfiguration) | body |  | Qinconnect intent configuration details for the update intent response. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateResourcePolicy`

- Replaces the existing resource policy for a bot or bot alias with a new one. If the policy doesn't exist, Amazon Lex returns an exception.
- HTTP: `PUT /policy/{resourceArn}` (success 200)
- CLI: `aws lexv2-models update-resource-policy`
- boto3: `update_resource_policy` (client `lexv2-models`)
- IAM actions: `lex:UpdateResourcePolicy`

Request (`UpdateResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy is attached to. |
| `policy` | string | body | yes | length 2.. | A resource policy to add to the resource. The policy is a JSON structure that contains one or more statements that define the policy. The policy must follow the IAM syntax. For more information about the contents of a JSON policy document, see [IAM JSON policy reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html).<br>If the policy isn't valid, Amazon Lex returns a validation exception. |
| `expectedRevisionId` | string | query `expectedRevisionId` | no | length 1..5; pattern `^[0-9]+$` | The identifier of the revision of the policy to update. If this revision ID doesn't match the current revision ID, Amazon Lex throws an exception.<br>If you don't specify a revision, Amazon Lex overwrites the contents of the policy with the new values. |

Response (`UpdateResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body | length 1..1011 | The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy is attached to. |
| `revisionId` | string | body | length 1..5; pattern `^[0-9]+$` | The current revision of the resource policy. Use the revision ID to make sure that you are updating the most current version of a resource policy when you add a policy statement to a resource, delete a resource, or update a resource. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateSlot`

- Updates the settings for a slot.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/intents/{intentId}/slots/{slotId}` (success 200)
- CLI: `aws lexv2-models update-slot`
- boto3: `update_slot` (client `lexv2-models`)
- IAM actions: `lex:UpdateSlot`

Request (`UpdateSlotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `slotId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier for the slot to update. |
| `slotName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The new name for the slot. |
| `description` | string | body | no | length 0..2000 | The new description for the slot. |
| `slotTypeId` | string | body | no | length 1..25; pattern `^((AMAZON\.)[a-zA-Z_]+?\|[0-9a-zA-Z]+)$` | The unique identifier of the new slot type to associate with this slot. |
| `valueElicitationSetting` | [SlotValueElicitationSetting](shapes-3.md#slotvalueelicitationsetting) | body | yes |  | A new set of prompts that Amazon Lex sends to the user to elicit a response the provides a value for the slot. |
| `obfuscationSetting` | [ObfuscationSetting](shapes-2.md#obfuscationsetting) | body | no |  | New settings that determine how slot values are formatted in Amazon CloudWatch logs. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that contains the slot. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the slot. Must always be `DRAFT`. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale that contains the slot. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `intentId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the intent that contains the slot. |
| `multipleValuesSetting` | [MultipleValuesSetting](shapes-2.md#multiplevaluessetting) | body | no |  | Determines whether the slot accepts multiple values in one response. Multiple value slots are only available in the en-US locale. If you set this value to `true` in any other locale, Amazon Lex throws a `ValidationException`.<br>If the `multipleValuesSetting` is not set, the default value is `false`. |
| `subSlotSetting` | [SubSlotSetting](shapes-3.md#subslotsetting) | body | no |  | Specifications for the constituent sub slots and the expression for the composite slot. |

Response (`UpdateSlotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `slotId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the slot that was updated. |
| `slotName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The updated name of the slot. |
| `description` | string | body | length 0..2000 | The updated description of the bot. |
| `slotTypeId` | string | body | length 1..25; pattern `^((AMAZON\.)[a-zA-Z_]+?\|[0-9a-zA-Z]+)$` | The updated identifier of the slot type that provides values for the slot. |
| `valueElicitationSetting` | [SlotValueElicitationSetting](shapes-3.md#slotvalueelicitationsetting) | body |  | The updated prompts that Amazon Lex sends to the user to elicit a response that provides a value for the slot. |
| `obfuscationSetting` | [ObfuscationSetting](shapes-2.md#obfuscationsetting) | body |  | The updated setting that determines whether the slot value is obfuscated in the Amazon CloudWatch logs. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the slot. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the slot. Will always be `DRAFT`. |
| `localeId` | string | body |  | The locale that contains the slot. |
| `intentId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The intent that contains the slot. |
| `creationDateTime` | timestamp | body |  | The timestamp of the date and time that the slot was created. |
| `lastUpdatedDateTime` | timestamp | body |  | The timestamp of the date and time that the slot was last updated. |
| `multipleValuesSetting` | [MultipleValuesSetting](shapes-2.md#multiplevaluessetting) | body |  | Indicates whether the slot accepts multiple values in one response. |
| `subSlotSetting` | [SubSlotSetting](shapes-3.md#subslotsetting) | body |  | Specifications for the constituent sub slots and the expression for the composite slot. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateSlotType`

- Updates the configuration of an existing slot type.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/slottypes/{slotTypeId}` (success 202)
- CLI: `aws lexv2-models update-slot-type`
- boto3: `update_slot_type` (client `lexv2-models`)
- IAM actions: `lex:UpdateSlotType`

Request (`UpdateSlotTypeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `slotTypeId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the slot type to update. |
| `slotTypeName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The new name of the slot type. |
| `description` | string | body | no | length 0..2000 | The new description of the slot type. |
| `slotTypeValues` | list<[SlotTypeValue](shapes-2.md#slottypevalue)> | body | no | length 1..10000 | A new list of values and their optional synonyms that define the values that the slot type can take. |
| `valueSelectionSetting` | [SlotValueSelectionSetting](shapes-3.md#slotvalueselectionsetting) | body | no |  | The strategy that Amazon Lex should use when deciding on a value from the list of slot type values. |
| `parentSlotTypeSignature` | string | body | no |  | The new built-in slot type that should be used as the parent of this slot type. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the slot type. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the slot type. Must be `DRAFT`. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale that contains the slot type. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `externalSourceSetting` | [ExternalSourceSetting](shapes-2.md#externalsourcesetting) | body | no |  |  |
| `compositeSlotTypeSetting` | [CompositeSlotTypeSetting](shapes-3.md#compositeslottypesetting) | body | no |  | Specifications for a composite slot type. |

Response (`UpdateSlotTypeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `slotTypeId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the updated slot type. |
| `slotTypeName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The updated name of the slot type. |
| `description` | string | body | length 0..2000 | The updated description of the slot type. |
| `slotTypeValues` | list<[SlotTypeValue](shapes-2.md#slottypevalue)> | body | length 1..10000 | The updated values that the slot type provides. |
| `valueSelectionSetting` | [SlotValueSelectionSetting](shapes-3.md#slotvalueselectionsetting) | body |  | The updated strategy that Amazon Lex uses to determine which value to select from the slot type. |
| `parentSlotTypeSignature` | string | body |  | The updated signature of the built-in slot type that is the parent of this slot type. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the slot type. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the slot type. This is always `DRAFT`. |
| `localeId` | string | body |  | The language and locale of the updated slot type. |
| `creationDateTime` | timestamp | body |  | The timestamp of the date and time that the slot type was created. |
| `lastUpdatedDateTime` | timestamp | body |  | A timestamp of the date and time that the slot type was last updated. |
| `externalSourceSetting` | [ExternalSourceSetting](shapes-2.md#externalsourcesetting) | body |  |  |
| `compositeSlotTypeSetting` | [CompositeSlotTypeSetting](shapes-3.md#compositeslottypesetting) | body |  | Specifications for a composite slot type. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateTestSet`

- The action to update the test set.
- HTTP: `PUT /testsets/{testSetId}` (success 200)
- CLI: `aws lexv2-models update-test-set`
- boto3: `update_test_set` (client `lexv2-models`)
- IAM actions: `lex:UpdateTestSet`
- Idempotent

Request (`UpdateTestSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testSetId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The test set Id for which update test operation to be performed. |
| `testSetName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The new test set name. |
| `description` | string | body | no | length 0..2000 | The new test set description. |

Response (`UpdateTestSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testSetId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The test set Id for which update test operation to be performed. |
| `testSetName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The test set name for the updated test set. |
| `description` | string | body | length 0..2000 | The test set description for the updated test set. |
| `modality` | [TestSetModality](shapes-3.md#testsetmodality) | body |  | Indicates whether audio or text is used for the updated test set. |
| `status` | [TestSetStatus](shapes-3.md#testsetstatus) | body |  | The status for the updated test set. |
| `roleArn` | string | body | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The roleARN used for any operation in the test set to access resources in the Amazon Web Services account. |
| `numTurns` | integer | body |  | The number of conversation turns from the updated test set. |
| `storageLocation` | [TestSetStorageLocation](shapes-3.md#testsetstoragelocation) | body |  | The Amazon S3 storage location for the updated test set. |
| `creationDateTime` | timestamp | body |  | The creation date and time for the updated test set. |
| `lastUpdatedDateTime` | timestamp | body |  | The date and time of the last update for the updated test set. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lexv2-models/2020-08-07/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

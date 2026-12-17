---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json
---

# Amazon Lex Model Building V2 data types (lex-models-v2) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lex-models-v2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json#L24088-L24098 (shape `TranscriptFormat`, lines 24088-24098 of the model file, verbatim):

```json
    "com.amazonaws.lexmodelsv2#TranscriptFormat": {
      "type": "enum",
      "members": {
        "Lex": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Lex"
          }
        }
      }
    },
```

## Options / Props

### AggregatedUtterancesSortBy

- Kind: structure
- Specifies attributes for sorting a list of utterances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [AggregatedUtterancesSortAttribute](shapes-1.md#aggregatedutterancessortattribute) | yes |  | The utterance attribute to sort by. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | Specifies whether to sort the aggregated utterances in ascending or descending order. |

### BotLocaleImportSpecification

- Kind: structure
- Provides the bot locale parameters required for importing a bot locale.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to import the locale to. |
| `botVersion` | string | yes | length 5..5; pattern `^DRAFT$` | The version of the bot to import the locale to. This can only be the `DRAFT` version of the bot. |
| `localeId` | string | yes |  | The identifier of the language and locale that the bot will be used in. The string must match one of the supported locales. All of the intents, slot types, and slots used in the bot must have the same locale. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `nluIntentConfidenceThreshold` | double | no | range 0..1 | Determines the threshold where Amazon Lex will insert the `AMAZON.FallbackIntent`, `AMAZON.KendraSearchIntent`, or both when returning alternative intents. `AMAZON.FallbackIntent` and `AMAZON.KendraSearchIntent` are only inserted if they are configured for the bot.<br>For example, suppose a bot is configured with the confidence threshold of 0.80 and the `AMAZON.FallbackIntent`. Amazon Lex returns three alternative intents with the following confidence scores: IntentA (0.70), IntentB (0.60), IntentC (0.50). The response from the `PostText` operation would be:<br>- `AMAZON.FallbackIntent`<br>- `IntentA`<br>- `IntentB`<br>- `IntentC` |
| `voiceSettings` | [VoiceSettings](shapes-3.md#voicesettings) | no |  |  |
| `speechRecognitionSettings` | [SpeechRecognitionSettings](shapes-3.md#speechrecognitionsettings) | no |  | Speech-to-text settings to apply when importing the bot locale configuration. |
| `speechDetectionSensitivity` | [SpeechDetectionSensitivity](shapes-3.md#speechdetectionsensitivity) | no |  | The sensitivity level for voice activity detection (VAD) in the bot locale. This setting helps optimize speech recognition accuracy by adjusting how the system responds to background noise during voice interactions. |
| `unifiedSpeechSettings` | [UnifiedSpeechSettings](shapes-3.md#unifiedspeechsettings) | no |  | Unified speech settings to apply when importing the bot locale configuration. |
| `audioFillerSettings` | [AudioFillerSettings](shapes-1.md#audiofillersettings) | no |  | Audio filler settings to apply when importing the bot locale configuration. Audio filler requires `unifiedSpeechSettings` (speech-to-speech) to be enabled when `enabled` is `true`. |
| `speakerDiarizationSettings` | [SpeakerDiarizationSettings](shapes-3.md#speakerdiarizationsettings) | no |  | The speaker diarization settings to apply when importing the bot locale configuration. |

### BotLocaleSortBy

- Kind: structure
- Specifies attributes for sorting a list of bot locales.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [BotLocaleSortAttribute](shapes-1.md#botlocalesortattribute) | yes |  | The bot locale attribute to sort by. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | Specifies whether to sort the bot locales in ascending or descending order. |

### BotSortBy

- Kind: structure
- Specifies attributes for sorting a list of bots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [BotSortAttribute](shapes-1.md#botsortattribute) | yes |  | The attribute to use to sort the list of bots. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | The order to sort the list. You can choose ascending or descending. |

### BotVersionReplicaSortBy

- Kind: structure
- The sort category for the version replicated bots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [BotVersionReplicaSortAttribute](shapes-1.md#botversionreplicasortattribute) | yes |  | The attribute of the sort category for the version replicated bots. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | The order of the sort category for the version replicated bots. |

### BotVersionSortBy

- Kind: structure
- Specifies attributes for sorting a list of bot versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [BotVersionSortAttribute](shapes-1.md#botversionsortattribute) | yes |  | The attribute to use to sort the list of versions. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | The order to sort the list. You can specify ascending or descending order. |

### BuiltInIntentSortBy

- Kind: structure
- Specifies attributes for sorting a list of built-in intents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [BuiltInIntentSortAttribute](shapes-1.md#builtinintentsortattribute) | yes |  | The attribute to use to sort the list of built-in intents. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | The order to sort the list. You can specify ascending or descending order. |

### BuiltInSlotTypeSortBy

- Kind: structure
- Specifies attributes for sorting a list of built-in slot types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [BuiltInSlotTypeSortAttribute](shapes-1.md#builtinslottypesortattribute) | yes |  | The attribute to use to sort the list of built-in intents. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | The order to sort the list. You can choose ascending or descending. |

### CompositeSlotTypeSetting

- Kind: structure
- A composite slot is a combination of two or more slots that capture multiple pieces of information in a single user input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subSlots` | list<[SubSlotTypeComposition](shapes-3.md#subslottypecomposition)> | no | length 0..6 | Subslots in the composite slot. |

### ConversationLevelIntentClassificationResultItem

- Kind: structure
- The item listing the evaluation of intent level success or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The intent name used in the evaluation of intent level success or failure. |
| `matchResult` | [TestResultMatchStatus](shapes-3.md#testresultmatchstatus) | yes |  | The number of times the specific intent is used in the evaluation of intent level success or failure. |

### ConversationLevelResultDetail

- Kind: structure
- The conversation level details of the conversation used in the test set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endToEndResult` | [TestResultMatchStatus](shapes-3.md#testresultmatchstatus) | yes |  | The success or failure of the streaming of the conversation. |
| `speechTranscriptionResult` | [TestResultMatchStatus](shapes-3.md#testresultmatchstatus) | no |  | The speech transcription success or failure details of the conversation. |

### ConversationLevelSlotResolutionResultItem

- Kind: structure
- The slots used for the slot resolution in the conversation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The intents used in the slots list for the slot resolution details. |
| `slotName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_.-]?)+$` | The slot name in the slots list for the slot resolution details. |
| `matchResult` | [TestResultMatchStatus](shapes-3.md#testresultmatchstatus) | yes |  | The number of matching slots used in the slots listings for the slot resolution evaluation. |

### ConversationLevelTestResultItem

- Kind: structure
- The test result evaluation item at the conversation level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversationId` | string | yes | length 1..50; pattern `^([0-9a-zA-Z][_-]?)+$` | The conversation Id of the test result evaluation item. |
| `endToEndResult` | [TestResultMatchStatus](shapes-3.md#testresultmatchstatus) | yes |  | The end-to-end success or failure of the test result evaluation item. |
| `speechTranscriptionResult` | [TestResultMatchStatus](shapes-3.md#testresultmatchstatus) | no |  | The speech transcription success or failure of the test result evaluation item. |
| `intentClassificationResults` | list<[ConversationLevelIntentClassificationResultItem](shapes-3.md#conversationlevelintentclassificationresultitem)> | yes |  | The intent classification of the test result evaluation item. |
| `slotResolutionResults` | list<[ConversationLevelSlotResolutionResultItem](shapes-3.md#conversationlevelslotresolutionresultitem)> | yes |  | The slot success or failure of the test result evaluation item. |

### ConversationLevelTestResults

- Kind: structure
- The test set results data at the conversation level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ConversationLevelTestResultItem](shapes-3.md#conversationleveltestresultitem)> | yes |  | The item list in the test set results data at the conversation level. |

### ConversationLevelTestResultsFilterBy

- Kind: structure
- The selection to filter the test set results data at the conversation level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endToEndResult` | [TestResultMatchStatus](shapes-3.md#testresultmatchstatus) | no |  | The selection of matched or mismatched end-to-end status to filter test set results data at the conversation level. |

### ConversationLogSettings

- Kind: structure
- Configures conversation logging that saves audio, text, and metadata for the conversations with your users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textLogSettings` | list<[TextLogSetting](shapes-3.md#textlogsetting)> | no | length 1..1 | The Amazon CloudWatch Logs settings for logging text and metadata. |
| `audioLogSettings` | list<[AudioLogSetting](shapes-2.md#audiologsetting)> | no | length 1..1 | The Amazon S3 settings for logging audio to an S3 bucket. |

### ExportResourceSpecification

- Kind: structure
- Provides information about the bot or bot locale that you want to export. You can specify the `botExportSpecification` or the `botLocaleExportSpecification`, but not both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botExportSpecification` | [BotExportSpecification](shapes-1.md#botexportspecification) | no |  | Parameters for exporting a bot. |
| `botLocaleExportSpecification` | [BotLocaleExportSpecification](shapes-1.md#botlocaleexportspecification) | no |  | Parameters for exporting a bot locale. |
| `customVocabularyExportSpecification` | [CustomVocabularyExportSpecification](shapes-1.md#customvocabularyexportspecification) | no |  | The parameters required to export a custom vocabulary. |
| `testSetExportSpecification` | [TestSetExportSpecification](shapes-3.md#testsetexportspecification) | no |  | Specifications for the test set that is exported as a resource. |

### ExportSortBy

- Kind: structure
- Provides information about sorting a list of exports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [ExportSortAttribute](shapes-2.md#exportsortattribute) | yes |  | The export field to use for sorting. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | The order to sort the list. |

### ExportSummary

- Kind: structure
- Provides summary information about an export in an export list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exportId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier that Amazon Lex assigned to the export. |
| `resourceSpecification` | [ExportResourceSpecification](shapes-3.md#exportresourcespecification) | no |  | Information about the bot or bot locale that was exported. |
| `fileFormat` | [ImportExportFileFormat](shapes-2.md#importexportfileformat) | no |  | The file format used in the export files. |
| `exportStatus` | [ExportStatus](shapes-2.md#exportstatus) | no |  | The status of the export. When the status is `Completed` the export is ready to download. |
| `creationDateTime` | timestamp | no |  | The date and time that the export was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time that the export was last updated. |

### GenerationSortBy

- Kind: structure
- Specifies the attribute and method by which to sort the generation request information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [GenerationSortByAttribute](shapes-2.md#generationsortbyattribute) | yes |  | The attribute by which to sort the generation request information. You can sort by the following attributes.<br>- `creationStartTime` – The time at which the generation request was created.<br>- `lastUpdatedTime` – The time at which the generation request was last updated. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | The order by which to sort the generation request information. |

### ImportResourceSpecification

- Kind: structure
- Provides information about the bot or bot locale that you want to import. You can specify the `botImportSpecification` or the `botLocaleImportSpecification`, but not both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botImportSpecification` | [BotImportSpecification](shapes-2.md#botimportspecification) | no |  | Parameters for importing a bot. |
| `botLocaleImportSpecification` | [BotLocaleImportSpecification](shapes-3.md#botlocaleimportspecification) | no |  | Parameters for importing a bot locale. |
| `customVocabularyImportSpecification` | [CustomVocabularyImportSpecification](shapes-1.md#customvocabularyimportspecification) | no |  |  |
| `testSetImportResourceSpecification` | [TestSetImportResourceSpecification](shapes-3.md#testsetimportresourcespecification) | no |  | Specifications for the test set that is imported. |

### ImportSortBy

- Kind: structure
- Provides information for sorting a list of imports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [ImportSortAttribute](shapes-2.md#importsortattribute) | yes |  | The export field to use for sorting. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | The order to sort the list. |

### IntentClassificationTestResultItem

- Kind: structure
- Information for an intent that is classified by the test workbench.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the intent. |
| `multiTurnConversation` | boolean | yes | model default `false` | Indicates whether the conversation involves multiple turns or not. |
| `resultCounts` | [IntentClassificationTestResultItemCounts](shapes-3.md#intentclassificationtestresultitemcounts) | yes |  | The result of the intent classification test. |

### IntentClassificationTestResultItemCounts

- Kind: structure
- The number of items in the intent classification test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalResultCount` | integer | yes |  | The total number of results in the intent classification test. |
| `speechTranscriptionResultCounts` | map<[TestResultMatchStatus](shapes-3.md#testresultmatchstatus), integer> | no |  | The number of matched, mismatched, and execution error results for speech transcription for the intent. |
| `intentMatchResultCounts` | map<[TestResultMatchStatus](shapes-3.md#testresultmatchstatus), integer> | yes |  | The number of matched and mismatched results for intent recognition for the intent. |

### IntentClassificationTestResults

- Kind: structure
- Information for the results of the intent classification test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[IntentClassificationTestResultItem](shapes-3.md#intentclassificationtestresultitem)> | yes |  | A list of the results for the intent classification test. |

### IntentConfirmationSetting

- Kind: structure
- Provides a prompt for making sure that the user is ready for the intent to be fulfilled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptSpecification` | [PromptSpecification](shapes-3.md#promptspecification) | no |  | Prompts the user to confirm the intent. This question should have a yes or no answer.<br>Amazon Lex uses this prompt to ensure that the user acknowledges that the intent is ready for fulfillment. For example, with the `OrderPizza` intent, you might want to confirm that the order is correct before placing it. For other intents, such as intents that simply respond to user questions, you might not need to ask the user for confirmation before providing the information.<br>Required unless the bot locale's `assistedNluMode` is `DialogManager`, in which case Amazon Lex generates the confirmation prompt. |
| `declinationResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  | When the user answers "no" to the question defined in `promptSpecification`, Amazon Lex responds with this response to acknowledge that the intent was canceled. |
| `active` | boolean | no |  | Specifies whether the intent's confirmation is sent to the user. When this field is false, confirmation and declination responses aren't sent. If the `active` field isn't specified, the default is true. |
| `confirmationResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |
| `confirmationNextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | Specifies the next step that the bot executes when the customer confirms the intent. |
| `confirmationConditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  | A list of conditional branches to evaluate after the intent is closed. |
| `declinationNextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | Specifies the next step that the bot executes when the customer declines the intent. |
| `declinationConditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  | A list of conditional branches to evaluate after the intent is declined. |
| `failureResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  |  |
| `failureNextStep` | [DialogState](shapes-2.md#dialogstate) | no |  | The next step to take in the conversation if the confirmation step fails. |
| `failureConditional` | [ConditionalSpecification](shapes-2.md#conditionalspecification) | no |  |  |
| `codeHook` | [DialogCodeHookInvocationSetting](shapes-2.md#dialogcodehookinvocationsetting) | no |  | The `DialogCodeHookInvocationSetting` object associated with intent's confirmation step. The dialog code hook is triggered based on these invocation settings when the confirmation next step or declination next step or failure next step is `InvokeDialogCodeHook`. |
| `elicitationCodeHook` | [ElicitationCodeHookInvocationSetting](shapes-2.md#elicitationcodehookinvocationsetting) | no |  | The `DialogCodeHookInvocationSetting` used when the code hook is invoked during confirmation prompt retries. |

### IntentLevelSlotResolutionTestResultItem

- Kind: structure
- Information about intent-level slot resolution in a test result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the intent that was recognized. |
| `multiTurnConversation` | boolean | yes | model default `false` | Indicates whether the conversation involves multiple turns or not. |
| `slotResolutionResults` | list<[SlotResolutionTestResultItem](shapes-3.md#slotresolutiontestresultitem)> | yes |  | The results for the slot resolution in the test execution result. |

### IntentLevelSlotResolutionTestResults

- Kind: structure
- Indicates the success or failure of slots at the intent level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[IntentLevelSlotResolutionTestResultItem](shapes-3.md#intentlevelslotresolutiontestresultitem)> | yes |  | Indicates the items for the slot level resolution for the intents. |

### IntentSortBy

- Kind: structure
- Specifies attributes for sorting a list of intents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [IntentSortAttribute](shapes-2.md#intentsortattribute) | yes |  | The attribute to use to sort the list of intents. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | The order to sort the list. You can choose ascending or descending. |

### OverallTestResultItem

- Kind: structure
- Information about the overall results for a test execution result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `multiTurnConversation` | boolean | yes | model default `false` | Indicates whether the conversation contains multiple turns or not. |
| `totalResultCount` | integer | yes |  | The total number of overall results in the result of the test execution. |
| `speechTranscriptionResultCounts` | map<[TestResultMatchStatus](shapes-3.md#testresultmatchstatus), integer> | no |  | The number of speech transcription results in the overall test. |
| `endToEndResultCounts` | map<[TestResultMatchStatus](shapes-3.md#testresultmatchstatus), integer> | yes |  | The number of results that succeeded. |

### OverallTestResults

- Kind: structure
- Information about the overall test results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[OverallTestResultItem](shapes-3.md#overalltestresultitem)> | yes |  | A list of the overall test results. |

### PromptAttemptSpecification

- Kind: structure
- Specifies the settings on a prompt attempt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowInterrupt` | boolean | no |  | Indicates whether the user can interrupt a speech prompt attempt from the bot. |
| `allowedInputTypes` | [AllowedInputTypes](shapes-1.md#allowedinputtypes) | yes |  | Indicates the allowed input types of the prompt attempt. |
| `audioAndDTMFInputSpecification` | [AudioAndDTMFInputSpecification](shapes-1.md#audioanddtmfinputspecification) | no |  | Specifies the settings on audio and DTMF input. |
| `textInputSpecification` | [TextInputSpecification](shapes-3.md#textinputspecification) | no |  | Specifies the settings on text input. |

### PromptSpecification

- Kind: structure
- Specifies a list of message groups that Amazon Lex sends to a user to elicit a response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageGroups` | list<[MessageGroup](shapes-2.md#messagegroup)> | yes | length 1..5 | A collection of messages that Amazon Lex can send to the user. Amazon Lex chooses the actual message to send at runtime. |
| `maxRetries` | integer | yes | range 0..5 | The maximum number of times the bot tries to elicit a response from the user using this prompt. |
| `allowInterrupt` | boolean | no |  | Indicates whether the user can interrupt a speech prompt from the bot. |
| `messageSelectionStrategy` | [MessageSelectionStrategy](shapes-2.md#messageselectionstrategy) | no |  | Indicates how a message is selected from a message group among retries. |
| `promptAttemptsSpecification` | map<[PromptAttempt](shapes-2.md#promptattempt), [PromptAttemptSpecification](shapes-3.md#promptattemptspecification)> | no |  | Specifies the advanced settings on each attempt of the prompt. |

### RelativeAggregationDuration

- Kind: structure
- Specifies the time window that utterance statistics are returned for. The time window is always relative to the last time that the that utterances were aggregated. For example, if the `ListAggregatedUtterances` operation is called at 1600, the time window is set to 1 hour, and the last refresh time was 1530, only utterances made between 1430 and 1530 are returned.<br>You can choose the time window that statistics should be returned for.<br>- Hours - You can request utterance statistics for 1, 3, 6, 12, or 24 hour time windows. Statistics are refreshed every half hour for 1 hour time windows, and hourly for the other time windows.<br>- Days - You can request utterance statistics for 3 days. Statistics are refreshed every 6 hours.<br>- Weeks - You can see statistics for one or two weeks. Statistics are refreshed every 12 hours for one week time windows, and once per day for two week time windows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeDimension` | [TimeDimension](shapes-3.md#timedimension) | yes |  | The type of time period that the `timeValue` field represents. |
| `timeValue` | integer | yes | range 1..24 | The period of the time window to gather statistics for. The valid value depends on the setting of the `timeDimension` field.<br>- `Hours` - 1/3/6/12/24<br>- `Days` - 3<br>- `Weeks` - 1/2 |

### S3BucketTranscriptSource

- Kind: structure
- The object representing the Amazon S3 bucket containing the transcript, as well as the associated metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3BucketName` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the bucket containing the transcript and the associated metadata. |
| `pathFormat` | [PathFormat](shapes-2.md#pathformat) | no |  | The object that contains a path format that will be applied when Amazon Lex reads the transcript file in the bucket you provide. Specify this object if you only want Lex to read a subset of files in your Amazon S3 bucket. |
| `transcriptFormat` | [TranscriptFormat](shapes-3.md#transcriptformat) | yes |  | The format of the transcript content. Currently, Genie only supports the Amazon Lex transcript format. |
| `transcriptFilter` | [TranscriptFilter](shapes-3.md#transcriptfilter) | no |  | The object that contains the filter which will be applied when Amazon Lex reads through the Amazon S3 bucket. Specify this object if you want Amazon Lex to read only a subset of the Amazon S3 bucket based on the filter you provide. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:[\w\-]+:kms:[\w\-]+:[\d]{12}:(?:key\/[\w\-]+\|alias\/[a-zA-Z0-9:\/_\-]{1,256})$` | The ARN of the KMS key that customer use to encrypt their Amazon S3 bucket. Only use this field if your bucket is encrypted using a customer managed KMS key. |

### SlotResolutionTestResultItem

- Kind: structure
- Information about the success and failure rate of slot resolution in the results of a test execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slotName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_.-]?)+$` | The name of the slot. |
| `resultCounts` | [SlotResolutionTestResultItemCounts](shapes-3.md#slotresolutiontestresultitemcounts) | yes |  | A result for slot resolution in the results of a test execution. |

### SlotResolutionTestResultItemCounts

- Kind: structure
- Information about the counts for a slot resolution in the results of a test execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalResultCount` | integer | yes |  | The total number of results. |
| `speechTranscriptionResultCounts` | map<[TestResultMatchStatus](shapes-3.md#testresultmatchstatus), integer> | no |  | The number of matched, mismatched and execution error results for speech transcription for the slot. |
| `slotMatchResultCounts` | map<[TestResultMatchStatus](shapes-3.md#testresultmatchstatus), integer> | yes |  | The number of matched and mismatched results for slot resolution for the slot. |

### SlotSortBy

- Kind: structure
- Specifies attributes for sorting a list of bots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [SlotSortAttribute](shapes-2.md#slotsortattribute) | yes |  | The attribute to use to sort the list. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | The order to sort the list. You can choose ascending or descending. |

### SlotSummary

- Kind: structure
- Summary information about a slot, a value that the bot elicits from the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slotId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the slot. |
| `slotName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name given to the slot. |
| `description` | string | no | length 0..2000 | The description of the slot. |
| `slotConstraint` | [SlotConstraint](shapes-2.md#slotconstraint) | no |  | Whether the slot is required or optional. An intent is complete when all required slots are filled. |
| `slotTypeId` | string | no | length 1..25; pattern `^((AMAZON\.)[a-zA-Z_]+?\|[0-9a-zA-Z]+)$` | The unique identifier for the slot type that defines the values for the slot. |
| `valueElicitationPromptSpecification` | [PromptSpecification](shapes-3.md#promptspecification) | no |  | Prompts that are sent to the user to elicit a value for the slot. |
| `lastUpdatedDateTime` | timestamp | no |  | The timestamp of the last date and time that the slot was updated. |

### SlotTypeSortBy

- Kind: structure
- Specifies attributes for sorting a list of slot types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [SlotTypeSortAttribute](shapes-2.md#slottypesortattribute) | yes |  | The attribute to use to sort the list of slot types. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | The order to sort the list. You can say ascending or descending. |

### SlotValueElicitationSetting

- Kind: structure
- Specifies the elicitation setting details eliciting a slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultValueSpecification` | [SlotDefaultValueSpecification](shapes-2.md#slotdefaultvaluespecification) | no |  | A list of default values for a slot. Default values are used when Amazon Lex hasn't determined a value for a slot. You can specify default values from context variables, session attributes, and defined values. |
| `slotConstraint` | [SlotConstraint](shapes-2.md#slotconstraint) | yes |  | Specifies whether the slot is required or optional. |
| `promptSpecification` | [PromptSpecification](shapes-3.md#promptspecification) | no |  | The prompt that Amazon Lex uses to elicit the slot value from the user. |
| `sampleUtterances` | list<[SampleUtterance](shapes-2.md#sampleutterance)> | no |  | If you know a specific pattern that users might respond to an Amazon Lex request for a slot value, you can provide those utterances to improve accuracy. This is optional. In most cases, Amazon Lex is capable of understanding user utterances. |
| `waitAndContinueSpecification` | [WaitAndContinueSpecification](shapes-3.md#waitandcontinuespecification) | no |  |  |
| `slotCaptureSetting` | [SlotCaptureSetting](shapes-2.md#slotcapturesetting) | no |  | Specifies the settings that Amazon Lex uses when a slot value is successfully entered by a user. |
| `slotResolutionSetting` | [SlotResolutionSetting](shapes-2.md#slotresolutionsetting) | no |  | An object containing information about whether assisted slot resolution is turned on for the slot or not. |

### SlotValueResolutionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `OriginalValue` |  |
| `TopResolution` |  |
| `Concatenation` |  |

### SlotValueSelectionSetting

- Kind: structure
- Contains settings used by Amazon Lex to select a slot value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resolutionStrategy` | [SlotValueResolutionStrategy](shapes-3.md#slotvalueresolutionstrategy) | yes |  | Determines the slot resolution strategy that Amazon Lex uses to return slot type values. The field can be set to one of the following values:<br>- `ORIGINAL_VALUE` - Returns the value entered by the user, if the user value is similar to the slot value.<br>- `TOP_RESOLUTION` - If there is a resolution list for the slot, return the first value in the resolution list as the slot type value. If there is no resolution list, null is returned.<br>If you don't specify the `valueSelectionStrategy`, the default is `ORIGINAL_VALUE`. |
| `regexFilter` | [SlotValueRegexFilter](shapes-2.md#slotvalueregexfilter) | no |  | A regular expression used to validate the value of a slot. |
| `advancedRecognitionSetting` | [AdvancedRecognitionSetting](shapes-1.md#advancedrecognitionsetting) | no |  | Provides settings that enable advanced recognition settings for slot values. You can use this to enable using slot values as a custom vocabulary for recognizing user utterances. |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### SpeakerDiarizationSettings

- Kind: structure
- Specifies configuration that restricts speech detection to the primary (loudest) speaker during streaming audio conversations, so that speech from background speakers does not start a turn, interrupt the bot, or reach speech recognition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Specifies whether speaker diarization is enabled for the bot locale. Set to `true` to have Amazon Lex treat speech from speakers other than the primary speaker as non-speech. Set to `false` to disable speaker diarization and rely on voice activity detection alone. |

### Specifications

- Kind: structure
- Subslot specifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slotTypeId` | string | yes | length 1..25; pattern `^((AMAZON\.)[a-zA-Z_]+?\|[0-9a-zA-Z]+)$` | The unique identifier assigned to the slot type. |
| `valueElicitationSetting` | [SubSlotValueElicitationSetting](shapes-3.md#subslotvalueelicitationsetting) | yes |  | Specifies the elicitation setting details for constituent sub slots of a composite slot. |

### SpeechDetectionSensitivity

- Kind: enum
- Determines the sensitivity level for voice activity detection (VAD) in noisy environments. This setting helps optimize speech recognition accuracy by adjusting how the system responds to background noise.<br>Valid values include:<br>- `Default` - Standard sensitivity level suitable for most environments<br>- `HighNoiseTolerance` - Increased tolerance for moderate background noise<br>- `MaximumNoiseTolerance` - Maximum tolerance for high levels of background noise

| Value | Description |
|---|---|
| `Default` |  |
| `HighNoiseTolerance` |  |
| `MaximumNoiseTolerance` |  |

### SpeechFoundationModel

- Kind: structure
- Configuration for a foundation model used for speech synthesis and recognition capabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model\/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}$` | The Amazon Resource Name (ARN) of the foundation model used for speech processing. |
| `voiceId` | string | no |  | The identifier of the voice to use for speech synthesis with the foundation model. |

### SpeechModelConfig

- Kind: structure
- Configuration settings that define which speech-to-text model to use for processing speech input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deepgramConfig` | [DeepgramSpeechModelConfig](shapes-1.md#deepgramspeechmodelconfig) | no |  | Configuration settings for using Deepgram as the speech-to-text provider. |

### SpeechModelPreference

- Kind: enum

| Value | Description |
|---|---|
| `Standard` |  |
| `Neural` |  |
| `Deepgram` |  |
| `Advanced` |  |

### SpeechRecognitionSettings

- Kind: structure
- Settings that control how Amazon Lex processes and recognizes speech input from users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `speechModelPreference` | [SpeechModelPreference](shapes-3.md#speechmodelpreference) | no |  | The speech-to-text model to use. |
| `speechModelConfig` | [SpeechModelConfig](shapes-3.md#speechmodelconfig) | no |  | Configuration settings for the selected speech-to-text model. |

### StillWaitingResponseSpecification

- Kind: structure
- Defines the messages that Amazon Lex sends to a user to remind them that the bot is waiting for a response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageGroups` | list<[MessageGroup](shapes-2.md#messagegroup)> | yes | length 1..5 | One or more message groups, each containing one or more messages, that define the prompts that Amazon Lex sends to the user. |
| `frequencyInSeconds` | integer | yes | range 1..300 | How often a message should be sent to the user. Minimum of 1 second, maximum of 5 minutes. |
| `timeoutInSeconds` | integer | yes | range 1..900 | If Amazon Lex waits longer than this length of time for a response, it will stop sending messages. |
| `allowInterrupt` | boolean | no |  | Indicates that the user can interrupt the response by speaking while the message is being played. |

### SubSlotSetting

- Kind: structure
- Specifications for the constituent sub slots and the expression for the composite slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expression` | string | no | length 0..640; pattern `^[0-9A-Za-z_\-\s\(\)]+$` | The expression text for defining the constituent sub slots in the composite slot using logical AND and OR operators. |
| `slotSpecifications` | map<string, [Specifications](shapes-3.md#specifications)> | no | length 0..6 | Specifications for the constituent sub slots of a composite slot. |

### SubSlotTypeComposition

- Kind: structure
- Subslot type composition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | Name of a constituent sub slot inside a composite slot. |
| `slotTypeId` | string | yes | length 1..25; pattern `^((AMAZON\.)[a-zA-Z_]+?\|[0-9a-zA-Z]+)$` | The unique identifier assigned to a slot type. This refers to either a built-in slot type or the unique slotTypeId of a custom slot type. |

### SubSlotValueElicitationSetting

- Kind: structure
- Subslot elicitation settings.<br>`DefaultValueSpecification` is a list of default values for a constituent sub slot in a composite slot. Default values are used when Amazon Lex hasn't determined a value for a slot. You can specify default values from context variables, session attributes, and defined values. This is similar to `DefaultValueSpecification` for slots.<br>`PromptSpecification` is the prompt that Amazon Lex uses to elicit the sub slot value from the user. This is similar to `PromptSpecification` for slots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultValueSpecification` | [SlotDefaultValueSpecification](shapes-2.md#slotdefaultvaluespecification) | no |  |  |
| `promptSpecification` | [PromptSpecification](shapes-3.md#promptspecification) | yes |  |  |
| `sampleUtterances` | list<[SampleUtterance](shapes-2.md#sampleutterance)> | no |  | If you know a specific pattern that users might respond to an Amazon Lex request for a sub slot value, you can provide those utterances to improve accuracy. This is optional. In most cases Amazon Lex is capable of understanding user utterances. This is similar to `SampleUtterances` for slots. |
| `waitAndContinueSpecification` | [WaitAndContinueSpecification](shapes-3.md#waitandcontinuespecification) | no |  |  |

### TestExecutionApiMode

- Kind: enum

| Value | Description |
|---|---|
| `Streaming` |  |
| `NonStreaming` |  |

### TestExecutionModality

- Kind: enum

| Value | Description |
|---|---|
| `Text` |  |
| `Audio` |  |

### TestExecutionResultFilterBy

- Kind: structure
- Contains information about the method by which to filter the results of the test execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resultTypeFilter` | [TestResultTypeFilter](shapes-3.md#testresulttypefilter) | yes |  | Specifies which results to filter. See [Test result details">Test results details](https://docs.aws.amazon.com/lexv2/latest/dg/test-results-details-test-set.html) for details about different types of results. |
| `conversationLevelTestResultsFilterBy` | [ConversationLevelTestResultsFilterBy](shapes-3.md#conversationleveltestresultsfilterby) | no |  | Contains information about the method for filtering Conversation level test results. |

### TestExecutionResultItems

- Kind: structure
- Contains the results of the test execution, grouped by type of results. See [Test result details">Test results details](https://docs.aws.amazon.com/lexv2/latest/dg/test-results-details-test-set.html) for details about different types of results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `overallTestResults` | [OverallTestResults](shapes-3.md#overalltestresults) | no |  | Overall results for the test execution, including the breakdown of conversations and single-input utterances. |
| `conversationLevelTestResults` | [ConversationLevelTestResults](shapes-3.md#conversationleveltestresults) | no |  | Results related to conversations in the test set, including metrics about success and failure of conversations and intent and slot failures. |
| `intentClassificationTestResults` | [IntentClassificationTestResults](shapes-3.md#intentclassificationtestresults) | no |  | Intent recognition results aggregated by intent name. The aggregated results contain success and failure rates of intent recognition, speech transcriptions, and end-to-end conversations. |
| `intentLevelSlotResolutionTestResults` | [IntentLevelSlotResolutionTestResults](shapes-3.md#intentlevelslotresolutiontestresults) | no |  | Slot resolution results aggregated by intent and slot name. The aggregated results contain success and failure rates of slot resolution, speech transcriptions, and end-to-end conversations |
| `utteranceLevelTestResults` | [UtteranceLevelTestResults](shapes-3.md#utteranceleveltestresults) | no |  | Results related to utterances in the test set. |

### TestExecutionSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `TestSetName` |  |
| `CreationDateTime` |  |

### TestExecutionSortBy

- Kind: structure
- Contains information about the method by which to sort the instances of test executions you have carried out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [TestExecutionSortAttribute](shapes-3.md#testexecutionsortattribute) | yes |  | Specifies whether to sort the test set executions by the date and time at which the test sets were created. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | Specifies whether to sort in ascending or descending order. |

### TestExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Waiting` |  |
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### TestExecutionSummary

- Kind: structure
- Summarizes metadata about the test execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testExecutionId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test execution. |
| `creationDateTime` | timestamp | no |  | The date and time at which the test execution was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time at which the test execution was last updated. |
| `testExecutionStatus` | [TestExecutionStatus](shapes-3.md#testexecutionstatus) | no |  | The current status of the test execution. |
| `testSetId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test set used in the test execution. |
| `testSetName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the test set used in the test execution. |
| `target` | [TestExecutionTarget](shapes-3.md#testexecutiontarget) | no |  | Contains information about the bot used for the test execution.. |
| `apiMode` | [TestExecutionApiMode](shapes-3.md#testexecutionapimode) | no |  | Specifies whether the API mode for the test execution is streaming or non-streaming. |
| `testExecutionModality` | [TestExecutionModality](shapes-3.md#testexecutionmodality) | no |  | Specifies whether the data used for the test execution is written or spoken. |

### TestExecutionTarget

- Kind: structure
- Contains information about the bot used for the test execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botAliasTarget` | [BotAliasTestExecutionTarget](shapes-1.md#botaliastestexecutiontarget) | no |  | Contains information about the bot alias used for the test execution. |

### TestResultMatchStatus

- Kind: enum

| Value | Description |
|---|---|
| `Matched` |  |
| `Mismatched` |  |
| `ExecutionError` |  |

### TestResultTypeFilter

- Kind: enum

| Value | Description |
|---|---|
| `OverallTestResults` |  |
| `ConversationLevelTestResults` |  |
| `IntentClassificationTestResults` |  |
| `SlotResolutionTestResults` |  |
| `UtteranceLevelResults` |  |

### TestSetDiscrepancyErrors

- Kind: structure
- Contains details about the errors in the test set discrepancy report

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentDiscrepancies` | list<[TestSetIntentDiscrepancyItem](shapes-3.md#testsetintentdiscrepancyitem)> | yes |  | Contains information about discrepancies found for intents between the test set and the bot. |
| `slotDiscrepancies` | list<[TestSetSlotDiscrepancyItem](shapes-3.md#testsetslotdiscrepancyitem)> | yes |  | Contains information about discrepancies found for slots between the test set and the bot. |

### TestSetDiscrepancyReportBotAliasTarget

- Kind: structure
- Contains information about the bot alias used for the test set discrepancy report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier for the bot alias. |
| `botAliasId` | string | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier for the bot associated with the bot alias. |
| `localeId` | string | yes |  | The unique identifier of the locale associated with the bot alias. |

### TestSetDiscrepancyReportResourceTarget

- Kind: structure
- Contains information about the resource used for the test set discrepancy report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botAliasTarget` | [TestSetDiscrepancyReportBotAliasTarget](shapes-3.md#testsetdiscrepancyreportbotaliastarget) | no |  | Contains information about the bot alias used as the resource for the test set discrepancy report. |

### TestSetDiscrepancyReportStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |

### TestSetExportSpecification

- Kind: structure
- Contains information about the test set that is exported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testSetId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test set. |

### TestSetGenerationDataSource

- Kind: structure
- Contains information about the data source from which the test set is generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversationLogsDataSource` | [ConversationLogsDataSource](shapes-1.md#conversationlogsdatasource) | no |  | Contains information about the bot from which the conversation logs are sourced. |

### TestSetGenerationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Generating` |  |
| `Ready` |  |
| `Failed` |  |
| `Pending` |  |

### TestSetImportInputLocation

- Kind: structure
- Contains information about the Amazon S3 location from which the test set is imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3BucketName` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the Amazon S3 bucket. |
| `s3Path` | string | yes | length 1..1024; pattern `^[\.\-\!\*\_\'\(\)a-zA-Z0-9][\.\-\!\*\_\'\(\)\/a-zA-Z0-9]*$` | The path inside the Amazon S3 bucket pointing to the test-set CSV file. |

### TestSetImportResourceSpecification

- Kind: structure
- Contains information about the test set that is imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testSetName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the test set. |
| `description` | string | no | length 0..2000 | The description of the test set. |
| `roleArn` | string | yes | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The Amazon Resource Name (ARN) of an IAM role that has permission to access the test set. |
| `storageLocation` | [TestSetStorageLocation](shapes-3.md#testsetstoragelocation) | yes |  | Contains information about the location that Amazon Lex uses to store the test-set. |
| `importInputLocation` | [TestSetImportInputLocation](shapes-3.md#testsetimportinputlocation) | yes |  | Contains information about the input location from where test-set should be imported. |
| `modality` | [TestSetModality](shapes-3.md#testsetmodality) | yes |  | Specifies whether the test-set being imported contains written or spoken data. |
| `testSetTags` | map<string, string> | no | length 0..200 | A list of tags to add to the test set. You can only add tags when you import/generate a new test set. You can't use the `UpdateTestSet` operation to update tags. To update tags, use the `TagResource` operation. |

### TestSetIntentDiscrepancyItem

- Kind: structure
- Contains information about discrepancy in an intent information between the test set and the bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the intent in the discrepancy report. |
| `errorMessage` | string | yes |  | The error message for a discrepancy for an intent between the test set and the bot. |

### TestSetModality

- Kind: enum

| Value | Description |
|---|---|
| `Text` |  |
| `Audio` |  |

### TestSetSlotDiscrepancyItem

- Kind: structure
- Contains information about discrepancy in a slot information between the test set and the bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the intent associated with the slot in the discrepancy report. |
| `slotName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the slot in the discrepancy report. |
| `errorMessage` | string | yes |  | The error message for a discrepancy for an intent between the test set and the bot. |

### TestSetSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `TestSetName` |  |
| `LastUpdatedDateTime` |  |

### TestSetSortBy

- Kind: structure
- Contains information about the methods by which to sort the test set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [TestSetSortAttribute](shapes-3.md#testsetsortattribute) | yes |  | Specifies whether to sort the test sets by name or by the time they were last updated. |
| `order` | [SortOrder](shapes-3.md#sortorder) | yes |  | Specifies whether to sort in ascending or descending order. |

### TestSetStatus

- Kind: enum

| Value | Description |
|---|---|
| `Importing` |  |
| `PendingAnnotation` |  |
| `Deleting` |  |
| `ValidationError` |  |
| `Ready` |  |

### TestSetStorageLocation

- Kind: structure
- Contains information about the location in which the test set is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3BucketName` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the Amazon S3 bucket in which the test set is stored. |
| `s3Path` | string | yes | length 1..1024; pattern `^[\.\-\!\*\_\'\(\)a-zA-Z0-9][\.\-\!\*\_\'\(\)\/a-zA-Z0-9]*$` | The path inside the Amazon S3 bucket where the test set is stored. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:[\w\-]+:kms:[\w\-]+:[\d]{12}:(?:key\/[\w\-]+\|alias\/[a-zA-Z0-9:\/_\-]{1,256})$` | The Amazon Resource Name (ARN) of an Amazon Web Services Key Management Service (KMS) key for encrypting the test set. |

### TestSetSummary

- Kind: structure
- Contains summary information about the test set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testSetId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test set. |
| `testSetName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the test set. |
| `description` | string | no | length 0..2000 | The description of the test set. |
| `modality` | [TestSetModality](shapes-3.md#testsetmodality) | no |  | Specifies whether the test set contains written or spoken data. |
| `status` | [TestSetStatus](shapes-3.md#testsetstatus) | no |  | The status of the test set. |
| `roleArn` | string | no | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The Amazon Resource Name (ARN) of an IAM role that has permission to access the test set. |
| `numTurns` | integer | no |  | The number of turns in the test set. |
| `storageLocation` | [TestSetStorageLocation](shapes-3.md#testsetstoragelocation) | no |  | Contains information about the location at which the test set is stored. |
| `creationDateTime` | timestamp | no |  | The date and time at which the test set was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time at which the test set was last updated. |

### TestSetTurnRecord

- Kind: structure
- Contains information about a turn in a test set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recordNumber` | long | yes | range 1..200000 | The record number associated with the turn. |
| `conversationId` | string | no | length 1..50; pattern `^([0-9a-zA-Z][_-]?)+$` | The unique identifier for the conversation associated with the turn. |
| `turnNumber` | integer | no | range 0..30 | The number of turns that has elapsed up to that turn. |
| `turnSpecification` | [TurnSpecification](shapes-3.md#turnspecification) | yes |  | Contains information about the agent or user turn depending upon type of turn. |

### TestSetTurnResult

- Kind: structure
- Contains information about the results of the analysis of a turn in the test set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agent` | [AgentTurnResult](shapes-2.md#agentturnresult) | no |  | Contains information about the agent messages in the turn. |
| `user` | [UserTurnResult](shapes-3.md#userturnresult) | no |  | Contains information about the user messages in the turn. |

### TextInputSpecification

- Kind: structure
- Specifies the text input specifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTimeoutMs` | integer | yes | range 1.. | Time for which a bot waits before re-prompting a customer for text input. |

### TextLogDestination

- Kind: structure
- Defines the Amazon CloudWatch Logs destination log group for conversation text logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatch` | [CloudWatchLogGroupLogDestination](shapes-1.md#cloudwatchloggrouplogdestination) | yes |  | Defines the Amazon CloudWatch Logs log group where text and metadata logs are delivered. |

### TextLogSetting

- Kind: structure
- Defines settings to enable text conversation logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Determines whether conversation logs should be stored for an alias. |
| `destination` | [TextLogDestination](shapes-3.md#textlogdestination) | yes |  |  |
| `selectiveLoggingEnabled` | boolean | no |  | The option to enable selective conversation log capture for text. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Your request rate is too high. Reduce the frequency of requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retryAfterSeconds` | integer | no | model default `0` | The number of seconds after which the user can invoke the API again. |
| `message` | string | no |  |  |

### TimeDimension

- Kind: enum

| Value | Description |
|---|---|
| `Hours` |  |
| `Days` |  |
| `Weeks` |  |

### TranscriptFilter

- Kind: structure
- The object representing the filter that Amazon Lex will use to select the appropriate transcript.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lexTranscriptFilter` | [LexTranscriptFilter](shapes-2.md#lextranscriptfilter) | no |  | The object representing the filter that Amazon Lex will use to select the appropriate transcript when the transcript format is the Amazon Lex format. |

### TranscriptFormat

- Kind: enum

| Value | Description |
|---|---|
| `Lex` |  |

### TranscriptSourceSetting

- Kind: structure
- Indicates the setting of the location where the transcript is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3BucketTranscriptSource` | [S3BucketTranscriptSource](shapes-3.md#s3buckettranscriptsource) | no |  | Indicates the setting of the Amazon S3 bucket where the transcript is stored. |

### TurnSpecification

- Kind: structure
- Contains information about the messages in the turn.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentTurn` | [AgentTurnSpecification](shapes-1.md#agentturnspecification) | no |  | Contains information about the agent messages in the turn. |
| `userTurn` | [UserTurnSpecification](shapes-3.md#userturnspecification) | no |  | Contains information about the user messages in the turn. |

### UnifiedSpeechSettings

- Kind: structure
- Unified configuration settings that combine speech recognition and synthesis capabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `speechFoundationModel` | [SpeechFoundationModel](shapes-3.md#speechfoundationmodel) | yes |  | The foundation model configuration to use for unified speech processing capabilities. |

### UserTurnInputSpecification

- Kind: structure
- Contains information about the user messages in the turn in the input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `utteranceInput` | [UtteranceInputSpecification](shapes-3.md#utteranceinputspecification) | yes |  | The utterance input in the user turn. |
| `requestAttributes` | map<string, string> | no |  | Request attributes of the user turn. |
| `sessionState` | [InputSessionStateSpecification](shapes-2.md#inputsessionstatespecification) | no |  | Contains information about the session state in the input. |

### UserTurnIntentOutput

- Kind: structure
- Contains information about the intent that is output for the turn by the test execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the intent. |
| `slots` | map<string, [UserTurnSlotOutput](shapes-3.md#userturnslotoutput)> | no |  | The slots associated with the intent. |

### UserTurnOutputSpecification

- Kind: structure
- Contains results that are output for the user turn by the test execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intent` | [UserTurnIntentOutput](shapes-3.md#userturnintentoutput) | yes |  | Contains information about the intent. |
| `activeContexts` | list<[ActiveContext](shapes-1.md#activecontext)> | no | length 0..20 | The contexts that are active in the turn. |
| `transcript` | string | no | length 1..1024 | The transcript that is output for the user turn by the test execution. |

### UserTurnResult

- Kind: structure
- Contains the results for the user turn by the test execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | [UserTurnInputSpecification](shapes-3.md#userturninputspecification) | yes |  | Contains information about the user messages in the turn in the input. |
| `expectedOutput` | [UserTurnOutputSpecification](shapes-3.md#userturnoutputspecification) | yes |  | Contains information about the expected output for the user turn. |
| `actualOutput` | [UserTurnOutputSpecification](shapes-3.md#userturnoutputspecification) | no |  | Contains information about the actual output for the user turn. |
| `errorDetails` | [ExecutionErrorDetails](shapes-2.md#executionerrordetails) | no |  |  |
| `endToEndResult` | [TestResultMatchStatus](shapes-3.md#testresultmatchstatus) | no |  | Specifies whether the expected and actual outputs match or not, or if there is an error in execution. |
| `intentMatchResult` | [TestResultMatchStatus](shapes-3.md#testresultmatchstatus) | no |  | Specifies whether the expected and actual intents match or not. |
| `slotMatchResult` | [TestResultMatchStatus](shapes-3.md#testresultmatchstatus) | no |  | Specifies whether the expected and actual slots match or not. |
| `speechTranscriptionResult` | [TestResultMatchStatus](shapes-3.md#testresultmatchstatus) | no |  | Specifies whether the expected and actual speech transcriptions match or not, or if there is an error in execution. |
| `conversationLevelResult` | [ConversationLevelResultDetail](shapes-3.md#conversationlevelresultdetail) | no |  | Contains information about the results related to the conversation associated with the user turn. |

### UserTurnSlotOutput

- Kind: structure
- Contains information about a slot output by the test set execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | no | length 1.. | The value output by the slot recognition. |
| `values` | list<[UserTurnSlotOutput](shapes-3.md#userturnslotoutput)> | no |  | Values that are output by the slot recognition. |
| `subSlots` | map<string, [UserTurnSlotOutput](shapes-3.md#userturnslotoutput)> | no |  | A list of items mapping the name of the subslots to information about those subslots. |

### UserTurnSpecification

- Kind: structure
- Contains information about the expected and input values for the user turn.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | [UserTurnInputSpecification](shapes-3.md#userturninputspecification) | yes |  | Contains information about the user messages in the turn in the input. |
| `expected` | [UserTurnOutputSpecification](shapes-3.md#userturnoutputspecification) | yes |  | Contains results about the expected output for the user turn. |

### UtteranceAggregationDuration

- Kind: structure
- Provides parameters for setting the time window and duration for aggregating utterance data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relativeAggregationDuration` | [RelativeAggregationDuration](shapes-3.md#relativeaggregationduration) | yes |  | The desired time window for aggregating utterances. |

### UtteranceAudioInputSpecification

- Kind: structure
- Contains information about the audio for an utterance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `audioFileS3Location` | string | yes | length 1..1024; pattern `^s3://([a-z0-9\\.-]+)/(.+)$` | Amazon S3 file pointing to the audio. |

### UtteranceBotResponse

- Kind: structure
- An object that contains a response to the utterance from the bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | string | no |  | The text of the response to the utterance from the bot. |
| `contentType` | [UtteranceContentType](shapes-3.md#utterancecontenttype) | no |  | The type of the response. The following values are possible:<br>- `PlainText` – A plain text string.<br>- `CustomPayload` – A response string that you can customize to include data or metadata for your application.<br>- `SSML` – A string that includes Speech Synthesis Markup Language to customize the audio response.<br>- `ImageResponseCard` – An image with buttons that the customer can select. See [ImageResponseCard](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_runtime_ImageResponseCard.html) for more information. |
| `imageResponseCard` | [ImageResponseCard](shapes-2.md#imageresponsecard) | no |  |  |

### UtteranceContentType

- Kind: enum

| Value | Description |
|---|---|
| `PlainText` |  |
| `CustomPayload` |  |
| `SSML` |  |
| `ImageResponseCard` |  |

### UtteranceDataSortBy

- Kind: structure
- An object specifying the measure and method by which to sort the utterance data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsUtteranceSortByName](shapes-1.md#analyticsutterancesortbyname) | yes |  | The measure by which to sort the utterance analytics data.<br>- `Count` – The number of utterances.<br>- `UtteranceTimestamp` – The date and time of the utterance. |
| `order` | [AnalyticsSortOrder](shapes-1.md#analyticssortorder) | yes |  | Specifies whether to sort the results in ascending or descending order. |

### UtteranceInputSpecification

- Kind: structure
- Contains information about input of an utterance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textInput` | string | no | length 1..1024 | A text input transcription of the utterance. It is only applicable for test-sets containing text data. |
| `audioInput` | [UtteranceAudioInputSpecification](shapes-3.md#utteranceaudioinputspecification) | no |  | Contains information about the audio input for an utterance. |

### UtteranceLevelTestResultItem

- Kind: structure
- Contains information about multiple utterances in the results of a test set execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recordNumber` | long | yes | range 1..200000 | The record number of the result. |
| `conversationId` | string | no | length 1..50; pattern `^([0-9a-zA-Z][_-]?)+$` | The unique identifier for the conversation associated with the result. |
| `turnResult` | [TestSetTurnResult](shapes-3.md#testsetturnresult) | yes |  | Contains information about the turn associated with the result. |

### UtteranceLevelTestResults

- Kind: structure
- Contains information about the utterances in the results of the test set execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[UtteranceLevelTestResultItem](shapes-3.md#utteranceleveltestresultitem)> | yes |  | Contains information about an utterance in the results of the test set execution. |

### UtteranceSpecification

- Kind: structure
- An object containing information about a specific utterance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botAliasId` | string | no | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The identifier of the alias of the bot that the utterance was made to. |
| `botVersion` | string | no | length 1..5; pattern `^[0-9]+$` | The version of the bot that the utterance was made to. |
| `localeId` | string | no |  | The locale of the bot that the utterance was made to. |
| `sessionId` | string | no | pattern `^[0-9a-zA-Z._:-]$` | The identifier of the session that the utterance was made in. |
| `channel` | string | no | length 1..50 | The channel that is integrated with the bot that the utterance was made to. |
| `mode` | [AnalyticsModality](shapes-1.md#analyticsmodality) | no |  | The mode of the session. The possible values are as follows:<br>- `Speech` – The session consisted of spoken dialogue.<br>- `Text` – The session consisted of written dialogue.<br>- `DTMF` – The session consisted of touch-tone keypad (Dual Tone Multi-Frequency) key presses.<br>- `MultiMode` – The session consisted of multiple modes. |
| `conversationStartTime` | timestamp | no |  | The date and time when the conversation in which the utterance took place began. A conversation is defined as a unique combination of a `sessionId` and an `originatingRequestId`. |
| `conversationEndTime` | timestamp | no |  | The date and time when the conversation in which the utterance took place ended. A conversation is defined as a unique combination of a `sessionId` and an `originatingRequestId`. |
| `utterance` | string | no |  | The text of the utterance. |
| `utteranceTimestamp` | timestamp | no |  | The date and time when the utterance took place. |
| `audioVoiceDurationMillis` | long | no |  | The duration in milliseconds of the audio associated with the utterance. |
| `utteranceUnderstood` | boolean | no | model default `false` | Specifies whether the bot understood the utterance or not. |
| `inputType` | string | no |  | The input type of the utterance. The possible values are as follows:<br>- PCM format: audio data must be in little-endian byte order.<br>- `audio/l16; rate=16000; channels=1`<br>- `audio/x-l16; sample-rate=16000; channel-count=1`<br>- `audio/lpcm; sample-rate=8000; sample-size-bits=16; channel-count=1; is-big-endian=false`<br>- Opus format<br>- `audio/x-cbr-opus-with-preamble;preamble-size=0;bit-rate=256000;frame-size-milliseconds=4`<br>- Text format<br>- `text/plain; charset=utf-8` |
| `outputType` | string | no |  | The output type of the utterance. The possible values are as follows:<br>- `audio/mpeg`<br>- `audio/ogg`<br>- `audio/pcm (16 KHz)`<br>- `audio/` (defaults to `mpeg`)<br>- `text/plain; charset=utf-8` |
| `associatedIntentName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the intent that the utterance is associated to. |
| `associatedSlotName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the slot that the utterance is associated to. |
| `intentState` | [IntentState](shapes-2.md#intentstate) | no |  | The state of the intent that the utterance is associated to. |
| `dialogActionType` | string | no |  | The type of dialog action that the utterance is associated to. See the `type` field in [DialogAction](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_runtime_DialogAction.html) for more information. |
| `botResponseAudioVoiceId` | string | no |  | The identifier for the audio of the bot response. |
| `slotsFilledInSession` | string | no |  | The slots that have been filled in the session by the time of the utterance. |
| `utteranceRequestId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the request associated with the utterance. |
| `botResponses` | list<[UtteranceBotResponse](shapes-3.md#utterancebotresponse)> | no |  | A list of objects containing information about the bot response to the utterance. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- One of the input parameters in your request isn't valid. Check the parameters and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### VoiceEngine

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `neural` |  |
| `long-form` |  |
| `generative` |  |

### VoiceSettings

- Kind: structure
- Defines settings for using an Amazon Polly voice to communicate with a user.<br>Valid values include:<br>- `standard`<br>- `neural`<br>- `long-form`<br>- `generative`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `engine` | [VoiceEngine](shapes-3.md#voiceengine) | no |  | Indicates the type of Amazon Polly voice that Amazon Lex should use for voice interaction with the user. For more information, see the [`engine` parameter of the `SynthesizeSpeech` operation](https://docs.aws.amazon.com/polly/latest/dg/API_SynthesizeSpeech.html#polly-SynthesizeSpeech-request-Engine) in the Amazon Polly developer guide.<br>If you do not specify a value, the default is `standard`. |
| `voiceId` | string | yes |  | The identifier of the Amazon Polly voice to use. |

### WaitAndContinueSpecification

- Kind: structure
- Specifies the prompts that Amazon Lex uses while a bot is waiting for customer input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `waitingResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  | The response that Amazon Lex sends to indicate that the bot is waiting for the conversation to continue. Required unless the bot locale's `assistedNluMode` is `DialogManager`. |
| `continueResponse` | [ResponseSpecification](shapes-2.md#responsespecification) | no |  | The response that Amazon Lex sends to indicate that the bot is ready to continue the conversation. Required unless the bot locale's `assistedNluMode` is `DialogManager`. |
| `stillWaitingResponse` | [StillWaitingResponseSpecification](shapes-3.md#stillwaitingresponsespecification) | no |  | A response that Amazon Lex sends periodically to the user to indicate that the bot is still waiting for input from the user. |
| `active` | boolean | no |  | Specifies whether the bot will wait for a user to respond. When this field is false, wait and continue responses for a slot aren't used. If the `active` field isn't specified, the default is true. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json
---

# Amazon Lex Model Building V2 data types (lex-models-v2) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lex-models-v2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json#L163-L173 (shape `AggregatedUtterancesFilterName`, lines 163-173 of the model file, verbatim):

```json
    "com.amazonaws.lexmodelsv2#AggregatedUtterancesFilterName": {
      "type": "enum",
      "members": {
        "Utterance": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Utterance"
          }
        }
      }
    },
```

## Options / Props

### ActiveContext

- Kind: structure
- The active context used in the test execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of active context. |

### AdvancedRecognitionSetting

- Kind: structure
- Provides settings that enable advanced recognition settings for slot values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `audioRecognitionStrategy` | [AudioRecognitionStrategy](shapes-1.md#audiorecognitionstrategy) | no |  | Enables using the slot values as a custom vocabulary for recognizing user utterances. |

### AgentTurnSpecification

- Kind: structure
- The specification of an agent turn.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentPrompt` | string | yes | length 1..1024 | The agent prompt for the agent turn in a test set. |

### AggregatedUtterancesFilter

- Kind: structure
- Filters responses returned by the `ListAggregatedUtterances` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AggregatedUtterancesFilterName](shapes-1.md#aggregatedutterancesfiltername) | yes |  | The name of the field to filter the utterance list. |
| `values` | list<string> | yes | length 1..1 | The value to use for filtering the list of bots. |
| `operator` | [AggregatedUtterancesFilterOperator](shapes-1.md#aggregatedutterancesfilteroperator) | yes |  | The operator to use for the filter. Specify `EQ` when the `ListAggregatedUtterances` operation should return only utterances that equal the specified value. Specify `CO` when the `ListAggregatedUtterances` operation should return utterances that contain the specified value. |

### AggregatedUtterancesFilterName

- Kind: enum

| Value | Description |
|---|---|
| `Utterance` |  |

### AggregatedUtterancesFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `CO` |  |
| `EQ` |  |

### AggregatedUtterancesSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `HitCount` |  |
| `MissedCount` |  |

### AggregatedUtterancesSummary

- Kind: structure
- Provides summary information for aggregated utterances. The `ListAggregatedUtterances` operations combines all instances of the same utterance into a single aggregated summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `utterance` | string | no |  | The text of the utterance. If the utterance was used with the `RecognizeUtterance` operation, the text is the transcription of the audio utterance. |
| `hitCount` | integer | no |  | The number of times that the utterance was detected by Amazon Lex during the time period. When an utterance is detected, it activates an intent or a slot. |
| `missedCount` | integer | no |  | The number of times that the utterance was missed by Amazon Lex An utterance is missed when it doesn't activate an intent or slot. |
| `utteranceFirstRecordedInAggregationDuration` | timestamp | no |  | The date and time that the utterance was first recorded in the time window for aggregation. An utterance may have been sent to Amazon Lex before that time, but only utterances within the time window are counted. |
| `utteranceLastRecordedInAggregationDuration` | timestamp | no |  | The last date and time that an utterance was recorded in the time window for aggregation. An utterance may be sent to Amazon Lex after that time, but only utterances within the time window are counted. |
| `containsDataFromDeletedResources` | boolean | no |  | Aggregated utterance data may contain utterances from versions of your bot that have since been deleted. When the aggregated contains this kind of data, this field is set to true. |

### AllowedInputTypes

- Kind: structure
- Specifies the allowed input types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowAudioInput` | boolean | yes |  | Indicates whether audio input is allowed. |
| `allowDTMFInput` | boolean | yes |  | Indicates whether DTMF input is allowed. |

### AnalysisScope

- Kind: enum
- The scope of analysis to perform on the bot.<br>Valid values include:<br>- `BotLocale`

| Value | Description |
|---|---|
| `BotLocale` |  |

### AnalyticsBinByName

- Kind: enum

| Value | Description |
|---|---|
| `ConversationStartTime` |  |
| `UtteranceTimestamp` |  |

### AnalyticsBinBySpecification

- Kind: structure
- Contains the time metric, interval, and method by which to bin the analytics data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsBinByName](shapes-1.md#analyticsbinbyname) | yes |  | Specifies the time metric by which to bin the analytics data. |
| `interval` | [AnalyticsInterval](shapes-1.md#analyticsinterval) | yes |  | Specifies the interval of time by which to bin the analytics data. |
| `order` | [AnalyticsSortOrder](shapes-1.md#analyticssortorder) | no |  | Specifies whether to bin the analytics data in ascending or descending order. If this field is left blank, the default order is by the key of the bin in descending order. |

### AnalyticsBinKey

- Kind: structure
- An object containing the criterion by which to bin the results and the value that defines that bin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsBinByName](shapes-1.md#analyticsbinbyname) | no |  | The criterion by which to bin the results. |
| `value` | long | no |  | The value of the criterion that defines the bin. |

### AnalyticsCommonFilterName

- Kind: enum

| Value | Description |
|---|---|
| `BotAliasId` |  |
| `BotVersion` |  |
| `LocaleId` |  |
| `Modality` |  |
| `Channel` |  |

### AnalyticsFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQ` |  |
| `GT` |  |
| `LT` |  |

### AnalyticsIntentField

- Kind: enum

| Value | Description |
|---|---|
| `IntentName` |  |
| `IntentEndState` |  |
| `IntentLevel` |  |

### AnalyticsIntentFilter

- Kind: structure
- Contains fields describing a condition by which to filter the intents. The expression may be understood as `name` `operator` `values`. For example:<br>- `IntentName CO Book` – The intent name contains the string "Book."<br>- `BotVersion EQ 2` – The bot version is equal to two.<br>The operators that each filter supports are listed below:<br>- `BotAlias` – `EQ`.<br>- `BotVersion` – `EQ`.<br>- `LocaleId` – `EQ`.<br>- `Modality` – `EQ`.<br>- `Channel` – `EQ`.<br>- `SessionId` – `EQ`.<br>- `OriginatingRequestId` – `EQ`.<br>- `IntentName` – `EQ`, `CO`.<br>- `IntentEndState` – `EQ`, `CO`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsIntentFilterName](shapes-1.md#analyticsintentfiltername) | yes |  | The category by which to filter the intents. The descriptions for each option are as follows:<br>- `BotAlias` – The name of the bot alias.<br>- `BotVersion` – The version of the bot.<br>- `LocaleId` – The locale of the bot.<br>- `Modality` – The modality of the session with the bot (audio, DTMF, or text).<br>- `Channel` – The channel that the bot is integrated with.<br>- `SessionId` – The identifier of the session with the bot.<br>- `OriginatingRequestId` – The identifier of the first request in a session.<br>- `IntentName` – The name of the intent.<br>- `IntentEndState` – The final state of the intent. |
| `operator` | [AnalyticsFilterOperator](shapes-1.md#analyticsfilteroperator) | yes |  | The operation by which to filter the category. The following operations are possible:<br>- `CO` – Contains<br>- `EQ` – Equals<br>- `GT` – Greater than<br>- `LT` – Less than<br>The operators that each filter supports are listed below:<br>- `BotAlias` – `EQ`.<br>- `BotVersion` – `EQ`.<br>- `LocaleId` – `EQ`.<br>- `Modality` – `EQ`.<br>- `Channel` – `EQ`.<br>- `SessionId` – `EQ`.<br>- `OriginatingRequestId` – `EQ`.<br>- `IntentName` – `EQ`, `CO`.<br>- `IntentEndState` – `EQ`, `CO`. |
| `values` | list<string> | yes | length 1..5 | An array containing the values of the category by which to apply the operator to filter the results. You can provide multiple values if the operator is `EQ` or `CO`. If you provide multiple values, you filter for results that equal/contain any of the values. For example, if the `name`, `operator`, and `values` fields are `Modality`, `EQ`, and `[Speech, Text]`, the operation filters for results where the modality was either `Speech` or `Text`. |

### AnalyticsIntentFilterName

- Kind: enum

| Value | Description |
|---|---|
| `BotAliasId` |  |
| `BotVersion` |  |
| `LocaleId` |  |
| `Modality` |  |
| `Channel` |  |
| `SessionId` |  |
| `OriginatingRequestId` |  |
| `IntentName` |  |
| `IntentEndState` |  |

### AnalyticsIntentGroupByKey

- Kind: structure
- Contains the category by which the intent analytics were grouped and a member of that category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsIntentField](shapes-1.md#analyticsintentfield) | no |  | A category by which the intent analytics were grouped. |
| `value` | string | no |  | A member of the category by which the intent analytics were grouped. |

### AnalyticsIntentGroupBySpecification

- Kind: structure
- Contains the category by which to group the intents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsIntentField](shapes-1.md#analyticsintentfield) | yes |  | Specifies whether to group the intent stages by their name or their end state. |

### AnalyticsIntentMetric

- Kind: structure
- Contains the metric and the summary statistic you want to calculate, and the order in which to sort the results, for the intents in the bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsIntentMetricName](shapes-1.md#analyticsintentmetricname) | yes |  | The metric for which you want to get intent summary statistics.<br>- `Count` – The number of times the intent was invoked.<br>- `Success` – The number of times the intent succeeded.<br>- `Failure` – The number of times the intent failed.<br>- `Switched` – The number of times there was a switch to a different intent.<br>- `Dropped` – The number of times the user dropped the intent. |
| `statistic` | [AnalyticsMetricStatistic](shapes-1.md#analyticsmetricstatistic) | yes |  | The summary statistic to calculate.<br>- `Sum` – The total count for the category you provide in `name`.<br>- `Average` – The total count divided by the number of intents in the category you provide in `name`.<br>- `Max` – The highest count in the category you provide in `name`. |
| `order` | [AnalyticsSortOrder](shapes-1.md#analyticssortorder) | no |  | Specifies whether to sort the results in ascending or descending order. |

### AnalyticsIntentMetricName

- Kind: enum

| Value | Description |
|---|---|
| `Count` |  |
| `Success` |  |
| `Failure` |  |
| `Switched` |  |
| `Dropped` |  |

### AnalyticsIntentMetricResult

- Kind: structure
- An object containing the results for the intent metric you requested.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsIntentMetricName](shapes-1.md#analyticsintentmetricname) | no |  | The metric that you requested. See [Key definitions](https://docs.aws.amazon.com/lexv2/latest/dg/analytics-key-definitions.html) for more details about these metrics.<br>- `Count` – The number of times the intent was invoked.<br>- `Success` – The number of times the intent succeeded.<br>- `Failure` – The number of times the intent failed.<br>- `Switched` – The number of times there was a switch to a different intent.<br>- `Dropped` – The number of times the user dropped the intent. |
| `statistic` | [AnalyticsMetricStatistic](shapes-1.md#analyticsmetricstatistic) | no |  | The statistic that you requested to calculate.<br>- `Sum` – The total count for the category you provide in `name`.<br>- `Average` – The total count divided by the number of intents in the category you provide in `name`.<br>- `Max` – The highest count in the category you provide in `name`. |
| `value` | double | no |  | The value of the summary statistic for the metric that you requested. |

### AnalyticsIntentNodeSummary

- Kind: structure
- An object containing information about the requested path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the intent at the end of the requested path. |
| `intentPath` | string | no | length 1..1024 | The path. |
| `intentCount` | integer | no |  | The total number of sessions that follow the given path to the given intent. |
| `intentLevel` | integer | no | range 0..100 | The number of intents up to and including the requested path. |
| `nodeType` | [AnalyticsNodeType](shapes-1.md#analyticsnodetype) | no |  | Specifies whether the node is the end of a path (`Exit`) or not (`Inner`). |

### AnalyticsIntentResult

- Kind: structure
- An object containing the results for the intent metrics you requested and the bin and/or group(s) they refer to, if applicable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `binKeys` | list<[AnalyticsBinKey](shapes-1.md#analyticsbinkey)> | no | length 1..1 | A list of objects containing the criteria you requested for binning results and the values of the bins. |
| `groupByKeys` | list<[AnalyticsIntentGroupByKey](shapes-1.md#analyticsintentgroupbykey)> | no |  | A list of objects containing the criteria you requested for grouping results and the values of the groups. |
| `metricsResults` | list<[AnalyticsIntentMetricResult](shapes-1.md#analyticsintentmetricresult)> | no |  | A list of objects, each of which contains a metric you want to list, the statistic for the metric you want to return, and the method by which to organize the results. |

### AnalyticsIntentStageField

- Kind: enum

| Value | Description |
|---|---|
| `IntentStageName` |  |
| `SwitchedToIntent` |  |

### AnalyticsIntentStageFilter

- Kind: structure
- Contains fields describing a condition by which to filter the intent stages. The expression may be understood as `name` `operator` `values`. For example:<br>- `IntentName CO Book` – The intent name contains the string "Book."<br>- `BotVersion EQ 2` – The bot version is equal to two.<br>The operators that each filter supports are listed below:<br>- `BotAlias` – `EQ`.<br>- `BotVersion` – `EQ`.<br>- `LocaleId` – `EQ`.<br>- `Modality` – `EQ`.<br>- `Channel` – `EQ`.<br>- `SessionId` – `EQ`.<br>- `OriginatingRequestId` – `EQ`.<br>- `IntentName` – `EQ`, `CO`.<br>- `IntentStageName` – `EQ`, `CO`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsIntentStageFilterName](shapes-1.md#analyticsintentstagefiltername) | yes |  | The category by which to filter the intent stages. The descriptions for each option are as follows:<br>- `BotAlias` – The name of the bot alias.<br>- `BotVersion` – The version of the bot.<br>- `LocaleId` – The locale of the bot.<br>- `Modality` – The modality of the session with the bot (audio, DTMF, or text).<br>- `Channel` – The channel that the bot is integrated with.<br>- `SessionId` – The identifier of the session with the bot.<br>- `OriginatingRequestId` – The identifier of the first request in a session.<br>- `IntentName` – The name of the intent.<br>- `IntentStageName` – The stage in the intent. |
| `operator` | [AnalyticsFilterOperator](shapes-1.md#analyticsfilteroperator) | yes |  | The operation by which to filter the category. The following operations are possible:<br>- `CO` – Contains<br>- `EQ` – Equals<br>- `GT` – Greater than<br>- `LT` – Less than<br>The operators that each filter supports are listed below:<br>- `BotAlias` – `EQ`.<br>- `BotVersion` – `EQ`.<br>- `LocaleId` – `EQ`.<br>- `Modality` – `EQ`.<br>- `Channel` – `EQ`.<br>- `SessionId` – `EQ`.<br>- `OriginatingRequestId` – `EQ`.<br>- `IntentName` – `EQ`, `CO`.<br>- `IntentStageName` – `EQ`, `CO`. |
| `values` | list<string> | yes | length 1..5 | An array containing the values of the category by which to apply the operator to filter the results. You can provide multiple values if the operator is `EQ` or `CO`. If you provide multiple values, you filter for results that equal/contain any of the values. For example, if the `name`, `operator`, and `values` fields are `Modality`, `EQ`, and `[Speech, Text]`, the operation filters for results where the modality was either `Speech` or `Text`. |

### AnalyticsIntentStageFilterName

- Kind: enum

| Value | Description |
|---|---|
| `BotAliasId` |  |
| `BotVersion` |  |
| `LocaleId` |  |
| `Modality` |  |
| `Channel` |  |
| `SessionId` |  |
| `OriginatingRequestId` |  |
| `IntentName` |  |
| `IntentStageName` |  |

### AnalyticsIntentStageGroupByKey

- Kind: structure
- Contains the category by which the intent stage analytics and the values for that category were grouped.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsIntentStageField](shapes-1.md#analyticsintentstagefield) | no |  | A category by which the intent stage analytics were grouped. |
| `value` | string | no |  | A member of the category by which the intent stage analytics were grouped. |

### AnalyticsIntentStageGroupBySpecification

- Kind: structure
- Contains the category by which to group the intent stages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsIntentStageField](shapes-1.md#analyticsintentstagefield) | yes |  | Specifies whether to group the intent stages by their name or the intent to which the session was switched. |

### AnalyticsIntentStageMetric

- Kind: structure
- Contains the metric and the summary statistic you want to calculate, and the order in which to sort the results, for the intent stages across the user sessions with the bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsIntentStageMetricName](shapes-1.md#analyticsintentstagemetricname) | yes |  | The metric for which you want to get intent stage summary statistics. See [Key definitions](https://docs.aws.amazon.com/lexv2/latest/dg/analytics-key-definitions.html) for more details about these metrics.<br>- `Count` – The number of times the intent stage occurred.<br>- `Success` – The number of times the intent stage succeeded.<br>- `Failure` – The number of times the intent stage failed.<br>- `Dropped` – The number of times the user dropped the intent stage.<br>- `Retry` – The number of times the bot tried to elicit a response from the user at this stage. |
| `statistic` | [AnalyticsMetricStatistic](shapes-1.md#analyticsmetricstatistic) | yes |  | The summary statistic to calculate.<br>- `Sum` – The total count for the category you provide in `name`.<br>- `Average` – The total count divided by the number of intent stages in the category you provide in `name`.<br>- `Max` – The highest count in the category you provide in `name`. |
| `order` | [AnalyticsSortOrder](shapes-1.md#analyticssortorder) | no |  | Specifies whether to sort the results in ascending or descending order of the summary statistic (`value` in the response). |

### AnalyticsIntentStageMetricName

- Kind: enum

| Value | Description |
|---|---|
| `Count` |  |
| `Success` |  |
| `Failed` |  |
| `Dropped` |  |
| `Retry` |  |

### AnalyticsIntentStageMetricResult

- Kind: structure
- An object containing the results for an intent stage metric you requested.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsIntentStageMetricName](shapes-1.md#analyticsintentstagemetricname) | no |  | The metric that you requested.<br>- `Count` – The number of times the intent stage occurred.<br>- `Success` – The number of times the intent stage succeeded.<br>- `Failure` – The number of times the intent stage failed.<br>- `Dropped` – The number of times the user dropped the intent stage.<br>- `Retry` – The number of times the bot tried to elicit a response from the user at this stage. |
| `statistic` | [AnalyticsMetricStatistic](shapes-1.md#analyticsmetricstatistic) | no |  | The summary statistic that you requested to calculate.<br>- `Sum` – The total count for the category you provide in `name`.<br>- `Average` – The total count divided by the number of intent stages in the category you provide in `name`.<br>- `Max` – The highest count in the category you provide in `name`. |
| `value` | double | no |  | The value of the summary statistic for the metric that you requested. |

### AnalyticsIntentStageResult

- Kind: structure
- An object containing the results for the intent stage metrics you requested and the bin and/or group they refer to, if applicable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `binKeys` | list<[AnalyticsBinKey](shapes-1.md#analyticsbinkey)> | no | length 1..1 | A list of objects containing the criteria you requested for binning results and the values of the bins. |
| `groupByKeys` | list<[AnalyticsIntentStageGroupByKey](shapes-1.md#analyticsintentstagegroupbykey)> | no |  | A list of objects containing the criteria you requested for grouping results and the values of the bins. |
| `metricsResults` | list<[AnalyticsIntentStageMetricResult](shapes-1.md#analyticsintentstagemetricresult)> | no |  | A list of objects, each of which contains a metric you want to list, the statistic for the metric you want to return, and the method by which to organize the results. |

### AnalyticsInterval

- Kind: enum

| Value | Description |
|---|---|
| `OneHour` |  |
| `OneDay` |  |

### AnalyticsMetricStatistic

- Kind: enum

| Value | Description |
|---|---|
| `Sum` |  |
| `Avg` |  |
| `Max` |  |

### AnalyticsModality

- Kind: enum

| Value | Description |
|---|---|
| `Speech` |  |
| `Text` |  |
| `DTMF` |  |
| `MultiMode` |  |

### AnalyticsNodeType

- Kind: enum

| Value | Description |
|---|---|
| `Inner` |  |
| `Exit` |  |

### AnalyticsPathFilter

- Kind: structure
- Contains fields describing a condition by which to filter the paths. The expression may be understood as `name` `operator` `values`. For example:<br>- `LocaleId EQ en` – The locale is "en".<br>- `BotVersion EQ 2` – The bot version is equal to two.<br>The operators that each filter supports are listed below:<br>- `BotAlias` – `EQ`.<br>- `BotVersion` – `EQ`.<br>- `LocaleId` – `EQ`.<br>- `Modality` – `EQ`.<br>- `Channel` – `EQ`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsCommonFilterName](shapes-1.md#analyticscommonfiltername) | yes |  | The category by which to filter the intent paths. The descriptions for each option are as follows:<br>- `BotAlias` – The name of the bot alias.<br>- `BotVersion` – The version of the bot.<br>- `LocaleId` – The locale of the bot.<br>- `Modality` – The modality of the session with the bot (audio, DTMF, or text).<br>- `Channel` – The channel that the bot is integrated with. |
| `operator` | [AnalyticsFilterOperator](shapes-1.md#analyticsfilteroperator) | yes |  | The operation by which to filter the category. The following operations are possible:<br>- `CO` – Contains<br>- `EQ` – Equals<br>- `GT` – Greater than<br>- `LT` – Less than<br>The operators that each filter supports are listed below:<br>- `BotAlias` – `EQ`.<br>- `BotVersion` – `EQ`.<br>- `LocaleId` – `EQ`.<br>- `Modality` – `EQ`.<br>- `Channel` – `EQ`. |
| `values` | list<string> | yes | length 1..5 | An array containing the values of the category by which to apply the operator to filter the results. You can provide multiple values if the operator is `EQ` or `CO`. If you provide multiple values, you filter for results that equal/contain any of the values. For example, if the `name`, `operator`, and `values` fields are `Modality`, `EQ`, and `[Speech, Text]`, the operation filters for results where the modality was either `Speech` or `Text`. |

### AnalyticsSessionField

- Kind: enum

| Value | Description |
|---|---|
| `ConversationEndState` |  |
| `LocaleId` |  |

### AnalyticsSessionFilter

- Kind: structure
- Contains fields describing a condition by which to filter the sessions. The expression may be understood as `name` `operator` `values`. For example:<br>- `LocaleId EQ en` – The locale is "en".<br>- `Duration GT 200` – The duration is greater than 200 seconds.<br>The operators that each filter supports are listed below:<br>- `BotAlias` – `EQ`.<br>- `BotVersion` – `EQ`.<br>- `LocaleId` – `EQ`.<br>- `Modality` – `EQ`.<br>- `Channel` – `EQ`.<br>- `Duration` – `EQ`, `GT`, `LT`.<br>- `conversationEndState` – `EQ`, `CO`.<br>- `SessionId` – `EQ`.<br>- `OriginatingRequestId` – `EQ`.<br>- `IntentPath` – `EQ`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsSessionFilterName](shapes-1.md#analyticssessionfiltername) | yes |  | The category by which to filter the sessions. The descriptions for each option are as follows:<br>- `BotAlias` – The name of the bot alias.<br>- `BotVersion` – The version of the bot.<br>- `LocaleId` – The locale of the bot.<br>- `Modality` – The modality of the session with the bot (audio, DTMF, or text).<br>- `Channel` – The channel that the bot is integrated with.<br>- `Duration` – The duration of the session.<br>- `conversationEndState` – The final state of the session.<br>- `SessionId` – The identifier of the session with the bot.<br>- `OriginatingRequestId` – The identifier of the first request in a session.<br>- `IntentPath` – The order of intents taken in a session. |
| `operator` | [AnalyticsFilterOperator](shapes-1.md#analyticsfilteroperator) | yes |  | The operation by which to filter the category. The following operations are possible:<br>- `CO` – Contains<br>- `EQ` – Equals<br>- `GT` – Greater than<br>- `LT` – Less than<br>The operators that each filter supports are listed below:<br>- `BotAlias` – `EQ`.<br>- `BotVersion` – `EQ`.<br>- `LocaleId` – `EQ`.<br>- `Modality` – `EQ`.<br>- `Channel` – `EQ`.<br>- `Duration` – `EQ`, `GT`, `LT`.<br>- `conversationEndState` – `EQ`, `CO`.<br>- `SessionId` – `EQ`.<br>- `OriginatingRequestId` – `EQ`.<br>- `IntentPath` – `EQ`. |
| `values` | list<string> | yes | length 1..5 | An array containing the values of the category by which to apply the operator to filter the results. You can provide multiple values if the operator is `EQ` or `CO`. If you provide multiple values, you filter for results that equal/contain any of the values. For example, if the `name`, `operator`, and `values` fields are `Modality`, `EQ`, and `[Speech, Text]`, the operation filters for results where the modality was either `Speech` or `Text`. |

### AnalyticsSessionFilterName

- Kind: enum

| Value | Description |
|---|---|
| `BotAliasId` |  |
| `BotVersion` |  |
| `LocaleId` |  |
| `Modality` |  |
| `Channel` |  |
| `Duration` |  |
| `ConversationEndState` |  |
| `SessionId` |  |
| `OriginatingRequestId` |  |
| `IntentPath` |  |

### AnalyticsSessionGroupByKey

- Kind: structure
- Contains the category by which the session analytics were grouped and a member of that category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsSessionField](shapes-1.md#analyticssessionfield) | no |  | The category by which the session analytics were grouped. |
| `value` | string | no |  | A member of the category by which the session analytics were grouped. |

### AnalyticsSessionGroupBySpecification

- Kind: structure
- Contains the category by which to group the sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsSessionField](shapes-1.md#analyticssessionfield) | yes |  | Specifies whether to group the session by their end state or their locale. |

### AnalyticsSessionMetric

- Kind: structure
- Contains the metric and the summary statistic you want to calculate, and the order in which to sort the results, for the user sessions with the bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsSessionMetricName](shapes-1.md#analyticssessionmetricname) | yes |  | The metric for which you want to get session summary statistics.<br>- `Count` – The number of sessions.<br>- `Success` – The number of sessions that succeeded.<br>- `Failure` – The number of sessions that failed.<br>- `Dropped` – The number of sessions that the user dropped.<br>- `Duration` – The duration of sessions.<br>- `TurnsPerSession` – The number of turns in the sessions.<br>- `Concurrency` – The number of sessions occurring in the same period of time. |
| `statistic` | [AnalyticsMetricStatistic](shapes-1.md#analyticsmetricstatistic) | yes |  | The summary statistic to calculate.<br>- `Sum` – The total count for the category you provide in `name`.<br>- `Average` – The total count divided by the number of sessions in the category you provide in `name`.<br>- `Max` – The highest count in the category you provide in `name`. |
| `order` | [AnalyticsSortOrder](shapes-1.md#analyticssortorder) | no |  | Specifies whether to sort the results in ascending or descending order. |

### AnalyticsSessionMetricName

- Kind: enum

| Value | Description |
|---|---|
| `Count` |  |
| `Success` |  |
| `Failure` |  |
| `Dropped` |  |
| `Duration` |  |
| `TurnsPerConversation` |  |
| `Concurrency` |  |

### AnalyticsSessionMetricResult

- Kind: structure
- An object containing the results for a session metric you requested.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsSessionMetricName](shapes-1.md#analyticssessionmetricname) | no |  | The metric that you requested.<br>- `Count` – The number of sessions.<br>- `Success` – The number of sessions that succeeded.<br>- `Failure` – The number of sessions that failed.<br>- `Dropped` – The number of sessions that the user dropped.<br>- `Duration` – The duration of sessions.<br>- `TurnPersession` – The number of turns in the sessions.<br>- `Concurrency` – The number of sessions occurring in the same period of time. |
| `statistic` | [AnalyticsMetricStatistic](shapes-1.md#analyticsmetricstatistic) | no |  | The summary statistic that you requested to calculate.<br>- `Sum` – The total count for the category you provide in `name`.<br>- `Average` – The total count divided by the number of sessions in the category you provide in `name`.<br>- `Max` – The highest count in the category you provide in `name`. |
| `value` | double | no |  | The value of the summary statistic for the metric that you requested. |

### AnalyticsSessionResult

- Kind: structure
- An object containing the results for the session metrics you requested and the bin and/or group(s) they refer to, if applicable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `binKeys` | list<[AnalyticsBinKey](shapes-1.md#analyticsbinkey)> | no | length 1..1 | A list of objects containing the criteria you requested for binning results and the values of the bins. |
| `groupByKeys` | list<[AnalyticsSessionGroupByKey](shapes-1.md#analyticssessiongroupbykey)> | no |  | A list of objects containing the criteria you requested for grouping results and the values of the bins. |
| `metricsResults` | list<[AnalyticsSessionMetricResult](shapes-1.md#analyticssessionmetricresult)> | no |  | A list of objects, each of which contains a metric you want to list, the statistic for the metric you want to return, and the method by which to organize the results. |

### AnalyticsSessionSortByName

- Kind: enum

| Value | Description |
|---|---|
| `ConversationStartTime` |  |
| `NumberOfTurns` |  |
| `Duration` |  |

### AnalyticsSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### AnalyticsUtteranceAttribute

- Kind: structure
- An object that specifies the last used intent at the time of the utterance as an attribute to return.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsUtteranceAttributeName](shapes-1.md#analyticsutteranceattributename) | yes |  | An attribute to return. The only available attribute is the intent that the bot mapped the utterance to. |

### AnalyticsUtteranceAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `LastUsedIntent` |  |

### AnalyticsUtteranceAttributeResult

- Kind: structure
- An object containing the intent that the bot mapped the utterance to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastUsedIntent` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The intent that the bot mapped the utterance to. |

### AnalyticsUtteranceField

- Kind: enum

| Value | Description |
|---|---|
| `UtteranceText` |  |
| `UtteranceState` |  |

### AnalyticsUtteranceFilter

- Kind: structure
- Contains fields describing a condition by which to filter the utterances. The expression may be understood as `name` `operator` `values`. For example:<br>- `LocaleId EQ Book` – The locale is the string "en".<br>- `UtteranceText CO help` – The text of the utterance contains the string "help".<br>The operators that each filter supports are listed below:<br>- `BotAlias` – `EQ`.<br>- `BotVersion` – `EQ`.<br>- `LocaleId` – `EQ`.<br>- `Modality` – `EQ`.<br>- `Channel` – `EQ`.<br>- `SessionId` – `EQ`.<br>- `OriginatingRequestId` – `EQ`.<br>- `UtteranceState` – `EQ`.<br>- `UtteranceText` – `EQ`, `CO`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsUtteranceFilterName](shapes-1.md#analyticsutterancefiltername) | yes |  | The category by which to filter the utterances. The descriptions for each option are as follows:<br>- `BotAlias` – The name of the bot alias.<br>- `BotVersion` – The version of the bot.<br>- `LocaleId` – The locale of the bot.<br>- `Modality` – The modality of the session with the bot (audio, DTMF, or text).<br>- `Channel` – The channel that the bot is integrated with.<br>- `SessionId` – The identifier of the session with the bot.<br>- `OriginatingRequestId` – The identifier of the first request in a session.<br>- `UtteranceState` – The state of the utterance.<br>- `UtteranceText` – The text in the utterance. |
| `operator` | [AnalyticsFilterOperator](shapes-1.md#analyticsfilteroperator) | yes |  | The operation by which to filter the category. The following operations are possible:<br>- `CO` – Contains<br>- `EQ` – Equals<br>- `GT` – Greater than<br>- `LT` – Less than<br>The operators that each filter supports are listed below:<br>- `BotAlias` – `EQ`.<br>- `BotVersion` – `EQ`.<br>- `LocaleId` – `EQ`.<br>- `Modality` – `EQ`.<br>- `Channel` – `EQ`.<br>- `SessionId` – `EQ`.<br>- `OriginatingRequestId` – `EQ`.<br>- `UtteranceState` – `EQ`.<br>- `UtteranceText` – `EQ`, `CO`. |
| `values` | list<string> | yes | length 1..5 | An array containing the values of the category by which to apply the operator to filter the results. You can provide multiple values if the operator is `EQ` or `CO`. If you provide multiple values, you filter for results that equal/contain any of the values. For example, if the `name`, `operator`, and `values` fields are `Modality`, `EQ`, and `[Speech, Text]`, the operation filters for results where the modality was either `Speech` or `Text`. |

### AnalyticsUtteranceFilterName

- Kind: enum

| Value | Description |
|---|---|
| `BotAliasId` |  |
| `BotVersion` |  |
| `LocaleId` |  |
| `Modality` |  |
| `Channel` |  |
| `SessionId` |  |
| `OriginatingRequestId` |  |
| `UtteranceState` |  |
| `UtteranceText` |  |

### AnalyticsUtteranceGroupByKey

- Kind: structure
- Contains the category by which the utterance analytics were grouped and the values for that category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsUtteranceField](shapes-1.md#analyticsutterancefield) | no |  | The category by which the utterance analytics were grouped. |
| `value` | string | no |  | A member of the category by which the utterance analytics were grouped. |

### AnalyticsUtteranceGroupBySpecification

- Kind: structure
- Contains the category by which to group the utterances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsUtteranceField](shapes-1.md#analyticsutterancefield) | yes |  | Specifies whether to group the utterances by their text or their state. |

### AnalyticsUtteranceMetric

- Kind: structure
- Contains the metric and the summary statistic you want to calculate, and the order in which to sort the results, for the utterances across the user sessions with the bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsUtteranceMetricName](shapes-1.md#analyticsutterancemetricname) | yes |  | The metric for which you want to get utterance summary statistics.<br>- `Count` – The number of utterances.<br>- `Missed` – The number of utterances that Amazon Lex failed to recognize.<br>- `Detected` – The number of utterances that Amazon Lex managed to detect.<br>- `UtteranceTimestamp` – The date and time of the utterance. |
| `statistic` | [AnalyticsMetricStatistic](shapes-1.md#analyticsmetricstatistic) | yes |  | The summary statistic to calculate.<br>- `Sum` – The total count for the category you provide in `name`.<br>- `Average` – The total count divided by the number of utterances in the category you provide in `name`.<br>- `Max` – The highest count in the category you provide in `name`. |
| `order` | [AnalyticsSortOrder](shapes-1.md#analyticssortorder) | no |  | Specifies whether to sort the results in ascending or descending order. |

### AnalyticsUtteranceMetricName

- Kind: enum

| Value | Description |
|---|---|
| `Count` |  |
| `Missed` |  |
| `Detected` |  |
| `UtteranceTimestamp` |  |

### AnalyticsUtteranceMetricResult

- Kind: structure
- An object containing the results for the utterance metric you requested.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AnalyticsUtteranceMetricName](shapes-1.md#analyticsutterancemetricname) | no |  | The metric that you requested.<br>- `Count` – The number of utterances.<br>- `Missed` – The number of utterances that Amazon Lex failed to recognize.<br>- `Detected` – The number of utterances that Amazon Lex managed to detect.<br>- `UtteranceTimestamp` – The date and time of the utterance. |
| `statistic` | [AnalyticsMetricStatistic](shapes-1.md#analyticsmetricstatistic) | no |  | The summary statistic that you requested to calculate.<br>- `Sum` – The total count for the category you provide in `name`.<br>- `Average` – The total count divided by the number of utterances in the category you provide in `name`.<br>- `Max` – The highest count in the category you provide in `name`. |
| `value` | double | no |  | The value of the summary statistic for the metric that you requested. |

### AnalyticsUtteranceResult

- Kind: structure
- An object containing the results for the utterance metrics you requested and the bin and/or group(s) they refer to, if applicable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `binKeys` | list<[AnalyticsBinKey](shapes-1.md#analyticsbinkey)> | no | length 1..1 | A list of objects containing the criteria you requested for binning results and the values of the bins. |
| `groupByKeys` | list<[AnalyticsUtteranceGroupByKey](shapes-1.md#analyticsutterancegroupbykey)> | no |  | A list of objects containing the criteria you requested for grouping results and the values of the bins. |
| `metricsResults` | list<[AnalyticsUtteranceMetricResult](shapes-1.md#analyticsutterancemetricresult)> | no |  | A list of objects, each of which contains a metric you want to list, the statistic for the metric you want to return, and the method by which to organize the results. |
| `attributeResults` | list<[AnalyticsUtteranceAttributeResult](shapes-1.md#analyticsutteranceattributeresult)> | no |  | A list of objects containing information about the last used intent at the time of an utterance. |

### AnalyticsUtteranceSortByName

- Kind: enum

| Value | Description |
|---|---|
| `UtteranceTimestamp` |  |

### AssistedNluMode

- Kind: enum
- Defines the operational mode for Assisted Natural Language Understanding. This enum determines how the enhanced NLU capabilities integrate with standard intent recognition.

| Value | Description |
|---|---|
| `Primary` |  |
| `Fallback` |  |
| `DialogManager` |  |

### AssociatedTranscript

- Kind: structure
- The object containing information that associates the recommended intent/slot type with a conversation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transcript` | string | no | length 1..6000000; pattern `.*` | The content of the transcript that meets the search filter criteria. For the JSON format of the transcript, see [Output transcript format](https://docs.aws.amazon.com/lexv2/latest/dg/designing-output-format.html). |

### AssociatedTranscriptFilter

- Kind: structure
- Filters to search for the associated transcript.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AssociatedTranscriptFilterName](shapes-1.md#associatedtranscriptfiltername) | yes |  | The name of the field to use for filtering. The allowed names are IntentId and SlotTypeId. |
| `values` | list<string> | yes | length 1..1 | The values to use to filter the transcript. |

### AssociatedTranscriptFilterName

- Kind: enum

| Value | Description |
|---|---|
| `IntentId` |  |
| `SlotTypeId` |  |

### AudioAndDTMFInputSpecification

- Kind: structure
- Specifies the audio and DTMF input specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTimeoutMs` | integer | yes | range 1.. | Time for which a bot waits before assuming that the customer isn't going to speak or press a key. This timeout is shared between Audio and DTMF inputs. |
| `audioSpecification` | [AudioSpecification](shapes-1.md#audiospecification) | no |  | Specifies the settings on audio input. |
| `dtmfSpecification` | [DTMFSpecification](shapes-1.md#dtmfspecification) | no |  | Specifies the settings on DTMF input. |

### AudioFillerSettings

- Kind: structure
- Configuration that plays background filler audio during speech-to-speech interactions to mask processing delays and improve the perceived responsiveness of the bot.<br>Audio filler requires `unifiedSpeechSettings` (speech-to-speech) to be enabled on the bot locale when `enabled` is `true`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no | model default `false` | Specifies whether audio filler playback is enabled for the bot locale. Set to `true` to play filler audio while Amazon Lex processes a user utterance. Set to `false` to disable filler audio. |
| `audioType` | [AudioFillerType](shapes-1.md#audiofillertype) | no | length 1..64 | The identifier of the audio filler to play while Amazon Lex processes the user's input. This field is required when `enabled` is `true`. |
| `startDelayInMilliseconds` | integer | no |  | The time, in milliseconds, to wait after the end of the user's utterance before starting audio filler playback. Valid range is `500` to `5000` milliseconds. If not specified, Amazon Lex uses a default of `2500` milliseconds. |
| `minimumPlayDurationInMilliseconds` | integer | no |  | The minimum time, in milliseconds, that audio filler plays once it has started, even if the bot response becomes ready sooner. Valid range is `1000` to `5000` milliseconds. If not specified, Amazon Lex uses a default of `3000` milliseconds. |
| `responseDeliveryDelayInMilliseconds` | integer | no |  | The silent delay, in milliseconds, inserted between the end of audio filler playback and the start of the bot's response. Valid range is `200` to `1000` milliseconds. If not specified, Amazon Lex uses a default of `500` milliseconds. |

### AudioFillerType

- Kind: enum
- The audio filler identifier played during speech-to-speech interactions. Supported values include melody and typing variants such as `MELODY_CHIPPER_CHIME`, `MELODY_CURIOUS_CRAWL`, `MELODY_RISING_RIPPLE`, `MELODY_PATIENT_PING`, `MELODY_PONDERING_PONG`, `TYPING_KINETIC_KEYS`, and `TYPING_QUIET_QWERTY`.

| Value | Description |
|---|---|
| `MELODY_CHIPPER_CHIME` |  |
| `MELODY_CURIOUS_CRAWL` |  |
| `MELODY_RISING_RIPPLE` |  |
| `MELODY_PATIENT_PING` |  |
| `MELODY_PONDERING_PONG` |  |
| `TYPING_KINETIC_KEYS` |  |
| `TYPING_QUIET_QWERTY` |  |

### AudioRecognitionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `UseSlotValuesAsCustomVocabulary` |  |

### AudioSpecification

- Kind: structure
- Specifies the audio input specifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxLengthMs` | integer | yes | range 1.. | Time for how long Amazon Lex waits before speech input is truncated and the speech is returned to application. |
| `endTimeoutMs` | integer | yes | range 1.. | Time for which a bot waits after the customer stops speaking to assume the utterance is finished. |

### BedrockGuardrailConfiguration

- Kind: structure
- The details on the Bedrock guardrail configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..2048; pattern `^(([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | The unique guardrail id for the Bedrock guardrail configuration. |
| `version` | string | yes | pattern `^(([1-9][0-9]{0,7})\|(DRAFT))$` | The guardrail version for the Bedrock guardrail configuration. |

### BedrockKnowledgeStoreConfiguration

- Kind: structure
- Contains details about the configuration of a Amazon Bedrock knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bedrockKnowledgeBaseArn` | string | yes | length 1..200; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,40}:[0-9]{12}:knowledge-base\/[A-Za-z0-9]{10}$\|^[A-Za-z0-9]{10}$` | The base ARN of the knowledge base used. |
| `exactResponse` | boolean | no | model default `false` | Specifies whether to return an exact response, or to return an answer generated by the model, using the fields you specify from the database. |
| `exactResponseFields` | [BedrockKnowledgeStoreExactResponseFields](shapes-1.md#bedrockknowledgestoreexactresponsefields) | no |  | Contains the names of the fields used for an exact response to the user. |

### BedrockKnowledgeStoreExactResponseFields

- Kind: structure
- The exact response fields given by the Bedrock knowledge store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `answerField` | string | no |  | The answer field used for an exact response from Bedrock Knowledge Store. |

### BedrockModelSpecification

- Kind: structure
- Contains information about the Amazon Bedrock model used to interpret the prompt used in descriptive bot building.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model\/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}$` | The ARN of the foundation model used in descriptive bot building. |
| `guardrail` | [BedrockGuardrailConfiguration](shapes-1.md#bedrockguardrailconfiguration) | no |  | The guardrail configuration in the Bedrock model specification details. |
| `traceStatus` | [BedrockTraceStatus](shapes-1.md#bedrocktracestatus) | no |  | The Bedrock trace status in the Bedrock model specification details. |
| `customPrompt` | string | no | length 1..4000 | The custom prompt used in the Bedrock model specification details. |

### BedrockTraceStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### BotAliasHistoryEvent

- Kind: structure
- Provides a record of an event that affects a bot alias. For example, when the version of a bot that the alias points to changes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botVersion` | string | no | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that was used in the event. |
| `startDate` | timestamp | no |  | The date and time that the event started. |
| `endDate` | timestamp | no |  | The date and time that the event ended. |

### BotAliasReplicaSummary

- Kind: structure
- Contains information about all the aliases replication statuses applicable for global resiliency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botAliasId` | string | no | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The bot alias ID for all the alias bot replications. |
| `botAliasReplicationStatus` | [BotAliasReplicationStatus](shapes-1.md#botaliasreplicationstatus) | no |  | The replication statuses for all the alias bot replications. |
| `botVersion` | string | no | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The bot version for all the alias bot replications. |
| `creationDateTime` | timestamp | no |  | The creation time and date for all the alias bot replications. |
| `lastUpdatedDateTime` | timestamp | no |  | The last time and date updated for all the alias bot replications. |
| `failureReasons` | list<string> | no |  | The reasons for failure for the aliases bot replications. |

### BotAliasReplicationStatus

- Kind: enum
- The status of the operation to replicate the bot alias. Values: Creating, Updating, Available, Deleting, Failed.

| Value | Description |
|---|---|
| `Creating` |  |
| `Updating` |  |
| `Available` |  |
| `Deleting` |  |
| `Failed` |  |

### BotAliasStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Available` |  |
| `Deleting` |  |
| `Failed` |  |

### BotAliasSummary

- Kind: structure
- Summary information about bot aliases returned from the [ListBotAliases](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListBotAliases.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botAliasId` | string | no | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier assigned to the bot alias. You can use this ID to get detailed information about the alias using the [DescribeBotAlias](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DescribeBotAlias.html) operation. |
| `botAliasName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the bot alias. |
| `description` | string | no | length 0..2000 | The description of the bot alias. |
| `botVersion` | string | no | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that the bot alias references. |
| `botAliasStatus` | [BotAliasStatus](shapes-1.md#botaliasstatus) | no |  | The current state of the bot alias. If the status is `Available`, the alias is ready for use. |
| `creationDateTime` | timestamp | no |  | A timestamp of the date and time that the bot alias was created. |
| `lastUpdatedDateTime` | timestamp | no |  | A timestamp of the date and time that the bot alias was last updated. |

### BotAliasTestExecutionTarget

- Kind: structure
- The target Amazon S3 location for the test set execution using a bot alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The bot Id of the bot alias used in the test set execution. |
| `botAliasId` | string | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The bot alias Id of the bot alias used in the test set execution. |
| `localeId` | string | yes |  | The locale Id of the bot alias used in the test set execution. |

### BotAnalyzerHistorySummary

- Kind: structure
- Contains summary information about a historical bot analysis execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botAnalyzerStatus` | [BotAnalyzerStatus](shapes-1.md#botanalyzerstatus) | yes |  | The status of the historical analysis execution.<br>Valid Values: `Processing \| Available \| Failed \| Stopping \| Stopped` |
| `creationDateTime` | timestamp | no |  | The date and time when the analysis was initiated. |
| `botAnalyzerRequestId` | string | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the analysis request. |

### BotAnalyzerStatus

- Kind: enum
- The status of the bot analysis execution.<br>Valid values include:<br>- `Processing`<br>- `Available`<br>- `Failed`<br>- `Stopping`<br>- `Stopped`

| Value | Description |
|---|---|
| `Processing` |  |
| `Available` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### BotExportSpecification

- Kind: structure
- Provides the identity of a the bot that was exported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot assigned by Amazon Lex. |
| `botVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that was exported. This will be either `DRAFT` or the version number. |

### BotFilter

- Kind: structure
- Filters the responses returned by the `ListBots` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [BotFilterName](shapes-1.md#botfiltername) | yes |  | The name of the field to filter the list of bots. |
| `values` | list<string> | yes | length 1..1 | The value to use for filtering the list of bots. |
| `operator` | [BotFilterOperator](shapes-1.md#botfilteroperator) | yes |  | The operator to use for the filter. Specify `EQ` when the `ListBots` operation should return only aliases that equal the specified value. Specify `CO` when the `ListBots` operation should return aliases that contain the specified value. |

### BotFilterName

- Kind: enum

| Value | Description |
|---|---|
| `BotName` |  |
| `BotType` |  |

### BotFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `CO` |  |
| `EQ` |  |
| `NE` |  |

### BotLocaleExportSpecification

- Kind: structure
- Provides the bot locale parameters required for exporting a bot locale.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to create the locale for. |
| `botVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot to export. |
| `localeId` | string | yes |  | The identifier of the language and locale to export. The string must match one of the locales in the bot. |

### BotLocaleFilter

- Kind: structure
- Filters responses returned by the `ListBotLocales` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [BotLocaleFilterName](shapes-1.md#botlocalefiltername) | yes |  | The name of the field to filter the list of bots. |
| `values` | list<string> | yes | length 1..1 | The value to use for filtering the list of bots. |
| `operator` | [BotLocaleFilterOperator](shapes-1.md#botlocalefilteroperator) | yes |  | The operator to use for the filter. Specify `EQ` when the `ListBotLocales` operation should return only aliases that equal the specified value. Specify `CO` when the `ListBotLocales` operation should return aliases that contain the specified value. |

### BotLocaleFilterName

- Kind: enum

| Value | Description |
|---|---|
| `BotLocaleName` |  |

### BotLocaleFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `CO` |  |
| `EQ` |  |

### BotLocaleHistoryEvent

- Kind: structure
- Provides information about an event that occurred affecting the bot locale.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `event` | string | yes |  | A description of the event that occurred. |
| `eventDate` | timestamp | yes |  | A timestamp of the date and time that the event occurred. |

### BotLocaleSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `BotLocaleName` |  |

### BotLocaleStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Building` |  |
| `Built` |  |
| `ReadyExpressTesting` |  |
| `Failed` |  |
| `Deleting` |  |
| `NotBuilt` |  |
| `Importing` |  |
| `Processing` |  |

### BotLocaleSummary

- Kind: structure
- Summary information about bot locales returned by the [ListBotLocales](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListBotLocales.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `localeId` | string | no |  | The language and locale of the bot locale. |
| `localeName` | string | no |  | The name of the bot locale. |
| `description` | string | no | length 0..2000 | The description of the bot locale. |
| `botLocaleStatus` | [BotLocaleStatus](shapes-1.md#botlocalestatus) | no |  | The current status of the bot locale. When the status is `Built` the locale is ready for use. |
| `lastUpdatedDateTime` | timestamp | no |  | A timestamp of the date and time that the bot locale was last updated. |
| `lastBuildSubmittedDateTime` | timestamp | no |  | A timestamp of the date and time that the bot locale was last built. |

### BotMember

- Kind: structure
- A bot that is a member of a network of bots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botMemberId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique ID of a bot that is a member of this network of bots. |
| `botMemberName` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The unique name of a bot that is a member of this network of bots. |
| `botMemberAliasId` | string | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The alias ID of a bot that is a member of this network of bots. |
| `botMemberAliasName` | string | yes | length 1..100; pattern `^(\bAmazonLexTestAlias\b\|[0-9a-zA-Z][_-]?)+$` | The alias name of a bot that is a member of this network of bots. |
| `botMemberVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of a bot that is a member of this network of bots. |

### BotRecommendationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Processing` |  |
| `Deleting` |  |
| `Deleted` |  |
| `Downloading` |  |
| `Updating` |  |
| `Available` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### BotRecommendationSummary

- Kind: structure
- A summary of the bot recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botRecommendationStatus` | [BotRecommendationStatus](shapes-1.md#botrecommendationstatus) | yes |  | The status of the bot recommendation.<br>If the status is Failed, then the reasons for the failure are listed in the failureReasons field. |
| `botRecommendationId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot recommendation to be updated. |
| `creationDateTime` | timestamp | no |  | A timestamp of the date and time that the bot recommendation was created. |
| `lastUpdatedDateTime` | timestamp | no |  | A timestamp of the date and time that the bot recommendation was last updated. |

### BotReplicaStatus

- Kind: enum
- The status of the operation to replicate the bot. Values: Enabling, Enabled, Deleting, Failed.

| Value | Description |
|---|---|
| `Enabling` |  |
| `Enabled` |  |
| `Deleting` |  |
| `Failed` |  |

### BotReplicaSummary

- Kind: structure
- Contains summary information about all the replication statuses applicable for global resiliency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `replicaRegion` | string | no | length 2..25 | The replica region used in the replication statuses summary. |
| `creationDateTime` | timestamp | no |  | The creation time and date for the replicated bots. |
| `botReplicaStatus` | [BotReplicaStatus](shapes-1.md#botreplicastatus) | no |  | The operation status for the replicated bot applicable. |
| `failureReasons` | list<string> | no |  | The reasons for the failure for the replicated bot. |

### BotSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `BotName` |  |

### BotStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Available` |  |
| `Inactive` |  |
| `Deleting` |  |
| `Failed` |  |
| `Versioning` |  |
| `Importing` |  |
| `Updating` |  |

### BotSummary

- Kind: structure
- Summary information about a bot returned by the [ListBots](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListBots.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier assigned to the bot. Use this ID to get detailed information about the bot with the [DescribeBot](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DescribeBot.html) operation. |
| `botName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the bot. |
| `description` | string | no | length 0..2000 | The description of the bot. |
| `botStatus` | [BotStatus](shapes-1.md#botstatus) | no |  | The current status of the bot. When the status is `Available` the bot is ready for use. |
| `latestBotVersion` | string | no | length 1..5; pattern `^[0-9]+$` | The latest numerical version in use for the bot. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time that the bot was last updated. |
| `botType` | [BotType](shapes-1.md#bottype) | no |  | The type of the bot. |

### BotType

- Kind: enum

| Value | Description |
|---|---|
| `Bot` |  |
| `BotNetwork` |  |

### BotVersionLocaleDetails

- Kind: structure
- The version of a bot used for a bot locale.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceBotVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of a bot used for a bot locale. |

### BotVersionReplicaSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `BotVersion` |  |

### BotVersionReplicaSummary

- Kind: structure
- Contains summary information for all the version replication statuses applicable for Global resiliency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botVersion` | string | no | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The bot version for the summary information for all the version replication statuses. |
| `botVersionReplicationStatus` | [BotVersionReplicationStatus](shapes-1.md#botversionreplicationstatus) | no |  | The version replication status for all the replicated bots. |
| `creationDateTime` | timestamp | no |  | The creation date and time of the replication status for all the replicated bots. |
| `failureReasons` | list<string> | no |  | The reasons for replication failure for all the replicated bots. |

### BotVersionReplicationStatus

- Kind: enum
- The status of the operation to replicate the bot version. Values: Creating, Available, Deleting, Failed.

| Value | Description |
|---|---|
| `Creating` |  |
| `Available` |  |
| `Deleting` |  |
| `Failed` |  |

### BotVersionSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `BotVersion` |  |

### BotVersionSummary

- Kind: structure
- Summary information about a bot version returned by the [ListBotVersions](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListBotVersions.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the bot associated with the version. |
| `botVersion` | string | no | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The numeric version of the bot, or `DRAFT` to indicate that this is the version of the bot that can be updated.. |
| `description` | string | no | length 0..2000 | The description of the version. |
| `botStatus` | [BotStatus](shapes-1.md#botstatus) | no |  | The status of the bot. When the status is available, the version of the bot is ready for use. |
| `creationDateTime` | timestamp | no |  | A timestamp of the date and time that the version was created. |

### BuiltInIntentSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `IntentSignature` |  |

### BuiltInIntentSummary

- Kind: structure
- Provides summary information about a built-in intent for the [ListBuiltInIntents](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListBuiltInIntents.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentSignature` | string | no |  | The signature of the built-in intent. Use this to specify the parent intent of a derived intent. |
| `description` | string | no | length 0..2000 | The description of the intent. |

### BuiltInSlotTypeSortAttribute

- Kind: enum

| Value | Description |
|---|---|
| `SlotTypeSignature` |  |

### BuiltInSlotTypeSummary

- Kind: structure
- Provides summary information about a built-in slot type for the [ListBuiltInSlotTypes](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListBuiltInSlotTypes.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slotTypeSignature` | string | no |  | The signature of the built-in slot type. Use this to specify the parent slot type of a derived slot type. |
| `description` | string | no | length 0..2000 | The description of the built-in slot type. |

### Button

- Kind: structure
- Describes a button to use on a response card used to gather slot values from a user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..50 | The text that appears on the button. Use this to tell the user what value is returned when they choose this button. |
| `value` | string | yes | length 1..50 | The value returned to Amazon Lex when the user chooses this button. This must be one of the slot values configured for the slot. |

### CloudWatchLogGroupLogDestination

- Kind: structure
- The Amazon CloudWatch Logs log group where the text and metadata logs are delivered. The log group must exist before you enable logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogGroupArn` | string | yes | length 1..2048; pattern `^arn:[\w\-]+:logs:[\w\-]+:[\d]{12}:log-group:[\.\-_/#A-Za-z0-9]{1,512}(?::\*)?$` | The Amazon Resource Name (ARN) of the log group where text and metadata logs are delivered. |
| `logPrefix` | string | yes | length 0..1024 | The prefix of the log stream name within the log group that you specified |

### Condition

- Kind: structure
- Provides an expression that evaluates to true or false.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expressionString` | string | yes | length 1..1024 | The expression string that is evaluated. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The action that you tried to perform couldn't be completed because the resource is in a conflicting state. For example, deleting a bot that is in the CREATING state. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConversationEndState

- Kind: enum

| Value | Description |
|---|---|
| `Success` |  |
| `Failure` |  |
| `Dropped` |  |

### ConversationLogsDataSource

- Kind: structure
- The data source that uses conversation logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The bot Id from the conversation logs. |
| `botAliasId` | string | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The bot alias Id from the conversation logs. |
| `localeId` | string | yes |  | The locale Id of the conversation log. |
| `filter` | [ConversationLogsDataSourceFilterBy](shapes-1.md#conversationlogsdatasourcefilterby) | yes |  | The filter for the data source of the conversation log. |

### ConversationLogsDataSourceFilterBy

- Kind: structure
- The selected data source to filter the conversation log.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | timestamp | yes |  | The start time for the conversation log. |
| `endTime` | timestamp | yes |  | The end time for the conversation log. |
| `inputMode` | [ConversationLogsInputModeFilter](shapes-1.md#conversationlogsinputmodefilter) | yes |  | The selection to filter by input mode for the conversation logs. |

### ConversationLogsInputModeFilter

- Kind: enum

| Value | Description |
|---|---|
| `Speech` |  |
| `Text` |  |

### CustomPayload

- Kind: structure
- A custom response string that Amazon Lex sends to your application. You define the content and structure the string.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..1000 | The string that is sent to your application. |

### CustomVocabularyEntryId

- Kind: structure
- The unique entry identifier for the custom vocabulary items.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemId` | string | yes | length 1..32 | The unique item identifier for the custom vocabulary items. |

### CustomVocabularyExportSpecification

- Kind: structure
- Provides the parameters required for exporting a custom vocabulary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the custom vocabulary to export. |
| `botVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that contains the custom vocabulary to export. |
| `localeId` | string | yes |  | The locale of the bot that contains the custom vocabulary to export. |

### CustomVocabularyImportSpecification

- Kind: structure
- Provides the parameters required for importing a custom vocabulary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to import the custom vocabulary to. |
| `botVersion` | string | yes | length 5..5; pattern `^DRAFT$` | The version of the bot to import the custom vocabulary to. |
| `localeId` | string | yes |  | The identifier of the local to import the custom vocabulary to. The value must be `en_GB`. |

### CustomVocabularyItem

- Kind: structure
- The unique custom vocabulary item from the custom vocabulary list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemId` | string | yes | length 1..32 | The unique item identifer for the custom vocabulary item from the custom vocabulary list. |
| `phrase` | string | yes | length 1..100 | The unique phrase for the custom vocabulary item from the custom vocabulary list. |
| `weight` | integer | no | range 0..3 | The weight assigned for the custom vocabulary item from the custom vocabulary list. |
| `displayAs` | string | no | length 1..100 | The DisplayAs value for the custom vocabulary item from the custom vocabulary list. |

### CustomVocabularyStatus

- Kind: enum

| Value | Description |
|---|---|
| `Ready` |  |
| `Deleting` |  |
| `Exporting` |  |
| `Importing` |  |
| `Creating` |  |

### DTMFSpecification

- Kind: structure
- Specifies the DTMF input specifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxLength` | integer | yes | range 1..1024 | The maximum number of DTMF digits allowed in an utterance. |
| `endTimeoutMs` | integer | yes | range 1.. | How long the bot should wait after the last DTMF character input before assuming that the input has concluded. |
| `deletionCharacter` | string | yes | pattern `^[A-D0-9#*]{1}$` | The DTMF character that clears the accumulated DTMF digits and immediately ends the input. |
| `endCharacter` | string | yes | pattern `^[A-D0-9#*]{1}$` | The DTMF character that immediately ends input. If the user does not press this character, the input ends after the end timeout. |

### DataPrivacy

- Kind: structure
- By default, data stored by Amazon Lex is encrypted. The `DataPrivacy` structure provides settings that determine how Amazon Lex handles special cases of securing the data for your bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `childDirected` | boolean | yes | model default `false` | For each Amazon Lex bot created with the Amazon Lex Model Building Service, you must specify whether your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to the Children's Online Privacy Protection Act (COPPA) by specifying `true` or `false` in the `childDirected` field. By specifying `true` in the `childDirected` field, you confirm that your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA. By specifying `false` in the `childDirected` field, you confirm that your use of Amazon Lex is not related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA. You may not specify a default value for the `childDirected` field that does not accurately reflect whether your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA. If your use of Amazon Lex relates to a website, program, or other application that is directed in whole or in part, to children under age 13, you must obtain any required verifiable parental consent under COPPA. For information regarding the use of Amazon Lex in connection with websites, programs, or other applications that are directed or targeted, in whole or in part, to children under age 13, see the [Amazon Lex FAQ](http://aws.amazon.com/lex/faqs#data-security). |

### DateRangeFilter

- Kind: structure
- The object used for specifying the data range that the customer wants Amazon Lex to read through in the input transcripts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startDateTime` | timestamp | yes |  | A timestamp indicating the start date for the date range filter. |
| `endDateTime` | timestamp | yes |  | A timestamp indicating the end date for the date range filter. |

### DeepgramSpeechModelConfig

- Kind: structure
- Configuration settings for integrating Deepgram speech-to-text models with Amazon Lex.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiTokenSecretArn` | string | yes | length 20..2048; pattern `^arn:aws[A-Za-z-]*:secretsmanager:[a-z0-9-]{1,20}:[0-9]{12}:secret:[A-Za-z0-9/_+=.@-]{1,512}-[A-Za-z0-9]{6}$` | The Amazon Resource Name (ARN) of the Secrets Manager secret that contains the Deepgram API token. |
| `modelId` | string | no | length 1..32; pattern `^[A-Za-z0-9-_]+$` | The identifier of the Deepgram speech-to-text model to use for processing speech input. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

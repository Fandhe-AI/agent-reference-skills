---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json
---

# Amazon Lex Model Building V2 operations (lex-models-v2) (part 2/3)

## Signature / Usage

Operations of `lex-models-v2` (sdkId `Lex Models V2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DescribeSlotType`, built from the `smithy.api#http` trait; no values or body.

```http
GET /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/slottypes/{slotTypeId} HTTP/1.1
```

## Options / Props

### `DescribeSlotType`

- Gets metadata information about a slot type.
- HTTP: `GET /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/slottypes/{slotTypeId}` (success 200)
- CLI: `aws lexv2-models describe-slot-type`
- boto3: `describe_slot_type` (client `lexv2-models`)
- IAM actions: `lex:DescribeSlotType`

Request (`DescribeSlotTypeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `slotTypeId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the slot type. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the slot type. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot associated with the slot type. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the slot type to describe. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |

Response (`DescribeSlotTypeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `slotTypeId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier for the slot type. |
| `slotTypeName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name specified for the slot type. |
| `description` | string | body | length 0..2000 | The description specified for the slot type. |
| `slotTypeValues` | list<[SlotTypeValue](shapes-2.md#slottypevalue)> | body | length 1..10000 | The values that the slot type can take. Includes any synonyms for the slot type values. |
| `valueSelectionSetting` | [SlotValueSelectionSetting](shapes-3.md#slotvalueselectionsetting) | body |  | The strategy that Amazon Lex uses to choose a value from a list of possible values. |
| `parentSlotTypeSignature` | string | body |  | The built in slot type used as a parent to this slot type. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the slot type. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot associated with the slot type. |
| `localeId` | string | body |  | The language and locale specified for the slot type. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the slot type was created. |
| `lastUpdatedDateTime` | timestamp | body |  | A timestamp of the date and time that the slot type was last updated. |
| `externalSourceSetting` | [ExternalSourceSetting](shapes-2.md#externalsourcesetting) | body |  |  |
| `compositeSlotTypeSetting` | [CompositeSlotTypeSetting](shapes-3.md#compositeslottypesetting) | body |  | Specifications for a composite slot type. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeTestExecution`

- Gets metadata information about the test execution.
- HTTP: `GET /testexecutions/{testExecutionId}` (success 200)
- CLI: `aws lexv2-models describe-test-execution`
- boto3: `describe_test_execution` (client `lexv2-models`)
- IAM actions: `lex:DescribeTestExecution`

Request (`DescribeTestExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testExecutionId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The execution Id of the test set execution. |

Response (`DescribeTestExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testExecutionId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The execution Id for the test set execution. |
| `creationDateTime` | timestamp | body |  | The execution creation date and time for the test set execution. |
| `lastUpdatedDateTime` | timestamp | body |  | The date and time of the last update for the execution. |
| `testExecutionStatus` | [TestExecutionStatus](shapes-3.md#testexecutionstatus) | body |  | The test execution status for the test execution. |
| `testSetId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The test set Id for the test set execution. |
| `testSetName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The test set name of the test set execution. |
| `target` | [TestExecutionTarget](shapes-3.md#testexecutiontarget) | body |  | The target bot for the test set execution details. |
| `apiMode` | [TestExecutionApiMode](shapes-3.md#testexecutionapimode) | body |  | Indicates whether we use streaming or non-streaming APIs are used for the test set execution. For streaming, `StartConversation` Amazon Lex Runtime API is used. Whereas for non-streaming, `RecognizeUtterance` and `RecognizeText` Amazon Lex Runtime API is used. |
| `testExecutionModality` | [TestExecutionModality](shapes-3.md#testexecutionmodality) | body |  | Indicates whether test set is audio or text. |
| `failureReasons` | list<string> | body |  | Reasons for the failure of the test set execution. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeTestSet`

- Gets metadata information about the test set.
- HTTP: `GET /testsets/{testSetId}` (success 200)
- CLI: `aws lexv2-models describe-test-set`
- boto3: `describe_test_set` (client `lexv2-models`)
- IAM actions: `lex:DescribeTestSet`

Request (`DescribeTestSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testSetId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The test set Id for the test set request. |

Response (`DescribeTestSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testSetId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The test set Id for the test set response. |
| `testSetName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The test set name of the test set. |
| `description` | string | body | length 0..2000 | The description of the test set. |
| `modality` | [TestSetModality](shapes-3.md#testsetmodality) | body |  | Indicates whether the test set is audio or text data. |
| `status` | [TestSetStatus](shapes-3.md#testsetstatus) | body |  | The status of the test set. |
| `roleArn` | string | body | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The roleARN used for any operation in the test set to access resources in the Amazon Web Services account. |
| `numTurns` | integer | body |  | The total number of agent and user turn in the test set. |
| `storageLocation` | [TestSetStorageLocation](shapes-3.md#testsetstoragelocation) | body |  | The Amazon S3 storage location for the test set data. |
| `creationDateTime` | timestamp | body |  | The creation date and time for the test set data. |
| `lastUpdatedDateTime` | timestamp | body |  | The date and time for the last update of the test set data. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeTestSetDiscrepancyReport`

- Gets metadata information about the test set discrepancy report.
- HTTP: `GET /testsetdiscrepancy/{testSetDiscrepancyReportId}` (success 200)
- CLI: `aws lexv2-models describe-test-set-discrepancy-report`
- boto3: `describe_test_set_discrepancy_report` (client `lexv2-models`)
- IAM actions: `lex:DescribeTestSetDiscrepancyReport`

Request (`DescribeTestSetDiscrepancyReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testSetDiscrepancyReportId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test set discrepancy report. |

Response (`DescribeTestSetDiscrepancyReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testSetDiscrepancyReportId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test set discrepancy report to describe. |
| `testSetId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The test set Id for the test set discrepancy report. |
| `creationDateTime` | timestamp | body |  | The time and date of creation for the test set discrepancy report. |
| `target` | [TestSetDiscrepancyReportResourceTarget](shapes-3.md#testsetdiscrepancyreportresourcetarget) | body |  | The target bot location for the test set discrepancy report. |
| `testSetDiscrepancyReportStatus` | [TestSetDiscrepancyReportStatus](shapes-3.md#testsetdiscrepancyreportstatus) | body |  | The status for the test set discrepancy report. |
| `lastUpdatedDataTime` | timestamp | body |  | The date and time of the last update for the test set discrepancy report. |
| `testSetDiscrepancyTopErrors` | [TestSetDiscrepancyErrors](shapes-3.md#testsetdiscrepancyerrors) | body |  | The top 200 error results from the test set discrepancy report. |
| `testSetDiscrepancyRawOutputUrl` | string | body | length 1..1024 | Pre-signed Amazon S3 URL to download the test set discrepancy report. |
| `failureReasons` | list<string> | body |  | The failure report for the test set discrepancy report generation action. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeTestSetGeneration`

- Gets metadata information about the test set generation.
- HTTP: `GET /testsetgenerations/{testSetGenerationId}` (success 200)
- CLI: `aws lexv2-models describe-test-set-generation`
- boto3: `describe_test_set_generation` (client `lexv2-models`)
- IAM actions: `lex:DescribeTestSetGeneration`

Request (`DescribeTestSetGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testSetGenerationId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test set generation. |

Response (`DescribeTestSetGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testSetGenerationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test set generation. |
| `testSetGenerationStatus` | [TestSetGenerationStatus](shapes-3.md#testsetgenerationstatus) | body |  | The status for the test set generation. |
| `failureReasons` | list<string> | body |  | The reasons the test set generation failed. |
| `testSetId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier for the test set created for the generated test set. |
| `testSetName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The test set name for the generated test set. |
| `description` | string | body | length 0..2000 | The test set description for the test set generation. |
| `storageLocation` | [TestSetStorageLocation](shapes-3.md#testsetstoragelocation) | body |  | The Amazon S3 storage location for the test set generation. |
| `generationDataSource` | [TestSetGenerationDataSource](shapes-3.md#testsetgenerationdatasource) | body |  | The data source of the test set used for the test set generation. |
| `roleArn` | string | body | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The roleARN of the test set used for the test set generation. |
| `creationDateTime` | timestamp | body |  | The creation date and time for the test set generation. |
| `lastUpdatedDateTime` | timestamp | body |  | The date and time of the last update for the test set generation. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GenerateBotElement`

- Generates sample utterances for an intent.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/generate` (success 202)
- CLI: `aws lexv2-models generate-bot-element`
- boto3: `generate_bot_element` (client `lexv2-models`)
- IAM actions: `lex:GenerateBotElement`

Request (`GenerateBotElementRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `intentId` | string | body | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The intent unique Id for the bot request to generate utterances. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The bot unique Id for the bot request to generate utterances. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The bot version for the bot request to generate utterances. |
| `localeId` | string | uri | yes |  | The unique locale Id for the bot request to generate utterances. |

Response (`GenerateBotElementResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique bot Id for the bot which received the response. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The unique bot version for the bot which received the response. |
| `localeId` | string | body |  | The unique locale Id for the bot which received the response. |
| `intentId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique intent Id for the bot which received the response. |
| `sampleUtterances` | list<[SampleUtterance](shapes-2.md#sampleutterance)> | body |  | The sample utterances for the bot which received the response. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetTestExecutionArtifactsUrl`

- The pre-signed Amazon S3 URL to download the test execution result artifacts.
- HTTP: `GET /testexecutions/{testExecutionId}/artifacturl` (success 200)
- CLI: `aws lexv2-models get-test-execution-artifacts-url`
- boto3: `get_test_execution_artifacts_url` (client `lexv2-models`)
- IAM actions: `lex:GetTestExecutionArtifactsUrl`

Request (`GetTestExecutionArtifactsUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testExecutionId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the completed test execution. |

Response (`GetTestExecutionArtifactsUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testExecutionId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the completed test execution. |
| `downloadArtifactsUrl` | string | body | length 1..1024 | The pre-signed Amazon S3 URL to download completed test execution. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAggregatedUtterances`

- Provides a list of utterances that users have sent to the bot.<br>Utterances are aggregated by the text of the utterance. For example, all instances where customers used the phrase "I want to order pizza" are aggregated into the same line in the response.<br>You can see both detected utterances and missed utterances. A detected utterance is where the bot properly recognized the utterance and activated the associated intent. A missed utterance was not recognized by the bot and didn't activate an intent.<br>Utterances can be aggregated for a bot alias or for a bot version, but not both at the same time.<br>Utterances statistics are not generated under the following conditions:<br>- The `childDirected` field was set to true when the bot was created.<br>- You are using slot obfuscation with one or more slots.<br>- You opted out of participating in improving Amazon Lex.
- HTTP: `POST /bots/{botId}/aggregatedutterances` (success 200)
- CLI: `aws lexv2-models list-aggregated-utterances`
- boto3: `list_aggregated_utterances` (client `lexv2-models`)
- IAM actions: `lex:ListAggregatedUtterances`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAggregatedUtterancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot associated with this request. |
| `botAliasId` | string | body | no | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The identifier of the bot alias associated with this request. If you specify the bot alias, you can't specify the bot version. |
| `botVersion` | string | body | no | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The identifier of the bot version associated with this request. If you specify the bot version, you can't specify the bot alias. |
| `localeId` | string | body | yes |  | The identifier of the language and locale where the utterances were collected. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `aggregationDuration` | [UtteranceAggregationDuration](shapes-3.md#utteranceaggregationduration) | body | yes |  | The time window for aggregating the utterance information. You can specify a time between one hour and two weeks. |
| `sortBy` | [AggregatedUtterancesSortBy](shapes-3.md#aggregatedutterancessortby) | body | no |  | Specifies sorting parameters for the list of utterances. You can sort by the hit count, the missed count, or the number of distinct sessions the utterance appeared in. |
| `filters` | list<[AggregatedUtterancesFilter](shapes-1.md#aggregatedutterancesfilter)> | body | no | length 1..1 | Provides the specification of a filter used to limit the utterances in the response to only those that match the filter specification. You can only specify one filter and one string to filter on. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of utterances to return in each page of results. If there are fewer results than the maximum page size, only the actual number of results are returned. If you don't specify the `maxResults` parameter, 1,000 results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListAggregatedUtterances` operation contains more results that specified in the `maxResults` parameter, a token is returned in the response. Use that token in the `nextToken` parameter to return the next page of results. |

Response (`ListAggregatedUtterancesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the utterances. |
| `botAliasId` | string | body | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The identifier of the bot alias that contains the utterances. If you specified the bot version, the bot alias ID isn't returned. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The identifier of the bot version that contains the utterances. If you specified the bot alias, the bot version isn't returned. |
| `localeId` | string | body |  | The identifier of the language and locale that the utterances are in. |
| `aggregationDuration` | [UtteranceAggregationDuration](shapes-3.md#utteranceaggregationduration) | body |  | The time period used to aggregate the utterance data. |
| `aggregationWindowStartTime` | timestamp | body |  | The date and time that the aggregation window begins. Only data collected after this time is returned in the results. |
| `aggregationWindowEndTime` | timestamp | body |  | The date and time that the aggregation window ends. Only data collected between the start time and the end time are returned in the results. |
| `aggregationLastRefreshedDateTime` | timestamp | body |  | The last date and time that the aggregated data was collected. The time period depends on the length of the aggregation window.<br>- Hours - for 1 hour time window, every half hour; otherwise every hour.<br>- Days - every 6 hours<br>- Weeks - for a one week time window, every 12 hours; otherwise, every day |
| `aggregatedUtterancesSummaries` | list<[AggregatedUtterancesSummary](shapes-1.md#aggregatedutterancessummary)> | body |  | Summaries of the aggregated utterance data. Each response contains information about the number of times that the utterance was seen during the time period, whether it was detected or missed, and when it was seen during the time period. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListAggregatedUtterances` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListAggregatedUtterances` operation request to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBotAliasReplicas`

- The action to list the replicated bots created from the source bot alias.
- HTTP: `POST /bots/{botId}/replicas/{replicaRegion}/botaliases` (success 200)
- CLI: `aws lexv2-models list-bot-alias-replicas`
- boto3: `list_bot_alias_replicas` (client `lexv2-models`)
- IAM actions: `lex:ListBotAliasReplicas`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListBotAliasReplicasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The request for the unique bot ID of the replicated bot created from the source bot alias. |
| `replicaRegion` | string | uri | yes | length 2..25 | The request for the secondary region of the replicated bot created from the source bot alias. |
| `maxResults` | integer | body | no | range 1..1000 | The request for maximum results to list the replicated bots created from the source bot alias. |
| `nextToken` | string | body | no |  | The request for the next token for the replicated bot created from the source bot alias. |

Response (`ListBotAliasReplicasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique bot ID of the replicated bot created from the source bot alias. |
| `sourceRegion` | string | body | length 2..25 | The source region of the replicated bot created from the source bot alias. |
| `replicaRegion` | string | body | length 2..25 | The secondary region of the replicated bot created from the source bot alias. |
| `botAliasReplicaSummaries` | list<[BotAliasReplicaSummary](shapes-1.md#botaliasreplicasummary)> | body |  | The summary information of the replicated bot created from the source bot alias. |
| `nextToken` | string | body |  | The next token for the replicated bots created from the source bot alias. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBotAliases`

- Gets a list of aliases for the specified bot.
- HTTP: `POST /bots/{botId}/botaliases` (success 200)
- CLI: `aws lexv2-models list-bot-aliases`
- boto3: `list_bot_aliases` (client `lexv2-models`)
- IAM actions: `lex:ListBotAliases`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListBotAliasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to list aliases for. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of aliases to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListBotAliases` operation contains more results than specified in the `maxResults` parameter, a token is returned in the response. Use that token in the `nextToken` parameter to return the next page of results. |

Response (`ListBotAliasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botAliasSummaries` | list<[BotAliasSummary](shapes-1.md#botaliassummary)> | body |  | Summary information for the bot aliases that meet the filter criteria specified in the request. The length of the list is specified in the `maxResults` parameter of the request. If there are more aliases available, the `nextToken` field contains a token to get the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListBotAliases` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListBotAliases` operation request to get the next page of results. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with the aliases. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBotAnalyzerHistory`

- Retrieves a list of historical bot analysis executions for a specific bot. You can filter the results by locale and bot version.<br>The history includes all analysis executions regardless of their status, allowing you to track past analyses and their outcomes.
- HTTP: `POST /bots/{botId}/botanalyzer/history` (success 200)
- CLI: `aws lexv2-models list-bot-analyzer-history`
- boto3: `list_bot_analyzer_history` (client `lexv2-models`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `botAnalyzerHistoryList`, pageSize `maxResults`

Request (`ListBotAnalyzerHistoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot. |
| `localeId` | string | body | no |  | The locale identifier to filter the history. If not specified, returns history for all locales. |
| `botVersion` | string | body | no | length 5..5; pattern `^DRAFT$` | The bot version to filter the history. If not specified, defaults to `DRAFT`. |
| `nextToken` | string | body | no |  | If the response from a previous request was truncated, the `nextToken` value is used to retrieve the next page of history entries. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of history entries to return in the response. The default is 10. |

Response (`ListBotAnalyzerHistoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot. |
| `localeId` | string | body |  | The locale identifier used to filter the history. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The bot version used to filter the history. |
| `botAnalyzerHistoryList` | list<[BotAnalyzerHistorySummary](shapes-1.md#botanalyzerhistorysummary)> | body |  | A list of historical analysis executions, ordered by creation date with the most recent first. |
| `nextToken` | string | body |  | If the response is truncated, this token can be used in a subsequent request to retrieve the next page of history entries. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBotLocales`

- Gets a list of locales for the specified bot.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales` (success 200)
- CLI: `aws lexv2-models list-bot-locales`
- boto3: `list_bot_locales` (client `lexv2-models`)
- IAM actions: `lex:ListBotLocales`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListBotLocalesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to list locales for. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot to list locales for. |
| `sortBy` | [BotLocaleSortBy](shapes-3.md#botlocalesortby) | body | no |  | Specifies sorting parameters for the list of locales. You can sort by locale name in ascending or descending order. |
| `filters` | list<[BotLocaleFilter](shapes-1.md#botlocalefilter)> | body | no | length 1..1 | Provides the specification for a filter used to limit the response to only those locales that match the filter specification. You can only specify one filter and one value to filter on. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of aliases to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListBotLocales` operation contains more results than specified in the `maxResults` parameter, a token is returned in the response. Use that token as the `nextToken` parameter to return the next page of results. |

Response (`ListBotLocalesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to list locales for. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListBotLocales` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListBotLocales` operation request to get the next page of results. |
| `botLocaleSummaries` | list<[BotLocaleSummary](shapes-1.md#botlocalesummary)> | body |  | Summary information for the locales that meet the filter criteria specified in the request. The length of the list is specified in the `maxResults` parameter of the request. If there are more locales available, the `nextToken` field contains a token to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBotRecommendations`

- Get a list of bot recommendations that meet the specified criteria.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/botrecommendations` (success 200)
- CLI: `aws lexv2-models list-bot-recommendations`
- boto3: `list_bot_recommendations` (client `lexv2-models`)
- IAM actions: `lex:ListBotRecommendations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListBotRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that contains the bot recommendation list. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the bot recommendation list. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the bot recommendation list. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of bot recommendations to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the ListBotRecommendation operation contains more results than specified in the maxResults parameter, a token is returned in the response. Use that token in the nextToken parameter to return the next page of results. |

Response (`ListBotRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that contains the bot recommendation list. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the bot recommendation list. |
| `localeId` | string | body |  | The identifier of the language and locale of the bot recommendation list. |
| `botRecommendationSummaries` | list<[BotRecommendationSummary](shapes-1.md#botrecommendationsummary)> | body |  | Summary information for the bot recommendations that meet the filter specified in this request. The length of the list is specified in the maxResults parameter of the request. If there are more bot recommendations available, the nextToken field contains a token to get the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the ListBotRecommendations operation. If the nextToken field is present, you send the contents as the nextToken parameter of a ListBotRecommendations operation request to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBotReplicas`

- The action to list the replicated bots.
- HTTP: `POST /bots/{botId}/replicas` (success 200)
- CLI: `aws lexv2-models list-bot-replicas`
- boto3: `list_bot_replicas` (client `lexv2-models`)
- IAM actions: `lex:ListBotReplicas`

Request (`ListBotReplicasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The request for the unique bot IDs in the list of replicated bots. |

Response (`ListBotReplicasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | the unique bot IDs in the list of replicated bots. |
| `sourceRegion` | string | body | length 2..25 | The source region of the source bots in the list of replicated bots. |
| `botReplicaSummaries` | list<[BotReplicaSummary](shapes-1.md#botreplicasummary)> | body |  | The summary details for the replicated bots. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBotResourceGenerations`

- Lists the generation requests made for a bot locale.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/generations` (success 200)
- CLI: `aws lexv2-models list-bot-resource-generations`
- boto3: `list_bot_resource_generations` (client `lexv2-models`)
- IAM actions: `lex:ListBotResourceGenerations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListBotResourceGenerationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot whose generation requests you want to view. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot whose generation requests you want to view. |
| `localeId` | string | uri | yes |  | The locale of the bot whose generation requests you want to view. |
| `sortBy` | [GenerationSortBy](shapes-3.md#generationsortby) | body | no |  | An object containing information about the attribute and the method by which to sort the results |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in the response. |
| `nextToken` | string | body | no |  | If the total number of results is greater than the number specified in the `maxResults`, the response returns a token in the `nextToken` field. Use this token when making a request to return the next batch of results. |

Response (`ListBotResourceGenerationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot for which the generation requests were made. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot for which the generation requests were made. |
| `localeId` | string | body |  | The locale of the bot for which the generation requests were made. |
| `generationSummaries` | list<[GenerationSummary](shapes-2.md#generationsummary)> | body |  | A list of objects, each containing information about a generation request for the bot locale. |
| `nextToken` | string | body |  | If the total number of results is greater than the number specified in the `maxResults`, the response returns a token in the `nextToken` field. Use this token when making a request to return the next batch of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBotVersionReplicas`

- Contains information about all the versions replication statuses applicable for Global Resiliency.
- HTTP: `POST /bots/{botId}/replicas/{replicaRegion}/botversions` (success 200)
- CLI: `aws lexv2-models list-bot-version-replicas`
- boto3: `list_bot_version_replicas` (client `lexv2-models`)
- IAM actions: `lex:ListBotVersionReplicas`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListBotVersionReplicasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The request for the unique ID in the list of replicated bots. |
| `replicaRegion` | string | uri | yes | length 2..25 | The request for the region used in the list of replicated bots. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum results given in the list of replicated bots. |
| `nextToken` | string | body | no |  | The next token given in the list of replicated bots. |
| `sortBy` | [BotVersionReplicaSortBy](shapes-3.md#botversionreplicasortby) | body | no |  | The requested sort category for the list of replicated bots. |

Response (`ListBotVersionReplicasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique ID of the bots in the list of replicated bots. |
| `sourceRegion` | string | body | length 2..25 | The source region used for the bots in the list of replicated bots. |
| `replicaRegion` | string | body | length 2..25 | The region used for the replicated bots in the list of replicated bots. |
| `botVersionReplicaSummaries` | list<[BotVersionReplicaSummary](shapes-1.md#botversionreplicasummary)> | body |  | The information summary used for the replicated bots in the list of replicated bots. |
| `nextToken` | string | body |  | The next token used for the replicated bots in the list of replicated bots. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBotVersions`

- Gets information about all of the versions of a bot.<br>The `ListBotVersions` operation returns a summary of each version of a bot. For example, if a bot has three numbered versions, the `ListBotVersions` operation returns for summaries, one for each numbered version and one for the `DRAFT` version.<br>The `ListBotVersions` operation always returns at least one version, the `DRAFT` version.
- HTTP: `POST /bots/{botId}/botversions` (success 200)
- CLI: `aws lexv2-models list-bot-versions`
- boto3: `list_bot_versions` (client `lexv2-models`)
- IAM actions: `lex:ListBotVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListBotVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to list versions for. |
| `sortBy` | [BotVersionSortBy](shapes-3.md#botversionsortby) | body | no |  | Specifies sorting parameters for the list of versions. You can specify that the list be sorted by version name in either ascending or descending order. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of versions to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response to the `ListBotVersion` operation contains more results than specified in the `maxResults` parameter, a token is returned in the response. Use that token in the `nextToken` parameter to return the next page of results. |

Response (`ListBotVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to list versions for. |
| `botVersionSummaries` | list<[BotVersionSummary](shapes-1.md#botversionsummary)> | body |  | Summary information for the bot versions that meet the filter criteria specified in the request. The length of the list is specified in the `maxResults` parameter of the request. If there are more versions available, the `nextToken` field contains a token to get the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListBotVersions` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListBotAliases` operation request to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBots`

- Gets a list of available bots.
- HTTP: `POST /bots` (success 200)
- CLI: `aws lexv2-models list-bots`
- boto3: `list_bots` (client `lexv2-models`)
- IAM actions: `lex:ListBots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListBotsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sortBy` | [BotSortBy](shapes-3.md#botsortby) | body | no |  | Specifies sorting parameters for the list of bots. You can specify that the list be sorted by bot name in ascending or descending order. |
| `filters` | list<[BotFilter](shapes-1.md#botfilter)> | body | no | length 1..2 | Provides the specification of a filter used to limit the bots in the response to only those that match the filter specification. You can only specify one filter and one string to filter on. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of bots to return in each page of results. If there are fewer results than the maximum page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListBots` operation contains more results than specified in the `maxResults` parameter, a token is returned in the response.<br>Use the returned token in the `nextToken` parameter of a `ListBots` request to return the next page of results. For a complete set of results, call the `ListBots` operation until the `nextToken` returned in the response is null. |

Response (`ListBotsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botSummaries` | list<[BotSummary](shapes-1.md#botsummary)> | body |  | Summary information for the bots that meet the filter criteria specified in the request. The length of the list is specified in the `maxResults` parameter of the request. If there are more bots available, the `nextToken` field contains a token to the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListBots` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListBots` operation request to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBuiltInIntents`

- Gets a list of built-in intents provided by Amazon Lex that you can use in your bot.<br>To use a built-in intent as a the base for your own intent, include the built-in intent signature in the `parentIntentSignature` parameter when you call the `CreateIntent` operation. For more information, see [CreateIntent](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateIntent.html).
- HTTP: `POST /builtins/locales/{localeId}/intents` (success 200)
- CLI: `aws lexv2-models list-built-in-intents`
- boto3: `list_built_in_intents` (client `lexv2-models`)
- IAM actions: `lex:ListBuiltInIntents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListBuiltInIntentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the intents to list. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `sortBy` | [BuiltInIntentSortBy](shapes-3.md#builtinintentsortby) | body | no |  | Specifies sorting parameters for the list of built-in intents. You can specify that the list be sorted by the built-in intent signature in either ascending or descending order. |
| `maxResults` | integer | body | no | range 20..20 | The maximum number of built-in intents to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListBuiltInIntents` operation contains more results than specified in the `maxResults` parameter, a token is returned in the response. Use that token in the `nextToken` parameter to return the next page of results. |

Response (`ListBuiltInIntentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `builtInIntentSummaries` | list<[BuiltInIntentSummary](shapes-1.md#builtinintentsummary)> | body |  | Summary information for the built-in intents that meet the filter criteria specified in the request. The length of the list is specified in the `maxResults` parameter of the request. If there are more intents available, the `nextToken` field contains a token to get the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListBuiltInIntents` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListBotAliases` operation request to get the next page of results. |
| `localeId` | string | body |  | The language and locale of the intents in the list. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListBuiltInSlotTypes`

- Gets a list of built-in slot types that meet the specified criteria.
- HTTP: `POST /builtins/locales/{localeId}/slottypes` (success 200)
- CLI: `aws lexv2-models list-built-in-slot-types`
- boto3: `list_built_in_slot_types` (client `lexv2-models`)
- IAM actions: `lex:ListBuiltInSlotTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListBuiltInSlotTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the slot types to list. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `sortBy` | [BuiltInSlotTypeSortBy](shapes-3.md#builtinslottypesortby) | body | no |  | Determines the sort order for the response from the `ListBuiltInSlotTypes` operation. You can choose to sort by the slot type signature in either ascending or descending order. |
| `maxResults` | integer | body | no | range 20..20 | The maximum number of built-in slot types to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListBuiltInSlotTypes` operation contains more results than specified in the `maxResults` parameter, a token is returned in the response. Use that token in the `nextToken` parameter to return the next page of results. |

Response (`ListBuiltInSlotTypesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `builtInSlotTypeSummaries` | list<[BuiltInSlotTypeSummary](shapes-1.md#builtinslottypesummary)> | body |  | Summary information for the built-in slot types that meet the filter criteria specified in the request. The length of the list is specified in the `maxResults` parameter of the request. If there are more slot types available, the `nextToken` field contains a token to get the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListBuiltInSlotTypes` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `LIstBuiltInSlotTypes` operation request to get the next page of results. |
| `localeId` | string | body |  | The language and locale of the slot types in the list. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCustomVocabularyItems`

- Paginated list of custom vocabulary items for a given bot locale's custom vocabulary.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/customvocabulary/DEFAULT/list` (success 200)
- CLI: `aws lexv2-models list-custom-vocabulary-items`
- boto3: `list_custom_vocabulary_items` (client `lexv2-models`)
- IAM actions: `lex:ListCustomVocabularyItems`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListCustomVocabularyItemsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the version of the bot associated with this custom vocabulary. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The bot version of the bot to the list custom vocabulary request. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale where this custom vocabulary is used. The string must match one of the supported locales. For more information, see Supported languages (https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of items returned by the list operation. |
| `nextToken` | string | body | no |  | The nextToken identifier to the list custom vocabulary request. |

Response (`ListCustomVocabularyItemsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot associated with this custom vocabulary. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The identifier of the version of the bot associated with this custom vocabulary. |
| `localeId` | string | body |  | The identifier of the language and locale where this custom vocabulary is used. The string must match one of the supported locales. For more information, see [Supported Languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `customVocabularyItems` | list<[CustomVocabularyItem](shapes-1.md#customvocabularyitem)> | body |  | The custom vocabulary items from the list custom vocabulary response. |
| `nextToken` | string | body |  | The nextToken identifier to the list custom vocabulary response. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListExports`

- Lists the exports for a bot, bot locale, or custom vocabulary. Exports are kept in the list for 7 days.
- HTTP: `POST /exports` (success 200)
- CLI: `aws lexv2-models list-exports`
- boto3: `list_exports` (client `lexv2-models`)
- IAM actions: `lex:ListExports`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListExportsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | body | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier that Amazon Lex assigned to the bot. |
| `botVersion` | string | body | no | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot to list exports for. |
| `sortBy` | [ExportSortBy](shapes-3.md#exportsortby) | body | no |  | Determines the field that the list of exports is sorted by. You can sort by the `LastUpdatedDateTime` field in ascending or descending order. |
| `filters` | list<[ExportFilter](shapes-2.md#exportfilter)> | body | no | length 1..1 | Provides the specification of a filter used to limit the exports in the response to only those that match the filter specification. You can only specify one filter and one string to filter on. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of exports to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListExports` operation contains more results that specified in the `maxResults` parameter, a token is returned in the response.<br>Use the returned token in the `nextToken` parameter of a `ListExports` request to return the next page of results. For a complete set of results, call the `ListExports` operation until the `nextToken` returned in the response is null. |
| `localeId` | string | body | no |  | Specifies the resources that should be exported. If you don't specify a resource type in the `filters` parameter, both bot locales and custom vocabularies are exported. |

Response (`ListExportsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier assigned to the bot by Amazon Lex. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that was exported. |
| `exportSummaries` | list<[ExportSummary](shapes-3.md#exportsummary)> | body |  | Summary information for the exports that meet the filter criteria specified in the request. The length of the list is specified in the `maxResults` parameter. If there are more exports available, the `nextToken` field contains a token to get the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListExports` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListExports` operation request to get the next page of results. |
| `localeId` | string | body |  | The locale specified in the request. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListImports`

- Lists the imports for a bot, bot locale, or custom vocabulary. Imports are kept in the list for 7 days.
- HTTP: `POST /imports` (success 200)
- CLI: `aws lexv2-models list-imports`
- boto3: `list_imports` (client `lexv2-models`)
- IAM actions: `lex:ListImports`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListImportsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | body | no | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier that Amazon Lex assigned to the bot. |
| `botVersion` | string | body | no | length 5..5; pattern `^DRAFT$` | The version of the bot to list imports for. |
| `sortBy` | [ImportSortBy](shapes-3.md#importsortby) | body | no |  | Determines the field that the list of imports is sorted by. You can sort by the `LastUpdatedDateTime` field in ascending or descending order. |
| `filters` | list<[ImportFilter](shapes-2.md#importfilter)> | body | no | length 1..1 | Provides the specification of a filter used to limit the bots in the response to only those that match the filter specification. You can only specify one filter and one string to filter on. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of imports to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListImports` operation contains more results than specified in the `maxResults` parameter, a token is returned in the response.<br>Use the returned token in the `nextToken` parameter of a `ListImports` request to return the next page of results. For a complete set of results, call the `ListImports` operation until the `nextToken` returned in the response is null. |
| `localeId` | string | body | no |  | Specifies the locale that should be present in the list. If you don't specify a resource type in the `filters` parameter, the list contains both bot locales and custom vocabularies. |

Response (`ListImportsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier assigned by Amazon Lex to the bot. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot that was imported. It will always be `DRAFT`. |
| `importSummaries` | list<[ImportSummary](shapes-2.md#importsummary)> | body |  | Summary information for the imports that meet the filter criteria specified in the request. The length of the list is specified in the `maxResults` parameter. If there are more imports available, the `nextToken` field contains a token to get the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListImports` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListImports` operation request to get the next page of results. |
| `localeId` | string | body |  | The locale specified in the request. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListIntentMetrics`

- Retrieves summary metrics for the intents in your bot. The following fields are required:<br>- `metrics` – A list of [AnalyticsIntentMetric](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_AnalyticsIntentMetric.html) objects. In each object, use the `name` field to specify the metric to calculate, the `statistic` field to specify whether to calculate the `Sum`, `Average`, or `Max` number, and the `order` field to specify whether to sort the results in `Ascending` or `Descending` order.<br>- `startDateTime` and `endDateTime` – Define a time range for which you want to retrieve results.<br>Of the optional fields, you can organize the results in the following ways:<br>- Use the `filters` field to filter the results, the `groupBy` field to specify categories by which to group the results, and the `binBy` field to specify time intervals by which to group the results.<br>- Use the `maxResults` field to limit the number of results to return in a single response and the `nextToken` field to return the next batch of results if the response does not return the full set of results.<br>Note that an `order` field exists in both `binBy` and `metrics`. You can specify only one `order` in a given request.
- HTTP: `POST /bots/{botId}/analytics/intentmetrics` (success 200)
- CLI: `aws lexv2-models list-intent-metrics`
- boto3: `list_intent_metrics` (client `lexv2-models`)
- IAM actions: `lex:ListIntentMetrics`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListIntentMetricsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot for which you want to retrieve intent metrics. |
| `startDateTime` | timestamp | body | yes |  | The timestamp that marks the beginning of the range of time for which you want to see intent metrics. |
| `endDateTime` | timestamp | body | yes |  | The date and time that marks the end of the range of time for which you want to see intent metrics. |
| `metrics` | list<[AnalyticsIntentMetric](shapes-1.md#analyticsintentmetric)> | body | yes | length 1..5 | A list of objects, each of which contains a metric you want to list, the statistic for the metric you want to return, and the order by which to organize the results. |
| `binBy` | list<[AnalyticsBinBySpecification](shapes-1.md#analyticsbinbyspecification)> | body | no | length 1..1 | A list of objects, each of which contains specifications for organizing the results by time. |
| `groupBy` | list<[AnalyticsIntentGroupBySpecification](shapes-1.md#analyticsintentgroupbyspecification)> | body | no | length 1..3 | A list of objects, each of which specifies how to group the results. You can group by the following criteria:<br>- `IntentName` – The name of the intent.<br>- `IntentEndState` – The final state of the intent. The possible end states are detailed in [Key definitions](https://docs.aws.amazon.com/analytics-key-definitions-intents) in the user guide. |
| `filters` | list<[AnalyticsIntentFilter](shapes-1.md#analyticsintentfilter)> | body | no | length 1..9 | A list of objects, each of which describes a condition by which you want to filter the results. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in each page of results. If there are fewer results than the maximum page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the ListIntentMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListIntentMetrics request to return the next page of results. For a complete set of results, call the ListIntentMetrics operation until the nextToken returned in the response is null. |

Response (`ListIntentMetricsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot for which you retrieved intent metrics. |
| `results` | list<[AnalyticsIntentResult](shapes-1.md#analyticsintentresult)> | body |  | The results for the intent metrics. |
| `nextToken` | string | body |  | If the response from the ListIntentMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListIntentMetrics request to return the next page of results. For a complete set of results, call the ListIntentMetrics operation until the nextToken returned in the response is null. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListIntentPaths`

- Retrieves summary statistics for a path of intents that users take over sessions with your bot. The following fields are required:<br>- `startDateTime` and `endDateTime` – Define a time range for which you want to retrieve results.<br>- `intentPath` – Define an order of intents for which you want to retrieve metrics. Separate intents in the path with a forward slash. For example, populate the `intentPath` field with `/BookCar/BookHotel` to see details about how many times users invoked the `BookCar` and `BookHotel` intents in that order.<br>Use the optional `filters` field to filter the results.
- HTTP: `POST /bots/{botId}/analytics/intentpaths` (success 200)
- CLI: `aws lexv2-models list-intent-paths`
- boto3: `list_intent_paths` (client `lexv2-models`)
- IAM actions: `lex:ListIntentPaths`

Request (`ListIntentPathsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot for which you want to retrieve intent path metrics. |
| `startDateTime` | timestamp | body | yes |  | The date and time that marks the beginning of the range of time for which you want to see intent path metrics. |
| `endDateTime` | timestamp | body | yes |  | The date and time that marks the end of the range of time for which you want to see intent path metrics. |
| `intentPath` | string | body | yes | length 1..1024 | The intent path for which you want to retrieve metrics. Use a forward slash to separate intents in the path. For example:<br>- /BookCar<br>- /BookCar/BookHotel<br>- /BookHotel/BookCar |
| `filters` | list<[AnalyticsPathFilter](shapes-1.md#analyticspathfilter)> | body | no | length 1..5 | A list of objects, each describes a condition by which you want to filter the results. |

Response (`ListIntentPathsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nodeSummaries` | list<[AnalyticsIntentNodeSummary](shapes-1.md#analyticsintentnodesummary)> | body | length 1..100 | A list of objects, each of which contains information about a node in the intent path for which you requested metrics. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListIntentStageMetrics`

- Retrieves summary metrics for the stages within intents in your bot. The following fields are required:<br>- `metrics` – A list of [AnalyticsIntentStageMetric](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_AnalyticsIntentStageMetric.html) objects. In each object, use the `name` field to specify the metric to calculate, the `statistic` field to specify whether to calculate the `Sum`, `Average`, or `Max` number, and the `order` field to specify whether to sort the results in `Ascending` or `Descending` order.<br>- `startDateTime` and `endDateTime` – Define a time range for which you want to retrieve results.<br>Of the optional fields, you can organize the results in the following ways:<br>- Use the `filters` field to filter the results, the `groupBy` field to specify categories by which to group the results, and the `binBy` field to specify time intervals by which to group the results.<br>- Use the `maxResults` field to limit the number of results to return in a single response and the `nextToken` field to return the next batch of results if the response does not return the full set of results.<br>Note that an `order` field exists in both `binBy` and `metrics`. You can only specify one `order` in a given request.
- HTTP: `POST /bots/{botId}/analytics/intentstagemetrics` (success 200)
- CLI: `aws lexv2-models list-intent-stage-metrics`
- boto3: `list_intent_stage_metrics` (client `lexv2-models`)
- IAM actions: `lex:ListIntentStageMetrics`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListIntentStageMetricsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot for which you want to retrieve intent stage metrics. |
| `startDateTime` | timestamp | body | yes |  | The date and time that marks the beginning of the range of time for which you want to see intent stage metrics. |
| `endDateTime` | timestamp | body | yes |  | The date and time that marks the end of the range of time for which you want to see intent stage metrics. |
| `metrics` | list<[AnalyticsIntentStageMetric](shapes-1.md#analyticsintentstagemetric)> | body | yes | length 1..5 | A list of objects, each of which contains a metric you want to list, the statistic for the metric you want to return, and the method by which to organize the results. |
| `binBy` | list<[AnalyticsBinBySpecification](shapes-1.md#analyticsbinbyspecification)> | body | no | length 1..1 | A list of objects, each of which contains specifications for organizing the results by time. |
| `groupBy` | list<[AnalyticsIntentStageGroupBySpecification](shapes-1.md#analyticsintentstagegroupbyspecification)> | body | no | length 1..2 | A list of objects, each of which specifies how to group the results. You can group by the following criteria:<br>- `IntentStageName` – The name of the intent stage.<br>- `SwitchedToIntent` – The intent to which the conversation was switched (if any). |
| `filters` | list<[AnalyticsIntentStageFilter](shapes-1.md#analyticsintentstagefilter)> | body | no | length 1..9 | A list of objects, each of which describes a condition by which you want to filter the results. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in each page of results. If there are fewer results than the maximum page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the ListIntentStageMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListIntentStageMetrics request to return the next page of results. For a complete set of results, call the ListIntentStageMetrics operation until the nextToken returned in the response is null. |

Response (`ListIntentStageMetricsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot for which you retrieved intent stage metrics. |
| `results` | list<[AnalyticsIntentStageResult](shapes-1.md#analyticsintentstageresult)> | body |  | The results for the intent stage metrics. |
| `nextToken` | string | body |  | If the response from the ListIntentStageMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListIntentStageMetrics request to return the next page of results. For a complete set of results, call the ListIntentStageMetrics operation until the nextToken returned in the response is null. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListIntents`

- Get a list of intents that meet the specified criteria.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/intents` (success 200)
- CLI: `aws lexv2-models list-intents`
- boto3: `list_intents` (client `lexv2-models`)
- IAM actions: `lex:ListIntents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListIntentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that contains the intent. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that contains the intent. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the intents to list. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `sortBy` | [IntentSortBy](shapes-3.md#intentsortby) | body | no |  | Determines the sort order for the response from the `ListIntents` operation. You can choose to sort by the intent name or last updated date in either ascending or descending order. |
| `filters` | list<[IntentFilter](shapes-2.md#intentfilter)> | body | no | length 1..1 | Provides the specification of a filter used to limit the intents in the response to only those that match the filter specification. You can only specify one filter and only one string to filter on. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of intents to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListIntents` operation contains more results than specified in the `maxResults` parameter, a token is returned in the response.<br>Use the returned token in the `nextToken` parameter of a `ListIntents` request to return the next page of results. For a complete set of results, call the `ListIntents` operation until the `nextToken` returned in the response is null. |

Response (`ListIntentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the intent. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that contains the intent. |
| `localeId` | string | body |  | The language and locale of the intents in the list. |
| `intentSummaries` | list<[IntentSummary](shapes-2.md#intentsummary)> | body |  | Summary information for the intents that meet the filter criteria specified in the request. The length of the list is specified in the `maxResults` parameter of the request. If there are more intents available, the `nextToken` field contains a token to get the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListIntents` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListIntents` operation request to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListRecommendedIntents`

- Gets a list of recommended intents provided by the bot recommendation that you can use in your bot. Intents in the response are ordered by relevance.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/botrecommendations/{botRecommendationId}/intents` (success 200)
- CLI: `aws lexv2-models list-recommended-intents`
- boto3: `list_recommended_intents` (client `lexv2-models`)
- IAM actions: `lex:ListRecommendedIntents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListRecommendedIntentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot associated with the recommended intents. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the recommended intents. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the recommended intents. |
| `botRecommendationId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot recommendation that contains the recommended intents. |
| `nextToken` | string | body | no |  | If the response from the ListRecommendedIntents operation contains more results than specified in the maxResults parameter, a token is returned in the response. Use that token in the nextToken parameter to return the next page of results. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of bot recommendations to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |

Response (`ListRecommendedIntentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot associated with the recommended intent. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot that contains the intent. |
| `localeId` | string | body |  | The identifier of the language and locale of the intents to list. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `botRecommendationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot recommendation that contains the recommended intent. |
| `summaryList` | list<[RecommendedIntentSummary](shapes-2.md#recommendedintentsummary)> | body |  | Summary information for the intents that meet the filter criteria specified in the request. The length of the list is specified in the maxResults parameter of the request. If there are more intents available, the nextToken field contains a token to get the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the ListRecommendedIntents operation. If the nextToken field is present, you send the contents as the nextToken parameter of a ListRecommendedIntents operation request to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListSessionAnalyticsData`

- Retrieves a list of metadata for individual user sessions with your bot. The `startDateTime` and `endDateTime` fields are required. These fields define a time range for which you want to retrieve results. Of the optional fields, you can organize the results in the following ways:<br>- Use the `filters` field to filter the results and the `sortBy` field to specify the values by which to sort the results.<br>- Use the `maxResults` field to limit the number of results to return in a single response and the `nextToken` field to return the next batch of results if the response does not return the full set of results.
- HTTP: `POST /bots/{botId}/analytics/sessions` (success 200)
- CLI: `aws lexv2-models list-session-analytics-data`
- boto3: `list_session_analytics_data` (client `lexv2-models`)
- IAM actions: `lex:ListSessionAnalyticsData`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListSessionAnalyticsDataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot for which you want to retrieve session analytics. |
| `startDateTime` | timestamp | body | yes |  | The date and time that marks the beginning of the range of time for which you want to see session analytics. |
| `endDateTime` | timestamp | body | yes |  | The date and time that marks the end of the range of time for which you want to see session analytics. |
| `sortBy` | [SessionDataSortBy](shapes-2.md#sessiondatasortby) | body | no |  | An object specifying the measure and method by which to sort the session analytics data. |
| `filters` | list<[AnalyticsSessionFilter](shapes-1.md#analyticssessionfilter)> | body | no | length 1..10 | A list of objects, each of which describes a condition by which you want to filter the results. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in each page of results. If there are fewer results than the maximum page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the ListSessionAnalyticsData operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListSessionAnalyticsData request to return the next page of results. For a complete set of results, call the ListSessionAnalyticsData operation until the nextToken returned in the response is null. |

Response (`ListSessionAnalyticsDataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that the sessions belong to. |
| `nextToken` | string | body |  | If the response from the ListSessionAnalyticsData operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListSessionAnalyticsData request to return the next page of results. For a complete set of results, call the ListSessionAnalyticsData operation until the nextToken returned in the response is null. |
| `sessions` | list<[SessionSpecification](shapes-2.md#sessionspecification)> | body |  | A list of objects, each of which contains information about a session with the bot. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListSessionMetrics`

- Retrieves summary metrics for the user sessions with your bot. The following fields are required:<br>- `metrics` – A list of [AnalyticsSessionMetric](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_AnalyticsSessionMetric.html) objects. In each object, use the `name` field to specify the metric to calculate, the `statistic` field to specify whether to calculate the `Sum`, `Average`, or `Max` number, and the `order` field to specify whether to sort the results in `Ascending` or `Descending` order.<br>- `startDateTime` and `endDateTime` – Define a time range for which you want to retrieve results.<br>Of the optional fields, you can organize the results in the following ways:<br>- Use the `filters` field to filter the results, the `groupBy` field to specify categories by which to group the results, and the `binBy` field to specify time intervals by which to group the results.<br>- Use the `maxResults` field to limit the number of results to return in a single response and the `nextToken` field to return the next batch of results if the response does not return the full set of results.<br>Note that an `order` field exists in both `binBy` and `metrics`. Currently, you can specify it in either field, but not in both.
- HTTP: `POST /bots/{botId}/analytics/sessionmetrics` (success 200)
- CLI: `aws lexv2-models list-session-metrics`
- boto3: `list_session_metrics` (client `lexv2-models`)
- IAM actions: `lex:ListSessionMetrics`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListSessionMetricsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot for which you want to retrieve session metrics. |
| `startDateTime` | timestamp | body | yes |  | The date and time that marks the beginning of the range of time for which you want to see session metrics. |
| `endDateTime` | timestamp | body | yes |  | The date and time that marks the end of the range of time for which you want to see session metrics. |
| `metrics` | list<[AnalyticsSessionMetric](shapes-1.md#analyticssessionmetric)> | body | yes | length 1..7 | A list of objects, each of which contains a metric you want to list, the statistic for the metric you want to return, and the method by which to organize the results. |
| `binBy` | list<[AnalyticsBinBySpecification](shapes-1.md#analyticsbinbyspecification)> | body | no | length 1..1 | A list of objects, each of which contains specifications for organizing the results by time. |
| `groupBy` | list<[AnalyticsSessionGroupBySpecification](shapes-1.md#analyticssessiongroupbyspecification)> | body | no | length 1..2 | A list of objects, each of which specifies how to group the results. You can group by the following criteria:<br>- `ConversationEndState` – The final state of the conversation. The possible end states are detailed in [Key definitions](https://docs.aws.amazon.com/analytics-key-definitions-conversations) in the user guide.<br>- `LocaleId` – The unique identifier of the bot locale. |
| `filters` | list<[AnalyticsSessionFilter](shapes-1.md#analyticssessionfilter)> | body | no | length 1..10 | A list of objects, each of which describes a condition by which you want to filter the results. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in each page of results. If there are fewer results than the maximum page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the ListSessionMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListSessionMetrics request to return the next page of results. For a complete set of results, call the ListSessionMetrics operation until the nextToken returned in the response is null. |

Response (`ListSessionMetricsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot for which you retrieved session metrics. |
| `results` | list<[AnalyticsSessionResult](shapes-1.md#analyticssessionresult)> | body |  | The results for the session metrics. |
| `nextToken` | string | body |  | If the response from the ListSessionMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListSessionMetrics request to return the next page of results. For a complete set of results, call the ListSessionMetrics operation until the nextToken returned in the response is null. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListSlotTypes`

- Gets a list of slot types that match the specified criteria.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/slottypes` (success 200)
- CLI: `aws lexv2-models list-slot-types`
- boto3: `list_slot_types` (client `lexv2-models`)
- IAM actions: `lex:ListSlotTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListSlotTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that contains the slot types. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that contains the slot type. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the slot types to list. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `sortBy` | [SlotTypeSortBy](shapes-3.md#slottypesortby) | body | no |  | Determines the sort order for the response from the `ListSlotTypes` operation. You can choose to sort by the slot type name or last updated date in either ascending or descending order. |
| `filters` | list<[SlotTypeFilter](shapes-2.md#slottypefilter)> | body | no | length 1..1 | Provides the specification of a filter used to limit the slot types in the response to only those that match the filter specification. You can only specify one filter and only one string to filter on. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of slot types to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListSlotTypes` operation contains more results than specified in the `maxResults` parameter, a token is returned in the response. Use that token in the `nextToken` parameter to return the next page of results. |

Response (`ListSlotTypesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the slot types. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that contains the slot types. |
| `localeId` | string | body |  | The language and local of the slot types in the list. |
| `slotTypeSummaries` | list<[SlotTypeSummary](shapes-2.md#slottypesummary)> | body |  | Summary information for the slot types that meet the filter criteria specified in the request. The length of the list is specified in the `maxResults` parameter of the request. If there are more slot types available, the `nextToken` field contains a token to get the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListSlotTypes` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListSlotTypes` operation request to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListSlots`

- Gets a list of slots that match the specified criteria.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/intents/{intentId}/slots` (success 200)
- CLI: `aws lexv2-models list-slots`
- boto3: `list_slots` (client `lexv2-models`)
- IAM actions: `lex:ListSlots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListSlotsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the slot. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that contains the slot. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the slots to list. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html). |
| `intentId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the intent that contains the slot. |
| `sortBy` | [SlotSortBy](shapes-3.md#slotsortby) | body | no |  | Determines the sort order for the response from the `ListSlots` operation. You can choose to sort by the slot name or last updated date in either ascending or descending order. |
| `filters` | list<[SlotFilter](shapes-2.md#slotfilter)> | body | no | length 1..1 | Provides the specification of a filter used to limit the slots in the response to only those that match the filter specification. You can only specify one filter and only one string to filter on. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of slots to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListSlots` operation contains more results than specified in the `maxResults` parameter, a token is returned in the response. Use that token in the `nextToken` parameter to return the next page of results. |

Response (`ListSlotsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the slots. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot that contains the slots. |
| `localeId` | string | body |  | The language and locale of the slots in the list. |
| `intentId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the intent that contains the slots. |
| `slotSummaries` | list<[SlotSummary](shapes-3.md#slotsummary)> | body |  | Summary information for the slots that meet the filter criteria specified in the request. The length of the list is specified in the `maxResults` parameter of the request. If there are more slots available, the `nextToken` field contains a token to get the next page of results. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListSlots` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListSlots` operation request to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTagsForResource`

- Gets a list of tags associated with a resource. Only bots, bot aliases, and bot channels can have tags associated with them.
- HTTP: `GET /tags/{resourceARN}` (success 200)
- CLI: `aws lexv2-models list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `lexv2-models`)
- IAM actions: `lex:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to get a list of tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | The tags associated with a resource. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTestExecutionResultItems`

- Gets a list of test execution result items.
- HTTP: `POST /testexecutions/{testExecutionId}/results` (success 200)
- CLI: `aws lexv2-models list-test-execution-result-items`
- boto3: `list_test_execution_result_items` (client `lexv2-models`)
- IAM actions: `lex:ListTestExecutionResultItems`, `lex:ListTestSetRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListTestExecutionResultItemsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testExecutionId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test execution to list the result items. |
| `resultFilterBy` | [TestExecutionResultFilterBy](shapes-3.md#testexecutionresultfilterby) | body | yes |  | The filter for the list of results from the test set execution. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of test execution result items to return in each page. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the `ListTestExecutionResultItems` operation contains more results than specified in the `maxResults` parameter, a token is returned in the response. Use that token in the `nextToken` parameter to return the next page of results. |

Response (`ListTestExecutionResultItemsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testExecutionResults` | [TestExecutionResultItems](shapes-3.md#testexecutionresultitems) | body |  | The list of results from the test execution. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the `ListTestExecutionResultItems` operation. If the `nextToken` field is present, you send the contents as the `nextToken` parameter of a `ListTestExecutionResultItems` operation request to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTestExecutions`

- The list of test set executions.
- HTTP: `POST /testexecutions` (success 200)
- CLI: `aws lexv2-models list-test-executions`
- boto3: `list_test_executions` (client `lexv2-models`)
- IAM actions: `lex:ListTestExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListTestExecutionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sortBy` | [TestExecutionSortBy](shapes-3.md#testexecutionsortby) | body | no |  | The sort order of the test set executions. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of test executions to return in each page. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the ListTestExecutions operation contains more results than specified in the maxResults parameter, a token is returned in the response. Use that token in the nextToken parameter to return the next page of results. |

Response (`ListTestExecutionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testExecutions` | list<[TestExecutionSummary](shapes-3.md#testexecutionsummary)> | body |  | The list of test executions. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the ListTestExecutions operation. If the nextToken field is present, you send the contents as the nextToken parameter of a ListTestExecutions operation request to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTestSetRecords`

- The list of test set records.
- HTTP: `POST /testsets/{testSetId}/records` (success 200)
- CLI: `aws lexv2-models list-test-set-records`
- boto3: `list_test_set_records` (client `lexv2-models`)
- IAM actions: `lex:ListTestSetRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListTestSetRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testSetId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the test set to list its test set records. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of test set records to return in each page. If there are fewer records than the max page size, only the actual number of records are returned. |
| `nextToken` | string | body | no |  | If the response from the ListTestSetRecords operation contains more results than specified in the maxResults parameter, a token is returned in the response. Use that token in the nextToken parameter to return the next page of results. |

Response (`ListTestSetRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testSetRecords` | list<[TestSetTurnRecord](shapes-3.md#testsetturnrecord)> | body |  | The list of records from the test set. |
| `nextToken` | string | body |  | A token that indicates whether there are more records to return in a response to the ListTestSetRecords operation. If the nextToken field is present, you send the contents as the nextToken parameter of a ListTestSetRecords operation request to get the next page of records. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTestSets`

- The list of the test sets
- HTTP: `POST /testsets` (success 200)
- CLI: `aws lexv2-models list-test-sets`
- boto3: `list_test_sets` (client `lexv2-models`)
- IAM actions: `lex:ListTestSets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListTestSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sortBy` | [TestSetSortBy](shapes-3.md#testsetsortby) | body | no |  | The sort order for the list of test sets. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of test sets to return in each page. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the ListTestSets operation contains more results than specified in the maxResults parameter, a token is returned in the response. Use that token in the nextToken parameter to return the next page of results. |

Response (`ListTestSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testSets` | list<[TestSetSummary](shapes-3.md#testsetsummary)> | body |  | The selected test sets in a list of test sets. |
| `nextToken` | string | body |  | A token that indicates whether there are more results to return in a response to the ListTestSets operation. If the nextToken field is present, you send the contents as the nextToken parameter of a ListTestSets operation request to get the next page of results. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListUtteranceAnalyticsData`

- Note:<br>To use this API operation, your IAM role must have permissions to perform the [ListAggregatedUtterances](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListAggregatedUtterances.html) operation, which provides access to utterance-related analytics. See [Viewing utterance statistics](https://docs.aws.amazon.com/lexv2/latest/dg/monitoring-utterances.html) for the IAM policy to apply to the IAM role.<br>Retrieves a list of metadata for individual user utterances to your bot. The following fields are required:<br>- `startDateTime` and `endDateTime` – Define a time range for which you want to retrieve results.<br>Of the optional fields, you can organize the results in the following ways:<br>- Use the `filters` field to filter the results and the `sortBy` field to specify the values by which to sort the results.<br>- Use the `maxResults` field to limit the number of results to return in a single response and the `nextToken` field to return the next batch of results if the response does not return the full set of results.
- HTTP: `POST /bots/{botId}/analytics/utterances` (success 200)
- CLI: `aws lexv2-models list-utterance-analytics-data`
- boto3: `list_utterance_analytics_data` (client `lexv2-models`)
- IAM actions: `lex:ListAggregatedUtterances`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListUtteranceAnalyticsDataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot for which you want to retrieve utterance analytics. |
| `startDateTime` | timestamp | body | yes |  | The date and time that marks the beginning of the range of time for which you want to see utterance analytics. |
| `endDateTime` | timestamp | body | yes |  | The date and time that marks the end of the range of time for which you want to see utterance analytics. |
| `sortBy` | [UtteranceDataSortBy](shapes-3.md#utterancedatasortby) | body | no |  | An object specifying the measure and method by which to sort the utterance analytics data. |
| `filters` | list<[AnalyticsUtteranceFilter](shapes-1.md#analyticsutterancefilter)> | body | no | length 1..9 | A list of objects, each of which describes a condition by which you want to filter the results. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in each page of results. If there are fewer results than the maximum page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the ListUtteranceAnalyticsData operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListUtteranceAnalyticsData request to return the next page of results. For a complete set of results, call the ListUtteranceAnalyticsData operation until the nextToken returned in the response is null. |

Response (`ListUtteranceAnalyticsDataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot that the utterances belong to. |
| `nextToken` | string | body |  | If the response from the ListUtteranceAnalyticsData operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListUtteranceAnalyticsData request to return the next page of results. For a complete set of results, call the ListUtteranceAnalyticsData operation until the nextToken returned in the response is null. |
| `utterances` | list<[UtteranceSpecification](shapes-3.md#utterancespecification)> | body |  | A list of objects, each of which contains information about an utterance in a user session with your bot. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListUtteranceMetrics`

- Note:<br>To use this API operation, your IAM role must have permissions to perform the [ListAggregatedUtterances](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_ListAggregatedUtterances.html) operation, which provides access to utterance-related analytics. See [Viewing utterance statistics](https://docs.aws.amazon.com/lexv2/latest/dg/monitoring-utterances.html) for the IAM policy to apply to the IAM role.<br>Retrieves summary metrics for the utterances in your bot. The following fields are required:<br>- `metrics` – A list of [AnalyticsUtteranceMetric](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_AnalyticsUtteranceMetric.html) objects. In each object, use the `name` field to specify the metric to calculate, the `statistic` field to specify whether to calculate the `Sum`, `Average`, or `Max` number, and the `order` field to specify whether to sort the results in `Ascending` or `Descending` order.<br>- `startDateTime` and `endDateTime` – Define a time range for which you want to retrieve results.<br>Of the optional fields, you can organize the results in the following ways:<br>- Use the `filters` field to filter the results, the `groupBy` field to specify categories by which to group the results, and the `binBy` field to specify time intervals by which to group the results.<br>- Use the `maxResults` field to limit the number of results to return in a single response and the `nextToken` field to return the next batch of results if the response does not return the full set of results.<br>Note that an `order` field exists in both `binBy` and `metrics`. Currently, you can specify it in either field, but not in both.
- HTTP: `POST /bots/{botId}/analytics/utterancemetrics` (success 200)
- CLI: `aws lexv2-models list-utterance-metrics`
- boto3: `list_utterance_metrics` (client `lexv2-models`)
- IAM actions: `lex:ListAggregatedUtterances`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListUtteranceMetricsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot for which you want to retrieve utterance metrics. |
| `startDateTime` | timestamp | body | yes |  | The date and time that marks the beginning of the range of time for which you want to see utterance metrics. |
| `endDateTime` | timestamp | body | yes |  | The date and time that marks the end of the range of time for which you want to see utterance metrics. |
| `metrics` | list<[AnalyticsUtteranceMetric](shapes-1.md#analyticsutterancemetric)> | body | yes | length 1..4 | A list of objects, each of which contains a metric you want to list, the statistic for the metric you want to return, and the method by which to organize the results. |
| `binBy` | list<[AnalyticsBinBySpecification](shapes-1.md#analyticsbinbyspecification)> | body | no | length 1..1 | A list of objects, each of which contains specifications for organizing the results by time. |
| `groupBy` | list<[AnalyticsUtteranceGroupBySpecification](shapes-1.md#analyticsutterancegroupbyspecification)> | body | no | length 1..2 | A list of objects, each of which specifies how to group the results. You can group by the following criteria:<br>- `UtteranceText` – The transcription of the utterance.<br>- `UtteranceState` – The state of the utterance. The possible states are detailed in [Key definitions](https://docs.aws.amazon.com/analytics-key-definitions-utterances) in the user guide. |
| `attributes` | list<[AnalyticsUtteranceAttribute](shapes-1.md#analyticsutteranceattribute)> | body | no | length 1..1 | A list containing attributes related to the utterance that you want the response to return. The following attributes are possible:<br>- `LastUsedIntent` – The last used intent at the time of the utterance. |
| `filters` | list<[AnalyticsUtteranceFilter](shapes-1.md#analyticsutterancefilter)> | body | no | length 1..9 | A list of objects, each of which describes a condition by which you want to filter the results. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in each page of results. If there are fewer results than the maximum page size, only the actual number of results are returned. |
| `nextToken` | string | body | no |  | If the response from the ListUtteranceMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListUtteranceMetrics request to return the next page of results. For a complete set of results, call the ListUtteranceMetrics operation until the nextToken returned in the response is null. |

Response (`ListUtteranceMetricsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier for the bot for which you retrieved utterance metrics. |
| `results` | list<[AnalyticsUtteranceResult](shapes-1.md#analyticsutteranceresult)> | body |  | The results for the utterance metrics. |
| `nextToken` | string | body |  | If the response from the ListUtteranceMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.<br>Use the returned token in the nextToken parameter of a ListUtteranceMetrics request to return the next page of results. For a complete set of results, call the ListUtteranceMetrics operation until the nextToken returned in the response is null. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `SearchAssociatedTranscripts`

- Search for associated transcripts that meet the specified criteria.
- HTTP: `POST /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/botrecommendations/{botRecommendationId}/associatedtranscripts` (success 200)
- CLI: `aws lexv2-models search-associated-transcripts`
- boto3: `search_associated_transcripts` (client `lexv2-models`)
- IAM actions: `lex:SearchAssociatedTranscripts`

Request (`SearchAssociatedTranscriptsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot associated with the transcripts that you are searching. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot containing the transcripts that you are searching. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the transcripts to search. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) |
| `botRecommendationId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot recommendation associated with the transcripts to search. |
| `searchOrder` | [SearchOrder](shapes-2.md#searchorder) | body | no |  | How SearchResults are ordered. Valid values are Ascending or Descending. The default is Descending. |
| `filters` | list<[AssociatedTranscriptFilter](shapes-1.md#associatedtranscriptfilter)> | body | yes | length 1..1 | A list of filter objects. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of bot recommendations to return in each page of results. If there are fewer results than the max page size, only the actual number of results are returned. |
| `nextIndex` | integer | body | no | range 0..10000000 | If the response from the SearchAssociatedTranscriptsRequest operation contains more results than specified in the maxResults parameter, an index is returned in the response. Use that index in the nextIndex parameter to return the next page of results. |

Response (`SearchAssociatedTranscriptsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot associated with the transcripts that you are searching. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot containing the transcripts that you are searching. |
| `localeId` | string | body |  | The identifier of the language and locale of the transcripts to search. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) |
| `botRecommendationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot recommendation associated with the transcripts to search. |
| `nextIndex` | integer | body | range 0..10000000 | A index that indicates whether there are more results to return in a response to the SearchAssociatedTranscripts operation. If the nextIndex field is present, you send the contents as the nextIndex parameter of a SearchAssociatedTranscriptsRequest operation to get the next page of results. |
| `associatedTranscripts` | list<[AssociatedTranscript](shapes-1.md#associatedtranscript)> | body |  | The object that contains the associated transcript that meet the criteria you specified. |
| `totalResults` | integer | body | range 1..1000 | The total number of transcripts returned by the search. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartBotAnalyzer`

- Initiates an asynchronous analysis of your bot configuration using AI-powered analysis to identify potential issues and recommend improvements based on AWS best practices.<br>The analysis examines your bot's configuration, including intents, utterances, slots, and conversation flows, to provide actionable recommendations for optimization.
- HTTP: `POST /bots/{botId}/botanalyzer` (success 202)
- CLI: `aws lexv2-models start-bot-analyzer`
- boto3: `start_bot_analyzer` (client `lexv2-models`)
- IAM actions: `lex:StartBotAnalyzer`

Request (`StartBotAnalyzerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot to analyze. |
| `analysisScope` | [AnalysisScope](shapes-1.md#analysisscope) | body | yes |  | The scope of analysis to perform. Currently only `BotLocale` scope is supported.<br>Valid Values: `BotLocale` |
| `localeId` | string | body | no |  | The locale identifier for the bot locale to analyze. Required when `analysisScope` is `BotLocale`. |
| `botVersion` | string | body | no | length 5..5; pattern `^DRAFT$` | The version of the bot to analyze. Defaults to `DRAFT` if not specified. |

Response (`StartBotAnalyzerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot being analyzed. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot being analyzed. |
| `localeId` | string | body |  | The locale identifier of the bot locale being analyzed. |
| `botAnalyzerStatus` | [BotAnalyzerStatus](shapes-1.md#botanalyzerstatus) | body |  | The current status of the analysis. The initial status is `Processing`.<br>Valid Values: `Processing \| Available \| Failed \| Stopping \| Stopped` |
| `botAnalyzerRequestId` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for this analysis request. Use this identifier to check the status and retrieve results. |
| `creationDateTime` | timestamp | body |  | The date and time when the analysis was initiated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartBotRecommendation`

- Use this to provide your transcript data, and to start the bot recommendation process.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/botrecommendations` (success 202)
- CLI: `aws lexv2-models start-bot-recommendation`
- boto3: `start_bot_recommendation` (client `lexv2-models`)
- IAM actions: `lex:CreateIntent`, `lex:CreateSlot`, `lex:CreateSlotType`, `lex:DeleteIntent`, `lex:DeleteSlot`, `lex:DeleteSlotType`, `lex:StartBotRecommendation`

Request (`StartBotRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot containing the bot recommendation. |
| `botVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the bot containing the bot recommendation. |
| `localeId` | string | uri | yes |  | The identifier of the language and locale of the bot recommendation to start. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) |
| `transcriptSourceSetting` | [TranscriptSourceSetting](shapes-3.md#transcriptsourcesetting) | body | yes |  | The object representing the Amazon S3 bucket containing the transcript, as well as the associated metadata. |
| `encryptionSetting` | [EncryptionSetting](shapes-2.md#encryptionsetting) | body | no |  | The object representing the passwords that will be used to encrypt the data related to the bot recommendation results, as well as the KMS key ARN used to encrypt the associated metadata. |

Response (`StartBotRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot containing the bot recommendation. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot containing the bot recommendation. |
| `localeId` | string | body |  | The identifier of the language and locale of the bot recommendation to start. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) |
| `botRecommendationStatus` | [BotRecommendationStatus](shapes-1.md#botrecommendationstatus) | body |  | The status of the bot recommendation.<br>If the status is Failed, then the reasons for the failure are listed in the failureReasons field. |
| `botRecommendationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot recommendation that you have created. |
| `creationDateTime` | timestamp | body |  | A timestamp of the date and time that the bot recommendation was created. |
| `transcriptSourceSetting` | [TranscriptSourceSetting](shapes-3.md#transcriptsourcesetting) | body |  | The object representing the Amazon S3 bucket containing the transcript, as well as the associated metadata. |
| `encryptionSetting` | [EncryptionSetting](shapes-2.md#encryptionsetting) | body |  | The object representing the passwords that were used to encrypt the data related to the bot recommendation results, as well as the KMS key ARN used to encrypt the associated metadata. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartBotResourceGeneration`

- Starts a request for the descriptive bot builder to generate a bot locale configuration based on the prompt you provide it. After you make this call, use the `DescribeBotResourceGeneration` operation to check on the status of the generation and for the `generatedBotLocaleUrl` when the generation is complete. Use that value to retrieve the Amazon S3 object containing the bot locale configuration. You can then modify and import this configuration.
- HTTP: `PUT /bots/{botId}/botversions/{botVersion}/botlocales/{localeId}/startgeneration` (success 202)
- CLI: `aws lexv2-models start-bot-resource-generation`
- boto3: `start_bot_resource_generation` (client `lexv2-models`)
- IAM actions: `lex:StartBotResourceGeneration`
- Idempotent

Request (`StartBotResourceGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `generationInputPrompt` | string | body | yes | length 100..2000 | The prompt to generate intents and slot types for the bot locale. Your description should be both detailed and precise to help generate appropriate and sufficient intents for your bot. Include a list of actions to improve the intent creation process. |
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot for which to generate intents and slot types. |
| `botVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot for which to generate intents and slot types. |
| `localeId` | string | uri | yes |  | The locale of the bot for which to generate intents and slot types. |

Response (`StartBotResourceGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `generationInputPrompt` | string | body | length 100..2000 | The prompt that was used generate intents and slot types for the bot locale. |
| `generationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the generation request. |
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot for which the generation request was made. |
| `botVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]+)$` | The version of the bot for which the generation request was made. |
| `localeId` | string | body |  | The locale of the bot for which the generation request was made. |
| `generationStatus` | [GenerationStatus](shapes-2.md#generationstatus) | body |  | The status of the generation request. |
| `creationDateTime` | timestamp | body |  | The date and time at which the generation request was made. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartImport`

- Starts importing a bot, bot locale, or custom vocabulary from a zip archive that you uploaded to an S3 bucket.
- HTTP: `PUT /imports` (success 202)
- CLI: `aws lexv2-models start-import`
- boto3: `start_import` (client `lexv2-models`)
- IAM actions: `lex:CreateBot`, `lex:CreateBotLocale`, `lex:CreateCustomVocabulary`, `lex:CreateIntent`, `lex:CreateSlot`, `lex:CreateSlotType`, `lex:CreateTestSet`, `lex:DeleteBotLocale`, `lex:DeleteCustomVocabulary`, `lex:DeleteIntent`, `lex:DeleteSlot`, `lex:DeleteSlotType`, `lex:StartImport`, `lex:TagResource`, `lex:UpdateBot`, `lex:UpdateBotLocale`, `lex:UpdateCustomVocabulary`, `lex:UpdateIntent`, `lex:UpdateSlot`, `lex:UpdateSlotType`, `lex:UpdateTestSet`, `iam:PassRole`

Request (`StartImportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `importId` | string | body | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier for the import. It is included in the response from the [CreateUploadUrl](https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateUploadUrl.html) operation. |
| `resourceSpecification` | [ImportResourceSpecification](shapes-3.md#importresourcespecification) | body | yes |  | Parameters for creating the bot, bot locale or custom vocabulary. |
| `mergeStrategy` | [MergeStrategy](shapes-2.md#mergestrategy) | body | yes |  | The strategy to use when there is a name conflict between the imported resource and an existing resource. When the merge strategy is `FailOnConflict` existing resources are not overwritten and the import fails. |
| `filePassword` | string | body | no | length 1..1024; sensitive | The password used to encrypt the zip archive that contains the resource definition. You should always encrypt the zip archive to protect it during transit between your site and Amazon Lex. |

Response (`StartImportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `importId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | A unique identifier for the import. |
| `resourceSpecification` | [ImportResourceSpecification](shapes-3.md#importresourcespecification) | body |  | The parameters used when importing the resource. |
| `mergeStrategy` | [MergeStrategy](shapes-2.md#mergestrategy) | body |  | The strategy used when there was a name conflict between the imported resource and an existing resource. When the merge strategy is `FailOnConflict` existing resources are not overwritten and the import fails. |
| `importStatus` | [ImportStatus](shapes-2.md#importstatus) | body |  | The current status of the import. When the status is `Complete` the bot, bot alias, or custom vocabulary is ready to use. |
| `creationDateTime` | timestamp | body |  | The date and time that the import request was created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartTestExecution`

- The action to start test set execution.
- HTTP: `POST /testsets/{testSetId}/testexecutions` (success 202)
- CLI: `aws lexv2-models start-test-execution`
- boto3: `start_test_execution` (client `lexv2-models`)
- IAM actions: `lex:StartTestExecution`

Request (`StartTestExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testSetId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The test set Id for the test set execution. |
| `target` | [TestExecutionTarget](shapes-3.md#testexecutiontarget) | body | yes |  | The target bot for the test set execution. |
| `apiMode` | [TestExecutionApiMode](shapes-3.md#testexecutionapimode) | body | yes |  | Indicates whether we use streaming or non-streaming APIs for the test set execution. For streaming, StartConversation Runtime API is used. Whereas, for non-streaming, RecognizeUtterance and RecognizeText Amazon Lex Runtime API are used. |
| `testExecutionModality` | [TestExecutionModality](shapes-3.md#testexecutionmodality) | body | no |  | Indicates whether audio or text is used. |

Response (`StartTestExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testExecutionId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test set execution. |
| `creationDateTime` | timestamp | body |  | The creation date and time for the test set execution. |
| `testSetId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The test set Id for the test set execution. |
| `target` | [TestExecutionTarget](shapes-3.md#testexecutiontarget) | body |  | The target bot for the test set execution. |
| `apiMode` | [TestExecutionApiMode](shapes-3.md#testexecutionapimode) | body |  | Indicates whether we use streaming or non-streaming APIs for the test set execution. For streaming, StartConversation Amazon Lex Runtime API is used. Whereas for non-streaming, RecognizeUtterance and RecognizeText Amazon Lex Runtime API are used. |
| `testExecutionModality` | [TestExecutionModality](shapes-3.md#testexecutionmodality) | body |  | Indicates whether audio or text is used. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartTestSetGeneration`

- The action to start the generation of test set.
- HTTP: `PUT /testsetgenerations` (success 202)
- CLI: `aws lexv2-models start-test-set-generation`
- boto3: `start_test_set_generation` (client `lexv2-models`)
- IAM actions: `lex:StartTestSetGeneration`, `lex:TagResource`, `iam:PassRole`
- Idempotent

Request (`StartTestSetGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testSetName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The test set name for the test set generation request. |
| `description` | string | body | no | length 0..2000 | The test set description for the test set generation request. |
| `storageLocation` | [TestSetStorageLocation](shapes-3.md#testsetstoragelocation) | body | yes |  | The Amazon S3 storage location for the test set generation. |
| `generationDataSource` | [TestSetGenerationDataSource](shapes-3.md#testsetgenerationdatasource) | body | yes |  | The data source for the test set generation. |
| `roleArn` | string | body | yes | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The roleARN used for any operation in the test set to access resources in the Amazon Web Services account. |
| `testSetTags` | map<string, string> | body | no | length 0..200 | A list of tags to add to the test set. You can only add tags when you import/generate a new test set. You can't use the `UpdateTestSet` operation to update tags. To update tags, use the `TagResource` operation. |

Response (`StartTestSetGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testSetGenerationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the test set generation to describe. |
| `creationDateTime` | timestamp | body |  | The creation date and time for the test set generation. |
| `testSetGenerationStatus` | [TestSetGenerationStatus](shapes-3.md#testsetgenerationstatus) | body |  | The status for the test set generation. |
| `testSetName` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The test set name used for the test set generation. |
| `description` | string | body | length 0..2000 | The description used for the test set generation. |
| `storageLocation` | [TestSetStorageLocation](shapes-3.md#testsetstoragelocation) | body |  | The Amazon S3 storage location for the test set generation. |
| `generationDataSource` | [TestSetGenerationDataSource](shapes-3.md#testsetgenerationdatasource) | body |  | The data source for the test set generation. |
| `roleArn` | string | body | length 32..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.*$` | The roleARN used for any operation in the test set to access resources in the Amazon Web Services account. |
| `testSetTags` | map<string, string> | body | length 0..200 | A list of tags that was used for the test set that is being generated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StopBotAnalyzer`

- Cancels an ongoing bot analysis execution. Once stopped, the analysis cannot be resumed and no recommendations will be generated.
- HTTP: `PUT /bots/{botId}/botanalyzer/{botAnalyzerRequestId}/stop` (success 200)
- CLI: `aws lexv2-models stop-bot-analyzer`
- boto3: `stop_bot_analyzer` (client `lexv2-models`)
- IAM actions: `lex:StopBotAnalyzer`

Request (`StopBotAnalyzerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot. |
| `botAnalyzerRequestId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the analysis request to stop. |

Response (`StopBotAnalyzerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the bot. |
| `botVersion` | string | body | length 5..5; pattern `^DRAFT$` | The version of the bot. |
| `localeId` | string | body |  | The locale identifier of the bot locale. |
| `botAnalyzerStatus` | [BotAnalyzerStatus](shapes-1.md#botanalyzerstatus) | body |  | The updated status of the analysis. The status will be `Stopping` and will eventually transition to `Stopped`.<br>Valid Values: `Processing \| Available \| Failed \| Stopping \| Stopped` |
| `botAnalyzerRequestId` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the analysis request. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-models-v2/service/2020-08-07/lex-models-v2-2020-08-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lexv2-models/2020-08-07/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

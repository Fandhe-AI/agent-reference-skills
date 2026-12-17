# Amazon Lex Model Building V2 API (lex-models-v2)

| Name | Description | Path |
|---|---|---|
| `BatchCreateCustomVocabularyItem` | Create a batch of custom vocabulary items for a given bot locale's custom vocabulary. | [operations-1.md](operations-1.md#batchcreatecustomvocabularyitem) |
| `BatchDeleteCustomVocabularyItem` | Delete a batch of custom vocabulary items for a given bot locale's custom vocabulary. | [operations-1.md](operations-1.md#batchdeletecustomvocabularyitem) |
| `BatchUpdateCustomVocabularyItem` | Update a batch of custom vocabulary items for a given bot locale's custom vocabulary. | [operations-1.md](operations-1.md#batchupdatecustomvocabularyitem) |
| `BuildBotLocale` | Builds a bot, its intents, and its slot types into a specific locale. | [operations-1.md](operations-1.md#buildbotlocale) |
| `CreateBot` | Creates an Amazon Lex conversational bot. | [operations-1.md](operations-1.md#createbot) |
| `CreateBotAlias` | Creates an alias for the specified version of a bot. | [operations-1.md](operations-1.md#createbotalias) |
| `CreateBotLocale` | Creates a locale in the bot. | [operations-1.md](operations-1.md#createbotlocale) |
| `CreateBotReplica` | Action to create a replication of the source bot in the secondary region. | [operations-1.md](operations-1.md#createbotreplica) |
| `CreateBotVersion` | Creates an immutable version of the bot. | [operations-1.md](operations-1.md#createbotversion) |
| `CreateExport` | Creates a zip archive containing the contents of a bot or a bot locale. | [operations-1.md](operations-1.md#createexport) |
| `CreateIntent` | Creates an intent. | [operations-1.md](operations-1.md#createintent) |
| `CreateResourcePolicy` | Creates a new resource policy with the specified policy statements. | [operations-1.md](operations-1.md#createresourcepolicy) |
| `CreateResourcePolicyStatement` | Adds a new resource policy statement to a bot or bot alias. | [operations-1.md](operations-1.md#createresourcepolicystatement) |
| `CreateSlot` | Creates a slot in an intent. | [operations-1.md](operations-1.md#createslot) |
| `CreateSlotType` | To create a custom slot type, specify a name for the slot type and a set of enumeration values, the values that a slot ... | [operations-1.md](operations-1.md#createslottype) |
| `CreateTestSetDiscrepancyReport` | Create a report that describes the differences between the bot and the test set. | [operations-1.md](operations-1.md#createtestsetdiscrepancyreport) |
| `CreateUploadUrl` | Gets a pre-signed S3 write URL that you use to upload the zip archive when importing a bot or a bot locale. | [operations-1.md](operations-1.md#createuploadurl) |
| `DeleteBot` | Deletes all versions of a bot, including the `Draft` version. | [operations-1.md](operations-1.md#deletebot) |
| `DeleteBotAlias` | Deletes the specified bot alias. | [operations-1.md](operations-1.md#deletebotalias) |
| `DeleteBotAnalyzerRecommendation` | Permanently deletes the recommendations and analysis results for a specific bot analysis request. | [operations-1.md](operations-1.md#deletebotanalyzerrecommendation) |
| `DeleteBotLocale` | Removes a locale from a bot. | [operations-1.md](operations-1.md#deletebotlocale) |
| `DeleteBotReplica` | The action to delete the replicated bot in the secondary region. | [operations-1.md](operations-1.md#deletebotreplica) |
| `DeleteBotVersion` | Deletes a specific version of a bot. | [operations-1.md](operations-1.md#deletebotversion) |
| `DeleteCustomVocabulary` | Removes a custom vocabulary from the specified locale in the specified bot. | [operations-1.md](operations-1.md#deletecustomvocabulary) |
| `DeleteExport` | Removes a previous export and the associated files stored in an S3 bucket. | [operations-1.md](operations-1.md#deleteexport) |
| `DeleteImport` | Removes a previous import and the associated file stored in an S3 bucket. | [operations-1.md](operations-1.md#deleteimport) |
| `DeleteIntent` | Removes the specified intent. | [operations-1.md](operations-1.md#deleteintent) |
| `DeleteResourcePolicy` | Removes an existing policy from a bot or bot alias. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteResourcePolicyStatement` | Deletes a policy statement from a resource policy. | [operations-1.md](operations-1.md#deleteresourcepolicystatement) |
| `DeleteSlot` | Deletes the specified slot from an intent. | [operations-1.md](operations-1.md#deleteslot) |
| `DeleteSlotType` | Deletes a slot type from a bot locale. | [operations-1.md](operations-1.md#deleteslottype) |
| `DeleteTestSet` | The action to delete the selected test set. | [operations-1.md](operations-1.md#deletetestset) |
| `DeleteUtterances` | Deletes stored utterances. | [operations-1.md](operations-1.md#deleteutterances) |
| `DescribeBot` | Provides metadata information about a bot. | [operations-1.md](operations-1.md#describebot) |
| `DescribeBotAlias` | Get information about a specific bot alias. | [operations-1.md](operations-1.md#describebotalias) |
| `DescribeBotAnalyzerRecommendation` | Retrieves the analysis results and recommendations for bot optimization. | [operations-1.md](operations-1.md#describebotanalyzerrecommendation) |
| `DescribeBotLocale` | Describes the settings that a bot has for a specific locale. | [operations-1.md](operations-1.md#describebotlocale) |
| `DescribeBotRecommendation` | Provides metadata information about a bot recommendation. | [operations-1.md](operations-1.md#describebotrecommendation) |
| `DescribeBotReplica` | Monitors the bot replication status through the UI console. | [operations-1.md](operations-1.md#describebotreplica) |
| `DescribeBotResourceGeneration` | Returns information about a request to generate a bot through natural language description, made through the ... | [operations-1.md](operations-1.md#describebotresourcegeneration) |
| `DescribeBotVersion` | Provides metadata about a version of a bot. | [operations-1.md](operations-1.md#describebotversion) |
| `DescribeCustomVocabularyMetadata` | Provides metadata information about a custom vocabulary. | [operations-1.md](operations-1.md#describecustomvocabularymetadata) |
| `DescribeExport` | Gets information about a specific export. | [operations-1.md](operations-1.md#describeexport) |
| `DescribeImport` | Gets information about a specific import. | [operations-1.md](operations-1.md#describeimport) |
| `DescribeIntent` | Returns metadata about an intent. | [operations-1.md](operations-1.md#describeintent) |
| `DescribeResourcePolicy` | Gets the resource policy and policy revision for a bot or bot alias. | [operations-1.md](operations-1.md#describeresourcepolicy) |
| `DescribeSlot` | Gets metadata information about a slot. | [operations-1.md](operations-1.md#describeslot) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `lex-models-v2`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `lex-models-v2`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `lex-models-v2`. | [shapes-3.md](shapes-3.md) |

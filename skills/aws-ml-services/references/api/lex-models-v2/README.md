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
| `DescribeSlotType` | Gets metadata information about a slot type. | [operations-2.md](operations-2.md#describeslottype) |
| `DescribeTestExecution` | Gets metadata information about the test execution. | [operations-2.md](operations-2.md#describetestexecution) |
| `DescribeTestSet` | Gets metadata information about the test set. | [operations-2.md](operations-2.md#describetestset) |
| `DescribeTestSetDiscrepancyReport` | Gets metadata information about the test set discrepancy report. | [operations-2.md](operations-2.md#describetestsetdiscrepancyreport) |
| `DescribeTestSetGeneration` | Gets metadata information about the test set generation. | [operations-2.md](operations-2.md#describetestsetgeneration) |
| `GenerateBotElement` | Generates sample utterances for an intent. | [operations-2.md](operations-2.md#generatebotelement) |
| `GetTestExecutionArtifactsUrl` | The pre-signed Amazon S3 URL to download the test execution result artifacts. | [operations-2.md](operations-2.md#gettestexecutionartifactsurl) |
| `ListAggregatedUtterances` | Provides a list of utterances that users have sent to the bot. | [operations-2.md](operations-2.md#listaggregatedutterances) |
| `ListBotAliasReplicas` | The action to list the replicated bots created from the source bot alias. | [operations-2.md](operations-2.md#listbotaliasreplicas) |
| `ListBotAliases` | Gets a list of aliases for the specified bot. | [operations-2.md](operations-2.md#listbotaliases) |
| `ListBotAnalyzerHistory` | Retrieves a list of historical bot analysis executions for a specific bot. | [operations-2.md](operations-2.md#listbotanalyzerhistory) |
| `ListBotLocales` | Gets a list of locales for the specified bot. | [operations-2.md](operations-2.md#listbotlocales) |
| `ListBotRecommendations` | Get a list of bot recommendations that meet the specified criteria. | [operations-2.md](operations-2.md#listbotrecommendations) |
| `ListBotReplicas` | The action to list the replicated bots. | [operations-2.md](operations-2.md#listbotreplicas) |
| `ListBotResourceGenerations` | Lists the generation requests made for a bot locale. | [operations-2.md](operations-2.md#listbotresourcegenerations) |
| `ListBotVersionReplicas` | Contains information about all the versions replication statuses applicable for Global Resiliency. | [operations-2.md](operations-2.md#listbotversionreplicas) |
| `ListBotVersions` | Gets information about all of the versions of a bot. | [operations-2.md](operations-2.md#listbotversions) |
| `ListBots` | Gets a list of available bots. | [operations-2.md](operations-2.md#listbots) |
| `ListBuiltInIntents` | Gets a list of built-in intents provided by Amazon Lex that you can use in your bot. | [operations-2.md](operations-2.md#listbuiltinintents) |
| `ListBuiltInSlotTypes` | Gets a list of built-in slot types that meet the specified criteria. | [operations-2.md](operations-2.md#listbuiltinslottypes) |
| `ListCustomVocabularyItems` | Paginated list of custom vocabulary items for a given bot locale's custom vocabulary. | [operations-2.md](operations-2.md#listcustomvocabularyitems) |
| `ListExports` | Lists the exports for a bot, bot locale, or custom vocabulary. | [operations-2.md](operations-2.md#listexports) |
| `ListImports` | Lists the imports for a bot, bot locale, or custom vocabulary. | [operations-2.md](operations-2.md#listimports) |
| `ListIntentMetrics` | Retrieves summary metrics for the intents in your bot. | [operations-2.md](operations-2.md#listintentmetrics) |
| `ListIntentPaths` | Retrieves summary statistics for a path of intents that users take over sessions with your bot. | [operations-2.md](operations-2.md#listintentpaths) |
| `ListIntentStageMetrics` | Retrieves summary metrics for the stages within intents in your bot. | [operations-2.md](operations-2.md#listintentstagemetrics) |
| `ListIntents` | Get a list of intents that meet the specified criteria. | [operations-2.md](operations-2.md#listintents) |
| `ListRecommendedIntents` | Gets a list of recommended intents provided by the bot recommendation that you can use in your bot. | [operations-2.md](operations-2.md#listrecommendedintents) |
| `ListSessionAnalyticsData` | Retrieves a list of metadata for individual user sessions with your bot. | [operations-2.md](operations-2.md#listsessionanalyticsdata) |
| `ListSessionMetrics` | Retrieves summary metrics for the user sessions with your bot. | [operations-2.md](operations-2.md#listsessionmetrics) |
| `ListSlotTypes` | Gets a list of slot types that match the specified criteria. | [operations-2.md](operations-2.md#listslottypes) |
| `ListSlots` | Gets a list of slots that match the specified criteria. | [operations-2.md](operations-2.md#listslots) |
| `ListTagsForResource` | Gets a list of tags associated with a resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTestExecutionResultItems` | Gets a list of test execution result items. | [operations-2.md](operations-2.md#listtestexecutionresultitems) |
| `ListTestExecutions` | The list of test set executions. | [operations-2.md](operations-2.md#listtestexecutions) |
| `ListTestSetRecords` | The list of test set records. | [operations-2.md](operations-2.md#listtestsetrecords) |
| `ListTestSets` | The list of the test sets | [operations-2.md](operations-2.md#listtestsets) |
| `ListUtteranceAnalyticsData` | Retrieves a list of metadata for individual user utterances to your bot. | [operations-2.md](operations-2.md#listutteranceanalyticsdata) |
| `ListUtteranceMetrics` | Retrieves summary metrics for the utterances in your bot. | [operations-2.md](operations-2.md#listutterancemetrics) |
| `SearchAssociatedTranscripts` | Search for associated transcripts that meet the specified criteria. | [operations-2.md](operations-2.md#searchassociatedtranscripts) |
| `StartBotAnalyzer` | Initiates an asynchronous analysis of your bot configuration using AI-powered analysis to identify potential issues and ... | [operations-2.md](operations-2.md#startbotanalyzer) |
| `StartBotRecommendation` | Use this to provide your transcript data, and to start the bot recommendation process. | [operations-2.md](operations-2.md#startbotrecommendation) |
| `StartBotResourceGeneration` | Starts a request for the descriptive bot builder to generate a bot locale configuration based on the prompt you provide ... | [operations-2.md](operations-2.md#startbotresourcegeneration) |
| `StartImport` | Starts importing a bot, bot locale, or custom vocabulary from a zip archive that you uploaded to an S3 bucket. | [operations-2.md](operations-2.md#startimport) |
| `StartTestExecution` | The action to start test set execution. | [operations-2.md](operations-2.md#starttestexecution) |
| `StartTestSetGeneration` | The action to start the generation of test set. | [operations-2.md](operations-2.md#starttestsetgeneration) |
| `StopBotAnalyzer` | Cancels an ongoing bot analysis execution. | [operations-2.md](operations-2.md#stopbotanalyzer) |
| `StopBotRecommendation` | Stop an already running Bot Recommendation request. | [operations-3.md](operations-3.md#stopbotrecommendation) |
| `TagResource` | Adds the specified tags to the specified resource. | [operations-3.md](operations-3.md#tagresource) |
| `UntagResource` | Removes tags from a bot, bot alias, or bot channel. | [operations-3.md](operations-3.md#untagresource) |
| `UpdateBot` | Updates the configuration of an existing bot. | [operations-3.md](operations-3.md#updatebot) |
| `UpdateBotAlias` | Updates the configuration of an existing bot alias. | [operations-3.md](operations-3.md#updatebotalias) |
| `UpdateBotLocale` | Updates the settings that a bot has for a specific locale. | [operations-3.md](operations-3.md#updatebotlocale) |
| `UpdateBotRecommendation` | Updates an existing bot recommendation request. | [operations-3.md](operations-3.md#updatebotrecommendation) |
| `UpdateExport` | Updates the password used to protect an export zip archive. | [operations-3.md](operations-3.md#updateexport) |
| `UpdateIntent` | Updates the settings for an intent. | [operations-3.md](operations-3.md#updateintent) |
| `UpdateResourcePolicy` | Replaces the existing resource policy for a bot or bot alias with a new one. | [operations-3.md](operations-3.md#updateresourcepolicy) |
| `UpdateSlot` | Updates the settings for a slot. | [operations-3.md](operations-3.md#updateslot) |
| `UpdateSlotType` | Updates the configuration of an existing slot type. | [operations-3.md](operations-3.md#updateslottype) |
| `UpdateTestSet` | The action to update the test set. | [operations-3.md](operations-3.md#updatetestset) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `lex-models-v2`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `lex-models-v2`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `lex-models-v2`. | [shapes-3.md](shapes-3.md) |

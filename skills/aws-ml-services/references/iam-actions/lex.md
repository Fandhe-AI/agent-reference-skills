---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html
---

# Amazon Lex / Amazon Lex V2 IAM actions, resources and condition keys (`lex`)

## Signature / Usage

Use `lex:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `lex` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/lexv2/latest/dg/security_iam_id-based-policy-examples.html (lines 177-193 of its Markdown twin https://docs.aws.amazon.com/lexv2/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Action": [
                "lex:StartConversation",
                "lex:RecognizeText",
                "lex:RecognizeUtterance",
                "lex:GetSession",
                "lex:PutSession",
                "lex:DeleteSession"
            ],
            "Effect": "Allow",
            "Resource": "arn:aws:lex:us-east-1:123412341234:bot-alias/*"
        }
    ]
}
```

## Options / Props

### Actions

#### Amazon Lex (`list_lex`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `lex:CreateBotVersion` | Creates a new version based on the $LATEST version of the specified bot | Write | bot, bot version\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateIntentVersion` | Creates a new version based on the $LATEST version of the specified intent | Write | intent version\* | not listed |
| `lex:CreateSlotTypeVersion` | Creates a new version based on the $LATEST version of the specified slot type | Write | slottype version\* | not listed |
| `lex:DeleteBot` | Deletes all versions of a bot | Write | bot, bot alias, bot version\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteBotAlias` | Deletes an alias for a specific bot | Write | bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteBotChannelAssociation` | Deletes the association between a Amazon Lex bot alias and a messaging platform | Write | channel\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteBotVersion` | Deletes a specific version of a bot | Write | bot, bot version\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteIntent` | Deletes all versions of an intent | Write | bot, intent version\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteIntentVersion` | Deletes a specific version of an intent | Write | intent version\* | not listed |
| `lex:DeleteSession` | Removes session information for a specified bot, alias, and user ID | Write | bot alias, bot version | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteSlotType` | Deletes all versions of a slot type | Write | bot, slottype version\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteSlotTypeVersion` | Deletes a specific version of a slot type | Write | slottype version\* | not listed |
| `lex:DeleteUtterances` | Deletes the information Amazon Lex maintains for utterances on a specific bot and userId | Write | bot, bot version\* | `aws:ResourceTag/${TagKey}` |
| `lex:GetBot` | Returns information for a specific bot. In addition to the bot name, the bot version or alias is required | Read | bot alias, bot version | `aws:ResourceTag/${TagKey}` |
| `lex:GetBotAlias` | Returns information about a Amazon Lex bot alias | Read | bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:GetBotAliases` | Returns a list of aliases for a given Amazon Lex bot | List | not listed | not listed |
| `lex:GetBotChannelAssociation` | Returns information about the association between a Amazon Lex bot and a messaging platform | Read | channel\* | `aws:ResourceTag/${TagKey}` |
| `lex:GetBotChannelAssociations` | Returns a list of all of the channels associated with a single bot | List | channel\* | `aws:ResourceTag/${TagKey}` |
| `lex:GetBotVersions` | Returns information for all versions of a specific bot | List | bot version\* | `aws:ResourceTag/${TagKey}` |
| `lex:GetBots` | Returns information for the $LATEST version of all bots, subject to filters provided by the client | List | not listed | not listed |
| `lex:GetBuiltinIntent` | Returns information about a built-in intent | Read | not listed | not listed |
| `lex:GetBuiltinIntents` | Gets a list of built-in intents that meet the specified criteria | Read | not listed | not listed |
| `lex:GetBuiltinSlotTypes` | Gets a list of built-in slot types that meet the specified criteria | Read | not listed | not listed |
| `lex:GetExport` | Exports Amazon Lex Resource in a requested format | Read | bot version\* | `aws:ResourceTag/${TagKey}` |
| `lex:GetImport` | Gets information about an import job started with StartImport | Read | not listed | not listed |
| `lex:GetIntent` | Returns information for a specific intent. In addition to the intent name, you must also specify the intent version | Read | intent version\* | not listed |
| `lex:GetIntentVersions` | Returns information for all versions of a specific intent | List | intent version\* | not listed |
| `lex:GetIntents` | Returns information for the $LATEST version of all intents, subject to filters provided by the client | List | not listed | not listed |
| `lex:GetMigration` | Grants permission to view an ongoing or completed migration | Read | not listed | not listed |
| `lex:GetMigrations` | Grants permission to view list of migrations from Amazon Lex v1 to Amazon Lex v2 | List | not listed | not listed |
| `lex:GetSession` | Returns session information for a specified bot, alias, and user ID | Read | bot alias, bot version | `aws:ResourceTag/${TagKey}` |
| `lex:GetSlotType` | Returns information about a specific version of a slot type. In addition to specifying the slot type name, you must also specify the slot type version | Read | slottype version\* | not listed |
| `lex:GetSlotTypeVersions` | Returns information for all versions of a specific slot type | List | slottype version\* | not listed |
| `lex:GetSlotTypes` | Returns information for the $LATEST version of all slot types, subject to filters provided by the client | List | not listed | not listed |
| `lex:GetUtterancesView` | Returns a view of aggregate utterance data for versions of a bot for a recent time period | List | bot version\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListTagsForResource` | Lists tags for a Lex resource | Read | bot, bot alias, channel | `aws:ResourceTag/${TagKey}` |
| `lex:PostContent` | Sends user input (text or speech) to Amazon Lex | Write | bot alias, bot version | `aws:ResourceTag/${TagKey}` |
| `lex:PostText` | Sends user input (text-only) to Amazon Lex | Write | bot alias, bot version | `aws:ResourceTag/${TagKey}` |
| `lex:PutBot` | Creates or updates the $LATEST version of a Amazon Lex conversational bot | Write | bot version\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lex:PutBotAlias` | Creates or updates an alias for the specific bot | Write | bot alias\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lex:PutIntent` | Creates or updates the $LATEST version of an intent | Write | intent version\* | not listed |
| `lex:PutSession` | Creates a new session or modifies an existing session with an Amazon Lex bot | Write | bot alias, bot version | `aws:ResourceTag/${TagKey}` |
| `lex:PutSlotType` | Creates or updates the $LATEST version of a slot type | Write | slottype version\* | not listed |
| `lex:StartImport` | Starts a job to import a resource to Amazon Lex | Write | bot, bot alias | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lex:StartMigration` | Grants permission to migrate a bot from Amazon Lex v1 to Amazon Lex v2 | Write | bot version\* | `aws:ResourceTag/${TagKey}` |
| `lex:TagResource` | Adds or overwrites tags to a Lex resource | Tagging, Write | bot, bot alias, channel | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lex:UntagResource` | Removes tags from a Lex resource | Tagging, Write | bot, bot alias, channel | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

#### Amazon Lex V2 (`list_lex-v2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `lex:BatchCreateCustomVocabularyItem` | Grants permission to create new items in an existing custom vocabulary | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:BatchDeleteCustomVocabularyItem` | Grants permission to delete existing items in an existing custom vocabulary | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:BatchUpdateCustomVocabularyItem` | Grants permission to update existing items in an existing custom vocabulary | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:BuildBotLocale` | Grants permission to build an existing bot locale in a bot | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateBot` | Grants permission to create a new bot and a test bot alias pointing to the DRAFT bot version | Write | bot\*, bot alias\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lex:CreateBotAlias` | Grants permission to create a new bot alias in a bot | Write | bot alias\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lex:CreateBotLocale` | Grants permission to create a new bot locale in an existing bot | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateBotReplica` | Grants permission to create bot replica for a bot | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateBotVersion` | Grants permission to create a new version of an existing bot | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateExport` | Grants permission to create an export for an existing resource | Write | bot, test set | `aws:ResourceTag/${TagKey}` |
| `lex:CreateIntent` | Grants permission to create a new intent in an existing bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateResourcePolicy` | Grants permission to create a new resource policy for a Lex resource | Write | bot, bot alias | `aws:ResourceTag/${TagKey}` |
| `lex:CreateResourcePolicyStatement` | Grants permission to create a new resource policy statement for a Lex resource | Write | bot, bot alias | `aws:ResourceTag/${TagKey}` |
| `lex:CreateSlot` | Grants permission to create a new slot in an intent | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateSlotType` | Grants permission to create a new slot type in an existing bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateTestSetDiscrepancyReport` | Grants permission to create a test set discrepancy report | Write | test set\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateUploadUrl` | Grants permission to create an upload url for import file | Write | not listed | not listed |
| `lex:DeleteBot` | Grants permission to delete an existing bot | Write | bot\*, bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteBotAlias` | Grants permission to delete an existing bot alias in a bot | Write | bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteBotAnalyzerRecommendation` | Grants permission to delete a bot analyzer recommendation | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteBotLocale` | Grants permission to delete an existing bot locale in a bot | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteBotReplica` | Grants permission to delete an existing bot replica | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteBotVersion` | Grants permission to delete an existing bot version | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteCustomVocabulary` | Grants permission to delete an existing custom vocabulary in a bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteExport` | Grants permission to delete an existing export | Write | bot, test set | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteImport` | Grants permission to delete an existing import | Write | bot, test set | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteIntent` | Grants permission to delete an existing intent in a bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteResourcePolicy` | Grants permission to delete an existing resource policy for a Lex resource | Write | bot, bot alias | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteResourcePolicyStatement` | Grants permission to delete an existing resource policy statement for a Lex resource | Write | bot, bot alias | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteSession` | Grants permission to delete session information for a bot alias and user ID | Write | bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteSlot` | Grants permission to delete an existing slot in an intent | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteSlotType` | Grants permission to delete an existing slot type in a bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteTestSet` | Grants permission to delete an existing test set | Write | test set\* | `aws:ResourceTag/${TagKey}` |
| `lex:DeleteUtterances` | Grants permission to delete utterance data for a bot | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeBot` | Grants permission to retrieve an existing bot | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeBotAlias` | Grants permission to retrieve an existing bot alias | Read | bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeBotAnalyzerRecommendation` | Grants permission to describe a bot analyzer recommendation | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeBotLocale` | Grants permission to retrieve an existing bot locale | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeBotRecommendation` | Grants permission to retrieve metadata information about a bot recommendation | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeBotReplica` | Grants permission to retrieve an existing bot replica | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeBotResourceGeneration` | Grants permission to retrieve metadata information for a bot resource generation | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeBotVersion` | Grants permission to retrieve an existing bot version | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeCustomVocabularyMetadata` | Grants permission to retrieve metadata of an existing custom vocabulary | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeExport` | Grants permission to retrieve an existing export | Read | bot, test set | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeImport` | Grants permission to retrieve an existing import | Read | bot, test set | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeIntent` | Grants permission to retrieve an existing intent | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeResourcePolicy` | Grants permission to retrieve an existing resource policy for a Lex resource | Read | bot, bot alias | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeSlot` | Grants permission to retrieve an existing slot | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeSlotType` | Grants permission to retrieve an existing slot type | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeTestExecution` | Grants permission to retrieve test execution metadata | Read | test set\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeTestSet` | Grants permission to retrieve an existing test set | Read | test set\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeTestSetDiscrepancyReport` | Grants permission to retrieve test set discrepancy report metadata | Read | test set\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeTestSetGeneration` | Grants permission to retrieve test set generation metadata | Read | test set | `aws:ResourceTag/${TagKey}` |
| `lex:GenerateBotElement` | Grants permission to generate supported fields or elements for a bot | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:GetSession` | Grants permission to retrieve session information for a bot alias and user ID | Read | bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:GetTestExecutionArtifactsUrl` | Grants permission to retrieve artifacts URL for a test execution | Read | test set\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListAggregatedUtterances` | Grants permission to list utterances and statistics for a bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListBotAliasReplicas` | Grants permission to list alias replicas in a bot replica | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListBotAliases` | Grants permission to list bot aliases in an bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListBotAnalyzerRecommendations` | Grants permission to list bot analyzer recommendations | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListBotLocales` | Grants permission to list bot locales in a bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListBotRecommendations` | Grants permission to get a list of bot recommendations that meet the specified criteria | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListBotReplicas` | Grants permission to list replicas of a bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListBotResourceGenerations` | Grants permission to list the resource generations for a bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListBotVersionReplicas` | Grants permission to list version replicas in a bot replica | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListBotVersions` | Grants permission to list existing bot versions | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListBots` | Grants permission to list existing bots | List | not listed | not listed |
| `lex:ListBuiltInIntents` | Grants permission to list built-in intents | List | not listed | not listed |
| `lex:ListBuiltInSlotTypes` | Grants permission to list built-in slot types | List | not listed | not listed |
| `lex:ListCustomVocabularyItems` | Grants permission to list items of an existing custom vocabulary | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListExports` | Grants permission to list existing exports | List | not listed | not listed |
| `lex:ListImports` | Grants permission to list existing imports | List | not listed | not listed |
| `lex:ListIntentMetrics` | Grants permission to list intent analytics metrics for a bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListIntentPaths` | Grants permission to list intent path analytics for a bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListIntentStageMetrics` | Grants permission to list intentStage analytics metrics for a bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListIntents` | Grants permission to list intents in a bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListRecommendedIntents` | Grants permission to get a list of recommended intents provided by the bot recommendation | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListSessionAnalyticsData` | Grants permission to list session analytics data for a bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListSessionMetrics` | Grants permission to list session analytics metrics for a bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListSlotTypes` | Grants permission to list slot types in a bot | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListSlots` | Grants permission to list slots in an intent | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListTagsForResource` | Grants permission to lists tags for a Lex resource | Read | bot, bot alias, test set | `aws:ResourceTag/${TagKey}` |
| `lex:ListTestExecutionResultItems` | Grants permission to retrieve test results data for a test execution | Read | test set\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListTestExecutions` | Grants permission to list test executions | List | not listed | not listed |
| `lex:ListTestSetRecords` | Grants permission to retrieve records inside an existing test set | Read | test set\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListTestSets` | Grants permission to list test sets | List | not listed | not listed |
| `lex:PutSession` | Grants permission to create a new session or modify an existing session for a bot alias and user ID | Write | bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:RecognizeText` | Grants permission to send user input (text-only) to an bot alias | Write | bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:RecognizeUtterance` | Grants permission to send user input (text or speech) to an bot alias | Write | bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:SearchAssociatedTranscripts` | Grants permission to search for associated transcripts that meet the specified criteria | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:StartBotAnalyzer` | Grants permission to start a bot analyzer for an existing bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:StartBotRecommendation` | Grants permission to start a bot recommendation for an existing bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:StartBotResourceGeneration` | Grants permission to start a resource generation for an existing bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:StartConversation` | Grants permission to stream user input (speech/text/DTMF) to a bot alias | Write | bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:StartImport` | Grants permission to start a new import with the uploaded import file | Write | bot, bot alias, test set | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lex:StartTestExecution` | Grants permission to start a test execution using a test set | Write | test set\* | `aws:ResourceTag/${TagKey}` |
| `lex:StartTestSetGeneration` | Grants permission to generate a test set | Write | test set | `aws:ResourceTag/${TagKey}` |
| `lex:StopBotAnalyzer` | Grants permission to stop a bot analyzer for an existing bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:StopBotRecommendation` | Grants permission to stop a bot recommendation for an existing bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:TagResource` | Grants permission to add or overwrite tags of a Lex resource | Tagging, Write | bot, bot alias, test set | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lex:UntagResource` | Grants permission to remove tags from a Lex resource | Tagging, Write | bot, bot alias, test set | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lex:UpdateBot` | Grants permission to update an existing bot | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:UpdateBotAlias` | Grants permission to update an existing bot alias | Write | bot alias\* | `aws:ResourceTag/${TagKey}` |
| `lex:UpdateBotLocale` | Grants permission to update an existing bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:UpdateBotRecommendation` | Grants permission to update an existing bot recommendation request | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:UpdateExport` | Grants permission to update an existing export | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:UpdateIntent` | Grants permission to update an existing intent | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:UpdateResourcePolicy` | Grants permission to update an existing resource policy for a Lex resource | Write | bot, bot alias | `aws:ResourceTag/${TagKey}` |
| `lex:UpdateSlot` | Grants permission to update an existing slot | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:UpdateSlotType` | Grants permission to update an existing slot type | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:UpdateTestSet` | Grants permission to update an existing test set | Write | test set\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateBotChannel` | Grants permission to create a bot channel in an existing bot | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateCustomVocabulary` | Grants permission to create a new custom vocabulary in an existing bot locale | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:CreateTestSet` | Grants permission to import a new test-set | Write | not listed | not listed |
| `lex:DeleteBotChannel` | Grants permission to delete an existing bot channel | Write | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeBotChannel` | Grants permission to retrieve an existing bot channel | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:DescribeCustomVocabulary` | Grants permission to retrieve an existing custom vocabulary | Read | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:ListBotChannels` | Grants permission to list bot channels | List | bot\* | `aws:ResourceTag/${TagKey}` |
| `lex:UpdateCustomVocabulary` | Grants permission to update an existing custom vocabulary | Write | bot\* | `aws:ResourceTag/${TagKey}` |

### Resource types

#### Amazon Lex (`list_lex`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `bot` | `arn:${Partition}:lex:${Region}:${Account}:bot/${BotId}, arn:${Partition}:lex:${Region}:${Account}:bot:${BotName}` | `aws:ResourceTag/${TagKey}` |
| `bot alias` | `arn:${Partition}:lex:${Region}:${Account}:bot-alias/${BotId}/${BotAliasId}, arn:${Partition}:lex:${Region}:${Account}:bot:${BotName}:${BotAlias}` | `aws:ResourceTag/${TagKey}` |
| `bot version` | `arn:${Partition}:lex:${Region}:${Account}:bot:${BotName}:${BotVersion}` | `aws:ResourceTag/${TagKey}` |
| `channel` | `arn:${Partition}:lex:${Region}:${Account}:bot-channel:${BotName}:${BotAlias}:${ChannelName}` | `aws:ResourceTag/${TagKey}` |
| `intent version` | `arn:${Partition}:lex:${Region}:${Account}:intent:${IntentName}:${IntentVersion}` | not listed |
| `slottype version` | `arn:${Partition}:lex:${Region}:${Account}:slottype:${SlotName}:${SlotVersion}` | not listed |

#### Amazon Lex V2 (`list_lex-v2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `bot` | `arn:${Partition}:lex:${Region}:${Account}:bot/${BotId}, arn:${Partition}:lex:${Region}:${Account}:bot:${BotName}` | `aws:ResourceTag/${TagKey}` |
| `bot alias` | `arn:${Partition}:lex:${Region}:${Account}:bot-alias/${BotId}/${BotAliasId}, arn:${Partition}:lex:${Region}:${Account}:bot:${BotName}:${BotAlias}` | `aws:ResourceTag/${TagKey}` |
| `test set` | `arn:${Partition}:lex:${Region}:${Account}:test-set/${TestSetId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

#### Amazon Lex (`list_lex`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access based on the tags in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags attached to a Lex resource | String |
| `aws:TagKeys` | Filters access based on the set of tag keys in the request | ArrayOfString |
| `lex:associatedIntents` | Enables you to control access based on the intents included in the request | ArrayOfString |
| `lex:associatedSlotTypes` | Enables you to control access based on the slot types included in the request | ArrayOfString |
| `lex:channelType` | Enables you to control access based on the channel type included in the request | String |

#### Amazon Lex V2 (`list_lex-v2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags attached to a Lex resource | String |
| `aws:TagKeys` | Filters access by the set of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

#### Amazon Lex (`list_lex`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateBotVersion` | `lex-models` | `lex:CreateBotVersion` |
| `CreateSlotTypeVersion` | `lex-models` | `lex:CreateSlotTypeVersion` |
| `DeleteBot` | `lex-models` | `lex:DeleteBot`, `lex:DeleteBotAlias`, `lex:DeleteBotVersion`, `lex:DeleteIntent`, `lex:DeleteSlotType` |
| `DeleteBotAlias` | `lex-models` | `lex:DeleteBotAlias` |
| `DeleteBotChannelAssociation` | `lex-models` | `lex:DeleteBotChannelAssociation` |
| `DeleteBotVersion` | `lex-models` | `lex:DeleteBotVersion` |
| `DeleteIntent` | `lex-models` | `lex:DeleteIntent` |
| `DeleteIntentVersion` | `lex-models` | `lex:DeleteIntentVersion` |
| `DeleteSlotType` | `lex-models` | `lex:DeleteSlotType` |
| `DeleteSlotTypeVersion` | `lex-models` | `lex:DeleteSlotTypeVersion` |
| `DeleteUtterances` | `lex-models` | `lex:DeleteUtterances` |
| `GetBot` | `lex-models` | `lex:GetBot` |
| `GetBotAlias` | `lex-models` | `lex:GetBotAlias` |
| `GetBotAliases` | `lex-models` | `lex:GetBotAliases` |
| `GetBotChannelAssociation` | `lex-models` | `lex:GetBotChannelAssociation` |
| `GetBotChannelAssociations` | `lex-models` | `lex:GetBotChannelAssociations` |
| `GetBotVersions` | `lex-models` | `lex:GetBotVersions` |
| `GetBots` | `lex-models` | `lex:GetBots` |
| `GetBuiltinIntent` | `lex-models` | `lex:GetBuiltinIntent` |
| `GetBuiltinIntents` | `lex-models` | `lex:GetBuiltinIntents` |
| `GetBuiltinSlotTypes` | `lex-models` | `lex:GetBuiltinSlotTypes` |
| `GetExport` | `lex-models` | `lex:GetExport` |
| `GetImport` | `lex-models` | `lex:GetImport` |
| `GetIntent` | `lex-models` | `lex:GetIntent` |
| `GetIntentVersions` | `lex-models` | `lex:GetIntentVersions` |
| `GetIntents` | `lex-models` | `lex:GetIntents` |
| `GetMigration` | `lex-models` | `lex:GetMigration` |
| `GetMigrations` | `lex-models` | `lex:GetMigrations` |
| `GetSlotType` | `lex-models` | `lex:GetSlotType` |
| `GetSlotTypeVersions` | `lex-models` | `lex:GetSlotTypeVersions` |
| `GetSlotTypes` | `lex-models` | `lex:GetSlotTypes` |
| `GetUtterancesView` | `lex-models` | `lex:GetUtterancesView` |
| `ListTagsForResource` | `lex-models` | `lex:ListTagsForResource` |
| `PutBot` | `lex-models` | `lex:PutBot` |
| `PutBotAlias` | `lex-models` | `lex:PutBotAlias`, `lex:TagResource` |
| `PutIntent` | `lex-models` | `lex:PutIntent` |
| `PutSlotType` | `lex-models` | `lex:PutSlotType` |
| `StartImport` | `lex-models` | `lex:DeleteIntent`, `lex:DeleteSlotType`, `lex:StartImport`, `lex:TagResource`, `iam:PassRole` |
| `TagResource` | `lex-models` | `lex:TagResource` |
| `UntagResource` | `lex-models` | `lex:UntagResource` |
| `DeleteSession` | `lex-runtime` | `lex:DeleteSession` |
| `GetSession` | `lex-runtime` | `lex:GetSession` |
| `PostContent` | `lex-runtime` | `lex:PostContent` |
| `PostText` | `lex-runtime` | `lex:PostText` |
| `PutSession` | `lex-runtime` | `lex:PutSession` |

#### Amazon Lex V2 (`list_lex-v2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchCreateCustomVocabularyItem` | `lexv2-models` | `lex:BatchCreateCustomVocabularyItem` |
| `BatchDeleteCustomVocabularyItem` | `lexv2-models` | `lex:BatchDeleteCustomVocabularyItem` |
| `BatchUpdateCustomVocabularyItem` | `lexv2-models` | `lex:BatchUpdateCustomVocabularyItem` |
| `BuildBotLocale` | `lexv2-models` | `lex:BuildBotLocale` |
| `CreateBot` | `lexv2-models` | `lex:CreateBot`, `lex:DescribeBotAlias`, `lex:DescribeBotVersion`, `lex:TagResource`, `iam:PassRole` |
| `CreateBotAlias` | `lexv2-models` | `lex:CreateBotAlias`, `lex:TagResource` |
| `CreateBotLocale` | `lexv2-models` | `lex:CreateBotLocale` |
| `CreateBotReplica` | `lexv2-models` | `lex:CreateBotReplica` |
| `CreateBotVersion` | `lexv2-models` | `lex:CreateBotVersion` |
| `CreateExport` | `lexv2-models` | `lex:CreateExport` |
| `CreateIntent` | `lexv2-models` | `lex:CreateIntent` |
| `CreateResourcePolicy` | `lexv2-models` | `lex:CreateResourcePolicy` |
| `CreateResourcePolicyStatement` | `lexv2-models` | `lex:CreateResourcePolicy`, `lex:UpdateResourcePolicy`, `lex:CreateResourcePolicyStatement` |
| `CreateSlot` | `lexv2-models` | `lex:CreateSlot` |
| `CreateSlotType` | `lexv2-models` | `lex:CreateSlotType` |
| `CreateTestSetDiscrepancyReport` | `lexv2-models` | `lex:CreateTestSetDiscrepancyReport` |
| `CreateUploadUrl` | `lexv2-models` | `lex:CreateUploadUrl` |
| `DeleteBot` | `lexv2-models` | `lex:DeleteBot`, `lex:DeleteBotAlias`, `lex:DeleteBotChannel`, `lex:DeleteBotLocale`, `lex:DeleteBotVersion`, `lex:DeleteCustomVocabulary`, `lex:DeleteIntent`, `lex:DeleteResourcePolicy`, `lex:DeleteSlot`, `lex:DeleteSlotType` |
| `DeleteBotAlias` | `lexv2-models` | `lex:DeleteBotAlias`, `lex:DeleteResourcePolicy` |
| `DeleteBotAnalyzerRecommendation` | `lexv2-models` | `lex:DeleteBotAnalyzerRecommendation` |
| `DeleteBotLocale` | `lexv2-models` | `lex:DeleteBotLocale`, `lex:DeleteCustomVocabulary`, `lex:DeleteIntent`, `lex:DeleteSlot`, `lex:DeleteSlotType` |
| `DeleteBotReplica` | `lexv2-models` | `lex:DeleteBotReplica` |
| `DeleteBotVersion` | `lexv2-models` | `lex:DeleteBotVersion` |
| `DeleteCustomVocabulary` | `lexv2-models` | `lex:DeleteCustomVocabulary` |
| `DeleteExport` | `lexv2-models` | `lex:DeleteExport` |
| `DeleteImport` | `lexv2-models` | `lex:DeleteImport` |
| `DeleteIntent` | `lexv2-models` | `lex:DeleteIntent` |
| `DeleteResourcePolicy` | `lexv2-models` | `lex:DeleteResourcePolicy` |
| `DeleteResourcePolicyStatement` | `lexv2-models` | `lex:DeleteResourcePolicy`, `lex:UpdateResourcePolicy`, `lex:DeleteResourcePolicyStatement` |
| `DeleteSlot` | `lexv2-models` | `lex:DeleteSlot` |
| `DeleteSlotType` | `lexv2-models` | `lex:DeleteSlotType` |
| `DeleteTestSet` | `lexv2-models` | `lex:DeleteTestSet` |
| `DeleteUtterances` | `lexv2-models` | `lex:DeleteUtterances` |
| `DescribeBot` | `lexv2-models` | `lex:DescribeBot`, `lex:DescribeBotAlias`, `lex:DescribeBotVersion` |
| `DescribeBotAlias` | `lexv2-models` | `lex:DescribeBotAlias` |
| `DescribeBotAnalyzerRecommendation` | `lexv2-models` | `lex:DescribeBotAnalyzerRecommendation` |
| `DescribeBotLocale` | `lexv2-models` | `lex:DescribeBotLocale` |
| `DescribeBotRecommendation` | `lexv2-models` | `lex:DescribeBotRecommendation` |
| `DescribeBotReplica` | `lexv2-models` | `lex:DescribeBotAlias`, `lex:DescribeBotReplica`, `lex:DescribeBotVersion` |
| `DescribeBotResourceGeneration` | `lexv2-models` | `lex:DescribeBotResourceGeneration` |
| `DescribeBotVersion` | `lexv2-models` | `lex:DescribeBotAlias`, `lex:DescribeBotVersion` |
| `DescribeCustomVocabularyMetadata` | `lexv2-models` | `lex:DescribeCustomVocabularyMetadata` |
| `DescribeExport` | `lexv2-models` | `lex:DescribeBot`, `lex:DescribeBotLocale`, `lex:DescribeCustomVocabulary`, `lex:DescribeExport`, `lex:DescribeIntent`, `lex:DescribeSlot`, `lex:DescribeSlotType`, `lex:DescribeTestSet`, `lex:ListBotLocales`, `lex:ListIntents`, `lex:ListSlots`, `lex:ListSlotTypes` |
| `DescribeImport` | `lexv2-models` | `lex:DescribeImport` |
| `DescribeIntent` | `lexv2-models` | `lex:DescribeIntent` |
| `DescribeResourcePolicy` | `lexv2-models` | `lex:DescribeResourcePolicy` |
| `DescribeSlot` | `lexv2-models` | `lex:DescribeSlot` |
| `DescribeSlotType` | `lexv2-models` | `lex:DescribeSlotType` |
| `DescribeTestExecution` | `lexv2-models` | `lex:DescribeTestExecution` |
| `DescribeTestSet` | `lexv2-models` | `lex:DescribeTestSet` |
| `DescribeTestSetDiscrepancyReport` | `lexv2-models` | `lex:DescribeTestSetDiscrepancyReport` |
| `DescribeTestSetGeneration` | `lexv2-models` | `lex:DescribeTestSetGeneration` |
| `GenerateBotElement` | `lexv2-models` | `lex:GenerateBotElement` |
| `GetTestExecutionArtifactsUrl` | `lexv2-models` | `lex:GetTestExecutionArtifactsUrl` |
| `ListAggregatedUtterances` | `lexv2-models` | `lex:ListAggregatedUtterances` |
| `ListBotAliasReplicas` | `lexv2-models` | `lex:ListBotAliasReplicas` |
| `ListBotAliases` | `lexv2-models` | `lex:ListBotAliases` |
| `ListBotLocales` | `lexv2-models` | `lex:ListBotLocales` |
| `ListBotRecommendations` | `lexv2-models` | `lex:ListBotRecommendations` |
| `ListBotReplicas` | `lexv2-models` | `lex:ListBotReplicas` |
| `ListBotResourceGenerations` | `lexv2-models` | `lex:ListBotResourceGenerations` |
| `ListBotVersionReplicas` | `lexv2-models` | `lex:ListBotVersionReplicas` |
| `ListBotVersions` | `lexv2-models` | `lex:ListBotVersions` |
| `ListBots` | `lexv2-models` | `lex:ListBots` |
| `ListBuiltInIntents` | `lexv2-models` | `lex:ListBuiltInIntents` |
| `ListBuiltInSlotTypes` | `lexv2-models` | `lex:ListBuiltInSlotTypes` |
| `ListCustomVocabularyItems` | `lexv2-models` | `lex:ListCustomVocabularyItems` |
| `ListExports` | `lexv2-models` | `lex:ListExports` |
| `ListImports` | `lexv2-models` | `lex:ListImports` |
| `ListIntentMetrics` | `lexv2-models` | `lex:ListIntentMetrics` |
| `ListIntentPaths` | `lexv2-models` | `lex:ListIntentPaths` |
| `ListIntentStageMetrics` | `lexv2-models` | `lex:ListIntentStageMetrics` |
| `ListIntents` | `lexv2-models` | `lex:ListIntents` |
| `ListRecommendedIntents` | `lexv2-models` | `lex:ListRecommendedIntents` |
| `ListSessionAnalyticsData` | `lexv2-models` | `lex:ListSessionAnalyticsData` |
| `ListSessionMetrics` | `lexv2-models` | `lex:ListSessionMetrics` |
| `ListSlotTypes` | `lexv2-models` | `lex:ListSlotTypes` |
| `ListSlots` | `lexv2-models` | `lex:ListSlots` |
| `ListTagsForResource` | `lexv2-models` | `lex:ListTagsForResource` |
| `ListTestExecutionResultItems` | `lexv2-models` | `lex:ListTestExecutionResultItems`, `lex:ListTestSetRecords` |
| `ListTestExecutions` | `lexv2-models` | `lex:ListTestExecutions` |
| `ListTestSetRecords` | `lexv2-models` | `lex:ListTestSetRecords` |
| `ListTestSets` | `lexv2-models` | `lex:ListTestSets` |
| `ListUtteranceAnalyticsData` | `lexv2-models` | `lex:ListAggregatedUtterances` |
| `ListUtteranceMetrics` | `lexv2-models` | `lex:ListAggregatedUtterances` |
| `SearchAssociatedTranscripts` | `lexv2-models` | `lex:SearchAssociatedTranscripts` |
| `StartBotAnalyzer` | `lexv2-models` | `lex:StartBotAnalyzer` |
| `StartBotRecommendation` | `lexv2-models` | `lex:CreateIntent`, `lex:CreateSlot`, `lex:CreateSlotType`, `lex:DeleteIntent`, `lex:DeleteSlot`, `lex:DeleteSlotType`, `lex:StartBotRecommendation` |
| `StartBotResourceGeneration` | `lexv2-models` | `lex:StartBotResourceGeneration` |
| `StartImport` | `lexv2-models` | `lex:CreateBot`, `lex:CreateBotLocale`, `lex:CreateCustomVocabulary`, `lex:CreateIntent`, `lex:CreateSlot`, `lex:CreateSlotType`, `lex:CreateTestSet`, `lex:DeleteBotLocale`, `lex:DeleteCustomVocabulary`, `lex:DeleteIntent`, `lex:DeleteSlot`, `lex:DeleteSlotType`, `lex:StartImport`, `lex:TagResource`, `lex:UpdateBot`, `lex:UpdateBotLocale`, `lex:UpdateCustomVocabulary`, `lex:UpdateIntent`, `lex:UpdateSlot`, `lex:UpdateSlotType`, `lex:UpdateTestSet`, `iam:PassRole` |
| `StartTestExecution` | `lexv2-models` | `lex:StartTestExecution` |
| `StartTestSetGeneration` | `lexv2-models` | `lex:StartTestSetGeneration`, `lex:TagResource`, `iam:PassRole` |
| `StopBotAnalyzer` | `lexv2-models` | `lex:StopBotAnalyzer` |
| `StopBotRecommendation` | `lexv2-models` | `lex:StopBotRecommendation` |
| `TagResource` | `lexv2-models` | `lex:TagResource` |
| `UntagResource` | `lexv2-models` | `lex:UntagResource` |
| `UpdateBot` | `lexv2-models` | `lex:DescribeBotAlias`, `lex:DescribeBotVersion`, `lex:UpdateBot`, `iam:PassRole` |
| `UpdateBotAlias` | `lexv2-models` | `lex:UpdateBotAlias` |
| `UpdateBotLocale` | `lexv2-models` | `lex:UpdateBotLocale` |
| `UpdateBotRecommendation` | `lexv2-models` | `lex:UpdateBotRecommendation` |
| `UpdateExport` | `lexv2-models` | `lex:UpdateExport` |
| `UpdateIntent` | `lexv2-models` | `lex:UpdateIntent` |
| `UpdateResourcePolicy` | `lexv2-models` | `lex:UpdateResourcePolicy` |
| `UpdateSlot` | `lexv2-models` | `lex:UpdateSlot` |
| `UpdateSlotType` | `lexv2-models` | `lex:UpdateSlotType` |
| `UpdateTestSet` | `lexv2-models` | `lex:UpdateTestSet` |
| `DeleteSession` | `lexv2-runtime` | `lex:DeleteSession` |
| `GetSession` | `lexv2-runtime` | `lex:GetSession` |
| `PutSession` | `lexv2-runtime` | `lex:PutSession` |
| `RecognizeText` | `lexv2-runtime` | `lex:RecognizeText` |
| `RecognizeUtterance` | `lexv2-runtime` | `lex:RecognizeUtterance` |
| `StartConversation` | `lexv2-runtime` | `lex:StartConversation` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" and "Added from the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/lexv2/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/lexv2/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 177-193 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- The documentation lists this prefix in 2 sections (separate pages of the Service Authorization Reference). This page does not merge them: each table has one sub-table per section, headed by the section title and followed by the URL of its page, so an action, resource type or condition key that appears in several sections has one row per section with that section's own description, access level, resource types and condition keys.
- End of support: the section "Amazon Lex" (`list_lex`) covers Amazon Lex V1 (SDK clients `lex-models` and `lex-runtime`). The Smithy model `lex-model-building-service` (SDK client `lex-models`) marks every operation deprecated (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08"); the Smithy model `lex-runtime-service` (SDK client `lex-runtime`) carries no `smithy.api#deprecated` trait. The Amazon Connect Customer Administrator Guide page "Add an Amazon Lex bot to Connect Customer" (https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html, retrieved 2026-12-17; CC BY-SA 4.0) states "On September 15, 2025, AWS will discontinue support for Amazon Lex V1. After September 15, 2025, you will no longer be able to access the Amazon Lex V1 console or Amazon Lex V1 resources." Use the tables of the section "Amazon Lex V2" (`list_lex-v2`) for Amazon Lex V2.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the "API operations defined by" entry of the reference lists same-named operations of several APIs under one item. For the rows of `DeleteBot` (SDK client `lex-models`), `DeleteBotAlias` (SDK client `lex-models`), `StartImport` (SDK client `lex-models`), the entry lists actions whose own entries in the actions table link to an operation of another API. Those actions are left out of these rows, the other actions of the entry are kept, and actions whose entries in the actions table link to this API's operation are added (the same mapping as the API reference pages generated from the service models). "not listed" in these rows means that no action remains.
- Also left out of these rows: actions of such an entry that have no entry in the actions table of the section that lists the operation and are defined only in the actions table of another section of this prefix, so they cannot be attributed to this API: `DeleteBot` (section Amazon Lex): `lex:DeleteBotChannel` (defined only in Amazon Lex V2); `StartImport` (section Amazon Lex): `lex:CreateCustomVocabulary` (defined only in Amazon Lex V2); `StartImport` (section Amazon Lex): `lex:CreateTestSet` (defined only in Amazon Lex V2); `StartImport` (section Amazon Lex): `lex:UpdateCustomVocabulary` (defined only in Amazon Lex V2).
- Added from the actions table: the "API operations defined by" entry of the reference does not list the following actions for these rows, but their own entries in the actions table link to the operation's API Reference page, so they are added to the row (the same mapping as the API reference pages generated from the service models). `CreateResourcePolicyStatement` (SDK client `lexv2-models`): `lex:CreateResourcePolicyStatement` (linked to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateResourcePolicyStatement.html) | `DeleteResourcePolicyStatement` (SDK client `lexv2-models`): `lex:DeleteResourcePolicyStatement` (linked to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DeleteResourcePolicyStatement.html).
- API operations without an entry: the "API operations defined by" section of the reference has 157 entries for this prefix (the rows of "API operations and the actions they authorize"). For 2 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)

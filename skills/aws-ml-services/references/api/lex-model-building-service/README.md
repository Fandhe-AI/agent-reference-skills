# Amazon Lex Model Building Service API (lex-model-building-service)

| Name | Description | Path |
|---|---|---|
| `CreateBotVersion` | Creates a new version of the bot based on the `$LATEST` version. | [operations-1.md](operations-1.md#createbotversion) |
| `CreateIntentVersion` | Creates a new version of an intent based on the `$LATEST` version of the intent. | [operations-1.md](operations-1.md#createintentversion) |
| `CreateSlotTypeVersion` | Creates a new version of a slot type based on the `$LATEST` version of the specified slot type. | [operations-1.md](operations-1.md#createslottypeversion) |
| `DeleteBot` | Deletes all versions of the bot, including the `$LATEST` version. | [operations-1.md](operations-1.md#deletebot) |
| `DeleteBotAlias` | Deletes an alias for the specified bot. | [operations-1.md](operations-1.md#deletebotalias) |
| `DeleteBotChannelAssociation` | Deletes the association between an Amazon Lex bot and a messaging platform. | [operations-1.md](operations-1.md#deletebotchannelassociation) |
| `DeleteBotVersion` | Deletes a specific version of a bot. | [operations-1.md](operations-1.md#deletebotversion) |
| `DeleteIntent` | Deletes all versions of the intent, including the `$LATEST` version. | [operations-1.md](operations-1.md#deleteintent) |
| `DeleteIntentVersion` | Deletes a specific version of an intent. | [operations-1.md](operations-1.md#deleteintentversion) |
| `DeleteSlotType` | Deletes all versions of the slot type, including the `$LATEST` version. | [operations-1.md](operations-1.md#deleteslottype) |
| `DeleteSlotTypeVersion` | Deletes a specific version of a slot type. | [operations-1.md](operations-1.md#deleteslottypeversion) |
| `DeleteUtterances` | Deletes stored utterances. | [operations-1.md](operations-1.md#deleteutterances) |
| `GetBot` | Returns metadata information for a specific bot. | [operations-1.md](operations-1.md#getbot) |
| `GetBotAlias` | Returns information about an Amazon Lex bot alias. | [operations-1.md](operations-1.md#getbotalias) |
| `GetBotAliases` | Returns a list of aliases for a specified Amazon Lex bot. | [operations-1.md](operations-1.md#getbotaliases) |
| `GetBotChannelAssociation` | Returns information about the association between an Amazon Lex bot and a messaging platform. | [operations-1.md](operations-1.md#getbotchannelassociation) |
| `GetBotChannelAssociations` | Returns a list of all of the channels associated with the specified bot. | [operations-1.md](operations-1.md#getbotchannelassociations) |
| `GetBotVersions` | Gets information about all of the versions of a bot. | [operations-1.md](operations-1.md#getbotversions) |
| `GetBots` | This operation requires permission for the `lex:GetBots` action. | [operations-1.md](operations-1.md#getbots) |
| `GetBuiltinIntent` | Returns information about a built-in intent. | [operations-1.md](operations-1.md#getbuiltinintent) |
| `GetBuiltinIntents` | Gets a list of built-in intents that meet the specified criteria. | [operations-1.md](operations-1.md#getbuiltinintents) |
| `GetBuiltinSlotTypes` | Gets a list of built-in slot types that meet the specified criteria. | [operations-1.md](operations-1.md#getbuiltinslottypes) |
| `GetExport` | Exports the contents of a Amazon Lex resource in a specified format. | [operations-1.md](operations-1.md#getexport) |
| `GetImport` | Gets information about an import job started with the `StartImport` operation. | [operations-1.md](operations-1.md#getimport) |
| `GetIntent` | Returns information about an intent. | [operations-1.md](operations-1.md#getintent) |
| `GetIntentVersions` | Gets information about all of the versions of an intent. | [operations-1.md](operations-1.md#getintentversions) |
| `GetIntents` | The operation requires permission for the `lex:GetIntents` action. | [operations-1.md](operations-1.md#getintents) |
| `GetMigration` | Provides details about an ongoing or complete migration from an Amazon Lex V1 bot to an Amazon Lex V2 bot. | [operations-1.md](operations-1.md#getmigration) |
| `GetMigrations` | Gets a list of migrations between Amazon Lex V1 and Amazon Lex V2. | [operations-1.md](operations-1.md#getmigrations) |
| `GetSlotType` | Returns information about a specific version of a slot type. | [operations-1.md](operations-1.md#getslottype) |
| `GetSlotTypeVersions` | Gets information about all versions of a slot type. | [operations-1.md](operations-1.md#getslottypeversions) |
| `GetSlotTypes` | The operation requires permission for the `lex:GetSlotTypes` action. | [operations-1.md](operations-1.md#getslottypes) |
| `GetUtterancesView` | Use the `GetUtterancesView` operation to get information about the utterances that your users have made to your bot. | [operations-1.md](operations-1.md#getutterancesview) |
| `ListTagsForResource` | Gets a list of tags associated with the specified resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutBot` | Creates an Amazon Lex conversational bot or replaces an existing bot. | [operations-1.md](operations-1.md#putbot) |
| `PutBotAlias` | Creates an alias for the specified version of the bot or replaces an alias for the specified bot. | [operations-1.md](operations-1.md#putbotalias) |
| `PutIntent` | Creates an intent or replaces an existing intent. | [operations-2.md](operations-2.md#putintent) |
| `PutSlotType` | Creates a custom slot type or replaces an existing custom slot type. | [operations-2.md](operations-2.md#putslottype) |
| `StartImport` | Starts a job to import a resource to Amazon Lex. | [operations-2.md](operations-2.md#startimport) |
| `StartMigration` | Starts migrating a bot from Amazon Lex V1 to Amazon Lex V2. | [operations-2.md](operations-2.md#startmigration) |
| `TagResource` | Adds the specified tags to the specified resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes tags from a bot, bot alias or bot channel. | [operations-2.md](operations-2.md#untagresource) |
| Data types | Structures, unions, enums and errors referenced by the operations of `lex-model-building-service`. | [shapes-1.md](shapes-1.md) |

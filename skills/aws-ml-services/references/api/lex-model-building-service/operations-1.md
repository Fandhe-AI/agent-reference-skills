---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-model-building-service/service/2017-04-19/lex-model-building-service-2017-04-19.json
---

# Amazon Lex Model Building Service operations (lex-model-building-service) (part 1/2)

## Signature / Usage

Operations of `lex-model-building-service` (sdkId `Lex Model Building Service`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateBotVersion`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Creates a new version of the bot based on the `$LATEST` version. If the `$LATEST` version of this resource hasn't changed since you created the last version, Amazon Lex doesn't create a new version. It returns the last created version.<br>Note:<br>You can update only the `$LATEST` version of the bot. You can't update the numbered versions that you create with the `CreateBotVersion` operation.<br>When you create the first version of a bot, Amazon Lex sets the version to 1. Subsequent versions increment by 1. For more information, see versioning-intro.<br>This operation requires permission for the `lex:CreateBotVersion` action.
- HTTP: `POST /bots/{name}/versions` (success 201)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_bot_version` (client `lex-models`)
- IAM actions: `lex:CreateBotVersion`

Request (`CreateBotVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot that you want to create a new version of. The name is case sensitive. |
| `checksum` | string | body | no |  | Identifies a specific revision of the `$LATEST` version of the bot. If you specify a checksum and the `$LATEST` version of the bot has a different checksum, a `PreconditionFailedException` exception is returned and Amazon Lex doesn't publish a new version. If you don't specify a checksum, Amazon Lex publishes the `$LATEST` version. |

Response (`CreateBotVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot. |
| `description` | string | body | length 0..200 | A description of the bot. |
| `intents` | list<[Intent](shapes-1.md#intent)> | body |  | An array of `Intent` objects. For more information, see PutBot. |
| `clarificationPrompt` | [Prompt](shapes-1.md#prompt) | body |  | The message that Amazon Lex uses when it doesn't understand the user's request. For more information, see PutBot. |
| `abortStatement` | [Statement](shapes-1.md#statement) | body |  | The message that Amazon Lex uses to cancel a conversation. For more information, see PutBot. |
| `status` | [Status](shapes-1.md#status) | body |  | When you send a request to create or update a bot, Amazon Lex sets the `status` response element to `BUILDING`. After Amazon Lex builds the bot, it sets `status` to `READY`. If Amazon Lex can't build the bot, it sets `status` to `FAILED`. Amazon Lex returns the reason for the failure in the `failureReason` response element. |
| `failureReason` | string | body |  | If `status` is `FAILED`, Amazon Lex provides the reason that it failed to build the bot. |
| `lastUpdatedDate` | timestamp | body |  | The date when the `$LATEST` version of this bot was updated. |
| `createdDate` | timestamp | body |  | The date when the bot version was created. |
| `idleSessionTTLInSeconds` | integer | body | range 60..86400 | The maximum time in seconds that Amazon Lex retains the data gathered in a conversation. For more information, see PutBot. |
| `voiceId` | string | body |  | The Amazon Polly voice ID that Amazon Lex uses for voice interactions with the user. |
| `checksum` | string | body |  | Checksum identifying the version of the bot that was created. |
| `version` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the bot. |
| `locale` | [Locale](shapes-1.md#locale) | body |  | Specifies the target locale for the bot. |
| `childDirected` | boolean | body |  | For each Amazon Lex bot created with the Amazon Lex Model Building Service, you must specify whether your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to the Children's Online Privacy Protection Act (COPPA) by specifying `true` or `false` in the `childDirected` field. By specifying `true` in the `childDirected` field, you confirm that your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA. By specifying `false` in the `childDirected` field, you confirm that your use of Amazon Lex is not related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA. You may not specify a default value for the `childDirected` field that does not accurately reflect whether your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA.<br>If your use of Amazon Lex relates to a website, program, or other application that is directed in whole or in part, to children under age 13, you must obtain any required verifiable parental consent under COPPA. For information regarding the use of Amazon Lex in connection with websites, programs, or other applications that are directed or targeted, in whole or in part, to children under age 13, see the [Amazon Lex FAQ.](https://aws.amazon.com/lex/faqs#data-security) |
| `enableModelImprovements` | boolean | body |  | Indicates whether the bot uses accuracy improvements. `true` indicates that the bot is using the improvements, otherwise, `false`. |
| `detectSentiment` | boolean | body |  | Indicates whether utterances entered by the user should be sent to Amazon Comprehend for sentiment analysis. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`PreconditionFailedException`](shapes-1.md#preconditionfailedexception)

### `CreateIntentVersion`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Creates a new version of an intent based on the `$LATEST` version of the intent. If the `$LATEST` version of this intent hasn't changed since you last updated it, Amazon Lex doesn't create a new version. It returns the last version you created.<br>Note:<br>You can update only the `$LATEST` version of the intent. You can't update the numbered versions that you create with the `CreateIntentVersion` operation.<br>When you create a version of an intent, Amazon Lex sets the version to 1. Subsequent versions increment by 1. For more information, see versioning-intro.<br>This operation requires permissions to perform the `lex:CreateIntentVersion` action.
- HTTP: `POST /intents/{name}/versions` (success 201)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_intent_version` (client `lex-models`)
- IAM actions: `lex:CreateIntentVersion`

Request (`CreateIntentVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the intent that you want to create a new version of. The name is case sensitive. |
| `checksum` | string | body | no |  | Checksum of the `$LATEST` version of the intent that should be used to create the new version. If you specify a checksum and the `$LATEST` version of the intent has a different checksum, Amazon Lex returns a `PreconditionFailedException` exception and doesn't publish a new version. If you don't specify a checksum, Amazon Lex publishes the `$LATEST` version. |

Response (`CreateIntentVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the intent. |
| `description` | string | body | length 0..200 | A description of the intent. |
| `slots` | list<[Slot](shapes-1.md#slot)> | body | length 0..100 | An array of slot types that defines the information required to fulfill the intent. |
| `sampleUtterances` | list<string> | body | length 0..1500 | An array of sample utterances configured for the intent. |
| `confirmationPrompt` | [Prompt](shapes-1.md#prompt) | body |  | If defined, the prompt that Amazon Lex uses to confirm the user's intent before fulfilling it. |
| `rejectionStatement` | [Statement](shapes-1.md#statement) | body |  | If the user answers "no" to the question defined in `confirmationPrompt`, Amazon Lex responds with this statement to acknowledge that the intent was canceled. |
| `followUpPrompt` | [FollowUpPrompt](shapes-1.md#followupprompt) | body |  | If defined, Amazon Lex uses this prompt to solicit additional user activity after the intent is fulfilled. |
| `conclusionStatement` | [Statement](shapes-1.md#statement) | body |  | After the Lambda function specified in the `fulfillmentActivity` field fulfills the intent, Amazon Lex conveys this statement to the user. |
| `dialogCodeHook` | [CodeHook](shapes-1.md#codehook) | body |  | If defined, Amazon Lex invokes this Lambda function for each user input. |
| `fulfillmentActivity` | [FulfillmentActivity](shapes-1.md#fulfillmentactivity) | body |  | Describes how the intent is fulfilled. |
| `parentIntentSignature` | string | body |  | A unique identifier for a built-in intent. |
| `lastUpdatedDate` | timestamp | body |  | The date that the intent was updated. |
| `createdDate` | timestamp | body |  | The date that the intent was created. |
| `version` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version number assigned to the new version of the intent. |
| `checksum` | string | body |  | Checksum of the intent version created. |
| `kendraConfiguration` | [KendraConfiguration](shapes-1.md#kendraconfiguration) | body |  | Configuration information, if any, for connecting an Amazon Kendra index with the `AMAZON.KendraSearchIntent` intent. |
| `inputContexts` | list<[InputContext](shapes-1.md#inputcontext)> | body | length 0..5 | An array of `InputContext` objects that lists the contexts that must be active for Amazon Lex to choose the intent in a conversation with the user. |
| `outputContexts` | list<[OutputContext](shapes-1.md#outputcontext)> | body | length 0..10 | An array of `OutputContext` objects that lists the contexts that the intent activates when the intent is fulfilled. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`PreconditionFailedException`](shapes-1.md#preconditionfailedexception)

### `CreateSlotTypeVersion`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Creates a new version of a slot type based on the `$LATEST` version of the specified slot type. If the `$LATEST` version of this resource has not changed since the last version that you created, Amazon Lex doesn't create a new version. It returns the last version that you created.<br>Note:<br>You can update only the `$LATEST` version of a slot type. You can't update the numbered versions that you create with the `CreateSlotTypeVersion` operation.<br>When you create a version of a slot type, Amazon Lex sets the version to 1. Subsequent versions increment by 1. For more information, see versioning-intro.<br>This operation requires permissions for the `lex:CreateSlotTypeVersion` action.
- HTTP: `POST /slottypes/{name}/versions` (success 201)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_slot_type_version` (client `lex-models`)
- IAM actions: `lex:CreateSlotTypeVersion`

Request (`CreateSlotTypeVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the slot type that you want to create a new version for. The name is case sensitive. |
| `checksum` | string | body | no |  | Checksum for the `$LATEST` version of the slot type that you want to publish. If you specify a checksum and the `$LATEST` version of the slot type has a different checksum, Amazon Lex returns a `PreconditionFailedException` exception and doesn't publish the new version. If you don't specify a checksum, Amazon Lex publishes the `$LATEST` version. |

Response (`CreateSlotTypeVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the slot type. |
| `description` | string | body | length 0..200 | A description of the slot type. |
| `enumerationValues` | list<[EnumerationValue](shapes-1.md#enumerationvalue)> | body | length 0..10000 | A list of `EnumerationValue` objects that defines the values that the slot type can take. |
| `lastUpdatedDate` | timestamp | body |  | The date that the slot type was updated. When you create a resource, the creation date and last update date are the same. |
| `createdDate` | timestamp | body |  | The date that the slot type was created. |
| `version` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version assigned to the new slot type version. |
| `checksum` | string | body |  | Checksum of the `$LATEST` version of the slot type. |
| `valueSelectionStrategy` | [SlotValueSelectionStrategy](shapes-1.md#slotvalueselectionstrategy) | body |  | The strategy that Amazon Lex uses to determine the value of the slot. For more information, see PutSlotType. |
| `parentSlotTypeSignature` | string | body | length 1..100; pattern `^((AMAZON\.)_?\|[A-Za-z]_?)+$` | The built-in slot type used a the parent of the slot type. |
| `slotTypeConfigurations` | list<[SlotTypeConfiguration](shapes-1.md#slottypeconfiguration)> | body | length 0..10 | Configuration information that extends the parent built-in slot type. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`PreconditionFailedException`](shapes-1.md#preconditionfailedexception)

### `DeleteBot`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Deletes all versions of the bot, including the `$LATEST` version. To delete a specific version of the bot, use the DeleteBotVersion operation. The `DeleteBot` operation doesn't immediately remove the bot schema. Instead, it is marked for deletion and removed later.<br>Amazon Lex stores utterances indefinitely for improving the ability of your bot to respond to user inputs. These utterances are not removed when the bot is deleted. To remove the utterances, use the DeleteUtterances operation.<br>If a bot has an alias, you can't delete it. Instead, the `DeleteBot` operation returns a `ResourceInUseException` exception that includes a reference to the alias that refers to the bot. To remove the reference to the bot, delete the alias. If you get the same exception again, delete the referring alias until the `DeleteBot` operation is successful.<br>This operation requires permissions for the `lex:DeleteBot` action.
- HTTP: `DELETE /bots/{name}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_bot` (client `lex-models`)
- IAM actions: `lex:DeleteBot`, `lex:DeleteBotAlias`, `lex:DeleteBotVersion`, `lex:DeleteIntent`, `lex:DeleteSlotType`

Request (`DeleteBotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot. The name is case sensitive. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception)

### `DeleteBotAlias`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Deletes an alias for the specified bot.<br>You can't delete an alias that is used in the association between a bot and a messaging channel. If an alias is used in a channel association, the `DeleteBot` operation returns a `ResourceInUseException` exception that includes a reference to the channel association that refers to the bot. You can remove the reference to the alias by deleting the channel association. If you get the same exception again, delete the referring association until the `DeleteBotAlias` operation is successful.
- HTTP: `DELETE /bots/{botName}/aliases/{name}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_bot_alias` (client `lex-models`)
- IAM actions: `lex:DeleteBotAlias`

Request (`DeleteBotAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the alias to delete. The name is case sensitive. |
| `botName` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot that the alias points to. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception)

### `DeleteBotChannelAssociation`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Deletes the association between an Amazon Lex bot and a messaging platform.<br>This operation requires permission for the `lex:DeleteBotChannelAssociation` action.
- HTTP: `DELETE /bots/{botName}/aliases/{botAlias}/channels/{name}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_bot_channel_association` (client `lex-models`)
- IAM actions: `lex:DeleteBotChannelAssociation`

Request (`DeleteBotChannelAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the association. The name is case sensitive. |
| `botName` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the Amazon Lex bot. |
| `botAlias` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | An alias that points to the specific version of the Amazon Lex bot to which this association is being made. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteBotVersion`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Deletes a specific version of a bot. To delete all versions of a bot, use the DeleteBot operation.<br>This operation requires permissions for the `lex:DeleteBotVersion` action.
- HTTP: `DELETE /bots/{name}/versions/{version}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_bot_version` (client `lex-models`)
- IAM actions: `lex:DeleteBotVersion`

Request (`DeleteBotVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot. |
| `version` | string | uri | yes | length 1..64; pattern `^[0-9]+$` | The version of the bot to delete. You cannot delete the `$LATEST` version of the bot. To delete the `$LATEST` version, use the DeleteBot operation. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception)

### `DeleteIntent`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Deletes all versions of the intent, including the `$LATEST` version. To delete a specific version of the intent, use the DeleteIntentVersion operation.<br>You can delete a version of an intent only if it is not referenced. To delete an intent that is referred to in one or more bots (see how-it-works), you must remove those references first.<br>Note:<br>If you get the `ResourceInUseException` exception, it provides an example reference that shows where the intent is referenced. To remove the reference to the intent, either update the bot or delete it. If you get the same exception when you attempt to delete the intent again, repeat until the intent has no references and the call to `DeleteIntent` is successful.<br>This operation requires permission for the `lex:DeleteIntent` action.
- HTTP: `DELETE /intents/{name}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_intent` (client `lex-models`)
- IAM actions: `lex:DeleteIntent`

Request (`DeleteIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the intent. The name is case sensitive. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception)

### `DeleteIntentVersion`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Deletes a specific version of an intent. To delete all versions of a intent, use the DeleteIntent operation.<br>This operation requires permissions for the `lex:DeleteIntentVersion` action.
- HTTP: `DELETE /intents/{name}/versions/{version}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_intent_version` (client `lex-models`)
- IAM actions: `lex:DeleteIntentVersion`

Request (`DeleteIntentVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the intent. |
| `version` | string | uri | yes | length 1..64; pattern `^[0-9]+$` | The version of the intent to delete. You cannot delete the `$LATEST` version of the intent. To delete the `$LATEST` version, use the DeleteIntent operation. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception)

### `DeleteSlotType`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Deletes all versions of the slot type, including the `$LATEST` version. To delete a specific version of the slot type, use the DeleteSlotTypeVersion operation.<br>You can delete a version of a slot type only if it is not referenced. To delete a slot type that is referred to in one or more intents, you must remove those references first.<br>Note:<br>If you get the `ResourceInUseException` exception, the exception provides an example reference that shows the intent where the slot type is referenced. To remove the reference to the slot type, either update the intent or delete it. If you get the same exception when you attempt to delete the slot type again, repeat until the slot type has no references and the `DeleteSlotType` call is successful.<br>This operation requires permission for the `lex:DeleteSlotType` action.
- HTTP: `DELETE /slottypes/{name}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_slot_type` (client `lex-models`)
- IAM actions: `lex:DeleteSlotType`

Request (`DeleteSlotTypeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the slot type. The name is case sensitive. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception)

### `DeleteSlotTypeVersion`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Deletes a specific version of a slot type. To delete all versions of a slot type, use the DeleteSlotType operation.<br>This operation requires permissions for the `lex:DeleteSlotTypeVersion` action.
- HTTP: `DELETE /slottypes/{name}/version/{version}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_slot_type_version` (client `lex-models`)
- IAM actions: `lex:DeleteSlotTypeVersion`

Request (`DeleteSlotTypeVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the slot type. |
| `version` | string | uri | yes | length 1..64; pattern `^[0-9]+$` | The version of the slot type to delete. You cannot delete the `$LATEST` version of the slot type. To delete the `$LATEST` version, use the DeleteSlotType operation. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception)

### `DeleteUtterances`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Deletes stored utterances.<br>Amazon Lex stores the utterances that users send to your bot. Utterances are stored for 15 days for use with the GetUtterancesView operation, and then stored indefinitely for use in improving the ability of your bot to respond to user input.<br>Use the `DeleteUtterances` operation to manually delete stored utterances for a specific user. When you use the `DeleteUtterances` operation, utterances stored for improving your bot's ability to respond to user input are deleted immediately. Utterances stored for use with the `GetUtterancesView` operation are deleted after 15 days.<br>This operation requires permissions for the `lex:DeleteUtterances` action.
- HTTP: `DELETE /bots/{botName}/utterances/{userId}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_utterances` (client `lex-models`)
- IAM actions: `lex:DeleteUtterances`

Request (`DeleteUtterancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botName` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot that stored the utterances. |
| `userId` | string | uri | yes | length 2..100 | The unique identifier for the user that made the utterances. This is the user ID that was sent in the [PostContent](http://docs.aws.amazon.com/lex/latest/dg/API_runtime_PostContent.html) or [PostText](http://docs.aws.amazon.com/lex/latest/dg/API_runtime_PostText.html) operation request that contained the utterance. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetBot`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Returns metadata information for a specific bot. You must provide the bot name and the bot version or alias.<br>This operation requires permissions for the `lex:GetBot` action.
- HTTP: `GET /bots/{name}/versions/{versionOrAlias}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_bot` (client `lex-models`)
- IAM actions: `lex:GetBot`

Request (`GetBotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot. The name is case sensitive. |
| `versionOrAlias` | string | uri | yes |  | The version or alias of the bot. |

Response (`GetBotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot. |
| `description` | string | body | length 0..200 | A description of the bot. |
| `intents` | list<[Intent](shapes-1.md#intent)> | body |  | An array of `intent` objects. For more information, see PutBot. |
| `enableModelImprovements` | boolean | body |  | Indicates whether the bot uses accuracy improvements. `true` indicates that the bot is using the improvements, otherwise, `false`. |
| `nluIntentConfidenceThreshold` | double | body | range 0..1 | The score that determines where Amazon Lex inserts the `AMAZON.FallbackIntent`, `AMAZON.KendraSearchIntent`, or both when returning alternative intents in a [PostContent](https://docs.aws.amazon.com/lex/latest/dg/API_runtime_PostContent.html) or [PostText](https://docs.aws.amazon.com/lex/latest/dg/API_runtime_PostText.html) response. `AMAZON.FallbackIntent` is inserted if the confidence score for all intents is below this value. `AMAZON.KendraSearchIntent` is only inserted if it is configured for the bot. |
| `clarificationPrompt` | [Prompt](shapes-1.md#prompt) | body |  | The message Amazon Lex uses when it doesn't understand the user's request. For more information, see PutBot. |
| `abortStatement` | [Statement](shapes-1.md#statement) | body |  | The message that Amazon Lex returns when the user elects to end the conversation without completing it. For more information, see PutBot. |
| `status` | [Status](shapes-1.md#status) | body |  | The status of the bot.<br>When the status is `BUILDING` Amazon Lex is building the bot for testing and use.<br>If the status of the bot is `READY_BASIC_TESTING`, you can test the bot using the exact utterances specified in the bot's intents. When the bot is ready for full testing or to run, the status is `READY`.<br>If there was a problem with building the bot, the status is `FAILED` and the `failureReason` field explains why the bot did not build.<br>If the bot was saved but not built, the status is `NOT_BUILT`. |
| `failureReason` | string | body |  | If `status` is `FAILED`, Amazon Lex explains why it failed to build the bot. |
| `lastUpdatedDate` | timestamp | body |  | The date that the bot was updated. When you create a resource, the creation date and last updated date are the same. |
| `createdDate` | timestamp | body |  | The date that the bot was created. |
| `idleSessionTTLInSeconds` | integer | body | range 60..86400 | The maximum time in seconds that Amazon Lex retains the data gathered in a conversation. For more information, see PutBot. |
| `voiceId` | string | body |  | The Amazon Polly voice ID that Amazon Lex uses for voice interaction with the user. For more information, see PutBot. |
| `checksum` | string | body |  | Checksum of the bot used to identify a specific revision of the bot's `$LATEST` version. |
| `version` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the bot. For a new bot, the version is always `$LATEST`. |
| `locale` | [Locale](shapes-1.md#locale) | body |  | The target locale for the bot. |
| `childDirected` | boolean | body |  | For each Amazon Lex bot created with the Amazon Lex Model Building Service, you must specify whether your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to the Children's Online Privacy Protection Act (COPPA) by specifying `true` or `false` in the `childDirected` field. By specifying `true` in the `childDirected` field, you confirm that your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA. By specifying `false` in the `childDirected` field, you confirm that your use of Amazon Lex is not related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA. You may not specify a default value for the `childDirected` field that does not accurately reflect whether your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA.<br>If your use of Amazon Lex relates to a website, program, or other application that is directed in whole or in part, to children under age 13, you must obtain any required verifiable parental consent under COPPA. For information regarding the use of Amazon Lex in connection with websites, programs, or other applications that are directed or targeted, in whole or in part, to children under age 13, see the [Amazon Lex FAQ.](https://aws.amazon.com/lex/faqs#data-security) |
| `detectSentiment` | boolean | body |  | Indicates whether user utterances should be sent to Amazon Comprehend for sentiment analysis. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `GetBot`, lines 3089-3139 of the model file, verbatim): To get information about a bot

```json
          {
            "title": "To get information about a bot",
            "documentation": "This example shows how to get configuration information for a bot.",
            "input": {
              "name": "DocOrderPizza",
              "versionOrAlias": "$LATEST"
            },
            "output": {
              "status": "NOT_BUILT",
              "intents": [
                {
                  "intentVersion": "$LATEST",
                  "intentName": "DocOrderPizza"
                }
              ],
              "name": "DocOrderPizzaBot",
              "locale": "en-US",
              "checksum": "20172ee3-fa06-49b2-bbc5-667c090303e9",
              "abortStatement": {
                "messages": [
                  {
                    "content": "I don't understand. Can you try again?",
                    "contentType": "PlainText"
                  },
                  {
                    "content": "I'm sorry, I don't understand.",
                    "contentType": "PlainText"
                  }
                ]
              },
              "version": "$LATEST",
              "lastUpdatedDate": 1494360160.133,
              "createdDate": 1494360160.133,
              "clarificationPrompt": {
                "maxAttempts": 1,
                "messages": [
                  {
                    "content": "I'm sorry, I didn't hear that. Can you repeate what you just said?",
                    "contentType": "PlainText"
                  },
                  {
                    "content": "Can you say that again?",
                    "contentType": "PlainText"
                  }
                ]
              },
              "childDirected": true,
              "idleSessionTTLInSeconds": 300,
              "description": "Orders a pizza from a local pizzeria."
            }
          }
```

### `GetBotAlias`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Returns information about an Amazon Lex bot alias. For more information about aliases, see versioning-aliases.<br>This operation requires permissions for the `lex:GetBotAlias` action.
- HTTP: `GET /bots/{botName}/aliases/{name}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_bot_alias` (client `lex-models`)
- IAM actions: `lex:GetBotAlias`

Request (`GetBotAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the bot alias. The name is case sensitive. |
| `botName` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot. |

Response (`GetBotAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the bot alias. |
| `description` | string | body | length 0..200 | A description of the bot alias. |
| `botVersion` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the bot that the alias points to. |
| `botName` | string | body | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot that the alias points to. |
| `lastUpdatedDate` | timestamp | body |  | The date that the bot alias was updated. When you create a resource, the creation date and the last updated date are the same. |
| `createdDate` | timestamp | body |  | The date that the bot alias was created. |
| `checksum` | string | body |  | Checksum of the bot alias. |
| `conversationLogs` | [ConversationLogsResponse](shapes-1.md#conversationlogsresponse) | body |  | The settings that determine how Amazon Lex uses conversation logs for the alias. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetBotAliases`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Returns a list of aliases for a specified Amazon Lex bot.<br>This operation requires permissions for the `lex:GetBotAliases` action.
- HTTP: `GET /bots/{botName}/aliases` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_bot_aliases` (client `lex-models`)
- IAM actions: `lex:GetBotAliases`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetBotAliasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botName` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot. |
| `nextToken` | string | query `nextToken` | no |  | A pagination token for fetching the next page of aliases. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of aliases, specify the pagination token in the next request. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of aliases to return in the response. The default is 50. . |
| `nameContains` | string | query `nameContains` | no | length 1..100; pattern `^([A-Za-z]_?)+$` | Substring to match in bot alias names. An alias will be returned if any part of its name matches the substring. For example, "xyz" matches both "xyzabc" and "abcxyz." |

Response (`GetBotAliasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BotAliases` | list<[BotAliasMetadata](shapes-1.md#botaliasmetadata)> | body |  | An array of `BotAliasMetadata` objects, each describing a bot alias. |
| `nextToken` | string | body |  | A pagination token for fetching next page of aliases. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of aliases, specify the pagination token in the next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetBotChannelAssociation`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Returns information about the association between an Amazon Lex bot and a messaging platform.<br>This operation requires permissions for the `lex:GetBotChannelAssociation` action.
- HTTP: `GET /bots/{botName}/aliases/{botAlias}/channels/{name}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_bot_channel_association` (client `lex-models`)
- IAM actions: `lex:GetBotChannelAssociation`

Request (`GetBotChannelAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the association between the bot and the channel. The name is case sensitive. |
| `botName` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the Amazon Lex bot. |
| `botAlias` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | An alias pointing to the specific version of the Amazon Lex bot to which this association is being made. |

Response (`GetBotChannelAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the association between the bot and the channel. |
| `description` | string | body | length 0..200 | A description of the association between the bot and the channel. |
| `botAlias` | string | body | length 1..100; pattern `^([A-Za-z]_?)+$` | An alias pointing to the specific version of the Amazon Lex bot to which this association is being made. |
| `botName` | string | body | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the Amazon Lex bot. |
| `createdDate` | timestamp | body |  | The date that the association between the bot and the channel was created. |
| `type` | [ChannelType](shapes-1.md#channeltype) | body |  | The type of the messaging platform. |
| `botConfiguration` | map<string, string> | body | length 1..10; sensitive | Provides information that the messaging platform needs to communicate with the Amazon Lex bot. |
| `status` | [ChannelStatus](shapes-1.md#channelstatus) | body |  | The status of the bot channel.<br>- `CREATED` - The channel has been created and is ready for use.<br>- `IN_PROGRESS` - Channel creation is in progress.<br>- `FAILED` - There was an error creating the channel. For information about the reason for the failure, see the `failureReason` field. |
| `failureReason` | string | body |  | If `status` is `FAILED`, Amazon Lex provides the reason that it failed to create the association. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetBotChannelAssociations`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Returns a list of all of the channels associated with the specified bot.<br>The `GetBotChannelAssociations` operation requires permissions for the `lex:GetBotChannelAssociations` action.
- HTTP: `GET /bots/{botName}/aliases/{botAlias}/channels` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_bot_channel_associations` (client `lex-models`)
- IAM actions: `lex:GetBotChannelAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetBotChannelAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botName` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the Amazon Lex bot in the association. |
| `botAlias` | string | uri | yes | length 1..100; pattern `^(-\|^([A-Za-z]_?)+$)$` | An alias pointing to the specific version of the Amazon Lex bot to which this association is being made. |
| `nextToken` | string | query `nextToken` | no |  | A pagination token for fetching the next page of associations. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of associations, specify the pagination token in the next request. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of associations to return in the response. The default is 50. |
| `nameContains` | string | query `nameContains` | no | length 1..100; pattern `^([A-Za-z]_?)+$` | Substring to match in channel association names. An association will be returned if any part of its name matches the substring. For example, "xyz" matches both "xyzabc" and "abcxyz." To return all bot channel associations, use a hyphen ("-") as the `nameContains` parameter. |

Response (`GetBotChannelAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botChannelAssociations` | list<[BotChannelAssociation](shapes-1.md#botchannelassociation)> | body |  | An array of objects, one for each association, that provides information about the Amazon Lex bot and its association with the channel. |
| `nextToken` | string | body |  | A pagination token that fetches the next page of associations. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of associations, specify the pagination token in the next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetBotVersions`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Gets information about all of the versions of a bot.<br>The `GetBotVersions` operation returns a `BotMetadata` object for each version of a bot. For example, if a bot has three numbered versions, the `GetBotVersions` operation returns four `BotMetadata` objects in the response, one for each numbered version and one for the `$LATEST` version.<br>The `GetBotVersions` operation always returns at least one version, the `$LATEST` version.<br>This operation requires permissions for the `lex:GetBotVersions` action.
- HTTP: `GET /bots/{name}/versions` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_bot_versions` (client `lex-models`)
- IAM actions: `lex:GetBotVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetBotVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot for which versions should be returned. |
| `nextToken` | string | query `nextToken` | no |  | A pagination token for fetching the next page of bot versions. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of versions, specify the pagination token in the next request. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of bot versions to return in the response. The default is 10. |

Response (`GetBotVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `bots` | list<[BotMetadata](shapes-1.md#botmetadata)> | body |  | An array of `BotMetadata` objects, one for each numbered version of the bot plus one for the `$LATEST` version. |
| `nextToken` | string | body |  | A pagination token for fetching the next page of bot versions. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of versions, specify the pagination token in the next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetBots`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Returns bot information as follows:<br>- If you provide the `nameContains` field, the response includes information for the `$LATEST` version of all bots whose name contains the specified string.<br>- If you don't specify the `nameContains` field, the operation returns information about the `$LATEST` version of all of your bots.<br>This operation requires permission for the `lex:GetBots` action.
- HTTP: `GET /bots` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_bots` (client `lex-models`)
- IAM actions: `lex:GetBots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetBotsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | A pagination token that fetches the next page of bots. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of bots, specify the pagination token in the next request. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of bots to return in the response that the request will return. The default is 10. |
| `nameContains` | string | query `nameContains` | no | length 2..50; pattern `^([A-Za-z]_?)+$` | Substring to match in bot names. A bot will be returned if any part of its name matches the substring. For example, "xyz" matches both "xyzabc" and "abcxyz." |

Response (`GetBotsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `bots` | list<[BotMetadata](shapes-1.md#botmetadata)> | body |  | An array of `botMetadata` objects, with one entry for each bot. |
| `nextToken` | string | body |  | If the response is truncated, it includes a pagination token that you can specify in your next request to fetch the next page of bots. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `GetBots`, lines 3895-3914 of the model file, verbatim): To get a list of bots

```json
          {
            "title": "To get a list of bots",
            "documentation": "This example shows how to get a list of all of the bots in your account.",
            "input": {
              "nextToken": "",
              "maxResults": 5
            },
            "output": {
              "bots": [
                {
                  "status": "NOT_BUILT",
                  "name": "DocOrderPizzaBot",
                  "version": "$LATEST",
                  "lastUpdatedDate": 1494360160.133,
                  "createdDate": 1494360160.133,
                  "description": "Orders a pizza from a local pizzeria."
                }
              ]
            }
          }
```

### `GetBuiltinIntent`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Returns information about a built-in intent.<br>This operation requires permission for the `lex:GetBuiltinIntent` action.
- HTTP: `GET /builtins/intents/{signature}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_builtin_intent` (client `lex-models`)
- IAM actions: `lex:GetBuiltinIntent`

Request (`GetBuiltinIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `signature` | string | uri | yes |  | The unique identifier for a built-in intent. To find the signature for an intent, see [Standard Built-in Intents](https://developer.amazon.com/public/solutions/alexa/alexa-skills-kit/docs/built-in-intent-ref/standard-intents) in the Alexa Skills Kit. |

Response (`GetBuiltinIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `signature` | string | body |  | The unique identifier for a built-in intent. |
| `supportedLocales` | list<[Locale](shapes-1.md#locale)> | body |  | A list of locales that the intent supports. |
| `slots` | list<[BuiltinIntentSlot](shapes-1.md#builtinintentslot)> | body |  | An array of `BuiltinIntentSlot` objects, one entry for each slot type in the intent. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetBuiltinIntents`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Gets a list of built-in intents that meet the specified criteria.<br>This operation requires permission for the `lex:GetBuiltinIntents` action.
- HTTP: `GET /builtins/intents` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_builtin_intents` (client `lex-models`)
- IAM actions: `lex:GetBuiltinIntents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetBuiltinIntentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `locale` | [Locale](shapes-1.md#locale) | query `locale` | no |  | A list of locales that the intent supports. |
| `signatureContains` | string | query `signatureContains` | no |  | Substring to match in built-in intent signatures. An intent will be returned if any part of its signature matches the substring. For example, "xyz" matches both "xyzabc" and "abcxyz." To find the signature for an intent, see [Standard Built-in Intents](https://developer.amazon.com/public/solutions/alexa/alexa-skills-kit/docs/built-in-intent-ref/standard-intents) in the Alexa Skills Kit. |
| `nextToken` | string | query `nextToken` | no |  | A pagination token that fetches the next page of intents. If this API call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of intents, use the pagination token in the next request. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of intents to return in the response. The default is 10. |

Response (`GetBuiltinIntentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `intents` | list<[BuiltinIntentMetadata](shapes-1.md#builtinintentmetadata)> | body |  | An array of `builtinIntentMetadata` objects, one for each intent in the response. |
| `nextToken` | string | body |  | A pagination token that fetches the next page of intents. If the response to this API call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of intents, specify the pagination token in the next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetBuiltinSlotTypes`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Gets a list of built-in slot types that meet the specified criteria.<br>For a list of built-in slot types, see [Slot Type Reference](https://developer.amazon.com/public/solutions/alexa/alexa-skills-kit/docs/built-in-intent-ref/slot-type-reference) in the Alexa Skills Kit.<br>This operation requires permission for the `lex:GetBuiltInSlotTypes` action.
- HTTP: `GET /builtins/slottypes` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_builtin_slot_types` (client `lex-models`)
- IAM actions: `lex:GetBuiltinSlotTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetBuiltinSlotTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `locale` | [Locale](shapes-1.md#locale) | query `locale` | no |  | A list of locales that the slot type supports. |
| `signatureContains` | string | query `signatureContains` | no |  | Substring to match in built-in slot type signatures. A slot type will be returned if any part of its signature matches the substring. For example, "xyz" matches both "xyzabc" and "abcxyz." |
| `nextToken` | string | query `nextToken` | no |  | A pagination token that fetches the next page of slot types. If the response to this API call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of slot types, specify the pagination token in the next request. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of slot types to return in the response. The default is 10. |

Response (`GetBuiltinSlotTypesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `slotTypes` | list<[BuiltinSlotTypeMetadata](shapes-1.md#builtinslottypemetadata)> | body |  | An array of `BuiltInSlotTypeMetadata` objects, one entry for each slot type returned. |
| `nextToken` | string | body |  | If the response is truncated, the response includes a pagination token that you can use in your next request to fetch the next page of slot types. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetExport`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Exports the contents of a Amazon Lex resource in a specified format.
- HTTP: `GET /exports` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_export` (client `lex-models`)
- IAM actions: `lex:GetExport`

Request (`GetExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | query `name` | yes | length 1..100; pattern `^[a-zA-Z_]+$` | The name of the bot to export. |
| `version` | string | query `version` | yes | length 1..64; pattern `^[0-9]+$` | The version of the bot to export. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | query `resourceType` | yes |  | The type of resource to export. |
| `exportType` | [ExportType](shapes-1.md#exporttype) | query `exportType` | yes |  | The format of the exported data. |

Response (`GetExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^[a-zA-Z_]+$` | The name of the bot being exported. |
| `version` | string | body | length 1..64; pattern `^[0-9]+$` | The version of the bot being exported. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | body |  | The type of the exported resource. |
| `exportType` | [ExportType](shapes-1.md#exporttype) | body |  | The format of the exported data. |
| `exportStatus` | [ExportStatus](shapes-1.md#exportstatus) | body |  | The status of the export.<br>- `IN_PROGRESS` - The export is in progress.<br>- `READY` - The export is complete.<br>- `FAILED` - The export could not be completed. |
| `failureReason` | string | body |  | If `status` is `FAILED`, Amazon Lex provides the reason that it failed to export the resource. |
| `url` | string | body |  | An S3 pre-signed URL that provides the location of the exported resource. The exported resource is a ZIP archive that contains the exported resource in JSON format. The structure of the archive may change. Your code should not rely on the archive structure. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetImport`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Gets information about an import job started with the `StartImport` operation.
- HTTP: `GET /imports/{importId}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_import` (client `lex-models`)
- IAM actions: `lex:GetImport`

Request (`GetImportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `importId` | string | uri | yes |  | The identifier of the import job information to return. |

Response (`GetImportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^[a-zA-Z_]+$` | The name given to the import job. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | body |  | The type of resource imported. |
| `mergeStrategy` | [MergeStrategy](shapes-1.md#mergestrategy) | body |  | The action taken when there was a conflict between an existing resource and a resource in the import file. |
| `importId` | string | body |  | The identifier for the specific import job. |
| `importStatus` | [ImportStatus](shapes-1.md#importstatus) | body |  | The status of the import job. If the status is `FAILED`, you can get the reason for the failure from the `failureReason` field. |
| `failureReason` | list<string> | body |  | A string that describes why an import job failed to complete. |
| `createdDate` | timestamp | body |  | A timestamp for the date and time that the import job was created. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetIntent`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Returns information about an intent. In addition to the intent name, you must specify the intent version.<br>This operation requires permissions to perform the `lex:GetIntent` action.
- HTTP: `GET /intents/{name}/versions/{version}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_intent` (client `lex-models`)
- IAM actions: `lex:GetIntent`

Request (`GetIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the intent. The name is case sensitive. |
| `version` | string | uri | yes | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the intent. |

Response (`GetIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the intent. |
| `description` | string | body | length 0..200 | A description of the intent. |
| `slots` | list<[Slot](shapes-1.md#slot)> | body | length 0..100 | An array of intent slots configured for the intent. |
| `sampleUtterances` | list<string> | body | length 0..1500 | An array of sample utterances configured for the intent. |
| `confirmationPrompt` | [Prompt](shapes-1.md#prompt) | body |  | If defined in the bot, Amazon Lex uses prompt to confirm the intent before fulfilling the user's request. For more information, see PutIntent. |
| `rejectionStatement` | [Statement](shapes-1.md#statement) | body |  | If the user answers "no" to the question defined in `confirmationPrompt`, Amazon Lex responds with this statement to acknowledge that the intent was canceled. |
| `followUpPrompt` | [FollowUpPrompt](shapes-1.md#followupprompt) | body |  | If defined in the bot, Amazon Lex uses this prompt to solicit additional user activity after the intent is fulfilled. For more information, see PutIntent. |
| `conclusionStatement` | [Statement](shapes-1.md#statement) | body |  | After the Lambda function specified in the `fulfillmentActivity` element fulfills the intent, Amazon Lex conveys this statement to the user. |
| `dialogCodeHook` | [CodeHook](shapes-1.md#codehook) | body |  | If defined in the bot, Amazon Amazon Lex invokes this Lambda function for each user input. For more information, see PutIntent. |
| `fulfillmentActivity` | [FulfillmentActivity](shapes-1.md#fulfillmentactivity) | body |  | Describes how the intent is fulfilled. For more information, see PutIntent. |
| `parentIntentSignature` | string | body |  | A unique identifier for a built-in intent. |
| `lastUpdatedDate` | timestamp | body |  | The date that the intent was updated. When you create a resource, the creation date and the last updated date are the same. |
| `createdDate` | timestamp | body |  | The date that the intent was created. |
| `version` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the intent. |
| `checksum` | string | body |  | Checksum of the intent. |
| `kendraConfiguration` | [KendraConfiguration](shapes-1.md#kendraconfiguration) | body |  | Configuration information, if any, to connect to an Amazon Kendra index with the `AMAZON.KendraSearchIntent` intent. |
| `inputContexts` | list<[InputContext](shapes-1.md#inputcontext)> | body | length 0..5 | An array of `InputContext` objects that lists the contexts that must be active for Amazon Lex to choose the intent in a conversation with the user. |
| `outputContexts` | list<[OutputContext](shapes-1.md#outputcontext)> | body | length 0..10 | An array of `OutputContext` objects that lists the contexts that the intent activates when the intent is fulfilled. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `GetIntent`, lines 4543-4683 of the model file, verbatim): To get a information about an intent

```json
          {
            "title": "To get a information about an intent",
            "documentation": "This example shows how to get information about an intent.",
            "input": {
              "name": "DocOrderPizza",
              "version": "$LATEST"
            },
            "output": {
              "confirmationPrompt": {
                "maxAttempts": 1,
                "messages": [
                  {
                    "content": "Should I order  your {Crust} crust {Type} pizza with {Sauce} sauce?",
                    "contentType": "PlainText"
                  }
                ]
              },
              "name": "DocOrderPizza",
              "checksum": "ca9bc13d-afc8-4706-bbaf-091f7a5935d6",
              "conclusionStatement": {
                "messages": [
                  {
                    "content": "All right, I ordered  you a {Crust} crust {Type} pizza with {Sauce} sauce.",
                    "contentType": "PlainText"
                  },
                  {
                    "content": "OK, your {Crust} crust {Type} pizza with {Sauce} sauce is on the way.",
                    "contentType": "PlainText"
                  }
                ],
                "responseCard": "foo"
              },
              "version": "$LATEST",
              "rejectionStatement": {
                "messages": [
                  {
                    "content": "Ok, I'll cancel your order.",
                    "contentType": "PlainText"
                  },
                  {
                    "content": "I cancelled your order.",
                    "contentType": "PlainText"
                  }
                ]
              },
              "createdDate": 1494359783.453,
              "lastUpdatedDate": 1494359783.453,
              "sampleUtterances": [
                "Order me a pizza.",
                "Order me a {Type} pizza.",
                "I want a {Crust} crust {Type} pizza",
                "I want a {Crust} crust {Type} pizza with {Sauce} sauce."
              ],
              "slots": [
                {
                  "slotType": "DocPizzaType",
                  "name": "Type",
                  "slotConstraint": "Required",
                  "valueElicitationPrompt": {
                    "maxAttempts": 1,
                    "messages": [
                      {
                        "content": "What type of pizza would you like?",
                        "contentType": "PlainText"
                      },
                      {
                        "content": "Vegie or cheese pizza?",
                        "contentType": "PlainText"
                      },
                      {
                        "content": "I can get you a vegie or a cheese pizza.",
                        "contentType": "PlainText"
                      }
                    ]
                  },
                  "priority": 1,
                  "slotTypeVersion": "$LATEST",
                  "sampleUtterances": [
                    "Get me a {Type} pizza.",
                    "A {Type} pizza please.",
                    "I'd like a {Type} pizza."
                  ],
                  "description": "The type of pizza to order."
                },
                {
                  "slotType": "DocPizzaCrustType",
                  "name": "Crust",
                  "slotConstraint": "Required",
                  "valueElicitationPrompt": {
                    "maxAttempts": 1,
                    "messages": [
                      {
                        "content": "What type of crust would you like?",
                        "contentType": "PlainText"
                      },
                      {
                        "content": "Thick or thin crust?",
                        "contentType": "PlainText"
                      }
                    ]
                  },
                  "priority": 2,
                  "slotTypeVersion": "$LATEST",
                  "sampleUtterances": [
                    "Make it a {Crust} crust.",
                    "I'd like a {Crust} crust."
                  ],
                  "description": "The type of pizza crust to order."
                },
                {
                  "slotType": "DocPizzaSauceType",
                  "name": "Sauce",
                  "slotConstraint": "Required",
                  "valueElicitationPrompt": {
                    "maxAttempts": 1,
                    "messages": [
                      {
                        "content": "White or red sauce?",
                        "contentType": "PlainText"
                      },
                      {
                        "content": "Garlic or tomato sauce?",
                        "contentType": "PlainText"
                      }
                    ]
                  },
                  "priority": 3,
                  "slotTypeVersion": "$LATEST",
                  "sampleUtterances": [
                    "Make it {Sauce} sauce.",
                    "I'd like {Sauce} sauce."
                  ],
                  "description": "The type of sauce to use on the pizza."
                }
              ],
              "fulfillmentActivity": {
                "type": "ReturnIntent"
              },
              "description": "Order a pizza from a local pizzeria."
            }
          }
```

### `GetIntentVersions`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Gets information about all of the versions of an intent.<br>The `GetIntentVersions` operation returns an `IntentMetadata` object for each version of an intent. For example, if an intent has three numbered versions, the `GetIntentVersions` operation returns four `IntentMetadata` objects in the response, one for each numbered version and one for the `$LATEST` version.<br>The `GetIntentVersions` operation always returns at least one version, the `$LATEST` version.<br>This operation requires permissions for the `lex:GetIntentVersions` action.
- HTTP: `GET /intents/{name}/versions` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_intent_versions` (client `lex-models`)
- IAM actions: `lex:GetIntentVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetIntentVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the intent for which versions should be returned. |
| `nextToken` | string | query `nextToken` | no |  | A pagination token for fetching the next page of intent versions. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of versions, specify the pagination token in the next request. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of intent versions to return in the response. The default is 10. |

Response (`GetIntentVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `intents` | list<[IntentMetadata](shapes-1.md#intentmetadata)> | body |  | An array of `IntentMetadata` objects, one for each numbered version of the intent plus one for the `$LATEST` version. |
| `nextToken` | string | body |  | A pagination token for fetching the next page of intent versions. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of versions, specify the pagination token in the next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetIntents`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Returns intent information as follows:<br>- If you specify the `nameContains` field, returns the `$LATEST` version of all intents that contain the specified string.<br>- If you don't specify the `nameContains` field, returns information about the `$LATEST` version of all intents.<br>The operation requires permission for the `lex:GetIntents` action.
- HTTP: `GET /intents` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_intents` (client `lex-models`)
- IAM actions: `lex:GetIntents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetIntentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | A pagination token that fetches the next page of intents. If the response to this API call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of intents, specify the pagination token in the next request. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of intents to return in the response. The default is 10. |
| `nameContains` | string | query `nameContains` | no | length 1..100; pattern `^([A-Za-z]_?)+$` | Substring to match in intent names. An intent will be returned if any part of its name matches the substring. For example, "xyz" matches both "xyzabc" and "abcxyz." |

Response (`GetIntentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `intents` | list<[IntentMetadata](shapes-1.md#intentmetadata)> | body |  | An array of `Intent` objects. For more information, see PutBot. |
| `nextToken` | string | body |  | If the response is truncated, the response includes a pagination token that you can specify in your next request to fetch the next page of intents. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `GetIntents`, lines 4967-4985 of the model file, verbatim): To get a list of intents

```json
          {
            "title": "To get a list of intents",
            "documentation": "This example shows how to get a list of all of the intents in your account.",
            "input": {
              "nextToken": "",
              "maxResults": 10
            },
            "output": {
              "intents": [
                {
                  "version": "$LATEST",
                  "createdDate": 1494359783.453,
                  "name": "DocOrderPizza",
                  "lastUpdatedDate": 1494359783.453,
                  "description": "Order a pizza from a local pizzeria."
                }
              ]
            }
          }
```

### `GetMigration`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Provides details about an ongoing or complete migration from an Amazon Lex V1 bot to an Amazon Lex V2 bot. Use this operation to view the migration alerts and warnings related to the migration.
- HTTP: `GET /migrations/{migrationId}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_migration` (client `lex-models`)
- IAM actions: `lex:GetMigration`

Request (`GetMigrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `migrationId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the migration to view. The `migrationID` is returned by the operation. |

Response (`GetMigrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `migrationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the migration. This is the same as the identifier used when calling the `GetMigration` operation. |
| `v1BotName` | string | body | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the Amazon Lex V1 bot migrated to Amazon Lex V2. |
| `v1BotVersion` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the Amazon Lex V1 bot migrated to Amazon Lex V2. |
| `v1BotLocale` | [Locale](shapes-1.md#locale) | body |  | The locale of the Amazon Lex V1 bot migrated to Amazon Lex V2. |
| `v2BotId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the Amazon Lex V2 bot that the Amazon Lex V1 is being migrated to. |
| `v2BotRole` | string | body | length 20..2048; pattern `^arn:[\w\-]+:iam::[\d]{12}:role/.+$` | The IAM role that Amazon Lex uses to run the Amazon Lex V2 bot. |
| `migrationStatus` | [MigrationStatus](shapes-1.md#migrationstatus) | body |  | Indicates the status of the migration. When the status is `COMPLETE` the migration is finished and the bot is available in Amazon Lex V2. There may be alerts and warnings that need to be resolved to complete the migration. |
| `migrationStrategy` | [MigrationStrategy](shapes-1.md#migrationstrategy) | body |  | The strategy used to conduct the migration.<br>- `CREATE_NEW` - Creates a new Amazon Lex V2 bot and migrates the Amazon Lex V1 bot to the new bot.<br>- `UPDATE_EXISTING` - Overwrites the existing Amazon Lex V2 bot metadata and the locale being migrated. It doesn't change any other locales in the Amazon Lex V2 bot. If the locale doesn't exist, a new locale is created in the Amazon Lex V2 bot. |
| `migrationTimestamp` | timestamp | body |  | The date and time that the migration started. |
| `alerts` | list<[MigrationAlert](shapes-1.md#migrationalert)> | body |  | A list of alerts and warnings that indicate issues with the migration for the Amazon Lex V1 bot to Amazon Lex V2. You receive a warning when an Amazon Lex V1 feature has a different implementation if Amazon Lex V2.<br>For more information, see [Migrating a bot](https://docs.aws.amazon.com/lexv2/latest/dg/migrate.html) in the Amazon Lex V2 developer guide. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetMigrations`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Gets a list of migrations between Amazon Lex V1 and Amazon Lex V2.
- HTTP: `GET /migrations` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_migrations` (client `lex-models`)
- IAM actions: `lex:GetMigrations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetMigrationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sortByAttribute` | [MigrationSortAttribute](shapes-1.md#migrationsortattribute) | query `sortByAttribute` | no |  | The field to sort the list of migrations by. You can sort by the Amazon Lex V1 bot name or the date and time that the migration was started. |
| `sortByOrder` | [SortOrder](shapes-1.md#sortorder) | query `sortByOrder` | no |  | The order so sort the list. |
| `v1BotNameContains` | string | query `v1BotNameContains` | no | length 2..50; pattern `^([A-Za-z]_?)+$` | Filters the list to contain only bots whose name contains the specified string. The string is matched anywhere in bot name. |
| `migrationStatusEquals` | [MigrationStatus](shapes-1.md#migrationstatus) | query `migrationStatusEquals` | no |  | Filters the list to contain only migrations in the specified state. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of migrations to return in the response. The default is 10. |
| `nextToken` | string | query `nextToken` | no |  | A pagination token that fetches the next page of migrations. If the response to this operation is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of migrations, specify the pagination token in the request. |

Response (`GetMigrationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `migrationSummaries` | list<[MigrationSummary](shapes-1.md#migrationsummary)> | body |  | An array of summaries for migrations from Amazon Lex V1 to Amazon Lex V2. To see details of the migration, use the `migrationId` from the summary in a call to the operation. |
| `nextToken` | string | body |  | If the response is truncated, it includes a pagination token that you can specify in your next request to fetch the next page of migrations. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetSlotType`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Returns information about a specific version of a slot type. In addition to specifying the slot type name, you must specify the slot type version.<br>This operation requires permissions for the `lex:GetSlotType` action.
- HTTP: `GET /slottypes/{name}/versions/{version}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_slot_type` (client `lex-models`)
- IAM actions: `lex:GetSlotType`

Request (`GetSlotTypeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the slot type. The name is case sensitive. |
| `version` | string | uri | yes | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the slot type. |

Response (`GetSlotTypeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the slot type. |
| `description` | string | body | length 0..200 | A description of the slot type. |
| `enumerationValues` | list<[EnumerationValue](shapes-1.md#enumerationvalue)> | body | length 0..10000 | A list of `EnumerationValue` objects that defines the values that the slot type can take. |
| `lastUpdatedDate` | timestamp | body |  | The date that the slot type was updated. When you create a resource, the creation date and last update date are the same. |
| `createdDate` | timestamp | body |  | The date that the slot type was created. |
| `version` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the slot type. |
| `checksum` | string | body |  | Checksum of the `$LATEST` version of the slot type. |
| `valueSelectionStrategy` | [SlotValueSelectionStrategy](shapes-1.md#slotvalueselectionstrategy) | body |  | The strategy that Amazon Lex uses to determine the value of the slot. For more information, see PutSlotType. |
| `parentSlotTypeSignature` | string | body | length 1..100; pattern `^((AMAZON\.)_?\|[A-Za-z]_?)+$` | The built-in slot type used as a parent for the slot type. |
| `slotTypeConfigurations` | list<[SlotTypeConfiguration](shapes-1.md#slottypeconfiguration)> | body | length 0..10 | Configuration information that extends the parent built-in slot type. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `GetSlotType`, lines 5327-5350 of the model file, verbatim): To get information about a slot type

```json
          {
            "title": "To get information about a slot type",
            "documentation": "This example shows how to get information about a slot type.",
            "input": {
              "name": "DocPizzaCrustType",
              "version": "$LATEST"
            },
            "output": {
              "enumerationValues": [
                {
                  "value": "thick"
                },
                {
                  "value": "thin"
                }
              ],
              "name": "DocPizzaCrustType",
              "checksum": "210b3d5a-90a3-4b22-ac7e-f50c2c71095f",
              "version": "$LATEST",
              "lastUpdatedDate": 1494359274.403,
              "createdDate": 1494359274.403,
              "description": "Available crust types"
            }
          }
```

### `GetSlotTypeVersions`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Gets information about all versions of a slot type.<br>The `GetSlotTypeVersions` operation returns a `SlotTypeMetadata` object for each version of a slot type. For example, if a slot type has three numbered versions, the `GetSlotTypeVersions` operation returns four `SlotTypeMetadata` objects in the response, one for each numbered version and one for the `$LATEST` version.<br>The `GetSlotTypeVersions` operation always returns at least one version, the `$LATEST` version.<br>This operation requires permissions for the `lex:GetSlotTypeVersions` action.
- HTTP: `GET /slottypes/{name}/versions` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_slot_type_versions` (client `lex-models`)
- IAM actions: `lex:GetSlotTypeVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetSlotTypeVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the slot type for which versions should be returned. |
| `nextToken` | string | query `nextToken` | no |  | A pagination token for fetching the next page of slot type versions. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of versions, specify the pagination token in the next request. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of slot type versions to return in the response. The default is 10. |

Response (`GetSlotTypeVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `slotTypes` | list<[SlotTypeMetadata](shapes-1.md#slottypemetadata)> | body |  | An array of `SlotTypeMetadata` objects, one for each numbered version of the slot type plus one for the `$LATEST` version. |
| `nextToken` | string | body |  | A pagination token for fetching the next page of slot type versions. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of versions, specify the pagination token in the next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetSlotTypes`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Returns slot type information as follows:<br>- If you specify the `nameContains` field, returns the `$LATEST` version of all slot types that contain the specified string.<br>- If you don't specify the `nameContains` field, returns information about the `$LATEST` version of all slot types.<br>The operation requires permission for the `lex:GetSlotTypes` action.
- HTTP: `GET /slottypes` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_slot_types` (client `lex-models`)
- IAM actions: `lex:GetSlotTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetSlotTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | A pagination token that fetches the next page of slot types. If the response to this API call is truncated, Amazon Lex returns a pagination token in the response. To fetch next page of slot types, specify the pagination token in the next request. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of slot types to return in the response. The default is 10. |
| `nameContains` | string | query `nameContains` | no | length 1..100; pattern `^([A-Za-z]_?)+$` | Substring to match in slot type names. A slot type will be returned if any part of its name matches the substring. For example, "xyz" matches both "xyzabc" and "abcxyz." |

Response (`GetSlotTypesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `slotTypes` | list<[SlotTypeMetadata](shapes-1.md#slottypemetadata)> | body |  | An array of objects, one for each slot type, that provides information such as the name of the slot type, the version, and a description. |
| `nextToken` | string | body |  | If the response is truncated, it includes a pagination token that you can specify in your next request to fetch the next page of slot types. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `GetSlotTypes`, lines 5586-5618 of the model file, verbatim): To get a list of slot types

```json
          {
            "title": "To get a list of slot types",
            "documentation": "This example shows how to get a list of all of the slot types in your account.",
            "input": {
              "nextToken": "",
              "maxResults": 10
            },
            "output": {
              "slotTypes": [
                {
                  "version": "$LATEST",
                  "createdDate": 1494359274.403,
                  "name": "DocPizzaCrustType",
                  "lastUpdatedDate": 1494359274.403,
                  "description": "Available crust types"
                },
                {
                  "version": "$LATEST",
                  "createdDate": 1494356442.23,
                  "name": "DocPizzaSauceType",
                  "lastUpdatedDate": 1494356442.23,
                  "description": "Available pizza sauces"
                },
                {
                  "version": "$LATEST",
                  "createdDate": 1494359198.656,
                  "name": "DocPizzaType",
                  "lastUpdatedDate": 1494359198.656,
                  "description": "Available pizzas"
                }
              ]
            }
          }
```

### `GetUtterancesView`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Use the `GetUtterancesView` operation to get information about the utterances that your users have made to your bot. You can use this list to tune the utterances that your bot responds to.<br>For example, say that you have created a bot to order flowers. After your users have used your bot for a while, use the `GetUtterancesView` operation to see the requests that they have made and whether they have been successful. You might find that the utterance "I want flowers" is not being recognized. You could add this utterance to the `OrderFlowers` intent so that your bot recognizes that utterance.<br>After you publish a new version of a bot, you can get information about the old version and the new so that you can compare the performance across the two versions.<br>Utterance statistics are generated once a day. Data is available for the last 15 days. You can request information for up to 5 versions of your bot in each request. Amazon Lex returns the most frequent utterances received by the bot in the last 15 days. The response contains information about a maximum of 100 utterances for each version.<br>If you set `childDirected` field to true when you created your bot, if you are using slot obfuscation with one or more slots, or if you opted out of participating in improving Amazon Lex, utterances are not available.<br>This operation requires permissions for the `lex:GetUtterancesView` action.
- HTTP: `GET /bots/{botName}/utterances?view=aggregation` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_utterances_view` (client `lex-models`)
- IAM actions: `lex:GetUtterancesView`

Request (`GetUtterancesViewRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botName` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot for which utterance information should be returned. |
| `botVersions` | list<string> | query `bot_versions` | yes | length 1..5 | An array of bot versions for which utterance information should be returned. The limit is 5 versions per request. |
| `statusType` | [StatusType](shapes-1.md#statustype) | query `status_type` | yes |  | To return utterances that were recognized and handled, use `Detected`. To return utterances that were not recognized, use `Missed`. |

Response (`GetUtterancesViewResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botName` | string | body | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot for which utterance information was returned. |
| `utterances` | list<[UtteranceList](shapes-1.md#utterancelist)> | body |  | An array of UtteranceList objects, each containing a list of UtteranceData objects describing the utterances that were processed by your bot. The response contains a maximum of 100 `UtteranceData` objects for each version. Amazon Lex returns the most frequent utterances received by the bot in the last 15 days. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListTagsForResource`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Gets a list of tags associated with the specified resource. Only bots, bot aliases, and bot channels can have tags associated with them.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_tags_for_resource` (client `lex-models`)
- IAM actions: `lex:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to get a list of tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | The tags associated with a resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `PutBot`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Creates an Amazon Lex conversational bot or replaces an existing bot. When you create or update a bot you are only required to specify a name, a locale, and whether the bot is directed toward children under age 13. You can use this to add intents later, or to remove intents from an existing bot. When you create a bot with the minimum information, the bot is created or updated but Amazon Lex returns the  response `FAILED`. You can build the bot after you add one or more intents. For more information about Amazon Lex bots, see how-it-works.<br>If you specify the name of an existing bot, the fields in the request replace the existing values in the `$LATEST` version of the bot. Amazon Lex removes any fields that you don't provide values for in the request, except for the `idleTTLInSeconds` and `privacySettings` fields, which are set to their default values. If you don't specify values for required fields, Amazon Lex throws an exception.<br>This operation requires permissions for the `lex:PutBot` action. For more information, see security-iam.
- HTTP: `PUT /bots/{name}/versions/$LATEST` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `put_bot` (client `lex-models`)
- IAM actions: `lex:PutBot`

Request (`PutBotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot. The name is not case sensitive. |
| `description` | string | body | no | length 0..200 | A description of the bot. |
| `intents` | list<[Intent](shapes-1.md#intent)> | body | no |  | An array of `Intent` objects. Each intent represents a command that a user can express. For example, a pizza ordering bot might support an OrderPizza intent. For more information, see how-it-works. |
| `enableModelImprovements` | boolean | body | no |  | Set to `true` to enable access to natural language understanding improvements.<br>When you set the `enableModelImprovements` parameter to `true` you can use the `nluIntentConfidenceThreshold` parameter to configure confidence scores. For more information, see [Confidence Scores](https://docs.aws.amazon.com/lex/latest/dg/confidence-scores.html).<br>You can only set the `enableModelImprovements` parameter in certain Regions. If you set the parameter to `true`, your bot has access to accuracy improvements.<br>The Regions where you can set the `enableModelImprovements` parameter to `true` are:<br>- US East (N. Virginia) (us-east-1)<br>- US West (Oregon) (us-west-2)<br>- Asia Pacific (Sydney) (ap-southeast-2)<br>- EU (Ireland) (eu-west-1)<br>In other Regions, the `enableModelImprovements` parameter is set to `true` by default. In these Regions setting the parameter to `false` throws a `ValidationException` exception. |
| `nluIntentConfidenceThreshold` | double | body | no | range 0..1 | Determines the threshold where Amazon Lex will insert the `AMAZON.FallbackIntent`, `AMAZON.KendraSearchIntent`, or both when returning alternative intents in a [PostContent](https://docs.aws.amazon.com/lex/latest/dg/API_runtime_PostContent.html) or [PostText](https://docs.aws.amazon.com/lex/latest/dg/API_runtime_PostText.html) response. `AMAZON.FallbackIntent` and `AMAZON.KendraSearchIntent` are only inserted if they are configured for the bot.<br>You must set the `enableModelImprovements` parameter to `true` to use confidence scores in the following regions.<br>- US East (N. Virginia) (us-east-1)<br>- US West (Oregon) (us-west-2)<br>- Asia Pacific (Sydney) (ap-southeast-2)<br>- EU (Ireland) (eu-west-1)<br>In other Regions, the `enableModelImprovements` parameter is set to `true` by default.<br>For example, suppose a bot is configured with the confidence threshold of 0.80 and the `AMAZON.FallbackIntent`. Amazon Lex returns three alternative intents with the following confidence scores: IntentA (0.70), IntentB (0.60), IntentC (0.50). The response from the `PostText` operation would be:<br>- AMAZON.FallbackIntent<br>- IntentA<br>- IntentB<br>- IntentC |
| `clarificationPrompt` | [Prompt](shapes-1.md#prompt) | body | no |  | When Amazon Lex doesn't understand the user's intent, it uses this message to get clarification. To specify how many times Amazon Lex should repeat the clarification prompt, use the `maxAttempts` field. If Amazon Lex still doesn't understand, it sends the message in the `abortStatement` field.<br>When you create a clarification prompt, make sure that it suggests the correct response from the user. for example, for a bot that orders pizza and drinks, you might create this clarification prompt: "What would you like to do? You can say 'Order a pizza' or 'Order a drink.'"<br>If you have defined a fallback intent, it will be invoked if the clarification prompt is repeated the number of times defined in the `maxAttempts` field. For more information, see [AMAZON.FallbackIntent](https://docs.aws.amazon.com/lex/latest/dg/built-in-intent-fallback.html).<br>If you don't define a clarification prompt, at runtime Amazon Lex will return a 400 Bad Request exception in three cases:<br>- Follow-up prompt - When the user responds to a follow-up prompt but does not provide an intent. For example, in response to a follow-up prompt that says "Would you like anything else today?" the user says "Yes." Amazon Lex will return a 400 Bad Request exception because it does not have a clarification prompt to send to the user to get an intent.<br>- Lambda function - When using a Lambda function, you return an `ElicitIntent` dialog type. Since Amazon Lex does not have a clarification prompt to get an intent from the user, it returns a 400 Bad Request exception.<br>- PutSession operation - When using the `PutSession` operation, you send an `ElicitIntent` dialog type. Since Amazon Lex does not have a clarification prompt to get an intent from the user, it returns a 400 Bad Request exception. |
| `abortStatement` | [Statement](shapes-1.md#statement) | body | no |  | When Amazon Lex can't understand the user's input in context, it tries to elicit the information a few times. After that, Amazon Lex sends the message defined in `abortStatement` to the user, and then cancels the conversation. To set the number of retries, use the `valueElicitationPrompt` field for the slot type.<br>For example, in a pizza ordering bot, Amazon Lex might ask a user "What type of crust would you like?" If the user's response is not one of the expected responses (for example, "thin crust, "deep dish," etc.), Amazon Lex tries to elicit a correct response a few more times.<br>For example, in a pizza ordering application, `OrderPizza` might be one of the intents. This intent might require the `CrustType` slot. You specify the `valueElicitationPrompt` field when you create the `CrustType` slot.<br>If you have defined a fallback intent the cancel statement will not be sent to the user, the fallback intent is used instead. For more information, see [AMAZON.FallbackIntent](https://docs.aws.amazon.com/lex/latest/dg/built-in-intent-fallback.html). |
| `idleSessionTTLInSeconds` | integer | body | no | range 60..86400 | The maximum time in seconds that Amazon Lex retains the data gathered in a conversation.<br>A user interaction session remains active for the amount of time specified. If no conversation occurs during this time, the session expires and Amazon Lex deletes any data provided before the timeout.<br>For example, suppose that a user chooses the OrderPizza intent, but gets sidetracked halfway through placing an order. If the user doesn't complete the order within the specified time, Amazon Lex discards the slot information that it gathered, and the user must start over.<br>If you don't include the `idleSessionTTLInSeconds` element in a `PutBot` operation request, Amazon Lex uses the default value. This is also true if the request replaces an existing bot.<br>The default is 300 seconds (5 minutes). |
| `voiceId` | string | body | no |  | The Amazon Polly voice ID that you want Amazon Lex to use for voice interactions with the user. The locale configured for the voice must match the locale of the bot. For more information, see [Voices in Amazon Polly](https://docs.aws.amazon.com/polly/latest/dg/voicelist.html) in the Amazon Polly Developer Guide. |
| `checksum` | string | body | no |  | Identifies a specific revision of the `$LATEST` version.<br>When you create a new bot, leave the `checksum` field blank. If you specify a checksum you get a `BadRequestException` exception.<br>When you want to update a bot, set the `checksum` field to the checksum of the most recent revision of the `$LATEST` version. If you don't specify the `checksum` field, or if the checksum does not match the `$LATEST` version, you get a `PreconditionFailedException` exception. |
| `processBehavior` | [ProcessBehavior](shapes-1.md#processbehavior) | body | no |  | If you set the `processBehavior` element to `BUILD`, Amazon Lex builds the bot so that it can be run. If you set the element to `SAVE` Amazon Lex saves the bot, but doesn't build it.<br>If you don't specify this value, the default value is `BUILD`. |
| `locale` | [Locale](shapes-1.md#locale) | body | yes |  | Specifies the target locale for the bot. Any intent used in the bot must be compatible with the locale of the bot.<br>The default is `en-US`. |
| `childDirected` | boolean | body | yes |  | For each Amazon Lex bot created with the Amazon Lex Model Building Service, you must specify whether your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to the Children's Online Privacy Protection Act (COPPA) by specifying `true` or `false` in the `childDirected` field. By specifying `true` in the `childDirected` field, you confirm that your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA. By specifying `false` in the `childDirected` field, you confirm that your use of Amazon Lex is not related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA. You may not specify a default value for the `childDirected` field that does not accurately reflect whether your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA.<br>If your use of Amazon Lex relates to a website, program, or other application that is directed in whole or in part, to children under age 13, you must obtain any required verifiable parental consent under COPPA. For information regarding the use of Amazon Lex in connection with websites, programs, or other applications that are directed or targeted, in whole or in part, to children under age 13, see the [Amazon Lex FAQ.](https://aws.amazon.com/lex/faqs#data-security) |
| `detectSentiment` | boolean | body | no |  | When set to `true` user utterances are sent to Amazon Comprehend for sentiment analysis. If you don't specify `detectSentiment`, the default is `false`. |
| `createVersion` | boolean | body | no |  | When set to `true` a new numbered version of the bot is created. This is the same as calling the `CreateBotVersion` operation. If you don't specify `createVersion`, the default is `false`. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | A list of tags to add to the bot. You can only add tags when you create a bot, you can't use the `PutBot` operation to update the tags on a bot. To update tags, use the `TagResource` operation. |

Response (`PutBotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot. |
| `description` | string | body | length 0..200 | A description of the bot. |
| `intents` | list<[Intent](shapes-1.md#intent)> | body |  | An array of `Intent` objects. For more information, see PutBot. |
| `enableModelImprovements` | boolean | body |  | Indicates whether the bot uses accuracy improvements. `true` indicates that the bot is using the improvements, otherwise, `false`. |
| `nluIntentConfidenceThreshold` | double | body | range 0..1 | The score that determines where Amazon Lex inserts the `AMAZON.FallbackIntent`, `AMAZON.KendraSearchIntent`, or both when returning alternative intents in a [PostContent](https://docs.aws.amazon.com/lex/latest/dg/API_runtime_PostContent.html) or [PostText](https://docs.aws.amazon.com/lex/latest/dg/API_runtime_PostText.html) response. `AMAZON.FallbackIntent` is inserted if the confidence score for all intents is below this value. `AMAZON.KendraSearchIntent` is only inserted if it is configured for the bot. |
| `clarificationPrompt` | [Prompt](shapes-1.md#prompt) | body |  | The prompts that Amazon Lex uses when it doesn't understand the user's intent. For more information, see PutBot. |
| `abortStatement` | [Statement](shapes-1.md#statement) | body |  | The message that Amazon Lex uses to cancel a conversation. For more information, see PutBot. |
| `status` | [Status](shapes-1.md#status) | body |  | When you send a request to create a bot with `processBehavior` set to `BUILD`, Amazon Lex sets the `status` response element to `BUILDING`.<br>In the `READY_BASIC_TESTING` state you can test the bot with user inputs that exactly match the utterances configured for the bot's intents and values in the slot types.<br>If Amazon Lex can't build the bot, Amazon Lex sets `status` to `FAILED`. Amazon Lex returns the reason for the failure in the `failureReason` response element.<br>When you set `processBehavior` to `SAVE`, Amazon Lex sets the status code to `NOT BUILT`.<br>When the bot is in the `READY` state you can test and publish the bot. |
| `failureReason` | string | body |  | If `status` is `FAILED`, Amazon Lex provides the reason that it failed to build the bot. |
| `lastUpdatedDate` | timestamp | body |  | The date that the bot was updated. When you create a resource, the creation date and last updated date are the same. |
| `createdDate` | timestamp | body |  | The date that the bot was created. |
| `idleSessionTTLInSeconds` | integer | body | range 60..86400 | The maximum length of time that Amazon Lex retains the data gathered in a conversation. For more information, see PutBot. |
| `voiceId` | string | body |  | The Amazon Polly voice ID that Amazon Lex uses for voice interaction with the user. For more information, see PutBot. |
| `checksum` | string | body |  | Checksum of the bot that you created. |
| `version` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the bot. For a new bot, the version is always `$LATEST`. |
| `locale` | [Locale](shapes-1.md#locale) | body |  | The target locale for the bot. |
| `childDirected` | boolean | body |  | For each Amazon Lex bot created with the Amazon Lex Model Building Service, you must specify whether your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to the Children's Online Privacy Protection Act (COPPA) by specifying `true` or `false` in the `childDirected` field. By specifying `true` in the `childDirected` field, you confirm that your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA. By specifying `false` in the `childDirected` field, you confirm that your use of Amazon Lex is not related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA. You may not specify a default value for the `childDirected` field that does not accurately reflect whether your use of Amazon Lex is related to a website, program, or other application that is directed or targeted, in whole or in part, to children under age 13 and subject to COPPA.<br>If your use of Amazon Lex relates to a website, program, or other application that is directed in whole or in part, to children under age 13, you must obtain any required verifiable parental consent under COPPA. For information regarding the use of Amazon Lex in connection with websites, programs, or other applications that are directed or targeted, in whole or in part, to children under age 13, see the [Amazon Lex FAQ.](https://aws.amazon.com/lex/faqs#data-security) |
| `createVersion` | boolean | body |  | `True` if a new version of the bot was created. If the `createVersion` field was not specified in the request, the `createVersion` field is set to false in the response. |
| `detectSentiment` | boolean | body |  | `true` if the bot is configured to send user utterances to Amazon Comprehend for sentiment analysis. If the `detectSentiment` field was not specified in the request, the `detectSentiment` field is `false` in the response. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | A list of tags associated with the bot. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PreconditionFailedException`](shapes-1.md#preconditionfailedexception)

Example from the model (`smithy.api#examples` of `PutBot`, lines 6818-6903 of the model file, verbatim): To create a bot

```json
          {
            "title": "To create a bot",
            "documentation": "This example shows how to create a bot for ordering pizzas.",
            "input": {
              "name": "DocOrderPizzaBot",
              "description": "Orders a pizza from a local pizzeria.",
              "intents": [
                {
                  "intentName": "DocOrderPizza",
                  "intentVersion": "$LATEST"
                }
              ],
              "clarificationPrompt": {
                "messages": [
                  {
                    "contentType": "PlainText",
                    "content": "I'm sorry, I didn't hear that. Can you repeat what you just said?"
                  },
                  {
                    "contentType": "PlainText",
                    "content": "Can you say that again?"
                  }
                ],
                "maxAttempts": 1
              },
              "abortStatement": {
                "messages": [
                  {
                    "contentType": "PlainText",
                    "content": "I don't understand. Can you try again?"
                  },
                  {
                    "contentType": "PlainText",
                    "content": "I'm sorry, I don't understand."
                  }
                ]
              },
              "idleSessionTTLInSeconds": 300,
              "processBehavior": "SAVE",
              "locale": "en-US",
              "childDirected": true
            },
            "output": {
              "status": "NOT_BUILT",
              "intents": [
                {
                  "intentVersion": "$LATEST",
                  "intentName": "DocOrderPizza"
                }
              ],
              "name": "DocOrderPizzaBot",
              "locale": "en-US",
              "checksum": "20172ee3-fa06-49b2-bbc5-667c090303e9",
              "abortStatement": {
                "messages": [
                  {
                    "content": "I don't understand. Can you try again?",
                    "contentType": "PlainText"
                  },
                  {
                    "content": "I'm sorry, I don't understand.",
                    "contentType": "PlainText"
                  }
                ]
              },
              "version": "$LATEST",
              "lastUpdatedDate": 1494360160.133,
              "createdDate": 1494360160.133,
              "clarificationPrompt": {
                "maxAttempts": 1,
                "messages": [
                  {
                    "content": "I'm sorry, I didn't hear that. Can you repeate what you just said?",
                    "contentType": "PlainText"
                  },
                  {
                    "content": "Can you say that again?",
                    "contentType": "PlainText"
                  }
                ]
              },
              "childDirected": true,
              "idleSessionTTLInSeconds": 300,
              "description": "Orders a pizza from a local pizzeria."
            }
          }
```

### `PutBotAlias`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Creates an alias for the specified version of the bot or replaces an alias for the specified bot. To change the version of the bot that the alias points to, replace the alias. For more information about aliases, see versioning-aliases.<br>This operation requires permissions for the `lex:PutBotAlias` action.
- HTTP: `PUT /bots/{botName}/aliases/{name}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `put_bot_alias` (client `lex-models`)
- IAM actions: `lex:PutBotAlias`, `lex:TagResource`

Request (`PutBotAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the alias. The name is not case sensitive. |
| `description` | string | body | no | length 0..200 | A description of the alias. |
| `botVersion` | string | body | yes | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the bot. |
| `botName` | string | uri | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot. |
| `checksum` | string | body | no |  | Identifies a specific revision of the `$LATEST` version.<br>When you create a new bot alias, leave the `checksum` field blank. If you specify a checksum you get a `BadRequestException` exception.<br>When you want to update a bot alias, set the `checksum` field to the checksum of the most recent revision of the `$LATEST` version. If you don't specify the `checksum` field, or if the checksum does not match the `$LATEST` version, you get a `PreconditionFailedException` exception. |
| `conversationLogs` | [ConversationLogsRequest](shapes-1.md#conversationlogsrequest) | body | no |  | Settings for conversation logs for the alias. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | A list of tags to add to the bot alias. You can only add tags when you create an alias, you can't use the `PutBotAlias` operation to update the tags on a bot alias. To update tags, use the `TagResource` operation. |

Response (`PutBotAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the alias. |
| `description` | string | body | length 0..200 | A description of the alias. |
| `botVersion` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the bot that the alias points to. |
| `botName` | string | body | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the bot that the alias points to. |
| `lastUpdatedDate` | timestamp | body |  | The date that the bot alias was updated. When you create a resource, the creation date and the last updated date are the same. |
| `createdDate` | timestamp | body |  | The date that the bot alias was created. |
| `checksum` | string | body |  | The checksum for the current version of the alias. |
| `conversationLogs` | [ConversationLogsResponse](shapes-1.md#conversationlogsresponse) | body |  | The settings that determine how Amazon Lex uses conversation logs for the alias. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | A list of tags associated with a bot. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PreconditionFailedException`](shapes-1.md#preconditionfailedexception)

## Notes

- End of support: every operation of this model is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08"). The Amazon Connect Customer Administrator Guide page "Add an Amazon Lex bot to Connect Customer" (https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html, retrieved 2026-12-17) states "On September 15, 2025, AWS will discontinue support for Amazon Lex V1. After September 15, 2025, you will no longer be able to access the Amazon Lex V1 console or Amazon Lex V1 resources." Amazon Lex V2 is the separate models `lex-models-v2` (Amazon Lex Model Building V2) and `lex-runtime-v2` (Amazon Lex Runtime V2).
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-model-building-service/service/2017-04-19/lex-model-building-service-2017-04-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `CreateBotVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `CreateIntentVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `CreateSlotTypeVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `DeleteBot` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `DeleteBotAlias` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `DeleteBotChannelAssociation` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `DeleteBotVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `DeleteIntent` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `DeleteIntentVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `DeleteSlotType` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `DeleteSlotTypeVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `DeleteUtterances` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetBot` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetBotAlias` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetBotAliases` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetBotChannelAssociation` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetBotChannelAssociations` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetBotVersions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetBots` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetBuiltinIntent` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetBuiltinIntents` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetBuiltinSlotTypes` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetExport` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetImport` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetIntent` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetIntentVersions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetIntents` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetMigration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetMigrations` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetSlotType` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetSlotTypeVersions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetSlotTypes` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `GetUtterancesView` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `ListTagsForResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `PutBot` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `PutBotAlias` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out, together with actions of such an entry that are defined only in the actions table of another API's section of the reference. `DeleteBot`: the entry lists `lex:DeleteBot`, `lex:DeleteBotAlias`, `lex:DeleteBotChannel`, `lex:DeleteBotLocale`, `lex:DeleteBotVersion`, `lex:DeleteCustomVocabulary`, `lex:DeleteIntent`, `lex:DeleteResourcePolicy`, `lex:DeleteSlot`, `lex:DeleteSlotType`; the actions table links `lex:DeleteBotLocale` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DeleteBotLocale.html; `lex:DeleteCustomVocabulary` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DeleteCustomVocabulary.html; `lex:DeleteResourcePolicy` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DeleteResourcePolicy.html; `lex:DeleteSlot` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DeleteSlot.html, so those actions are not shown; `lex:DeleteBotChannel` has no entry in the actions table of the section Amazon Lex (the section whose entry lists `DeleteBot` for this API) and is defined only in the actions table of the section Amazon Lex V2 (linked to https://docs.aws.amazon.com/lexv2/latest/dg/deploying-messaging-platform.html), so it cannot be attributed to this API and is not shown; kept: `lex:DeleteBot`, `lex:DeleteBotAlias`, `lex:DeleteBotVersion`, `lex:DeleteIntent`, `lex:DeleteSlotType` | `DeleteBotAlias`: the entry lists `lex:DeleteBotAlias`, `lex:DeleteResourcePolicy`; the actions table links `lex:DeleteResourcePolicy` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DeleteResourcePolicy.html, so that action is not shown; kept: `lex:DeleteBotAlias`.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateIntentVersion`: `lex:CreateIntentVersion` (linked to https://docs.aws.amazon.com/lex/latest/dg/API_CreateIntentVersion.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lex-models/2017-04-19/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lex-models/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

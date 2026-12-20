---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qapps/service/2023-11-27/qapps-2023-11-27.json
---

# QApps data types (qapps)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `qapps`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qapps/service/2023-11-27/qapps-2023-11-27.json#L7463-L7476 (shape `User`, lines 7463-7476 of the model file, verbatim):

```json
    "com.amazonaws.qapps#User": {
      "type": "structure",
      "members": {
        "userId": {
          "target": "com.amazonaws.qapps#UserId",
          "traits": {
            "smithy.api#documentation": "<p>The unique identifier of a user.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A user of an Amazon Q App.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The client is not authorized to perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Action

- Kind: enum

| Value | Description |
|---|---|
| `read` |  |
| `write` |  |

### AppDefinition

- Kind: structure
- The definition of the Q App, specifying the cards and flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appDefinitionVersion` | string | yes |  | The version of the app definition schema or specification. |
| `cards` | list<[Card](shapes-1.md#card)> | yes | length ..20 | The cards that make up the Q App, such as text input, file upload, or query cards. |
| `canEdit` | boolean | no |  | A flag indicating whether the Q App's definition can be edited by the user. |

### AppDefinitionInput

- Kind: structure
- The input for defining an Q App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cards` | list<[CardInput](shapes-1.md#cardinput)> | yes | length ..20 | The cards that make up the Q App definition. |
| `initialPrompt` | string | no | length ..10000 | The initial prompt displayed when the Q App is started. |

### AppRequiredCapability

- Kind: enum

| Value | Description |
|---|---|
| `FileUpload` |  |
| `CreatorMode` |  |
| `RetrievalMode` |  |
| `PluginMode` |  |

### AppStatus

- Kind: enum

| Value | Description |
|---|---|
| `PUBLISHED` |  |
| `DRAFT` |  |
| `DELETED` |  |

### AttributeFilter

- Kind: structure
- The filter criteria used on responses based on document attributes or metadata fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `andAllFilters` | list<[AttributeFilter](shapes-1.md#attributefilter)> | no |  | Performs a logical `AND` operation on all supplied filters. |
| `orAllFilters` | list<[AttributeFilter](shapes-1.md#attributefilter)> | no |  | Performs a logical `OR` operation on all supplied filters. |
| `notFilter` | [AttributeFilter](shapes-1.md#attributefilter) | no |  | Performs a logical `NOT` operation on all supplied filters. |
| `equalsTo` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs an equals operation on two document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `dateValue`, `longValue`, `stringListValue` and `stringValue`. |
| `containsAll` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Returns `true` when a document contains all the specified document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `stringListValue`. |
| `containsAny` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Returns `true` when a document contains any of the specified document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `stringListValue`. |
| `greaterThan` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a greater than operation on two document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `dateValue` and `longValue`. |
| `greaterThanOrEquals` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a greater than or equals operation on two document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `dateValue` and `longValue`. |
| `lessThan` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a less than operation on two document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `dateValue` and `longValue`. |
| `lessThanOrEquals` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a less than or equals operation on two document attributes or metadata fields.Supported for the following [document attribute value type](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `dateValue` and `longValue`. |

### BatchCreateCategoryInputCategory

- Kind: structure
- The category object to be created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier to be associated with a category. If you don't include a value, the category is automatically assigned a unique identifier. |
| `title` | string | yes | length 1..30; pattern `^[a-zA-Z0-9_]+( [a-zA-Z0-9_]+)*$` | The name of the category. |
| `color` | string | no | length 4..7; pattern `^#([A-Fa-f0-9]{3}\|[A-Fa-f0-9]{6})$` | The color to be associated with a category. The color must be a hexadecimal value of either 3 or 6 digits. |

### Card

- Kind: union
- A card representing a component or step in an Amazon Q App's flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textInput` | [TextInputCard](shapes-1.md#textinputcard) | no |  | A container for the properties of the text input card. |
| `qQuery` | [QQueryCard](shapes-1.md#qquerycard) | no |  | A container for the properties of the query card. |
| `qPlugin` | [QPluginCard](shapes-1.md#qplugincard) | no |  | A container for the properties of the plugin card. |
| `fileUpload` | [FileUploadCard](shapes-1.md#fileuploadcard) | no |  | A container for the properties of the file upload card. |
| `formInput` | [FormInputCard](shapes-1.md#forminputcard) | no |  | A container for the properties of the form input card. |

### CardInput

- Kind: union
- The properties defining an input card in an Amazon Q App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textInput` | [TextInputCardInput](shapes-1.md#textinputcardinput) | no |  | A container for the properties of the text input card. |
| `qQuery` | [QQueryCardInput](shapes-1.md#qquerycardinput) | no |  | A container for the properties of the query input card. |
| `qPlugin` | [QPluginCardInput](shapes-1.md#qplugincardinput) | no |  | A container for the properties of the plugin input card. |
| `fileUpload` | [FileUploadCardInput](shapes-1.md#fileuploadcardinput) | no |  | A container for the properties of the file upload input card. |
| `formInput` | [FormInputCardInput](shapes-1.md#forminputcardinput) | no |  | A container for the properties of the form input card. |

### CardOutputSource

- Kind: enum

| Value | Description |
|---|---|
| `approved-sources` |  |
| `llm` |  |

### CardStatus

- Kind: structure
- The current status and value of a card in an active Amazon Q App session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currentState` | [ExecutionStatus](shapes-1.md#executionstatus) | yes |  | The current state of the card. |
| `currentValue` | string | yes |  | The current value or result associated with the card. |
| `submissions` | list<[Submission](shapes-1.md#submission)> | no |  | A list of previous submissions, if the card is a form card. |

### CardType

- Kind: enum

| Value | Description |
|---|---|
| `text-input` |  |
| `q-query` |  |
| `file-upload` |  |
| `q-plugin` |  |
| `form-input` |  |

### CardValue

- Kind: structure
- The value or result associated with a card in a Amazon Q App session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cardId` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the card. |
| `value` | string | yes | length ..40000 | The value or result associated with the card. |
| `submissionMutation` | [SubmissionMutation](shapes-1.md#submissionmutation) | no |  | The structure that describes how the current form card value is mutated. Only applies for form cards when multiple responses are allowed. |

### Category

- Kind: structure
- A category used to classify and filter library items for Amazon Q Apps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the category. |
| `title` | string | yes |  | The title or name of the category. |
| `color` | string | no |  | The color of the category |
| `appCount` | integer | no |  | The number of published Amazon Q Apps associated with a category |

### CategoryInput

- Kind: structure
- A label that web experience users associate with a library item. Web experience users use Categories to tag and filter library items.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the category. |
| `title` | string | yes | length 1..30; pattern `^[a-zA-Z0-9_]+( [a-zA-Z0-9_]+)*$` | The name of the category. |
| `color` | string | no | length 4..7; pattern `^#([A-Fa-f0-9]{3}\|[A-Fa-f0-9]{6})$` | The color of the category, represented as a hexadecimal value of either 3 or 6 digits. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The requested operation could not be completed due to a conflict with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The unique identifier of the resource |
| `resourceType` | string | yes |  | The type of the resource |

### ContentTooLargeException

- Kind: structure (error, client, HTTP 413)
- The requested operation could not be completed because the content exceeds the maximum allowed size.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The unique identifier of the resource |
| `resourceType` | string | yes |  | The type of the resource |

### ConversationMessage

- Kind: structure
- A message in a conversation, used as input for generating an Amazon Q App definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `body` | string | yes | length ..7000 | The text content of the conversation message. |
| `type` | [Sender](shapes-1.md#sender) | yes |  | The type of the conversation message. |

### DocumentAttribute

- Kind: structure
- A document attribute or metadata field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The identifier for the attribute. |
| `value` | [DocumentAttributeValue](shapes-1.md#documentattributevalue) | yes |  | The value of the attribute. |

### DocumentAttributeValue

- Kind: union
- The value of a document attribute. You can only provide one value for a document attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stringValue` | string | no | length ..2048 | A string. |
| `stringListValue` | list<string> | no |  | A list of strings. |
| `longValue` | long | no |  | A long integer value. |
| `dateValue` | timestamp | no |  | A date expressed as an ISO 8601 string.<br>It's important for the time zone to be included in the ISO 8601 date-time format. For example, 2012-03-25T12:30:10+01:00 is the ISO 8601 date-time format for March 25th 2012 at 12:30PM (plus 10 seconds) in Central European Time. |

### DocumentScope

- Kind: enum

| Value | Description |
|---|---|
| `APPLICATION` |  |
| `SESSION` |  |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `WAITING` |  |
| `COMPLETED` |  |
| `ERROR` |  |

### FileUploadCard

- Kind: structure
- A card in an Amazon Q App that allows the user to upload a file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the file upload card. |
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title of the file upload card. |
| `dependencies` | list<string> | yes |  | Any dependencies or requirements for the file upload card. |
| `type` | [CardType](shapes-1.md#cardtype) | yes |  | The type of the card. |
| `filename` | string | no |  | The name of the file being uploaded. |
| `fileId` | string | no |  | The unique identifier of the file associated with the card. |
| `allowOverride` | boolean | no |  | A flag indicating if the user can override the default file for the upload card. |

### FileUploadCardInput

- Kind: structure
- Represents a file upload card. It can optionally receive a `filename` and `fileId` to set a default file. If not received, the user must provide the file when the Q App runs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title or label of the file upload card. |
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the file upload card. |
| `type` | [CardType](shapes-1.md#cardtype) | yes | model default `"file-upload"` | The type of the card. |
| `filename` | string | no | length ..100 | The default filename to use for the file upload card. |
| `fileId` | string | no | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The identifier of a pre-uploaded file associated with the card. |
| `allowOverride` | boolean | no |  | A flag indicating if the user can override the default file for the upload card. |

### FormInputCard

- Kind: structure
- A card in an Amazon Q App that allows the user to submit a response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the form input card. |
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title of the form input card. |
| `dependencies` | list<string> | yes |  | Any dependencies or requirements for the form input card. |
| `type` | [CardType](shapes-1.md#cardtype) | yes |  | The type of the card. |
| `metadata` | [FormInputCardMetadata](shapes-1.md#forminputcardmetadata) | yes |  | The metadata that defines the form input card data. |
| `computeMode` | [InputCardComputeMode](shapes-1.md#inputcardcomputemode) | no |  | The compute mode of the form input card. This property determines whether individual participants of a data collection session can submit multiple response or one response. A compute mode of `append` shall allow participants to submit the same form multiple times with different values. A compute mode of `replace`code> shall overwrite the current value for each participant. |

### FormInputCardInput

- Kind: structure
- Represents a form input card for an Amazon Q App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title or label of the form input card. |
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the form input card. |
| `type` | [CardType](shapes-1.md#cardtype) | yes | model default `"form-input"` | The type of the card. |
| `metadata` | [FormInputCardMetadata](shapes-1.md#forminputcardmetadata) | yes |  | The metadata that defines the form input card data. |
| `computeMode` | [InputCardComputeMode](shapes-1.md#inputcardcomputemode) | no |  | The compute mode of the form input card. This property determines whether individual participants of a data collection session can submit multiple response or one response. A compute mode of `append` shall allow participants to submit the same form multiple times with different values. A compute mode of `replace`code> shall overwrite the current value for each participant. |

### FormInputCardMetadata

- Kind: structure
- The metadata of the form input card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schema` | document | yes |  | The JSON schema that defines the shape of the response data. |

### InputCardComputeMode

- Kind: enum

| Value | Description |
|---|---|
| `append` |  |
| `replace` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred while processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the operation |

### LibraryItemMember

- Kind: structure
- A library item is a snapshot of an Amazon Q App that can be published so the users in their Amazon Q Apps library can discover it, clone it, and run it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `libraryItemId` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the library item. |
| `appId` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App associated with the library item. |
| `appVersion` | integer | yes | range 0..2147483647 | The version of the Q App associated with the library item. |
| `categories` | list<[Category](shapes-1.md#category)> | yes | length ..3 | The categories associated with the library item. |
| `status` | string | yes |  | The status of the library item. |
| `createdAt` | timestamp | yes |  | The date and time the library item was created. |
| `createdBy` | string | yes |  | The user who created the library item. |
| `updatedAt` | timestamp | no |  | The date and time the library item was last updated. |
| `updatedBy` | string | no |  | The user who last updated the library item. |
| `ratingCount` | integer | yes |  | The number of ratings the library item has received. |
| `isRatedByUser` | boolean | no |  | Whether the current user has rated the library item. |
| `userCount` | integer | no |  | The number of users who have the associated Q App. |
| `isVerified` | boolean | no |  | Indicates whether the library item has been verified. |

### LibraryItemStatus

- Kind: enum

| Value | Description |
|---|---|
| `PUBLISHED` |  |
| `DISABLED` |  |

### PermissionInput

- Kind: structure
- The permission to grant or revoke for a Amazon Q App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [Action](shapes-1.md#action) | yes | length 1..20 | The action associated with the permission. |
| `principal` | string | yes | length 1..256 | The principal user to which the permission applies. |

### PermissionOutput

- Kind: structure
- The permission granted to the Amazon Q App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [Action](shapes-1.md#action) | yes | length 1..20 | The action associated with the permission. |
| `principal` | [PrincipalOutput](shapes-1.md#principaloutput) | yes |  | The principal user to which the permission applies. |

### PluginType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_NOW` |  |
| `SALESFORCE` |  |
| `JIRA` |  |
| `ZENDESK` |  |
| `CUSTOM` |  |
| `ASANA` |  |
| `ATLASSIAN_CONFLUENCE` |  |
| `GOOGLE_CALENDAR` |  |
| `JIRA_CLOUD` |  |
| `MICROSOFT_EXCHANGE` |  |
| `MICROSOFT_TEAMS` |  |
| `PAGERDUTY_ADVANCE` |  |
| `SALESFORCE_CRM` |  |
| `SERVICENOW_NOW_PLATFORM` |  |
| `SMARTSHEET` |  |
| `ZENDESK_SUITE` |  |

### PredictAppDefinition

- Kind: structure
- The definition of an Amazon Q App generated based on input such as a conversation or problem statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title of the generated Q App definition. |
| `description` | string | no | length ..500 | The description of the generated Q App definition. |
| `appDefinition` | [AppDefinitionInput](shapes-1.md#appdefinitioninput) | yes |  | The definition specifying the cards and flow of the generated Q App. |

### PredictQAppInputOptions

- Kind: union
- The input options for generating an Q App definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversation` | list<[ConversationMessage](shapes-1.md#conversationmessage)> | no | length 1..25 | A conversation to use as input for generating the Q App definition. |
| `problemStatement` | string | no | length ..10000 | A problem statement to use as input for generating the Q App definition. |

### PrincipalOutput

- Kind: structure
- The principal for which the permission applies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | no | length 1..256 | The unique identifier of the user. |
| `userType` | [UserType](shapes-1.md#usertype) | no | length 1..256 | The type of the user. |
| `email` | string | no | length 1..256 | The email address associated with the user. |

### QAppSessionData

- Kind: structure
- The response collected for a Amazon Q App session. This container represents a single response to a Q App session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cardId` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The card Id associated with the response submitted for a Q App session. |
| `value` | document | no |  | The response submitted for a Q App session. |
| `user` | [User](shapes-1.md#user) | yes |  | The user who submitted the response for a Q App session. |
| `submissionId` | string | no | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the submission. |
| `timestamp` | timestamp | no |  | The date and time when the session data is submitted. |

### QPluginCard

- Kind: structure
- A card in an Q App that integrates with a third-party plugin or service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the plugin card. |
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title or label of the plugin card. |
| `dependencies` | list<string> | yes |  | Any dependencies or requirements for the plugin card. |
| `type` | [CardType](shapes-1.md#cardtype) | yes |  | The type of the card. |
| `prompt` | string | yes | length ..50000 | The prompt or instructions displayed for the plugin card. |
| `pluginType` | [PluginType](shapes-1.md#plugintype) | yes |  | The type or category of the plugin used by the card. |
| `pluginId` | string | yes |  | The unique identifier of the plugin used by the card. |
| `actionIdentifier` | string | no | length 1..256 | The action identifier of the action to be performed by the plugin card. |

### QPluginCardInput

- Kind: structure
- The input shape for defining a plugin card in an Amazon Q App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title or label of the plugin card. |
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the plugin card. |
| `type` | [CardType](shapes-1.md#cardtype) | yes | model default `"q-plugin"` | The type of the card. |
| `prompt` | string | yes | length ..50000 | The prompt or instructions displayed for the plugin card. |
| `pluginId` | string | yes | length 36..36 | The unique identifier of the plugin used by the card. |
| `actionIdentifier` | string | no | length 1..256 | The action identifier of the action to be performed by the plugin card. |

### QQueryCard

- Kind: structure
- A card in a Amazon Q App that generates a response based on the Amazon Q Business service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the query card. |
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title or label of the query card. |
| `dependencies` | list<string> | yes |  | Any dependencies or requirements for the query card. |
| `type` | [CardType](shapes-1.md#cardtype) | yes |  | The type of the card. |
| `prompt` | string | yes | length ..50000 | The prompt or instructions displayed for the query card. |
| `outputSource` | [CardOutputSource](shapes-1.md#cardoutputsource) | yes |  | The source or type of output generated by the query card. |
| `attributeFilter` | [AttributeFilter](shapes-1.md#attributefilter) | no |  | The Amazon Q Business filters applied in this query card when resolving data sources |
| `memoryReferences` | list<string> | no |  | Any dependencies for the query card, where the dependencies are references to the collected responses. |

### QQueryCardInput

- Kind: structure
- The input shape for defining a query card in an Amazon Q App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title or label of the query card. |
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the query card. |
| `type` | [CardType](shapes-1.md#cardtype) | yes | model default `"q-query"` | The type of the card. |
| `prompt` | string | yes | length ..50000 | The prompt or instructions displayed for the query card. |
| `outputSource` | [CardOutputSource](shapes-1.md#cardoutputsource) | no | model default `"approved-sources"` | The source or type of output to generate for the query card. |
| `attributeFilter` | [AttributeFilter](shapes-1.md#attributefilter) | no |  | Turns on filtering of responses based on document attributes or metadata fields. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The unique identifier of the resource |
| `resourceType` | string | yes |  | The type of the resource |

### Sender

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `SYSTEM` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The requested operation could not be completed because it would exceed the service's quota or limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The unique identifier of the resource |
| `resourceType` | string | yes |  | The type of the resource |
| `serviceCode` | string | yes |  | The code for the service where the quota was exceeded |
| `quotaCode` | string | yes |  | The code of the quota that was exceeded |

### SessionSharingConfiguration

- Kind: structure
- The sharing configuration of an Amazon Q App data collection session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes |  | Indicates whether an Q App session is shareable with other users. |
| `acceptResponses` | boolean | no |  | Indicates whether an Q App session can accept responses from users. |
| `revealCards` | boolean | no |  | Indicates whether collected responses for an Q App session are revealed for all users. |

### Submission

- Kind: structure
- A record created when a user submits a form card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | document | no |  | The data submitted by the user. |
| `submissionId` | string | no | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the submission. |
| `timestamp` | timestamp | no |  | The date and time when the card is submitted. |

### SubmissionMutation

- Kind: structure
- Represents an action performed on a submission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `submissionId` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the submission. |
| `mutationType` | [SubmissionMutationKind](shapes-1.md#submissionmutationkind) | yes |  | The operation that is performed on a submission. |

### SubmissionMutationKind

- Kind: enum

| Value | Description |
|---|---|
| `edit` |  |
| `delete` |  |
| `add` |  |

### TextInputCard

- Kind: structure
- A card in an Amazon Q App that allows the user to input text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the text input card. |
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title or label of the text input card. |
| `dependencies` | list<string> | yes |  | Any dependencies or requirements for the text input card. |
| `type` | [CardType](shapes-1.md#cardtype) | yes |  | The type of the card. |
| `placeholder` | string | no | length ..500 | The placeholder text to display in the text input field. |
| `defaultValue` | string | no | length ..500 | The default value to pre-populate in the text input field. |

### TextInputCardInput

- Kind: structure
- The input shape for defining a text input card in an Amazon Q App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title or label of the text input card. |
| `id` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the text input card. |
| `type` | [CardType](shapes-1.md#cardtype) | yes | model default `"text-input"` | The type of the card. |
| `placeholder` | string | no | length ..500 | The placeholder text to display in the text input field. |
| `defaultValue` | string | no | length ..500 | The default value to pre-populate in the text input field. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The requested operation could not be completed because too many requests were sent at once. Wait a bit and try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | yes |  | The code for the service where the quota was exceeded |
| `quotaCode` | string | yes |  | The code of the quota that was exceeded |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the operation |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- The client is not authenticated or authorized to perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### User

- Kind: structure
- A user of an Amazon Q App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | no |  | The unique identifier of a user. |

### UserAppItem

- Kind: structure
- An Amazon Q App associated with a user, either owned by the user or favorited.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App. |
| `appArn` | string | yes |  | The Amazon Resource Name (ARN) of the Q App. |
| `title` | string | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title of the Q App. |
| `description` | string | no | length ..500 | The description of the Q App. |
| `createdAt` | timestamp | yes |  | The date and time the user's association with the Q App was created. |
| `canEdit` | boolean | no |  | A flag indicating whether the user can edit the Q App. |
| `status` | string | no |  | The status of the user's association with the Q App. |
| `isVerified` | boolean | no | model default `false` | Indicates whether the Q App has been verified. |

### UserType

- Kind: enum

| Value | Description |
|---|---|
| `owner` |  |
| `user` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input failed to satisfy the constraints specified by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qapps/service/2023-11-27/qapps-2023-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

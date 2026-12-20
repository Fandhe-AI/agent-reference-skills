---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qbusiness/service/2023-11-27/qbusiness-2023-11-27.json
---

# QBusiness data types (qbusiness) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `qbusiness`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qbusiness/service/2023-11-27/qbusiness-2023-11-27.json#L6691-L6697 (shape `EndOfInputEvent`, lines 6691-6697 of the model file, verbatim):

```json
    "com.amazonaws.qbusiness#EndOfInputEvent": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The end of the streaming input for the <code>Chat</code> API.</p>"
      }
    },
```

## Options / Props

### APISchemaType

- Kind: enum

| Value | Description |
|---|---|
| `OPEN_API_V3` |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have access to perform this action. Make sure you have the required permission policies and user accounts and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..2048; pattern `^[\s\S]*$` |  |

### ActionConfiguration

- Kind: structure
- Specifies an allowed action and its associated filter configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | string | yes | pattern `^qbusiness:[a-zA-Z]+$` | The Amazon Q Business action that is allowed. |
| `filterConfiguration` | [ActionFilterConfiguration](shapes-1.md#actionfilterconfiguration) | no |  | The filter configuration for the action, if any. |

### ActionExecution

- Kind: structure
- Performs an Amazon Q Business plugin action during a non-streaming chat conversation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pluginId` | string | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the plugin the action is attached to. |
| `payload` | map<string, [ActionExecutionPayloadField](shapes-1.md#actionexecutionpayloadfield)> | yes |  | A mapping of field names to the field values in input that an end user provides to Amazon Q Business requests to perform their plugin action. |
| `payloadFieldNameSeparator` | string | yes | length 1..1 | A string used to retain information about the hierarchical contexts within an action execution event payload. |

### ActionExecutionEvent

- Kind: structure
- A request from an end user signalling an intent to perform an Amazon Q Business plugin action during a streaming chat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pluginId` | string | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the plugin for which the action is being requested. |
| `payload` | map<string, [ActionExecutionPayloadField](shapes-1.md#actionexecutionpayloadfield)> | yes |  | A mapping of field names to the field values in input that an end user provides to Amazon Q Business requests to perform their plugin action. |
| `payloadFieldNameSeparator` | string | yes | length 1..1 | A string used to retain information about the hierarchical contexts within a action execution event payload. |

### ActionExecutionPayloadField

- Kind: structure
- A user input field in an plugin action execution payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | document | yes |  | The content of a user input field in an plugin action execution payload. |

### ActionFilterConfiguration

- Kind: structure
- Specifies filters to apply to an allowed action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentAttributeFilter` | [AttributeFilter](shapes-1.md#attributefilter) | yes |  |  |

### ActionPayloadFieldType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `NUMBER` |  |
| `ARRAY` |  |
| `BOOLEAN` |  |

### ActionReviewPayloadField

- Kind: structure
- A user input field in an plugin action review payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | no | length 1..2048 | The name of the field. |
| `displayOrder` | integer | no |  | The display order of fields in a payload. |
| `displayDescription` | string | no | length 1..2048 | The field level description of each action review input field. This could be an explanation of the field. In the Amazon Q Business web experience, these descriptions could be used to display as tool tips to help users understand the field. |
| `type` | [ActionPayloadFieldType](shapes-1.md#actionpayloadfieldtype) | no |  | The type of field. |
| `value` | document | no |  | The field value. |
| `allowedValues` | list<[ActionReviewPayloadFieldAllowedValue](shapes-1.md#actionreviewpayloadfieldallowedvalue)> | no |  | Information about the field values that an end user can use to provide to Amazon Q Business for Amazon Q Business to perform the requested plugin action. |
| `allowedFormat` | string | no | length 1..2048 | The expected data format for the action review input field value. For example, in PTO request, `from` and `to` would be of `datetime` allowed format. |
| `arrayItemJsonSchema` | document | no |  | Use to create a custom form with array fields (fields with nested objects inside an array). |
| `required` | boolean | no |  | Information about whether the field is required. |

### ActionReviewPayloadFieldAllowedValue

- Kind: structure
- Information about the field values that an end user can use to provide to Amazon Q Business for Amazon Q Business to perform the requested plugin action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | document | no |  | The field value. |
| `displayValue` | document | no |  | The name of the field. |

### ActionSummary

- Kind: structure
- Summary information for an Amazon Q Business plugin action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionIdentifier` | string | no | length 1..2048 | The identifier of an Amazon Q Business plugin action. |
| `displayName` | string | no | length 1..2048 | The display name assigned by Amazon Q Business to a plugin action. You can't modify this value. |
| `instructionExample` | string | no | length 1..2048 | An Amazon Q Business suggested prompt and end user can use to invoke a plugin action. This value can be modified and sent as input to initiate an action. For example:<br>- Create a Jira task<br>- Create a chat assistant task to find the root cause of a specific incident |
| `description` | string | no | length 1..2048 | The description of an Amazon Q Business plugin action. |

### ApplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |
| `UPDATING` |  |

### AppliedAttachmentsConfiguration

- Kind: structure
- Configuration information about the file upload during chat feature for your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentsControlMode` | [AttachmentsControlMode](shapes-1.md#attachmentscontrolmode) | no |  | Information about whether file upload during chat functionality is activated for your application. |

### AppliedCreatorModeConfiguration

- Kind: structure
- The creator mode specific admin controls configured for an Amazon Q Business application. Determines whether an end user can generate LLM-only responses when they use the web experience.<br>For more information, see [Admin controls and guardrails](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/guardrails.html) and [Conversation settings](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/using-web-experience.html#chat-source-scope).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creatorModeControl` | [CreatorModeControl](shapes-1.md#creatormodecontrol) | yes |  | Information about whether creator mode is enabled or disabled for an Amazon Q Business application. |

### AppliedOrchestrationConfiguration

- Kind: structure
- The chat orchestration specific admin controls configured for an Amazon Q Business application. Determines whether Amazon Q Business automatically routes chat requests across configured plugins and data sources in your Amazon Q Business application.<br>For more information, see [Chat orchestration settings](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/guardrails-global-controls.html#guardrails-global-orchestration).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `control` | [OrchestrationControl](shapes-1.md#orchestrationcontrol) | yes |  | Information about whether chat orchestration is enabled or disabled for an Amazon Q Business application. |

### AssociatedGroup

- Kind: structure
- Represents a group associated with a given user in the access control system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..1024; pattern `^\P{C}*$` | The name of the group associated with the user. This is used to identify the group in access control decisions. |
| `type` | [MembershipType](shapes-1.md#membershiptype) | no |  | The type of the associated group. This indicates the scope of the group's applicability. |

### AssociatedUser

- Kind: structure
- Represents an associated user in the access control system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..2048 | The unique identifier of the associated user. This is used to identify the user in access control decisions. |
| `type` | [MembershipType](shapes-1.md#membershiptype) | no |  | The type of the associated user. This indicates the scope of the user's association. |

### Attachment

- Kind: structure
- An attachment in an Amazon Q Business conversation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The identifier of the Amazon Q Business attachment. |
| `conversationId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business conversation the attachment is associated with. |
| `name` | string | no | length 1..1000; pattern `^\P{C}*$` | Filename of the Amazon Q Business attachment. |
| `copyFrom` | [CopyFromSource](shapes-1.md#copyfromsource) | no |  | A CopyFromSource containing a reference to the original source of the Amazon Q Business attachment. |
| `fileType` | string | no | length 1..2048 | Filetype of the Amazon Q Business attachment. |
| `fileSize` | integer | no |  | Size in bytes of the Amazon Q Business attachment. |
| `md5chksum` | string | no | length 1..2048 | MD5 checksum of the Amazon Q Business attachment contents. |
| `createdAt` | timestamp | no |  | The Unix timestamp when the Amazon Q Business attachment was created. |
| `status` | [AttachmentStatus](shapes-1.md#attachmentstatus) | no |  | AttachmentStatus of the Amazon Q Business attachment. |
| `error` | [ErrorDetail](shapes-1.md#errordetail) | no |  | ErrorDetail providing information about a Amazon Q Business attachment error. |

### AttachmentInput

- Kind: structure
- This is either a file directly uploaded into a web experience chat or a reference to an existing attachment that is part of a web experience chat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | blob | no |  | The contents of the attachment. |
| `name` | string | no | length 1..1000; pattern `^\P{C}*$` | The filename of the attachment. |
| `copyFrom` | [CopyFromSource](shapes-1.md#copyfromsource) | no |  | A reference to an existing attachment. |

### AttachmentInputEvent

- Kind: structure
- A file input event activated by a end user request to upload files into their web experience chat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachment` | [AttachmentInput](shapes-1.md#attachmentinput) | no |  |  |

### AttachmentOutput

- Kind: structure
- The details of a file uploaded during chat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..1000; pattern `^\P{C}*$` | The name of a file uploaded during chat. |
| `status` | [AttachmentStatus](shapes-1.md#attachmentstatus) | no |  | The status of a file uploaded during chat. |
| `error` | [ErrorDetail](shapes-1.md#errordetail) | no |  | An error associated with a file uploaded during chat. |
| `attachmentId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier of the Amazon Q Business attachment. |
| `conversationId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business conversation. |

### AttachmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `SUCCESS` |  |

### AttachmentsConfiguration

- Kind: structure
- Configuration information for the file upload during chat feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentsControlMode` | [AttachmentsControlMode](shapes-1.md#attachmentscontrolmode) | yes |  | Status information about whether file upload functionality is activated or deactivated for your end user. |

### AttachmentsControlMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AttributeFilter

- Kind: structure
- Enables filtering of responses based on document attributes or metadata fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `andAllFilters` | list<[AttributeFilter](shapes-1.md#attributefilter)> | no |  | Performs a logical `AND` operation on all supplied filters. |
| `orAllFilters` | list<[AttributeFilter](shapes-1.md#attributefilter)> | no |  | Performs a logical `OR` operation on all supplied filters. |
| `notFilter` | [AttributeFilter](shapes-1.md#attributefilter) | no |  | Performs a logical `NOT` operation on all supplied filters. |
| `equalsTo` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs an equals operation on two document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `dateValue`, `longValue`, `stringListValue` and `stringValue`. |
| `containsAll` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Returns `true` when a document contains all the specified document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `stringListValue`. |
| `containsAny` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Returns `true` when a document contains any of the specified document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `stringListValue`. |
| `greaterThan` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a greater than operation on two document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `dateValue` and `longValue`. |
| `greaterThanOrEquals` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a greater or equals than operation on two document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `dateValue` and `longValue`. |
| `lessThan` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a less than operation on two document attributes or metadata fields. Supported for the following [document attribute value types](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `dateValue` and `longValue`. |
| `lessThanOrEquals` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a less than or equals operation on two document attributes or metadata fields.Supported for the following [document attribute value type](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeValue.html): `dateValue` and `longValue`. |

### AttributeType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `STRING_LIST` |  |
| `NUMBER` |  |
| `DATE` |  |

### AttributeValueOperator

- Kind: enum

| Value | Description |
|---|---|
| `DELETE` |  |

### AudioExtractionConfiguration

- Kind: structure
- Configuration settings for audio content extraction and processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `audioExtractionStatus` | [AudioExtractionStatus](shapes-1.md#audioextractionstatus) | yes |  | The status of audio extraction (ENABLED or DISABLED) for processing audio content from files. |

### AudioExtractionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AudioExtractionType

- Kind: enum

| Value | Description |
|---|---|
| `TRANSCRIPT` |  |
| `SUMMARY` |  |

### AudioSourceDetails

- Kind: structure
- Details about an audio source, including its identifier, format, and time information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mediaId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | Unique identifier for the audio media file. |
| `mediaMimeType` | string | no | length 1..2048 | The MIME type of the audio file (e.g., audio/mp3, audio/wav). |
| `startTimeMilliseconds` | long | no |  | The starting timestamp in milliseconds for the relevant audio segment. |
| `endTimeMilliseconds` | long | no |  | The ending timestamp in milliseconds for the relevant audio segment. |
| `audioExtractionType` | [AudioExtractionType](shapes-1.md#audioextractiontype) | no |  | The type of audio extraction performed on the content. |

### AuthChallengeRequest

- Kind: structure
- A request made by Amazon Q Business to a third paty authentication server to authenticate a custom plugin user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationUrl` | string | yes | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The URL sent by Amazon Q Business to the third party authentication server to authenticate a custom plugin user through an OAuth protocol. |

### AuthChallengeRequestEvent

- Kind: structure
- An authentication verification event activated by an end user request to use a custom plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationUrl` | string | yes | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The URL sent by Amazon Q Business to a third party authentication server in response to an authentication verification event activated by an end user request to use a custom plugin. |

### AuthChallengeResponse

- Kind: structure
- Contains details of the authentication information received from a third party authentication server in response to an authentication challenge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseMap` | map<string, string> | yes |  | The mapping of key-value pairs in an authentication challenge response. |

### AuthChallengeResponseEvent

- Kind: structure
- An authentication verification event response by a third party authentication server to Amazon Q Business.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseMap` | map<string, string> | yes |  | The mapping of key-value pairs in an authentication challenge response. |

### AutoSubscriptionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### BasicAuthConfiguration

- Kind: structure
- Information about the basic authentication credentials used to configure a plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the Secrets Manager secret that stores the basic authentication credentials used for plugin configuration.. |
| `roleArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of an IAM role used by Amazon Q Business to access the basic authentication credentials stored in a Secrets Manager secret. |

### BlockedPhrasesConfiguration

- Kind: structure
- Provides information about the phrases blocked from chat by your chat control configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blockedPhrases` | list<string> | no |  | A list of phrases blocked from a Amazon Q Business web experience chat.<br>Note:<br>Each phrase can contain a maximum of 36 characters. The list can contain a maximum of 20 phrases. |
| `systemMessageOverride` | string | no | length ..350; pattern `^\P{C}*$` | The configured custom message displayed to an end user informing them that they've used a blocked phrase during chat. |

### BlockedPhrasesConfigurationUpdate

- Kind: structure
- Updates a blocked phrases configuration in your Amazon Q Business application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blockedPhrasesToCreateOrUpdate` | list<string> | no |  | Creates or updates a blocked phrases configuration in your Amazon Q Business application. |
| `blockedPhrasesToDelete` | list<string> | no |  | Deletes a blocked phrases configuration in your Amazon Q Business application. |
| `systemMessageOverride` | string | no | length ..350; pattern `^\P{C}*$` | The configured custom message displayed to your end user when they use blocked phrase during chat. |

### BrowserExtensionConfiguration

- Kind: structure
- The container for browser extension configuration for an Amazon Q Business web experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabledBrowserExtensions` | list<string> | yes | length 0..2 | Specify the browser extensions allowed for your Amazon Q web experience.<br>- `CHROME` — Enables the extension for Chromium-based browsers (Google Chrome, Microsoft Edge, Opera, etc.).<br>- `FIREFOX` — Enables the extension for Mozilla Firefox.<br>- `CHROME` and `FIREFOX` — Enable the extension for Chromium-based browsers and Mozilla Firefox. |

### ChatMode

- Kind: enum

| Value | Description |
|---|---|
| `RETRIEVAL_MODE` |  |
| `CREATOR_MODE` |  |
| `PLUGIN_MODE` |  |

### ChatModeConfiguration

- Kind: union
- Configuration information for Amazon Q Business conversation modes.<br>For more information, see [Admin controls and guardrails](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/guardrails.html) and [Conversation settings](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/using-web-experience.html#chat-source-scope).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pluginConfiguration` | [PluginConfiguration](shapes-1.md#pluginconfiguration) | no |  | Configuration information required to invoke chat in `PLUGIN_MODE`. |

### ChatResponseConfiguration

- Kind: structure
- Configuration details that define how Amazon Q Business generates and formats responses to user queries in chat interactions. This configuration allows administrators to customize response characteristics to meet specific organizational needs and communication standards.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `chatResponseConfigurationId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | A unique identifier for your chat response configuration settings, used to reference and manage the configuration within the Amazon Q Business service. |
| `chatResponseConfigurationArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the chat response configuration, which uniquely identifies the resource across all Amazon Web Services services and accounts. |
| `displayName` | string | yes | length 1..100 | A human-readable name for the chat response configuration, making it easier to identify and manage multiple configurations within an organization. |
| `responseConfigurationSummary` | string | no | length 1..1000 | A summary of the response configuration settings, providing a concise overview of the key parameters that define how responses are generated and formatted. |
| `status` | [ChatResponseConfigurationStatus](shapes-1.md#chatresponseconfigurationstatus) | yes |  | The current status of the chat response configuration, indicating whether it is active, pending, or in another state that affects its availability for use in chat interactions. |
| `createdAt` | timestamp | no |  | The timestamp indicating when the chat response configuration was initially created, useful for tracking the lifecycle of configuration resources. |
| `updatedAt` | timestamp | no |  | The timestamp indicating when the chat response configuration was last modified, helping administrators track changes and maintain version awareness. |

### ChatResponseConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `FAILED` |  |
| `ACTIVE` |  |

### ConfigurationEvent

- Kind: structure
- A configuration event activated by an end user request to select a specific chat mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `chatMode` | [ChatMode](shapes-1.md#chatmode) | no |  | The chat modes available to an Amazon Q Business end user.<br>- `RETRIEVAL_MODE` - The default chat mode for an Amazon Q Business application. When this mode is enabled, Amazon Q Business generates responses only from data sources connected to an Amazon Q Business application.<br>- `CREATOR_MODE` - By selecting this mode, users can choose to generate responses only from the LLM knowledge, without consulting connected data sources, for a chat request.<br>- `PLUGIN_MODE` - By selecting this mode, users can choose to use plugins in chat.<br>For more information, see [Admin controls and guardrails](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/guardrails.html), [Plugins](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/plugins.html), and [Conversation settings](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/using-web-experience.html#chat-source-scope). |
| `chatModeConfiguration` | [ChatModeConfiguration](shapes-1.md#chatmodeconfiguration) | no |  |  |
| `attributeFilter` | [AttributeFilter](shapes-1.md#attributefilter) | no |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- You are trying to perform an action that conflicts with the current status of your resource. Fix any inconsistencies with your resources and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..2048; pattern `^[\s\S]*$` | The message describing a `ConflictException`. |
| `resourceId` | string | yes | length 1..2048 | The identifier of the resource affected. |
| `resourceType` | string | yes | length 1..2048 | The type of the resource affected. |

### ContentBlockerRule

- Kind: structure
- A rule for configuring how Amazon Q Business responds when it encounters a a blocked topic. You can configure a custom message to inform your end users that they have asked about a restricted topic and suggest any next steps they should take.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemMessageOverride` | string | no | length ..350; pattern `^\P{C}*$` | The configured custom message displayed to an end user informing them that they've used a blocked phrase during chat. |

### ContentRetrievalRule

- Kind: structure
- Rules for retrieving content from data sources connected to a Amazon Q Business application for a specific topic control configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eligibleDataSources` | list<[EligibleDataSource](shapes-1.md#eligibledatasource)> | no | length ..5 | Specifies data sources in a Amazon Q Business application to use for content generation. |

### ContentType

- Kind: enum

| Value | Description |
|---|---|
| `PDF` |  |
| `HTML` |  |
| `MS_WORD` |  |
| `PLAIN_TEXT` |  |
| `PPT` |  |
| `RTF` |  |
| `XML` |  |
| `XSLT` |  |
| `MS_EXCEL` |  |
| `CSV` |  |
| `JSON` |  |
| `MD` |  |

### Conversation

- Kind: structure
- A conversation in an Amazon Q Business application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversationId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business conversation. |
| `title` | string | no |  | The title of the conversation. |
| `startTime` | timestamp | no |  | The start time of the conversation. |

### ConversationSource

- Kind: structure
- The source reference for an existing attachment in an existing conversation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversationId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business conversation. |
| `attachmentId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier of the Amazon Q Business attachment. |

### CopyFromSource

- Kind: union
- The source reference for an existing attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversation` | [ConversationSource](shapes-1.md#conversationsource) | no |  | A reference to an attachment in an existing conversation. |

### CreatorModeConfiguration

- Kind: structure
- Configuration information required to invoke chat in `CREATOR_MODE`.<br>For more information, see [Admin controls and guardrails](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/guardrails.html) and [Conversation settings](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/using-web-experience.html#chat-source-scope).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creatorModeControl` | [CreatorModeControl](shapes-1.md#creatormodecontrol) | yes |  | Status information about whether `CREATOR_MODE` has been enabled or disabled. The default status is `DISABLED`. |

### CreatorModeControl

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### CustomizationConfiguration

- Kind: structure
- Contains the configuration information to customize the logo, font, and color of an Amazon Q Business web experience with individual files for each property or a CSS file for them all.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customCSSUrl` | string | no | length 0..1284; pattern `^(https?://[a-zA-Z0-9-_.+%/]+\.css)?$` | Provides the URL where the custom CSS file is hosted for an Amazon Q web experience. |
| `logoUrl` | string | no | length 0..1284; pattern `^(https?://[a-zA-Z0-9-_.+%/]+\.(svg\|png))?$` | Provides the URL where the custom logo file is hosted for an Amazon Q web experience. |
| `fontUrl` | string | no | length 0..1284; pattern `^(https?://[a-zA-Z0-9-_.+%/]+\.(ttf\|woff\|woff2\|otf))?$` | Provides the URL where the custom font file is hosted for an Amazon Q web experience. |
| `faviconUrl` | string | no | length 0..1284; pattern `^(https?://[a-zA-Z0-9-_.+%/]+\.(svg\|ico))?$` | Provides the URL where the custom favicon file is hosted for an Amazon Q web experience. |

### DataAccessor

- Kind: structure
- Provides summary information about a data accessor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$`; sensitive | The friendly name of the data accessor. |
| `dataAccessorId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the data accessor. |
| `dataAccessorArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the data accessor. |
| `idcApplicationArn` | string | no | length 10..1224; pattern `^arn:[a-z0-9-\.]{1,63}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The Amazon Resource Name (ARN) of the associated IAM Identity Center application. |
| `principal` | string | no | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:iam::[0-9]{12}:role/[a-zA-Z0-9_/+=,.@-]+$` | The Amazon Resource Name (ARN) of the IAM role for the ISV associated with this data accessor. |
| `authenticationDetail` | [DataAccessorAuthenticationDetail](shapes-1.md#dataaccessorauthenticationdetail) | no |  | The authentication configuration details for the data accessor. This specifies how the ISV authenticates when accessing data through this data accessor. |
| `createdAt` | timestamp | no |  | The timestamp when the data accessor was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the data accessor was last updated. |

### DataAccessorAuthenticationConfiguration

- Kind: union
- A union type that contains the specific authentication configuration based on the authentication type selected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idcTrustedTokenIssuerConfiguration` | [DataAccessorIdcTrustedTokenIssuerConfiguration](shapes-1.md#dataaccessoridctrustedtokenissuerconfiguration) | no |  | Configuration for IAM Identity Center Trusted Token Issuer (TTI) authentication used when the authentication type is `AWS_IAM_IDC_TTI`. |

### DataAccessorAuthenticationDetail

- Kind: structure
- Contains the authentication configuration details for a data accessor. This structure defines how the ISV authenticates when accessing data through the data accessor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authenticationType` | [DataAccessorAuthenticationType](shapes-1.md#dataaccessorauthenticationtype) | yes |  | The type of authentication to use for the data accessor. This determines how the ISV authenticates when accessing data. You can use one of two authentication types:<br>- `AWS_IAM_IDC_TTI` - Authentication using IAM Identity Center Trusted Token Issuer (TTI). This authentication type allows the ISV to use a trusted token issuer to generate tokens for accessing the data.<br>- `AWS_IAM_IDC_AUTH_CODE` - Authentication using IAM Identity Center authorization code flow. This authentication type uses the standard OAuth 2.0 authorization code flow for authentication. |
| `authenticationConfiguration` | [DataAccessorAuthenticationConfiguration](shapes-1.md#dataaccessorauthenticationconfiguration) | no |  | The specific authentication configuration based on the authentication type. |
| `externalIds` | list<string> | no | length 1..1 | A list of external identifiers associated with this authentication configuration. These are used to correlate the data accessor with external systems. |

### DataAccessorAuthenticationType

- Kind: enum
- The type of authentication mechanism used by the data accessor.

| Value | Description |
|---|---|
| `AWS_IAM_IDC_TTI` |  |
| `AWS_IAM_IDC_AUTH_CODE` |  |

### DataAccessorIdcTrustedTokenIssuerConfiguration

- Kind: structure
- Configuration details for IAM Identity Center Trusted Token Issuer (TTI) authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idcTrustedTokenIssuerArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:sso::[0-9]{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the IAM Identity Center Trusted Token Issuer that will be used for authentication. |

### DataSource

- Kind: structure
- A data source in an Amazon Q Business application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the Amazon Q Business data source. |
| `dataSourceId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business data source. |
| `type` | string | no | length 1..2048 | The type of the Amazon Q Business data source. |
| `createdAt` | timestamp | no |  | The Unix timestamp when the Amazon Q Business data source was created. |
| `updatedAt` | timestamp | no |  | The Unix timestamp when the Amazon Q Business data source was last updated. |
| `status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | no |  | The status of the Amazon Q Business data source. |

### DataSourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_CREATION` |  |
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |
| `UPDATING` |  |

### DataSourceSyncJob

- Kind: structure
- Provides information about an Amazon Q Business data source connector synchronization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of a data source synchronization job. |
| `startTime` | timestamp | no |  | The Unix time stamp when the data source synchronization job started. |
| `endTime` | timestamp | no |  | The Unix timestamp when the synchronization job completed. |
| `status` | [DataSourceSyncJobStatus](shapes-1.md#datasourcesyncjobstatus) | no |  | The status of the synchronization job. When the `Status` field is set to `SUCCEEDED`, the synchronization job is done. If the status code is `FAILED`, the `ErrorCode` and `ErrorMessage` fields give you the reason for the failure. |
| `error` | [ErrorDetail](shapes-1.md#errordetail) | no |  | If the `Status` field is set to `FAILED`, the `ErrorCode` field indicates the reason the synchronization failed. |
| `dataSourceErrorCode` | string | no | length 1..2048 | If the reason that the synchronization failed is due to an error with the underlying data source, this field contains a code that identifies the error. |
| `metrics` | [DataSourceSyncJobMetrics](shapes-1.md#datasourcesyncjobmetrics) | no |  | Maps a batch delete document request to a specific data source sync job. This is optional and should only be supplied when documents are deleted by a data source connector. |

### DataSourceSyncJobMetrics

- Kind: structure
- Maps a batch delete document request to a specific Amazon Q Business data source connector sync job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentsAdded` | string | no | pattern `^(([1-9][0-9]*)\|0)$` | The current count of documents added from the data source during the data source sync. |
| `documentsModified` | string | no | pattern `^(([1-9][0-9]*)\|0)$` | The current count of documents modified in the data source during the data source sync. |
| `documentsDeleted` | string | no | pattern `^(([1-9][0-9]*)\|0)$` | The current count of documents deleted from the data source during the data source sync. |
| `documentsFailed` | string | no | pattern `^(([1-9][0-9]*)\|0)$` | The current count of documents that failed to sync from the data source during the data source sync. |
| `documentsScanned` | string | no | pattern `^(([1-9][0-9]*)\|0)$` | The current count of documents crawled by the ongoing sync job in the data source. |

### DataSourceSyncJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `SUCCEEDED` |  |
| `SYNCING` |  |
| `INCOMPLETE` |  |
| `STOPPING` |  |
| `ABORTED` |  |
| `SYNCING_INDEXING` |  |

### DataSourceVpcConfiguration

- Kind: structure
- Provides configuration information needed to connect to an Amazon VPC (Virtual Private Cloud).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetIds` | list<string> | yes |  | A list of identifiers for subnets within your Amazon VPC. The subnets should be able to connect to each other in the VPC, and they should have outgoing access to the Internet through a NAT device. |
| `securityGroupIds` | list<string> | yes | length 1..10 | A list of identifiers of security groups within your Amazon VPC. The security groups should enable Amazon Q Business to connect to the data source. |

### DateAttributeBoostingConfiguration

- Kind: structure
- Provides information on boosting `DATE` type document attributes.<br>For more information on how boosting document attributes work in Amazon Q Business, see [Boosting using document attributes](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/metadata-boosting.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `boostingLevel` | [DocumentAttributeBoostingLevel](shapes-1.md#documentattributeboostinglevel) | yes |  | Specifies the priority tier ranking of boosting applied to document attributes. For version 2, this parameter indicates the relative ranking between boosted fields (ONE being highest priority, TWO being second highest, etc.) and determines the order in which attributes influence document ranking in search results. For version 1, this parameter specifies the boosting intensity. For version 2, boosting intensity (VERY HIGH, HIGH, MEDIUM, LOW, NONE) are not supported. Note that in version 2, you are not allowed to boost on only one field and make this value TWO. |
| `boostingDurationInSeconds` | long | no | range 0..999999999 | Specifies the duration, in seconds, of a boost applies to a `DATE` type document attribute. |

### DeleteDocument

- Kind: structure
- A document deleted from an Amazon Q Business data source connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentId` | string | yes | length 1..1825; pattern `^\P{C}*$` | The identifier of the deleted document. |

### DocumentAcl

- Kind: structure
- Represents the Access Control List (ACL) for a document, containing both allowlist and denylist conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowlist` | [DocumentAclMembership](shapes-1.md#documentaclmembership) | no |  | The allowlist conditions for the document. Users or groups matching these conditions are granted access to the document. |
| `denyList` | [DocumentAclMembership](shapes-1.md#documentaclmembership) | no |  | The denylist conditions for the document. Users or groups matching these conditions are denied access to the document, overriding allowlist permissions. |

### DocumentAclCondition

- Kind: structure
- Represents a condition in the document's ACL, specifying access rules for users and groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memberRelation` | [MemberRelation](shapes-1.md#memberrelation) | no |  | The logical relation between members in the condition, determining how multiple user or group conditions are combined. |
| `users` | list<[DocumentAclUser](shapes-1.md#documentacluser)> | no |  | An array of user identifiers that this condition applies to. Users listed here are subject to the access rule defined by this condition. |
| `groups` | list<[DocumentAclGroup](shapes-1.md#documentaclgroup)> | no |  | An array of group identifiers that this condition applies to. Groups listed here are subject to the access rule defined by this condition. |

### DocumentAclGroup

- Kind: structure
- Represents a group in the document's ACL, used to define access permissions for multiple users collectively.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..1024; pattern `^\P{C}*$` | The name of the group in the document's ACL. This is used to identify the group when applying access rules. |
| `type` | [MembershipType](shapes-1.md#membershiptype) | no |  | The type of the group. This indicates the scope of the group's applicability in access control. |

### DocumentAclMembership

- Kind: structure
- Represents membership rules in the document's ACL, defining how users or groups are associated with access permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memberRelation` | [MemberRelation](shapes-1.md#memberrelation) | no |  | The logical relation between members in the membership rule, determining how multiple conditions are combined. |
| `conditions` | list<[DocumentAclCondition](shapes-1.md#documentaclcondition)> | no |  | An array of conditions that define the membership rules. Each condition specifies criteria for users or groups to be included in this membership. |

### DocumentAclUser

- Kind: structure
- Represents a user in the document's ACL, used to define access permissions for individual users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..2048 | The unique identifier of the user in the document's ACL. This is used to identify the user when applying access rules. |
| `type` | [MembershipType](shapes-1.md#membershiptype) | no |  | The type of the user. This indicates the scope of the user's applicability in access control. |

### DocumentAttribute

- Kind: structure
- A document attribute or metadata field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The identifier for the attribute. |
| `value` | [DocumentAttributeValue](shapes-1.md#documentattributevalue) | yes |  | The value of the attribute. |

### DocumentAttributeBoostingLevel

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `VERY_HIGH` |  |
| `ONE` |  |
| `TWO` |  |

### DocumentAttributeCondition

- Kind: structure
- The condition used for the target document attribute or metadata field when ingesting documents into Amazon Q Business. You use this with [`DocumentAttributeTarget`](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeTarget.html) to apply the condition.<br>For example, you can create the 'Department' target field and have it prefill department names associated with the documents based on information in the 'Source_URI' field. Set the condition that if the 'Source_URI' field contains 'financial' in its URI value, then prefill the target field 'Department' with the target value 'Finance' for the document.<br>Amazon Q Business can't create a target field if it has not already been created as an index field. After you create your index field, you can create a document metadata field using `DocumentAttributeTarget`. Amazon Q Business then will map your newly created metadata field to your index field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The identifier of the document attribute used for the condition.<br>For example, 'Source_URI' could be an identifier for the attribute or metadata field that contains source URIs associated with the documents.<br>Amazon Q Business currently doesn't support `_document_body` as an attribute key used for the condition. |
| `operator` | [DocumentEnrichmentConditionOperator](shapes-1.md#documentenrichmentconditionoperator) | yes |  | The identifier of the document attribute used for the condition.<br>For example, 'Source_URI' could be an identifier for the attribute or metadata field that contains source URIs associated with the documents.<br>Amazon Q Business currently does not support `_document_body` as an attribute key used for the condition. |
| `value` | [DocumentAttributeValue](shapes-1.md#documentattributevalue) | no |  |  |

### DocumentAttributeTarget

- Kind: structure
- The target document attribute or metadata field you want to alter when ingesting documents into Amazon Q Business.<br>For example, you can delete all customer identification numbers associated with the documents, stored in the document metadata field called 'Customer_ID' by setting the target key as 'Customer_ID' and the deletion flag to `TRUE`. This removes all customer ID values in the field 'Customer_ID'. This would scrub personally identifiable information from each document's metadata.<br>Amazon Q Business can't create a target field if it has not already been created as an index field. After you create your index field, you can create a document metadata field using [`DocumentAttributeTarget`](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeTarget.html). Amazon Q Business will then map your newly created document attribute to your index field.<br>You can also use this with [`DocumentAttributeCondition`](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeCondition.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The identifier of the target document attribute or metadata field. For example, 'Department' could be an identifier for the target attribute or metadata field that includes the department names associated with the documents. |
| `value` | [DocumentAttributeValue](shapes-1.md#documentattributevalue) | no |  |  |
| `attributeValueOperator` | [AttributeValueOperator](shapes-1.md#attributevalueoperator) | no |  | `TRUE` to delete the existing target value for your specified target attribute key. You cannot create a target value and set this to `TRUE`. |

### DocumentAttributeValue

- Kind: union
- The value of a document attribute. You can only provide one value for a document attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stringValue` | string | no | length ..2048 | A string. |
| `stringListValue` | list<string> | no |  | A list of strings. |
| `longValue` | long | no |  | A long integer value. |
| `dateValue` | timestamp | no |  | A date expressed as an ISO 8601 string.<br>It's important for the time zone to be included in the ISO 8601 date-time format. For example, 2012-03-25T12:30:10+01:00 is the ISO 8601 date-time format for March 25th 2012 at 12:30PM (plus 10 seconds) in Central European Time. |

### DocumentContentOperator

- Kind: enum

| Value | Description |
|---|---|
| `DELETE` |  |

### DocumentDetails

- Kind: structure
- The details of a document within an Amazon Q Business index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentId` | string | no | length 1..1825; pattern `^\P{C}*$` | The identifier of the document. |
| `status` | [DocumentStatus](shapes-1.md#documentstatus) | no |  | The current status of the document. |
| `error` | [ErrorDetail](shapes-1.md#errordetail) | no |  | An error message associated with the document. |
| `createdAt` | timestamp | no |  | The timestamp for when the document was created. |
| `updatedAt` | timestamp | no |  | The timestamp for when the document was last updated. |

### DocumentEnrichmentConditionOperator

- Kind: enum

| Value | Description |
|---|---|
| `GREATER_THAN` |  |
| `GREATER_THAN_OR_EQUALS` |  |
| `LESS_THAN` |  |
| `LESS_THAN_OR_EQUALS` |  |
| `EQUALS` |  |
| `NOT_EQUALS` |  |
| `CONTAINS` |  |
| `NOT_CONTAINS` |  |
| `EXISTS` |  |
| `NOT_EXISTS` |  |
| `BEGINS_WITH` |  |

### DocumentEnrichmentConfiguration

- Kind: structure
- Provides the configuration information for altering document metadata and content during the document ingestion process.<br>For more information, see [Custom document enrichment](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/custom-document-enrichment.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inlineConfigurations` | list<[InlineDocumentEnrichmentConfiguration](shapes-1.md#inlinedocumentenrichmentconfiguration)> | no | length 1..100 | Configuration information to alter document attributes or metadata fields and content when ingesting documents into Amazon Q Business. |
| `preExtractionHookConfiguration` | [HookConfiguration](shapes-1.md#hookconfiguration) | no |  |  |
| `postExtractionHookConfiguration` | [HookConfiguration](shapes-1.md#hookconfiguration) | no |  |  |

### DocumentStatus

- Kind: enum

| Value | Description |
|---|---|
| `RECEIVED` |  |
| `PROCESSING` |  |
| `INDEXED` |  |
| `UPDATED` |  |
| `FAILED` |  |
| `DELETING` |  |
| `DELETED` |  |
| `DOCUMENT_FAILED_TO_INDEX` |  |

### EligibleDataSource

- Kind: structure
- The identifier of the data source Amazon Q Business will generate responses from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `indexId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index the data source is attached to. |
| `dataSourceId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source. |

### EncryptionConfiguration

- Kind: structure
- Provides the identifier of the KMS key used to encrypt data indexed by Amazon Q Business. Amazon Q Business doesn't support asymmetric keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyId` | string | no | length 1..2048; sensitive | The identifier of the KMS key. Amazon Q Business doesn't support asymmetric keys. |

### EndOfInputEvent

- Kind: structure
- The end of the streaming input for the `Chat` API.

(no members)

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `InternalError` |  |
| `InvalidRequest` |  |
| `ResourceInactive` |  |
| `ResourceNotFound` |  |

### ErrorDetail

- Kind: structure
- Provides information about a Amazon Q Business request error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorMessage` | string | no | length 1..2048; pattern `^[\s\S]*$` | The message explaining the Amazon Q Business request error. |
| `errorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | The code associated with the Amazon Q Business request error. |

### ExternalResourceException

- Kind: structure (error, client, HTTP 424)
- An external resource that you configured with your application is returning errors and preventing this operation from succeeding. Fix those errors and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..2048; pattern `^[\s\S]*$` |  |

### FailedAttachmentEvent

- Kind: structure
- A failed file upload during web experience chat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversationId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the conversation associated with the failed file upload. |
| `userMessageId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the end user chat message associated with the file upload. |
| `systemMessageId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the AI-generated message associated with the file upload. |
| `attachment` | [AttachmentOutput](shapes-1.md#attachmentoutput) | no |  |  |

### FailedDocument

- Kind: structure
- A list of documents that could not be removed from an Amazon Q Business index. Each entry contains an error message that indicates why the document couldn't be removed from the index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..1825; pattern `^\P{C}*$` | The identifier of the document that couldn't be removed from the Amazon Q Business index. |
| `error` | [ErrorDetail](shapes-1.md#errordetail) | no |  | An explanation for why the document couldn't be removed from the index. |
| `dataSourceId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business data source connector that contains the failed document. |

### GroupStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `SUCCEEDED` |  |
| `PROCESSING` |  |
| `DELETING` |  |
| `DELETED` |  |

### GroupStatusDetail

- Kind: structure
- Provides the details of a group's status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [GroupStatus](shapes-1.md#groupstatus) | no |  | The status of a group. |
| `lastUpdatedAt` | timestamp | no |  | The Unix timestamp when the Amazon Q Business application was last updated. |
| `errorDetail` | [ErrorDetail](shapes-1.md#errordetail) | no |  | The details of an error associated a group status. |

### GroupSummary

- Kind: structure
- Summary information for groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupName` | string | no | length 1..1024; pattern `^\P{C}*$` | The name of the group the summary information is for. |

### HallucinationReductionConfiguration

- Kind: structure
- Configuration information required to setup hallucination reduction. For more information, see [hallucination reduction](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/hallucination-reduction.html).<br>Note:<br>The hallucination reduction feature won't work if chat orchestration controls are enabled for your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hallucinationReductionControl` | [HallucinationReductionControl](shapes-1.md#hallucinationreductioncontrol) | no |  | Controls whether hallucination reduction has been enabled or disabled for your application. The default status is `DISABLED`. |

### HallucinationReductionControl

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### HookConfiguration

- Kind: structure
- Provides the configuration information for invoking a Lambda function in Lambda to alter document metadata and content when ingesting documents into Amazon Q Business.<br>You can configure your Lambda function using the `PreExtractionHookConfiguration` parameter if you want to apply advanced alterations on the original or raw documents.<br>If you want to apply advanced alterations on the Amazon Q Business structured documents, you must configure your Lambda function using `PostExtractionHookConfiguration`.<br>You can only invoke one Lambda function. However, this function can invoke other functions it requires.<br>For more information, see [Custom document enrichment](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/custom-document-enrichment.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invocationCondition` | [DocumentAttributeCondition](shapes-1.md#documentattributecondition) | no |  | The condition used for when a Lambda function should be invoked.<br>For example, you can specify a condition that if there are empty date-time values, then Amazon Q Business should invoke a function that inserts the current date-time. |
| `lambdaArn` | string | no | length 1..2048; pattern `^arn:[a-z0-9-\.]{1,63}:lambda:[a-z-]*-[0-9]:[0-9]{12}:function:[a-zA-Z0-9-_]+(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})?(:[a-zA-Z0-9-_]+)?$` | The Amazon Resource Name (ARN) of the Lambda function during ingestion. For more information, see [Using Lambda functions for Amazon Q Business document enrichment](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/cde-lambda-operations.html). |
| `s3BucketName` | string | no | length 1..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | Stores the original, raw documents or the structured, parsed documents before and after altering them. For more information, see [Data contracts for Lambda functions](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/cde-lambda-operations.html#cde-lambda-operations-data-contracts). |
| `roleArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of a role with permission to run `PreExtractionHookConfiguration` and `PostExtractionHookConfiguration` for altering document metadata and content during the document ingestion process. |

### IdcAuthConfiguration

- Kind: structure
- Information about the IAM Identity Center Application used to configure authentication for a plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idcApplicationArn` | string | yes | length 10..1224; pattern `^arn:[a-z0-9-\.]{1,63}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The Amazon Resource Name (ARN) of the IAM Identity Center Application used to configure authentication. |
| `roleArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the IAM role with permissions to perform actions on Amazon Web Services services on your behalf. |

### IdentityType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_IAM_IDP_SAML` |  |
| `AWS_IAM_IDP_OIDC` |  |
| `AWS_IAM_IDC` |  |
| `AWS_QUICKSIGHT_IDP` |  |
| `ANONYMOUS` |  |

### ImageExtractionConfiguration

- Kind: structure
- The configuration for extracting semantic meaning from images in documents. For more information, see [Extracting semantic meaning from images and visuals](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/extracting-meaning-from-images.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageExtractionStatus` | [ImageExtractionStatus](shapes-1.md#imageextractionstatus) | yes |  | Specify whether to extract semantic meaning from images and visuals from documents. |

### ImageExtractionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ImageSourceDetails

- Kind: structure
- Details about an image source, including its identifier and format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mediaId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | Unique identifier for the image file. |
| `mediaMimeType` | string | no | length 1..2048 | The MIME type of the image file. |

### Index

- Kind: structure
- Summary information for your Amazon Q Business index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the index. |
| `indexId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier for the index. |
| `createdAt` | timestamp | no |  | The Unix timestamp when the index was created. |
| `updatedAt` | timestamp | no |  | The Unix timestamp when the index was last updated. |
| `status` | [IndexStatus](shapes-1.md#indexstatus) | no |  | The current status of the index. When the status is `ACTIVE`, the index is ready. |

### IndexCapacityConfiguration

- Kind: structure
- Provides information about index capacity configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `units` | integer | no | range 1.. | The number of storage units configured for an Amazon Q Business index. |

### IndexStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |
| `UPDATING` |  |

### IndexType

- Kind: enum

| Value | Description |
|---|---|
| `ENTERPRISE` |  |
| `STARTER` |  |

### InlineDocumentEnrichmentConfiguration

- Kind: structure
- Provides the configuration information for applying basic logic to alter document metadata and content when ingesting documents into Amazon Q Business.<br>To apply advanced logic, to go beyond what you can do with basic logic, see [`HookConfiguration`](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_HookConfiguration.html).<br>For more information, see [Custom document enrichment](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/custom-document-enrichment.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `condition` | [DocumentAttributeCondition](shapes-1.md#documentattributecondition) | no |  |  |
| `target` | [DocumentAttributeTarget](shapes-1.md#documentattributetarget) | no |  |  |
| `documentContentOperator` | [DocumentContentOperator](shapes-1.md#documentcontentoperator) | no |  | `TRUE` to delete content if the condition used for the target attribute is met. |

### InstructionCollection

- Kind: structure
- A set of instructions that define how Amazon Q Business should generate and format responses to user queries. This collection includes parameters for controlling response characteristics such as length, audience targeting, perspective, style, identity, tone, and custom instructions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseLength` | string | no | length 5..1000; pattern `^[\s\S]*$` | Specifies the desired length of responses generated by Amazon Q Business. This parameter allows administrators to control whether responses are concise and brief or more detailed and comprehensive. |
| `targetAudience` | string | no | length 5..1000; pattern `^[\s\S]*$` | Defines the intended audience for the responses, allowing Amazon Q Business to tailor its language, terminology, and explanations appropriately. This could range from technical experts to general users with varying levels of domain knowledge. |
| `perspective` | string | no | length 5..1000; pattern `^[\s\S]*$` | Determines the point of view or perspective from which Amazon Q Business generates responses, such as first-person, second-person, or third-person perspective, affecting how information is presented to users. |
| `outputStyle` | string | no | length 5..1000; pattern `^[\s\S]*$` | Specifies the formatting and structural style of responses, such as bullet points, paragraphs, step-by-step instructions, or other organizational formats that enhance readability and comprehension. |
| `identity` | string | no | length 5..1000; pattern `^[\s\S]*$` | Defines the persona or identity that Amazon Q Business should adopt when responding to users, allowing for customization of the assistant's character, role, or representation within an organization. |
| `tone` | string | no | length 5..1000; pattern `^[\s\S]*$` | Controls the emotional tone and communication style of responses, such as formal, casual, technical, friendly, or professional, to align with organizational communication standards and user expectations. |
| `customInstructions` | string | no | length 5..1000; pattern `^[\s\S]*$` | Allows administrators to provide specific, custom instructions that guide how Amazon Q Business should respond in particular scenarios or to certain types of queries, enabling fine-grained control over response generation. |
| `examples` | string | no | length 5..1000; pattern `^[\s\S]*$` | Provides sample responses or templates that Amazon Q Business can reference when generating responses, helping to establish consistent patterns and formats for different types of user queries. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An issue occurred with the internal server used for your Amazon Q Business service. Wait some minutes and try again, or contact [Support](http://aws.amazon.com/contact-us/) for help.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..2048; pattern `^[\s\S]*$` |  |

### KendraIndexConfiguration

- Kind: structure
- Stores an Amazon Kendra index as a retriever.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `indexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Kendra index. |

### LicenseNotFoundException

- Kind: structure (error, client, HTTP 400)
- You don't have permissions to perform the action because your license is inactive. Ask your admin to activate your license and try again after your licence is active.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..2048; pattern `^[\s\S]*$` |  |

### MediaTooLargeException

- Kind: structure (error, client, HTTP 400)
- The requested media object is too large to be returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..2048; pattern `^[\s\S]*$` |  |

### MemberGroup

- Kind: structure
- The sub groups that belong to a group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupName` | string | yes | length 1..1024; pattern `^\P{C}*$` | The name of the sub group. |
| `type` | [MembershipType](shapes-1.md#membershiptype) | no |  | The type of the sub group. |

### MemberRelation

- Kind: enum

| Value | Description |
|---|---|
| `AND` |  |
| `OR` |  |

### MemberUser

- Kind: structure
- The users that belong to a group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | yes | length 1..1024; pattern `^\P{C}*$` | The identifier of the user you want to map to a group. |
| `type` | [MembershipType](shapes-1.md#membershiptype) | no |  | The type of the user. |

### MembershipType

- Kind: enum

| Value | Description |
|---|---|
| `INDEX` |  |
| `DATASOURCE` |  |

### MessageType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `SYSTEM` |  |

### MessageUsefulness

- Kind: enum

| Value | Description |
|---|---|
| `USEFUL` |  |
| `NOT_USEFUL` |  |

### MessageUsefulnessFeedback

- Kind: structure
- End user feedback on an AI-generated web experience chat message usefulness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usefulness` | [MessageUsefulness](shapes-1.md#messageusefulness) | yes |  | The usefulness value assigned by an end user to a message. |
| `reason` | [MessageUsefulnessReason](shapes-1.md#messageusefulnessreason) | no |  | The reason for a usefulness rating. |
| `comment` | string | no | length 0..1000; pattern `^\P{C}*$` | A comment given by an end user on the usefulness of an AI-generated chat message. |
| `submittedAt` | timestamp | yes |  | The timestamp for when the feedback was submitted. |

### MessageUsefulnessReason

- Kind: enum

| Value | Description |
|---|---|
| `NOT_FACTUALLY_CORRECT` |  |
| `HARMFUL_OR_UNSAFE` |  |
| `INCORRECT_OR_MISSING_SOURCES` |  |
| `NOT_HELPFUL` |  |
| `FACTUALLY_CORRECT` |  |
| `COMPLETE` |  |
| `RELEVANT_SOURCES` |  |
| `HELPFUL` |  |
| `NOT_BASED_ON_DOCUMENTS` |  |
| `NOT_COMPLETE` |  |
| `NOT_CONCISE` |  |
| `OTHER` |  |

### NoAuthConfiguration

- Kind: structure
- Information about invoking a custom plugin without any authentication or authorization requirement.

(no members)

### NumberAttributeBoostingConfiguration

- Kind: structure
- Provides information on boosting `NUMBER` type document attributes.<br>In the current boosting implementation, boosting focuses primarily on `DATE` attributes for recency and `STRING` attributes for source prioritization. `NUMBER` attributes can serve as additional boosting factors when needed, but are not supported when using `NativeIndexConfiguration` version 2.<br>For more information on how boosting document attributes work in Amazon Q Business, see [Boosting using document attributes](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/metadata-boosting.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `boostingLevel` | [DocumentAttributeBoostingLevel](shapes-1.md#documentattributeboostinglevel) | yes |  | Specifies the priority of boosted document attributes in relation to other boosted attributes. This parameter determines how strongly the attribute influences document ranking in search results. `NUMBER` attributes can serve as additional boosting factors when needed, but are not supported when using `NativeIndexConfiguration` version 2. |
| `boostingType` | [NumberAttributeBoostingType](shapes-1.md#numberattributeboostingtype) | no |  | Specifies whether higher or lower numeric values should be prioritized when boosting. Valid values are ASCENDING (higher numbers are more important) and DESCENDING (lower numbers are more important). |

### NumberAttributeBoostingType

- Kind: enum

| Value | Description |
|---|---|
| `PRIORITIZE_LARGER_VALUES` |  |
| `PRIORITIZE_SMALLER_VALUES` |  |

### OAuth2ClientCredentialConfiguration

- Kind: structure
- Information about the OAuth 2.0 authentication credential/token used to configure a plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the Secrets Manager secret that stores the OAuth 2.0 credentials/token used for plugin configuration. |
| `roleArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of an IAM role used by Amazon Q Business to access the OAuth 2.0 authentication credentials stored in a Secrets Manager secret. |
| `authorizationUrl` | string | no | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The redirect URL required by the OAuth 2.0 protocol for Amazon Q Business to authenticate a plugin user through a third party authentication server. |
| `tokenUrl` | string | no | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The URL required by the OAuth 2.0 protocol to exchange an end user authorization code for an access token. |

### OpenIDConnectProviderConfiguration

- Kind: structure
- Information about the OIDC-compliant identity provider (IdP) used to authenticate end users of an Amazon Q Business web experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretsArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of a Secrets Manager secret containing the OIDC client secret. |
| `secretsRole` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | An IAM role with permissions to access KMS to decrypt the Secrets Manager secret containing your OIDC client secret. |

### OrchestrationConfiguration

- Kind: structure
- Configuration information required to enable chat orchestration for your Amazon Q Business application.<br>Note:<br>Chat orchestration is optimized to work for English language content. For more details on language support in Amazon Q Business, see [Supported languages](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/supported-languages.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `control` | [OrchestrationControl](shapes-1.md#orchestrationcontrol) | yes |  | Status information about whether chat orchestration is activated or deactivated for your Amazon Q Business application. |

### OrchestrationControl

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### OutputFormat

- Kind: enum

| Value | Description |
|---|---|
| `RAW` |  |
| `EXTRACTED` |  |

### PermissionCondition

- Kind: structure
- Defines a condition that restricts when a permission is effective. Conditions allow you to control access based on specific attributes of the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conditionOperator` | [PermissionConditionOperator](shapes-1.md#permissionconditionoperator) | yes |  | The operator to use for the condition evaluation. This determines how the condition values are compared. |
| `conditionKey` | string | yes | pattern `^aws:[a-zA-Z][a-zA-Z0-9-/:]*$` | The key for the condition. This identifies the attribute that the condition applies to. |
| `conditionValues` | list<string> | yes | length 1..1 | The values to compare against using the specified condition operator. |

### PermissionConditionOperator

- Kind: enum

| Value | Description |
|---|---|
| `StringEquals` |  |

### PersonalizationConfiguration

- Kind: structure
- Configuration information about chat response personalization. For more information, see [Personalizing chat responses](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/personalizing-chat-responses.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `personalizationControlMode` | [PersonalizationControlMode](shapes-1.md#personalizationcontrolmode) | yes |  | An option to allow Amazon Q Business to customize chat responses using user specific metadata—specifically, location and job information—in your IAM Identity Center instance. |

### PersonalizationControlMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### PluginAuthConfiguration

- Kind: union
- Authentication configuration information for an Amazon Q Business plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `basicAuthConfiguration` | [BasicAuthConfiguration](shapes-1.md#basicauthconfiguration) | no |  | Information about the basic authentication credentials used to configure a plugin. |
| `oAuth2ClientCredentialConfiguration` | [OAuth2ClientCredentialConfiguration](shapes-1.md#oauth2clientcredentialconfiguration) | no |  | Information about the OAuth 2.0 authentication credential/token used to configure a plugin. |
| `noAuthConfiguration` | [NoAuthConfiguration](shapes-1.md#noauthconfiguration) | no |  | Information about invoking a custom plugin without any authentication. |
| `idcAuthConfiguration` | [IdcAuthConfiguration](shapes-1.md#idcauthconfiguration) | no |  | Information about the IAM Identity Center Application used to configure authentication for a plugin. |

### PluginBuildStatus

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |

### PluginConfiguration

- Kind: structure
- Configuration information required to invoke chat in `PLUGIN_MODE`.<br>For more information, see [Admin controls and guardrails](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/guardrails.html), [Plugins](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/plugins.html), and [Conversation settings](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/using-web-experience.html#chat-source-scope).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pluginId` | string | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the plugin you want to use. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qbusiness/service/2023-11-27/qbusiness-2023-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

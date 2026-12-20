---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qbusiness/service/2023-11-27/qbusiness-2023-11-27.json
---

# QBusiness data types (qbusiness) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `qbusiness`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qbusiness/service/2023-11-27/qbusiness-2023-11-27.json#L13709-L13719 (shape `ResponseConfigurationType`, lines 13709-13719 of the model file, verbatim):

```json
    "com.amazonaws.qbusiness#ResponseConfigurationType": {
      "type": "enum",
      "members": {
        "ALL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ALL"
          }
        }
      }
    },
```

## Options / Props

### APISchema

- Kind: union
- Contains details about the OpenAPI schema for a custom plugin. For more information, see [custom plugin OpenAPI schemas](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/custom-plugin.html#plugins-api-schema). You can either include the schema directly in the payload field or you can upload it to an S3 bucket and specify the S3 bucket location in the `s3` field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `payload` | string | no | sensitive | The JSON or YAML-formatted payload defining the OpenAPI schema for a custom plugin. |
| `s3` | [S3](shapes-2.md#s3) | no |  | Contains details about the S3 object containing the OpenAPI schema for a custom plugin. The schema could be in either JSON or YAML format. |

### AccessConfiguration

- Kind: structure
- Used to configure access permissions for a document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessControls` | list<[AccessControl](shapes-2.md#accesscontrol)> | yes |  | A list of `AccessControlList` objects. |
| `memberRelation` | [MemberRelation](shapes-1.md#memberrelation) | no |  | Describes the member relation within the `AccessControlList` object. |

### AccessControl

- Kind: structure
- A list of principals. Each principal can be either a `USER` or a `GROUP` and can be designated document access permissions of either `ALLOW` or `DENY`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principals` | list<[Principal](shapes-2.md#principal)> | yes |  | Contains a list of principals, where a principal can be either a `USER` or a `GROUP`. Each principal can be have the following type of document access: `ALLOW` or `DENY`. |
| `memberRelation` | [MemberRelation](shapes-1.md#memberrelation) | no |  | Describes the member relation within a principal list. |

### ActionReview

- Kind: structure
- An output event that Amazon Q Business returns to an user who wants to perform a plugin action during a non-streaming chat conversation. It contains information about the selected action with a list of possible user input fields, some pre-populated by Amazon Q Business.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pluginId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the plugin associated with the action review. |
| `pluginType` | [PluginType](shapes-2.md#plugintype) | no |  | The type of plugin. |
| `payload` | map<string, [ActionReviewPayloadField](shapes-1.md#actionreviewpayloadfield)> | no |  | Field values that an end user needs to provide to Amazon Q Business for Amazon Q Business to perform the requested plugin action. |
| `payloadFieldNameSeparator` | string | no | length 1..1 | A string used to retain information about the hierarchical contexts within an action review payload. |

### ActionReviewEvent

- Kind: structure
- An output event that Amazon Q Business returns to an user who wants to perform a plugin action during a streaming chat conversation. It contains information about the selected action with a list of possible user input fields, some pre-populated by Amazon Q Business.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversationId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the conversation with which the action review event is associated. |
| `userMessageId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the conversation with which the plugin action is associated. |
| `systemMessageId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of an Amazon Q Business AI generated associated with the action review event. |
| `pluginId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the plugin associated with the action review event. |
| `pluginType` | [PluginType](shapes-2.md#plugintype) | no |  | The type of plugin. |
| `payload` | map<string, [ActionReviewPayloadField](shapes-1.md#actionreviewpayloadfield)> | no |  | Field values that an end user needs to provide to Amazon Q Business for Amazon Q Business to perform the requested plugin action. |
| `payloadFieldNameSeparator` | string | no | length 1..1 | A string used to retain information about the hierarchical contexts within an action review event payload. |

### Application

- Kind: structure
- Summary information for an Amazon Q Business application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the Amazon Q Business application. |
| `applicationId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier for the Amazon Q Business application. |
| `createdAt` | timestamp | no |  | The Unix timestamp when the Amazon Q Business application was created. |
| `updatedAt` | timestamp | no |  | The Unix timestamp when the Amazon Q Business application was last updated. |
| `status` | [ApplicationStatus](shapes-1.md#applicationstatus) | no |  | The status of the Amazon Q Business application. The application is ready to use when the status is `ACTIVE`. |
| `identityType` | [IdentityType](shapes-1.md#identitytype) | no |  | The authentication type being used by a Amazon Q Business application. |
| `quickSightConfiguration` | [QuickSightConfiguration](shapes-2.md#quicksightconfiguration) | no |  | The Amazon Quick Suite configuration for an Amazon Q Business application that uses Quick Suite as the identity provider. |

### AutoSubscriptionConfiguration

- Kind: structure
- Subscription configuration information for an Amazon Q Business application using IAM identity federation for user management.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoSubscribe` | [AutoSubscriptionStatus](shapes-1.md#autosubscriptionstatus) | yes |  | Describes whether automatic subscriptions are enabled for an Amazon Q Business application using IAM identity federation for user management. |
| `defaultSubscriptionType` | [SubscriptionType](shapes-2.md#subscriptiontype) | no |  | Describes the default subscription type assigned to an Amazon Q Business application using IAM identity federation for user management. If the value for `autoSubscribe` is set to `ENABLED` you must select a value for this field. |

### ChatInputStream

- Kind: union
- The streaming input for the `Chat` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configurationEvent` | [ConfigurationEvent](shapes-1.md#configurationevent) | no |  | A configuration event activated by an end user request to select a specific chat mode. |
| `textEvent` | [TextInputEvent](shapes-2.md#textinputevent) | no |  | Information about the payload of the `ChatInputStream` event containing the end user message input. |
| `attachmentEvent` | [AttachmentInputEvent](shapes-1.md#attachmentinputevent) | no |  | A request by an end user to upload a file during chat. |
| `actionExecutionEvent` | [ActionExecutionEvent](shapes-1.md#actionexecutionevent) | no |  | A request from an end user to perform an Amazon Q Business plugin action. |
| `endOfInputEvent` | [EndOfInputEvent](shapes-1.md#endofinputevent) | no |  | The end of the streaming input for the `Chat` API. |
| `authChallengeResponseEvent` | [AuthChallengeResponseEvent](shapes-1.md#authchallengeresponseevent) | no |  | An authentication verification event response by a third party authentication server to Amazon Q Business. |

### ChatOutputStream

- Kind: union
- The streaming output for the `Chat` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textEvent` | [TextOutputEvent](shapes-2.md#textoutputevent) | no |  | Information about the payload of the `ChatOutputStream` event containing the AI-generated message output. |
| `metadataEvent` | [MetadataEvent](shapes-2.md#metadataevent) | no |  | A metadata event for a AI-generated text output message in a Amazon Q Business conversation. |
| `actionReviewEvent` | [ActionReviewEvent](shapes-2.md#actionreviewevent) | no |  | A request from Amazon Q Business to the end user for information Amazon Q Business needs to successfully complete a requested plugin action. |
| `failedAttachmentEvent` | [FailedAttachmentEvent](shapes-1.md#failedattachmentevent) | no |  | A failed file upload event during a web experience chat. |
| `authChallengeRequestEvent` | [AuthChallengeRequestEvent](shapes-1.md#authchallengerequestevent) | no |  | An authentication verification event activated by an end user request to use a custom plugin. |

### ChatResponseConfigurationDetail

- Kind: structure
- Detailed information about a chat response configuration, including comprehensive settings and parameters that define how Amazon Q Business generates and formats responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseConfigurations` | map<[ResponseConfigurationType](shapes-2.md#responseconfigurationtype), [ResponseConfiguration](shapes-2.md#responseconfiguration)> | no | length 1..1 | A collection of specific response configuration settings that collectively define how responses are generated, formatted, and presented to users in chat interactions. |
| `responseConfigurationSummary` | string | no | length 1..2048 | A summary of the response configuration details, providing a concise overview of the key parameters and settings that define the response generation behavior. |
| `status` | [ChatResponseConfigurationStatus](shapes-1.md#chatresponseconfigurationstatus) | no |  | The current status of the chat response configuration, indicating whether it is active, pending, or in another state that affects its availability for use. |
| `error` | [ErrorDetail](shapes-1.md#errordetail) | no |  |  |
| `updatedAt` | timestamp | no |  | The timestamp indicating when the detailed chat response configuration was last modified, helping administrators track changes and maintain version awareness. |

### ContentSource

- Kind: union
- Specifies the source of content to search in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retriever` | [RetrieverContentSource](shapes-2.md#retrievercontentsource) | no |  | The retriever to use as the content source. |

### CustomPluginConfiguration

- Kind: structure
- Configuration information required to create a custom plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | yes | length 1..200 | A description for your custom plugin configuration. |
| `apiSchemaType` | [APISchemaType](shapes-1.md#apischematype) | yes |  | The type of OpenAPI schema to use. |
| `apiSchema` | [APISchema](shapes-2.md#apischema) | no |  | Contains either details about the S3 object containing the OpenAPI schema for the action group or the JSON or YAML-formatted payload defining the schema. |

### Document

- Kind: structure
- A document in an Amazon Q Business application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..1825; pattern `^\P{C}*$` | The identifier of the document. |
| `attributes` | list<[DocumentAttribute](shapes-1.md#documentattribute)> | no | length 1..500 | Custom attributes to apply to the document for refining Amazon Q Business web experience responses. |
| `content` | [DocumentContent](shapes-2.md#documentcontent) | no |  | The contents of the document. |
| `contentType` | [ContentType](shapes-1.md#contenttype) | no |  | The file type of the document in the Blob field.<br>If you want to index snippets or subsets of HTML documents instead of the entirety of the HTML documents, you add the `HTML` start and closing tags (`<HTML>content</HTML>`) around the content. |
| `title` | string | no | length 1..1024 | The title of the document. |
| `accessConfiguration` | [AccessConfiguration](shapes-2.md#accessconfiguration) | no |  | Configuration information for access permission to a document. |
| `documentEnrichmentConfiguration` | [DocumentEnrichmentConfiguration](shapes-1.md#documentenrichmentconfiguration) | no |  | The configuration information for altering document metadata and content during the document ingestion process. |
| `mediaExtractionConfiguration` | [MediaExtractionConfiguration](shapes-2.md#mediaextractionconfiguration) | no |  | The configuration for extracting information from media in the document. |

### DocumentAttributeBoostingConfiguration

- Kind: union
- Provides information on boosting supported Amazon Q Business document attribute types. When an end user chat query matches document attributes that have been boosted, Amazon Q Business prioritizes generating responses from content that matches the boosted document attributes.<br>In version 2, boosting uses numeric values (ONE, TWO) to indicate priority tiers that establish clear hierarchical relationships between boosted attributes. This allows for more precise control over how different attributes influence search results.<br>Note:<br>For `STRING` and `STRING_LIST` type document attributes to be used for boosting on the console and the API, they must be enabled for search using the [DocumentAttributeConfiguration](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeConfiguration.html) object of the [UpdateIndex](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_UpdateIndex.html) API. If you haven't enabled searching on these attributes, you can't boost attributes of these data types on either the console or the API.<br>For more information on how boosting document attributes work in Amazon Q Business, see [Boosting using document attributes](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/metadata-boosting.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numberConfiguration` | [NumberAttributeBoostingConfiguration](shapes-1.md#numberattributeboostingconfiguration) | no |  | Provides information on boosting `NUMBER` type document attributes.<br>`NUMBER` attributes are not supported when using `NativeIndexConfiguration` version 2, which focuses on `DATE` attributes for recency and `STRING` attributes for source prioritization. |
| `stringConfiguration` | [StringAttributeBoostingConfiguration](shapes-2.md#stringattributeboostingconfiguration) | no |  | Provides information on boosting `STRING` type document attributes.<br>Version 2 assigns priority tiers to `STRING` attributes, establishing clear hierarchical relationships with other boosted attributes. |
| `dateConfiguration` | [DateAttributeBoostingConfiguration](shapes-1.md#dateattributeboostingconfiguration) | no |  | Provides information on boosting `DATE` type document attributes.<br>Version 2 assigns priority tiers to `DATE` attributes, establishing clear hierarchical relationships with other boosted attributes. |
| `stringListConfiguration` | [StringListAttributeBoostingConfiguration](shapes-2.md#stringlistattributeboostingconfiguration) | no |  | Provides information on boosting `STRING_LIST` type document attributes.<br>`STRING_LIST` attributes are not supported when using `NativeIndexConfiguration` version 2, which focuses on `DATE` attributes for recency and `STRING` attributes for source prioritization. |

### DocumentAttributeConfiguration

- Kind: structure
- Configuration information for document attributes. Document attributes are metadata or fields associated with your documents. For example, the company department name associated with each document.<br>For more information, see [Understanding document attributes](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/doc-attributes.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..30; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The name of the document attribute. |
| `type` | [AttributeType](shapes-1.md#attributetype) | no |  | The type of document attribute. |
| `search` | [Status](shapes-2.md#status) | no |  | Information about whether the document attribute can be used by an end user to search for information on their web experience. |

### DocumentContent

- Kind: union
- The contents of a document.<br>Note:<br>Documents have size limitations. The maximum file size for a document is 50 MB. The maximum amount of text that can be extracted from a single document is 5 MB. For more information, see [Supported document formats in Amazon Q Business](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/doc-types.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blob` | blob | no |  | The contents of the document. Documents passed to the `blob` parameter must be base64 encoded. Your code might not need to encode the document file bytes if you're using an Amazon Web Services SDK to call Amazon Q Business APIs. If you are calling the Amazon Q Business endpoint directly using REST, you must base64 encode the contents before sending. |
| `s3` | [S3](shapes-2.md#s3) | no |  | The path to the document in an Amazon S3 bucket. |

### GroupMembers

- Kind: structure
- A list of users or sub groups that belong to a group. This is for generating Amazon Q Business chat results only from document a user has access to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memberGroups` | list<[MemberGroup](shapes-1.md#membergroup)> | no |  | A list of sub groups that belong to a group. For example, the sub groups "Research", "Engineering", and "Sales and Marketing" all belong to the group "Company". |
| `memberUsers` | list<[MemberUser](shapes-1.md#memberuser)> | no |  | A list of users that belong to a group. For example, a list of interns all belong to the "Interns" group. |
| `s3PathForGroupMembers` | [S3](shapes-2.md#s3) | no |  |  |

### IdentityProviderConfiguration

- Kind: union
- Provides information about the identity provider (IdP) used to authenticate end users of an Amazon Q Business web experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `samlConfiguration` | [SamlProviderConfiguration](shapes-2.md#samlproviderconfiguration) | no |  |  |
| `openIDConnectConfiguration` | [OpenIDConnectProviderConfiguration](shapes-1.md#openidconnectproviderconfiguration) | no |  |  |

### IndexStatistics

- Kind: structure
- Provides information about the number of documents in an index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textDocumentStatistics` | [TextDocumentStatistics](shapes-2.md#textdocumentstatistics) | no |  | The number of documents indexed. |

### MediaExtractionConfiguration

- Kind: structure
- The configuration for extracting information from media in documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageExtractionConfiguration` | [ImageExtractionConfiguration](shapes-1.md#imageextractionconfiguration) | no |  | The configuration for extracting semantic meaning from images in documents. For more information, see [Extracting semantic meaning from images and visuals](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/extracting-meaning-from-images.html). |
| `audioExtractionConfiguration` | [AudioExtractionConfiguration](shapes-1.md#audioextractionconfiguration) | no |  | Configuration settings for extracting and processing audio content from media files. |
| `videoExtractionConfiguration` | [VideoExtractionConfiguration](shapes-2.md#videoextractionconfiguration) | no |  | Configuration settings for extracting and processing video content from media files. |

### Message

- Kind: structure
- A message in an Amazon Q Business web experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageId` | string | no | length 1..2048 | The identifier of the Amazon Q Business web experience message. |
| `body` | string | no | length 0..1000; pattern `^\P{C}*$}$` | The content of the Amazon Q Business web experience message. |
| `time` | timestamp | no |  | The timestamp of the first Amazon Q Business web experience message. |
| `type` | [MessageType](shapes-1.md#messagetype) | no |  | The type of Amazon Q Business message, whether `HUMAN` or `AI` generated. |
| `attachments` | list<[AttachmentOutput](shapes-1.md#attachmentoutput)> | no |  | A file directly uploaded into an Amazon Q Business web experience chat. |
| `sourceAttribution` | list<[SourceAttribution](shapes-2.md#sourceattribution)> | no |  | The source documents used to generate Amazon Q Business web experience message. |
| `actionReview` | [ActionReview](shapes-2.md#actionreview) | no |  |  |
| `actionExecution` | [ActionExecution](shapes-1.md#actionexecution) | no |  |  |

### MetadataEvent

- Kind: structure
- A metadata event for a AI-generated text output message in a Amazon Q Business conversation, containing associated metadata generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversationId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the conversation with which the generated metadata is associated. |
| `userMessageId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of an Amazon Q Business end user text input message within the conversation. |
| `systemMessageId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of an Amazon Q Business AI generated message within the conversation. |
| `sourceAttributions` | list<[SourceAttribution](shapes-2.md#sourceattribution)> | no |  | The source documents used to generate the conversation response. |
| `finalTextMessage` | string | no | length 1..2048 | The final text output message generated by the system. |

### NativeIndexConfiguration

- Kind: structure
- Configuration information for an Amazon Q Business index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `indexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier for the Amazon Q Business index. |
| `version` | long | no |  | A read-only field that specifies the version of the `NativeIndexConfiguration`.<br>Amazon Q Business introduces enhanced document retrieval capabilities in version 2 of `NativeIndexConfiguration`, focusing on streamlined metadata boosting that prioritizes recency and source relevance to deliver more accurate responses to your queries. Version 2 has the following differences from version 1:<br>- Version 2 supports a single Date field (created_at OR last_updated_at) for recency boosting<br>- Version 2 supports a single String field with an ordered list of up to 5 values<br>- Version 2 introduces number-based boost levels (ONE, TWO) alongside the text-based levels<br>- Version 2 allows specifying prioritization between Date and String fields<br>- Version 2 maintains backward compatibility with existing configurations |
| `boostingOverride` | map<string, [DocumentAttributeBoostingConfiguration](shapes-2.md#documentattributeboostingconfiguration)> | no | length 1.. | Overrides the default boosts applied by Amazon Q Business to supported document attribute data types. |

### Plugin

- Kind: structure
- Information about an Amazon Q Business plugin and its configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pluginId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the plugin. |
| `displayName` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the plugin. |
| `type` | [PluginType](shapes-2.md#plugintype) | no |  | The type of the plugin. |
| `serverUrl` | string | no | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The plugin server URL used for configuration. |
| `state` | [PluginState](shapes-2.md#pluginstate) | no |  | The current status of the plugin. |
| `buildStatus` | [PluginBuildStatus](shapes-1.md#pluginbuildstatus) | no |  | The status of the plugin. |
| `createdAt` | timestamp | no |  | The timestamp for when the plugin was created. |
| `updatedAt` | timestamp | no |  | The timestamp for when the plugin was last updated. |

### PluginState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### PluginType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_NOW` |  |
| `SALESFORCE` |  |
| `JIRA` |  |
| `ZENDESK` |  |
| `CUSTOM` |  |
| `QUICKSIGHT` |  |
| `SERVICENOW_NOW_PLATFORM` |  |
| `JIRA_CLOUD` |  |
| `SALESFORCE_CRM` |  |
| `ZENDESK_SUITE` |  |
| `ATLASSIAN_CONFLUENCE` |  |
| `GOOGLE_CALENDAR` |  |
| `MICROSOFT_TEAMS` |  |
| `MICROSOFT_EXCHANGE` |  |
| `PAGERDUTY_ADVANCE` |  |
| `SMARTSHEET` |  |
| `ASANA` |  |

### PluginTypeCategory

- Kind: enum

| Value | Description |
|---|---|
| `Customer relationship management (CRM)` |  |
| `Project management` |  |
| `Communication` |  |
| `Productivity` |  |
| `Ticketing and incident management` |  |

### PluginTypeMetadataSummary

- Kind: structure
- Summary metadata information for a Amazon Q Business plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [PluginType](shapes-2.md#plugintype) | no |  | The type of the plugin. |
| `category` | [PluginTypeCategory](shapes-2.md#plugintypecategory) | no |  | The category of the plugin type. |
| `description` | string | no | length 1..2048 | The description assigned by Amazon Q Business to a plugin. You can't modify this value. |

### Principal

- Kind: union
- Provides user and group information used for filtering documents to use for generating Amazon Q Business conversation responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `user` | [PrincipalUser](shapes-2.md#principaluser) | no |  | The user associated with the principal. |
| `group` | [PrincipalGroup](shapes-2.md#principalgroup) | no |  | The group associated with the principal. |

### PrincipalGroup

- Kind: structure
- Provides information about a group associated with the principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..1024; pattern `^\P{C}*$` | The name of the group. |
| `access` | [ReadAccessType](shapes-2.md#readaccesstype) | yes |  | Provides information about whether to allow or deny access to the principal. |
| `membershipType` | [MembershipType](shapes-1.md#membershiptype) | no |  | The type of group. |

### PrincipalUser

- Kind: structure
- Provides information about a user associated with a principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..1024; pattern `^\P{C}*$` | The identifier of the user. |
| `access` | [ReadAccessType](shapes-2.md#readaccesstype) | yes |  | Provides information about whether to allow or deny access to the principal. |
| `membershipType` | [MembershipType](shapes-1.md#membershiptype) | no |  | The type of group. |

### QAppsConfiguration

- Kind: structure
- Configuration information about Amazon Q Apps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `qAppsControlMode` | [QAppsControlMode](shapes-2.md#qappscontrolmode) | yes |  | Status information about whether end users can create and use Amazon Q Apps in the web experience. |

### QAppsControlMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### QuickSightConfiguration

- Kind: structure
- The Amazon Quick Suite configuration for an Amazon Q Business application that uses Quick Suite as the identity provider. For more information, see [Creating an Amazon Quick Suite integrated application](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/create-quicksight-integrated-application.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientNamespace` | string | yes | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The Amazon Quick Suite namespace that is used as the identity provider. For more information about Quick Suite namespaces, see [Namespace operations](https://docs.aws.amazon.com/quicksight/latest/developerguide/namespace-operations.html). |

### ReadAccessType

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### RelevantContent

- Kind: structure
- Represents a piece of content that is relevant to a search query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | string | no | length 1..2048 | The actual content of the relevant item. |
| `documentId` | string | no | length 1..1825; pattern `^\P{C}*$` | The unique identifier of the document containing the relevant content. |
| `documentTitle` | string | no | length 1..1024 | The title of the document containing the relevant content. |
| `documentUri` | string | no | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The URI of the document containing the relevant content. |
| `documentAttributes` | list<[DocumentAttribute](shapes-1.md#documentattribute)> | no | length 1..500 | Additional attributes of the document containing the relevant content. |
| `scoreAttributes` | [ScoreAttributes](shapes-2.md#scoreattributes) | no |  | Attributes related to the relevance score of the content. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The application or plugin resource you want to use doesn’t exist. Make sure you have provided the correct resource and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..2048; pattern `^[\s\S]*$` | The message describing a `ResourceNotFoundException`. |
| `resourceId` | string | yes | length 1..2048 | The identifier of the resource affected. |
| `resourceType` | string | yes | length 1..2048 | The type of the resource affected. |

### ResponseConfiguration

- Kind: structure
- Configuration settings to define how Amazon Q Business generates and formats responses to user queries. This includes customization options for response style, tone, length, and other characteristics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instructionCollection` | [InstructionCollection](shapes-1.md#instructioncollection) | no |  | A collection of instructions that guide how Amazon Q Business generates responses, including parameters for response length, target audience, perspective, output style, identity, tone, and custom instructions. |

### ResponseConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |

### ResponseScope

- Kind: enum

| Value | Description |
|---|---|
| `ENTERPRISE_CONTENT_ONLY` |  |
| `EXTENDED_KNOWLEDGE_ENABLED` |  |

### Retriever

- Kind: structure
- Summary information for the retriever used for your Amazon Q Business application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application using the retriever. |
| `retrieverId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the retriever used by your Amazon Q Business application. |
| `type` | [RetrieverType](shapes-2.md#retrievertype) | no |  | The type of your retriever. |
| `status` | [RetrieverStatus](shapes-2.md#retrieverstatus) | no |  | The status of your retriever. |
| `displayName` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of your retriever. |

### RetrieverConfiguration

- Kind: union
- Provides information on how the retriever used for your Amazon Q Business application is configured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nativeIndexConfiguration` | [NativeIndexConfiguration](shapes-2.md#nativeindexconfiguration) | no |  | Provides information on how a Amazon Q Business index used as a retriever for your Amazon Q Business application is configured. |
| `kendraIndexConfiguration` | [KendraIndexConfiguration](shapes-1.md#kendraindexconfiguration) | no |  | Provides information on how the Amazon Kendra index used as a retriever for your Amazon Q Business application is configured. |

### RetrieverContentSource

- Kind: structure
- Specifies a retriever as the content source for a search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retrieverId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the retriever to use as the content source. |

### RetrieverStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `FAILED` |  |

### RetrieverType

- Kind: enum

| Value | Description |
|---|---|
| `NATIVE_INDEX` |  |
| `KENDRA_INDEX` |  |

### Rule

- Kind: structure
- Guardrail rules for an Amazon Q Business application. Amazon Q Business supports only one rule at a time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includedUsersAndGroups` | [UsersAndGroups](shapes-2.md#usersandgroups) | no |  | Users and groups to be included in a rule. |
| `excludedUsersAndGroups` | [UsersAndGroups](shapes-2.md#usersandgroups) | no |  | Users and groups to be excluded from a rule. |
| `ruleType` | [RuleType](shapes-2.md#ruletype) | yes |  | The type of rule. |
| `ruleConfiguration` | [RuleConfiguration](shapes-2.md#ruleconfiguration) | no |  | The configuration information for a rule. |

### RuleConfiguration

- Kind: union
- Provides configuration information about a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentBlockerRule` | [ContentBlockerRule](shapes-1.md#contentblockerrule) | no |  | A rule for configuring how Amazon Q Business responds when it encounters a a blocked topic. |
| `contentRetrievalRule` | [ContentRetrievalRule](shapes-1.md#contentretrievalrule) | no |  |  |

### RuleType

- Kind: enum

| Value | Description |
|---|---|
| `CONTENT_BLOCKER_RULE` |  |
| `CONTENT_RETRIEVAL_RULE` |  |

### S3

- Kind: structure
- Information required for Amazon Q Business to find a specific file in an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 1..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the S3 bucket that contains the file. |
| `key` | string | yes | length 1..1024 | The name of the file. |

### SamlConfiguration

- Kind: structure
- Provides the SAML 2.0 compliant identity provider (IdP) configuration information Amazon Q Business needs to deploy a Amazon Q Business web experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataXML` | string | yes | length 1000..10000000; pattern `^.*$` | The metadata XML that your IdP generated. |
| `roleArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role assumed by users when they authenticate into their Amazon Q Business web experience, containing the relevant Amazon Q Business permissions for conversing with Amazon Q Business. |
| `userIdAttribute` | string | yes | length 1..256 | The user attribute name in your IdP that maps to the user email. |
| `userGroupAttribute` | string | no | length 1..256 | The group attribute name in your IdP that maps to user groups. |

### SamlProviderConfiguration

- Kind: structure
- Information about the SAML 2.0-compliant identity provider (IdP) used to authenticate end users of an Amazon Q Business web experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authenticationUrl` | string | yes | length 1..1284; pattern `^https://.*$` | The URL where Amazon Q Business end users will be redirected for authentication. |

### ScoreAttributes

- Kind: structure
- Provides information about the relevance score of content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scoreConfidence` | [ScoreConfidence](shapes-2.md#scoreconfidence) | no |  | The confidence level of the relevance score. |

### ScoreConfidence

- Kind: enum

| Value | Description |
|---|---|
| `VERY_HIGH` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `NOT_AVAILABLE` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded the set limits for your Amazon Q Business service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..2048; pattern `^[\s\S]*$` | The message describing a `ServiceQuotaExceededException`. |
| `resourceId` | string | yes | length 1..2048 | The identifier of the resource affected. |
| `resourceType` | string | yes | length 1..2048 | The type of the resource affected. |

### SnippetExcerpt

- Kind: structure
- Contains the relevant text excerpt from a source that was used to generate a citation text segment in an Amazon Q Business chat response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The relevant text excerpt from a source that was used to generate a citation text segment in an Amazon Q chat response. |

### SourceAttribution

- Kind: structure
- The documents used to generate an Amazon Q Business web experience response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | no | length 1..2048 | The title of the document which is the source for the Amazon Q Business generated response. |
| `snippet` | string | no | length 1..2048 | The content extract from the document on which the generated response is based. |
| `url` | string | no | length 1..2048 | The URL of the document which is the source for the Amazon Q Business generated response. |
| `citationNumber` | integer | no |  | The number attached to a citation in an Amazon Q Business generated response. |
| `updatedAt` | timestamp | no |  | The Unix timestamp when the Amazon Q Business application was last updated. |
| `textMessageSegments` | list<[TextSegment](shapes-2.md#textsegment)> | no |  | A text extract from a source document that is used for source attribution. |
| `documentId` | string | no | length 1..2048 | The unique identifier of the source document used in the citation, obtained from the Amazon Q Business index during chat response generation. This ID is used as input to the `GetDocumentContent` API to retrieve the actual document content for user verification. |
| `indexId` | string | no | length 1..2048 | The identifier of the index containing the source document's metadata and access control information. This links the citation back to the specific Amazon Q Business index where the document's searchable content and permissions are stored. |
| `datasourceId` | string | no | length 1..2048 | The identifier of the data source from which the document was ingested. This field is not present if the document is ingested by directly calling the BatchPutDocument API (similar to checkDocumentAccess). If the document is from a file-upload data source, the datasource will be "uploaded-docs-file-stat-datasourceid". |

### SourceDetails

- Kind: union
- Container for details about different types of media sources (image, audio, or video).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageSourceDetails` | [ImageSourceDetails](shapes-1.md#imagesourcedetails) | no |  | Details specific to image content within the source. |
| `audioSourceDetails` | [AudioSourceDetails](shapes-1.md#audiosourcedetails) | no |  | Details specific to audio content within the source. |
| `videoSourceDetails` | [VideoSourceDetails](shapes-2.md#videosourcedetails) | no |  | Details specific to video content within the source. |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### StringAttributeBoostingConfiguration

- Kind: structure
- Provides information on boosting `STRING` type document attributes.<br>Note:<br>For `STRING` and `STRING_LIST` type document attributes to be used for boosting on the console and the API, they must be enabled for search using the [DocumentAttributeConfiguration](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeConfiguration.html) object of the [UpdateIndex](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_UpdateIndex.html) API. If you haven't enabled searching on these attributes, you can't boost attributes of these data types on either the console or the API.<br>For more information on how boosting document attributes work in Amazon Q Business, see [Boosting using document attributes](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/metadata-boosting.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `boostingLevel` | [DocumentAttributeBoostingLevel](shapes-1.md#documentattributeboostinglevel) | yes |  | Specifies the priority tier ranking of boosting applied to document attributes. For version 2, this parameter indicates the relative ranking between boosted fields (ONE being highest priority, TWO being second highest, etc.) and determines the order in which attributes influence document ranking in search results. For version 1, this parameter specifies the boosting intensity. For version 2, boosting intensity (VERY HIGH, HIGH, MEDIUM, LOW, NONE) are not supported. Note that in version 2, you are not allowed to boost on only one field and make this value TWO. |
| `attributeValueBoosting` | map<string, [StringAttributeValueBoostingLevel](shapes-2.md#stringattributevalueboostinglevel)> | no | length 1..10 | Specifies specific values of a `STRING` type document attribute being boosted. When using `NativeIndexConfiguration` version 2, you can specify up to five values in order of priority. |

### StringAttributeValueBoostingLevel

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `VERY_HIGH` |  |
| `ONE` |  |
| `TWO` |  |
| `THREE` |  |
| `FOUR` |  |
| `FIVE` |  |

### StringListAttributeBoostingConfiguration

- Kind: structure
- Provides information on boosting `STRING_LIST` type document attributes.<br>In the current boosting implementation, boosting focuses primarily on `DATE` attributes for recency and `STRING` attributes for source prioritization. `STRING_LIST` attributes can serve as additional boosting factors when needed, but are not supported when using `NativeIndexConfiguration` version 2.<br>Note:<br>For `STRING` and `STRING_LIST` type document attributes to be used for boosting on the console and the API, they must be enabled for search using the [DocumentAttributeConfiguration](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_DocumentAttributeConfiguration.html) object of the [UpdateIndex](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_UpdateIndex.html) API. If you haven't enabled searching on these attributes, you can't boost attributes of these data types on either the console or the API.<br>For more information on how boosting document attributes work in Amazon Q Business, see [Boosting using document attributes](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/metadata-boosting.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `boostingLevel` | [DocumentAttributeBoostingLevel](shapes-1.md#documentattributeboostinglevel) | yes |  | Specifies the priority of boosted document attributes in relation to other boosted attributes. This parameter determines how strongly the attribute influences document ranking in search results. `STRING_LIST` attributes can serve as additional boosting factors when needed, but are not supported when using `NativeIndexConfiguration` version 2. |

### Subscription

- Kind: structure
- Information about an Amazon Q Business subscription.<br>Subscriptions are used to provide access for an IAM Identity Center user or a group to an Amazon Q Business application.<br>Amazon Q Business offers two subscription tiers: `Q_LITE` and `Q_BUSINESS`. Subscription tier determines feature access for the user. For more information on subscriptions and pricing tiers, see [Amazon Q Business pricing](https://aws.amazon.com/q/business/pricing/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subscriptionId` | string | no | length 0..1224 | The identifier of the Amazon Q Business subscription to be updated. |
| `subscriptionArn` | string | no | length 10..1224; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Q Business subscription that was updated. |
| `principal` | [SubscriptionPrincipal](shapes-2.md#subscriptionprincipal) | no |  | The IAM Identity Center `UserId` or `GroupId` of a user or group in the IAM Identity Center instance connected to the Amazon Q Business application. |
| `currentSubscription` | [SubscriptionDetails](shapes-2.md#subscriptiondetails) | no |  | The type of your current Amazon Q Business subscription. |
| `nextSubscription` | [SubscriptionDetails](shapes-2.md#subscriptiondetails) | no |  | The type of the Amazon Q Business subscription for the next month. |

### SubscriptionDetails

- Kind: structure
- The details of an Amazon Q Business subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [SubscriptionType](shapes-2.md#subscriptiontype) | no |  | The type of an Amazon Q Business subscription. |

### SubscriptionPrincipal

- Kind: union
- A user or group in the IAM Identity Center instance connected to the Amazon Q Business application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `user` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of a user in the IAM Identity Center instance connected to the Amazon Q Business application. |
| `group` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of a group in the IAM Identity Center instance connected to the Amazon Q Business application. |

### SubscriptionType

- Kind: enum

| Value | Description |
|---|---|
| `Q_LITE` |  |
| `Q_BUSINESS` |  |

### SystemMessageType

- Kind: enum

| Value | Description |
|---|---|
| `RESPONSE` |  |
| `GROUNDED_RESPONSE` |  |

### Tag

- Kind: structure
- A list of key/value pairs that identify an index, FAQ, or data source. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key for the tag. Keys are not case sensitive and must be unique for the Amazon Q Business application or data source. |
| `value` | string | yes | length 0..256 | The value associated with the tag. The value may be an empty string but it can't be null. |

### TextDocumentStatistics

- Kind: structure
- Provides information about text documents in an index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `indexedTextBytes` | long | no | range 0.. | The total size, in bytes, of the indexed documents. |
| `indexedTextDocumentCount` | integer | no | range 0.. | The number of text documents indexed. |

### TextInputEvent

- Kind: structure
- An input event for a end user message in an Amazon Q Business web experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userMessage` | string | yes |  | A user message in a text message input event. |

### TextOutputEvent

- Kind: structure
- An output event for an AI-generated response in an Amazon Q Business web experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemMessageType` | [SystemMessageType](shapes-2.md#systemmessagetype) | no |  | The type of AI-generated message in a `TextOutputEvent`. Amazon Q Business currently supports two types of messages:<br>- `RESPONSE` - The Amazon Q Business system response.<br>- `GROUNDED_RESPONSE` - The corrected, hallucination-reduced, response returned by Amazon Q Business. Available only if hallucination reduction is supported and configured for the application and detected in the end user chat query by Amazon Q Business. |
| `conversationId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the conversation with which the text output event is associated. |
| `userMessageId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of an end user message in a `TextOutputEvent`. |
| `systemMessageId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of an AI-generated message in a `TextOutputEvent`. |
| `systemMessage` | string | no | length 1..2048 | An AI-generated message in a `TextOutputEvent`. |

### TextSegment

- Kind: structure
- Provides information about a text extract in a chat response that can be attributed to a source document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `beginOffset` | integer | no |  | The zero-based location in the response string where the source attribution starts. |
| `endOffset` | integer | no |  | The zero-based location in the response string where the source attribution ends. |
| `snippetExcerpt` | [SnippetExcerpt](shapes-2.md#snippetexcerpt) | no |  | The relevant text excerpt from a source that was used to generate a citation text segment in an Amazon Q Business chat response. |
| `mediaId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$`; deprecated: Deprecated in favor of using mediaId within the respective sourceDetails field. | The identifier of the media object associated with the text segment in the source attribution. |
| `mediaMimeType` | string | no | length 1..2048; deprecated: Deprecated in favor of using mediaMimeType within the respective sourceDetails field. | The MIME type (image/png) of the media object associated with the text segment in the source attribution. |
| `sourceDetails` | [SourceDetails](shapes-2.md#sourcedetails) | no |  | Source information for a segment of extracted text, including its media type. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to throttling. Reduce the number of requests and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..2048; pattern `^[\s\S]*$` |  |

### TopicConfiguration

- Kind: structure
- The topic specific controls configured for an Amazon Q Business application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{0,35}$` | A name for your topic control configuration. |
| `description` | string | no | length 0..350; pattern `^\P{C}*$` | A description for your topic control configuration. Use this to outline how the large language model (LLM) should use this topic control configuration. |
| `exampleChatMessages` | list<string> | no | length ..5 | A list of example phrases that you expect the end user to use in relation to the topic. |
| `rules` | list<[Rule](shapes-2.md#rule)> | yes | length ..10 | Rules defined for a topic configuration. |

### UserAlias

- Kind: structure
- Aliases attached to a user id within an Amazon Q Business application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `indexId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index that the user aliases are associated with. |
| `dataSourceId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source that the user aliases are associated with. |
| `userId` | string | yes | length 1..2048 | The identifier of the user id associated with the user aliases. |

### UsersAndGroups

- Kind: structure
- Provides information about users and group names associated with a topic control rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userIds` | list<string> | no |  | The user ids associated with a topic control rule. |
| `userGroups` | list<string> | no |  | The user group names associated with a topic control rule. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input doesn't meet the constraints set by the Amazon Q Business service. Provide the correct input and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..2048; pattern `^[\s\S]*$` | The message describing the `ValidationException`. |
| `reason` | [ValidationExceptionReason](shapes-2.md#validationexceptionreason) | yes |  | The reason for the `ValidationException`. |
| `fields` | list<[ValidationExceptionField](shapes-2.md#validationexceptionfield)> | no |  | The input field(s) that failed validation. |

### ValidationExceptionField

- Kind: structure
- The input failed to meet the constraints specified by Amazon Q Business in a specified field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..2048 | The field name where the invalid entry was detected. |
| `message` | string | yes | length 1..2048 | A message about the validation exception. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `CANNOT_PARSE` |  |
| `FIELD_VALIDATION_FAILED` |  |
| `UNKNOWN_OPERATION` |  |

### VideoExtractionConfiguration

- Kind: structure
- Configuration settings for video content extraction and processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `videoExtractionStatus` | [VideoExtractionStatus](shapes-2.md#videoextractionstatus) | yes |  | The status of video extraction (ENABLED or DISABLED) for processing video content from files. |

### VideoExtractionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### VideoExtractionType

- Kind: enum

| Value | Description |
|---|---|
| `TRANSCRIPT` |  |
| `SUMMARY` |  |

### VideoSourceDetails

- Kind: structure
- Details about a video source, including its identifier, format, and time information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mediaId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | Unique identifier for the video media file. |
| `mediaMimeType` | string | no | length 1..2048 | The MIME type of the video file (e.g., video/mp4, video/avi). |
| `startTimeMilliseconds` | long | no |  | The starting timestamp in milliseconds for the relevant video segment. |
| `endTimeMilliseconds` | long | no |  | The ending timestamp in milliseconds for the relevant video segment. |
| `videoExtractionType` | [VideoExtractionType](shapes-2.md#videoextractiontype) | no |  | The type of video extraction performed on the content. |

### WebExperience

- Kind: structure
- Provides information for an Amazon Q Business web experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `webExperienceId` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of your Amazon Q Business web experience. |
| `createdAt` | timestamp | no |  | The Unix timestamp when the Amazon Q Business application was last updated. |
| `updatedAt` | timestamp | no |  | The Unix timestamp when your Amazon Q Business web experience was updated. |
| `defaultEndpoint` | string | no | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The endpoint URLs for your Amazon Q Business web experience. The URLs are unique and fully hosted by Amazon Web Services. |
| `status` | [WebExperienceStatus](shapes-2.md#webexperiencestatus) | no |  | The status of your Amazon Q Business web experience. |

### WebExperienceAuthConfiguration

- Kind: union
- Provides the authorization configuration information needed to deploy a Amazon Q Business web experience to end users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `samlConfiguration` | [SamlConfiguration](shapes-2.md#samlconfiguration) | no |  |  |

### WebExperienceSamplePromptsControlMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### WebExperienceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |
| `PENDING_AUTH_CONFIG` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qbusiness/service/2023-11-27/qbusiness-2023-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `TextSegment`: `mediaId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated in favor of using mediaId within the respective sourceDetails field.", since "2025-02-28"); `mediaMimeType` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated in favor of using mediaMimeType within the respective sourceDetails field.", since "2025-02-28").

## Related

- [README](README.md)

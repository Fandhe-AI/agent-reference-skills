---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qbusiness/service/2023-11-27/qbusiness-2023-11-27.json
---

# QBusiness operations (qbusiness) (part 2/2)

## Signature / Usage

Operations of `qbusiness` (sdkId `QBusiness`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListDataSourceSyncJobs`, built from the `smithy.api#http` trait; no values or body.

```http
GET /applications/{applicationId}/indices/{indexId}/datasources/{dataSourceId}/syncjobs HTTP/1.1
```

## Options / Props

### `ListDataSourceSyncJobs`

- Get information about an Amazon Q Business data source connector synchronization.
- HTTP: `GET /applications/{applicationId}/indices/{indexId}/datasources/{dataSourceId}/syncjobs`
- CLI: `aws qbusiness list-data-source-sync-jobs`
- boto3: `list_data_source_sync_jobs` (client `qbusiness`)
- IAM actions: `qbusiness:ListDataSourceSyncJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `history`
- Read-only

Request (`ListDataSourceSyncJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `dataSourceId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source connector. |
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application connected to the data source. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index used with the Amazon Q Business data source connector. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the `maxResults` response was incpmplete because there is more data to retriever, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of responses. |
| `maxResults` | integer | query `maxResults` | no | range 1..10 | The maximum number of synchronization jobs to return in the response. |
| `startTime` | timestamp | query `startTime` | no |  | The start time of the data source connector sync. |
| `endTime` | timestamp | query `endTime` | no |  | The end time of the data source connector sync. |
| `statusFilter` | [DataSourceSyncJobStatus](shapes-1.md#datasourcesyncjobstatus) | query `syncStatus` | no |  | Only returns synchronization jobs with the `Status` field equal to the specified status. |

Response (`ListDataSourceSyncJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `history` | list<[DataSourceSyncJob](shapes-1.md#datasourcesyncjob)> | body |  | A history of synchronization jobs for the data source connector. |
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token. You can use this token in any subsequent request to retrieve the next set of jobs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDataSources`

- Lists the Amazon Q Business data source connectors that you have created.
- HTTP: `GET /applications/{applicationId}/indices/{indexId}/datasources`
- CLI: `aws qbusiness list-data-sources`
- boto3: `list_data_sources` (client `qbusiness`)
- IAM actions: `qbusiness:ListDataSources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dataSources`
- Read-only

Request (`ListDataSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application linked to the data source connectors. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index used with one or more data source connectors. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the `maxResults` response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Q Business data source connectors. |
| `maxResults` | integer | query `maxResults` | no | range 1..10 | The maximum number of data source connectors to return. |

Response (`ListDataSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataSources` | list<[DataSource](shapes-1.md#datasource)> | body |  | An array of summary information for one or more data source connector. |
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token. You can use this token in a subsequent request to retrieve the next set of data source connectors. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDocuments`

- A list of documents attached to an index.
- HTTP: `GET /applications/{applicationId}/index/{indexId}/documents`
- CLI: `aws qbusiness list-documents`
- boto3: `list_documents` (client `qbusiness`)
- IAM actions: `qbusiness:ListDocuments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `documentDetailList`
- Read-only

Request (`ListDocumentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application id the documents are attached to. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index the documents are attached to. |
| `dataSourceIds` | list<string> | query `dataSourceIds` | no | length 1..1 | The identifier of the data sources the documents are attached to. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the `maxResults` response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of documents. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of documents to return. |

Response (`ListDocumentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `documentDetailList` | list<[DocumentDetails](shapes-1.md#documentdetails)> | body |  | A list of document details. |
| `nextToken` | string | body | length 1..800 | If the `maxResults` response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of documents. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListGroups`

- Provides a list of groups that are mapped to users.
- HTTP: `GET /applications/{applicationId}/indices/{indexId}/groups`
- CLI: `aws qbusiness list-groups`
- boto3: `list_groups` (client `qbusiness`)
- IAM actions: `qbusiness:ListGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application for getting a list of groups mapped to users. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index for getting a list of groups mapped to users. |
| `updatedEarlierThan` | timestamp | query `updatedEarlierThan` | yes |  | The timestamp identifier used for the latest `PUT` or `DELETE` action for mapping users to their groups. |
| `dataSourceId` | string | query `dataSourceId` | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source for getting a list of groups mapped to users. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of groups that are mapped to users. |
| `maxResults` | integer | query `maxResults` | no | range 1..10 | The maximum number of returned groups that are mapped to users. |

Response (`ListGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token that you can use in the subsequent request to retrieve the next set of groups that are mapped to users. |
| `items` | list<[GroupSummary](shapes-1.md#groupsummary)> | body |  | Summary information for list of groups that are mapped to users. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListIndices`

- Lists the Amazon Q Business indices you have created.
- HTTP: `GET /applications/{applicationId}/indices`
- CLI: `aws qbusiness list-indices`
- boto3: `list_indices` (client `qbusiness`)
- IAM actions: `qbusiness:ListIndices`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `indices`
- Read-only

Request (`ListIndicesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application connected to the index. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the maxResults response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Q Business indices. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of indices to return. |

Response (`ListIndicesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token that you can use in the subsequent request to retrieve the next set of indexes. |
| `indices` | list<[Index](shapes-1.md#index)> | body |  | An array of information on the items in one or more indexes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListMessages`

- Gets a list of messages associated with an Amazon Q Business web experience.
- HTTP: `GET /applications/{applicationId}/conversations/{conversationId}`
- CLI: `aws qbusiness list-messages`
- boto3: `list_messages` (client `qbusiness`)
- IAM actions: `qbusiness:ListMessages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `messages`
- Read-only

Request (`ListMessagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `conversationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business web experience conversation. |
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier for the Amazon Q Business application. |
| `userId` | string | query `userId` | no | length 1..1024; pattern `^\P{C}*$` | The identifier of the user involved in the Amazon Q Business web experience conversation. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the number of messages returned exceeds `maxResults`, Amazon Q Business returns a next token as a pagination token to retrieve the next set of messages. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of messages to return. |

Response (`ListMessagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<[Message](shapes-2.md#message)> | body |  | An array of information on one or more messages. |
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of messages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LicenseNotFoundException`](shapes-1.md#licensenotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPluginActions`

- Lists configured Amazon Q Business actions for a specific plugin in an Amazon Q Business application.
- HTTP: `GET /applications/{applicationId}/plugins/{pluginId}/actions`
- CLI: `aws qbusiness list-plugin-actions`
- boto3: `list_plugin_actions` (client `qbusiness`)
- IAM actions: `qbusiness:ListPluginActions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListPluginActionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application the plugin is attached to. |
| `pluginId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the Amazon Q Business plugin. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the number of plugin actions returned exceeds `maxResults`, Amazon Q Business returns a next token as a pagination token to retrieve the next set of plugin actions. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of plugin actions to return. |

Response (`ListPluginActionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of plugin actions. |
| `items` | list<[ActionSummary](shapes-1.md#actionsummary)> | body |  | An array of information on one or more plugin actions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPluginTypeActions`

- Lists configured Amazon Q Business actions for any plugin type—both built-in and custom.
- HTTP: `GET /pluginTypes/{pluginType}/actions`
- CLI: `aws qbusiness list-plugin-type-actions`
- boto3: `list_plugin_type_actions` (client `qbusiness`)
- IAM actions: `qbusiness:ListPluginTypeActions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListPluginTypeActionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `pluginType` | [PluginType](shapes-2.md#plugintype) | uri | yes |  | The type of the plugin. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the number of plugins returned exceeds `maxResults`, Amazon Q Business returns a next token as a pagination token to retrieve the next set of plugins. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of plugins to return. |

Response (`ListPluginTypeActionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of plugins. |
| `items` | list<[ActionSummary](shapes-1.md#actionsummary)> | body |  | An array of information on one or more plugins. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPluginTypeMetadata`

- Lists metadata for all Amazon Q Business plugin types.
- HTTP: `GET /pluginTypeMetadata`
- CLI: `aws qbusiness list-plugin-type-metadata`
- boto3: `list_plugin_type_metadata` (client `qbusiness`)
- IAM actions: `qbusiness:ListPluginTypeMetadata`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListPluginTypeMetadataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the metadata returned exceeds `maxResults`, Amazon Q Business returns a next token as a pagination token to retrieve the next set of metadata. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of plugin metadata items to return. |

Response (`ListPluginTypeMetadataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of plugin metadata. |
| `items` | list<[PluginTypeMetadataSummary](shapes-2.md#plugintypemetadatasummary)> | body |  | An array of information on plugin metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPlugins`

- Lists configured Amazon Q Business plugins.
- HTTP: `GET /applications/{applicationId}/plugins`
- CLI: `aws qbusiness list-plugins`
- boto3: `list_plugins` (client `qbusiness`)
- IAM actions: `qbusiness:ListPlugins`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `plugins`
- Read-only

Request (`ListPluginsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application the plugin is attached to. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the `maxResults` response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of plugins. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of documents to return. |

Response (`ListPluginsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..800 | If the `maxResults` response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of plugins. |
| `plugins` | list<[Plugin](shapes-2.md#plugin)> | body |  | Information about a configured plugin. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListRetrievers`

- Lists the retriever used by an Amazon Q Business application.
- HTTP: `GET /applications/{applicationId}/retrievers`
- CLI: `aws qbusiness list-retrievers`
- boto3: `list_retrievers` (client `qbusiness`)
- IAM actions: `qbusiness:ListRetrievers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `retrievers`
- Read-only

Request (`ListRetrieversRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application using the retriever. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the number of retrievers returned exceeds `maxResults`, Amazon Q Business returns a next token as a pagination token to retrieve the next set of retrievers. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of retrievers returned. |

Response (`ListRetrieversResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `retrievers` | list<[Retriever](shapes-2.md#retriever)> | body |  | An array of summary information for one or more retrievers. |
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of retrievers. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSubscriptions`

- Lists all subscriptions created in an Amazon Q Business application.
- HTTP: `GET /applications/{applicationId}/subscriptions`
- CLI: `aws qbusiness list-subscriptions`
- boto3: `list_subscriptions` (client `qbusiness`)
- IAM actions: `qbusiness:ListSubscriptions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `subscriptions`
- Read-only

Request (`ListSubscriptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application linked to the subscription. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the `maxResults` response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Q Business subscriptions. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of Amazon Q Business subscriptions to return. |

Response (`ListSubscriptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token. You can use this token in a subsequent request to retrieve the next set of subscriptions. |
| `subscriptions` | list<[Subscription](shapes-2.md#subscription)> | body |  | An array of summary information on the subscriptions configured for an Amazon Q Business application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Gets a list of tags associated with a specified resource. Amazon Q Business applications and data sources can have tags associated with them.
- HTTP: `GET /v1/tags/{resourceARN}`
- CLI: `aws qbusiness list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `qbusiness`)
- IAM actions: `qbusiness:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the Amazon Q Business application or data source to get a list of tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<[Tag](shapes-2.md#tag)> | body | length 0..200 | A list of tags associated with the Amazon Q Business application or data source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListWebExperiences`

- Lists one or more Amazon Q Business Web Experiences.
- HTTP: `GET /applications/{applicationId}/experiences`
- CLI: `aws qbusiness list-web-experiences`
- boto3: `list_web_experiences` (client `qbusiness`)
- IAM actions: `qbusiness:ListWebExperiences`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `webExperiences`
- Read-only

Request (`ListWebExperiencesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application linked to the listed web experiences. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the `maxResults` response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Q Business conversations. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of Amazon Q Business Web Experiences to return. |

Response (`ListWebExperiencesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `webExperiences` | list<[WebExperience](shapes-2.md#webexperience)> | body |  | An array of summary information for one or more Amazon Q Business experiences. |
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of messages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutFeedback`

- Enables your end user to provide feedback on their Amazon Q Business generated chat responses.
- HTTP: `POST /applications/{applicationId}/conversations/{conversationId}/messages/{messageId}/feedback`
- CLI: `aws qbusiness put-feedback`
- boto3: `put_feedback` (client `qbusiness`)
- IAM actions: `qbusiness:PutFeedback`

Request (`PutFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application associated with the feedback. |
| `userId` | string | query `userId` | no | length 1..1024; pattern `^\P{C}*$` | The identifier of the user giving the feedback. |
| `conversationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the conversation the feedback is attached to. |
| `messageId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the chat message that the feedback was given for. |
| `messageCopiedAt` | timestamp | body | no |  | The timestamp for when the feedback was recorded. |
| `messageUsefulness` | [MessageUsefulnessFeedback](shapes-1.md#messageusefulnessfeedback) | body | no |  | The feedback usefulness value given by the user to the chat message. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutGroup`

- Create, or updates, a mapping of users—who have access to a document—to groups.<br>You can also map sub groups to groups. For example, the group "Company Intellectual Property Teams" includes sub groups "Research" and "Engineering". These sub groups include their own list of users or people who work in these teams. Only users who work in research and engineering, and therefore belong in the intellectual property group, can see top-secret company documents in their Amazon Q Business chat results.<br>There are two options for creating groups, either passing group members inline or using an S3 file via the S3PathForGroupMembers field. For inline groups, there is a limit of 1000 members per group and for provided S3 files there is a limit of 100 thousand members. When creating a group using an S3 file, you provide both an S3 file and a `RoleArn` for Amazon Q Buisness to access the file.
- HTTP: `PUT /applications/{applicationId}/indices/{indexId}/groups`
- CLI: `aws qbusiness put-group`
- boto3: `put_group` (client `qbusiness`)
- IAM actions: `qbusiness:PutGroup`, `iam:PassRole`
- Idempotent

Request (`PutGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application in which the user and group mapping belongs. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index in which you want to map users to their groups. |
| `groupName` | string | body | yes | length 1..1024; pattern `^\P{C}*$` | The list that contains your users or sub groups that belong the same group. For example, the group "Company" includes the user "CEO" and the sub groups "Research", "Engineering", and "Sales and Marketing". |
| `dataSourceId` | string | body | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source for which you want to map users to their groups. This is useful if a group is tied to multiple data sources, but you only want the group to access documents of a certain data source. For example, the groups "Research", "Engineering", and "Sales and Marketing" are all tied to the company's documents stored in the data sources Confluence and Salesforce. However, "Sales and Marketing" team only needs access to customer-related documents stored in Salesforce. |
| `type` | [MembershipType](shapes-1.md#membershiptype) | body | yes |  | The type of the group. |
| `groupMembers` | [GroupMembers](shapes-2.md#groupmembers) | body | yes |  |  |
| `roleArn` | string | body | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role that has access to the S3 file that contains your list of users that belong to a group. |

Response (`PutGroupResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `SearchRelevantContent`

- Searches for relevant content in a Amazon Q Business application based on a query. This operation takes a search query text, the Amazon Q Business application identifier, and optional filters (such as content source and maximum results) as input. It returns a list of relevant content items, where each item includes the content text, the unique document identifier, the document title, the document URI, any relevant document attributes, and score attributes indicating the confidence level of the relevance.
- HTTP: `POST /applications/{applicationId}/relevant-content`
- CLI: `aws qbusiness search-relevant-content`
- boto3: `search_relevant_content` (client `qbusiness`)
- IAM actions: `qbusiness:SearchRelevantContent`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `relevantContent`

Request (`SearchRelevantContentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application to search. |
| `queryText` | string | body | yes |  | The text to search for. |
| `contentSource` | [ContentSource](shapes-2.md#contentsource) | body | yes |  | The source of content to search in. |
| `attributeFilter` | [AttributeFilter](shapes-1.md#attributefilter) | body | no |  |  |
| `maxResults` | integer | body | no | range 1..100; model default `10` | The maximum number of results to return. |
| `nextToken` | string | body | no | length 1..800 | The token for the next set of results. (You received this token from a previous call.) |

Response (`SearchRelevantContentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `relevantContent` | list<[RelevantContent](shapes-2.md#relevantcontent)> | body |  | The list of relevant content items found. |
| `nextToken` | string | body | length 1..800 | The token to use to retrieve the next set of results, if there are any. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LicenseNotFoundException`](shapes-1.md#licensenotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartDataSourceSyncJob`

- Starts a data source connector synchronization job. If a synchronization job is already in progress, Amazon Q Business returns a `ConflictException`.
- HTTP: `POST /applications/{applicationId}/indices/{indexId}/datasources/{dataSourceId}/startsync`
- CLI: `aws qbusiness start-data-source-sync-job`
- boto3: `start_data_source_sync_job` (client `qbusiness`)
- IAM actions: `qbusiness:StartDataSourceSyncJob`

Request (`StartDataSourceSyncJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `dataSourceId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source connector. |
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of Amazon Q Business application the data source is connected to. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index used with the data source connector. |

Response (`StartDataSourceSyncJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `executionId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier for a particular synchronization job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StopDataSourceSyncJob`

- Stops an Amazon Q Business data source connector synchronization job already in progress.
- HTTP: `POST /applications/{applicationId}/indices/{indexId}/datasources/{dataSourceId}/stopsync`
- CLI: `aws qbusiness stop-data-source-sync-job`
- boto3: `stop_data_source_sync_job` (client `qbusiness`)
- IAM actions: `qbusiness:StopDataSourceSyncJob`

Request (`StopDataSourceSyncJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `dataSourceId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source connector. |
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application that the data source is connected to. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index used with the Amazon Q Business data source connector. |

Response (`StopDataSourceSyncJobResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Adds the specified tag to the specified Amazon Q Business application or data source resource. If the tag already exists, the existing value is replaced with the new value.
- HTTP: `POST /v1/tags/{resourceARN}`
- CLI: `aws qbusiness tag-resource`
- boto3: `tag_resource` (client `qbusiness`)
- IAM actions: `qbusiness:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the Amazon Q Business application or data source to tag. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | yes | length 0..200 | A list of tag keys to add to the Amazon Q Business application or data source. If a tag already exists, the existing value is replaced with the new value. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Removes a tag from an Amazon Q Business application or a data source.
- HTTP: `DELETE /v1/tags/{resourceARN}`
- CLI: `aws qbusiness untag-resource`
- boto3: `untag_resource` (client `qbusiness`)
- IAM actions: `qbusiness:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the Amazon Q Business application, or data source to remove the tag from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | A list of tag keys to remove from the Amazon Q Business application or data source. If a tag key does not exist on the resource, it is ignored. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateApplication`

- Updates an existing Amazon Q Business application.<br>Note:<br>Amazon Q Business applications may securely transmit data for processing across Amazon Web Services Regions within your geography. For more information, see [Cross region inference in Amazon Q Business](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/cross-region-inference.html).<br>Note:<br>An Amazon Q Apps service-linked role will be created if it's absent in the Amazon Web Services account when `QAppsConfiguration` is enabled in the request. For more information, see [Using service-linked roles for Q Apps](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/using-service-linked-roles-qapps.html).
- HTTP: `PUT /applications/{applicationId}`
- CLI: `aws qbusiness update-application`
- boto3: `update_application` (client `qbusiness`)
- IAM actions: `qbusiness:UpdateApplication`, `iam:PassRole`
- Idempotent

Request (`UpdateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application. |
| `identityCenterInstanceArn` | string | body | no | length 10..1224; pattern `^arn:[a-z0-9-\.]{1,63}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The Amazon Resource Name (ARN) of the IAM Identity Center instance you are either creating for—or connecting to—your Amazon Q Business application. |
| `displayName` | string | body | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A name for the Amazon Q Business application. |
| `description` | string | body | no | length 0..1000; pattern `^[\s\S]*$` | A description for the Amazon Q Business application. |
| `roleArn` | string | body | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | An Amazon Web Services Identity and Access Management (IAM) role that gives Amazon Q Business permission to access Amazon CloudWatch logs and metrics. |
| `attachmentsConfiguration` | [AttachmentsConfiguration](shapes-1.md#attachmentsconfiguration) | body | no |  | An option to allow end users to upload files directly during chat. |
| `qAppsConfiguration` | [QAppsConfiguration](shapes-2.md#qappsconfiguration) | body | no |  | An option to allow end users to create and use Amazon Q Apps in the web experience. |
| `personalizationConfiguration` | [PersonalizationConfiguration](shapes-1.md#personalizationconfiguration) | body | no |  | Configuration information about chat response personalization. For more information, see [Personalizing chat responses](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/personalizing-chat-responses.html). |
| `autoSubscriptionConfiguration` | [AutoSubscriptionConfiguration](shapes-2.md#autosubscriptionconfiguration) | body | no |  | An option to enable updating the default subscription type assigned to an Amazon Q Business application using IAM identity federation for user management. |

Response (`UpdateApplicationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateChatControlsConfiguration`

- Updates a set of chat controls configured for an existing Amazon Q Business application.
- HTTP: `PATCH /applications/{applicationId}/chatcontrols` (success 200)
- CLI: `aws qbusiness update-chat-controls-configuration`
- boto3: `update_chat_controls_configuration` (client `qbusiness`)
- IAM actions: `qbusiness:UpdateChatControlsConfiguration`
- Idempotent

Request (`UpdateChatControlsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application for which the chat controls are configured. |
| `clientToken` | string | body | no | length 1..100 | A token that you provide to identify the request to update a Amazon Q Business application chat configuration. |
| `responseScope` | [ResponseScope](shapes-2.md#responsescope) | body | no |  | The response scope configured for your application. This determines whether your application uses its retrieval augmented generation (RAG) system to generate answers only from your enterprise data, or also uses the large language models (LLM) knowledge to respons to end user questions in chat. |
| `orchestrationConfiguration` | [OrchestrationConfiguration](shapes-1.md#orchestrationconfiguration) | body | no |  | The chat response orchestration settings for your application. |
| `blockedPhrasesConfigurationUpdate` | [BlockedPhrasesConfigurationUpdate](shapes-1.md#blockedphrasesconfigurationupdate) | body | no |  | The phrases blocked from chat by your chat control configuration. |
| `topicConfigurationsToCreateOrUpdate` | list<[TopicConfiguration](shapes-2.md#topicconfiguration)> | body | no | length ..10 | The configured topic specific chat controls you want to update. |
| `topicConfigurationsToDelete` | list<[TopicConfiguration](shapes-2.md#topicconfiguration)> | body | no | length ..10 | The configured topic specific chat controls you want to delete. |
| `creatorModeConfiguration` | [CreatorModeConfiguration](shapes-1.md#creatormodeconfiguration) | body | no |  | The configuration details for `CREATOR_MODE`. |
| `hallucinationReductionConfiguration` | [HallucinationReductionConfiguration](shapes-1.md#hallucinationreductionconfiguration) | body | no |  | The hallucination reduction settings for your application. |

Response (`UpdateChatControlsConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateChatResponseConfiguration`

- Updates an existing chat response configuration in an Amazon Q Business application. This operation allows administrators to modify configuration settings, display name, and response parameters to refine how the system generates responses.
- HTTP: `PUT /applications/{applicationId}/chatresponseconfigurations/{chatResponseConfigurationId}`
- CLI: `aws qbusiness update-chat-response-configuration`
- boto3: `update_chat_response_configuration` (client `qbusiness`)
- IAM actions: `qbusiness:UpdateChatResponseConfiguration`
- Idempotent

Request (`UpdateChatResponseConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application containing the chat response configuration to update. |
| `chatResponseConfigurationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the chat response configuration to update within the specified application. |
| `displayName` | string | body | no | length 1..100 | The new human-readable name to assign to the chat response configuration, making it easier to identify among multiple configurations. |
| `responseConfigurations` | map<[ResponseConfigurationType](shapes-2.md#responseconfigurationtype), [ResponseConfiguration](shapes-2.md#responseconfiguration)> | body | yes | length 1..1 | The updated collection of response configuration settings that define how Amazon Q Business generates and formats responses to user queries. |
| `clientToken` | string | body | no | length 1..2048 | A unique, case-sensitive identifier to ensure idempotency of the request. This helps prevent the same update from being processed multiple times if retries occur. |

Response (`UpdateChatResponseConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateDataAccessor`

- Updates an existing data accessor. This operation allows modifying the action configurations (the allowed actions and associated filters) and the display name of the data accessor. It does not allow changing the IAM role associated with the data accessor or other core properties of the data accessor.
- HTTP: `PUT /applications/{applicationId}/dataaccessors/{dataAccessorId}`
- CLI: `aws qbusiness update-data-accessor`
- boto3: `update_data_accessor` (client `qbusiness`)
- IAM actions: `qbusiness:UpdateDataAccessor`
- Idempotent

Request (`UpdateDataAccessorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application. |
| `dataAccessorId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the data accessor to update. |
| `actionConfigurations` | list<[ActionConfiguration](shapes-1.md#actionconfiguration)> | body | yes | length 1..10 | The updated list of action configurations specifying the allowed actions and any associated filters. |
| `authenticationDetail` | [DataAccessorAuthenticationDetail](shapes-1.md#dataaccessorauthenticationdetail) | body | no |  | The updated authentication configuration details for the data accessor. This specifies how the ISV will authenticate when accessing data through this data accessor. |
| `displayName` | string | body | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$`; sensitive | The updated friendly name for the data accessor. |

Response (`UpdateDataAccessorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateDataSource`

- Updates an existing Amazon Q Business data source connector.
- HTTP: `PUT /applications/{applicationId}/indices/{indexId}/datasources/{dataSourceId}`
- CLI: `aws qbusiness update-data-source`
- boto3: `update_data_source` (client `qbusiness`)
- IAM actions: `qbusiness:UpdateDataSource`, `iam:PassRole`
- Idempotent

Request (`UpdateDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application the data source is attached to. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index attached to the data source connector. |
| `dataSourceId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source connector. |
| `displayName` | string | body | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A name of the data source connector. |
| `configuration` | document | body | no |  |  |
| `vpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | body | no |  |  |
| `description` | string | body | no | length 0..1000; pattern `^[\s\S]*$` | The description of the data source connector. |
| `syncSchedule` | string | body | no | length ..998; pattern `^[\s\S]*$` | The chosen update frequency for your data source. |
| `roleArn` | string | body | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access the data source and required resources. |
| `documentEnrichmentConfiguration` | [DocumentEnrichmentConfiguration](shapes-1.md#documentenrichmentconfiguration) | body | no |  |  |
| `mediaExtractionConfiguration` | [MediaExtractionConfiguration](shapes-2.md#mediaextractionconfiguration) | body | no |  | The configuration for extracting information from media in documents for your data source. |

Response (`UpdateDataSourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateIndex`

- Updates an Amazon Q Business index.
- HTTP: `PUT /applications/{applicationId}/indices/{indexId}`
- CLI: `aws qbusiness update-index`
- boto3: `update_index` (client `qbusiness`)
- IAM actions: `qbusiness:UpdateIndex`
- Idempotent

Request (`UpdateIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application connected to the index. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business index. |
| `displayName` | string | body | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the Amazon Q Business index. |
| `description` | string | body | no | length 0..1000; pattern `^[\s\S]*$` | The description of the Amazon Q Business index. |
| `capacityConfiguration` | [IndexCapacityConfiguration](shapes-1.md#indexcapacityconfiguration) | body | no |  | The storage capacity units you want to provision for your Amazon Q Business index. You can add and remove capacity to fit your usage needs. |
| `documentAttributeConfigurations` | list<[DocumentAttributeConfiguration](shapes-2.md#documentattributeconfiguration)> | body | no | length 1..500 | Configuration information for document metadata or fields. Document metadata are fields or attributes associated with your documents. For example, the company department name associated with each document. For more information, see [Understanding document attributes](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/doc-attributes-types.html#doc-attributes). |

Response (`UpdateIndexResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdatePlugin`

- Updates an Amazon Q Business plugin.
- HTTP: `PUT /applications/{applicationId}/plugins/{pluginId}`
- CLI: `aws qbusiness update-plugin`
- boto3: `update_plugin` (client `qbusiness`)
- IAM actions: `qbusiness:UpdatePlugin`, `iam:PassRole`
- Idempotent

Request (`UpdatePluginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application the plugin is attached to. |
| `pluginId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the plugin. |
| `displayName` | string | body | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the plugin. |
| `state` | [PluginState](shapes-2.md#pluginstate) | body | no |  | The status of the plugin. |
| `serverUrl` | string | body | no | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The source URL used for plugin configuration. |
| `customPluginConfiguration` | [CustomPluginConfiguration](shapes-2.md#custompluginconfiguration) | body | no |  | The configuration for a custom plugin. |
| `authConfiguration` | [PluginAuthConfiguration](shapes-1.md#pluginauthconfiguration) | body | no |  | The authentication configuration the plugin is using. |

Response (`UpdatePluginResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateRetriever`

- Updates the retriever used for your Amazon Q Business application.
- HTTP: `PUT /applications/{applicationId}/retrievers/{retrieverId}`
- CLI: `aws qbusiness update-retriever`
- boto3: `update_retriever` (client `qbusiness`)
- IAM actions: `qbusiness:UpdateRetriever`, `iam:PassRole`
- Idempotent

Request (`UpdateRetrieverRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of your Amazon Q Business application. |
| `retrieverId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of your retriever. |
| `configuration` | [RetrieverConfiguration](shapes-2.md#retrieverconfiguration) | body | no |  |  |
| `displayName` | string | body | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of your retriever. |
| `roleArn` | string | body | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access the retriever and required resources. |

Response (`UpdateRetrieverResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateSubscription`

- Updates the pricing tier for an Amazon Q Business subscription. Upgrades are instant. Downgrades apply at the start of the next month. Subscription tier determines feature access for the user. For more information on subscriptions and pricing tiers, see [Amazon Q Business pricing](https://aws.amazon.com/q/business/pricing/).
- HTTP: `PUT /applications/{applicationId}/subscriptions/{subscriptionId}`
- CLI: `aws qbusiness update-subscription`
- boto3: `update_subscription` (client `qbusiness`)
- IAM actions: `qbusiness:UpdateSubscription`
- Idempotent

Request (`UpdateSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application where the subscription update should take effect. |
| `subscriptionId` | string | uri | yes | length 0..1224 | The identifier of the Amazon Q Business subscription to be updated. |
| `type` | [SubscriptionType](shapes-2.md#subscriptiontype) | body | yes |  | The type of the Amazon Q Business subscription to be updated. |

Response (`UpdateSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriptionArn` | string | body | length 10..1224; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Q Business subscription that was updated. |
| `currentSubscription` | [SubscriptionDetails](shapes-2.md#subscriptiondetails) | body |  | The type of your current Amazon Q Business subscription. |
| `nextSubscription` | [SubscriptionDetails](shapes-2.md#subscriptiondetails) | body |  | The type of the Amazon Q Business subscription for the next month. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateUser`

- Updates a information associated with a user id.
- HTTP: `PUT /applications/{applicationId}/users/{userId}`
- CLI: `aws qbusiness update-user`
- boto3: `update_user` (client `qbusiness`)
- IAM actions: `qbusiness:UpdateUser`
- Idempotent

Request (`UpdateUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application the user is attached to. |
| `userId` | string | uri | yes | length 1..2048 | The email id attached to the user. |
| `userAliasesToUpdate` | list<[UserAlias](shapes-2.md#useralias)> | body | no |  | The user aliases attached to the user id that are to be updated. |
| `userAliasesToDelete` | list<[UserAlias](shapes-2.md#useralias)> | body | no |  | The user aliases attached to the user id that are to be deleted. |

Response (`UpdateUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `userAliasesAdded` | list<[UserAlias](shapes-2.md#useralias)> | body |  | The user aliases that have been to be added to a user id. |
| `userAliasesUpdated` | list<[UserAlias](shapes-2.md#useralias)> | body |  | The user aliases attached to a user id that have been updated. |
| `userAliasesDeleted` | list<[UserAlias](shapes-2.md#useralias)> | body |  | The user aliases that have been deleted from a user id. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateWebExperience`

- Updates an Amazon Q Business web experience.
- HTTP: `PUT /applications/{applicationId}/experiences/{webExperienceId}`
- CLI: `aws qbusiness update-web-experience`
- boto3: `update_web_experience` (client `qbusiness`)
- IAM actions: `qbusiness:UpdateWebExperience`, `iam:PassRole`
- Idempotent

Request (`UpdateWebExperienceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application attached to the web experience. |
| `webExperienceId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the Amazon Q Business web experience. |
| `roleArn` | string | body | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the role with permission to access the Amazon Q Business web experience and required resources. |
| `authenticationConfiguration` | [WebExperienceAuthConfiguration](shapes-2.md#webexperienceauthconfiguration) | body | no | deprecated: Property associated with legacy SAML IdP flow. Deprecated in favor of using AWS IAM Identity Center for user management. | The authentication configuration of the Amazon Q Business web experience. |
| `title` | string | body | no | length 0..500; pattern `^[\s\S]*$` | The title of the Amazon Q Business web experience. |
| `subtitle` | string | body | no | length 0..500; pattern `^[\s\S]*$` | The subtitle of the Amazon Q Business web experience. |
| `welcomeMessage` | string | body | no | length 0..300 | A customized welcome message for an end user in an Amazon Q Business web experience. |
| `samplePromptsControlMode` | [WebExperienceSamplePromptsControlMode](shapes-2.md#webexperiencesamplepromptscontrolmode) | body | no |  | Determines whether sample prompts are enabled in the web experience for an end user. |
| `identityProviderConfiguration` | [IdentityProviderConfiguration](shapes-2.md#identityproviderconfiguration) | body | no |  | Information about the identity provider (IdP) used to authenticate end users of an Amazon Q Business web experience. |
| `origins` | list<string> | body | no | length 0..10 | Updates the website domain origins that are allowed to embed the Amazon Q Business web experience. The domain origin refers to the base URL for accessing a website including the protocol (`http/https`), the domain name, and the port number (if specified).<br>Note:<br>- Any values except `null` submitted as part of this update will replace all previous values.<br>- You must only submit a base URL and not a full path. For example, `https://docs.aws.amazon.com`. |
| `browserExtensionConfiguration` | [BrowserExtensionConfiguration](shapes-1.md#browserextensionconfiguration) | body | no |  | The browser extension configuration for an Amazon Q Business web experience.<br>Note:<br>For Amazon Q Business application using external OIDC-compliant identity providers (IdPs). The IdP administrator must add the browser extension sign-in redirect URLs to the IdP application. For more information, see [Configure external OIDC identity provider for your browser extensions.](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/browser-extensions.html). |
| `customizationConfiguration` | [CustomizationConfiguration](shapes-1.md#customizationconfiguration) | body | no |  | Updates the custom logo, favicon, font, and color used in the Amazon Q web experience. |

Response (`UpdateWebExperienceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qbusiness/service/2023-11-27/qbusiness-2023-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `UpdateWebExperience`: `authenticationConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Property associated with legacy SAML IdP flow. Deprecated in favor of using AWS IAM Identity Center for user management.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qbusiness.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Not added from the actions table of the Service Authorization Reference: the actions table links these actions to the operation's API Reference page, but they are not permissions for this API. `ListTagsForResource`: `qapps:ListTagsForResource` (linked to https://docs.aws.amazon.com/amazonq/latest/api-reference/API_ListTagsForResource.html) | `TagResource`: `qapps:TagResource` (linked to https://docs.aws.amazon.com/amazonq/latest/api-reference/API_TagResource.html) | `UntagResource`: `qapps:UntagResource` (linked to https://docs.aws.amazon.com/amazonq/latest/api-reference/API_UntagResource.html). The Amazon Q Business API Reference (Amazon Q Apps TagResource) (https://docs.aws.amazon.com/amazonq/latest/api-reference/API_qapps_TagResource.html, retrieved 2026-12-20) states "Associates tags with an Amazon Q Apps resource."; the `qapps:` actions authorize the Amazon Q Apps API (`API_qapps_*.html`), not the Q Business operations of the same names, so they are listed with the Q Apps operations (`references/api/qapps/` and `references/iam-actions/qapps.md`) even though the actions table links `qapps:TagResource`, `qapps:UntagResource` and `qapps:ListTagsForResource` to the Q Business pages.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/qbusiness/2023-11-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/qbusiness/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

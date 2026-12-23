---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qbusiness.html
---

# Amazon Q Business IAM actions, resources and condition keys (`qbusiness`)

## Signature / Usage

Use `qbusiness:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `qbusiness` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/conversation-api.html (lines 65-75 of its Markdown twin https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/conversation-api.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
   {
   "Version":"2012-10-17",
       "Statement": [
           {
               "Sid": "MyQBusinessWebsocketPolicy",
                   "Effect": "Allow",
                   "Action": "qbusiness:Chat",
                   "Resource": "*"
           }
       ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `qbusiness:AssociatePermission` | Grants permission to associate resource based policy statement to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:BatchDeleteDocument` | Grants permission to batch delete document | Write | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:BatchPutDocument` | Grants permission to batch put document | Write | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:CancelSubscription` | Grants permission to cancel a subscription | Write | application\*, subscription\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:Chat` | Grants permission to chat using an application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ChatSync` | Grants permission to chat synchronously using an application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:CheckDocumentAccess` | Grants permission to check if a user has access to a document | Read | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:CreateAnonymousWebExperienceUrl` | Grants permission to create a unique URL for anonymous Amazon Q Business web experience | Write | application\*, web-experience\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:CreateApplication` | Grants permission to create an application | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `qbusiness:CreateChatResponseConfiguration` | Grants permission to create a chat response configuration to the application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qbusiness:CreateDataAccessor` | Grants permission to create DataAccessor to the application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qbusiness:CreateDataSource` | Grants permission to create a data source for a given application and index | Write | application\*, index\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qbusiness:CreateIndex` | Grants permission to create an index for a given application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qbusiness:CreateIntegration` | Grants permission to create a new integration for a Q Business application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qbusiness:CreatePlugin` | Grants permission to create a plugin for a given application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qbusiness:CreateRetriever` | Grants permission to create a retriever for a given application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qbusiness:CreateSubscription` | Grants permission to create a subscription | Write | application\* | `aws:ResourceTag/${TagKey}`, `identitystore:GroupId`, `identitystore:UserId` |
| `qbusiness:CreateUser` | Grants permission to create a user | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:CreateWebExperience` | Grants permission to create a web experience for a given application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qbusiness:DeleteApplication` | Grants permission to delete an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteAttachment` | Grants permission to delete an attachment in the current chat context | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteChatControlsConfiguration` | Grants permission to delete chat controls configuration for an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteChatResponseConfiguration` | Grants permission to delete a chat response configuration | Write | application\*, chat-response-configuration\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteConversation` | Grants permission to delete a conversation | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteDataAccessor` | Grants permission to delete DataAccessor | Write | application\*, data-accessor\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteDataSource` | Grants permission to delete a DataSource | Write | application\*, data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteGroup` | Grants permission to delete a group | Write | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteIndex` | Grants permission to delete an index | Write | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteIntegration` | Grants permission to delete an integration for a Q Business application | Write | application\*, integration\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeletePlugin` | Grants permission to delete a plugin | Write | application\*, plugin\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteRetriever` | Grants permission to delete a retriever | Write | application\*, retriever\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteUser` | Grants permission to delete a user | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DeleteWebExperience` | Grants permission to delete a web-experience | Write | application\*, web-experience\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DisassociatePermission` | Grants permission to disassociate resource based policy statement to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetApplication` | Grants permission to get an application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetChatControlsConfiguration` | Grants permission to get chat controls configuration for an application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetChatResponseConfiguration` | Grants permission to get a chat response configuration | Read | application\*, chat-response-configuration\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetDataAccessor` | Grants permission to get DataAccessor | Read | application\*, data-accessor\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetDataSource` | Grants permission to get a data source | Read | application\*, data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetDocumentContent` | Grants permission to get a document content | Read | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetGroup` | Grants permission to get a group | Read | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetIndex` | Grants permission to get an index | Read | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetIntegration` | Grants permission to get an integration for a Q Business application | Read | application\*, integration\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetMedia` | Grants permission to get the media associated to a system message | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetPlugin` | Grants permission to get a plugin | Read | application\*, plugin\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetPolicy` | Grants permission to get resource based policy of the application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetRetriever` | Grants permission to get a retriever | Read | application\*, retriever\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetUser` | Grants permission to get a user | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:GetWebExperience` | Grants permission to get a web-experience | Read | application\*, web-experience\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListApplications` | Grants permission to list the applications | List | not listed | not listed |
| `qbusiness:ListAttachments` | Grants permission to list attachments in the current chat context | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListChatResponseConfigurations` | Grants permission to list chat response configurations for an application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListConversations` | Grants permission to list all conversations for an application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListDataAccessors` | Grants permission to list DataAccessors for the application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListDataSourceSyncJobs` | Grants permission to get Data Source sync job history | List | application\*, data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListDataSources` | Grants permission to list the data sources of an application and an index | List | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListDocuments` | Grants permission to list all documents | List | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListGroups` | Grants permission to list groups | List | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListIndices` | Grants permission to list the indices of an application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListIntegrations` | Grants permission to list all integrations for a Q Business application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListMessages` | Grants permission to list all messages | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListPluginActions` | Grants permission to list the plugins actions of a plugin within application | Read | application\*, plugin\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListPluginTypeActions` | Grants permission to list all the actions for a plugin type | Read | not listed | not listed |
| `qbusiness:ListPluginTypeMetadata` | Grants permission to list all the plugin type metadata | Read | not listed | not listed |
| `qbusiness:ListPlugins` | Grants permission to list the plugins of an application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListRetrievers` | Grants permission to list the retrievers of an application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListSubscriptions` | Grants permission to list subscriptions | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListTagsForResource` | Grants permission to list tags for a resource | Read | application, chat-response-configuration, data-accessor, data-source, index, integration, plugin, retriever, web-experience | `aws:ResourceTag/${TagKey}` |
| `qbusiness:ListWebExperiences` | Grants permission to list the web experiences of an application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:PutFeedback` | Grants permission to put feedback about a conversation message | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:PutGroup` | Grants permission to put a group of users | Write | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:SearchRelevantContent` | Grants permission to search relevant content from the Amazon Q Business Application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:StartDataSourceSyncJob` | Grants permission to start Data Source sync job | Write | application\*, data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:StartDeployment` | Grants permission to start deployment for an integration | Write | application\*, integration\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:StopDataSourceSyncJob` | Grants permission to stop Data Source sync job | Write | application\*, data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:TagResource` | Grants permission to tag a resource with given key value pairs | Tagging, Write | application, chat-response-configuration, data-accessor, data-source, index, integration, plugin, retriever, web-experience | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qbusiness:UntagResource` | Grants permission to remove the tag with the given key from a resource | Tagging, Write | application, chat-response-configuration, data-accessor, data-source, index, integration, plugin, retriever, web-experience | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qbusiness:UpdateApplication` | Grants permission to update an Application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:UpdateChatControlsConfiguration` | Grants permission to update chat controls configuration for an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:UpdateChatResponseConfiguration` | Grants permission to update a chat response configuration | Write | application\*, chat-response-configuration\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:UpdateDataAccessor` | Grants permission to update DataAccessor | Write | application\*, data-accessor\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:UpdateDataSource` | Grants permission to update a DataSource | Write | application\*, data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:UpdateIndex` | Grants permission to update an index | Write | application\*, index\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:UpdateIntegration` | Grants permission to update an integration for a Q Business application | Write | application\*, integration\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:UpdatePlugin` | Grants permission to update a plugin | Write | application\*, plugin\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:UpdateRetriever` | Grants permission to update a Retriever | Write | application\*, retriever\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:UpdateSubscription` | Grants permission to update a subscription | Write | application\*, subscription\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:UpdateUser` | Grants permission to update a user | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:UpdateWebExperience` | Grants permission to update a WebExperience | Write | application\*, web-experience\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for Amazon Q Business application resource | Permissions management, Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:CreateDataAccessorWithTti` | Grants permission to create AWS IAM Identity center Trusted Token Issuer based DataAccessor to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:DisableAclOnDataSource` | Grants permission to disable the ACL crawl while creating the Amazon Q Business data source resource | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `qbusiness:PutResourcePolicy` | Grants permission to put resource based policy statement to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:qbusiness:${Region}:${Account}:application/${ApplicationId}` | `aws:ResourceTag/${TagKey}` |
| `chat-response-configuration` | `arn:${Partition}:qbusiness:${Region}:${Account}:application/${ApplicationId}/chat-response-configuration/${ChatResponseConfigurationId}` | `aws:ResourceTag/${TagKey}` |
| `data-accessor` | `arn:${Partition}:qbusiness:${Region}:${Account}:application/${ApplicationId}/data-accessor/${DataAccessorId}` | `aws:ResourceTag/${TagKey}` |
| `data-source` | `arn:${Partition}:qbusiness:${Region}:${Account}:application/${ApplicationId}/index/${IndexId}/data-source/${DataSourceId}` | `aws:ResourceTag/${TagKey}` |
| `index` | `arn:${Partition}:qbusiness:${Region}:${Account}:application/${ApplicationId}/index/${IndexId}` | `aws:ResourceTag/${TagKey}` |
| `integration` | `arn:${Partition}:qbusiness:${Region}:${Account}:application/${ApplicationId}/integration/${IntegrationId}` | `aws:ResourceTag/${TagKey}` |
| `plugin` | `arn:${Partition}:qbusiness:${Region}:${Account}:application/${ApplicationId}/plugin/${PluginId}` | `aws:ResourceTag/${TagKey}` |
| `retriever` | `arn:${Partition}:qbusiness:${Region}:${Account}:application/${ApplicationId}/retriever/${RetrieverId}` | `aws:ResourceTag/${TagKey}` |
| `subscription` | `arn:${Partition}:qbusiness:${Region}:${Account}:application/${ApplicationId}/subscription/${SubscriptionId}` | not listed |
| `web-experience` | `arn:${Partition}:qbusiness:${Region}:${Account}:application/${ApplicationId}/web-experience/${WebExperienceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `identitystore:GroupId` | Filters access by IAM Identity Center Group ID | ArrayOfString |
| `identitystore:UserId` | Filters access by IAM Identity Center User ID | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociatePermission` | not listed | `qbusiness:AssociatePermission`, `qbusiness:PutResourcePolicy` |
| `BatchDeleteDocument` | not listed | `qbusiness:BatchDeleteDocument` |
| `BatchPutDocument` | not listed | `qbusiness:BatchPutDocument`, `iam:PassRole` |
| `CancelSubscription` | not listed | `qbusiness:CancelSubscription` |
| `Chat` | not listed | `qbusiness:Chat` |
| `ChatSync` | not listed | `qbusiness:ChatSync` |
| `CheckDocumentAccess` | not listed | `qbusiness:CheckDocumentAccess` |
| `CreateAnonymousWebExperienceUrl` | not listed | `qbusiness:CreateAnonymousWebExperienceUrl` |
| `CreateApplication` | not listed | `qbusiness:CreateApplication`, `qbusiness:TagResource`, `iam:PassRole` |
| `CreateChatResponseConfiguration` | not listed | `qbusiness:CreateChatResponseConfiguration`, `qbusiness:TagResource` |
| `CreateDataAccessor` | not listed | `qbusiness:CreateDataAccessor`, `qbusiness:CreateDataAccessorWithTti`, `qbusiness:TagResource` |
| `CreateDataSource` | not listed | `qbusiness:CreateDataSource`, `qbusiness:DisableAclOnDataSource`, `qbusiness:TagResource`, `iam:PassRole` |
| `CreateIndex` | not listed | `qbusiness:CreateIndex`, `qbusiness:TagResource` |
| `CreatePlugin` | not listed | `qbusiness:CreatePlugin`, `qbusiness:TagResource`, `iam:PassRole` |
| `CreateRetriever` | not listed | `qbusiness:CreateRetriever`, `qbusiness:TagResource`, `iam:PassRole` |
| `CreateSubscription` | not listed | `qbusiness:CreateSubscription` |
| `CreateUser` | not listed | `qbusiness:CreateUser` |
| `CreateWebExperience` | not listed | `qbusiness:CreateWebExperience`, `qbusiness:TagResource`, `iam:PassRole` |
| `DeleteApplication` | not listed | `qbusiness:DeleteApplication` |
| `DeleteAttachment` | not listed | `qbusiness:DeleteAttachment` |
| `DeleteChatControlsConfiguration` | not listed | `qbusiness:DeleteChatControlsConfiguration` |
| `DeleteChatResponseConfiguration` | not listed | `qbusiness:DeleteChatResponseConfiguration` |
| `DeleteConversation` | not listed | `qbusiness:DeleteConversation` |
| `DeleteDataAccessor` | not listed | `qbusiness:DeleteDataAccessor` |
| `DeleteDataSource` | not listed | `qbusiness:DeleteDataSource` |
| `DeleteGroup` | not listed | `qbusiness:DeleteGroup` |
| `DeleteIndex` | not listed | `qbusiness:DeleteIndex` |
| `DeletePlugin` | not listed | `qbusiness:DeletePlugin` |
| `DeleteRetriever` | not listed | `qbusiness:DeleteRetriever` |
| `DeleteUser` | not listed | `qbusiness:DeleteUser` |
| `DeleteWebExperience` | not listed | `qbusiness:DeleteWebExperience` |
| `DisassociatePermission` | not listed | `qbusiness:DisassociatePermission`, `qbusiness:PutResourcePolicy` |
| `GetApplication` | not listed | `qbusiness:GetApplication` |
| `GetChatControlsConfiguration` | not listed | `qbusiness:GetChatControlsConfiguration` |
| `GetChatResponseConfiguration` | not listed | `qbusiness:GetChatResponseConfiguration` |
| `GetDataAccessor` | not listed | `qbusiness:GetDataAccessor` |
| `GetDataSource` | not listed | `qbusiness:GetDataSource` |
| `GetDocumentContent` | not listed | `qbusiness:GetDocumentContent` |
| `GetGroup` | not listed | `qbusiness:GetGroup` |
| `GetIndex` | not listed | `qbusiness:GetIndex` |
| `GetMedia` | not listed | `qbusiness:GetMedia` |
| `GetPlugin` | not listed | `qbusiness:GetPlugin` |
| `GetPolicy` | not listed | `qbusiness:GetPolicy` |
| `GetRetriever` | not listed | `qbusiness:GetRetriever` |
| `GetUser` | not listed | `qbusiness:GetUser` |
| `GetWebExperience` | not listed | `qbusiness:GetWebExperience` |
| `ListApplications` | not listed | `qbusiness:ListApplications` |
| `ListAttachments` | not listed | `qbusiness:ListAttachments` |
| `ListChatResponseConfigurations` | not listed | `qbusiness:ListChatResponseConfigurations` |
| `ListConversations` | not listed | `qbusiness:ListConversations` |
| `ListDataAccessors` | not listed | `qbusiness:ListDataAccessors` |
| `ListDataSourceSyncJobs` | not listed | `qbusiness:ListDataSourceSyncJobs` |
| `ListDataSources` | not listed | `qbusiness:ListDataSources` |
| `ListDocuments` | not listed | `qbusiness:ListDocuments` |
| `ListGroups` | not listed | `qbusiness:ListGroups` |
| `ListIndices` | not listed | `qbusiness:ListIndices` |
| `ListMessages` | not listed | `qbusiness:ListMessages` |
| `ListPluginActions` | not listed | `qbusiness:ListPluginActions` |
| `ListPluginTypeActions` | not listed | `qbusiness:ListPluginTypeActions` |
| `ListPluginTypeMetadata` | not listed | `qbusiness:ListPluginTypeMetadata` |
| `ListPlugins` | not listed | `qbusiness:ListPlugins` |
| `ListRetrievers` | not listed | `qbusiness:ListRetrievers` |
| `ListSubscriptions` | not listed | `qbusiness:ListSubscriptions` |
| `ListTagsForResource` | not listed | `qbusiness:ListTagsForResource` |
| `ListWebExperiences` | not listed | `qbusiness:ListWebExperiences` |
| `PutFeedback` | not listed | `qbusiness:PutFeedback` |
| `PutGroup` | not listed | `qbusiness:PutGroup`, `iam:PassRole` |
| `SearchRelevantContent` | not listed | `qbusiness:SearchRelevantContent` |
| `StartDataSourceSyncJob` | not listed | `qbusiness:StartDataSourceSyncJob` |
| `StopDataSourceSyncJob` | not listed | `qbusiness:StopDataSourceSyncJob` |
| `TagResource` | not listed | `qbusiness:TagResource` |
| `UntagResource` | not listed | `qbusiness:UntagResource` |
| `UpdateApplication` | not listed | `qbusiness:UpdateApplication`, `iam:PassRole` |
| `UpdateChatControlsConfiguration` | not listed | `qbusiness:UpdateChatControlsConfiguration` |
| `UpdateChatResponseConfiguration` | not listed | `qbusiness:UpdateChatResponseConfiguration` |
| `UpdateDataAccessor` | not listed | `qbusiness:UpdateDataAccessor` |
| `UpdateDataSource` | not listed | `qbusiness:UpdateDataSource`, `iam:PassRole` |
| `UpdateIndex` | not listed | `qbusiness:UpdateIndex` |
| `UpdatePlugin` | not listed | `qbusiness:UpdatePlugin`, `iam:PassRole` |
| `UpdateRetriever` | not listed | `qbusiness:UpdateRetriever`, `iam:PassRole` |
| `UpdateSubscription` | not listed | `qbusiness:UpdateSubscription` |
| `UpdateUser` | not listed | `qbusiness:UpdateUser` |
| `UpdateWebExperience` | not listed | `qbusiness:UpdateWebExperience`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qbusiness.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/conversation-api.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/conversation-api.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Not added from the actions table: the actions table links the following actions to the operation's API Reference page, but they are not permissions for this API, so the rows do not show them (the same mapping as the API reference pages generated from the service models). `ListTagsForResource` (SDK client not listed): `qapps:ListTagsForResource` (linked to https://docs.aws.amazon.com/amazonq/latest/api-reference/API_ListTagsForResource.html) | `TagResource` (SDK client not listed): `qapps:TagResource` (linked to https://docs.aws.amazon.com/amazonq/latest/api-reference/API_TagResource.html) | `UntagResource` (SDK client not listed): `qapps:UntagResource` (linked to https://docs.aws.amazon.com/amazonq/latest/api-reference/API_UntagResource.html). The Amazon Q Business API Reference (Amazon Q Apps TagResource) (https://docs.aws.amazon.com/amazonq/latest/api-reference/API_qapps_TagResource.html, retrieved 2026-12-20) states "Associates tags with an Amazon Q Apps resource."; the `qapps:` actions authorize the Amazon Q Apps API (`API_qapps_*.html`), not the Q Business operations of the same names, so they are listed with the Q Apps operations (`references/api/qapps/` and `references/iam-actions/qapps.md`) even though the actions table links `qapps:TagResource`, `qapps:UntagResource` and `qapps:ListTagsForResource` to the Q Business pages.

## Related

- [README](README.md)

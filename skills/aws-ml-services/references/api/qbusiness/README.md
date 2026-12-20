# QBusiness API (qbusiness)

| Name | Description | Path |
|---|---|---|
| `AssociatePermission` | Adds or updates a permission policy for a Amazon Q Business application, allowing cross-account access for an ISV. | [operations-1.md](operations-1.md#associatepermission) |
| `BatchDeleteDocument` | Asynchronously deletes one or more documents added using the `BatchPutDocument` API from an Amazon Q Business index. | [operations-1.md](operations-1.md#batchdeletedocument) |
| `BatchPutDocument` | Adds one or more documents to an Amazon Q Business index. | [operations-1.md](operations-1.md#batchputdocument) |
| `CancelSubscription` | Unsubscribes a user or a group from their pricing tier in an Amazon Q Business application. | [operations-1.md](operations-1.md#cancelsubscription) |
| `Chat` | Starts or continues a streaming Amazon Q Business conversation. | [operations-1.md](operations-1.md#chat) |
| `ChatSync` | Starts or continues a non-streaming Amazon Q Business conversation. | [operations-1.md](operations-1.md#chatsync) |
| `CheckDocumentAccess` | Verifies if a user has access permissions for a specified document and returns the actual ACL attached to the document. | [operations-1.md](operations-1.md#checkdocumentaccess) |
| `CreateAnonymousWebExperienceUrl` | Creates a unique URL for anonymous Amazon Q Business web experience. | [operations-1.md](operations-1.md#createanonymouswebexperienceurl) |
| `CreateApplication` | Creates an Amazon Q Business application. | [operations-1.md](operations-1.md#createapplication) |
| `CreateChatResponseConfiguration` | Creates a new chat response configuration for an Amazon Q Business application. | [operations-1.md](operations-1.md#createchatresponseconfiguration) |
| `CreateDataAccessor` | Creates a new data accessor for an ISV to access data from a Amazon Q Business application. | [operations-1.md](operations-1.md#createdataaccessor) |
| `CreateDataSource` | Creates a data source connector for an Amazon Q Business application. | [operations-1.md](operations-1.md#createdatasource) |
| `CreateIndex` | Creates an Amazon Q Business index. | [operations-1.md](operations-1.md#createindex) |
| `CreatePlugin` | Creates an Amazon Q Business plugin. | [operations-1.md](operations-1.md#createplugin) |
| `CreateRetriever` | Adds a retriever to your Amazon Q Business application. | [operations-1.md](operations-1.md#createretriever) |
| `CreateSubscription` | Subscribes an IAM Identity Center user or a group to a pricing tier for an Amazon Q Business application. | [operations-1.md](operations-1.md#createsubscription) |
| `CreateUser` | Creates a universally unique identifier (UUID) mapped to a list of local user ids within an application. | [operations-1.md](operations-1.md#createuser) |
| `CreateWebExperience` | Creates an Amazon Q Business web experience. | [operations-1.md](operations-1.md#createwebexperience) |
| `DeleteApplication` | Deletes an Amazon Q Business application. | [operations-1.md](operations-1.md#deleteapplication) |
| `DeleteAttachment` | Deletes an attachment associated with a specific Amazon Q Business conversation. | [operations-1.md](operations-1.md#deleteattachment) |
| `DeleteChatControlsConfiguration` | Deletes chat controls configured for an existing Amazon Q Business application. | [operations-1.md](operations-1.md#deletechatcontrolsconfiguration) |
| `DeleteChatResponseConfiguration` | Deletes a specified chat response configuration from an Amazon Q Business application. | [operations-1.md](operations-1.md#deletechatresponseconfiguration) |
| `DeleteConversation` | Deletes an Amazon Q Business web experience conversation. | [operations-1.md](operations-1.md#deleteconversation) |
| `DeleteDataAccessor` | Deletes a specified data accessor. | [operations-1.md](operations-1.md#deletedataaccessor) |
| `DeleteDataSource` | Deletes an Amazon Q Business data source connector. | [operations-1.md](operations-1.md#deletedatasource) |
| `DeleteGroup` | Deletes a group so that all users and sub groups that belong to the group can no longer access documents only available ... | [operations-1.md](operations-1.md#deletegroup) |
| `DeleteIndex` | Deletes an Amazon Q Business index. | [operations-1.md](operations-1.md#deleteindex) |
| `DeletePlugin` | Deletes an Amazon Q Business plugin. | [operations-1.md](operations-1.md#deleteplugin) |
| `DeleteRetriever` | Deletes the retriever used by an Amazon Q Business application. | [operations-1.md](operations-1.md#deleteretriever) |
| `DeleteUser` | Deletes a user by email id. | [operations-1.md](operations-1.md#deleteuser) |
| `DeleteWebExperience` | Deletes an Amazon Q Business web experience. | [operations-1.md](operations-1.md#deletewebexperience) |
| `DisassociatePermission` | Removes a permission policy from a Amazon Q Business application, revoking the cross-account access that was previously ... | [operations-1.md](operations-1.md#disassociatepermission) |
| `GetApplication` | Gets information about an existing Amazon Q Business application. | [operations-1.md](operations-1.md#getapplication) |
| `GetChatControlsConfiguration` | Gets information about chat controls configured for an existing Amazon Q Business application. | [operations-1.md](operations-1.md#getchatcontrolsconfiguration) |
| `GetChatResponseConfiguration` | Retrieves detailed information about a specific chat response configuration from an Amazon Q Business application. | [operations-1.md](operations-1.md#getchatresponseconfiguration) |
| `GetDataAccessor` | Retrieves information about a specified data accessor. | [operations-1.md](operations-1.md#getdataaccessor) |
| `GetDataSource` | Gets information about an existing Amazon Q Business data source connector. | [operations-1.md](operations-1.md#getdatasource) |
| `GetDocumentContent` | Retrieves the content of a document that was ingested into Amazon Q Business. | [operations-1.md](operations-1.md#getdocumentcontent) |
| `GetGroup` | Describes a group by group name. | [operations-1.md](operations-1.md#getgroup) |
| `GetIndex` | Gets information about an existing Amazon Q Business index. | [operations-1.md](operations-1.md#getindex) |
| `GetMedia` | Returns the image bytes corresponding to a media object. | [operations-1.md](operations-1.md#getmedia) |
| `GetPlugin` | Gets information about an existing Amazon Q Business plugin. | [operations-1.md](operations-1.md#getplugin) |
| `GetPolicy` | Retrieves the current permission policy for a Amazon Q Business application. | [operations-1.md](operations-1.md#getpolicy) |
| `GetRetriever` | Gets information about an existing retriever used by an Amazon Q Business application. | [operations-1.md](operations-1.md#getretriever) |
| `GetUser` | Describes the universally unique identifier (UUID) associated with a local user in a data source. | [operations-1.md](operations-1.md#getuser) |
| `GetWebExperience` | Gets information about an existing Amazon Q Business web experience. | [operations-1.md](operations-1.md#getwebexperience) |
| `ListApplications` | Lists Amazon Q Business applications. | [operations-1.md](operations-1.md#listapplications) |
| `ListAttachments` | Gets a list of attachments associated with an Amazon Q Business web experience or a list of attachements associated ... | [operations-1.md](operations-1.md#listattachments) |
| `ListChatResponseConfigurations` | Retrieves a list of all chat response configurations available in a specified Amazon Q Business application. | [operations-1.md](operations-1.md#listchatresponseconfigurations) |
| `ListConversations` | Lists one or more Amazon Q Business conversations. | [operations-1.md](operations-1.md#listconversations) |
| `ListDataAccessors` | Lists the data accessors for a Amazon Q Business application. | [operations-1.md](operations-1.md#listdataaccessors) |
| `ListDataSourceSyncJobs` | Get information about an Amazon Q Business data source connector synchronization. | [operations-2.md](operations-2.md#listdatasourcesyncjobs) |
| `ListDataSources` | Lists the Amazon Q Business data source connectors that you have created. | [operations-2.md](operations-2.md#listdatasources) |
| `ListDocuments` | A list of documents attached to an index. | [operations-2.md](operations-2.md#listdocuments) |
| `ListGroups` | Provides a list of groups that are mapped to users. | [operations-2.md](operations-2.md#listgroups) |
| `ListIndices` | Lists the Amazon Q Business indices you have created. | [operations-2.md](operations-2.md#listindices) |
| `ListMessages` | Gets a list of messages associated with an Amazon Q Business web experience. | [operations-2.md](operations-2.md#listmessages) |
| `ListPluginActions` | Lists configured Amazon Q Business actions for a specific plugin in an Amazon Q Business application. | [operations-2.md](operations-2.md#listpluginactions) |
| `ListPluginTypeActions` | Lists configured Amazon Q Business actions for any plugin type—both built-in and custom. | [operations-2.md](operations-2.md#listplugintypeactions) |
| `ListPluginTypeMetadata` | Lists metadata for all Amazon Q Business plugin types. | [operations-2.md](operations-2.md#listplugintypemetadata) |
| `ListPlugins` | Lists configured Amazon Q Business plugins. | [operations-2.md](operations-2.md#listplugins) |
| `ListRetrievers` | Lists the retriever used by an Amazon Q Business application. | [operations-2.md](operations-2.md#listretrievers) |
| `ListSubscriptions` | Lists all subscriptions created in an Amazon Q Business application. | [operations-2.md](operations-2.md#listsubscriptions) |
| `ListTagsForResource` | Gets a list of tags associated with a specified resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListWebExperiences` | Lists one or more Amazon Q Business Web Experiences. | [operations-2.md](operations-2.md#listwebexperiences) |
| `PutFeedback` | Enables your end user to provide feedback on their Amazon Q Business generated chat responses. | [operations-2.md](operations-2.md#putfeedback) |
| `PutGroup` | Create, or updates, a mapping of users—who have access to a document—to groups. | [operations-2.md](operations-2.md#putgroup) |
| `SearchRelevantContent` | Searches for relevant content in a Amazon Q Business application based on a query. | [operations-2.md](operations-2.md#searchrelevantcontent) |
| `StartDataSourceSyncJob` | Starts a data source connector synchronization job. | [operations-2.md](operations-2.md#startdatasourcesyncjob) |
| `StopDataSourceSyncJob` | Stops an Amazon Q Business data source connector synchronization job already in progress. | [operations-2.md](operations-2.md#stopdatasourcesyncjob) |
| `TagResource` | Adds the specified tag to the specified Amazon Q Business application or data source resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes a tag from an Amazon Q Business application or a data source. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateApplication` | Updates an existing Amazon Q Business application. | [operations-2.md](operations-2.md#updateapplication) |
| `UpdateChatControlsConfiguration` | Updates a set of chat controls configured for an existing Amazon Q Business application. | [operations-2.md](operations-2.md#updatechatcontrolsconfiguration) |
| `UpdateChatResponseConfiguration` | Updates an existing chat response configuration in an Amazon Q Business application. | [operations-2.md](operations-2.md#updatechatresponseconfiguration) |
| `UpdateDataAccessor` | Updates an existing data accessor. | [operations-2.md](operations-2.md#updatedataaccessor) |
| `UpdateDataSource` | Updates an existing Amazon Q Business data source connector. | [operations-2.md](operations-2.md#updatedatasource) |
| `UpdateIndex` | Updates an Amazon Q Business index. | [operations-2.md](operations-2.md#updateindex) |
| `UpdatePlugin` | Updates an Amazon Q Business plugin. | [operations-2.md](operations-2.md#updateplugin) |
| `UpdateRetriever` | Updates the retriever used for your Amazon Q Business application. | [operations-2.md](operations-2.md#updateretriever) |
| `UpdateSubscription` | Updates the pricing tier for an Amazon Q Business subscription. | [operations-2.md](operations-2.md#updatesubscription) |
| `UpdateUser` | Updates a information associated with a user id. | [operations-2.md](operations-2.md#updateuser) |
| `UpdateWebExperience` | Updates an Amazon Q Business web experience. | [operations-2.md](operations-2.md#updatewebexperience) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `qbusiness`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `qbusiness`. | [shapes-2.md](shapes-2.md) |

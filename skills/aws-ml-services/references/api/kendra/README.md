# AWSKendraFrontendService API (kendra)

| Name | Description | Path |
|---|---|---|
| `AssociateEntitiesToExperience` | Grants users or groups in your IAM Identity Center identity source access to your Amazon Kendra experience. | [operations-1.md](operations-1.md#associateentitiestoexperience) |
| `AssociatePersonasToEntities` | Defines the specific permissions of users or groups in your IAM Identity Center identity source with access to your ... | [operations-1.md](operations-1.md#associatepersonastoentities) |
| `BatchDeleteDocument` | Removes one or more documents from an index. | [operations-1.md](operations-1.md#batchdeletedocument) |
| `BatchDeleteFeaturedResultsSet` | Removes one or more sets of featured results. | [operations-1.md](operations-1.md#batchdeletefeaturedresultsset) |
| `BatchGetDocumentStatus` | Returns the indexing status for one or more documents submitted with the BatchPutDocument API. | [operations-1.md](operations-1.md#batchgetdocumentstatus) |
| `BatchPutDocument` | Adds one or more documents to an index. | [operations-1.md](operations-1.md#batchputdocument) |
| `ClearQuerySuggestions` | Clears existing query suggestions from an index. | [operations-1.md](operations-1.md#clearquerysuggestions) |
| `CreateAccessControlConfiguration` | Creates an access configuration for your documents. | [operations-1.md](operations-1.md#createaccesscontrolconfiguration) |
| `CreateDataSource` | Creates a data source connector that you want to use with an Amazon Kendra index. | [operations-1.md](operations-1.md#createdatasource) |
| `CreateExperience` | Creates an Amazon Kendra experience such as a search application. | [operations-1.md](operations-1.md#createexperience) |
| `CreateFaq` | Creates a set of frequently ask questions (FAQs) using a specified FAQ file stored in an Amazon S3 bucket. | [operations-1.md](operations-1.md#createfaq) |
| `CreateFeaturedResultsSet` | Creates a set of featured results to display at the top of the search results page. | [operations-1.md](operations-1.md#createfeaturedresultsset) |
| `CreateIndex` | Creates an Amazon Kendra index. | [operations-1.md](operations-1.md#createindex) |
| `CreateQuerySuggestionsBlockList` | Creates a block list to exlcude certain queries from suggestions. | [operations-1.md](operations-1.md#createquerysuggestionsblocklist) |
| `CreateThesaurus` | Creates a thesaurus for an index. | [operations-1.md](operations-1.md#createthesaurus) |
| `DeleteAccessControlConfiguration` | Deletes an access control configuration that you created for your documents in an index. | [operations-1.md](operations-1.md#deleteaccesscontrolconfiguration) |
| `DeleteDataSource` | Deletes an Amazon Kendra data source connector. | [operations-1.md](operations-1.md#deletedatasource) |
| `DeleteExperience` | Deletes your Amazon Kendra experience such as a search application. | [operations-1.md](operations-1.md#deleteexperience) |
| `DeleteFaq` | Removes a FAQ from an index. | [operations-1.md](operations-1.md#deletefaq) |
| `DeleteIndex` | Deletes an Amazon Kendra index. | [operations-1.md](operations-1.md#deleteindex) |
| `DeletePrincipalMapping` | Deletes a group so that all users that belong to the group can no longer access documents only available to that group. | [operations-1.md](operations-1.md#deleteprincipalmapping) |
| `DeleteQuerySuggestionsBlockList` | Deletes a block list used for query suggestions for an index. | [operations-1.md](operations-1.md#deletequerysuggestionsblocklist) |
| `DeleteThesaurus` | Deletes an Amazon Kendra thesaurus. | [operations-1.md](operations-1.md#deletethesaurus) |
| `DescribeAccessControlConfiguration` | Gets information about an access control configuration that you created for your documents in an index. | [operations-1.md](operations-1.md#describeaccesscontrolconfiguration) |
| `DescribeDataSource` | Gets information about an Amazon Kendra data source connector. | [operations-1.md](operations-1.md#describedatasource) |
| `DescribeExperience` | Gets information about your Amazon Kendra experience such as a search application. | [operations-1.md](operations-1.md#describeexperience) |
| `DescribeFaq` | Gets information about a FAQ. | [operations-1.md](operations-1.md#describefaq) |
| `DescribeFeaturedResultsSet` | Gets information about a set of featured results. | [operations-1.md](operations-1.md#describefeaturedresultsset) |
| `DescribeIndex` | Gets information about an Amazon Kendra index. | [operations-1.md](operations-1.md#describeindex) |
| `DescribePrincipalMapping` | Describes the processing of `PUT` and `DELETE` actions for mapping users to their groups. | [operations-1.md](operations-1.md#describeprincipalmapping) |
| `DescribeQuerySuggestionsBlockList` | Gets information about a block list used for query suggestions for an index. | [operations-1.md](operations-1.md#describequerysuggestionsblocklist) |
| `DescribeQuerySuggestionsConfig` | Gets information on the settings of query suggestions for an index. | [operations-1.md](operations-1.md#describequerysuggestionsconfig) |
| `DescribeThesaurus` | Gets information about an Amazon Kendra thesaurus. | [operations-1.md](operations-1.md#describethesaurus) |
| `DisassociateEntitiesFromExperience` | Prevents users or groups in your IAM Identity Center identity source from accessing your Amazon Kendra experience. | [operations-1.md](operations-1.md#disassociateentitiesfromexperience) |
| `DisassociatePersonasFromEntities` | Removes the specific permissions of users or groups in your IAM Identity Center identity source with access to your ... | [operations-1.md](operations-1.md#disassociatepersonasfromentities) |
| `GetQuerySuggestions` | Fetches the queries that are suggested to your users. | [operations-1.md](operations-1.md#getquerysuggestions) |
| `GetSnapshots` | Retrieves search metrics data. | [operations-1.md](operations-1.md#getsnapshots) |
| `ListAccessControlConfigurations` | Lists one or more access control configurations for an index. | [operations-1.md](operations-1.md#listaccesscontrolconfigurations) |
| `ListDataSourceSyncJobs` | Gets statistics about synchronizing a data source connector. | [operations-1.md](operations-1.md#listdatasourcesyncjobs) |
| `ListDataSources` | Lists the data source connectors that you have created. | [operations-1.md](operations-1.md#listdatasources) |
| `ListEntityPersonas` | Lists specific permissions of users and groups with access to your Amazon Kendra experience. | [operations-1.md](operations-1.md#listentitypersonas) |
| `ListExperienceEntities` | Lists users or groups in your IAM Identity Center identity source that are granted access to your Amazon Kendra ... | [operations-1.md](operations-1.md#listexperienceentities) |
| `ListExperiences` | Lists one or more Amazon Kendra experiences. | [operations-1.md](operations-1.md#listexperiences) |
| `ListFaqs` | Gets a list of FAQs associated with an index. | [operations-1.md](operations-1.md#listfaqs) |
| `ListFeaturedResultsSets` | Lists all your sets of featured results for a given index. | [operations-1.md](operations-1.md#listfeaturedresultssets) |
| `ListGroupsOlderThanOrderingId` | Provides a list of groups that are mapped to users before a given ordering or timestamp identifier. | [operations-1.md](operations-1.md#listgroupsolderthanorderingid) |
| `ListIndices` | Lists the Amazon Kendra indexes that you created. | [operations-1.md](operations-1.md#listindices) |
| `ListQuerySuggestionsBlockLists` | Lists the block lists used for query suggestions for an index. | [operations-1.md](operations-1.md#listquerysuggestionsblocklists) |
| `ListTagsForResource` | Gets a list of tags associated with a resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListThesauri` | Lists the thesauri for an index. | [operations-1.md](operations-1.md#listthesauri) |
| `PutPrincipalMapping` | Maps users to their groups so that you only need to provide the user ID when you issue the query. | [operations-1.md](operations-1.md#putprincipalmapping) |
| `Query` | Searches an index given an input query. | [operations-1.md](operations-1.md#query) |
| `Retrieve` | Retrieves relevant passages or text excerpts given an input query. | [operations-1.md](operations-1.md#retrieve) |
| `StartDataSourceSyncJob` | Starts a synchronization job for a data source connector. | [operations-1.md](operations-1.md#startdatasourcesyncjob) |
| `StopDataSourceSyncJob` | Stops a synchronization job that is currently running. | [operations-1.md](operations-1.md#stopdatasourcesyncjob) |
| `SubmitFeedback` | Enables you to provide feedback to Amazon Kendra to improve the performance of your index. | [operations-2.md](operations-2.md#submitfeedback) |
| `TagResource` | Adds the specified tag to the specified index, FAQ, data source, or other resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes a tag from an index, FAQ, data source, or other resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAccessControlConfiguration` | Updates an access control configuration for your documents in an index. | [operations-2.md](operations-2.md#updateaccesscontrolconfiguration) |
| `UpdateDataSource` | Updates an Amazon Kendra data source connector. | [operations-2.md](operations-2.md#updatedatasource) |
| `UpdateExperience` | Updates your Amazon Kendra experience such as a search application. | [operations-2.md](operations-2.md#updateexperience) |
| `UpdateFeaturedResultsSet` | Updates a set of featured results. | [operations-2.md](operations-2.md#updatefeaturedresultsset) |
| `UpdateIndex` | Updates an Amazon Kendra index. | [operations-2.md](operations-2.md#updateindex) |
| `UpdateQuerySuggestionsBlockList` | Updates a block list used for query suggestions for an index. | [operations-2.md](operations-2.md#updatequerysuggestionsblocklist) |
| `UpdateQuerySuggestionsConfig` | Updates the settings of query suggestions for an index. | [operations-2.md](operations-2.md#updatequerysuggestionsconfig) |
| `UpdateThesaurus` | Updates a thesaurus for an index. | [operations-2.md](operations-2.md#updatethesaurus) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `kendra`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `kendra`. | [shapes-2.md](shapes-2.md) |

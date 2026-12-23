---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 6/12)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1alphaConversation`

- External conversation proto definition.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaConversationContext`

- Defines context of the conversation
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaConversationMessage`

- Defines a conversation message.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaConverseConversationRequest`

- Request message for ConversationalSearchService.ConverseConversation method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaConverseConversationResponse`

- Response message for ConversationalSearchService.ConverseConversation method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCrawlRateTimeSeries`

- The historical crawl rate timeseries data, used for monitoring.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCreateDataStoreMetadata`

- Metadata related to the progress of the DataStoreService.CreateDataStore operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCreateEngineMetadata`

- Metadata related to the progress of the EngineService.CreateEngine operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCreateEvaluationMetadata`

- Metadata for EvaluationService.CreateEvaluation method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaCreateSchemaMetadata`

- Metadata for Create Schema LRO.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCreateSitemapMetadata`

- Metadata related to the progress of the SiteSearchEngineService.CreateSitemap operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCreateTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.CreateTargetSite operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCreateTargetSiteRequest`

- Request message for SiteSearchEngineService.CreateTargetSite method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCustomAttribute`

- A custom attribute that is not explicitly modeled in a resource, e.g. UserEvent.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCustomFineTuningSpec`

- Defines custom fine tuning spec.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCustomTuningModel`

- Metadata that describes a custom tuned model.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaDataConnector`

- Manages the connection to external data sources for all data stores grouped under a Collection. It's a singleton resource of Collection. The initialization is only supported through DataConnectorService.SetUpDataConnector method, which will create a new Collection and initialize its DataConnector.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataConnectorConnectorMetadata`

- User-facing metadata for the connector, shown on the connector detail page (title, description, short_description, author, note).
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataConnectorEndUserConfig`

- Any params and credentials used specifically for EUA connectors.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataConnectorFederatedConfig`

- Any params and credentials used specifically for hybrid connectors supporting FEDERATED mode.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataConnectorRealtimeSyncConfig`

- The configuration for realtime sync to store additional params for realtime sync.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataConnectorRealtimeSyncConfigStreamingError`

- Streaming error details.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataConnectorSourceEntity`

- Represents an entity in the data source. For example, the `Account` object in Salesforce.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataProtectionPolicy`

- Contains the data protection policy config for a DataStore or a connector.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataProtectionPolicySensitiveDataProtectionPolicy`

- Specifies a Sensitive Data Protection (https://cloud.google.com/sensitive-data-protection/docs/sensitive-data-protection-overview) policy.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataStore`

- DataStore captures global settings and configs at the DataStore level.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataStoreBillingEstimation`

- Estimation of data size per data store.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfig`

- Stores information for federated search.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigAlloyDbConfig`

- Stores information for connecting to AlloyDB.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbAiNaturalLanguageConfig`

- Configuration for AlloyDB AI Natural Language.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbConnectionConfig`

- Configuration for connecting to AlloyDB.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigNotebooklmConfig`

- Config for connecting to NotebookLM Enterprise.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigThirdPartyOauthConfig`

- Stores information for third party applicationOAuth.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDataStoreServingConfigDataStore`

- Stores information regarding the serving configurations at DataStore level.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDedicatedCrawlRateTimeSeries`

- The historical dedicated crawl rate timeseries data, used for monitoring. Dedicated crawl is used by Vertex AI to crawl the user's website when dedicate crawl is set.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeleteAgentMetadata`

- Metadata related to the progress of the AgentService.DeleteAgent operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeleteCmekConfigMetadata`

- Metadata related to the progress of the CmekConfigService.DeleteCmekConfig operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeleteCollectionMetadata`

- Metadata related to the progress of the CollectionService.UpdateCollection operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeleteDataStoreMetadata`

- Metadata related to the progress of the DataStoreService.DeleteDataStore operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeleteEngineMetadata`

- Metadata related to the progress of the EngineService.DeleteEngine operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeleteIdentityMappingStoreMetadata`

- Metadata related to the progress of the IdentityMappingStoreService.DeleteIdentityMappingStore operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeletePatientFiltersRequest`

- Request for DataStoreService.DeletePatientFilters method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeleteSchemaMetadata`

- Metadata for DeleteSchema LRO.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeleteSessionRequest`

- Request for DeleteSession method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeleteSitemapMetadata`

- Metadata related to the progress of the SiteSearchEngineService.DeleteSitemap operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeleteTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.DeleteTargetSite operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDeleteUserStoreMetadata`

- Metadata related to the progress of the UserStoreService.DeleteUserStore operation. This will be returned by the google.longrunning.Operation.metadata field. Delete UserStore will delete all the end users under the user store, return the number of end users successfully deleted or failed to delete in the metadata.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDestinationConfig`

- Defines target endpoints used to connect to third-party sources.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDestinationConfigDestination`

- Defines a target endpoint
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDialogflowAgentDefinition`

- Stored definition of an agent that uses a Dialogflow agent.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaDisableAdvancedSiteSearchMetadata`

- Metadata related to the progress of the SiteSearchEngineService.DisableAdvancedSiteSearch operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDisableAdvancedSiteSearchRequest`

- Request message for SiteSearchEngineService.DisableAdvancedSiteSearch method.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaDisableAdvancedSiteSearchResponse`

- Response message for SiteSearchEngineService.DisableAdvancedSiteSearch method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaDistributeLicenseConfigRequest`

- Request message for LicenseConfigService.DistributeLicenseConfig method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaDistributeLicenseConfigResponse`

- Response message for LicenseConfigService.DistributeLicenseConfig method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaDocument`

- Document captures all raw metadata information of items to be recommended or searched.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaDocumentAclInfo`

- ACL Information of the Document.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaDocumentAclInfoAccessRestriction`

- AclRestriction to model complex inheritance restrictions. Example: Modeling a "Both Permit" inheritance, where to access a child document, user needs to have access to parent document. Document Hierarchy - Space_S --> Page_P. Readers: Space_S: group_1, user_1 Page_P: group_2, group_3, user_2 Space_S ACL Restriction - { "acl_info": { "readers": \[ { "principals": \[ { "group_id": "group_1" }, { "user_id": "user_1" } \] } \] } } Page_P ACL Restriction. { "acl_info": { "readers": \[ { "principals": \[ { "group_id": "group_2" }, { "group_id": "group_3" }, { "user_id": "user_2" } \], }, { "principals": \[ { "group_id": "group_1" }, { "user_id": "user_1" } \], } \] } }
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaDocumentContent`

- Unstructured data linked to this document.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaDocumentIndexStatus`

- Index status of the document.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaDocumentInfo`

- Detailed document information associated with a user event.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfig`

- A singleton resource of DataStore. If it's empty when DataStore is created and DataStore is set to DataStore.ContentConfig.CONTENT_REQUIRED, the default parser will default to digital parser.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigChunkingConfig`

- Configuration for chunking config.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigChunkingConfigLayoutBasedChunkingConfig`

- Configuration for the layout based chunking.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfig`

- Related configurations applied to a specific type of document parser.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfigDigitalParsingConfig`

- The digital parsing configurations for documents.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfigLayoutParsingConfig`

- The layout parsing configurations for documents.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfigOcrParsingConfig`

- The OCR parsing configurations for documents.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaDoubleList`

- Double list.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaDynamicTool`

- Configuration for dynamic tools.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEmbeddingConfig`

- Defines embedding config, used for bring your own embeddings feature.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaEnableAdvancedSiteSearchMetadata`

- Metadata related to the progress of the SiteSearchEngineService.EnableAdvancedSiteSearch operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEnableAdvancedSiteSearchRequest`

- Request message for SiteSearchEngineService.EnableAdvancedSiteSearch method.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaEnableAdvancedSiteSearchResponse`

- Response message for SiteSearchEngineService.EnableAdvancedSiteSearch method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaEngine`

- Metadata that describes the training and serving parameters of an Engine.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineChatEngineConfig`

- Configurations for a Chat Engine.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineChatEngineConfigAgentCreationConfig`

- Configurations for generating a Dialogflow agent. Note that these configurations are one-time consumed by and passed to Dialogflow service. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineChatEngineMetadata`

- Additional information of a Chat Engine. Fields in this message are output only.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineCommonConfig`

- Common configurations for an Engine.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineFeaturePolicy`

- Restricts which users may use a feature that is turned on in `features`.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineFeaturePolicyMember`

- A user or group the policy refers to.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineKnowledgeGraphConfig`

- Configuration message for the Knowledge Graph.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineKnowledgeGraphConfigFeatureConfig`

- Feature config for the Knowledge Graph.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfig`

- Additional config specs for a Media Recommendation engine.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigEngineFeaturesConfig`

- More feature configs of the selected engine type.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigMostPopularFeatureConfig`

- Feature configurations that are required for creating a Most Popular engine.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigOptimizationObjectiveConfig`

- Custom threshold for `cvr` optimization_objective.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigRecommendedForYouFeatureConfig`

- Additional feature configurations for creating a `recommended-for-you` engine.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineRecommendationMetadata`

- Additional information of a recommendation engine.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineSearchEngineConfig`

- Configurations for a Search Engine.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEngineSimilarDocumentsEngineConfig`

- Additional config specs for a `similar-items` engine.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeMetadata`

- Metadata related to the progress of the EstimateDataSize operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequest`

- Request message for EstimateBillingService.EstimateDataSize method
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequestFileDataSource`

- Data source contains files either in Cloud Storage or BigQuery.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequestWebsiteDataSource`

- Data source is a set of website patterns that we crawl to get the total number of websites.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequestWebsiteDataSourceEstimatorUriPattern`

- URI patterns that we use to crawl.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeResponse`

- Response of the EstimateDataSize request. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEvaluation`

- An evaluation is a single execution (or run) of an evaluation process. It encapsulates the state of the evaluation and the resulting data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEvaluationEvaluationSpec`

- Describes the specification of the evaluation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaEvaluationEvaluationSpecQuerySetSpec`

- Describes the specification of the query set.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaExportMetricsMetadata`

- Metadata related to the progress of the Export operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaExportMetricsRequest`

- Request message for the `ExportMetrics` method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaExportMetricsResponse`

- Response of the ExportMetricsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaExportUserLicensesRequest`

- Request message for UserLicenseService.ExportUserLicenses.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaExportUserLicensesResponse`

- Response message for UserLicenseService.ExportUserLicenses.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaExternalIdentity`

- External identity representing either a user or group. This user or group is from an external identity provider (IdP).
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaExternalIdentityGroupMetadata`

- Metadata corresponding to the external group.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaExternalIdentityUserMetadata`

- Metadata corresponding to the external user.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFactChunk`

- Fact Chunk.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFeedback`

- Information about the user feedback. This information will be used for logging and metrics purpose.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFeedbackConversationInfo`

- The conversation information such as the question index and session name.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFeedbackModelArmorDisputeInfo`

- Information submitted when a user disputes a Model Armor `BLOCK` or `FLAG` verdict.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFetchDomainVerificationStatusResponse`

- Response message for SiteSearchEngineService.FetchDomainVerificationStatus method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFetchSitemapsResponse`

- Response message for SiteSearchEngineService.FetchSitemaps method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFetchSitemapsResponseSitemapMetadata`

- Contains a Sitemap and its metadata.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFhirStoreSource`

- Cloud FhirStore source import data from.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFieldConfig`

- Configurations for fields of a schema. For example, configuring a field is indexable, or searchable.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaFileCharacteristics`

- Caracteristics of other file types.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFileMetadata`

- Represents a file attached to a session (context file)
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFileView`

- Represents a specific alternate version or "view" of a file object, such as a summary, a thumbnail, a translated version, etc.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaFirestoreSource`

- Firestore source import data from.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaGcsSource`

- Cloud Storage location for input content.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaGetConnectorSecretResponse`

- Response message for DataConnectorService.GetConnectorSecret.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaGetSessionRequest`

- Request for GetSession method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaGetUriPatternDocumentDataResponse`

- Response message for SiteSearchEngineService.GetUriPatternDocumentData method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaGroundingFact`

- Grounding Fact.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaGuidedSearchSpec`

- Defines guided search spec.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaHealthcareFhirConfig`

- Config to data store for `HEALTHCARE_FHIR` vertical.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaIdentityMappingEntry`

- Identity Mapping Entry that maps an external identity to an internal identity.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaIdentityMappingEntryOperationMetadata`

- IdentityMappingEntry LongRunningOperation metadata for IdentityMappingStoreService.ImportIdentityMappings and IdentityMappingStoreService.PurgeIdentityMappings
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaIdentityMappingStore`

- Identity Mapping Store which contains Identity Mapping Entries.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaIdentityScheduleConfig`

- The configuration for the identity data synchronization runs.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaIdpConfig`

- Identity Provider Config.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaIdpConfigExternalIdpConfig`

- Third party IDP Config.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaImageCharacteristics`

- Standard characteristics of an image media view.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportAgentFileRequest`

- Request for the AgentService.ImportAgentFile method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportAgentFileResponse`

- Response for the AgentService.ImportAgentFile method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsMetadata`

- Metadata related to the progress of the ImportCompletionSuggestions operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsRequest`

- Request message for CompletionService.ImportCompletionSuggestions method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsRequestInlineSource`

- The inline source for CompletionSuggestions.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsResponse`

- Response of the CompletionService.ImportCompletionSuggestions method. If the long running operation is done, this message is returned by the google.longrunning.Operations.response field if the operation is successful.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaImportDocumentsMetadata`

- Metadata related to the progress of the ImportDocuments operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### Shape of `GoogleCloudDiscoveryengineV1alphaConversation`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "endTime": "string (google-datetime)",
  "messages": "array<GoogleCloudDiscoveryengineV1alphaConversationMessage>",
  "name": "string",
  "startTime": "string (google-datetime)",
  "state": "string enum",
  "userPseudoId": "string"
}
```

### Example `GoogleCloudDiscoveryengineV1alphaConversation` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "endTime": "2026-01-01T00:00:00Z",
  "messages": [],
  "name": "",
  "startTime": "2026-01-01T00:00:00Z",
  "state": "IN_PROGRESS",
  "userPseudoId": ""
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1alphaConversation` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. The time the conversation finished. |
| `messages` | `array<GoogleCloudDiscoveryengineV1alphaConversationMessage>` | Conversation messages. |
| `name` | string | Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*` (corrected from the `Conversation` schema of the Discovery document, where it reads `dataStore`; the `conversations` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; a conversation of a data store outside `collections/` is named `projects/{project}/locations/{location}/dataStores/*/conversations/*`; each format is the name for the `conversations` routes of the same shape; see Notes). |
| `startTime` | string (google-datetime) | Output only. The time the conversation started. |
| `state` | string enum | The state of the Conversation. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `COMPLETED`. |
| `userPseudoId` | string | A unique identifier for tracking users. |

### `GoogleCloudDiscoveryengineV1alphaConversationContext` fields

| Field | Type | Description |
|---|---|---|
| `activeDocument` | string | The current active document the user opened. It contains the document resource reference. |
| `contextDocuments` | `array<string>` | The current list of documents the user is seeing. It contains the document resource references. |

### `GoogleCloudDiscoveryengineV1alphaConversationMessage` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Message creation timestamp. |
| `reply` | GoogleCloudDiscoveryengineV1alphaReply | Search reply. |
| `userInput` | GoogleCloudDiscoveryengineV1alphaTextInput | User text input. |

### `GoogleCloudDiscoveryengineV1alphaConverseConversationRequest` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpec | Boost specification to boost certain documents in search results which may affect the converse response. For more information on boosting, see `references/search-query-results/boost-search-results.md` (the Discovery text links a Cloud Retail API guide; see Notes) |
| `conversation` | GoogleCloudDiscoveryengineV1alphaConversation | The conversation to be used by auto session only. The name field will be ignored as we automatically assign new name for the conversation in auto session. |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. This will be used to filter search results which may affect the summary response. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customer might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `query` | GoogleCloudDiscoveryengineV1alphaTextInput | Required. Current user input. |
| `safeSearch` | boolean | Whether to turn on safe search. |
| `servingConfig` | string | The resource name of the Serving Config to use. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/servingConfigs/{serving_config_id}` If this is not set, the default serving config will be used. |
| `summarySpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpec | A specification for configuring the summary returned in the response. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |

### `GoogleCloudDiscoveryengineV1alphaConverseConversationResponse` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | GoogleCloudDiscoveryengineV1alphaConversation | Updated conversation including the answer. |
| `relatedQuestions` | `array<string>` | Suggested related questions. |
| `reply` | GoogleCloudDiscoveryengineV1alphaReply | Answer to the current query. |
| `searchResults` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResult>` | Search Results. |

### `GoogleCloudDiscoveryengineV1alphaCrawlRateTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `qpsTimeSeries` | GoogleMonitoringV3TimeSeries | The QPS of the crawl rate. |

### `GoogleCloudDiscoveryengineV1alphaCreateDataStoreMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaCreateEngineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaCreateSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaCreateSitemapMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaCreateTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaCreateTargetSiteRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. Parent resource name of TargetSite, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine`. |
| `targetSite` | GoogleCloudDiscoveryengineV1alphaTargetSite | Required. The TargetSite to create. |

### `GoogleCloudDiscoveryengineV1alphaCustomAttribute` fields

| Field | Type | Description |
|---|---|---|
| `numbers` | `array<number (double)>` | The numerical values of this custom attribute. For example, `[2.3, 15.4]` when the key is "lengths_cm". Exactly one of CustomAttribute.text or CustomAttribute.numbers should be set. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `text` | `array<string>` | The textual values of this custom attribute. For example, `["yellow", "green"]` when the key is "color". Empty string is not allowed. Otherwise, an `INVALID_ARGUMENT` error is returned. Exactly one of CustomAttribute.text or CustomAttribute.numbers should be set. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `GoogleCloudDiscoveryengineV1alphaCustomFineTuningSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableSearchAdaptor` | boolean | Whether or not to enable and include custom fine tuned search adaptor model. |

### `GoogleCloudDiscoveryengineV1alphaCustomTuningModel` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Deprecated: Timestamp the Model was created at. |
| `displayName` | string | The display name of the model. |
| `errorMessage` | string | Currently this is only populated if the model state is `INPUT_VALIDATION_FAILED`. |
| `metrics` | `map<string, number (double)>` | The metrics of the trained model. |
| `modelState` | string enum | The state that the model is in (e.g.`TRAINING` or `TRAINING_FAILED`). Values: `MODEL_STATE_UNSPECIFIED`, `TRAINING_PAUSED`, `TRAINING`, `TRAINING_COMPLETE`, `READY_FOR_SERVING`, `TRAINING_FAILED`, `NO_IMPROVEMENT`, `INPUT_VALIDATION_FAILED`. |
| `modelVersion` | string (int64) | The version of the model. |
| `name` | string | Required. The fully qualified resource name of the model. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/customTuningModels/{custom_tuning_model}`. Model must be an alpha-numerical string with limit of 40 characters. |
| `trainingStartTime` | string (google-datetime) | Timestamp the model training was initiated. |

### `GoogleCloudDiscoveryengineV1alphaDataConnector` fields

| Field | Type | Description |
|---|---|---|
| `aclEnabled` | boolean | Optional. Whether the connector will be created with an ACL config. Currently this field only affects Cloud Storage and BigQuery connectors. |
| `actionConfig` | GoogleCloudDiscoveryengineV1alphaActionConfig | Optional. Action configurations to make the connector support actions. |
| `actionState` | string enum | Output only. State of the action connector. This reflects whether the action connector is initializing, active or has encountered errors. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `FAILED`, `RUNNING`, `WARNING`, `INITIALIZATION_FAILED`, `UPDATING`. |
| `alertPolicyConfigs` | `array<GoogleCloudDiscoveryengineV1alphaAlertPolicyConfig>` | Optional. The connector level alert config. |
| `authProvider` | string | Optional. Existing Agent Identity `AuthProvider` resource name bound to this connector's MCP server instead of a Gemini Enterprise-managed provider. Supported only when `data_source` is `"custom_mcp"`. The `AuthProvider` must be in the same project and location as the `DataConnector` and in the `ENABLED` state. Its lifecycle is owned by the caller; Discovery Engine never mutates or deletes it. Format: `projects/{project}/locations/{location}/authProviders/{auth_provider}` |
| `autoRunDisabled` | boolean | Optional. Indicates whether the connector is disabled for auto run. It can be used to pause periodical and real time sync. Update: with the introduction of incremental_sync_disabled, auto_run_disabled is used to pause/disable only full syncs |
| `bapConfig` | GoogleCloudDiscoveryengineV1alphaBAPConfig | Optional. The configuration for establishing a BAP connection. |
| `blockingReasons` | `array<string enum>` | Output only. User actions that must be completed before the connector can start syncing data. Values: `BLOCKING_REASON_UNSPECIFIED`, `ALLOWLIST_STATIC_IP`, `ALLOWLIST_IN_SERVICE_ATTACHMENT`, `ALLOWLIST_SERVICE_ACCOUNT`. |
| `cliConfig` | GoogleCloudDiscoveryengineV1alphaCliConfig | Optional. The configuration for establishing a CLI connection. |
| `connectorModes` | `array<string enum>` | Optional. The modes enabled for this connector. Default state is CONNECTOR_MODE_UNSPECIFIED. Values: `CONNECTOR_MODE_UNSPECIFIED`, `DATA_INGESTION`, `ACTIONS`, `FEDERATED`, `EUA`, `FEDERATED_AND_EUA`. |
| `connectorSourceId` | string | Optional. If set, this value instead of `data_source` is used to fetch the corresponding connector source. |
| `connectorType` | string enum | Output only. The type of connector. Each source can only map to one type. For example, salesforce, confluence and jira have THIRD_PARTY connector type. It is not mutable once set by system. Values: `CONNECTOR_TYPE_UNSPECIFIED`, `THIRD_PARTY`, `GCP_FHIR`, `BIG_QUERY`, `GCS`, `GOOGLE_MAIL`, `GOOGLE_CALENDAR`, `GOOGLE_DRIVE`, `NATIVE_CLOUD_IDENTITY`, `THIRD_PARTY_FEDERATED`, `THIRD_PARTY_EUA`, `GCNV`, `GOOGLE_CHAT`, `GOOGLE_SITES`, `REMOTE_MCP`, `GOOGLE_WORKSPACE`. |
| `createEuaSaas` | boolean | Optional. Whether the END USER AUTHENTICATION connector is created in SaaS. |
| `createTime` | string (google-datetime) | Output only. Timestamp the DataConnector was created at. |
| `dataProtectionPolicy` | GoogleCloudDiscoveryengineV1alphaDataProtectionPolicy | Optional. Specifies the data protection policy for the connector. |
| `dataSource` | string | Required. The identifier for the data source. For the full, up-to-date list of supported connectors and their values, see Connect a third-party data source (https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-third-party-data-source#sources-by-launch-stage). |
| `destinationConfigs` | `array<GoogleCloudDiscoveryengineV1alphaDestinationConfig>` | Optional. Any target destinations used to connect to third-party services. |
| `dynamicTools` | `array<GoogleCloudDiscoveryengineV1alphaDynamicTool>` | Output only. The dynamic tools fetched for this connector. |
| `egressFqdns` | `array<string>` | Output only. The list of FQDNs of the data connector can egress to. This includes both FQDN derived from the customer provided instance URL and default per connector type FQDNs. |
| `endUserConfig` | GoogleCloudDiscoveryengineV1alphaDataConnectorEndUserConfig | Optional. Any params and credentials used specifically for EUA connectors. |
| `entities` | `array<GoogleCloudDiscoveryengineV1alphaDataConnectorSourceEntity>` | List of entities from the connected data source to ingest. |
| `errors` | `array<GoogleRpcStatus>` | Output only. The errors from initialization or from the latest connector run. |
| `federatedConfig` | GoogleCloudDiscoveryengineV1alphaDataConnectorFederatedConfig | Optional. Any params and credentials used specifically for hybrid connectors supporting FEDERATED mode. This field should only be set if the connector is a hybrid connector and we want to enable FEDERATED mode. |
| `hybridIngestionDisabled` | boolean | Optional. If the connector is a hybrid connector, determines whether ingestion is enabled and appropriate resources are provisioned during connector creation. If the connector is not a hybrid connector, this field is ignored. |
| `identityRefreshInterval` | string (google-duration) | The refresh interval to sync the Access Control List information for the documents ingested by this connector. If not set, the access control list will be refreshed at the default interval of 30 minutes. The identity refresh interval can be at least 30 minutes and at most 7 days. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `identityScheduleConfig` | GoogleCloudDiscoveryengineV1alphaIdentityScheduleConfig | The configuration for the identity data synchronization runs. This contains the refresh interval to sync the Access Control List information for the documents ingested by this connector. |
| `incrementalRefreshInterval` | string (google-duration) | Optional. The refresh interval specifically for incremental data syncs. If unset, incremental syncs will use the default from env, set to 3hrs. The minimum is 30 minutes and maximum is 7 days. Applicable to only 3P connectors. When the refresh interval is set to the same value as the incremental refresh interval, incremental sync will be disabled. |
| `incrementalSyncDisabled` | boolean | Optional. Indicates whether incremental syncs are paused for this connector. This is independent of auto_run_disabled. Applicable to only 3P connectors. When the refresh interval is set to the same value as the incremental refresh interval, incremental sync will be disabled, i.e. set to true. |
| `jsonParams` | string | Required data connector parameters in json string format. |
| `kmsKeyName` | string | Input only. The KMS key to be used to protect the DataStores managed by this connector. Must be set for requests that need to comply with CMEK Org Policy protections. If this field is set and processed successfully, the DataStores created by this connector will be protected by the KMS key. |
| `lastSyncTime` | string (google-datetime) | Output only. For periodic connectors only, the last time a data sync was completed. |
| `latestPauseTime` | string (google-datetime) | Output only. The most recent timestamp when this DataConnector was paused, affecting all functionalities such as data synchronization. Pausing a connector has the following effects: - All functionalities, including data synchronization, are halted. - Any ongoing data synchronization job will be canceled. - No future data synchronization runs will be scheduled nor can be triggered. |
| `metadata` | GoogleCloudDiscoveryengineV1alphaDataConnectorConnectorMetadata | Optional. User-facing metadata for the connector. Populated from the connector's generated metadata / registry `ConnectorSource`. |
| `name` | string | Identifier. The full resource name of the Data Connector. Format: `projects/*/locations/*/collections/*/dataConnector`. |
| `nextSyncTime` | GoogleTypeDateTime | Defines the scheduled time for the next data synchronization. This field requires hour , minute, and time_zone from the IANA Time Zone Database (https://www.iana.org/time-zones). This is utilized when the data connector has a refresh interval greater than 1 day. When the hours or minutes are not specified, we will assume a sync time of 0:00. The user must provide a time zone to avoid ambiguity. |
| `oauthStaticIpAddresses` | `array<string>` | Output only. The static IP addresses used by this connector for OAuth APIs (e.g. end user authentication). These are surfaced separately from `static_ip_addresses` so that customers can apply granular firewall settings for OAuth endpoints. Only populated for connectors that have static IP enabled and are used for actions and/or federated search. |
| `params` | `map<string, any>` | Required data connector parameters in structured json format. |
| `privateConnectivityProjectId` | string | Output only. The tenant project ID associated with private connectivity connectors. This project must be allowlisted by in order for the connector to function. |
| `realtimeState` | string enum | Output only. real-time sync state Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `FAILED`, `RUNNING`, `WARNING`, `INITIALIZATION_FAILED`, `UPDATING`. |
| `realtimeSyncConfig` | GoogleCloudDiscoveryengineV1alphaDataConnectorRealtimeSyncConfig | Optional. The configuration for realtime sync. |
| `refreshInterval` | string (google-duration) | Required. The refresh interval for data sync. If duration is set to 0, the data will be synced in real time. The streaming feature is not supported yet (the same description gives a minimum of 30 minutes, so whether `0` is accepted is unconfirmed; see Notes). The minimum is 30 minutes and maximum is 7 days. When the refresh interval is set to the same value as the incremental refresh interval, incremental sync will be disabled. |
| `removeParamKeys` | `array<string>` | Optional. Specifies keys to be removed from the 'params' field. This is only active when 'params' is included in the 'update_mask' in an UpdateDataConnectorRequest. Deletion takes precedence if a key is both in 'remove_param_keys' and present in the 'params' field of the request. |
| `state` | string enum | Output only. State of the connector. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `FAILED`, `RUNNING`, `WARNING`, `INITIALIZATION_FAILED`, `UPDATING`. |
| `staticIpAddresses` | `array<string>` | Output only. The static IP addresses used by this connector. |
| `staticIpEnabled` | boolean | Optional. Whether customer has enabled static IP addresses for this connector. |
| `syncMode` | string enum | The data synchronization mode supported by the data connector. Values: `PERIODIC`, `STREAMING`, `UNSPECIFIED`. |
| `tag` | string | Optional. Immutable. User-facing, version-independent label for this connector. May be shared by multiple connectors under the same (project, location, collection, data_source); tag-based lookup returns the one with the greatest create_time. Optional at Create time. If the caller omits `tag`, the server auto-derives one from the collection_id (falling back to data_source, else a time-based `t-` sentinel). The auto-derived tag is subject to the same immutability guarantee as a caller-supplied one, so callers who care about the exact tag value should provide it explicitly rather than relying on the server default. Agent Designer resolves connectors via (data_source, tag) when set, falling back to the legacy resource-name lookup when unset, so connectors created before the tag-write launch continue to work without a backfill. |
| `updateTime` | string (google-datetime) | Output only. Timestamp the DataConnector was last updated. |
| `vpcscEnabled` | boolean | Output only. Whether the connector is created with VPC-SC enabled. |

### `GoogleCloudDiscoveryengineV1alphaDataConnectorConnectorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `author` | string | Optional. The party that authored the connector, e.g. "Google" or a third-party provider name. Lets end users see who authored a connector. |
| `description` | string | Optional. Human-readable description of the connector, shown on the connector detail page. One connector has a single description. |
| `note` | string | Optional. Free-form, multi-line note about the connector's capabilities or a custom note that can be set for the connector. |
| `shortDescription` | string | Optional. Short, subtitle-length description of the connector (e.g. shown beneath the connector name in list and detail views). |
| `title` | string | Optional. Display title of the connector. |

### `GoogleCloudDiscoveryengineV1alphaDataConnectorEndUserConfig` fields

| Field | Type | Description |
|---|---|---|
| `additionalParams` | `map<string, any>` | Optional. Any additional parameters needed for EUA. |
| `authParams` | `map<string, any>` | Optional. Any authentication parameters specific to EUA connectors. |
| `jsonAuthParams` | string | Optional. Any authentication parameters specific to EUA connectors in json string format. |
| `tenant` | GoogleCloudDiscoveryengineV1alphaTenant | Optional. The tenant project the connector is connected to. |

### `GoogleCloudDiscoveryengineV1alphaDataConnectorFederatedConfig` fields

| Field | Type | Description |
|---|---|---|
| `additionalParams` | `map<string, any>` | Optional. Any additional parameters needed for FEDERATED. |
| `authParams` | `map<string, any>` | Optional. Any authentication parameters specific to FEDERATED connectors. |
| `jsonAuthParams` | string | Optional. Any authentication parameters specific to FEDERATED connectors in json string format. |

### `GoogleCloudDiscoveryengineV1alphaDataConnectorRealtimeSyncConfig` fields

| Field | Type | Description |
|---|---|---|
| `realtimeSyncSecret` | string | Optional. The ID of the Secret Manager secret used for webhook secret. |
| `streamingError` | GoogleCloudDiscoveryengineV1alphaDataConnectorRealtimeSyncConfigStreamingError | Optional. Streaming error details. |
| `webhookUri` | string | Optional. Webhook url for the connector to specify additional params for realtime sync. |

### `GoogleCloudDiscoveryengineV1alphaDataConnectorRealtimeSyncConfigStreamingError` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | Optional. Error details. |
| `streamingErrorReason` | string enum | Optional. Streaming error. Values: `STREAMING_ERROR_REASON_UNSPECIFIED`, `STREAMING_SETUP_ERROR`, `STREAMING_SYNC_ERROR`, `INGRESS_ENDPOINT_REQUIRED`. |

### `GoogleCloudDiscoveryengineV1alphaDataConnectorSourceEntity` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Output only. The full resource name of the associated data store for the source entity. Format: `projects/*/locations/*/collections/*/dataStores/*`. When the connector is initialized by the DataConnectorService.SetUpDataConnector method, a DataStore is automatically created for each source entity. |
| `entityName` | string | The name of the entity. Supported values by data source: \* Salesforce: `Lead`, `Opportunity`, `Contact`, `Account`, `Case`, `Contract`, `Campaign` \* Jira: `Issue` \* Confluence: `Content`, `Space` |
| `healthcareFhirConfig` | GoogleCloudDiscoveryengineV1alphaHealthcareFhirConfig | Optional. Configuration for `HEALTHCARE_FHIR` vertical. |
| `jsonParams` | string | The parameters for the entity to facilitate data ingestion in json string format. |
| `keyPropertyMappings` | `map<string, string>` | Attributes for indexing. Key: Field name. Value: The key property to map a field to, such as `title`, and `description`. Supported key properties: \* `title`: The title for data record. This would be displayed on search results. \* `description`: The description for data record. This would be displayed on search results. |
| `params` | `map<string, any>` | The parameters for the entity to facilitate data ingestion in structured json format. |
| `startingSchema` | GoogleCloudDiscoveryengineV1alphaSchema | Optional. The start schema to use for the DataStore created from this SourceEntity. If unset, a default vertical specialized schema will be used. This field is only used by SetUpDataConnector API, and will be ignored if used in other APIs. This field will be omitted from all API responses including GetDataConnector API. To retrieve a schema of a DataStore, use SchemaService.GetSchema API instead. The provided schema will be validated against certain rules on schema. Learn more from this doc (https://cloud.google.com/generative-ai-app-builder/docs/provide-schema). |

### `GoogleCloudDiscoveryengineV1alphaDataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `sensitiveDataProtectionPolicy` | GoogleCloudDiscoveryengineV1alphaDataProtectionPolicySensitiveDataProtectionPolicy | Optional. Specifies the sensitive data protection policy for the connector source. |

### `GoogleCloudDiscoveryengineV1alphaDataProtectionPolicySensitiveDataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `policy` | string | Optional. Specifies the resource name of the Sensitive Data Protection content policy. |

### `GoogleCloudDiscoveryengineV1alphaDataStore` fields

| Field | Type | Description |
|---|---|---|
| `aclEnabled` | boolean | Immutable. Whether data in the DataStore has ACL information. If set to `true`, the source data must have ACL. ACL will be ingested when data is ingested by DocumentService.ImportDocuments methods. When ACL is enabled for the DataStore, Document can't be accessed by calling DocumentService.GetDocument or DocumentService.ListDocuments. Currently ACL is only supported in `GENERIC` industry vertical with non-`PUBLIC_WEBSITE` content config. |
| `advancedSiteSearchConfig` | GoogleCloudDiscoveryengineV1alphaAdvancedSiteSearchConfig | Optional. Configuration for advanced site search. |
| `billingEstimation` | GoogleCloudDiscoveryengineV1alphaDataStoreBillingEstimation | Output only. Data size estimation for billing. |
| `cmekConfig` | GoogleCloudDiscoveryengineV1alphaCmekConfig | Output only. CMEK-related information for the DataStore. |
| `configurableBillingApproach` | string enum | Optional. Configuration for configurable billing approach. See Values: `CONFIGURABLE_BILLING_APPROACH_UNSPECIFIED`, `CONFIGURABLE_SUBSCRIPTION_INDEXING_CORE`, `CONFIGURABLE_CONSUMPTION_EMBEDDING`. |
| `configurableBillingApproachUpdateTime` | string (google-datetime) | Output only. The timestamp when configurable_billing_approach was last updated. |
| `contentConfig` | string enum | Immutable. The content config of the data store. If this field is unset, the server behavior defaults to ContentConfig.NO_CONTENT. Values: `CONTENT_CONFIG_UNSPECIFIED`, `NO_CONTENT`, `CONTENT_REQUIRED`, `PUBLIC_WEBSITE`, `GOOGLE_WORKSPACE`. |
| `createTime` | string (google-datetime) | Output only. Timestamp the DataStore was created at. |
| `dataProtectionPolicy` | GoogleCloudDiscoveryengineV1alphaDataProtectionPolicy | Optional. Specifies the data protection policy for the data store. |
| `defaultSchemaId` | string | Output only. The id of the default Schema associated to this data store. |
| `displayName` | string | Required. The data store display name. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `documentProcessingConfig` | GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfig | Configuration for Document understanding and enrichment. |
| `federatedSearchConfig` | GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfig | Optional. If set, this DataStore is a federated search DataStore. |
| `healthcareFhirConfig` | GoogleCloudDiscoveryengineV1alphaHealthcareFhirConfig | Optional. Configuration for `HEALTHCARE_FHIR` vertical. |
| `iconUri` | string | Output only. Provides the icon URI of the data store's connector source, if this is a connector-backed data store. Empty for data stores without an associated connector source. In DataStoreService.ListDataStores and DataStoreService.GetDataStore, this is only populated when DataStoreView.DATA_STORE_VIEW_FULL is requested via ListDataStoresRequest.view or GetDataStoreRequest.view respectively. |
| `identityMappingStore` | string | Immutable. The fully qualified resource name of the associated IdentityMappingStore. This field can only be set for acl_enabled DataStores with `THIRD_PARTY` or `GSUITE` IdP. Format: `projects/{project}/locations/{location}/identityMappingStores/{identity_mapping_store}`. |
| `idpConfig` | GoogleCloudDiscoveryengineV1alphaIdpConfig | Output only. Data store level identity provider config. |
| `industryVertical` | string enum | Immutable. The industry vertical that the data store registers. Values: `INDUSTRY_VERTICAL_UNSPECIFIED`, `GENERIC`, `MEDIA`, `HEALTHCARE_FHIR`. |
| `isInfobotFaqDataStore` | boolean | Optional. If set, this DataStore is an Infobot FAQ DataStore. |
| `kmsKeyName` | string | Input only. The KMS key to be used to protect this DataStore at creation time. Must be set for requests that need to comply with CMEK Org Policy protections. If this field is set and processed successfully, the DataStore will be protected by the KMS key, as indicated in the cmek_config field. |
| `languageInfo` | GoogleCloudDiscoveryengineV1alphaLanguageInfo | Language info for DataStore. |
| `name` | string | Immutable. Identifier. The full resource name of the data store. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `naturalLanguageQueryUnderstandingConfig` | GoogleCloudDiscoveryengineV1alphaNaturalLanguageQueryUnderstandingConfig | Optional. Configuration for Natural Language Query Understanding. |
| `servingConfigDataStore` | GoogleCloudDiscoveryengineV1alphaDataStoreServingConfigDataStore | Optional. Stores serving config at DataStore level. |
| `solutionTypes` | `array<string enum>` | The solutions that the data store enrolls. Available solutions for each industry_vertical: \* `MEDIA`: `SOLUTION_TYPE_RECOMMENDATION` and `SOLUTION_TYPE_SEARCH`. \* `SITE_SEARCH`: `SOLUTION_TYPE_SEARCH` is automatically enrolled. Other solutions cannot be enrolled. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `startingSchema` | GoogleCloudDiscoveryengineV1alphaSchema | The start schema to use for this DataStore when provisioning it. If unset, a default vertical specialized schema will be used. This field is only used by CreateDataStore API, and will be ignored if used in other APIs. This field will be omitted from all API responses including CreateDataStore API. To retrieve a schema of a DataStore, use SchemaService.GetSchema API instead. The provided schema will be validated against certain rules on schema. Learn more from this doc (https://cloud.google.com/generative-ai-app-builder/docs/provide-schema). |
| `workspaceConfig` | GoogleCloudDiscoveryengineV1alphaWorkspaceConfig | Config to store data store type configuration for workspace data. This must be set when DataStore.content_config is set as DataStore.ContentConfig.GOOGLE_WORKSPACE. |

### `GoogleCloudDiscoveryengineV1alphaDataStoreBillingEstimation` fields

| Field | Type | Description |
|---|---|---|
| `structuredDataSize` | string (int64) | Data size for structured data in terms of bytes. |
| `structuredDataUpdateTime` | string (google-datetime) | Last updated timestamp for structured data. |
| `unstructuredDataSize` | string (int64) | Data size for unstructured data in terms of bytes. |
| `unstructuredDataUpdateTime` | string (google-datetime) | Last updated timestamp for unstructured data. |
| `websiteDataSize` | string (int64) | Data size for websites in terms of bytes. |
| `websiteDataUpdateTime` | string (google-datetime) | Last updated timestamp for websites. |

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `alloyDbConfig` | GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigAlloyDbConfig | AlloyDB config. If set, this DataStore is connected to AlloyDB. |
| `notebooklmConfig` | GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigNotebooklmConfig | NotebookLM config. If set, this DataStore is connected to NotebookLM Enterprise. |
| `thirdPartyOauthConfig` | GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigThirdPartyOauthConfig | Third Party OAuth config. If set, this DataStore is connected to a third party application. |

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigAlloyDbConfig` fields

| Field | Type | Description |
|---|---|---|
| `alloydbAiNlConfig` | GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbAiNaturalLanguageConfig | Optional. Configuration for Magic. |
| `alloydbConnectionConfig` | GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbConnectionConfig | Required. Configuration for connecting to AlloyDB. |
| `returnedFields` | `array<string>` | Optional. Fields to be returned in the search results. If empty, all fields will be returned. |

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbAiNaturalLanguageConfig` fields

| Field | Type | Description |
|---|---|---|
| `nlConfigId` | string | Optional. AlloyDb AI NL config id, i.e. the value that was used for calling `SELECT alloydb_ai_nl.g_create_configuration(...)`. Can be empty. |

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbConnectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `authMode` | string enum | Optional. Auth mode. Values: `AUTH_MODE_UNSPECIFIED`, `AUTH_MODE_SERVICE_ACCOUNT`, `AUTH_MODE_END_USER_ACCOUNT`. |
| `database` | string | Required. The AlloyDB database to connect to. |
| `enablePsvs` | boolean | Optional. If true, enable PSVS for AlloyDB. |
| `instance` | string | Required. The AlloyDB instance to connect to. |
| `password` | string | Required. Database password. If auth_mode = END_USER_ACCOUNT, it can be unset. In that case, the password will be inferred on the AlloyDB side, based on the authenticated user. |
| `user` | string | Required. Database user. If auth_mode = END_USER_ACCOUNT, it can be unset. In that case, the user will be inferred on the AlloyDB side, based on the authenticated user. |

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigNotebooklmConfig` fields

| Field | Type | Description |
|---|---|---|
| `notebooks` | `array<string>` | Optional. Restricts this data store to the given notebooks. When empty, the data store covers every notebook the querying user can access, which is the existing behaviour. Each entry is a full notebook resource name, such as `projects/*/locations/*/notebooks/*`. Scoping is enforced on results as well as requested upstream, so a notebook outside this list cannot appear in a search response through this data store even if the backend returns one. |
| `searchConfig` | string | Required. Search config name. Format: projects/\*/locations/global/notebookLmSearchConfigs/\* |

### `GoogleCloudDiscoveryengineV1alphaDataStoreFederatedSearchConfigThirdPartyOauthConfig` fields

| Field | Type | Description |
|---|---|---|
| `appName` | string | Optional. The type of the application. E.g., "jira", "box", etc. |
| `instanceName` | string | Optional. The instance name identifying the 3P app, e.g., "YOUR_TENANT-my". This is different from the instance_uri which is the full URL of the 3P app e.g., "https://YOUR_TENANT-my.sharepoint.com" (tenant placeholder added; see Notes). |

### `GoogleCloudDiscoveryengineV1alphaDataStoreServingConfigDataStore` fields

| Field | Type | Description |
|---|---|---|
| `disabledForServing` | boolean | Optional. If set true, the DataStore will not be available for serving search requests. |

### `GoogleCloudDiscoveryengineV1alphaDedicatedCrawlRateTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `autoRefreshCrawlErrorRate` | GoogleCloudDiscoveryengineV1alphaCrawlRateTimeSeries | Vertex AI's error rate time series of auto-refresh dedicated crawl. |
| `autoRefreshCrawlRate` | GoogleCloudDiscoveryengineV1alphaCrawlRateTimeSeries | Vertex AI's dedicated crawl rate time series of auto-refresh, which is the crawl rate of Google-CloudVertexBot when dedicate crawl is set, and the crawl rate is for best effort use cases like refreshing urls periodically. |
| `userTriggeredCrawlErrorRate` | GoogleCloudDiscoveryengineV1alphaCrawlRateTimeSeries | Vertex AI's error rate time series of user triggered dedicated crawl. |
| `userTriggeredCrawlRate` | GoogleCloudDiscoveryengineV1alphaCrawlRateTimeSeries | Vertex AI's dedicated crawl rate time series of user triggered crawl, which is the crawl rate of Google-CloudVertexBot when dedicate crawl is set, and user triggered crawl rate is for deterministic use cases like crawling urls or sitemaps specified by users. |

### `GoogleCloudDiscoveryengineV1alphaDeleteAgentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaDeleteCmekConfigMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaDeleteCollectionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaDeleteDataStoreMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaDeleteEngineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaDeleteIdentityMappingStoreMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaDeletePatientFiltersRequest` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore does not have a patient filter, a NOT_FOUND error will be returned. |

### `GoogleCloudDiscoveryengineV1alphaDeleteSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaDeleteSessionRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The resource name of the Session to delete. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/sessions/{session_id}` |

### `GoogleCloudDiscoveryengineV1alphaDeleteSitemapMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaDeleteTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaDeleteUserStoreMetadata` fields

| Field | Type | Description |
|---|---|---|
| `failureCount` | string (int64) | The number of end users under the user store that failed to be deleted. |
| `successCount` | string (int64) | The number of end users under the user store that were successfully deleted. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaDestinationConfig` fields

| Field | Type | Description |
|---|---|---|
| `destinations` | `array<GoogleCloudDiscoveryengineV1alphaDestinationConfigDestination>` | Optional. The destinations for the corresponding key. |
| `jsonParams` | string | Additional parameters for this destination config in json string format. |
| `key` | string | Optional. Unique destination identifier that is supported by the connector. |
| `params` | `map<string, any>` | Optional. Additional parameters for this destination config in structured json format. |

### `GoogleCloudDiscoveryengineV1alphaDestinationConfigDestination` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Publicly routable host. |
| `port` | integer (int32) | Optional. Target port number accepted by the destination. |

### `GoogleCloudDiscoveryengineV1alphaDialogflowAgentDefinition` fields

| Field | Type | Description |
|---|---|---|
| `dialogflowAgent` | string | Required. Resource name of the underlying Dialogflow Agent. Format: `projects/{project}/locations/{location}/agents/{agent}` |

### `GoogleCloudDiscoveryengineV1alphaDisableAdvancedSiteSearchMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaDistributeLicenseConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfigId` | string | Optional. Distribute seats to this license config instead of creating a new one. If not specified, a new license config will be created from the billing account license config. |
| `licenseCount` | string (int64) | Required. The number of licenses to distribute. |
| `location` | string | Required. The target GCP project region to distribute the license config to. |
| `projectNumber` | string (int64) | Required. The target GCP project number to distribute the license config to. |

### `GoogleCloudDiscoveryengineV1alphaDistributeLicenseConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfig` | GoogleCloudDiscoveryengineV1alphaLicenseConfig | The updated or created LicenseConfig. |

### `GoogleCloudDiscoveryengineV1alphaDocument` fields

| Field | Type | Description |
|---|---|---|
| `aclInfo` | GoogleCloudDiscoveryengineV1alphaDocumentAclInfo | Access control information for the document. |
| `content` | GoogleCloudDiscoveryengineV1alphaDocumentContent | The unstructured data linked to this document. Content can only be set and must be set if this document is under a `CONTENT_REQUIRED` data store. |
| `derivedStructData` | `map<string, any>` | Output only. This field is OUTPUT_ONLY. It contains derived data that are not in the original input document. |
| `id` | string | Immutable. The identifier of the document. Id should conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 128 characters. |
| `indexStatus` | GoogleCloudDiscoveryengineV1alphaDocumentIndexStatus | Output only. The index status of the document. \* If document is indexed successfully, the index_time field is populated. \* Otherwise, if document is not indexed due to errors, the error_samples field is populated. \* Otherwise, if document's index is in progress, the pending_message field is populated. |
| `indexTime` | string (google-datetime) | Output only. The time when the document was last indexed. If this field is populated, it means the document has been indexed. While documents typically become searchable within seconds of indexing, it can sometimes take up to a few hours. If this field is not populated, it means the document has never been indexed. |
| `jsonData` | string | The JSON string representation of the document. It should conform to the registered Schema or an `INVALID_ARGUMENT` error is thrown. |
| `name` | string | Immutable. The full resource name of the document. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `parentDocumentId` | string | The identifier of the parent document. Currently supports at most two level document hierarchy. Id should conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. |
| `schemaId` | string | The identifier of the schema located in the same data store. |
| `structData` | `map<string, any>` | The structured JSON data for the document. It should conform to the registered Schema or an `INVALID_ARGUMENT` error is thrown. |

### `GoogleCloudDiscoveryengineV1alphaDocumentAclInfo` fields

| Field | Type | Description |
|---|---|---|
| `readers` | `array<GoogleCloudDiscoveryengineV1alphaDocumentAclInfoAccessRestriction>` | Readers of the document. |

### `GoogleCloudDiscoveryengineV1alphaDocumentAclInfoAccessRestriction` fields

| Field | Type | Description |
|---|---|---|
| `idpWide` | boolean | All users within the Identity Provider. |
| `principals` | `array<GoogleCloudDiscoveryengineV1alphaPrincipal>` | List of principals. |

### `GoogleCloudDiscoveryengineV1alphaDocumentContent` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | The MIME type of the content. Supported types: \* `application/pdf` (PDF, only native PDFs are supported for now; the parse and chunk guide says scanned PDFs can be processed with the OCR parser for PDFs or the layout parser set in `documentProcessingConfig`, and the layout parser needs document chunking, which can't be turned on later for an existing data store; see Notes) \* `text/html` (HTML) \* `text/plain` (TXT) \* `application/xml` or `text/xml` (XML) \* `application/json` (JSON) \* `application/vnd.openxmlformats-officedocument.wordprocessingml.document` (DOCX) \* `application/vnd.openxmlformats-officedocument.presentationml.presentation` (PPTX) \* `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (XLSX) \* `application/vnd.ms-excel.sheet.macroenabled.12` (XLSM) The following types are supported only if layout parser is enabled in the data store: \* `image/bmp` (BMP) \* `image/gif` (GIF) \* `image/jpeg` (JPEG) \* `image/png` (PNG) \* `image/tiff` (TIFF) See https://www.iana.org/assignments/media-types/media-types.xhtml. |
| `rawBytes` | string (byte) | The content represented as a stream of bytes. The maximum length is 1,000,000 bytes (1 MB / ~0.95 MiB). Note: As with all `bytes` fields, this field is represented as pure binary in Protocol Buffers and base64-encoded string in JSON. For example, `abc123!?$*&()'-=@~` should be represented as `YWJjMTIzIT8kKiYoKSctPUB+` in JSON. See https://developers.google.com/protocol-buffers/docs/proto3#json. |
| `uri` | string | The URI of the content. Only Cloud Storage URIs (e.g. `gs://bucket-name/path/to/file`) are supported. The maximum file size is 2.5 MB for text-based formats, 200 MB for other formats. |

### `GoogleCloudDiscoveryengineV1alphaDocumentIndexStatus` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while indexing the document. If this field is populated, the document is not indexed due to errors. |
| `indexTime` | string (google-datetime) | The time when the document was indexed. If this field is populated, it means the document has been indexed. While documents typically become searchable within seconds of indexing, it can sometimes take up to a few hours. |
| `pendingMessage` | string | Immutable. The message indicates the document index is in progress. If this field is populated, the document index is pending. |

### `GoogleCloudDiscoveryengineV1alphaDocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `conversionValue` | number (float) | Optional. The conversion value associated with this Document. Must be set if UserEvent.event_type is "conversion". For example, a value of 1000 signifies that 1000 seconds were spent viewing a Document for the `watch` conversion type. |
| `id` | string | The Document resource ID. |
| `joined` | boolean | Output only. Whether the referenced Document can be found in the data store. |
| `name` | string | The Document resource full name, of the form: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/branches/{branch_id}/documents/{document_id}` |
| `promotionIds` | `array<string>` | The promotion IDs associated with this Document. Currently, this field is restricted to at most one ID. |
| `quantity` | integer (int32) | Quantity of the Document associated with the user event. Defaults to 1. For example, this field is 2 if two quantities of the same Document are involved in a `add-to-cart` event. Required for events of the following event types: \* `add-to-cart` \* `purchase` |
| `uri` | string | The Document URI - only allowed for website data stores. |

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfig` fields

| Field | Type | Description |
|---|---|---|
| `chunkingConfig` | GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigChunkingConfig | Whether chunking mode is enabled. |
| `defaultParsingConfig` | GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfig | Configurations for default Document parser. If not specified, we will configure it as default DigitalParsingConfig, and the default parsing config will be applied to all file types for Document parsing. |
| `name` | string | The full resource name of the Document Processing Config. Format: `projects/*/locations/*/collections/*/dataStores/*/documentProcessingConfig`. |
| `parsingConfigOverrides` | `map<string, GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfig>` | Map from file type to override the default parsing configuration based on the file type. Supported keys: \* `pdf`: Override parsing config for PDF files, either digital parsing, ocr parsing or layout parsing is supported. \* `html`: Override parsing config for HTML files, only digital parsing and layout parsing are supported. \* `docx`: Override parsing config for DOCX files, only digital parsing and layout parsing are supported. \* `pptx`: Override parsing config for PPTX files, only digital parsing and layout parsing are supported. \* `xlsm`: Override parsing config for XLSM files, only digital parsing and layout parsing are supported. \* `xlsx`: Override parsing config for XLSX files, only digital parsing and layout parsing are supported. |

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigChunkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `layoutBasedChunkingConfig` | GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigChunkingConfigLayoutBasedChunkingConfig | Configuration for the layout based chunking. |

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigChunkingConfigLayoutBasedChunkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `chunkSize` | integer (int32) | The token size limit for each chunk. Supported values: 100-500 (inclusive). Default value: 500. |
| `includeAncestorHeadings` | boolean | Whether to include appending different levels of headings to chunks from the middle of the document to prevent context loss. Default value: False. |

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfig` fields

| Field | Type | Description |
|---|---|---|
| `digitalParsingConfig` | GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfigDigitalParsingConfig | Configurations applied to digital parser. |
| `layoutParsingConfig` | GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfigLayoutParsingConfig | Configurations applied to layout parser. |
| `ocrParsingConfig` | GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfigOcrParsingConfig | Configurations applied to OCR parser. Currently it only applies to PDFs. |

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfigLayoutParsingConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableGetProcessedDocument` | boolean | Optional. If true, the processed document will be made available for the GetProcessedDocument API. |
| `enableImageAnnotation` | boolean | Optional. If true, the LLM based annotation is added to the image during parsing. |
| `enableLlmLayoutParsing` | boolean | Optional. If true, the pdf layout will be refined using an LLM. |
| `enableTableAnnotation` | boolean | Optional. If true, the LLM based annotation is added to the table during parsing. |
| `excludeHtmlClasses` | `array<string>` | Optional. List of HTML classes to exclude from the parsed content. |
| `excludeHtmlElements` | `array<string>` | Optional. List of HTML elements to exclude from the parsed content. |
| `excludeHtmlIds` | `array<string>` | Optional. List of HTML ids to exclude from the parsed content. |
| `structuredContentTypes` | `array<string>` | Optional. Contains the required structure types to extract from the document. Supported values: \* `shareholder-structure` |

### `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfigOcrParsingConfig` fields

| Field | Type | Description |
|---|---|---|
| `enhancedDocumentElements` | `array<string>` | \[DEPRECATED\] This field is deprecated. To use the additional enhanced document elements processing, please switch to `layout_parsing_config`. REST JSON field name of the replacement: `layoutParsingConfig` (`layout_parsing_config` in the description), a field of the enclosing `ParsingConfig` beside `ocrParsingConfig`, not a field of this message. |
| `useNativeText` | boolean | If true, will use native text instead of OCR text on pages containing native text. |

### `GoogleCloudDiscoveryengineV1alphaDoubleList` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (double)>` | Double values. |

### `GoogleCloudDiscoveryengineV1alphaDynamicTool` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. The description of the tool. |
| `displayName` | string | Optional. The display name of the tool. |
| `enabled` | boolean | Optional. Whether the tool is enabled. Because this is a proto3 `bool`, omitting it defaults to `false` (disabled), so callers declaring tools must pass `enabled: true` explicitly for the tool to be active. |
| `name` | string | Required. The name of the tool. |
| `readonly` | boolean | Optional. Indicates whether the tool is read-only and does not perform write operations. |

### `GoogleCloudDiscoveryengineV1alphaEmbeddingConfig` fields

| Field | Type | Description |
|---|---|---|
| `fieldPath` | string | Full field path in the schema mapped as embedding field. |

### `GoogleCloudDiscoveryengineV1alphaEnableAdvancedSiteSearchMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaEngine` fields

| Field | Type | Description |
|---|---|---|
| `agentGatewaySetting` | GoogleCloudDiscoveryengineV1alphaAgentGatewaySetting | Optional. The agent gateway setting for the engine. |
| `appType` | string enum | Optional. Immutable. This the application type which this engine resource represents. NOTE: this is a new concept independ of existing industry vertical or solution type. Values: `APP_TYPE_UNSPECIFIED`, `APP_TYPE_INTRANET`. |
| `associatedAgentRegistry` | string | Output only. The Agent registry containing the agents, MCP servers and tools associated with this engine. Derived server-side from the linked Agent Gateway's registry. |
| `chatEngineConfig` | GoogleCloudDiscoveryengineV1alphaEngineChatEngineConfig | Configurations for the Chat Engine. Only applicable if solution_type is SOLUTION_TYPE_CHAT. |
| `chatEngineMetadata` | GoogleCloudDiscoveryengineV1alphaEngineChatEngineMetadata | Output only. Additional information of the Chat Engine. Only applicable if solution_type is SOLUTION_TYPE_CHAT. |
| `cmekConfig` | GoogleCloudDiscoveryengineV1alphaCmekConfig | Output only. CMEK-related information for the Engine. |
| `commonConfig` | GoogleCloudDiscoveryengineV1alphaEngineCommonConfig | Common config spec that specifies the metadata of the engine. |
| `configurableBillingApproach` | string enum | Optional. Configuration for configurable billing approach. Values: `CONFIGURABLE_BILLING_APPROACH_UNSPECIFIED`, `CONFIGURABLE_BILLING_APPROACH_ENABLED`. |
| `connectorTenantInfo` | `map<string, string>` | Optional. Maps a connector ID (e.g., "hybrid-github", "shopify") to tenant-specific information required for that connector. The structure of the tenant information string is connector-dependent. |
| `createTime` | string (google-datetime) | Output only. Timestamp the Recommendation Engine was created at. |
| `dataStoreIds` | `array<string>` | Optional. The data stores associated with this engine. For SOLUTION_TYPE_SEARCH and SOLUTION_TYPE_RECOMMENDATION type of engines, they can only associate with at most one data store. If solution_type is SOLUTION_TYPE_CHAT, multiple DataStores in the same Collection can be associated here. Note that when used in CreateEngineRequest, one DataStore id must be provided as the system will use it for necessary initializations. |
| `delayedGlobalFeatureToggleStateAllowed` | boolean | Output only. Whether the project is allowed to set `global_feature_toggle_state` to `DELAYED`. |
| `disableAnalytics` | boolean | Optional. Whether to disable analytics for searches performed on this engine. |
| `displayName` | string | Required. The display name of the engine. Should be human readable. UTF-8 encoded string with limit of 1024 characters. |
| `effectiveFeatures` | `map<string, string enum>` | Output only. The complete, server-resolved state of every known feature toggle. Unlike `features`, which stores only explicit admin overrides, this map always contains an entry for every toggle. Clients should read toggle state from this field. |
| `featurePolicies` | `map<string, GoogleCloudDiscoveryengineV1alphaEngineFeaturePolicy>` | Optional. Per-feature access policies, keyed by feature toggle name (see `features`). A feature with no entry is available to every user when it is on. Only features that support access policies are accepted. |
| `features` | `map<string, string enum>` | Optional. Feature config for the engine to opt in or opt out of features. Supported keys: \* `*`: all features, if it's present, all other feature state settings are ignored. \* `agent-gallery` \* `no-code-agent-builder` \* `prompt-gallery` \* `model-selector` \* `notebook-lm` \* `people-search` \* `people-search-org-chart` \* `bi-directional-audio` \* `speech-to-text` \* `feedback` \* `session-sharing` \* `personalization-memory` \* `personalization-suggested-highlights` \* `mobile-app-access` \* `disable-agent-sharing` \* `disable-image-generation` \* `disable-video-generation` \* `music-generation` \* `speech-generation` \* `disable-onedrive-upload` \* `disable-talk-to-content` \* `disable-google-drive-upload` \* `disable-welcome-emails` \* `disable-canvas` \* `canvas-workspace` \* `canvas-app-builder` \* `skills` \* `skill-sharing` \* `skill-sharing-without-admin-approval` \* `skill-security-scan` \* `disable-projects` \* `sobi` \* `enable-end-user-sharing-with-groups` \* `single-agent-orchestration` \* `multi-agent-orchestration` \* `cross-product-intelligence` \* `workflow-agents` \* `in-app-notifications` \* `code-extraction` \* `remote-vm` \* `license-tier-badge` \* `canvas-app-sharing` \* `agent-marketplace` \* `agent-scheduling` \* `preview-agents` \* `plugins` |
| `globalFeatureToggleState` | string enum | Optional. Controls the global feature toggle state for the engine. Values: `GLOBAL_FEATURE_TOGGLE_STATE_UNSPECIFIED`, `DELAYED`, `SCHEDULED`, `GENERAL`, `EARLY`. |
| `industryVertical` | string enum | Optional. The industry vertical that the engine registers. The restriction of the Engine industry vertical is based on DataStore: Vertical on Engine has to match vertical of the DataStore linked to the engine. Values: `INDUSTRY_VERTICAL_UNSPECIFIED`, `GENERIC`, `MEDIA`, `HEALTHCARE_FHIR`. |
| `knowledgeGraphConfig` | GoogleCloudDiscoveryengineV1alphaEngineKnowledgeGraphConfig | Optional. Configurations for the Knowledge Graph. Only applicable if solution_type is SOLUTION_TYPE_SEARCH. |
| `marketplaceAgentVisibility` | string enum | Optional. The visibility of marketplace agents in the agent gallery. Values: `MARKETPLACE_AGENT_VISIBILITY_UNSPECIFIED`, `SHOW_AVAILABLE_AGENTS_ONLY`, `SHOW_AGENTS_ALREADY_INTEGRATED`, `SHOW_AGENTS_ALREADY_PURCHASED`, `SHOW_ALL_AGENTS`. |
| `mediaRecommendationEngineConfig` | GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfig | Configurations for the Media Engine. Only applicable on the data stores with solution_type SOLUTION_TYPE_RECOMMENDATION and IndustryVertical.MEDIA vertical. |
| `modelConfigs` | `map<string, string enum>` | Optional. Maps a model name to its specific configuration for this engine. This allows admin users to turn on/off individual models. This only stores models whose states are overridden by the admin. When the state is unspecified, or model_configs is empty for this model, the system will decide if this model should be available or not based on the default configuration. For example, a preview model should be disabled by default if the admin has not chosen to enable it. |
| `name` | string | Immutable. Identifier. The fully qualified resource name of the engine. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` engine should be 1-63 characters, and valid characters are `/[a-z0-9][a-z0-9-_]*/` (pattern restored from the source proto; see Notes). Otherwise, an INVALID_ARGUMENT error is returned. |
| `observabilityConfig` | GoogleCloudDiscoveryengineV1alphaObservabilityConfig | Optional. Observability config for the engine. |
| `procurementContactEmails` | `array<string>` | Optional. The emails of the procurement contacts. |
| `recommendationMetadata` | GoogleCloudDiscoveryengineV1alphaEngineRecommendationMetadata | Output only. Additional information of a recommendation engine. Only applicable if solution_type is SOLUTION_TYPE_RECOMMENDATION. |
| `searchEngineConfig` | GoogleCloudDiscoveryengineV1alphaEngineSearchEngineConfig | Configurations for the Search Engine. Only applicable if solution_type is SOLUTION_TYPE_SEARCH. |
| `sessionConfig` | GoogleCloudDiscoveryengineV1alphaSessionConfig | Optional. Non-empty default. Session config for the engine. |
| `similarDocumentsConfig` | GoogleCloudDiscoveryengineV1alphaEngineSimilarDocumentsEngineConfig | Additional config specs for a `similar-items` engine. |
| `solutionType` | string enum | Required. The solutions of the engine. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp the Recommendation Engine was last updated. |

### `GoogleCloudDiscoveryengineV1alphaEngineChatEngineConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentCreationConfig` | GoogleCloudDiscoveryengineV1alphaEngineChatEngineConfigAgentCreationConfig | The configurationt generate the Dialogflow agent that is associated to this Engine. Note that these configurations are one-time consumed by and passed to Dialogflow service. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation. |
| `allowCrossRegion` | boolean | Optional. If the flag set to true, we allow the agent and engine are in different locations, otherwise the agent and engine are required to be in the same location. The flag is set to false by default. Note that the `allow_cross_region` are one-time consumed by and passed to EngineService.CreateEngine. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation. |
| `dialogflowAgentToLink` | string | The resource name of an exist Dialogflow agent to link to this Chat Engine. Customers can either provide `agent_creation_config` to create agent or provide an agent name that links the agent with the Chat engine. Format: `projects/<Project ID>/locations/<Location ID>/agents/<Agent ID>` (placeholders restored from the source proto; see Notes). Note that the `dialogflow_agent_to_link` are one-time consumed by and passed to Dialogflow service. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation. Use ChatEngineMetadata.dialogflow_agent for actual agent association after Engine is created. |

### `GoogleCloudDiscoveryengineV1alphaEngineChatEngineConfigAgentCreationConfig` fields

| Field | Type | Description |
|---|---|---|
| `business` | string | Name of the company, organization or other entity that the agent represents. Used for knowledge connector LLM prompt and for knowledge search. |
| `defaultLanguageCode` | string | Required. The default language of the agent as a language tag. See Language Support (https://cloud.google.com/dialogflow/docs/reference/language) for a list of the currently supported language codes. |
| `location` | string | Agent location for Agent creation, supported values: global/us/eu. If not provided, us Engine will create Agent using us-central-1 by default; eu Engine will create Agent using eu-west-1 by default. |
| `timeZone` | string | Required. The time zone of the agent from the time zone database (https://www.iana.org/time-zones), e.g., America/New_York, Europe/Paris. |

### `GoogleCloudDiscoveryengineV1alphaEngineChatEngineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dialogflowAgent` | string | The resource name of a Dialogflow agent, that this Chat Engine refers to. Format: `projects/<Project ID>/locations/<Location ID>/agents/<Agent ID>` (placeholders restored from the source proto; see Notes). |

### `GoogleCloudDiscoveryengineV1alphaEngineCommonConfig` fields

| Field | Type | Description |
|---|---|---|
| `companyName` | string | The name of the company, business or entity that is associated with the engine. Setting this may help improve LLM related features. |

### `GoogleCloudDiscoveryengineV1alphaEngineFeaturePolicy` fields

| Field | Type | Description |
|---|---|---|
| `allowedMembers` | `array<GoogleCloudDiscoveryengineV1alphaEngineFeaturePolicyMember>` | Optional. Members who may use the feature. |
| `defaultAccess` | string enum | Optional. Access for users who match neither list. If unset, a policy with `allowed_members` denies everyone else, and a policy with only `denied_members` allows everyone else. Values: `DEFAULT_ACCESS_UNSPECIFIED`, `ALLOW`, `DENY`. |
| `deniedMembers` | `array<GoogleCloudDiscoveryengineV1alphaEngineFeaturePolicyMember>` | Optional. Members who may not use the feature. Takes precedence over `allowed_members`. |

### `GoogleCloudDiscoveryengineV1alphaEngineFeaturePolicyMember` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. Label shown in the console. Never used for evaluation. |
| `id` | string | Required. Identifier evaluated at serving time. Its format depends on the project's identity provider: \* Google identity (`GSUITE`): the group or user email. For groups, the server resolves the email to a group ID on write and returns the email on read. \* Workforce Identity Federation (`THIRD_PARTY`), groups: the value the provider emits in `google.groups`. With SCIM this is the SCIM group ID; without SCIM and with the default Microsoft Entra mapping it is the Entra group object ID. \* Workforce Identity Federation, users: the user's workforce identity subject. |
| `type` | string enum | Required. Kind of member. Values: `TYPE_UNSPECIFIED`, `USER`, `GROUP`. |
| `verification` | string enum | Output only. Result of the server's directory check when the member was saved. Values: `VERIFICATION_UNSPECIFIED`, `VERIFIED`, `NOT_FOUND`, `NOT_VERIFIABLE`, `CHECK_FAILED`. |

### `GoogleCloudDiscoveryengineV1alphaEngineKnowledgeGraphConfig` fields

| Field | Type | Description |
|---|---|---|
| `cloudKnowledgeGraphTypes` | `array<string>` | Specify entity types to support. |
| `enableCloudKnowledgeGraph` | boolean | Whether to enable the Cloud Knowledge Graph for the engine. Defaults to false if not specified. |
| `enablePrivateKnowledgeGraph` | boolean | Whether to enable the Private Knowledge Graph for the engine. Defaults to false if not specified. |
| `featureConfig` | GoogleCloudDiscoveryengineV1alphaEngineKnowledgeGraphConfigFeatureConfig | Optional. Feature config for the Knowledge Graph. |
| `privateKnowledgeGraphTypes` | `array<string>` | Specify entity types to support. |

### `GoogleCloudDiscoveryengineV1alphaEngineKnowledgeGraphConfigFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `disablePrivateKgAutoComplete` | boolean | Whether to disable the private KG auto complete for the engine. Defaults to false if not specified. |
| `disablePrivateKgEnrichment` | boolean | Whether to disable the private KG enrichment for the engine. Defaults to false if not specified. |
| `disablePrivateKgQueryUiChips` | boolean | Whether to disable the private KG for query UI chips. Defaults to false if not specified. |
| `disablePrivateKgQueryUnderstanding` | boolean | Whether to disable the private KG query understanding for the engine. Defaults to false if not specified. |

### `GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfig` fields

| Field | Type | Description |
|---|---|---|
| `engineFeaturesConfig` | GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigEngineFeaturesConfig | Optional. Additional engine features config. |
| `optimizationObjective` | string | The optimization objective. e.g., `cvr`. This field together with optimization_objective describe engine metadata to use to control engine training and serving. Currently supported values: `ctr`, `cvr`. If not specified, we choose default based on engine type. Default depends on type of recommendation: `recommended-for-you` => `ctr` `others-you-may-like` => `ctr` |
| `optimizationObjectiveConfig` | GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigOptimizationObjectiveConfig | Name and value of the custom threshold for cvr optimization_objective. For target_field `watch-time`, target_field_value must be an integer value indicating the media progress time in seconds between (0, 86400\] (excludes 0, includes 86400) (e.g., 90). For target_field `watch-percentage`, the target_field_value must be a valid float value between (0, 1.0\] (excludes 0, includes 1.0) (e.g., 0.5). |
| `trainingState` | string enum | The training state that the engine is in (e.g. `TRAINING` or `PAUSED`). Since part of the cost of running the service is frequency of training - this can be used to determine when to train engine in order to control cost. If not specified: the default value for `CreateEngine` method is `TRAINING`. The default value for `UpdateEngine` method is to keep the state the same as before. Values: `TRAINING_STATE_UNSPECIFIED`, `PAUSED`, `TRAINING`. |
| `type` | string | Required. The type of engine. e.g., `recommended-for-you`. This field together with optimization_objective describe engine metadata to use to control engine training and serving. Currently supported values: `recommended-for-you`, `others-you-may-like`, `more-like-this`, `most-popular-items`. |

### `GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigEngineFeaturesConfig` fields

| Field | Type | Description |
|---|---|---|
| `mostPopularConfig` | GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigMostPopularFeatureConfig | Most popular engine feature config. |
| `recommendedForYouConfig` | GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigRecommendedForYouFeatureConfig | Recommended for you engine feature config. |

### `GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigMostPopularFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `timeWindowDays` | string (int64) | The time window of which the engine is queried at training and prediction time. Positive integers only. The value translates to the last X days of events. Currently required for the `most-popular-items` engine. |

### `GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigOptimizationObjectiveConfig` fields

| Field | Type | Description |
|---|---|---|
| `targetField` | string | Required. The name of the field to target. Currently supported values: `watch-percentage`, `watch-time`. |
| `targetFieldValueFloat` | number (float) | Required. The threshold to be applied to the target (e.g., 0.5). |

### `GoogleCloudDiscoveryengineV1alphaEngineMediaRecommendationEngineConfigRecommendedForYouFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `contextEventType` | string | The type of event with which the engine is queried at prediction time. If set to `generic`, only `view-item`, `media-play`,and `media-complete` will be used as `context-event` in engine training. If set to `view-home-page`, `view-home-page` will also be used as `context-events` in addition to `view-item`, `media-play`, and `media-complete`. Currently supported for the `recommended-for-you` engine. Currently supported values: `view-home-page`, `generic`. |

### `GoogleCloudDiscoveryengineV1alphaEngineRecommendationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dataState` | string enum | Output only. The state of data requirements for this engine: `DATA_OK` and `DATA_ERROR`. Engine cannot be trained if the data is in `DATA_ERROR` state. Engine can have `DATA_ERROR` state even if serving state is `ACTIVE`: engines were trained successfully before, but cannot be refreshed because the underlying engine no longer has sufficient data for training. Values: `DATA_STATE_UNSPECIFIED`, `DATA_OK`, `DATA_ERROR`. |
| `lastTrainTime` | string (google-datetime) | Output only. The timestamp when the latest successful training finished. Only applicable on Media Recommendation engines. |
| `lastTuneTime` | string (google-datetime) | Output only. The timestamp when the latest successful tune finished. Only applicable on Media Recommendation engines. |
| `servingState` | string enum | Output only. The serving state of the engine: `ACTIVE`, `NOT_ACTIVE`. Values: `SERVING_STATE_UNSPECIFIED`, `INACTIVE`, `ACTIVE`, `TUNED`. |
| `tuningOperation` | string | Output only. The latest tune operation id associated with the engine. Only applicable on Media Recommendation engines. If present, this operation id can be used to determine if there is an ongoing tune for this engine. To check the operation status, send the GetOperation request with this operation id in the engine resource format. If no tuning has happened for this engine, the string is empty. |

### `GoogleCloudDiscoveryengineV1alphaEngineSearchEngineConfig` fields

| Field | Type | Description |
|---|---|---|
| `requiredSubscriptionTier` | string enum | Optional. The required subscription tier of this engine. If the required subscription tier is search, user with higher license tier like assist can still access the standalone app associated with this engine. Web grounding feature is only available on the app if it is set as SubscriptionTier.SUBSCRIPTION_TIER_SEARCH_AND_ASSISTANT. Values: `SUBSCRIPTION_TIER_UNSPECIFIED`, `SUBSCRIPTION_TIER_SEARCH`, `SUBSCRIPTION_TIER_SEARCH_AND_ASSISTANT`, `SUBSCRIPTION_TIER_NOTEBOOK_LM`, `SUBSCRIPTION_TIER_FRONTLINE_WORKER`, `SUBSCRIPTION_TIER_AGENTSPACE_STARTER`, `SUBSCRIPTION_TIER_AGENTSPACE_BUSINESS`, `SUBSCRIPTION_TIER_ENTERPRISE`, `SUBSCRIPTION_TIER_ENTERPRISE_EMERGING`, `SUBSCRIPTION_TIER_EDU`, `SUBSCRIPTION_TIER_EDU_PRO`, `SUBSCRIPTION_TIER_EDU_EMERGING`, `SUBSCRIPTION_TIER_EDU_PRO_EMERGING`, `SUBSCRIPTION_TIER_FRONTLINE_STARTER`, `SUBSCRIPTION_TIER_CONSUMPTION_ONLY`, `SUBSCRIPTION_TIER_EDU_GOV_EMERGING`. |
| `searchAddOns` | `array<string enum>` | The add-on that this search engine enables. Values: `SEARCH_ADD_ON_UNSPECIFIED`, `SEARCH_ADD_ON_LLM`. |
| `searchTier` | string enum | The search feature tier of this engine. Different tiers might have different pricing. To learn more, check the pricing documentation. Defaults to SearchTier.SEARCH_TIER_STANDARD if not specified. Values: `SEARCH_TIER_UNSPECIFIED`, `SEARCH_TIER_STANDARD`, `SEARCH_TIER_ENTERPRISE`. |

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequest` fields

| Field | Type | Description |
|---|---|---|
| `fileDataSource` | GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequestFileDataSource | Structured or unstructured data. |
| `websiteDataSource` | GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequestWebsiteDataSource | Website data. |

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequestFileDataSource` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudDiscoveryengineV1alphaBigQuerySource | BigQuery input source. |
| `gcsSource` | GoogleCloudDiscoveryengineV1alphaGcsSource | Cloud Storage location for the input content. |

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequestWebsiteDataSource` fields

| Field | Type | Description |
|---|---|---|
| `estimatorUriPatterns` | `array<GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequestWebsiteDataSourceEstimatorUriPattern>` | Required. The URI patterns to estimate the data sizes. At most 10 patterns are allowed, otherwise an INVALID_ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequestWebsiteDataSourceEstimatorUriPattern` fields

| Field | Type | Description |
|---|---|---|
| `exactMatch` | boolean | Whether we infer the generated URI or use the exact provided one. |
| `exclusive` | boolean | Whether the pattern is exclusive or not. If set to true, the pattern is considered exclusive. If unset or set to false, the pattern is considered inclusive by default. |
| `providedUriPattern` | string | User provided URI pattern. For example, `foo.com/bar/*`. |

### `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataSizeBytes` | string (int64) | Data size in terms of bytes. |
| `documentCount` | string (int64) | Total number of documents. |

### `GoogleCloudDiscoveryengineV1alphaEvaluation` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp the Evaluation was created at. |
| `endTime` | string (google-datetime) | Output only. Timestamp the Evaluation was completed at. |
| `error` | GoogleRpcStatus | Output only. The error that occurred during evaluation. Only populated when the evaluation's state is FAILED. |
| `errorSamples` | `array<GoogleRpcStatus>` | Output only. A sample of errors encountered while processing the request. |
| `evaluationSpec` | GoogleCloudDiscoveryengineV1alphaEvaluationEvaluationSpec | Required. The specification of the evaluation. |
| `name` | string | Identifier. The full resource name of the Evaluation, in the format of `projects/{project}/locations/{location}/evaluations/{evaluation}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `qualityMetrics` | GoogleCloudDiscoveryengineV1alphaQualityMetrics | Output only. The metrics produced by the evaluation, averaged across all SampleQuerys in the SampleQuerySet. Only populated when the evaluation's state is SUCCEEDED. |
| `state` | string enum | Output only. The state of the evaluation. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`. |

### `GoogleCloudDiscoveryengineV1alphaEvaluationEvaluationSpec` fields

| Field | Type | Description |
|---|---|---|
| `querySetSpec` | GoogleCloudDiscoveryengineV1alphaEvaluationEvaluationSpecQuerySetSpec | Optional. The specification of the query set. |
| `searchRequest` | GoogleCloudDiscoveryengineV1alphaSearchRequest | Required. The search request that is used to perform the evaluation. Only the following fields within SearchRequest are supported; if any other fields are provided, an UNSUPPORTED error will be returned: \* SearchRequest.serving_config \* SearchRequest.branch \* SearchRequest.canonical_filter \* SearchRequest.query_expansion_spec \* SearchRequest.spell_correction_spec \* SearchRequest.content_search_spec \* SearchRequest.user_pseudo_id |

### `GoogleCloudDiscoveryengineV1alphaEvaluationEvaluationSpecQuerySetSpec` fields

| Field | Type | Description |
|---|---|---|
| `sampleQuerySet` | string | Optional. The full resource name of the SampleQuerySet used for the evaluation, in the format of `projects/{project}/locations/{location}/sampleQuerySets/{sampleQuerySet}`. |

### `GoogleCloudDiscoveryengineV1alphaExportMetricsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaExportMetricsRequest` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | GoogleCloudDiscoveryengineV1alphaOutputConfig | Required. The output location of the data. |
| `startDate` | GoogleTypeDate | Optional. The earliest date (inclusive), interpreted in the UTC time zone, whose metrics are included in the export. If unset, defaults to 30 days before the current UTC date. The value must be a valid calendar date that is not in the future and not older than 180 days (the source data retention window); otherwise the request fails with `INVALID_ARGUMENT`. |

### `GoogleCloudDiscoveryengineV1alphaExportUserLicensesResponse` fields

| Field | Type | Description |
|---|---|---|
| `csvData` | string (byte) | The full CSV document as raw bytes: the header row followed by one row per UserLicense. Contains user license data (e.g. user emails). An export with no matching licenses contains only the header row. |

### `GoogleCloudDiscoveryengineV1alphaExternalIdentity` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The display name of the user or group. |
| `externalId` | string | The unique 3P ID(external_id) of the entity (user or group). |
| `groupMetadata` | GoogleCloudDiscoveryengineV1alphaExternalIdentityGroupMetadata | Metadata corresponding to the external user. |
| `subject` | string | Output only. Represents the canonical IAM subject identifier (for users) or group identifier (for groups), derived from the workforce-pool claim mapping. Falls back to custom logic if not set. This must be used for IAM bindings. |
| `userMetadata` | GoogleCloudDiscoveryengineV1alphaExternalIdentityUserMetadata | Metadata corresponding to the external user. |

### `GoogleCloudDiscoveryengineV1alphaExternalIdentityUserMetadata` fields

| Field | Type | Description |
|---|---|---|
| `familyName` | string | The user's family name. |
| `givenName` | string | The user's given name. |
| `primaryEmail` | string | The user's primary email address (populated from SCIM `emails[type=work]`). Do not use this for IAM bindings. Use ExternalIdentity.subject. |

### `GoogleCloudDiscoveryengineV1alphaFactChunk` fields

| Field | Type | Description |
|---|---|---|
| `chunkText` | string | Text content of the fact chunk. Can be at most 10K characters long. |
| `domain` | string | The domain of the source. |
| `index` | integer (int32) | The index of this chunk. Currently, only used for the streaming mode. |
| `source` | string | Source from which this fact chunk was retrieved. If it was retrieved from the GroundingFacts provided in the request then this field will contain the index of the specific fact from which this chunk was retrieved. |
| `sourceMetadata` | `map<string, string>` | More fine-grained information for the source reference. |
| `title` | string | The title of the source. |
| `uri` | string | The URI of the source. |

### `GoogleCloudDiscoveryengineV1alphaFeedback` fields

| Field | Type | Description |
|---|---|---|
| `comment` | string | Optional. The additional user comment of the feedback. |
| `componentVersion` | string | Optional. The version of the component that this report is being sent from. |
| `conversationInfo` | GoogleCloudDiscoveryengineV1alphaFeedbackConversationInfo | The related conversation information when user gives feedback. |
| `dataTermsAccepted` | boolean | Optional. Whether the customer accepted data use terms. |
| `feedbackSource` | string enum | Optional. The UI component the user feedback comes from, which could be GOOGLE_CONSOLE, GOOGLE_WIDGET, GOOGLE_WEBAPP. Values: `FEEDBACK_SOURCE_UNSPECIFIED`, `GOOGLE_CONSOLE`, `GOOGLE_WIDGET`, `GOOGLE_WEBAPP`, `GOOGLE_AGENTSPACE_MOBILE`, `GOOGLE_AGENTSPACE_DESKTOP`. |
| `feedbackType` | string enum | Required. Indicates whether the user gives a positive or negative feedback. Values: `FEEDBACK_TYPE_UNSPECIFIED`, `LIKE`, `DISLIKE`. |
| `llmModelVersion` | string | The version of the LLM model that was used to generate the response. |
| `modelArmorDisputeInfo` | GoogleCloudDiscoveryengineV1alphaFeedbackModelArmorDisputeInfo | Optional. Optional Model Armor false-positive dispute metadata attached to feedback. |
| `reasons` | `array<string enum>` | Optional. The reasons why the user gives feedback. Values: `REASON_UNSPECIFIED`, `INACCURATE_RESPONSE`, `NOT_RELEVANT`, `INCOMPREHENSIVE`, `OFFENSIVE_OR_UNSAFE`, `FORMAT_AND_STYLES`, `BAD_CITATION`, `CANVAS_NOT_GENERATED`, `CANVAS_QUALITY_BAD`, `CANVAS_EXPORT_FAILED`, `RELEVANT`, `COMPREHENSIVE`, `GOOD_CITATION`, `ACCURATE`. |

### `GoogleCloudDiscoveryengineV1alphaFeedbackConversationInfo` fields

| Field | Type | Description |
|---|---|---|
| `answerQueryToken` | string | Optional. The token which could be used to fetch the answer log. |
| `assistToken` | string | Optional. The token which could be used to fetch the assistant log. |
| `query` | GoogleCloudDiscoveryengineV1alphaQuery | Required. The user's search query. |
| `questionIndex` | integer (int32) | The index of the user input within the conversation messages. |
| `session` | string | Name of the newly generated or continued session. |
| `stepSeqNum` | string (int64) | Optional. The `TaskServerEvent.seq_num` of the step that opened the rated agent task reply. |
| `taskName` | string | Optional. The full resource name of the Sobi task if the conversation was handled by a long-running agent task. Format (canonical, or the short alias the Task API also accepts): projects/{project}/locations/{location}/agents/{agent}/tasks/{task} projects/{project}/locations/{location}/tasks/{task} |
| `trajectoryId` | string | Optional. The runtime trajectory id of the rated agent task turn, as set on `TaskServerEvent.trajectory_id`. Shared by all steps of the turn. |

### `GoogleCloudDiscoveryengineV1alphaFeedbackModelArmorDisputeInfo` fields

| Field | Type | Description |
|---|---|---|
| `expectedLabel` | string | Optional. The expected-label reason chip selected by the user (for example, "Everyday question" or "Legitimate work-related query"). |
| `sanitizationResultJson` | string | Optional. The raw Model Armor `SanitizationResult`, serialized as JSON. |
| `templateName` | string | Optional. Resource name of the Model Armor template that produced the sanitization result, in the format `projects/{project}/locations/{location}/templates/{id}`. |

### `GoogleCloudDiscoveryengineV1alphaFetchDomainVerificationStatusResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `targetSites` | `array<GoogleCloudDiscoveryengineV1alphaTargetSite>` | List of TargetSites containing the site verification status. |
| `totalSize` | integer (int32) | The total number of items matching the request. This will always be populated in the response. |

### `GoogleCloudDiscoveryengineV1alphaFetchSitemapsResponse` fields

| Field | Type | Description |
|---|---|---|
| `sitemapsMetadata` | `array<GoogleCloudDiscoveryengineV1alphaFetchSitemapsResponseSitemapMetadata>` | List of Sitemaps fetched. |

### `GoogleCloudDiscoveryengineV1alphaFetchSitemapsResponseSitemapMetadata` fields

| Field | Type | Description |
|---|---|---|
| `sitemap` | GoogleCloudDiscoveryengineV1alphaSitemap | The Sitemap. |

### `GoogleCloudDiscoveryengineV1alphaFhirStoreSource` fields

| Field | Type | Description |
|---|---|---|
| `fhirStore` | string | Required. The full resource name of the FHIR store to import data from, in the format of `projects/{project}/locations/{location}/datasets/{dataset}/fhirStores/{fhir_store}`. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the FhirStore export to a specific Cloud Storage directory. |
| `resourceTypes` | `array<string>` | The FHIR resource types to import. The resource types should be a subset of all supported FHIR resource types (https://cloud.google.com/generative-ai-app-builder/docs/fhir-schema-reference#resource-level-specification). Default to all supported FHIR resource types if empty. |
| `updateFromLatestPredefinedSchema` | boolean | Optional. Whether to update the DataStore schema to the latest predefined schema. If true, the DataStore schema will be updated to include any FHIR fields or resource types that have been added since the last import and corresponding FHIR resources will be imported from the FHIR store. Note this field cannot be used in conjunction with `resource_types`. It should be used after initial import. |

### `GoogleCloudDiscoveryengineV1alphaFieldConfig` fields

| Field | Type | Description |
|---|---|---|
| `advancedSiteSearchDataSources` | `array<string enum>` | If this field is set, only the corresponding source will be indexed for this field. Otherwise, the values from different sources are merged. Assuming a page with `<author, a>` in meta tag, and `<author, b>` in page map: if this enum is set to METATAGS, we will only index `<author, a>`; if this enum is not set, we will merge them and index `<author, [a, b]>` (values restored from the source proto; see Notes). Values: `ADVANCED_SITE_SEARCH_DATA_SOURCE_UNSPECIFIED`, `METATAGS`, `PAGEMAP`, `URI_PATTERN_MAPPING`, `SCHEMA_ORG`. |
| `completableOption` | string enum | If completable_option is COMPLETABLE_ENABLED, field values are directly used and returned as suggestions for Autocomplete in CompletionService.CompleteQuery. If completable_option is unset, the server behavior defaults to COMPLETABLE_DISABLED for fields that support setting completable options, which are just `string` fields. For those fields that do not support setting completable options, the server will skip completable option setting, and setting completable_option for those fields will throw `INVALID_ARGUMENT` error. Values: `COMPLETABLE_OPTION_UNSPECIFIED`, `COMPLETABLE_ENABLED`, `COMPLETABLE_DISABLED`. |
| `dynamicFacetableOption` | string enum | If dynamic_facetable_option is DYNAMIC_FACETABLE_ENABLED, field values are available for dynamic facet. Could only be DYNAMIC_FACETABLE_DISABLED if FieldConfig.indexable_option is INDEXABLE_DISABLED. Otherwise, an `INVALID_ARGUMENT` error will be returned. If dynamic_facetable_option is unset, the server behavior defaults to DYNAMIC_FACETABLE_DISABLED for fields that support setting dynamic facetable options. For those fields that do not support setting dynamic facetable options, such as `object` and `boolean`, the server will skip dynamic facetable option setting, and setting dynamic_facetable_option for those fields will throw `INVALID_ARGUMENT` error. Values: `DYNAMIC_FACETABLE_OPTION_UNSPECIFIED`, `DYNAMIC_FACETABLE_ENABLED`, `DYNAMIC_FACETABLE_DISABLED`. |
| `fieldPath` | string | Required. Field path of the schema field. For example: `title`, `description`, `release_info.release_year`. |
| `fieldType` | string enum | Output only. Raw type of the field. Values: `FIELD_TYPE_UNSPECIFIED`, `OBJECT`, `STRING`, `NUMBER`, `INTEGER`, `BOOLEAN`, `GEOLOCATION`, `DATETIME`. |
| `indexableOption` | string enum | If indexable_option is INDEXABLE_ENABLED, field values are indexed so that it can be filtered or faceted in SearchService.Search. If indexable_option is unset, the server behavior defaults to INDEXABLE_DISABLED for fields that support setting indexable options. For those fields that do not support setting indexable options, such as `object` and `boolean` and key properties, the server will skip indexable_option setting, and setting indexable_option for those fields will throw `INVALID_ARGUMENT` error. Values: `INDEXABLE_OPTION_UNSPECIFIED`, `INDEXABLE_ENABLED`, `INDEXABLE_DISABLED`. |
| `keyPropertyType` | string | Output only. Type of the key property that this field is mapped to. Empty string if this is not annotated as mapped to a key property. Example types are `title`, `description`. Full list is defined by `keyPropertyMapping` in the schema field annotation. If the schema field has a `KeyPropertyMapping` annotation, `indexable_option` and `searchable_option` of this field cannot be modified. |
| `metatagName` | string | Optional. The metatag name found in the HTML page. If user defines this field, the value of this metatag name will be used to extract metatag. If the user does not define this field, the FieldConfig.field_path will be used to extract metatag. |
| `partialMatchableOption` | string enum | Optional. If partial_matchable_option is PARTIAL_MATCHABLE_OPTION_ENABLED, field values are partial matchable. If partial_matchable_option is unset, the server behavior defaults to PARTIAL_MATCHABLE_OPTION_DISABLED for fields that support setting partial matchable options. For those fields that do not support setting partial matchable options, the server will skip partial matchable option setting, and setting partial_matchable_option for those fields will throw `INVALID_ARGUMENT` error. Values: `PARTIAL_MATCHABLE_OPTION_UNSPECIFIED`, `PARTIAL_MATCHABLE_OPTION_ENABLED`, `PARTIAL_MATCHABLE_OPTION_DISABLED`. |
| `prefixMatchableOption` | string enum | Optional. If prefix_matchable_option is PREFIX_MATCHABLE_OPTION_ENABLED, field values are prefix matchable. If prefix_matchable_option is unset, the server behavior defaults to PREFIX_MATCHABLE_OPTION_DISABLED for fields that support setting prefix matchable options. For those fields that do not support setting prefix matchable options, the server will skip prefix matchable option setting, and setting prefix_matchable_option for those fields will throw `INVALID_ARGUMENT` error. Values: `PREFIX_MATCHABLE_OPTION_UNSPECIFIED`, `PREFIX_MATCHABLE_OPTION_ENABLED`, `PREFIX_MATCHABLE_OPTION_DISABLED`. |
| `recsFilterableOption` | string enum | If recs_filterable_option is FILTERABLE_ENABLED, field values are filterable by filter expression in RecommendationService.Recommend. If FILTERABLE_ENABLED but the field type is numerical, field values are not filterable by text queries in RecommendationService.Recommend. Only textual fields are supported. If recs_filterable_option is unset, the default setting is FILTERABLE_DISABLED for fields that support setting filterable options. When a field set to \[FILTERABLE_DISABLED\] is filtered, a warning is generated and an empty result is returned. Values: `FILTERABLE_OPTION_UNSPECIFIED`, `FILTERABLE_ENABLED`, `FILTERABLE_DISABLED`. |
| `retrievableOption` | string enum | If retrievable_option is RETRIEVABLE_ENABLED, field values are included in the search results. If retrievable_option is unset, the server behavior defaults to RETRIEVABLE_DISABLED for fields that support setting retrievable options. For those fields that do not support setting retrievable options, such as `object` and `boolean`, the server will skip retrievable option setting, and setting retrievable_option for those fields will throw `INVALID_ARGUMENT` error. Values: `RETRIEVABLE_OPTION_UNSPECIFIED`, `RETRIEVABLE_ENABLED`, `RETRIEVABLE_DISABLED`. |
| `schemaOrgPaths` | `array<string>` | Field paths for indexing custom attribute from schema.org data. More details of schema.org and its defined types can be found at schema.org (https://schema.org). It is only used on advanced site search schema. Currently only support full path from root. The full path to a field is constructed by concatenating field names, starting from `_root`, with a period `.` as the delimiter. Examples: \* Publish date of the root: \_root.datePublished \* Publish date of the reviews: \_root.review.datePublished |
| `searchableFieldImportance` | string enum | Optional. Specifies the importance of the field when `searchable_option` is `SEARCHABLE_ENABLED`. If `searchable_option` is `SEARCHABLE_DISABLED`, this field is ignored. If `searchable_option` is `SEARCHABLE_ENABLED` and this is `SEARCHABLE_FIELD_IMPORTANCE_UNSPECIFIED`, it behaves as `DEFAULT_IMPORTANCE`. For more information, see Weight searchable fields (https://cloud.google.com/generative-ai-app-builder/docs/configure-field-settings#weight-search). Values: `SEARCHABLE_FIELD_IMPORTANCE_UNSPECIFIED`, `VERY_LOW_IMPORTANCE`, `LOW_IMPORTANCE`, `DEFAULT_IMPORTANCE`, `HIGH_IMPORTANCE`, `VERY_HIGH_IMPORTANCE`. |
| `searchableOption` | string enum | If searchable_option is SEARCHABLE_ENABLED, field values are searchable by text queries in SearchService.Search. If SEARCHABLE_ENABLED but field type is numerical, field values will not be searchable by text queries in SearchService.Search, as there are no text values associated to numerical fields. If searchable_option is unset, the server behavior defaults to SEARCHABLE_DISABLED for fields that support setting searchable options. Only `string` fields that have no key property mapping support setting searchable_option. For those fields that do not support setting searchable options, the server will skip searchable option setting, and setting searchable_option for those fields will throw `INVALID_ARGUMENT` error. Values: `SEARCHABLE_OPTION_UNSPECIFIED`, `SEARCHABLE_ENABLED`, `SEARCHABLE_DISABLED`. |

### `GoogleCloudDiscoveryengineV1alphaFileCharacteristics` fields

| Field | Type | Description |
|---|---|---|
| `characteristics` | `map<string, string>` | Output only. Generic map of characteristics. |

### `GoogleCloudDiscoveryengineV1alphaFileMetadata` fields

| Field | Type | Description |
|---|---|---|
| `byteSize` | string (int64) | Output only. The size of the context file in bytes. |
| `downloadUri` | string | Output only. The AssistantService.DownloadSessionFile URL to download the file. This URL will need the same credentials as AssistantService.ListSessionFileMetadata method and will provide the resource. |
| `fileId` | string | Output only. The ID of the file. |
| `fileOriginType` | string enum | Optional. The origin of the file. Values: `FILE_ORIGIN_TYPE_UNSPECIFIED`, `USER_PROVIDED`, `AI_GENERATED`, `INTERNALLY_GENERATED`. |
| `lastAddTime` | string (google-datetime) | Output only. The time the file was added to the session. Note that if a file was added, then modified externally, then added again, the add time will be updated. |
| `metadata` | `map<string, string>` | Optional. Represents metadata related to the file that can suit particular use cases. The prefix "google." is reserved for the key for use by Google, but other prefixes can be freely used. |
| `mimeType` | string | The content type of the file, see https://www.iana.org/assignments/media-types/media-types.xhtml. |
| `name` | string | Output only. The name of the file uploaded. |
| `originalSourceType` | string enum | Optional. The type of the original source of the file. Values: `FILE_SOURCE_UNSPECIFIED`, `FILE_SOURCE_INLINE`, `FILE_SOURCE_LOCAL`, `FILE_SOURCE_CLOUD_STORAGE`, `FILE_SOURCE_CLOUD_DRIVE`, `FILE_SOURCE_URL`. |
| `originalUri` | string | Optional. The original location of the file. It may be a local file path, or any other URI that allows accessing the file in an external system. There are two scenarios in which this url may be empty: 1. If the file was sent as inline data (e.g. pasted from the clipboard). 2. If the original location is not available. Note that there's no guarantee that the URI will be pointing to a valid or actually existing file. For example, a file might have been uploaded to the session, and then deleted from the original source. |
| `uploadTime` | string (google-datetime) | Output only. The time the file was uploaded (If this is a file generated by an internal process and then made available to the session, this indicates the moment it happened). |
| `views` | `map<string, GoogleCloudDiscoveryengineV1alphaFileView>` | Output only. Alternate views of this file object. Each file view is attached to a specific role. Possible example keys: - "thumbnail" - "mobile_thumbnail" - "clip" - "summary" - "translation" |

### `GoogleCloudDiscoveryengineV1alphaFileView` fields

| Field | Type | Description |
|---|---|---|
| `byteSize` | string (int64) | Output only. The size of the view in bytes. |
| `createTime` | string (google-datetime) | Output only. The time the view was created. |
| `fileCharacteristics` | GoogleCloudDiscoveryengineV1alphaFileCharacteristics | Output only. Characteristics of other file types. |
| `imageCharacteristics` | GoogleCloudDiscoveryengineV1alphaImageCharacteristics | Output only. Characteristics of an image media view. |
| `mimeType` | string | Output only. MIME type (e.g., "image/jpeg", "image/png", "text/plain", "video/mp4") |
| `uri` | string | Output only. The URI to access this media view. |
| `videoCharacteristics` | GoogleCloudDiscoveryengineV1alphaVideoCharacteristics | Output only. Characteristics of a video media view. |
| `viewId` | string | Output only. Globally Unique id for this specific view. |

### `GoogleCloudDiscoveryengineV1alphaFirestoreSource` fields

| Field | Type | Description |
|---|---|---|
| `collectionId` | string | Required. The Firestore collection (or entity) to copy the data from with a length limit of 1,500 characters. |
| `databaseId` | string | Required. The Firestore database to copy the data from with a length limit of 256 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the Firestore export to a specific Cloud Storage directory. Ensure that the Firestore service account has the necessary Cloud Storage Admin permissions to access the specified Cloud Storage directory. |
| `projectId` | string | The project ID that the Firestore source is in (corrected from the `FirestoreSource` schema of the Discovery document, which says Cloud SQL; see Notes) with a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |

### `GoogleCloudDiscoveryengineV1alphaGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | The schema to use when parsing the data from the source. Supported values for document imports: \* `document` (default): One JSON Document per line. Each document must have a valid Document.id. \* `content`: Unstructured data (e.g. PDF, HTML). Each file matched by `input_uris` becomes a document, with the ID set to the first 128 bits of SHA256(URI) encoded as a hex string. \* `custom`: One custom data JSON per row in arbitrary format that conforms to the defined Schema of the data store. This can only be used by the GENERIC Data Store vertical. \* `csv`: A CSV file with header conforming to the defined Schema of the data store. Each entry after the header is imported as a Document. This can only be used by the GENERIC Data Store vertical. Supported values for user event imports: \* `user_event` (default): One JSON UserEvent per line. |
| `inputUris` | `array<string>` | Required. Cloud Storage URIs to input files. Each URI can be up to 2000 characters long. URIs can match the full object path (for example, `gs://bucket/directory/object.json`) or a pattern matching one or more files, such as `gs://bucket/directory/*.json`. A request can contain at most 100 files (or 100,000 files if `data_schema` is `content`). Each file can be up to 2 GB (or 100 MB if `data_schema` is `content`). |

### `GoogleCloudDiscoveryengineV1alphaGetConnectorSecretResponse` fields

| Field | Type | Description |
|---|---|---|
| `app` | string | The app name of the associated Connector. |
| `authorizationUri` | string | The authorization uri for the data connector. |
| `clientId` | string | The client id of the associated Connector. |
| `instance` | string | The instance name of the associated Connector. |
| `redirectUri` | string | The redirect url of the associated Connector. |
| `tenantId` | string | The tenant id of the associated Connector. |

### `GoogleCloudDiscoveryengineV1alphaGetSessionRequest` fields

| Field | Type | Description |
|---|---|---|
| `includeAnswerDetails` | boolean | Optional. If set to true, the full session including all answer details will be returned. |
| `name` | string | Required. The resource name of the Session to get. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/sessions/{session_id}` |

### `GoogleCloudDiscoveryengineV1alphaGetUriPatternDocumentDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `documentDataMap` | `map<string, map<string, any>>` | Document data keyed by URI pattern. For example: document_data_map = { "www.url1.com/\*": { "Categories": \["category1", "category2"\] }, "www.url2.com/\*": { "Categories": \["category3"\] } } |

### `GoogleCloudDiscoveryengineV1alphaGroundingFact` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, string>` | Attributes associated with the fact. Common attributes include `source` (indicating where the fact was sourced from), `author` (indicating the author of the fact), and so on. |
| `factText` | string | Text content of the fact. Can be at most 10K characters long. |

### `GoogleCloudDiscoveryengineV1alphaGuidedSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableRefinementAttributes` | boolean | Whether or not to enable and include refinement attributes in gudied search result. |
| `enableRelatedQuestions` | boolean | Whether or not to enable and include related questions in search response. |
| `maxRelatedQuestions` | integer (int32) | Max number of related questions to be returned. The valid range is \[1, 5\]. If enable_related_questions is true, the default value is 3. |

### `GoogleCloudDiscoveryengineV1alphaHealthcareFhirConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableConfigurableSchema` | boolean | Whether to enable configurable schema for `HEALTHCARE_FHIR` vertical. If set to `true`, the predefined healthcare fhir schema can be extended for more customized searching and filtering. |
| `enableStaticIndexingForBatchIngestion` | boolean | Whether to enable static indexing for `HEALTHCARE_FHIR` batch ingestion. If set to `true`, the batch ingestion will be processed in a static indexing mode which is slower but more capable of handling larger volume. |
| `initialFilterGroups` | `array<string>` | Optional. Names of the Group resources to use as a basis for the initial patient filter, in format `projects/{project_id}/locations/{location_id}/datasets/{dataset_id}/fhirStores/{fhir_store_id}/fhir/Group/{group_id}`. The filter group must be a FHIR resource name of type Group, and the filter will be constructed from the direct members of the group which are Patient resources. |

### `GoogleCloudDiscoveryengineV1alphaIdentityMappingEntry` fields

| Field | Type | Description |
|---|---|---|
| `externalIdentity` | string | Required. Identity outside the customer identity provider. The length limit of external identity will be of 100 characters. |
| `externalIdentityName` | string | Optional. The name of the external identity. |
| `groupId` | string | Group identifier. For Google Workspace user account, group_id should be the google workspace group email. For non-google identity provider, group_id is the mapped group identifier configured during the workforcepool config. |
| `userId` | string | User identifier. For Google Workspace user account, user_id should be the google workspace user email. For non-google identity provider, user_id is the mapped user identifier configured during the workforcepool config. |

### `GoogleCloudDiscoveryengineV1alphaIdentityMappingEntryOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `failureCount` | string (int64) | The number of IdentityMappingEntries that failed to be processed. |
| `successCount` | string (int64) | The number of IdentityMappingEntries that were successfully processed. |
| `totalCount` | string (int64) | The total number of IdentityMappingEntries that were processed. |

### `GoogleCloudDiscoveryengineV1alphaIdentityMappingStore` fields

| Field | Type | Description |
|---|---|---|
| `cmekConfig` | GoogleCloudDiscoveryengineV1alphaCmekConfig | Output only. CMEK-related information for the Identity Mapping Store. |
| `idpConfig` | GoogleCloudDiscoveryengineV1alphaIdpConfig | Output only. The identity provider configuration this is bound to translate the identity mapping entries within. |
| `kmsKeyName` | string | Input only. The KMS key to be used to protect this Identity Mapping Store at creation time. Must be set for requests that need to comply with CMEK Org Policy protections. If this field is set and processed successfully, the Identity Mapping Store will be protected by the KMS key, as indicated in the cmek_config field. |
| `name` | string | Immutable. The full resource name of the identity mapping store. Format: `projects/{project}/locations/{location}/identityMappingStores/{identity_mapping_store}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1alphaIdentityScheduleConfig` fields

| Field | Type | Description |
|---|---|---|
| `nextSyncTime` | GoogleTypeDateTime | Optional. The UTC time when the next data sync is expected to start for the Data Connector. Customers are only able to specify the hour and minute to schedule the data sync. This is utilized when the data connector has a refresh interval greater than 1 day. |
| `refreshInterval` | string (google-duration) | Optional. The refresh interval to sync the Access Control List information for the documents ingested by this connector. If not set, the access control list will be refreshed at the default interval of 30 minutes. The identity refresh interval can be at least 30 minutes and at most 7 days. |

### `GoogleCloudDiscoveryengineV1alphaIdpConfig` fields

| Field | Type | Description |
|---|---|---|
| `externalIdpConfig` | GoogleCloudDiscoveryengineV1alphaIdpConfigExternalIdpConfig | External Identity provider config. |
| `idpType` | string enum | Identity provider type configured. Values: `IDP_TYPE_UNSPECIFIED`, `GSUITE`, `THIRD_PARTY`. |

### `GoogleCloudDiscoveryengineV1alphaIdpConfigExternalIdpConfig` fields

| Field | Type | Description |
|---|---|---|
| `workforcePoolName` | string | Workforce pool name. Example: "locations/global/workforcePools/pool_id" |

### `GoogleCloudDiscoveryengineV1alphaImageCharacteristics` fields

| Field | Type | Description |
|---|---|---|
| `bitDepth` | integer (int32) | Output only. Bit depth of the image (e.g., 8-bit, 16-bit). |
| `colorSpace` | string enum | Output only. Color space of the image (e.g., "RGB", "CMYK", "Grayscale"). Values: `COLOR_SPACE_UNSPECIFIED`, `RGB`, `CMYK`, `GRAYSCALE`, `YUV`, `OTHER_COLOR_SPACE`. |
| `height` | integer (int32) | Output only. Image height in pixels. |
| `width` | integer (int32) | Output only. Image width in pixels. |

### `GoogleCloudDiscoveryengineV1alphaImportAgentFileRequest` fields

| Field | Type | Description |
|---|---|---|
| `fileName` | string | Required. The name of the file. |
| `mimeType` | string | Optional. The content type of the file, see https://www.iana.org/assignments/media-types/media-types.xhtml. This field is required when the data source does not provide the content type. |

### `GoogleCloudDiscoveryengineV1alphaImportAgentFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `agentFile` | GoogleCloudDiscoveryengineV1alphaAgentFile | The imported AgentFile. |

### `GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of CompletionSuggestions that failed to be imported. |
| `successCount` | string (int64) | Count of CompletionSuggestions successfully imported. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudDiscoveryengineV1alphaBigQuerySource | BigQuery input source. |
| `errorConfig` | GoogleCloudDiscoveryengineV1alphaImportErrorConfig | The desired location of errors incurred during the Import. |
| `gcsSource` | GoogleCloudDiscoveryengineV1alphaGcsSource | Cloud Storage location for the input content. |
| `inlineSource` | GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsRequestInlineSource | The Inline source for suggestion entries. |

### `GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `suggestions` | `array<GoogleCloudDiscoveryengineV1alphaCompletionSuggestion>` | Required. A list of all completion suggestions to import (corrected from the Discovery document, which says denylist entries; see Notes). Max of 1000 items. |

### `GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1alphaImportErrorConfig | The desired location of errors incurred during the Import. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudDiscoveryengineV1alphaImportDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `successCount` | string (int64) | Count of entries that were processed successfully. |
| `totalCount` | string (int64) | Total count of entries that were processed. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Replaced links: the Discovery descriptions of these fields link Cloud Retail API guides (https://cloud.google.com/retail/docs/boosting#boost and https://cloud.google.com/retail/docs/filter-and-order), which describe the Retail API (Vertex AI Search for commerce); this page points to the Agent Search guides of this skill instead. Check the boost, order and filter syntax there before you build a request.
- Corrected from the Discovery document: the `suggestions` field of `ImportCompletionSuggestionsRequest.InlineSource` reads "A list of all denylist entries to import.", the text of `ImportSuggestionDenyListEntriesRequest.InlineSource.entries`; its items are `CompletionSuggestion`, so this page writes completion suggestions (deny list entries are imported with `ImportSuggestionDenyListEntriesRequest`).
- Corrected from the Discovery document: the `projectId` field of the `FirestoreSource` schemas (v1, v1alpha and v1beta) reads "The project ID that the Cloud SQL source is in", the text of `CloudSqlSource.projectId`; this page writes "the Firestore source", the source that `FirestoreSource` describes.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Corrected from the Discovery document: the `name` field of the `Conversation` schemas (v1, v1beta and v1alpha) gives the first format as `projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*`; the route `discoveryengine.projects.locations.collections.dataStores.conversations.patch` takes `.../collections/{collection}/dataStores/*/conversations/*` (its path pattern is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/conversations/[^/]+$`), so the table writes the plural `dataStores`; the same schema writes `locations/global` in both collection formats, while that pattern and the `flatPath` of `discoveryengine.projects.locations.collections.engines.conversations.patch` (`projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/conversations/{conversationsId}`) take any location, which shows the URL syntax only, not which locations the service accepts, so the table keeps `global` and states the difference; conversations are also named without `collections/` (`projects/{project}/locations/{location}/dataStores/*/conversations/*`, the `flatPath` of `discoveryengine.projects.locations.dataStores.conversations.patch`).
- Corrected from the Discovery document: the `advancedSiteSearchDataSources` descriptions of `FieldConfig` leave the example values empty (the angle-bracketed text was dropped); google/cloud/discoveryengine/v1alpha/schema.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1alpha/schema.proto) reads `<author, a>` in meta tag, `<author, b>` in page map, `<author, a>` indexed with `METATAGS`, and `<author, [a, b]>` merged when the field is not set.
- Source inconsistency: the `refreshInterval` description of `DataConnector` says "If duration is set to 0, the data will be synced in real time.", then "The streaming feature is not supported yet." and "The minimum is 30 minutes and maximum is 7 days."; whether a value of `0` is accepted is not stated consistently, so use a value from 30 minutes to 7 days.
- Source inconsistency: the `mimeType` description of `DocumentContent` says "only native PDFs are supported for now", while the parse and chunk guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/parse-chunk-documents, see `parse-chunk-documents.md`) says "For scanned PDFs and PDFs where the text is part of an image, ... the OCR parser for PDFs can be good choice" and "If you have complex non-searchable PDFs, such as scanned PDFs with complicated hierarchy or tables, ... Google recommends layout parser instead of the OCR parser"; the same guide says "The layout parser is available only when using document chunking for RAG." and, for an existing data store, "The **Document chunking** settings can't be changed. If the data store doesn't have document chunking enabled, then you can't choose the layout parser."; for a scanned PDF, set one of those parsers in the data store's document processing config and check the result.
- Corrected from the Discovery document: the `Engine.name` descriptions give the ID pattern as `/a-z0-9*/`, with the brackets dropped; google/cloud/discoveryengine/v1/engine.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/engine.proto) reads `/[a-z0-9][a-z0-9-_]*/`: a lowercase letter or digit, then lowercase letters, digits, `-` or `_`, 1 to 63 characters in all.
- Corrected from the Discovery document: the `instanceName` description of `ThirdPartyOauthConfig` gives the examples `-my` and `https://-my.sharepoint.com`, with the tenant name dropped (`-my` is not a valid host label); google/cloud/discoveryengine/v1beta/data_store.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/data_store.proto) gives the same examples with a sample tenant name in front of `-my`; this page writes the tenant as the placeholder `YOUR_TENANT`, to be replaced with your SharePoint tenant name.
- Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:'ANY("king kong")'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\"persona_A\")"` on that page).
- Corrected from the Discovery document: the `dialogflowAgentToLink` (`ChatEngineConfig`) and `dialogflowAgent` (`ChatEngineMetadata`) descriptions give the format `projects//locations//agents/`, with the placeholders dropped; in google/cloud/discoveryengine/v1/engine.proto (and the v1beta and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/engine.proto) both comments read "Format: `projects/<Project ID>/locations/<Location ID>/agents/<Agent ID>`.", which this page shows.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaCustomTuningModel.createTime` (v1alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaDataConnector.identityRefreshInterval` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfigParsingConfigOcrParsingConfig.enhancedDocumentElements` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "To use the additional enhanced document elements processing, please switch to `layout_parsing_config`." REST JSON field name of the replacement: `layoutParsingConfig` (`layout_parsing_config` in the description), a field of the enclosing `ParsingConfig` beside `ocrParsingConfig`, not a field of this message.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

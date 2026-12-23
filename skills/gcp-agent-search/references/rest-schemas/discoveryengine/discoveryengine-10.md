---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 10/12)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1betaCondition`

- Defines circumstances to be checked before allowing a behavior
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaConditionQueryTerm`

- Matcher for search request query
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaConditionTimeRange`

- Used for time-dependent conditions.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaControl`

- Defines a conditioned behavior to employ during serving. Must be attached to a ServingConfig to be considered at serving time. Permitted actions dependent on `SolutionType`.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaControlBoostAction`

- Adjusts order of products in returned list.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaControlBoostActionInterpolationBoostSpec`

- Specification for custom ranking based on customer specified attribute value. It provides more controls for customized ranking than the simple (condition, boost) combination above.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaControlBoostActionInterpolationBoostSpecControlPoint`

- The control points used to define the curve. The curve defined through these control points can only be monotonically increasing or decreasing(constant values are acceptable).
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaControlFilterAction`

- Specified which products may be included in results. Uses same filter as boost.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaControlOnewaySynonymsAction`

- Creates a one-way mapping of terms in search query to synonyms. The specified synonyms will act as synonyms for each of the specified search terms. The search terms will not act as synonyms for each other. Example: Query with "shoes" will also be considered as query with "running shoes", but query with "running shoes" will not be considered as query with "shoes".
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaControlPromoteAction`

- Promote certain links based on some trigger queries. Example: Promote shoe store link when searching for `shoe` keyword. The link can be outside of associated data store.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaControlRedirectAction`

- Redirects a shopper to the provided URI.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaControlSynonymsAction`

- Creates a set of terms that will act as synonyms of one another. Example: "happy" will also be considered as "glad", "glad" will also be considered as "happy".
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaConversation`

- External conversation proto definition.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaConversationContext`

- Defines context of the conversation
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaConversationMessage`

- Defines a conversation message.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaConverseConversationRequest`

- Request message for ConversationalSearchService.ConverseConversation method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaConverseConversationResponse`

- Response message for ConversationalSearchService.ConverseConversation method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCrawlRateTimeSeries`

- The historical crawl rate timeseries data, used for monitoring.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaCreateDataStoreMetadata`

- Metadata related to the progress of the DataStoreService.CreateDataStore operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaCreateEngineMetadata`

- Metadata related to the progress of the EngineService.CreateEngine operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaCreateEvaluationMetadata`

- Metadata for EvaluationService.CreateEvaluation method.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaCreateSchemaMetadata`

- Metadata for Create Schema LRO.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaCreateSitemapMetadata`

- Metadata related to the progress of the SiteSearchEngineService.CreateSitemap operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaCreateTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.CreateTargetSite operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaCreateTargetSiteRequest`

- Request message for SiteSearchEngineService.CreateTargetSite method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCustomAttribute`

- A custom attribute that is not explicitly modeled in a resource, e.g. UserEvent.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCustomTuningModel`

- Metadata that describes a custom tuned model.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaDataProtectionPolicy`

- Contains the data protection policy config for a DataStore or a connector.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDataProtectionPolicySensitiveDataProtectionPolicy`

- Specifies a Sensitive Data Protection (https://cloud.google.com/sensitive-data-protection/docs/sensitive-data-protection-overview) policy.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDataStore`

- DataStore captures global settings and configs at the DataStore level.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDataStoreBillingEstimation`

- Estimation of data size per data store.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfig`

- Stores information for federated search.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigAlloyDbConfig`

- Stores information for connecting to AlloyDB.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbAiNaturalLanguageConfig`

- Configuration for AlloyDB AI Natural Language.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbConnectionConfig`

- Configuration for connecting to AlloyDB.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigNotebooklmConfig`

- Config for connecting to NotebookLM Enterprise.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigThirdPartyOauthConfig`

- Stores information for third party applicationOAuth.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDataStoreServingConfigDataStore`

- Stores information regarding the serving configurations at DataStore level.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDedicatedCrawlRateTimeSeries`

- The historical dedicated crawl rate timeseries data, used for monitoring. Dedicated crawl is used by Vertex AI to crawl the user's website when dedicate crawl is set.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDeleteDataStoreMetadata`

- Metadata related to the progress of the DataStoreService.DeleteDataStore operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDeleteEngineMetadata`

- Metadata related to the progress of the EngineService.DeleteEngine operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDeleteIdentityMappingStoreMetadata`

- Metadata related to the progress of the IdentityMappingStoreService.DeleteIdentityMappingStore operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDeleteSchemaMetadata`

- Metadata for DeleteSchema LRO.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDeleteSitemapMetadata`

- Metadata related to the progress of the SiteSearchEngineService.DeleteSitemap operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDeleteTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.DeleteTargetSite operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDisableAdvancedSiteSearchMetadata`

- Metadata related to the progress of the SiteSearchEngineService.DisableAdvancedSiteSearch operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDisableAdvancedSiteSearchRequest`

- Request message for SiteSearchEngineService.DisableAdvancedSiteSearch method.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaDisableAdvancedSiteSearchResponse`

- Response message for SiteSearchEngineService.DisableAdvancedSiteSearch method.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaDistributeLicenseConfigRequest`

- Request message for LicenseConfigService.DistributeLicenseConfig method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaDistributeLicenseConfigResponse`

- Response message for LicenseConfigService.DistributeLicenseConfig method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaDocument`

- Document captures all raw metadata information of items to be recommended or searched.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaDocumentAclInfo`

- ACL Information of the Document.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaDocumentAclInfoAccessRestriction`

- AclRestriction to model complex inheritance restrictions. Example: Modeling a "Both Permit" inheritance, where to access a child document, user needs to have access to parent document. Document Hierarchy - Space_S --> Page_P. Readers: Space_S: group_1, user_1 Page_P: group_2, group_3, user_2 Space_S ACL Restriction - { "acl_info": { "readers": \[ { "principals": \[ { "group_id": "group_1" }, { "user_id": "user_1" } \] } \] } } Page_P ACL Restriction. { "acl_info": { "readers": \[ { "principals": \[ { "group_id": "group_2" }, { "group_id": "group_3" }, { "user_id": "user_2" } \], }, { "principals": \[ { "group_id": "group_1" }, { "user_id": "user_1" } \], } \] } }
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaDocumentContent`

- Unstructured data linked to this document.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaDocumentIndexStatus`

- Index status of the document.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaDocumentInfo`

- Detailed document information associated with a user event.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfig`

- A singleton resource of DataStore. If it's empty when DataStore is created and DataStore is set to DataStore.ContentConfig.CONTENT_REQUIRED, the default parser will default to digital parser.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigChunkingConfig`

- Configuration for chunking config.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigChunkingConfigLayoutBasedChunkingConfig`

- Configuration for the layout based chunking.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfig`

- Related configurations applied to a specific type of document parser.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfigDigitalParsingConfig`

- The digital parsing configurations for documents.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfigLayoutParsingConfig`

- The layout parsing configurations for documents.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfigOcrParsingConfig`

- The OCR parsing configurations for documents.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaDoubleList`

- Double list.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaEmbeddingConfig`

- Defines embedding config, used for bring your own embeddings feature.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaEnableAdvancedSiteSearchMetadata`

- Metadata related to the progress of the SiteSearchEngineService.EnableAdvancedSiteSearch operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEnableAdvancedSiteSearchRequest`

- Request message for SiteSearchEngineService.EnableAdvancedSiteSearch method.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaEnableAdvancedSiteSearchResponse`

- Response message for SiteSearchEngineService.EnableAdvancedSiteSearch method.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaEngine`

- Metadata that describes the training and serving parameters of an Engine.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineChatEngineConfig`

- Configurations for a Chat Engine.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineChatEngineConfigAgentCreationConfig`

- Configurations for generating a Dialogflow agent. Note that these configurations are one-time consumed by and passed to Dialogflow service. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineChatEngineMetadata`

- Additional information of a Chat Engine. Fields in this message are output only.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineCommonConfig`

- Common configurations for an Engine.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineFeaturePolicy`

- Restricts which users may use a feature that is turned on in `features`.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineFeaturePolicyMember`

- A user or group the policy refers to.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineKnowledgeGraphConfig`

- Configuration message for the Knowledge Graph.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineKnowledgeGraphConfigFeatureConfig`

- Feature config for the Knowledge Graph.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfig`

- Additional config specs for a Media Recommendation engine.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigEngineFeaturesConfig`

- More feature configs of the selected engine type.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigMostPopularFeatureConfig`

- Feature configurations that are required for creating a Most Popular engine.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigOptimizationObjectiveConfig`

- Custom threshold for `cvr` optimization_objective.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigRecommendedForYouFeatureConfig`

- Additional feature configurations for creating a `recommended-for-you` engine.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEngineSearchEngineConfig`

- Configurations for a Search Engine.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEvaluation`

- An evaluation is a single execution (or run) of an evaluation process. It encapsulates the state of the evaluation and the resulting data.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEvaluationEvaluationSpec`

- Describes the specification of the evaluation.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaEvaluationEvaluationSpecQuerySetSpec`

- Describes the specification of the query set.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaFactChunk`

- Fact Chunk.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaFeedback`

- Information about the user feedback. This information will be used for logging and metrics purpose.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaFeedbackConversationInfo`

- The conversation information such as the question index and session name.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaFeedbackModelArmorDisputeInfo`

- Information submitted when a user disputes a Model Armor `BLOCK` or `FLAG` verdict.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaFetchDomainVerificationStatusResponse`

- Response message for SiteSearchEngineService.FetchDomainVerificationStatus method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaFetchSitemapsResponse`

- Response message for SiteSearchEngineService.FetchSitemaps method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaFetchSitemapsResponseSitemapMetadata`

- Contains a Sitemap and its metadata.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaFhirStoreSource`

- Cloud FhirStore source import data from.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaFirestoreSource`

- Firestore source import data from.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaGcsSource`

- Cloud Storage location for input content.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaGroundingFact`

- Grounding Fact.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaHealthcareFhirConfig`

- Config to data store for `HEALTHCARE_FHIR` vertical.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaIdentityMappingEntry`

- Identity Mapping Entry that maps an external identity to an internal identity.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaIdentityMappingEntryOperationMetadata`

- IdentityMappingEntry LongRunningOperation metadata for IdentityMappingStoreService.ImportIdentityMappings and IdentityMappingStoreService.PurgeIdentityMappings
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaIdentityMappingStore`

- Identity Mapping Store which contains Identity Mapping Entries.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaIdpConfig`

- Identity Provider Config.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaIdpConfigExternalIdpConfig`

- Third party IDP Config.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsMetadata`

- Metadata related to the progress of the ImportCompletionSuggestions operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsRequest`

- Request message for CompletionService.ImportCompletionSuggestions method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsRequestInlineSource`

- The inline source for CompletionSuggestions.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsResponse`

- Response of the CompletionService.ImportCompletionSuggestions method. If the long running operation is done, this message is returned by the google.longrunning.Operations.response field if the operation is successful.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportDocumentsMetadata`

- Metadata related to the progress of the ImportDocuments operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportDocumentsRequest`

- Request message for Import methods.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportDocumentsRequestInlineSource`

- The inline source for the input config for ImportDocuments method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportDocumentsResponse`

- Response of the ImportDocumentsRequest. If the long running operation is done, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportErrorConfig`

- Configuration of destination for Import related errors.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportIdentityMappingsRequest`

- Request message for IdentityMappingStoreService.ImportIdentityMappings
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportIdentityMappingsRequestInlineSource`

- The inline source to import identity mapping entries from.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportIdentityMappingsResponse`

- Response message for IdentityMappingStoreService.ImportIdentityMappings
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportSampleQueriesMetadata`

- Metadata related to the progress of the ImportSampleQueries operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportSampleQueriesRequest`

- Request message for SampleQueryService.ImportSampleQueries method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportSampleQueriesRequestInlineSource`

- The inline source for SampleQuerys.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportSampleQueriesResponse`

- Response of the SampleQueryService.ImportSampleQueries method. If the long running operation is done, this message is returned by the google.longrunning.Operations.response field if the operation is successful.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportSuggestionDenyListEntriesMetadata`

- Metadata related to the progress of the ImportSuggestionDenyListEntries operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportSuggestionDenyListEntriesRequest`

- Request message for CompletionService.ImportSuggestionDenyListEntries method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportSuggestionDenyListEntriesRequestInlineSource`

- The inline source for SuggestionDenyListEntry.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportSuggestionDenyListEntriesResponse`

- Response message for CompletionService.ImportSuggestionDenyListEntries method.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportUserEventsMetadata`

- Metadata related to the progress of the Import operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaImportUserEventsRequest`

- Request message for the ImportUserEvents request.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportUserEventsRequestInlineSource`

- The inline source for the input config for ImportUserEvents method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaImportUserEventsResponse`

- Response of the ImportUserEventsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaInterval`

- A floating point interval.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaLanguageInfo`

- Language info for DataStore.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaLicenseConfig`

- Information about users' licenses.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaLicenseConfigUsageStats`

- Stats about users' licenses.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListAssistantsResponse`

- Response message for the AssistantService.ListAssistants method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListCmekConfigsResponse`

- Response message for CmekConfigService.ListCmekConfigs method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListControlsResponse`

- Response for ListControls method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListConversationsResponse`

- Response for ListConversations method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListCustomModelsResponse`

- Response message for SearchTuningService.ListCustomModels method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListDataStoresResponse`

- Response message for DataStoreService.ListDataStores method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListDocumentsResponse`

- Response message for DocumentService.ListDocuments method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListEnginesResponse`

- Response message for EngineService.ListEngines method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListEvaluationResultsResponse`

- Response message for EvaluationService.ListEvaluationResults method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListEvaluationResultsResponseEvaluationResult`

- Represents the results of an evaluation for a single SampleQuery.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListEvaluationsResponse`

- Response message for EvaluationService.ListEvaluations method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListIdentityMappingStoresResponse`

- Response message for IdentityMappingStoreService.ListIdentityMappingStores
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListIdentityMappingsResponse`

- Response message for IdentityMappingStoreService.ListIdentityMappings
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListLicenseConfigsResponse`

- Response message for LicenseConfigService.ListLicenseConfigs method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListLicenseConfigsUsageStatsResponse`

- Response message for UserLicenseService.ListLicenseConfigsUsageStats method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListSampleQueriesResponse`

- Response message for SampleQueryService.ListSampleQueries method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListSampleQuerySetsResponse`

- Response message for SampleQuerySetService.ListSampleQuerySets method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListSchemasResponse`

- Response message for SchemaService.ListSchemas method.
- Version: v1beta

### Shape of `GoogleCloudDiscoveryengineV1betaCondition`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "activeTimeRange": "array<GoogleCloudDiscoveryengineV1betaConditionTimeRange>",
  "queryRegex": "string",
  "queryTerms": "array<GoogleCloudDiscoveryengineV1betaConditionQueryTerm>"
}
```

### Example `GoogleCloudDiscoveryengineV1betaCondition` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "activeTimeRange": [],
  "queryRegex": "",
  "queryTerms": []
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1betaCondition` fields

| Field | Type | Description |
|---|---|---|
| `activeTimeRange` | `array<GoogleCloudDiscoveryengineV1betaConditionTimeRange>` | Range of time(s) specifying when condition is active. Maximum of 10 time ranges. |
| `queryRegex` | string | Optional. Query regex to match the whole search query. Cannot be set when Condition.query_terms is set. Only supported for Basic Site Search promotion serving controls. |
| `queryTerms` | `array<GoogleCloudDiscoveryengineV1betaConditionQueryTerm>` | Search only A list of terms to match the query on. Cannot be set when Condition.query_regex is set. Maximum of 10 query terms. |

### `GoogleCloudDiscoveryengineV1betaConditionQueryTerm` fields

| Field | Type | Description |
|---|---|---|
| `fullMatch` | boolean | Whether the search query needs to exactly match the query term. |
| `value` | string | The specific query value to match against Must be lowercase, must be UTF-8. Can have at most 3 space separated terms if full_match is true. Cannot be an empty string. Maximum length of 5000 characters. |

### `GoogleCloudDiscoveryengineV1betaConditionTimeRange` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | End of time range. Range is inclusive. Must be in the future. |
| `startTime` | string (google-datetime) | Start of time range. Range is inclusive. |

### `GoogleCloudDiscoveryengineV1betaControl` fields

| Field | Type | Description |
|---|---|---|
| `associatedServingConfigIds` | `array<string>` | Output only. List of all ServingConfig IDs this control is attached to. May take up to 10 minutes to update after changes. |
| `boostAction` | GoogleCloudDiscoveryengineV1betaControlBoostAction | Defines a boost-type control |
| `conditions` | `array<GoogleCloudDiscoveryengineV1betaCondition>` | Determines when the associated action will trigger. Omit to always apply the action. Currently only a single condition may be specified. Otherwise an INVALID ARGUMENT error is thrown. |
| `displayName` | string | Required. Human readable name. The identifier used in UI views. Must be UTF-8 encoded string. Length limit is 128 characters. Otherwise an INVALID ARGUMENT error is thrown. |
| `filterAction` | GoogleCloudDiscoveryengineV1betaControlFilterAction | Defines a filter-type control Currently not supported by Recommendation |
| `name` | string | Immutable. Fully qualified name `projects/*/locations/global/dataStores/*/controls/*` (corrected from the `Control` schema of the Discovery document, which writes `dataStore`; the `controls` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; controls are also named under `projects/*/locations/*/collections/*/dataStores/*/controls/*` and `projects/*/locations/*/collections/*/engines/*/controls/*`; see Notes) |
| `onewaySynonymsAction` | GoogleCloudDiscoveryengineV1betaControlOnewaySynonymsAction | Treats specific term as a synonym with a group of terms. Group of terms will not be treated as synonyms with the specific term. |
| `promoteAction` | GoogleCloudDiscoveryengineV1betaControlPromoteAction | Promote certain links based on predefined trigger queries. |
| `redirectAction` | GoogleCloudDiscoveryengineV1betaControlRedirectAction | Defines a redirect-type control. |
| `solutionType` | string enum | Required. Immutable. What solution the control belongs to. Must be compatible with vertical of resource. Otherwise an INVALID ARGUMENT error is thrown. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `synonymsAction` | GoogleCloudDiscoveryengineV1betaControlSynonymsAction | Treats a group of terms as synonyms of one another. |
| `useCases` | `array<string enum>` | Specifies the use case for the control. Affects what condition fields can be set. Only applies to SOLUTION_TYPE_SEARCH. Currently only allow one use case per control. Must be set when solution_type is SolutionType.SOLUTION_TYPE_SEARCH. Values: `SEARCH_USE_CASE_UNSPECIFIED`, `SEARCH_USE_CASE_SEARCH`, `SEARCH_USE_CASE_BROWSE`. |

### `GoogleCloudDiscoveryengineV1betaControlBoostAction` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0 (No-op). Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `dataStore` | string | Required. Specifies which data store's documents can be boosted by this control. Full data store name e.g. projects/123/locations/global/collections/default_collection/dataStores/default_data_store |
| `filter` | string | Specifies which products to apply the boost to. An empty string boosts every document in the data store, as the serving controls guide says; whether a request that omits the key is accepted is unconfirmed, because the Discovery text marks the field Required. (rewritten; the Discovery text also calls this case No-op; see Notes). Syntax documentation: `references/search-query-results/filter-search-metadata.md` and `references/ranking-serving-controls/configure-serving-controls.md` (the Discovery text links a Cloud Retail API guide; see Notes) Maximum length is 5000 characters. Otherwise an INVALID ARGUMENT error is thrown. |
| `fixedBoost` | number (float) | Optional. Strength of the boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0 (No-op). |
| `interpolationBoostSpec` | GoogleCloudDiscoveryengineV1betaControlBoostActionInterpolationBoostSpec | Optional. Complex specification for custom ranking based on customer defined attribute value. |

### `GoogleCloudDiscoveryengineV1betaControlBoostActionInterpolationBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `attributeType` | string enum | Optional. The attribute type to be used to determine the boost amount. The attribute value can be derived from the field value of the specified field_name. In the case of numerical it is straightforward i.e. attribute_value = numerical_field_value. In the case of freshness however, attribute_value = (time.now() - datetime_field_value). Values: `ATTRIBUTE_TYPE_UNSPECIFIED`, `NUMERICAL`, `FRESHNESS`. |
| `controlPoints` | `array<GoogleCloudDiscoveryengineV1betaControlBoostActionInterpolationBoostSpecControlPoint>` | Optional. The control points used to define the curve. The monotonic function (defined through the interpolation_type above) passes through the control points listed here. |
| `fieldName` | string | Optional. The name of the field whose value will be used to determine the boost amount. |
| `interpolationType` | string enum | Optional. The interpolation type to be applied to connect the control points listed below. Values: `INTERPOLATION_TYPE_UNSPECIFIED`, `LINEAR`. |

### `GoogleCloudDiscoveryengineV1betaControlBoostActionInterpolationBoostSpecControlPoint` fields

| Field | Type | Description |
|---|---|---|
| `attributeValue` | string | Optional. Can be one of: 1. The numerical field value. 2. The duration spec for freshness: The value is a duration in the pattern `[nD][T[nH][nM][nS]]`, written without a leading `P`, for example `2DT12H` (rewritten from the Discovery text, which calls it an XSD `dayTimeDuration` value; see Notes). |
| `boostAmount` | number (float) | Optional. The value between -1 to 1 by which to boost the score if the attribute_value evaluates to the value specified above. |

### `GoogleCloudDiscoveryengineV1betaControlFilterAction` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Required. Specifies which data store's documents can be filtered by this control. Full data store name e.g. projects/123/locations/global/collections/default_collection/dataStores/default_data_store |
| `filter` | string | Required. A filter to apply on the matching condition results. Required Syntax documentation: `references/search-query-results/filter-search-metadata.md` and `references/ranking-serving-controls/configure-serving-controls.md` (the Discovery text links a Cloud Retail API guide; see Notes) Maximum length is 5000 characters. Otherwise an INVALID ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1betaControlOnewaySynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `synonyms` | `array<string>` | Required. Defines a set of synonyms. Cannot contain duplicates. Can specify up to 100 synonyms. |
| `terms` | `array<string>` | Required. Terms from the search query. Will treat synonyms as their synonyms. Not themselves synonyms of the synonyms. Can specify up to 100 terms. |

### `GoogleCloudDiscoveryengineV1betaControlPromoteAction` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Required. Data store with which this promotion is attached to. |
| `searchLinkPromotion` | GoogleCloudDiscoveryengineV1betaSearchLinkPromotion | Required. Promotion attached to this action. |

### `GoogleCloudDiscoveryengineV1betaControlRedirectAction` fields

| Field | Type | Description |
|---|---|---|
| `redirectUri` | string | Required. The URI to which the shopper will be redirected. Required. URI must have length equal or less than 2000 characters. Otherwise an INVALID ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1betaControlSynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `synonyms` | `array<string>` | Defines a set of synonyms. Can specify up to 100 synonyms. Must specify at least 2 synonyms. Otherwise an INVALID ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1betaConversation` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. The time the conversation finished. |
| `messages` | `array<GoogleCloudDiscoveryengineV1betaConversationMessage>` | Conversation messages. |
| `name` | string | Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*` (corrected from the `Conversation` schema of the Discovery document, where it reads `dataStore`; the `conversations` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; a conversation of a data store outside `collections/` is named `projects/{project}/locations/{location}/dataStores/*/conversations/*`; each format is the name for the `conversations` routes of the same shape; see Notes). |
| `startTime` | string (google-datetime) | Output only. The time the conversation started. |
| `state` | string enum | The state of the Conversation. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `COMPLETED`. |
| `userPseudoId` | string | A unique identifier for tracking users. |

### `GoogleCloudDiscoveryengineV1betaConversationContext` fields

| Field | Type | Description |
|---|---|---|
| `activeDocument` | string | The current active document the user opened. It contains the document resource reference. |
| `contextDocuments` | `array<string>` | The current list of documents the user is seeing. It contains the document resource references. |

### `GoogleCloudDiscoveryengineV1betaConversationMessage` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Message creation timestamp. |
| `reply` | GoogleCloudDiscoveryengineV1betaReply | Search reply. |
| `userInput` | GoogleCloudDiscoveryengineV1betaTextInput | User text input. |

### `GoogleCloudDiscoveryengineV1betaConverseConversationRequest` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpec | Boost specification to boost certain documents in search results which may affect the converse response. For more information on boosting, see `references/search-query-results/boost-search-results.md` (the Discovery text links a Cloud Retail API guide; see Notes) |
| `conversation` | GoogleCloudDiscoveryengineV1betaConversation | The conversation to be used by auto session only. The name field will be ignored as we automatically assign new name for the conversation in auto session. |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. This will be used to filter search results which may affect the summary response. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customer might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `query` | GoogleCloudDiscoveryengineV1betaTextInput | Required. Current user input. |
| `safeSearch` | boolean | Whether to turn on safe search. |
| `servingConfig` | string | The resource name of the Serving Config to use. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/servingConfigs/{serving_config_id}` If this is not set, the default serving config will be used. |
| `summarySpec` | GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpec | A specification for configuring the summary returned in the response. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |

### `GoogleCloudDiscoveryengineV1betaConverseConversationResponse` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | GoogleCloudDiscoveryengineV1betaConversation | Updated conversation including the answer. |
| `relatedQuestions` | `array<string>` | Suggested related questions. |
| `reply` | GoogleCloudDiscoveryengineV1betaReply | Answer to the current query. |
| `searchResults` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseSearchResult>` | Search Results. |

### `GoogleCloudDiscoveryengineV1betaCrawlRateTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `qpsTimeSeries` | GoogleMonitoringV3TimeSeries | The QPS of the crawl rate. |

### `GoogleCloudDiscoveryengineV1betaCreateDataStoreMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaCreateEngineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaCreateSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaCreateSitemapMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaCreateTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaCreateTargetSiteRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. Parent resource name of TargetSite, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine`. |
| `targetSite` | GoogleCloudDiscoveryengineV1betaTargetSite | Required. The TargetSite to create. |

### `GoogleCloudDiscoveryengineV1betaCustomAttribute` fields

| Field | Type | Description |
|---|---|---|
| `numbers` | `array<number (double)>` | The numerical values of this custom attribute. For example, `[2.3, 15.4]` when the key is "lengths_cm". Exactly one of CustomAttribute.text or CustomAttribute.numbers should be set. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `text` | `array<string>` | The textual values of this custom attribute. For example, `["yellow", "green"]` when the key is "color". Empty string is not allowed. Otherwise, an `INVALID_ARGUMENT` error is returned. Exactly one of CustomAttribute.text or CustomAttribute.numbers should be set. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `GoogleCloudDiscoveryengineV1betaCustomTuningModel` fields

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

### `GoogleCloudDiscoveryengineV1betaDataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `sensitiveDataProtectionPolicy` | GoogleCloudDiscoveryengineV1betaDataProtectionPolicySensitiveDataProtectionPolicy | Optional. Specifies the sensitive data protection policy for the connector source. |

### `GoogleCloudDiscoveryengineV1betaDataProtectionPolicySensitiveDataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `policy` | string | Optional. Specifies the resource name of the Sensitive Data Protection content policy. |

### `GoogleCloudDiscoveryengineV1betaDataStore` fields

| Field | Type | Description |
|---|---|---|
| `aclEnabled` | boolean | Immutable. Whether data in the DataStore has ACL information. If set to `true`, the source data must have ACL. ACL will be ingested when data is ingested by DocumentService.ImportDocuments methods. When ACL is enabled for the DataStore, Document can't be accessed by calling DocumentService.GetDocument or DocumentService.ListDocuments. Currently ACL is only supported in `GENERIC` industry vertical with non-`PUBLIC_WEBSITE` content config. |
| `advancedSiteSearchConfig` | GoogleCloudDiscoveryengineV1betaAdvancedSiteSearchConfig | Optional. Configuration for advanced site search. |
| `billingEstimation` | GoogleCloudDiscoveryengineV1betaDataStoreBillingEstimation | Output only. Data size estimation for billing. |
| `cmekConfig` | GoogleCloudDiscoveryengineV1betaCmekConfig | Output only. CMEK-related information for the DataStore. |
| `configurableBillingApproach` | string enum | Optional. Configuration for configurable billing approach. See Values: `CONFIGURABLE_BILLING_APPROACH_UNSPECIFIED`, `CONFIGURABLE_SUBSCRIPTION_INDEXING_CORE`, `CONFIGURABLE_CONSUMPTION_EMBEDDING`. |
| `configurableBillingApproachUpdateTime` | string (google-datetime) | Output only. The timestamp when configurable_billing_approach was last updated. |
| `contentConfig` | string enum | Immutable. The content config of the data store. If this field is unset, the server behavior defaults to ContentConfig.NO_CONTENT. Values: `CONTENT_CONFIG_UNSPECIFIED`, `NO_CONTENT`, `CONTENT_REQUIRED`, `PUBLIC_WEBSITE`, `GOOGLE_WORKSPACE`. |
| `createTime` | string (google-datetime) | Output only. Timestamp the DataStore was created at. |
| `dataProtectionPolicy` | GoogleCloudDiscoveryengineV1betaDataProtectionPolicy | Optional. Specifies the data protection policy for the data store. |
| `defaultSchemaId` | string | Output only. The id of the default Schema associated to this data store. |
| `displayName` | string | Required. The data store display name. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `documentProcessingConfig` | GoogleCloudDiscoveryengineV1betaDocumentProcessingConfig | Configuration for Document understanding and enrichment. |
| `federatedSearchConfig` | GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfig | Optional. If set, this DataStore is a federated search DataStore. |
| `healthcareFhirConfig` | GoogleCloudDiscoveryengineV1betaHealthcareFhirConfig | Optional. Configuration for `HEALTHCARE_FHIR` vertical. |
| `identityMappingStore` | string | Immutable. The fully qualified resource name of the associated IdentityMappingStore. This field can only be set for acl_enabled DataStores with `THIRD_PARTY` or `GSUITE` IdP. Format: `projects/{project}/locations/{location}/identityMappingStores/{identity_mapping_store}`. |
| `industryVertical` | string enum | Immutable. The industry vertical that the data store registers. Values: `INDUSTRY_VERTICAL_UNSPECIFIED`, `GENERIC`, `MEDIA`, `HEALTHCARE_FHIR`. |
| `isInfobotFaqDataStore` | boolean | Optional. If set, this DataStore is an Infobot FAQ DataStore. |
| `kmsKeyName` | string | Input only. The KMS key to be used to protect this DataStore at creation time. Must be set for requests that need to comply with CMEK Org Policy protections. If this field is set and processed successfully, the DataStore will be protected by the KMS key, as indicated in the cmek_config field. |
| `languageInfo` | GoogleCloudDiscoveryengineV1betaLanguageInfo | Language info for DataStore. |
| `name` | string | Immutable. Identifier. The full resource name of the data store. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `naturalLanguageQueryUnderstandingConfig` | GoogleCloudDiscoveryengineV1betaNaturalLanguageQueryUnderstandingConfig | Optional. Configuration for Natural Language Query Understanding. |
| `servingConfigDataStore` | GoogleCloudDiscoveryengineV1betaDataStoreServingConfigDataStore | Optional. Stores serving config at DataStore level. |
| `solutionTypes` | `array<string enum>` | The solutions that the data store enrolls. Available solutions for each industry_vertical: \* `MEDIA`: `SOLUTION_TYPE_RECOMMENDATION` and `SOLUTION_TYPE_SEARCH`. \* `SITE_SEARCH`: `SOLUTION_TYPE_SEARCH` is automatically enrolled. Other solutions cannot be enrolled. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `startingSchema` | GoogleCloudDiscoveryengineV1betaSchema | The start schema to use for this DataStore when provisioning it. If unset, a default vertical specialized schema will be used. This field is only used by CreateDataStore API, and will be ignored if used in other APIs. This field will be omitted from all API responses including CreateDataStore API. To retrieve a schema of a DataStore, use SchemaService.GetSchema API instead. The provided schema will be validated against certain rules on schema. Learn more from this doc (https://cloud.google.com/generative-ai-app-builder/docs/provide-schema). |
| `workspaceConfig` | GoogleCloudDiscoveryengineV1betaWorkspaceConfig | Config to store data store type configuration for workspace data. This must be set when DataStore.content_config is set as DataStore.ContentConfig.GOOGLE_WORKSPACE. |

### `GoogleCloudDiscoveryengineV1betaDataStoreBillingEstimation` fields

| Field | Type | Description |
|---|---|---|
| `structuredDataSize` | string (int64) | Data size for structured data in terms of bytes. |
| `structuredDataUpdateTime` | string (google-datetime) | Last updated timestamp for structured data. |
| `unstructuredDataSize` | string (int64) | Data size for unstructured data in terms of bytes. |
| `unstructuredDataUpdateTime` | string (google-datetime) | Last updated timestamp for unstructured data. |
| `websiteDataSize` | string (int64) | Data size for websites in terms of bytes. |
| `websiteDataUpdateTime` | string (google-datetime) | Last updated timestamp for websites. |

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `alloyDbConfig` | GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigAlloyDbConfig | AlloyDB config. If set, this DataStore is connected to AlloyDB. |
| `notebooklmConfig` | GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigNotebooklmConfig | NotebookLM config. If set, this DataStore is connected to NotebookLM Enterprise. |
| `thirdPartyOauthConfig` | GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigThirdPartyOauthConfig | Third Party OAuth config. If set, this DataStore is connected to a third party application. |

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigAlloyDbConfig` fields

| Field | Type | Description |
|---|---|---|
| `alloydbAiNlConfig` | GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbAiNaturalLanguageConfig | Optional. Configuration for Magic. |
| `alloydbConnectionConfig` | GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbConnectionConfig | Required. Configuration for connecting to AlloyDB. |
| `returnedFields` | `array<string>` | Optional. Fields to be returned in the search results. If empty, all fields will be returned. |

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbAiNaturalLanguageConfig` fields

| Field | Type | Description |
|---|---|---|
| `nlConfigId` | string | Optional. AlloyDb AI NL config id, i.e. the value that was used for calling `SELECT alloydb_ai_nl.g_create_configuration(...)`. Can be empty. |

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigAlloyDbConfigAlloyDbConnectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `authMode` | string enum | Optional. Auth mode. Values: `AUTH_MODE_UNSPECIFIED`, `AUTH_MODE_SERVICE_ACCOUNT`, `AUTH_MODE_END_USER_ACCOUNT`. |
| `database` | string | Required. The AlloyDB database to connect to. |
| `enablePsvs` | boolean | Optional. If true, enable PSVS for AlloyDB. |
| `instance` | string | Required. The AlloyDB instance to connect to. |
| `password` | string | Required. Database password. If auth_mode = END_USER_ACCOUNT, it can be unset. In that case, the password will be inferred on the AlloyDB side, based on the authenticated user. |
| `user` | string | Required. Database user. If auth_mode = END_USER_ACCOUNT, it can be unset. In that case, the user will be inferred on the AlloyDB side, based on the authenticated user. |

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigNotebooklmConfig` fields

| Field | Type | Description |
|---|---|---|
| `notebooks` | `array<string>` | Optional. Restricts this data store to the given notebooks. When empty, the data store covers every notebook the querying user can access, which is the existing behaviour. Each entry is a full notebook resource name, such as `projects/*/locations/*/notebooks/*`. Scoping is enforced on results as well as requested upstream, so a notebook outside this list cannot appear in a search response through this data store even if the backend returns one. |
| `searchConfig` | string | Required. Search config name. Format: projects/\*/locations/global/notebookLmSearchConfigs/\* |

### `GoogleCloudDiscoveryengineV1betaDataStoreFederatedSearchConfigThirdPartyOauthConfig` fields

| Field | Type | Description |
|---|---|---|
| `appName` | string | Optional. The type of the application. E.g., "jira", "box", etc. |
| `instanceName` | string | Optional. The instance name identifying the 3P app, e.g., "YOUR_TENANT-my". This is different from the instance_uri which is the full URL of the 3P app e.g., "https://YOUR_TENANT-my.sharepoint.com" (tenant placeholder added; see Notes). |

### `GoogleCloudDiscoveryengineV1betaDataStoreServingConfigDataStore` fields

| Field | Type | Description |
|---|---|---|
| `disabledForServing` | boolean | Optional. If set true, the DataStore will not be available for serving search requests. |

### `GoogleCloudDiscoveryengineV1betaDedicatedCrawlRateTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `autoRefreshCrawlErrorRate` | GoogleCloudDiscoveryengineV1betaCrawlRateTimeSeries | Vertex AI's error rate time series of auto-refresh dedicated crawl. |
| `autoRefreshCrawlRate` | GoogleCloudDiscoveryengineV1betaCrawlRateTimeSeries | Vertex AI's dedicated crawl rate time series of auto-refresh, which is the crawl rate of Google-CloudVertexBot when dedicate crawl is set, and the crawl rate is for best effort use cases like refreshing urls periodically. |
| `userTriggeredCrawlErrorRate` | GoogleCloudDiscoveryengineV1betaCrawlRateTimeSeries | Vertex AI's error rate time series of user triggered dedicated crawl. |
| `userTriggeredCrawlRate` | GoogleCloudDiscoveryengineV1betaCrawlRateTimeSeries | Vertex AI's dedicated crawl rate time series of user triggered crawl, which is the crawl rate of Google-CloudVertexBot when dedicate crawl is set, and user triggered crawl rate is for deterministic use cases like crawling urls or sitemaps specified by users. |

### `GoogleCloudDiscoveryengineV1betaDeleteDataStoreMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaDeleteEngineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaDeleteIdentityMappingStoreMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaDeleteSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaDeleteSitemapMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaDeleteTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaDisableAdvancedSiteSearchMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaDistributeLicenseConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfigId` | string | Optional. Distribute seats to this license config instead of creating a new one. If not specified, a new license config will be created from the billing account license config. |
| `licenseCount` | string (int64) | Required. The number of licenses to distribute. |
| `location` | string | Required. The target GCP project region to distribute the license config to. |
| `projectNumber` | string (int64) | Required. The target GCP project number to distribute the license config to. |

### `GoogleCloudDiscoveryengineV1betaDistributeLicenseConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfig` | GoogleCloudDiscoveryengineV1betaLicenseConfig | The updated or created LicenseConfig. |

### `GoogleCloudDiscoveryengineV1betaDocument` fields

| Field | Type | Description |
|---|---|---|
| `aclInfo` | GoogleCloudDiscoveryengineV1betaDocumentAclInfo | Access control information for the document. |
| `content` | GoogleCloudDiscoveryengineV1betaDocumentContent | The unstructured data linked to this document. Content can only be set and must be set if this document is under a `CONTENT_REQUIRED` data store. |
| `derivedStructData` | `map<string, any>` | Output only. This field is OUTPUT_ONLY. It contains derived data that are not in the original input document. |
| `id` | string | Immutable. The identifier of the document. Id should conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 128 characters. |
| `indexStatus` | GoogleCloudDiscoveryengineV1betaDocumentIndexStatus | Output only. The index status of the document. \* If document is indexed successfully, the index_time field is populated. \* Otherwise, if document is not indexed due to errors, the error_samples field is populated. \* Otherwise, if document's index is in progress, the pending_message field is populated. |
| `indexTime` | string (google-datetime) | Output only. The time when the document was last indexed. If this field is populated, it means the document has been indexed. While documents typically become searchable within seconds of indexing, it can sometimes take up to a few hours. If this field is not populated, it means the document has never been indexed. |
| `jsonData` | string | The JSON string representation of the document. It should conform to the registered Schema or an `INVALID_ARGUMENT` error is thrown. |
| `name` | string | Immutable. The full resource name of the document. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `parentDocumentId` | string | The identifier of the parent document. Currently supports at most two level document hierarchy. Id should conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. |
| `schemaId` | string | The identifier of the schema located in the same data store. |
| `structData` | `map<string, any>` | The structured JSON data for the document. It should conform to the registered Schema or an `INVALID_ARGUMENT` error is thrown. |

### `GoogleCloudDiscoveryengineV1betaDocumentAclInfo` fields

| Field | Type | Description |
|---|---|---|
| `readers` | `array<GoogleCloudDiscoveryengineV1betaDocumentAclInfoAccessRestriction>` | Readers of the document. |

### `GoogleCloudDiscoveryengineV1betaDocumentAclInfoAccessRestriction` fields

| Field | Type | Description |
|---|---|---|
| `idpWide` | boolean | All users within the Identity Provider. |
| `principals` | `array<GoogleCloudDiscoveryengineV1betaPrincipal>` | List of principals. |

### `GoogleCloudDiscoveryengineV1betaDocumentContent` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | The MIME type of the content. Supported types: \* `application/pdf` (PDF, only native PDFs are supported for now; the parse and chunk guide says scanned PDFs can be processed with the OCR parser for PDFs or the layout parser set in `documentProcessingConfig`, and the layout parser needs document chunking, which can't be turned on later for an existing data store; see Notes) \* `text/html` (HTML) \* `text/plain` (TXT) \* `application/xml` or `text/xml` (XML) \* `application/json` (JSON) \* `application/vnd.openxmlformats-officedocument.wordprocessingml.document` (DOCX) \* `application/vnd.openxmlformats-officedocument.presentationml.presentation` (PPTX) \* `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (XLSX) \* `application/vnd.ms-excel.sheet.macroenabled.12` (XLSM) The following types are supported only if layout parser is enabled in the data store: \* `image/bmp` (BMP) \* `image/gif` (GIF) \* `image/jpeg` (JPEG) \* `image/png` (PNG) \* `image/tiff` (TIFF) See https://www.iana.org/assignments/media-types/media-types.xhtml. |
| `rawBytes` | string (byte) | The content represented as a stream of bytes. The maximum length is 1,000,000 bytes (1 MB / ~0.95 MiB). Note: As with all `bytes` fields, this field is represented as pure binary in Protocol Buffers and base64-encoded string in JSON. For example, `abc123!?$*&()'-=@~` should be represented as `YWJjMTIzIT8kKiYoKSctPUB+` in JSON. See https://developers.google.com/protocol-buffers/docs/proto3#json. |
| `uri` | string | The URI of the content. Only Cloud Storage URIs (e.g. `gs://bucket-name/path/to/file`) are supported. The maximum file size is 2.5 MB for text-based formats, 200 MB for other formats. |

### `GoogleCloudDiscoveryengineV1betaDocumentIndexStatus` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while indexing the document. If this field is populated, the document is not indexed due to errors. |
| `indexTime` | string (google-datetime) | The time when the document was indexed. If this field is populated, it means the document has been indexed. While documents typically become searchable within seconds of indexing, it can sometimes take up to a few hours. |
| `pendingMessage` | string | Immutable. The message indicates the document index is in progress. If this field is populated, the document index is pending. |

### `GoogleCloudDiscoveryengineV1betaDocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `conversionValue` | number (float) | Optional. The conversion value associated with this Document. Must be set if UserEvent.event_type is "conversion". For example, a value of 1000 signifies that 1000 seconds were spent viewing a Document for the `watch` conversion type. |
| `id` | string | The Document resource ID. |
| `joined` | boolean | Output only. Whether the referenced Document can be found in the data store. |
| `name` | string | The Document resource full name, of the form: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/branches/{branch_id}/documents/{document_id}` |
| `promotionIds` | `array<string>` | The promotion IDs associated with this Document. Currently, this field is restricted to at most one ID. |
| `quantity` | integer (int32) | Quantity of the Document associated with the user event. Defaults to 1. For example, this field is 2 if two quantities of the same Document are involved in a `add-to-cart` event. Required for events of the following event types: \* `add-to-cart` \* `purchase` |
| `uri` | string | The Document URI - only allowed for website data stores. |

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfig` fields

| Field | Type | Description |
|---|---|---|
| `chunkingConfig` | GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigChunkingConfig | Whether chunking mode is enabled. |
| `defaultParsingConfig` | GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfig | Configurations for default Document parser. If not specified, we will configure it as default DigitalParsingConfig, and the default parsing config will be applied to all file types for Document parsing. |
| `name` | string | The full resource name of the Document Processing Config. Format: `projects/*/locations/*/collections/*/dataStores/*/documentProcessingConfig`. |
| `parsingConfigOverrides` | `map<string, GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfig>` | Map from file type to override the default parsing configuration based on the file type. Supported keys: \* `pdf`: Override parsing config for PDF files, either digital parsing, ocr parsing or layout parsing is supported. \* `html`: Override parsing config for HTML files, only digital parsing and layout parsing are supported. \* `docx`: Override parsing config for DOCX files, only digital parsing and layout parsing are supported. \* `pptx`: Override parsing config for PPTX files, only digital parsing and layout parsing are supported. \* `xlsm`: Override parsing config for XLSM files, only digital parsing and layout parsing are supported. \* `xlsx`: Override parsing config for XLSX files, only digital parsing and layout parsing are supported. |

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigChunkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `layoutBasedChunkingConfig` | GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigChunkingConfigLayoutBasedChunkingConfig | Configuration for the layout based chunking. |

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigChunkingConfigLayoutBasedChunkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `chunkSize` | integer (int32) | The token size limit for each chunk. Supported values: 100-500 (inclusive). Default value: 500. |
| `includeAncestorHeadings` | boolean | Whether to include appending different levels of headings to chunks from the middle of the document to prevent context loss. Default value: False. |

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfig` fields

| Field | Type | Description |
|---|---|---|
| `digitalParsingConfig` | GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfigDigitalParsingConfig | Configurations applied to digital parser. |
| `layoutParsingConfig` | GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfigLayoutParsingConfig | Configurations applied to layout parser. |
| `ocrParsingConfig` | GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfigOcrParsingConfig | Configurations applied to OCR parser. Currently it only applies to PDFs. |

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfigLayoutParsingConfig` fields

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

### `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfigOcrParsingConfig` fields

| Field | Type | Description |
|---|---|---|
| `enhancedDocumentElements` | `array<string>` | \[DEPRECATED\] This field is deprecated. To use the additional enhanced document elements processing, please switch to `layout_parsing_config`. REST JSON field name of the replacement: `layoutParsingConfig` (`layout_parsing_config` in the description), a field of the enclosing `ParsingConfig` beside `ocrParsingConfig`, not a field of this message. |
| `useNativeText` | boolean | If true, will use native text instead of OCR text on pages containing native text. |

### `GoogleCloudDiscoveryengineV1betaDoubleList` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (double)>` | Double values. |

### `GoogleCloudDiscoveryengineV1betaEmbeddingConfig` fields

| Field | Type | Description |
|---|---|---|
| `fieldPath` | string | Full field path in the schema mapped as embedding field. |

### `GoogleCloudDiscoveryengineV1betaEnableAdvancedSiteSearchMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaEngine` fields

| Field | Type | Description |
|---|---|---|
| `agentGatewaySetting` | GoogleCloudDiscoveryengineV1betaAgentGatewaySetting | Optional. The agent gateway setting for the engine. |
| `appType` | string enum | Optional. Immutable. This the application type which this engine resource represents. NOTE: this is a new concept independ of existing industry vertical or solution type. Values: `APP_TYPE_UNSPECIFIED`, `APP_TYPE_INTRANET`. |
| `associatedAgentRegistry` | string | Output only. The Agent registry containing the agents, MCP servers and tools associated with this engine. Derived server-side from the linked Agent Gateway's registry. |
| `chatEngineConfig` | GoogleCloudDiscoveryengineV1betaEngineChatEngineConfig | Configurations for the Chat Engine. Only applicable if solution_type is SOLUTION_TYPE_CHAT. |
| `chatEngineMetadata` | GoogleCloudDiscoveryengineV1betaEngineChatEngineMetadata | Output only. Additional information of the Chat Engine. Only applicable if solution_type is SOLUTION_TYPE_CHAT. |
| `cmekConfig` | GoogleCloudDiscoveryengineV1betaCmekConfig | Output only. CMEK-related information for the Engine. |
| `commonConfig` | GoogleCloudDiscoveryengineV1betaEngineCommonConfig | Common config spec that specifies the metadata of the engine. |
| `configurableBillingApproach` | string enum | Optional. Configuration for configurable billing approach. Values: `CONFIGURABLE_BILLING_APPROACH_UNSPECIFIED`, `CONFIGURABLE_BILLING_APPROACH_ENABLED`. |
| `connectorTenantInfo` | `map<string, string>` | Optional. Maps a connector ID (e.g., "hybrid-github", "shopify") to tenant-specific information required for that connector. The structure of the tenant information string is connector-dependent. |
| `createTime` | string (google-datetime) | Output only. Timestamp the Recommendation Engine was created at. |
| `dataStoreIds` | `array<string>` | Optional. The data stores associated with this engine. For SOLUTION_TYPE_SEARCH and SOLUTION_TYPE_RECOMMENDATION type of engines, they can only associate with at most one data store. If solution_type is SOLUTION_TYPE_CHAT, multiple DataStores in the same Collection can be associated here. Note that when used in CreateEngineRequest, one DataStore id must be provided as the system will use it for necessary initializations. |
| `delayedGlobalFeatureToggleStateAllowed` | boolean | Output only. Whether the project is allowed to set `global_feature_toggle_state` to `DELAYED`. |
| `disableAnalytics` | boolean | Optional. Whether to disable analytics for searches performed on this engine. |
| `displayName` | string | Required. The display name of the engine. Should be human readable. UTF-8 encoded string with limit of 1024 characters. |
| `effectiveFeatures` | `map<string, string enum>` | Output only. The complete, server-resolved state of every known feature toggle. Unlike `features`, which stores only explicit admin overrides, this map always contains an entry for every toggle. Clients should read toggle state from this field. |
| `featurePolicies` | `map<string, GoogleCloudDiscoveryengineV1betaEngineFeaturePolicy>` | Optional. Per-feature access policies, keyed by feature toggle name (see `features`). A feature with no entry is available to every user when it is on. Only features that support access policies are accepted. |
| `features` | `map<string, string enum>` | Optional. Feature config for the engine to opt in or opt out of features. Supported keys: \* `*`: all features, if it's present, all other feature state settings are ignored. \* `agent-gallery` \* `no-code-agent-builder` \* `prompt-gallery` \* `model-selector` \* `notebook-lm` \* `people-search` \* `people-search-org-chart` \* `bi-directional-audio` \* `speech-to-text` \* `feedback` \* `session-sharing` \* `personalization-memory` \* `personalization-suggested-highlights` \* `mobile-app-access` \* `disable-agent-sharing` \* `disable-image-generation` \* `disable-video-generation` \* `music-generation` \* `speech-generation` \* `disable-onedrive-upload` \* `disable-talk-to-content` \* `disable-google-drive-upload` \* `disable-welcome-emails` \* `disable-canvas` \* `canvas-workspace` \* `canvas-app-builder` \* `skills` \* `skill-sharing` \* `skill-sharing-without-admin-approval` \* `skill-security-scan` \* `disable-projects` \* `sobi` \* `enable-end-user-sharing-with-groups` \* `single-agent-orchestration` \* `multi-agent-orchestration` \* `cross-product-intelligence` \* `workflow-agents` \* `in-app-notifications` \* `code-extraction` \* `remote-vm` \* `license-tier-badge` \* `canvas-app-sharing` \* `agent-marketplace` \* `agent-scheduling` \* `preview-agents` \* `plugins` |
| `globalFeatureToggleState` | string enum | Optional. Controls the global feature toggle state for the engine. Values: `GLOBAL_FEATURE_TOGGLE_STATE_UNSPECIFIED`, `DELAYED`, `SCHEDULED`, `GENERAL`, `EARLY`. |
| `industryVertical` | string enum | Optional. The industry vertical that the engine registers. The restriction of the Engine industry vertical is based on DataStore: Vertical on Engine has to match vertical of the DataStore linked to the engine. Values: `INDUSTRY_VERTICAL_UNSPECIFIED`, `GENERIC`, `MEDIA`, `HEALTHCARE_FHIR`. |
| `knowledgeGraphConfig` | GoogleCloudDiscoveryengineV1betaEngineKnowledgeGraphConfig | Optional. Configurations for the Knowledge Graph. Only applicable if solution_type is SOLUTION_TYPE_SEARCH. |
| `marketplaceAgentVisibility` | string enum | Optional. The visibility of marketplace agents in the agent gallery. Values: `MARKETPLACE_AGENT_VISIBILITY_UNSPECIFIED`, `SHOW_AVAILABLE_AGENTS_ONLY`, `SHOW_AGENTS_ALREADY_INTEGRATED`, `SHOW_AGENTS_ALREADY_PURCHASED`, `SHOW_ALL_AGENTS`. |
| `mediaRecommendationEngineConfig` | GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfig | Configurations for the Media Engine. Only applicable on the data stores with solution_type SOLUTION_TYPE_RECOMMENDATION and IndustryVertical.MEDIA vertical. |
| `modelConfigs` | `map<string, string enum>` | Optional. Maps a model name to its specific configuration for this engine. This allows admin users to turn on/off individual models. This only stores models whose states are overridden by the admin. When the state is unspecified, or model_configs is empty for this model, the system will decide if this model should be available or not based on the default configuration. For example, a preview model should be disabled by default if the admin has not chosen to enable it. |
| `name` | string | Immutable. Identifier. The fully qualified resource name of the engine. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` engine should be 1-63 characters, and valid characters are `/[a-z0-9][a-z0-9-_]*/` (pattern restored from the source proto; see Notes). Otherwise, an INVALID_ARGUMENT error is returned. |
| `observabilityConfig` | GoogleCloudDiscoveryengineV1betaObservabilityConfig | Optional. Observability config for the engine. |
| `procurementContactEmails` | `array<string>` | Optional. The emails of the procurement contacts. |
| `searchEngineConfig` | GoogleCloudDiscoveryengineV1betaEngineSearchEngineConfig | Configurations for the Search Engine. Only applicable if solution_type is SOLUTION_TYPE_SEARCH. |
| `sessionConfig` | GoogleCloudDiscoveryengineV1betaSessionConfig | Optional. Non-empty default. Session config for the engine. |
| `solutionType` | string enum | Required. The solutions of the engine. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp the Recommendation Engine was last updated. |

### `GoogleCloudDiscoveryengineV1betaEngineChatEngineConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentCreationConfig` | GoogleCloudDiscoveryengineV1betaEngineChatEngineConfigAgentCreationConfig | The configurationt generate the Dialogflow agent that is associated to this Engine. Note that these configurations are one-time consumed by and passed to Dialogflow service. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation. |
| `allowCrossRegion` | boolean | Optional. If the flag set to true, we allow the agent and engine are in different locations, otherwise the agent and engine are required to be in the same location. The flag is set to false by default. Note that the `allow_cross_region` are one-time consumed by and passed to EngineService.CreateEngine. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation. |
| `dialogflowAgentToLink` | string | The resource name of an exist Dialogflow agent to link to this Chat Engine. Customers can either provide `agent_creation_config` to create agent or provide an agent name that links the agent with the Chat engine. Format: `projects/<Project ID>/locations/<Location ID>/agents/<Agent ID>` (placeholders restored from the source proto; see Notes). Note that the `dialogflow_agent_to_link` are one-time consumed by and passed to Dialogflow service. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation. Use ChatEngineMetadata.dialogflow_agent for actual agent association after Engine is created. |

### `GoogleCloudDiscoveryengineV1betaEngineChatEngineConfigAgentCreationConfig` fields

| Field | Type | Description |
|---|---|---|
| `business` | string | Name of the company, organization or other entity that the agent represents. Used for knowledge connector LLM prompt and for knowledge search. |
| `defaultLanguageCode` | string | Required. The default language of the agent as a language tag. See Language Support (https://cloud.google.com/dialogflow/docs/reference/language) for a list of the currently supported language codes. |
| `location` | string | Agent location for Agent creation, supported values: global/us/eu. If not provided, us Engine will create Agent using us-central-1 by default; eu Engine will create Agent using eu-west-1 by default. |
| `timeZone` | string | Required. The time zone of the agent from the time zone database (https://www.iana.org/time-zones), e.g., America/New_York, Europe/Paris. |

### `GoogleCloudDiscoveryengineV1betaEngineChatEngineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dialogflowAgent` | string | The resource name of a Dialogflow agent, that this Chat Engine refers to. Format: `projects/<Project ID>/locations/<Location ID>/agents/<Agent ID>` (placeholders restored from the source proto; see Notes). |

### `GoogleCloudDiscoveryengineV1betaEngineCommonConfig` fields

| Field | Type | Description |
|---|---|---|
| `companyName` | string | The name of the company, business or entity that is associated with the engine. Setting this may help improve LLM related features. |

### `GoogleCloudDiscoveryengineV1betaEngineFeaturePolicy` fields

| Field | Type | Description |
|---|---|---|
| `allowedMembers` | `array<GoogleCloudDiscoveryengineV1betaEngineFeaturePolicyMember>` | Optional. Members who may use the feature. |
| `defaultAccess` | string enum | Optional. Access for users who match neither list. If unset, a policy with `allowed_members` denies everyone else, and a policy with only `denied_members` allows everyone else. Values: `DEFAULT_ACCESS_UNSPECIFIED`, `ALLOW`, `DENY`. |
| `deniedMembers` | `array<GoogleCloudDiscoveryengineV1betaEngineFeaturePolicyMember>` | Optional. Members who may not use the feature. Takes precedence over `allowed_members`. |

### `GoogleCloudDiscoveryengineV1betaEngineFeaturePolicyMember` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. Label shown in the console. Never used for evaluation. |
| `id` | string | Required. Identifier evaluated at serving time. Its format depends on the project's identity provider: \* Google identity (`GSUITE`): the group or user email. For groups, the server resolves the email to a group ID on write and returns the email on read. \* Workforce Identity Federation (`THIRD_PARTY`), groups: the value the provider emits in `google.groups`. With SCIM this is the SCIM group ID; without SCIM and with the default Microsoft Entra mapping it is the Entra group object ID. \* Workforce Identity Federation, users: the user's workforce identity subject. |
| `type` | string enum | Required. Kind of member. Values: `TYPE_UNSPECIFIED`, `USER`, `GROUP`. |
| `verification` | string enum | Output only. Result of the server's directory check when the member was saved. Values: `VERIFICATION_UNSPECIFIED`, `VERIFIED`, `NOT_FOUND`, `NOT_VERIFIABLE`, `CHECK_FAILED`. |

### `GoogleCloudDiscoveryengineV1betaEngineKnowledgeGraphConfig` fields

| Field | Type | Description |
|---|---|---|
| `cloudKnowledgeGraphTypes` | `array<string>` | Specify entity types to support. |
| `enableCloudKnowledgeGraph` | boolean | Whether to enable the Cloud Knowledge Graph for the engine. Defaults to false if not specified. |
| `enablePrivateKnowledgeGraph` | boolean | Whether to enable the Private Knowledge Graph for the engine. Defaults to false if not specified. |
| `featureConfig` | GoogleCloudDiscoveryengineV1betaEngineKnowledgeGraphConfigFeatureConfig | Optional. Feature config for the Knowledge Graph. |
| `privateKnowledgeGraphTypes` | `array<string>` | Specify entity types to support. |

### `GoogleCloudDiscoveryengineV1betaEngineKnowledgeGraphConfigFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `disablePrivateKgAutoComplete` | boolean | Whether to disable the private KG auto complete for the engine. Defaults to false if not specified. |
| `disablePrivateKgEnrichment` | boolean | Whether to disable the private KG enrichment for the engine. Defaults to false if not specified. |
| `disablePrivateKgQueryUiChips` | boolean | Whether to disable the private KG for query UI chips. Defaults to false if not specified. |
| `disablePrivateKgQueryUnderstanding` | boolean | Whether to disable the private KG query understanding for the engine. Defaults to false if not specified. |

### `GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfig` fields

| Field | Type | Description |
|---|---|---|
| `engineFeaturesConfig` | GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigEngineFeaturesConfig | Optional. Additional engine features config. |
| `optimizationObjective` | string | The optimization objective. e.g., `cvr`. This field together with optimization_objective describe engine metadata to use to control engine training and serving. Currently supported values: `ctr`, `cvr`. If not specified, we choose default based on engine type. Default depends on type of recommendation: `recommended-for-you` => `ctr` `others-you-may-like` => `ctr` |
| `optimizationObjectiveConfig` | GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigOptimizationObjectiveConfig | Name and value of the custom threshold for cvr optimization_objective. For target_field `watch-time`, target_field_value must be an integer value indicating the media progress time in seconds between (0, 86400\] (excludes 0, includes 86400) (e.g., 90). For target_field `watch-percentage`, the target_field_value must be a valid float value between (0, 1.0\] (excludes 0, includes 1.0) (e.g., 0.5). |
| `trainingState` | string enum | The training state that the engine is in (e.g. `TRAINING` or `PAUSED`). Since part of the cost of running the service is frequency of training - this can be used to determine when to train engine in order to control cost. If not specified: the default value for `CreateEngine` method is `TRAINING`. The default value for `UpdateEngine` method is to keep the state the same as before. Values: `TRAINING_STATE_UNSPECIFIED`, `PAUSED`, `TRAINING`. |
| `type` | string | Required. The type of engine. e.g., `recommended-for-you`. This field together with optimization_objective describe engine metadata to use to control engine training and serving. Currently supported values: `recommended-for-you`, `others-you-may-like`, `more-like-this`, `most-popular-items`. |

### `GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigEngineFeaturesConfig` fields

| Field | Type | Description |
|---|---|---|
| `mostPopularConfig` | GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigMostPopularFeatureConfig | Most popular engine feature config. |
| `recommendedForYouConfig` | GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigRecommendedForYouFeatureConfig | Recommended for you engine feature config. |

### `GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigMostPopularFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `timeWindowDays` | string (int64) | The time window of which the engine is queried at training and prediction time. Positive integers only. The value translates to the last X days of events. Currently required for the `most-popular-items` engine. |

### `GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigOptimizationObjectiveConfig` fields

| Field | Type | Description |
|---|---|---|
| `targetField` | string | Required. The name of the field to target. Currently supported values: `watch-percentage`, `watch-time`. |
| `targetFieldValueFloat` | number (float) | Required. The threshold to be applied to the target (e.g., 0.5). |

### `GoogleCloudDiscoveryengineV1betaEngineMediaRecommendationEngineConfigRecommendedForYouFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `contextEventType` | string | The type of event with which the engine is queried at prediction time. If set to `generic`, only `view-item`, `media-play`,and `media-complete` will be used as `context-event` in engine training. If set to `view-home-page`, `view-home-page` will also be used as `context-events` in addition to `view-item`, `media-play`, and `media-complete`. Currently supported for the `recommended-for-you` engine. Currently supported values: `view-home-page`, `generic`. |

### `GoogleCloudDiscoveryengineV1betaEngineSearchEngineConfig` fields

| Field | Type | Description |
|---|---|---|
| `requiredSubscriptionTier` | string enum | Optional. The required subscription tier of this engine. If the required subscription tier is search, user with higher license tier like assist can still access the standalone app associated with this engine. Web grounding feature is only available on the app if it is set as SubscriptionTier.SUBSCRIPTION_TIER_SEARCH_AND_ASSISTANT. Values: `SUBSCRIPTION_TIER_UNSPECIFIED`, `SUBSCRIPTION_TIER_SEARCH`, `SUBSCRIPTION_TIER_SEARCH_AND_ASSISTANT`, `SUBSCRIPTION_TIER_NOTEBOOK_LM`, `SUBSCRIPTION_TIER_FRONTLINE_WORKER`, `SUBSCRIPTION_TIER_AGENTSPACE_STARTER`, `SUBSCRIPTION_TIER_AGENTSPACE_BUSINESS`, `SUBSCRIPTION_TIER_ENTERPRISE`, `SUBSCRIPTION_TIER_ENTERPRISE_EMERGING`, `SUBSCRIPTION_TIER_EDU`, `SUBSCRIPTION_TIER_EDU_PRO`, `SUBSCRIPTION_TIER_EDU_EMERGING`, `SUBSCRIPTION_TIER_EDU_PRO_EMERGING`, `SUBSCRIPTION_TIER_FRONTLINE_STARTER`, `SUBSCRIPTION_TIER_CONSUMPTION_ONLY`, `SUBSCRIPTION_TIER_EDU_GOV_EMERGING`. |
| `searchAddOns` | `array<string enum>` | The add-on that this search engine enables. Values: `SEARCH_ADD_ON_UNSPECIFIED`, `SEARCH_ADD_ON_LLM`. |
| `searchTier` | string enum | The search feature tier of this engine. Different tiers might have different pricing. To learn more, check the pricing documentation. Defaults to SearchTier.SEARCH_TIER_STANDARD if not specified. Values: `SEARCH_TIER_UNSPECIFIED`, `SEARCH_TIER_STANDARD`, `SEARCH_TIER_ENTERPRISE`. |

### `GoogleCloudDiscoveryengineV1betaEvaluation` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp the Evaluation was created at. |
| `endTime` | string (google-datetime) | Output only. Timestamp the Evaluation was completed at. |
| `error` | GoogleRpcStatus | Output only. The error that occurred during evaluation. Only populated when the evaluation's state is FAILED. |
| `errorSamples` | `array<GoogleRpcStatus>` | Output only. A sample of errors encountered while processing the request. |
| `evaluationSpec` | GoogleCloudDiscoveryengineV1betaEvaluationEvaluationSpec | Required. The specification of the evaluation. |
| `name` | string | Identifier. The full resource name of the Evaluation, in the format of `projects/{project}/locations/{location}/evaluations/{evaluation}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `qualityMetrics` | GoogleCloudDiscoveryengineV1betaQualityMetrics | Output only. The metrics produced by the evaluation, averaged across all SampleQuerys in the SampleQuerySet. Only populated when the evaluation's state is SUCCEEDED. |
| `state` | string enum | Output only. The state of the evaluation. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`. |

### `GoogleCloudDiscoveryengineV1betaEvaluationEvaluationSpec` fields

| Field | Type | Description |
|---|---|---|
| `querySetSpec` | GoogleCloudDiscoveryengineV1betaEvaluationEvaluationSpecQuerySetSpec | Optional. The specification of the query set. |
| `searchRequest` | GoogleCloudDiscoveryengineV1betaSearchRequest | Required. The search request that is used to perform the evaluation. Only the following fields within SearchRequest are supported; if any other fields are provided, an UNSUPPORTED error will be returned: \* SearchRequest.serving_config \* SearchRequest.branch \* SearchRequest.canonical_filter \* SearchRequest.query_expansion_spec \* SearchRequest.spell_correction_spec \* SearchRequest.content_search_spec \* SearchRequest.user_pseudo_id |

### `GoogleCloudDiscoveryengineV1betaEvaluationEvaluationSpecQuerySetSpec` fields

| Field | Type | Description |
|---|---|---|
| `sampleQuerySet` | string | Optional. The full resource name of the SampleQuerySet used for the evaluation, in the format of `projects/{project}/locations/{location}/sampleQuerySets/{sampleQuerySet}`. |

### `GoogleCloudDiscoveryengineV1betaFactChunk` fields

| Field | Type | Description |
|---|---|---|
| `chunkText` | string | Text content of the fact chunk. Can be at most 10K characters long. |
| `domain` | string | The domain of the source. |
| `index` | integer (int32) | The index of this chunk. Currently, only used for the streaming mode. |
| `source` | string | Source from which this fact chunk was retrieved. If it was retrieved from the GroundingFacts provided in the request then this field will contain the index of the specific fact from which this chunk was retrieved. |
| `sourceMetadata` | `map<string, string>` | More fine-grained information for the source reference. |
| `title` | string | The title of the source. |
| `uri` | string | The URI of the source. |

### `GoogleCloudDiscoveryengineV1betaFeedback` fields

| Field | Type | Description |
|---|---|---|
| `comment` | string | Optional. The additional user comment of the feedback. |
| `componentVersion` | string | Optional. The version of the component that this report is being sent from. |
| `conversationInfo` | GoogleCloudDiscoveryengineV1betaFeedbackConversationInfo | The related conversation information when user gives feedback. |
| `dataTermsAccepted` | boolean | Optional. Whether the customer accepted data use terms. |
| `feedbackSource` | string enum | Optional. The UI component the user feedback comes from, which could be GOOGLE_CONSOLE, GOOGLE_WIDGET, GOOGLE_WEBAPP. Values: `FEEDBACK_SOURCE_UNSPECIFIED`, `GOOGLE_CONSOLE`, `GOOGLE_WIDGET`, `GOOGLE_WEBAPP`, `GOOGLE_AGENTSPACE_MOBILE`, `GOOGLE_AGENTSPACE_DESKTOP`. |
| `feedbackType` | string enum | Required. Indicates whether the user gives a positive or negative feedback. Values: `FEEDBACK_TYPE_UNSPECIFIED`, `LIKE`, `DISLIKE`. |
| `llmModelVersion` | string | The version of the LLM model that was used to generate the response. |
| `modelArmorDisputeInfo` | GoogleCloudDiscoveryengineV1betaFeedbackModelArmorDisputeInfo | Optional. Optional Model Armor false-positive dispute metadata attached to feedback. |
| `reasons` | `array<string enum>` | Optional. The reasons why the user gives feedback. Values: `REASON_UNSPECIFIED`, `INACCURATE_RESPONSE`, `NOT_RELEVANT`, `INCOMPREHENSIVE`, `OFFENSIVE_OR_UNSAFE`, `FORMAT_AND_STYLES`, `BAD_CITATION`, `CANVAS_NOT_GENERATED`, `CANVAS_QUALITY_BAD`, `CANVAS_EXPORT_FAILED`, `RELEVANT`, `COMPREHENSIVE`, `GOOD_CITATION`, `ACCURATE`. |

### `GoogleCloudDiscoveryengineV1betaFeedbackConversationInfo` fields

| Field | Type | Description |
|---|---|---|
| `answerQueryToken` | string | Optional. The token which could be used to fetch the answer log. |
| `assistToken` | string | Optional. The token which could be used to fetch the assistant log. |
| `query` | GoogleCloudDiscoveryengineV1betaQuery | Required. The user's search query. |
| `questionIndex` | integer (int32) | The index of the user input within the conversation messages. |
| `session` | string | Name of the newly generated or continued session. |
| `stepSeqNum` | string (int64) | Optional. The `TaskServerEvent.seq_num` of the step that opened the rated agent task reply. |
| `taskName` | string | Optional. The full resource name of the Sobi task if the conversation was handled by a long-running agent task. Format (canonical, or the short alias the Task API also accepts): projects/{project}/locations/{location}/agents/{agent}/tasks/{task} projects/{project}/locations/{location}/tasks/{task} |
| `trajectoryId` | string | Optional. The runtime trajectory id of the rated agent task turn, as set on `TaskServerEvent.trajectory_id`. Shared by all steps of the turn. |

### `GoogleCloudDiscoveryengineV1betaFeedbackModelArmorDisputeInfo` fields

| Field | Type | Description |
|---|---|---|
| `expectedLabel` | string | Optional. The expected-label reason chip selected by the user (for example, "Everyday question" or "Legitimate work-related query"). |
| `sanitizationResultJson` | string | Optional. The raw Model Armor `SanitizationResult`, serialized as JSON. |
| `templateName` | string | Optional. Resource name of the Model Armor template that produced the sanitization result, in the format `projects/{project}/locations/{location}/templates/{id}`. |

### `GoogleCloudDiscoveryengineV1betaFetchDomainVerificationStatusResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `targetSites` | `array<GoogleCloudDiscoveryengineV1betaTargetSite>` | List of TargetSites containing the site verification status. |
| `totalSize` | integer (int32) | The total number of items matching the request. This will always be populated in the response. |

### `GoogleCloudDiscoveryengineV1betaFetchSitemapsResponse` fields

| Field | Type | Description |
|---|---|---|
| `sitemapsMetadata` | `array<GoogleCloudDiscoveryengineV1betaFetchSitemapsResponseSitemapMetadata>` | List of Sitemaps fetched. |

### `GoogleCloudDiscoveryengineV1betaFetchSitemapsResponseSitemapMetadata` fields

| Field | Type | Description |
|---|---|---|
| `sitemap` | GoogleCloudDiscoveryengineV1betaSitemap | The Sitemap. |

### `GoogleCloudDiscoveryengineV1betaFhirStoreSource` fields

| Field | Type | Description |
|---|---|---|
| `fhirStore` | string | Required. The full resource name of the FHIR store to import data from, in the format of `projects/{project}/locations/{location}/datasets/{dataset}/fhirStores/{fhir_store}`. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the FhirStore export to a specific Cloud Storage directory. |
| `resourceTypes` | `array<string>` | The FHIR resource types to import. The resource types should be a subset of all supported FHIR resource types (https://cloud.google.com/generative-ai-app-builder/docs/fhir-schema-reference#resource-level-specification). Default to all supported FHIR resource types if empty. |
| `updateFromLatestPredefinedSchema` | boolean | Optional. Whether to update the DataStore schema to the latest predefined schema. If true, the DataStore schema will be updated to include any FHIR fields or resource types that have been added since the last import and corresponding FHIR resources will be imported from the FHIR store. Note this field cannot be used in conjunction with `resource_types`. It should be used after initial import. |

### `GoogleCloudDiscoveryengineV1betaFirestoreSource` fields

| Field | Type | Description |
|---|---|---|
| `collectionId` | string | Required. The Firestore collection (or entity) to copy the data from with a length limit of 1,500 characters. |
| `databaseId` | string | Required. The Firestore database to copy the data from with a length limit of 256 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the Firestore export to a specific Cloud Storage directory. Ensure that the Firestore service account has the necessary Cloud Storage Admin permissions to access the specified Cloud Storage directory. |
| `projectId` | string | The project ID that the Firestore source is in (corrected from the `FirestoreSource` schema of the Discovery document, which says Cloud SQL; see Notes) with a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |

### `GoogleCloudDiscoveryengineV1betaGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | The schema to use when parsing the data from the source. Supported values for document imports: \* `document` (default): One JSON Document per line. Each document must have a valid Document.id. \* `content`: Unstructured data (e.g. PDF, HTML). Each file matched by `input_uris` becomes a document, with the ID set to the first 128 bits of SHA256(URI) encoded as a hex string. \* `custom`: One custom data JSON per row in arbitrary format that conforms to the defined Schema of the data store. This can only be used by the GENERIC Data Store vertical. \* `csv`: A CSV file with header conforming to the defined Schema of the data store. Each entry after the header is imported as a Document. This can only be used by the GENERIC Data Store vertical. Supported values for user event imports: \* `user_event` (default): One JSON UserEvent per line. |
| `inputUris` | `array<string>` | Required. Cloud Storage URIs to input files. Each URI can be up to 2000 characters long. URIs can match the full object path (for example, `gs://bucket/directory/object.json`) or a pattern matching one or more files, such as `gs://bucket/directory/*.json`. A request can contain at most 100 files (or 100,000 files if `data_schema` is `content`). Each file can be up to 2 GB (or 100 MB if `data_schema` is `content`). |

### `GoogleCloudDiscoveryengineV1betaGroundingFact` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, string>` | Attributes associated with the fact. Common attributes include `source` (indicating where the fact was sourced from), `author` (indicating the author of the fact), and so on. |
| `factText` | string | Text content of the fact. Can be at most 10K characters long. |

### `GoogleCloudDiscoveryengineV1betaHealthcareFhirConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableConfigurableSchema` | boolean | Whether to enable configurable schema for `HEALTHCARE_FHIR` vertical. If set to `true`, the predefined healthcare fhir schema can be extended for more customized searching and filtering. |
| `enableStaticIndexingForBatchIngestion` | boolean | Whether to enable static indexing for `HEALTHCARE_FHIR` batch ingestion. If set to `true`, the batch ingestion will be processed in a static indexing mode which is slower but more capable of handling larger volume. |
| `initialFilterGroups` | `array<string>` | Optional. Names of the Group resources to use as a basis for the initial patient filter, in format `projects/{project_id}/locations/{location_id}/datasets/{dataset_id}/fhirStores/{fhir_store_id}/fhir/Group/{group_id}`. The filter group must be a FHIR resource name of type Group, and the filter will be constructed from the direct members of the group which are Patient resources. |

### `GoogleCloudDiscoveryengineV1betaIdentityMappingEntry` fields

| Field | Type | Description |
|---|---|---|
| `externalIdentity` | string | Required. Identity outside the customer identity provider. The length limit of external identity will be of 100 characters. |
| `externalIdentityName` | string | Optional. The name of the external identity. |
| `groupId` | string | Group identifier. For Google Workspace user account, group_id should be the google workspace group email. For non-google identity provider, group_id is the mapped group identifier configured during the workforcepool config. |
| `userId` | string | User identifier. For Google Workspace user account, user_id should be the google workspace user email. For non-google identity provider, user_id is the mapped user identifier configured during the workforcepool config. |

### `GoogleCloudDiscoveryengineV1betaIdentityMappingEntryOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `failureCount` | string (int64) | The number of IdentityMappingEntries that failed to be processed. |
| `successCount` | string (int64) | The number of IdentityMappingEntries that were successfully processed. |
| `totalCount` | string (int64) | The total number of IdentityMappingEntries that were processed. |

### `GoogleCloudDiscoveryengineV1betaIdentityMappingStore` fields

| Field | Type | Description |
|---|---|---|
| `cmekConfig` | GoogleCloudDiscoveryengineV1betaCmekConfig | Output only. CMEK-related information for the Identity Mapping Store. |
| `kmsKeyName` | string | Input only. The KMS key to be used to protect this Identity Mapping Store at creation time. Must be set for requests that need to comply with CMEK Org Policy protections. If this field is set and processed successfully, the Identity Mapping Store will be protected by the KMS key, as indicated in the cmek_config field. |
| `name` | string | Immutable. The full resource name of the identity mapping store. Format: `projects/{project}/locations/{location}/identityMappingStores/{identity_mapping_store}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1betaIdpConfig` fields

| Field | Type | Description |
|---|---|---|
| `externalIdpConfig` | GoogleCloudDiscoveryengineV1betaIdpConfigExternalIdpConfig | External Identity provider config. |
| `idpType` | string enum | Identity provider type configured. Values: `IDP_TYPE_UNSPECIFIED`, `GSUITE`, `THIRD_PARTY`. |

### `GoogleCloudDiscoveryengineV1betaIdpConfigExternalIdpConfig` fields

| Field | Type | Description |
|---|---|---|
| `workforcePoolName` | string | Workforce pool name. Example: "locations/global/workforcePools/pool_id" |

### `GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of CompletionSuggestions that failed to be imported. |
| `successCount` | string (int64) | Count of CompletionSuggestions successfully imported. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudDiscoveryengineV1betaBigQuerySource | BigQuery input source. |
| `errorConfig` | GoogleCloudDiscoveryengineV1betaImportErrorConfig | The desired location of errors incurred during the Import. |
| `gcsSource` | GoogleCloudDiscoveryengineV1betaGcsSource | Cloud Storage location for the input content. |
| `inlineSource` | GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsRequestInlineSource | The Inline source for suggestion entries. |

### `GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `suggestions` | `array<GoogleCloudDiscoveryengineV1betaCompletionSuggestion>` | Required. A list of all completion suggestions to import (corrected from the Discovery document, which says denylist entries; see Notes). Max of 1000 items. |

### `GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1betaImportErrorConfig | The desired location of errors incurred during the Import. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudDiscoveryengineV1betaImportDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `successCount` | string (int64) | Count of entries that were processed successfully. |
| `totalCount` | string (int64) | Total count of entries that were processed. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaImportDocumentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `alloyDbSource` | GoogleCloudDiscoveryengineV1betaAlloyDbSource | AlloyDB input source. |
| `autoGenerateIds` | boolean | Whether to automatically generate IDs for the documents if absent. If set to `true`, Document.ids are automatically generated based on the hash of the payload, where IDs may not be consistent during multiple imports. In which case ReconciliationMode.FULL is highly recommended to avoid duplicate contents (`FULL` may delete existing documents that are not in the source location, so use it only when the source holds every document you want to keep; see Notes). If unset or set to `false`, Document.ids have to be specified using id_field, otherwise, documents without IDs fail to be imported. Supported data sources: \* GcsSource. GcsSource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* BigQuerySource. BigQuerySource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* SpannerSource. \* CloudSqlSource. \* FirestoreSource. \* BigtableSource. |
| `bigquerySource` | GoogleCloudDiscoveryengineV1betaBigQuerySource | BigQuery input source. |
| `bigtableSource` | GoogleCloudDiscoveryengineV1betaBigtableSource | Cloud Bigtable input source. |
| `cloudSqlSource` | GoogleCloudDiscoveryengineV1betaCloudSqlSource | Cloud SQL input source. |
| `errorConfig` | GoogleCloudDiscoveryengineV1betaImportErrorConfig | The desired location of errors incurred during the Import. |
| `fhirStoreSource` | GoogleCloudDiscoveryengineV1betaFhirStoreSource | FhirStore input source. |
| `firestoreSource` | GoogleCloudDiscoveryengineV1betaFirestoreSource | Firestore input source. |
| `forceRefreshContent` | boolean | Optional. Whether to force refresh the unstructured content of the documents. If set to `true`, the content part of the documents will be refreshed regardless of the update status of the referencing content. |
| `gcsSource` | GoogleCloudDiscoveryengineV1betaGcsSource | Cloud Storage location for the input content. |
| `idField` | string | The field indicates the ID field or column to be used as unique IDs of the documents. For GcsSource it is the key of the JSON field. For instance, `my_id` for JSON `{"my_id": "some_uuid"}`. For others, it may be the column name of the table where the unique ids are stored. The values of the JSON field or the table column are used as the Document.ids. The JSON field or the table column must be of string type, and the values must be set as valid strings conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) with 1-63 characters. Otherwise, documents without valid IDs fail to be imported. Only set this field when auto_generate_ids is unset or set as `false`. Otherwise, an INVALID_ARGUMENT error is thrown. If it is unset, a default value `_id` is used when importing from the allowed data sources. Supported data sources: \* GcsSource. GcsSource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* BigQuerySource. BigQuerySource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* SpannerSource. \* CloudSqlSource. \* BigtableSource. |
| `inlineSource` | GoogleCloudDiscoveryengineV1betaImportDocumentsRequestInlineSource | The Inline source for the input content for documents. |
| `reconciliationMode` | string enum | The mode of reconciliation between existing documents and the documents to be imported. Defaults to ReconciliationMode.INCREMENTAL. (`INCREMENTAL` inserts new documents or updates existing ones; `FULL` replaces the entire document dataset and may delete existing documents that are not in the source location; from the enum descriptions, see Notes.) Values: `RECONCILIATION_MODE_UNSPECIFIED`, `INCREMENTAL`, `FULL`. `RECONCILIATION_MODE_UNSPECIFIED` defaults to `INCREMENTAL`. |
| `spannerSource` | GoogleCloudDiscoveryengineV1betaSpannerSource | Spanner input source. |
| `updateMask` | string (google-fieldmask) | Indicates which fields in the provided imported documents to update. If not set, the default is to update all fields. |

### `GoogleCloudDiscoveryengineV1betaImportDocumentsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDiscoveryengineV1betaDocument>` | Required. A list of documents to update/create. Each document must have a valid Document.id. Recommended max of 100 items. |

### `GoogleCloudDiscoveryengineV1betaImportDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1betaImportErrorConfig | Echoes the destination for the complete errors in the request if set. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudDiscoveryengineV1betaImportErrorConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Cloud Storage prefix for import errors. This must be an empty, existing Cloud Storage directory. Import errors are written to sharded files in this directory, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudDiscoveryengineV1betaImportIdentityMappingsRequest` fields

| Field | Type | Description |
|---|---|---|
| `inlineSource` | GoogleCloudDiscoveryengineV1betaImportIdentityMappingsRequestInlineSource | The inline source to import identity mapping entries from. |

### `GoogleCloudDiscoveryengineV1betaImportIdentityMappingsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingEntries` | `array<GoogleCloudDiscoveryengineV1betaIdentityMappingEntry>` | A maximum of 10000 entries can be imported at one time |

### `GoogleCloudDiscoveryengineV1betaImportIdentityMappingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudDiscoveryengineV1betaImportSampleQueriesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | ImportSampleQueries operation create time. |
| `failureCount` | string (int64) | Count of SampleQuerys that failed to be imported. |
| `successCount` | string (int64) | Count of SampleQuerys successfully imported. |
| `totalCount` | string (int64) | Total count of SampleQuerys that were processed. |
| `updateTime` | string (google-datetime) | ImportSampleQueries operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaImportSampleQueriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudDiscoveryengineV1betaBigQuerySource | BigQuery input source. |
| `errorConfig` | GoogleCloudDiscoveryengineV1betaImportErrorConfig | The desired location of errors incurred during the Import. |
| `gcsSource` | GoogleCloudDiscoveryengineV1betaGcsSource | Cloud Storage location for the input content. |
| `inlineSource` | GoogleCloudDiscoveryengineV1betaImportSampleQueriesRequestInlineSource | The Inline source for sample query entries. |

### `GoogleCloudDiscoveryengineV1betaImportSampleQueriesRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `sampleQueries` | `array<GoogleCloudDiscoveryengineV1betaSampleQuery>` | Required. A list of SampleQuerys to import. Max of 1000 items. |

### `GoogleCloudDiscoveryengineV1betaImportSampleQueriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1betaImportErrorConfig | The desired location of errors incurred during the Import. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudDiscoveryengineV1betaImportSuggestionDenyListEntriesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaImportSuggestionDenyListEntriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GoogleCloudDiscoveryengineV1betaGcsSource | Cloud Storage location for the input content. Only 1 file can be specified that contains all entries to import. Supported values `gcsSource.dataSchema` (corrected from `gcs_source.schema`; see Notes) for autocomplete suggestion deny list entry imports: \* `suggestion_deny_list` (default): One JSON \[SuggestionDenyListEntry\] per line. |
| `inlineSource` | GoogleCloudDiscoveryengineV1betaImportSuggestionDenyListEntriesRequestInlineSource | The Inline source for the input content for suggestion deny list entries. |

### `GoogleCloudDiscoveryengineV1betaImportSuggestionDenyListEntriesRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<GoogleCloudDiscoveryengineV1betaSuggestionDenyListEntry>` | Required. A list of all denylist entries to import. Max of 1000 items. |

### `GoogleCloudDiscoveryengineV1betaImportSuggestionDenyListEntriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `failedEntriesCount` | string (int64) | Count of deny list entries that failed to be imported. |
| `importedEntriesCount` | string (int64) | Count of deny list entries successfully imported. |

### `GoogleCloudDiscoveryengineV1betaImportUserEventsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `successCount` | string (int64) | Count of entries that were processed successfully. |
| `updateTime` | string (google-datetime) | Output only. Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaImportUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudDiscoveryengineV1betaBigQuerySource | BigQuery input source. |
| `errorConfig` | GoogleCloudDiscoveryengineV1betaImportErrorConfig | The desired location of errors incurred during the Import. Cannot be set for inline user event imports. |
| `gcsSource` | GoogleCloudDiscoveryengineV1betaGcsSource | Cloud Storage location for the input content. |
| `inlineSource` | GoogleCloudDiscoveryengineV1betaImportUserEventsRequestInlineSource | The Inline source for the input content for UserEvents. |

### `GoogleCloudDiscoveryengineV1betaImportUserEventsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `userEvents` | `array<GoogleCloudDiscoveryengineV1betaUserEvent>` | Required. A list of user events to import. Recommended max of 10k items. |

### `GoogleCloudDiscoveryengineV1betaImportUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1betaImportErrorConfig | Echoes the destination for the complete errors if this field was set in the request. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `joinedEventsCount` | string (int64) | Count of user events imported with complete existing Documents. |
| `unjoinedEventsCount` | string (int64) | Count of user events imported, but with Document information not found in the existing Branch. |

### `GoogleCloudDiscoveryengineV1betaInterval` fields

| Field | Type | Description |
|---|---|---|
| `exclusiveMaximum` | number (double) | Exclusive upper bound. |
| `exclusiveMinimum` | number (double) | Exclusive lower bound. |
| `maximum` | number (double) | Inclusive upper bound. |
| `minimum` | number (double) | Inclusive lower bound. |

### `GoogleCloudDiscoveryengineV1betaLanguageInfo` fields

| Field | Type | Description |
|---|---|---|
| `language` | string | Output only. Language part of normalized_language_code. E.g.: `en-US` -> `en`, `zh-Hans-HK` -> `zh`, `en` -> `en`. |
| `languageCode` | string | The language code for the DataStore. |
| `normalizedLanguageCode` | string | Output only. This is the normalized form of language_code. E.g.: language_code of `en-GB`, `en_GB`, `en-UK` or `en-gb` will have normalized_language_code of `en-GB`. |
| `region` | string | Output only. Region part of normalized_language_code, if present. E.g.: `en-US` -> `US`, `zh-Hans-HK` -> `HK`, `en` -> an empty string (see Notes). |

### `GoogleCloudDiscoveryengineV1betaLicenseConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoRenew` | boolean | Optional. Whether the license config should be auto renewed when it reaches the end date. |
| `earlyTerminated` | boolean | Output only. Indication of whether the subscription is terminated earlier than the expiration date. |
| `earlyTerminationDate` | GoogleTypeDate | Output only. The date when the subscription is terminated earlier than the expiration date. |
| `endDate` | GoogleTypeDate | Optional. The planed end date. |
| `freeTrial` | boolean | Optional. Whether the license config is for free trial. |
| `geminiBundle` | boolean | Output only. Whether the license config is for Gemini bundle. |
| `lastUserUpdateTime` | string (google-datetime) | Optional. Timestamp of the most recent user-initiated update (seat count change or subscription term change). Unlike `update_time`, this field is only stamped when a customer explicitly updates the license (e.g. via the UI), and is not touched by system-driven writes (subscription pipeline, BALC propagation, etc.). |
| `licenseCount` | string (int64) | Required. Number of licenses purchased. |
| `name` | string | Immutable. Identifier. The fully qualified resource name of the license config. Format: `projects/{project}/locations/{location}/licenseConfigs/{license_config}` |
| `startDate` | GoogleTypeDate | Required. The start date. |
| `state` | string enum | Output only. The state of the license config. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `EXPIRED`, `NOT_STARTED`, `WITHDRAWN`, `DEACTIVATING`. |
| `subscriptionTerm` | string enum | Required. Subscription term. Values: `SUBSCRIPTION_TERM_UNSPECIFIED`, `SUBSCRIPTION_TERM_ONE_MONTH`, `SUBSCRIPTION_TERM_ONE_YEAR`, `SUBSCRIPTION_TERM_THREE_YEARS`, `SUBSCRIPTION_TERM_CUSTOM`. |
| `subscriptionTier` | string enum | Required. Subscription tier information for the license config. Values: `SUBSCRIPTION_TIER_UNSPECIFIED`, `SUBSCRIPTION_TIER_SEARCH`, `SUBSCRIPTION_TIER_SEARCH_AND_ASSISTANT`, `SUBSCRIPTION_TIER_NOTEBOOK_LM`, `SUBSCRIPTION_TIER_FRONTLINE_WORKER`, `SUBSCRIPTION_TIER_AGENTSPACE_STARTER`, `SUBSCRIPTION_TIER_AGENTSPACE_BUSINESS`, `SUBSCRIPTION_TIER_ENTERPRISE`, `SUBSCRIPTION_TIER_ENTERPRISE_EMERGING`, `SUBSCRIPTION_TIER_EDU`, `SUBSCRIPTION_TIER_EDU_PRO`, `SUBSCRIPTION_TIER_EDU_EMERGING`, `SUBSCRIPTION_TIER_EDU_PRO_EMERGING`, `SUBSCRIPTION_TIER_FRONTLINE_STARTER`, `SUBSCRIPTION_TIER_CONSUMPTION_ONLY`, `SUBSCRIPTION_TIER_EDU_GOV_EMERGING`. |

### `GoogleCloudDiscoveryengineV1betaLicenseConfigUsageStats` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfig` | string | Required. The LicenseConfig name. |
| `usedLicenseCount` | string (int64) | Required. The number of licenses used. |

### `GoogleCloudDiscoveryengineV1betaListAssistantsResponse` fields

| Field | Type | Description |
|---|---|---|
| `assistants` | `array<GoogleCloudDiscoveryengineV1betaAssistant>` | All the customer's Assistants. |
| `nextPageToken` | string | A token that can be sent as ListAssistantsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1betaListCmekConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `cmekConfigs` | `array<GoogleCloudDiscoveryengineV1betaCmekConfig>` | All the customer's CmekConfigs. |

### `GoogleCloudDiscoveryengineV1betaListControlsResponse` fields

| Field | Type | Description |
|---|---|---|
| `controls` | `array<GoogleCloudDiscoveryengineV1betaControl>` | All the Controls for a given data store. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudDiscoveryengineV1betaListConversationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `conversations` | `array<GoogleCloudDiscoveryengineV1betaConversation>` | All the Conversations for a given data store. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudDiscoveryengineV1betaListCustomModelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `models` | `array<GoogleCloudDiscoveryengineV1betaCustomTuningModel>` | List of custom tuning models. |

### `GoogleCloudDiscoveryengineV1betaListDataStoresResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataStores` | `array<GoogleCloudDiscoveryengineV1betaDataStore>` | All the customer's DataStores. |
| `nextPageToken` | string | A token that can be sent as ListDataStoresRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1betaListDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDiscoveryengineV1betaDocument>` | The Documents. |
| `nextPageToken` | string | A token that can be sent as ListDocumentsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1betaListEnginesResponse` fields

| Field | Type | Description |
|---|---|---|
| `engines` | `array<GoogleCloudDiscoveryengineV1betaEngine>` | All the customer's Engines. |
| `nextPageToken` | string | Not supported. |

### `GoogleCloudDiscoveryengineV1betaListEvaluationResultsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluationResults` | `array<GoogleCloudDiscoveryengineV1betaListEvaluationResultsResponseEvaluationResult>` | The evaluation results for the SampleQuerys. |
| `nextPageToken` | string | A token that can be sent as ListEvaluationResultsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1betaListEvaluationResultsResponseEvaluationResult` fields

| Field | Type | Description |
|---|---|---|
| `qualityMetrics` | GoogleCloudDiscoveryengineV1betaQualityMetrics | Output only. The metrics produced by the evaluation, for a given SampleQuery. |
| `sampleQuery` | GoogleCloudDiscoveryengineV1betaSampleQuery | Output only. The SampleQuery that was evaluated. |

### `GoogleCloudDiscoveryengineV1betaListEvaluationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluations` | `array<GoogleCloudDiscoveryengineV1betaEvaluation>` | The Evaluations. |
| `nextPageToken` | string | A token that can be sent as ListEvaluationsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1betaListIdentityMappingStoresResponse` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingStores` | `array<GoogleCloudDiscoveryengineV1betaIdentityMappingStore>` | The Identity Mapping Stores. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1betaListIdentityMappingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingEntries` | `array<GoogleCloudDiscoveryengineV1betaIdentityMappingEntry>` | The Identity Mapping Entries. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1betaListLicenseConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfigs` | `array<GoogleCloudDiscoveryengineV1betaLicenseConfig>` | All the customer's LicenseConfigs. |
| `nextPageToken` | string | Not supported. |

### `GoogleCloudDiscoveryengineV1betaListLicenseConfigsUsageStatsResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfigUsageStats` | `array<GoogleCloudDiscoveryengineV1betaLicenseConfigUsageStats>` | All the customer's LicenseConfigUsageStats. |

### `GoogleCloudDiscoveryengineV1betaListSampleQueriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListSampleQueriesRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `sampleQueries` | `array<GoogleCloudDiscoveryengineV1betaSampleQuery>` | The SampleQuerys. |

### `GoogleCloudDiscoveryengineV1betaListSampleQuerySetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListSampleQuerySetsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `sampleQuerySets` | `array<GoogleCloudDiscoveryengineV1betaSampleQuerySet>` | The SampleQuerySets. |

### `GoogleCloudDiscoveryengineV1betaListSchemasResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListSchemasRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `schemas` | `array<GoogleCloudDiscoveryengineV1betaSchema>` | The Schemas. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Replaced links: the Discovery descriptions of these fields link Cloud Retail API guides (https://cloud.google.com/retail/docs/boosting#boost and https://cloud.google.com/retail/docs/filter-and-order), which describe the Retail API (Vertex AI Search for commerce); this page points to the Agent Search guides of this skill instead. Check the boost, order and filter syntax there before you build a request.
- Corrected from the Discovery document: the `suggestions` field of `ImportCompletionSuggestionsRequest.InlineSource` reads "A list of all denylist entries to import.", the text of `ImportSuggestionDenyListEntriesRequest.InlineSource.entries`; its items are `CompletionSuggestion`, so this page writes completion suggestions (deny list entries are imported with `ImportSuggestionDenyListEntriesRequest`).
- Corrected from the Discovery document: the `projectId` field of the `FirestoreSource` schemas (v1, v1alpha and v1beta) reads "The project ID that the Cloud SQL source is in", the text of `CloudSqlSource.projectId`; this page writes "the Firestore source", the source that `FirestoreSource` describes.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Corrected from the Discovery document: the `name` field of the `Control` schemas (v1, v1beta and v1alpha) reads "Immutable. Fully qualified name `projects/*/locations/global/dataStore/*/controls/*`"; the `controls` routes of the same documents are `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/controls/{controlsId}`, `.../collections/{collectionsId}/dataStores/{dataStoresId}/controls/{controlsId}` and `.../collections/{collectionsId}/engines/{enginesId}/controls/{controlsId}` (their `flatPath`), with the plural `dataStores`, so the table writes `dataStores` and lists the other two forms; the schema names `locations/global` while the routes have a variable location (`locations/{locationsId}`), which shows the URL syntax only, not which locations the service accepts, so the table keeps `global` and states the difference.
- Corrected from the Discovery document: the `name` field of the `Conversation` schemas (v1, v1beta and v1alpha) gives the first format as `projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*`; the route `discoveryengine.projects.locations.collections.dataStores.conversations.patch` takes `.../collections/{collection}/dataStores/*/conversations/*` (its path pattern is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/conversations/[^/]+$`), so the table writes the plural `dataStores`; the same schema writes `locations/global` in both collection formats, while that pattern and the `flatPath` of `discoveryengine.projects.locations.collections.engines.conversations.patch` (`projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/conversations/{conversationsId}`) take any location, which shows the URL syntax only, not which locations the service accepts, so the table keeps `global` and states the difference; conversations are also named without `collections/` (`projects/{project}/locations/{location}/dataStores/*/conversations/*`, the `flatPath` of `discoveryengine.projects.locations.dataStores.conversations.patch`).
- Source inconsistency: the `mimeType` description of `DocumentContent` says "only native PDFs are supported for now", while the parse and chunk guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/parse-chunk-documents, see `parse-chunk-documents.md`) says "For scanned PDFs and PDFs where the text is part of an image, ... the OCR parser for PDFs can be good choice" and "If you have complex non-searchable PDFs, such as scanned PDFs with complicated hierarchy or tables, ... Google recommends layout parser instead of the OCR parser"; the same guide says "The layout parser is available only when using document chunking for RAG." and, for an existing data store, "The **Document chunking** settings can't be changed. If the data store doesn't have document chunking enabled, then you can't choose the layout parser."; for a scanned PDF, set one of those parsers in the data store's document processing config and check the result.
- Added to the Discovery description: the `FULL` value of `reconciliationMode` is described as "Calculates diff and replaces the entire document dataset. Existing documents may be deleted if they are not present in the source location." (its `enumDescriptions` entry); the table repeats this where `autoGenerateIds` recommends `FULL` and in the `reconciliationMode` row, because an import of only new or changed documents in `FULL` mode can delete the others.
- Corrected from the Discovery document: the `gcsSource` description of `ImportSuggestionDenyListEntriesRequest` names the field `gcs_source.schema`, but `GcsSource` has no `schema` field; its fields are `dataSchema` and `inputUris` (proto `data_schema`), so the table writes `gcsSource.dataSchema`.
- Corrected from the Discovery document: the `Engine.name` descriptions give the ID pattern as `/a-z0-9*/`, with the brackets dropped; google/cloud/discoveryengine/v1/engine.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/engine.proto) reads `/[a-z0-9][a-z0-9-_]*/`: a lowercase letter or digit, then lowercase letters, digits, `-` or `_`, 1 to 63 characters in all.
- Source inconsistency: the `filter` description of the boost actions says "Required." and "If no filter is provided all products will be boosted (No-op)."; the serving controls guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/configure-serving-controls, see `configure-serving-controls.md`) says "If this field is empty, then the boost is applied to all documents in the data store." and "If you don't specify a filter, then the boost is applied to all documents in the data store."; so an empty string boosts every document; the guide also says that an unspecified filter does, but the Discovery text marks the field `Required.`, so whether REST accepts a request that omits the key is unconfirmed (send an empty string to boost all documents).
- Corrected from the Discovery document: the `instanceName` description of `ThirdPartyOauthConfig` gives the examples `-my` and `https://-my.sharepoint.com`, with the tenant name dropped (`-my` is not a valid host label); google/cloud/discoveryengine/v1beta/data_store.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/data_store.proto) gives the same examples with a sample tenant name in front of `-my`; this page writes the tenant as the placeholder `YOUR_TENANT`, to be replaced with your SharePoint tenant name.
- Corrected from the Discovery document: the freshness `attributeValue` descriptions (boost control points) read "The value must be formatted as an XSD `dayTimeDuration` value (a restricted subset of an ISO 8601 duration value). The pattern for this is: `nDnM]`."; the bracketed parts of the pattern were dropped, and google/cloud/discoveryengine/v1beta/control.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/control.proto) and google/cloud/discoveryengine/v1beta/search_service.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto), googleapis commit 56eddd2, read "The pattern for this is: `[nD][T[nH][nM][nS]]`.". The XSD wording does not match the pattern: the lexical form of the XSD `dayTimeDuration` type (https://www.w3.org/TR/xmlschema11-2/#dayTimeDuration) requires a leading `P`, while the pattern, the examples of some of the same descriptions (`5D`, `3DT12H30M`, `T24H`) and the boost search results guide (`2DT12H`, https://docs.cloud.google.com/generative-ai-app-builder/docs/boost-search-results, see `boost-search-results.md`) have none, so this page states the product notation; neither source says whether the API also accepts the `P` form.
- Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:'ANY("king kong")'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\"persona_A\")"` on that page).
- Clarified from the Discovery document: the `region` description of the language info ends "`en` -> ``." with an empty code span, as does the comment in google/cloud/discoveryengine/v1beta/data_store.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/data_store.proto); for a tag with no region, `region` holds the empty string (the proto3 default for `string`), and under the proto3 JSON mapping a field with its default value may be left out of the response.
- Corrected from the Discovery document: the `dialogflowAgentToLink` (`ChatEngineConfig`) and `dialogflowAgent` (`ChatEngineMetadata`) descriptions give the format `projects//locations//agents/`, with the placeholders dropped; in google/cloud/discoveryengine/v1/engine.proto (and the v1beta and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/engine.proto) both comments read "Format: `projects/<Project ID>/locations/<Location ID>/agents/<Agent ID>`.", which this page shows.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDiscoveryengineV1betaControlBoostAction.boost` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1betaCustomTuningModel.createTime` (v1beta) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1betaDocumentProcessingConfigParsingConfigOcrParsingConfig.enhancedDocumentElements` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "To use the additional enhanced document elements processing, please switch to `layout_parsing_config`." REST JSON field name of the replacement: `layoutParsingConfig` (`layout_parsing_config` in the description), a field of the enclosing `ParsingConfig` beside `ocrParsingConfig`, not a field of this message.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 2/12)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataSegment`

- Grounding information for a segment of the text.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataVisualSegment`

- Grounding information for a visual segment.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistantToolInfo`

- Information to identify a tool.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AssistantToolList`

- The enabled tools on a connector
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1BAPConfig`

- The configuration for the BAP connector.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1BAPConfigToolspecOverride`

- Customer-facing view of the admin-curated toolspec for a BAP connection. Holds the (simplified) per-tool definitions surfaced to and editable by the admin in the Discovery Engine UI. Mirrors the shape of the backend `google.cloud.connectorexecution.v1.ToolspecOverride` message, but is intentionally kept as a separate public type so the Discovery Engine API surface can evolve independently of the fed-API surface (AIP-215). Handlers convert between the two via internal helpers (an internal build target; see Notes).
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1BatchCreateTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.BatchCreateTargetSites operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1BatchCreateTargetSitesRequest`

- Request message for SiteSearchEngineService.BatchCreateTargetSites method.
- Version: v1

### `GoogleCloudDiscoveryengineV1BatchCreateTargetSitesResponse`

- Response message for SiteSearchEngineService.BatchCreateTargetSites method.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1BatchGetDocumentsMetadataResponse`

- Response message for DocumentService.BatchGetDocumentsMetadata method.
- Version: v1

### `GoogleCloudDiscoveryengineV1BatchGetDocumentsMetadataResponseDocumentMetadata`

- The metadata of a Document.
- Version: v1

### `GoogleCloudDiscoveryengineV1BatchGetDocumentsMetadataResponseDocumentMetadataMatcherValue`

- The value of the matcher that was used to match the Document.
- Version: v1

### `GoogleCloudDiscoveryengineV1BatchUpdateUserLicensesMetadata`

- Metadata related to the progress of the UserLicenseService.BatchUpdateUserLicenses operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1BatchUpdateUserLicensesRequest`

- Request message for UserLicenseService.BatchUpdateUserLicenses method.
- Version: v1

### `GoogleCloudDiscoveryengineV1BatchUpdateUserLicensesRequestInlineSource`

- The inline source for the input config for BatchUpdateUserLicenses method.
- Version: v1

### `GoogleCloudDiscoveryengineV1BatchUpdateUserLicensesResponse`

- Response message for UserLicenseService.BatchUpdateUserLicenses method.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1BatchVerifyTargetSitesRequest`

- Request message for SiteSearchEngineService.BatchVerifyTargetSites method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1BigQuerySource`

- BigQuery source import data from.
- Version: v1

### `GoogleCloudDiscoveryengineV1BigtableOptions`

- The Bigtable Options object that contains information to support the import.
- Version: v1

### `GoogleCloudDiscoveryengineV1BigtableOptionsBigtableColumn`

- The column of the Bigtable.
- Version: v1

### `GoogleCloudDiscoveryengineV1BigtableOptionsBigtableColumnFamily`

- The column family of the Bigtable.
- Version: v1

### `GoogleCloudDiscoveryengineV1BigtableSource`

- The Cloud Bigtable source for importing data.
- Version: v1

### `GoogleCloudDiscoveryengineV1CheckGroundingRequest`

- Request message for GroundedGenerationService.CheckGrounding method.
- Version: v1

### `GoogleCloudDiscoveryengineV1CheckGroundingResponse`

- Response message for the GroundedGenerationService.CheckGrounding method.
- Version: v1

### `GoogleCloudDiscoveryengineV1CheckGroundingResponseCheckGroundingFactChunk`

- Fact chunk for grounding check.
- Version: v1

### `GoogleCloudDiscoveryengineV1CheckGroundingResponseClaim`

- Text and citation info for a claim in the answer candidate.
- Version: v1

### `GoogleCloudDiscoveryengineV1CheckGroundingSpec`

- Specification for the grounding check.
- Version: v1

### `GoogleCloudDiscoveryengineV1Chunk`

- Chunk captures all raw metadata information of items to be recommended or searched in the chunk mode.
- Version: v1

### `GoogleCloudDiscoveryengineV1ChunkAnnotationMetadata`

- The annotation metadata includes structured content in the current chunk.
- Version: v1

### `GoogleCloudDiscoveryengineV1ChunkChunkMetadata`

- Metadata of the current chunk. This field is only populated on SearchService.Search API.
- Version: v1

### `GoogleCloudDiscoveryengineV1ChunkDocumentMetadata`

- Document metadata contains the information of the document of the current chunk.
- Version: v1

### `GoogleCloudDiscoveryengineV1ChunkPageSpan`

- Page span of the chunk.
- Version: v1

### `GoogleCloudDiscoveryengineV1ChunkStructuredContent`

- The structured content information.
- Version: v1

### `GoogleCloudDiscoveryengineV1Citation`

- Source attributions for content.
- Version: v1

### `GoogleCloudDiscoveryengineV1CitationMetadata`

- A collection of source attributions for a piece of content.
- Version: v1

### `GoogleCloudDiscoveryengineV1CliConfig`

- The configuration for the CLI execution based connectors.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1CloudSqlSource`

- Cloud SQL source import data from.
- Version: v1

### `GoogleCloudDiscoveryengineV1CmekConfig`

- Configurations used to enable CMEK data encryption with Cloud KMS keys.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1Collection`

- Collection is a container for configuring resources and access to a set of DataStores.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1CompleteQueryResponse`

- Response message for CompletionService.CompleteQuery method.
- Version: v1

### `GoogleCloudDiscoveryengineV1CompleteQueryResponseQuerySuggestion`

- Suggestions as search queries.
- Version: v1

### `GoogleCloudDiscoveryengineV1CompletionInfo`

- Detailed completion information including completion attribution token and clicked completion info.
- Version: v1

### `GoogleCloudDiscoveryengineV1CompletionSuggestion`

- Autocomplete suggestions that are imported from Customer.
- Version: v1

### `GoogleCloudDiscoveryengineV1Condition`

- Defines circumstances to be checked before allowing a behavior
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ConditionQueryTerm`

- Matcher for search request query
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ConditionTimeRange`

- Used for time-dependent conditions.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1Control`

- Defines a conditioned behavior to employ during serving. Must be attached to a ServingConfig to be considered at serving time. Permitted actions dependent on `SolutionType`.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ControlBoostAction`

- Adjusts order of products in returned list.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ControlBoostActionInterpolationBoostSpec`

- Specification for custom ranking based on customer specified attribute value. It provides more controls for customized ranking than the simple (condition, boost) combination above.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ControlBoostActionInterpolationBoostSpecControlPoint`

- The control points used to define the curve. The curve defined through these control points can only be monotonically increasing or decreasing(constant values are acceptable).
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ControlFilterAction`

- Specified which products may be included in results. Uses same filter as boost.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ControlOnewaySynonymsAction`

- Creates a one-way mapping of terms in search query to synonyms. The specified synonyms will act as synonyms for each of the specified search terms. The search terms will not act as synonyms for each other. Example: Query with "shoes" will also be considered as query with "running shoes", but query with "running shoes" will not be considered as query with "shoes".
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ControlPromoteAction`

- Promote certain links based on some trigger queries. Example: Promote shoe store link when searching for `shoe` keyword. The link can be outside of associated data store.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ControlRedirectAction`

- Redirects a shopper to the provided URI.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ControlSynonymsAction`

- Creates a set of terms that will act as synonyms of one another. Example: "happy" will also be considered as "glad", "glad" will also be considered as "happy".
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1Conversation`

- External conversation proto definition.
- Version: v1

### `GoogleCloudDiscoveryengineV1ConversationContext`

- Defines context of the conversation
- Version: v1

### `GoogleCloudDiscoveryengineV1ConversationMessage`

- Defines a conversation message.
- Version: v1

### `GoogleCloudDiscoveryengineV1ConverseConversationRequest`

- Request message for ConversationalSearchService.ConverseConversation method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ConverseConversationResponse`

- Response message for ConversationalSearchService.ConverseConversation method.
- Version: v1

### `GoogleCloudDiscoveryengineV1CreateDataStoreMetadata`

- Metadata related to the progress of the DataStoreService.CreateDataStore operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1CreateEngineMetadata`

- Metadata related to the progress of the EngineService.CreateEngine operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1CreateSchemaMetadata`

- Metadata for Create Schema LRO.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1CreateSitemapMetadata`

- Metadata related to the progress of the SiteSearchEngineService.CreateSitemap operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1CreateTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.CreateTargetSite operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1CreateTargetSiteRequest`

- Request message for SiteSearchEngineService.CreateTargetSite method.
- Version: v1

### `GoogleCloudDiscoveryengineV1CustomAttribute`

- A custom attribute that is not explicitly modeled in a resource, e.g. UserEvent.
- Version: v1

### `GoogleCloudDiscoveryengineV1CustomTuningModel`

- Metadata that describes a custom tuned model.
- Version: v1

### `GoogleCloudDiscoveryengineV1DataConnector`

- Manages the connection to external data sources for all data stores grouped under a Collection. It's a singleton resource of Collection. The initialization is only supported through DataConnectorService.SetUpDataConnector method, which will create a new Collection and initialize its DataConnector.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataConnectorConnectorMetadata`

- User-facing metadata for the connector, shown on the connector detail page (title, description, short_description, author, note).
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataConnectorEndUserConfig`

- Any params and credentials used specifically for EUA connectors.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataConnectorFederatedConfig`

- Any params and credentials used specifically for hybrid connectors supporting FEDERATED mode.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataConnectorRealtimeSyncConfig`

- The configuration for realtime sync to store additional params for realtime sync.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataConnectorRealtimeSyncConfigStreamingError`

- Streaming error details.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataConnectorSourceEntity`

- Represents an entity in the data source. For example, the `Account` object in Salesforce.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataProtectionPolicy`

- Contains the data protection policy config for a DataStore or a connector.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataProtectionPolicySensitiveDataProtectionPolicy`

- Specifies a Sensitive Data Protection (https://cloud.google.com/sensitive-data-protection/docs/sensitive-data-protection-overview) policy.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataStore`

- DataStore captures global settings and configs at the DataStore level.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataStoreBillingEstimation`

- Estimation of data size per data store.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfig`

- Stores information for federated search.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigAlloyDbConfig`

- Stores information for connecting to AlloyDB.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigAlloyDbConfigAlloyDbAiNaturalLanguageConfig`

- Configuration for AlloyDB AI Natural Language.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigAlloyDbConfigAlloyDbConnectionConfig`

- Configuration for connecting to AlloyDB.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigNotebooklmConfig`

- Config for connecting to NotebookLM Enterprise.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigThirdPartyOauthConfig`

- Stores information for third party applicationOAuth.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DataStoreServingConfigDataStore`

- Stores information regarding the serving configurations at DataStore level.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DeleteCmekConfigMetadata`

- Metadata related to the progress of the CmekConfigService.DeleteCmekConfig operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DeleteCollectionMetadata`

- Metadata related to the progress of the CollectionService.UpdateCollection operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DeleteDataStoreMetadata`

- Metadata related to the progress of the DataStoreService.DeleteDataStore operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DeleteEngineMetadata`

- Metadata related to the progress of the EngineService.DeleteEngine operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DeleteIdentityMappingStoreMetadata`

- Metadata related to the progress of the IdentityMappingStoreService.DeleteIdentityMappingStore operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DeleteSchemaMetadata`

- Metadata for DeleteSchema LRO.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DeleteSitemapMetadata`

- Metadata related to the progress of the SiteSearchEngineService.DeleteSitemap operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DeleteTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.DeleteTargetSite operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DestinationConfig`

- Defines target endpoints used to connect to third-party sources.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DestinationConfigDestination`

- Defines a target endpoint
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DisableAdvancedSiteSearchMetadata`

- Metadata related to the progress of the SiteSearchEngineService.DisableAdvancedSiteSearch operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DisableAdvancedSiteSearchRequest`

- Request message for SiteSearchEngineService.DisableAdvancedSiteSearch method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1DisableAdvancedSiteSearchResponse`

- Response message for SiteSearchEngineService.DisableAdvancedSiteSearch method.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1DistributeLicenseConfigRequest`

- Request message for LicenseConfigService.DistributeLicenseConfig method.
- Version: v1

### `GoogleCloudDiscoveryengineV1DistributeLicenseConfigResponse`

- Response message for LicenseConfigService.DistributeLicenseConfig method.
- Version: v1

### `GoogleCloudDiscoveryengineV1Document`

- Document captures all raw metadata information of items to be recommended or searched.
- Version: v1

### `GoogleCloudDiscoveryengineV1DocumentAclInfo`

- ACL Information of the Document.
- Version: v1

### `GoogleCloudDiscoveryengineV1DocumentAclInfoAccessRestriction`

- AclRestriction to model complex inheritance restrictions. Example: Modeling a "Both Permit" inheritance, where to access a child document, user needs to have access to parent document. Document Hierarchy - Space_S --> Page_P. Readers: Space_S: group_1, user_1 Page_P: group_2, group_3, user_2 Space_S ACL Restriction - { "acl_info": { "readers": \[ { "principals": \[ { "group_id": "group_1" }, { "user_id": "user_1" } \] } \] } } Page_P ACL Restriction. { "acl_info": { "readers": \[ { "principals": \[ { "group_id": "group_2" }, { "group_id": "group_3" }, { "user_id": "user_2" } \], }, { "principals": \[ { "group_id": "group_1" }, { "user_id": "user_1" } \], } \] } }
- Version: v1

### `GoogleCloudDiscoveryengineV1DocumentContent`

- Unstructured data linked to this document.
- Version: v1

### `GoogleCloudDiscoveryengineV1DocumentIndexStatus`

- Index status of the document.
- Version: v1

### `GoogleCloudDiscoveryengineV1DocumentInfo`

- Detailed document information associated with a user event.
- Version: v1

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfig`

- A singleton resource of DataStore. If it's empty when DataStore is created and DataStore is set to DataStore.ContentConfig.CONTENT_REQUIRED, the default parser will default to digital parser.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfigChunkingConfig`

- Configuration for chunking config.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfigChunkingConfigLayoutBasedChunkingConfig`

- Configuration for the layout based chunking.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfig`

- Related configurations applied to a specific type of document parser.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfigDigitalParsingConfig`

- The digital parsing configurations for documents.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfigLayoutParsingConfig`

- The layout parsing configurations for documents.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfigOcrParsingConfig`

- The OCR parsing configurations for documents.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1DoubleList`

- Double list.
- Version: v1

### `GoogleCloudDiscoveryengineV1DynamicTool`

- Configuration for dynamic tools.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EnableAdvancedSiteSearchMetadata`

- Metadata related to the progress of the SiteSearchEngineService.EnableAdvancedSiteSearch operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EnableAdvancedSiteSearchRequest`

- Request message for SiteSearchEngineService.EnableAdvancedSiteSearch method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1EnableAdvancedSiteSearchResponse`

- Response message for SiteSearchEngineService.EnableAdvancedSiteSearch method.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1Engine`

- Metadata that describes the training and serving parameters of an Engine.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineChatEngineConfig`

- Configurations for a Chat Engine.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineChatEngineConfigAgentCreationConfig`

- Configurations for generating a Dialogflow agent. Note that these configurations are one-time consumed by and passed to Dialogflow service. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineChatEngineMetadata`

- Additional information of a Chat Engine. Fields in this message are output only.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineCommonConfig`

- Common configurations for an Engine.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineFeaturePolicy`

- Restricts which users may use a feature that is turned on in `features`.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineFeaturePolicyMember`

- A user or group the policy refers to.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineKnowledgeGraphConfig`

- Configuration message for the Knowledge Graph.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineKnowledgeGraphConfigFeatureConfig`

- Feature config for the Knowledge Graph.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfig`

- Additional config specs for a Media Recommendation engine.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigEngineFeaturesConfig`

- More feature configs of the selected engine type.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigMostPopularFeatureConfig`

- Feature configurations that are required for creating a Most Popular engine.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigOptimizationObjectiveConfig`

- Custom threshold for `cvr` optimization_objective.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigRecommendedForYouFeatureConfig`

- Additional feature configurations for creating a `recommended-for-you` engine.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1EngineSearchEngineConfig`

- Configurations for a Search Engine.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1FactChunk`

- Fact Chunk.
- Version: v1

### `GoogleCloudDiscoveryengineV1Feedback`

- Information about the user feedback. This information will be used for logging and metrics purpose.
- Version: v1

### `GoogleCloudDiscoveryengineV1FeedbackConversationInfo`

- The conversation information such as the question index and session name.
- Version: v1

### `GoogleCloudDiscoveryengineV1FeedbackModelArmorDisputeInfo`

- Information submitted when a user disputes a Model Armor `BLOCK` or `FLAG` verdict.
- Version: v1

### `GoogleCloudDiscoveryengineV1FetchDomainVerificationStatusResponse`

- Response message for SiteSearchEngineService.FetchDomainVerificationStatus method.
- Version: v1

### `GoogleCloudDiscoveryengineV1FetchSitemapsResponse`

- Response message for SiteSearchEngineService.FetchSitemaps method.
- Version: v1

### `GoogleCloudDiscoveryengineV1FetchSitemapsResponseSitemapMetadata`

- Contains a Sitemap and its metadata.
- Version: v1

### `GoogleCloudDiscoveryengineV1FhirStoreSource`

- Cloud FhirStore source import data from.
- Version: v1

### Shape of `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataSegment`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "endIndex": "string (int64)",
  "groundingScore": "number (float)",
  "referenceIndices": "array<integer (int32)>",
  "startIndex": "string (int64)",
  "text": "string"
}
```

### Example `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataSegment` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "endIndex": "0",
  "groundingScore": 0,
  "referenceIndices": [],
  "startIndex": "0",
  "text": ""
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataSegment` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | End of the segment, exclusive. |
| `groundingScore` | number (float) | Score for the segment. |
| `referenceIndices` | `array<integer (int32)>` | References for the segment. |
| `startIndex` | string (int64) | Zero-based index indicating the start of the segment, measured in bytes of a UTF-8 string (i.e. characters encoded on multiple bytes have a length of more than one). |
| `text` | string | The text segment itself. |

### `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataVisualSegment` fields

| Field | Type | Description |
|---|---|---|
| `contentId` | string | The content id of the visual segment. In order to display the citation of the visual element, this content_id needs to match with the `grounded_content.content_metadata.content_id` field. |
| `referenceIndices` | `array<integer (int32)>` | References for the visual segment. |

### `GoogleCloudDiscoveryengineV1AssistantToolInfo` fields

| Field | Type | Description |
|---|---|---|
| `toolDisplayName` | string | The display name of the tool. |
| `toolName` | string | The name of the tool as defined by DataConnectorService.QueryAvailableActions. Note: it's using `action` in the DataConnectorService apis, but they are the same as the `tool` here. |

### `GoogleCloudDiscoveryengineV1AssistantToolList` fields

| Field | Type | Description |
|---|---|---|
| `toolInfo` | `array<GoogleCloudDiscoveryengineV1AssistantToolInfo>` | The list of tools with corresponding tool information. |

### `GoogleCloudDiscoveryengineV1BAPConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabledActions` | `array<string>` | Optional. The actions enabled on the associated BAP connection. |
| `supportedConnectorModes` | `array<string enum>` | Required. The supported connector modes for the associated BAP connection. Values: `CONNECTOR_MODE_UNSPECIFIED`, `DATA_INGESTION`, `ACTIONS`, `END_USER_AUTHENTICATION`. |
| `toolspecOverride` | GoogleCloudDiscoveryengineV1BAPConfigToolspecOverride | Optional. Custom toolspec overrides for this connection. For Enterprise BAP connectors that support admin-curated tool definitions, this holds the (simplified) per-tool overrides. On Get, populated by the server by merging persisted overrides with live runtime tool definitions and trimming the result for UI consumption. On Update, the supplied value replaces the persisted overrides after server-side validation and merging: the `base_version` field MUST match the server's current base toolspec version (otherwise the request is rejected with a user-facing error directing the admin to re-download the latest tools first). |

### `GoogleCloudDiscoveryengineV1BAPConfigToolspecOverride` fields

| Field | Type | Description |
|---|---|---|
| `baseVersion` | string | Required. Base toolspec version against which `tools` were authored. On Update, MUST match the server's current stable toolspec version for the connection; mismatch is rejected with a user-facing error directing the admin to re-download the latest tools first. |
| `tools` | `array<map<string, any>>` | Required. Tool definitions (one Struct per tool) that the admin has customised on top of the base toolspec returned by the fed API. REQUIRED because it is the only user-editable field in the modify API; the request must carry at least one tool. |

### `GoogleCloudDiscoveryengineV1BatchCreateTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1BatchCreateTargetSitesRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudDiscoveryengineV1CreateTargetSiteRequest>` | Required. The request message specifying the resources to create. A maximum of 20 TargetSites can be created in a batch. |

### `GoogleCloudDiscoveryengineV1BatchCreateTargetSitesResponse` fields

| Field | Type | Description |
|---|---|---|
| `targetSites` | `array<GoogleCloudDiscoveryengineV1TargetSite>` | TargetSites created. |

### `GoogleCloudDiscoveryengineV1BatchGetDocumentsMetadataResponse` fields

| Field | Type | Description |
|---|---|---|
| `documentsMetadata` | `array<GoogleCloudDiscoveryengineV1BatchGetDocumentsMetadataResponseDocumentMetadata>` | The metadata of the Documents. |

### `GoogleCloudDiscoveryengineV1BatchGetDocumentsMetadataResponseDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dataIngestionSource` | string | The data ingestion source of the Document. Allowed values are: \* `batch`: Data ingested via Batch API, e.g., ImportDocuments. \* `streaming` Data ingested via Streaming API, e.g., FHIR streaming. |
| `lastRefreshedTime` | string (google-datetime) | The timestamp of the last time the Document was last indexed. |
| `matcherValue` | GoogleCloudDiscoveryengineV1BatchGetDocumentsMetadataResponseDocumentMetadataMatcherValue | The value of the matcher that was used to match the Document. |
| `state` | string enum | The state of the document. Values: `STATE_UNSPECIFIED`, `INDEXED`, `NOT_IN_TARGET_SITE`, `NOT_IN_INDEX`. |

### `GoogleCloudDiscoveryengineV1BatchGetDocumentsMetadataResponseDocumentMetadataMatcherValue` fields

| Field | Type | Description |
|---|---|---|
| `fhirResource` | string | Format: projects/{project}/locations/{location}/datasets/{dataset}/fhirStores/{fhir_store}/fhir/{resource_type}/{fhir_resource_id} |
| `uri` | string | If match by URI, the URI of the Document. |

### `GoogleCloudDiscoveryengineV1BatchUpdateUserLicensesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of user licenses that failed to be updated. |
| `successCount` | string (int64) | Count of user licenses successfully updated. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1BatchUpdateUserLicensesRequest` fields

| Field | Type | Description |
|---|---|---|
| `deleteUnassignedUserLicenses` | boolean | Optional. If true, if user licenses removed associated license config, the user license will be deleted. By default which is false, the user license will be updated to unassigned state. |
| `inlineSource` | GoogleCloudDiscoveryengineV1BatchUpdateUserLicensesRequestInlineSource | The inline source for the input content for license assignment. |

### `GoogleCloudDiscoveryengineV1BatchUpdateUserLicensesRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `updateMask` | string (google-fieldmask) | Optional. The list of fields to update. |
| `userLicenses` | `array<GoogleCloudDiscoveryengineV1UserLicense>` | Required. A list of user licenses to update. Each user license must have a valid UserLicense.user_principal. |

### `GoogleCloudDiscoveryengineV1BatchUpdateUserLicensesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `userLicenses` | `array<GoogleCloudDiscoveryengineV1UserLicense>` | UserLicenses successfully updated. |

### `GoogleCloudDiscoveryengineV1BigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | The schema to use when parsing the data from the source. Supported values for user event imports: \* `user_event` (default): One UserEvent per row. Supported values for document imports: \* `document` (default): One Document format per row. Each document must have a valid Document.id and one of Document.json_data or Document.struct_data. \* `custom`: One custom data per row in arbitrary format that conforms to the defined Schema of the data store. This can only be used by the GENERIC Data Store vertical. |
| `datasetId` | string | Required. The BigQuery data set to copy the data from with a length limit of 1,024 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the BigQuery export to a specific Cloud Storage directory. |
| `partitionDate` | GoogleTypeDate | BigQuery time partitioned table's \_PARTITIONDATE in YYYY-MM-DD format. |
| `projectId` | string | The project ID or the project number that contains the BigQuery source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The BigQuery table to copy the data from with a length limit of 1,024 characters. |

### `GoogleCloudDiscoveryengineV1BigtableOptions` fields

| Field | Type | Description |
|---|---|---|
| `families` | `map<string, GoogleCloudDiscoveryengineV1BigtableOptionsBigtableColumnFamily>` | The mapping from family names to an object that contains column families level information for the given column family. If a family is not present in this map it will be ignored. |
| `keyFieldName` | string | The field name used for saving row key value in the document. The name has to match the pattern `[a-zA-Z0-9][a-zA-Z0-9-_]*` (restored from the source proto; see Notes). |

### `GoogleCloudDiscoveryengineV1BigtableOptionsBigtableColumn` fields

| Field | Type | Description |
|---|---|---|
| `encoding` | string enum | The encoding mode of the values when the type is not `STRING`. Acceptable encoding values are: \* `TEXT`: indicates values are alphanumeric text strings. \* `BINARY`: indicates values are encoded using `HBase Bytes.toBytes` family of functions. This can be overridden for a specific column by listing that column in `columns` and specifying an encoding for it. Values: `ENCODING_UNSPECIFIED`, `TEXT`, `BINARY`. |
| `fieldName` | string | The field name to use for this column in the document. The name has to match the pattern `[a-zA-Z0-9][a-zA-Z0-9-_]*` (restored from the source proto; see Notes). If not set, it is parsed from the qualifier bytes with best effort. However, due to different naming patterns, field name collisions could happen, where parsing behavior is undefined. |
| `qualifier` | string (byte) | Required. Qualifier of the column. If it cannot be decoded with utf-8, use a base-64 encoded string instead. |
| `type` | string enum | The type of values in this column family. The values are expected to be encoded using `HBase Bytes.toBytes` function when the encoding value is set to `BINARY`. Values: `TYPE_UNSPECIFIED`, `STRING`, `NUMBER`, `INTEGER`, `VAR_INTEGER`, `BIG_NUMERIC`, `BOOLEAN`, `JSON`. |

### `GoogleCloudDiscoveryengineV1BigtableOptionsBigtableColumnFamily` fields

| Field | Type | Description |
|---|---|---|
| `columns` | `array<GoogleCloudDiscoveryengineV1BigtableOptionsBigtableColumn>` | The list of objects that contains column level information for each column. If a column is not present in this list it will be ignored. |
| `encoding` | string enum | The encoding mode of the values when the type is not STRING. Acceptable encoding values are: \* `TEXT`: indicates values are alphanumeric text strings. \* `BINARY`: indicates values are encoded using `HBase Bytes.toBytes` family of functions. This can be overridden for a specific column by listing that column in `columns` and specifying an encoding for it. Values: `ENCODING_UNSPECIFIED`, `TEXT`, `BINARY`. |
| `fieldName` | string | The field name to use for this column family in the document. The name has to match the pattern `[a-zA-Z0-9][a-zA-Z0-9-_]*` (restored from the source proto; see Notes). If not set, it is parsed from the family name with best effort. However, due to different naming patterns, field name collisions could happen, where parsing behavior is undefined. |
| `type` | string enum | The type of values in this column family. The values are expected to be encoded using `HBase Bytes.toBytes` function when the encoding value is set to `BINARY`. Values: `TYPE_UNSPECIFIED`, `STRING`, `NUMBER`, `INTEGER`, `VAR_INTEGER`, `BIG_NUMERIC`, `BOOLEAN`, `JSON`. |

### `GoogleCloudDiscoveryengineV1BigtableSource` fields

| Field | Type | Description |
|---|---|---|
| `bigtableOptions` | GoogleCloudDiscoveryengineV1BigtableOptions | Required. Bigtable options that contains information needed when parsing data into typed structures. For example, column type annotations. |
| `instanceId` | string | Required. The instance ID of the Cloud Bigtable that needs to be imported. |
| `projectId` | string | The project ID that contains the Bigtable source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The table ID of the Cloud Bigtable that needs to be imported. |

### `GoogleCloudDiscoveryengineV1CheckGroundingRequest` fields

| Field | Type | Description |
|---|---|---|
| `answerCandidate` | string | Answer candidate to check. It can have a maximum length of 4096 tokens. |
| `facts` | `array<GoogleCloudDiscoveryengineV1GroundingFact>` | List of facts for the grounding check. We support up to 200 facts. |
| `groundingSpec` | GoogleCloudDiscoveryengineV1CheckGroundingSpec | Configuration of the grounding check. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |

### `GoogleCloudDiscoveryengineV1CheckGroundingResponse` fields

| Field | Type | Description |
|---|---|---|
| `citedChunks` | `array<GoogleCloudDiscoveryengineV1FactChunk>` | List of facts cited across all claims in the answer candidate. These are derived from the facts supplied in the request. |
| `citedFacts` | `array<GoogleCloudDiscoveryengineV1CheckGroundingResponseCheckGroundingFactChunk>` | List of facts cited across all claims in the answer candidate. These are derived from the facts supplied in the request. |
| `claims` | `array<GoogleCloudDiscoveryengineV1CheckGroundingResponseClaim>` | Claim texts and citation info across all claims in the answer candidate. |
| `supportScore` | number (float) | The support score for the input answer candidate. Higher the score, higher is the fraction of claims that are supported by the provided facts. This is always set when a response is returned. |

### `GoogleCloudDiscoveryengineV1CheckGroundingResponseCheckGroundingFactChunk` fields

| Field | Type | Description |
|---|---|---|
| `chunkText` | string | Text content of the fact chunk. Can be at most 10K characters long. |

### `GoogleCloudDiscoveryengineV1CheckGroundingResponseClaim` fields

| Field | Type | Description |
|---|---|---|
| `citationIndices` | `array<integer (int32)>` | A list of indices (into 'cited_chunks') specifying the citations associated with the claim. For instance \[1,3,4\] means that cited_chunks\[1\], cited_chunks\[3\], cited_chunks\[4\] are the facts cited supporting for the claim. A citation to a fact indicates that the claim is supported by the fact. |
| `claimText` | string | Text for the claim in the answer candidate. Always provided regardless of whether citations or anti-citations are found. |
| `endPos` | integer (int32) | Position indicating the end of the claim in the answer candidate, exclusive, in bytes. Note that this is not measured in characters and, therefore, must be rendered as such. For example, if the claim text contains non-ASCII characters, the start and end positions vary when measured in characters (programming-language-dependent) and when measured in bytes (programming-language-independent). |
| `groundingCheckRequired` | boolean | Indicates that this claim required grounding check. When the system decided this claim doesn't require attribution/grounding check, this field will be set to false. In that case, no grounding check was done for the claim and therefore citation_indices should not be returned. |
| `score` | number (double) | Confidence score for the claim in the answer candidate, in the range of \[0, 1\]. This is set only when `CheckGroundingRequest.grounding_spec.enable_claim_level_score` is true. |
| `startPos` | integer (int32) | Position indicating the start of the claim in the answer candidate, measured in bytes. Note that this is not measured in characters and, therefore, must be rendered in the user interface keeping in mind that some characters may take more than one byte. For example, if the claim text contains non-ASCII characters, the start and end positions vary when measured in characters (programming-language-dependent) and when measured in bytes (programming-language-independent). |

### `GoogleCloudDiscoveryengineV1CheckGroundingSpec` fields

| Field | Type | Description |
|---|---|---|
| `citationThreshold` | number (double) | The threshold (in \[0,1\]) used for determining whether a fact must be cited for a claim in the answer candidate. Choosing a higher threshold will lead to fewer but very strong citations, while choosing a lower threshold may lead to more but somewhat weaker citations. If unset, the threshold will default to 0.6. |
| `enableClaimLevelScore` | boolean | The control flag that enables claim-level grounding score in the response. |

### `GoogleCloudDiscoveryengineV1Chunk` fields

| Field | Type | Description |
|---|---|---|
| `annotationContents` | `array<string>` | Output only. Annotation contents if the current chunk contains annotations. |
| `annotationMetadata` | `array<GoogleCloudDiscoveryengineV1ChunkAnnotationMetadata>` | Output only. The annotation metadata includes structured content in the current chunk. |
| `chunkMetadata` | GoogleCloudDiscoveryengineV1ChunkChunkMetadata | Output only. Metadata of the current chunk. |
| `content` | string | Content is a string from a document (parsed content). |
| `dataUrls` | `array<string>` | Output only. Image Data URLs if the current chunk contains images. Data URLs are composed of four parts: a prefix (data:), a MIME type indicating the type of data, an optional base64 token if non-textual, and the data itself: `data:[<mediatype>][;base64],<data>` (format restored from the source proto; see Notes) |
| `derivedStructData` | `map<string, any>` | Output only. This field is OUTPUT_ONLY. It contains derived data that are not in the original input document. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1ChunkDocumentMetadata | Metadata of the document from the current chunk. |
| `id` | string | Unique chunk ID of the current chunk. |
| `name` | string | The full resource name of the chunk. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document_id}/chunks/{chunk_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `pageSpan` | GoogleCloudDiscoveryengineV1ChunkPageSpan | Page span of the chunk. |
| `relevanceScore` | number (double) | Output only. Represents the relevance score based on similarity. Higher score indicates higher chunk relevance. The score is in range \[-1.0, 1.0\]. Only populated on SearchResponse. |

### `GoogleCloudDiscoveryengineV1ChunkAnnotationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `imageId` | string | Output only. Image id is provided if the structured content is based on an image. |
| `structuredContent` | GoogleCloudDiscoveryengineV1ChunkStructuredContent | Output only. The structured content information. |

### `GoogleCloudDiscoveryengineV1ChunkChunkMetadata` fields

| Field | Type | Description |
|---|---|---|
| `nextChunks` | `array<GoogleCloudDiscoveryengineV1Chunk>` | The next chunks of the current chunk. The number is controlled by SearchRequest.ContentSearchSpec.ChunkSpec.num_next_chunks. This field is only populated on SearchService.Search API. |
| `previousChunks` | `array<GoogleCloudDiscoveryengineV1Chunk>` | The previous chunks of the current chunk. The number is controlled by SearchRequest.ContentSearchSpec.ChunkSpec.num_previous_chunks. This field is only populated on SearchService.Search API. |

### `GoogleCloudDiscoveryengineV1ChunkDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | The mime type of the document. https://www.iana.org/assignments/media-types/media-types.xhtml. |
| `structData` | `map<string, any>` | Data representation. The structured JSON data for the document. It should conform to the registered Schema or an `INVALID_ARGUMENT` error is thrown. |
| `title` | string | Title of the document. |
| `uri` | string | Uri of the document. |

### `GoogleCloudDiscoveryengineV1ChunkPageSpan` fields

| Field | Type | Description |
|---|---|---|
| `pageEnd` | integer (int32) | The end page of the chunk. |
| `pageStart` | integer (int32) | The start page of the chunk. |

### `GoogleCloudDiscoveryengineV1ChunkStructuredContent` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Output only. The content of the structured content. |
| `structureType` | string enum | Output only. The structure type of the structured content. Values: `STRUCTURE_TYPE_UNSPECIFIED`, `SHAREHOLDER_STRUCTURE`, `SIGNATURE_STRUCTURE`, `CHECKBOX_STRUCTURE`. |

### `GoogleCloudDiscoveryengineV1Citation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | integer (int32) | Output only. End index into the content. |
| `license` | string | Output only. License of the attribution. |
| `publicationDate` | GoogleTypeDate | Output only. Publication date of the attribution. |
| `startIndex` | integer (int32) | Output only. Start index into the content. |
| `title` | string | Output only. Title of the attribution. |
| `uri` | string | Output only. Url reference of the attribution. |

### `GoogleCloudDiscoveryengineV1CitationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `citations` | `array<GoogleCloudDiscoveryengineV1Citation>` | Output only. List of citations. |

### `GoogleCloudDiscoveryengineV1CliConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabledActions` | `array<string>` | Optional. The actions enabled on the associated CLI connection. |

### `GoogleCloudDiscoveryengineV1CloudSqlSource` fields

| Field | Type | Description |
|---|---|---|
| `databaseId` | string | Required. The Cloud SQL database to copy the data from with a length limit of 256 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the Cloud SQL export to a specific Cloud Storage directory. Ensure that the Cloud SQL service account has the necessary Cloud Storage Admin permissions to access the specified Cloud Storage directory. |
| `instanceId` | string | Required. The Cloud SQL instance to copy the data from with a length limit of 256 characters. |
| `offload` | boolean | Option for serverless export. Enabling this option will incur additional cost. More info can be found here (https://cloud.google.com/sql/pricing#serverless). |
| `projectId` | string | The project ID that contains the Cloud SQL source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The Cloud SQL table to copy the data from with a length limit of 256 characters. |

### `GoogleCloudDiscoveryengineV1CmekConfig` fields

| Field | Type | Description |
|---|---|---|
| `isDefault` | boolean | Output only. The default CmekConfig for the Customer. |
| `kmsKey` | string | Required. KMS key resource name which will be used to encrypt resources `projects/{project}/locations/{location}/keyRings/{keyRing}/cryptoKeys/{keyId}`. |
| `kmsKeyVersion` | string | Output only. KMS key version resource name which will be used to encrypt resources `/cryptoKeyVersions/{keyVersion}`. |
| `lastRotationTimestampMicros` | string (int64) | Output only. The timestamp of the last key rotation. |
| `name` | string | Required. The name of the CmekConfig of the form `projects/{project}/locations/{location}/cmekConfig` or `projects/{project}/locations/{location}/cmekConfigs/{cmek_config}`. |
| `notebooklmState` | string enum | Output only. Whether the NotebookLM Corpus is ready to be used. Values: `NOTEBOOK_LM_STATE_UNSPECIFIED`, `NOTEBOOK_LM_NOT_READY`, `NOTEBOOK_LM_READY`, `NOTEBOOK_LM_NOT_ENABLED`. |
| `singleRegionKeys` | `array<GoogleCloudDiscoveryengineV1SingleRegionKey>` | Optional. Single-regional CMEKs that are required for some VAIS features. |
| `state` | string enum | Output only. The states of the CmekConfig. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `KEY_ISSUE`, `DELETING`, `DELETE_FAILED`, `UNUSABLE`, `ACTIVE_ROTATING`, `DELETED`, `EXPIRED`. |

### `GoogleCloudDiscoveryengineV1Collection` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp the Collection was created at. |
| `displayName` | string | Required. The Collection display name. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `name` | string | Immutable. The full resource name of the Collection. Format: `projects/{project}/locations/{location}/collections/{collection_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1CompleteQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `querySuggestions` | `array<GoogleCloudDiscoveryengineV1CompleteQueryResponseQuerySuggestion>` | Results of the matched query suggestions. The result list is ordered and the first result is a top suggestion. |
| `tailMatchTriggered` | boolean | True if the returned suggestions are all tail suggestions. For tail matching to be triggered, include_tail_suggestions in the request must be true and there must be no suggestions that match the full query. |

### `GoogleCloudDiscoveryengineV1CompleteQueryResponseQuerySuggestion` fields

| Field | Type | Description |
|---|---|---|
| `completableFieldPaths` | `array<string>` | The unique document field paths that serve as the source of this suggestion if it was generated from completable fields. This field is only populated for the document-completable model. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1CompletionInfo` fields

| Field | Type | Description |
|---|---|---|
| `selectedPosition` | integer (int32) | End user selected CompleteQueryResponse.QuerySuggestion.suggestion position, starting from 0. |
| `selectedSuggestion` | string | Optional. End user selected CompleteQueryResponse.QuerySuggestion.suggestion. |

### `GoogleCloudDiscoveryengineV1CompletionSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `alternativePhrases` | `array<string>` | Alternative matching phrases for this suggestion. |
| `frequency` | string (int64) | Frequency of this suggestion. Will be used to rank suggestions when score is not available. |
| `globalScore` | number (double) | Global score of this suggestion. Control how this suggestion would be scored / ranked. |
| `groupId` | string | If two suggestions have the same groupId, they will not be returned together. Instead the one ranked higher will be returned. This can be used to deduplicate semantically identical suggestions. |
| `groupScore` | number (double) | The score of this suggestion within its group. |
| `languageCode` | string | BCP-47 language code of this suggestion. |
| `suggestion` | string | Required. The suggestion text. |

### `GoogleCloudDiscoveryengineV1Condition` fields

| Field | Type | Description |
|---|---|---|
| `activeTimeRange` | `array<GoogleCloudDiscoveryengineV1ConditionTimeRange>` | Range of time(s) specifying when condition is active. Maximum of 10 time ranges. |
| `queryRegex` | string | Optional. Query regex to match the whole search query. Cannot be set when Condition.query_terms is set. Only supported for Basic Site Search promotion serving controls. |
| `queryTerms` | `array<GoogleCloudDiscoveryengineV1ConditionQueryTerm>` | Search only A list of terms to match the query on. Cannot be set when Condition.query_regex is set. Maximum of 10 query terms. |

### `GoogleCloudDiscoveryengineV1ConditionQueryTerm` fields

| Field | Type | Description |
|---|---|---|
| `fullMatch` | boolean | Whether the search query needs to exactly match the query term. |
| `value` | string | The specific query value to match against Must be lowercase, must be UTF-8. Can have at most 3 space separated terms if full_match is true. Cannot be an empty string. Maximum length of 5000 characters. |

### `GoogleCloudDiscoveryengineV1ConditionTimeRange` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | End of time range. Range is inclusive. Must be in the future. |
| `startTime` | string (google-datetime) | Start of time range. Range is inclusive. |

### `GoogleCloudDiscoveryengineV1Control` fields

| Field | Type | Description |
|---|---|---|
| `associatedServingConfigIds` | `array<string>` | Output only. List of all ServingConfig IDs this control is attached to. May take up to 10 minutes to update after changes. |
| `boostAction` | GoogleCloudDiscoveryengineV1ControlBoostAction | Defines a boost-type control |
| `conditions` | `array<GoogleCloudDiscoveryengineV1Condition>` | Determines when the associated action will trigger. Omit to always apply the action. Currently only a single condition may be specified. Otherwise an INVALID ARGUMENT error is thrown. |
| `displayName` | string | Required. Human readable name. The identifier used in UI views. Must be UTF-8 encoded string. Length limit is 128 characters. Otherwise an INVALID ARGUMENT error is thrown. |
| `filterAction` | GoogleCloudDiscoveryengineV1ControlFilterAction | Defines a filter-type control Currently not supported by Recommendation |
| `name` | string | Immutable. Fully qualified name `projects/*/locations/global/dataStores/*/controls/*` (corrected from the `Control` schema of the Discovery document, which writes `dataStore`; the `controls` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; controls are also named under `projects/*/locations/*/collections/*/dataStores/*/controls/*` and `projects/*/locations/*/collections/*/engines/*/controls/*`; see Notes) |
| `onewaySynonymsAction` | GoogleCloudDiscoveryengineV1ControlOnewaySynonymsAction | Treats specific term as a synonym with a group of terms. Group of terms will not be treated as synonyms with the specific term. |
| `promoteAction` | GoogleCloudDiscoveryengineV1ControlPromoteAction | Promote certain links based on predefined trigger queries. |
| `redirectAction` | GoogleCloudDiscoveryengineV1ControlRedirectAction | Defines a redirect-type control. |
| `solutionType` | string enum | Required. Immutable. What solution the control belongs to. Must be compatible with vertical of resource. Otherwise an INVALID ARGUMENT error is thrown. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `synonymsAction` | GoogleCloudDiscoveryengineV1ControlSynonymsAction | Treats a group of terms as synonyms of one another. |
| `useCases` | `array<string enum>` | Specifies the use case for the control. Affects what condition fields can be set. Only applies to SOLUTION_TYPE_SEARCH. Currently only allow one use case per control. Must be set when solution_type is SolutionType.SOLUTION_TYPE_SEARCH. Values: `SEARCH_USE_CASE_UNSPECIFIED`, `SEARCH_USE_CASE_SEARCH`, `SEARCH_USE_CASE_BROWSE`. |

### `GoogleCloudDiscoveryengineV1ControlBoostAction` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0 (No-op). Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `dataStore` | string | Required. Specifies which data store's documents can be boosted by this control. Full data store name e.g. projects/123/locations/global/collections/default_collection/dataStores/default_data_store |
| `filter` | string | Specifies which products to apply the boost to. An empty string boosts every document in the data store, as the serving controls guide says; whether a request that omits the key is accepted is unconfirmed, because the Discovery text marks the field Required. (rewritten; the Discovery text also calls this case No-op; see Notes). Syntax documentation: `references/search-query-results/filter-search-metadata.md` and `references/ranking-serving-controls/configure-serving-controls.md` (the Discovery text links a Cloud Retail API guide; see Notes) Maximum length is 5000 characters. Otherwise an INVALID ARGUMENT error is thrown. |
| `fixedBoost` | number (float) | Optional. Strength of the boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0 (No-op). |
| `interpolationBoostSpec` | GoogleCloudDiscoveryengineV1ControlBoostActionInterpolationBoostSpec | Optional. Complex specification for custom ranking based on customer defined attribute value. |

### `GoogleCloudDiscoveryengineV1ControlBoostActionInterpolationBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `attributeType` | string enum | Optional. The attribute type to be used to determine the boost amount. The attribute value can be derived from the field value of the specified field_name. In the case of numerical it is straightforward i.e. attribute_value = numerical_field_value. In the case of freshness however, attribute_value = (time.now() - datetime_field_value). Values: `ATTRIBUTE_TYPE_UNSPECIFIED`, `NUMERICAL`, `FRESHNESS`. |
| `controlPoints` | `array<GoogleCloudDiscoveryengineV1ControlBoostActionInterpolationBoostSpecControlPoint>` | Optional. The control points used to define the curve. The monotonic function (defined through the interpolation_type above) passes through the control points listed here. |
| `fieldName` | string | Optional. The name of the field whose value will be used to determine the boost amount. |
| `interpolationType` | string enum | Optional. The interpolation type to be applied to connect the control points listed below. Values: `INTERPOLATION_TYPE_UNSPECIFIED`, `LINEAR`. |

### `GoogleCloudDiscoveryengineV1ControlBoostActionInterpolationBoostSpecControlPoint` fields

| Field | Type | Description |
|---|---|---|
| `attributeValue` | string | Optional. Can be one of: 1. The numerical field value. 2. The duration spec for freshness: The value is a duration in the pattern `[nD][T[nH][nM][nS]]`, written without a leading `P`, for example `2DT12H` (rewritten from the Discovery text, which calls it an XSD `dayTimeDuration` value; see Notes). |
| `boostAmount` | number (float) | Optional. The value between -1 to 1 by which to boost the score if the attribute_value evaluates to the value specified above. |

### `GoogleCloudDiscoveryengineV1ControlFilterAction` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Required. Specifies which data store's documents can be filtered by this control. Full data store name e.g. projects/123/locations/global/collections/default_collection/dataStores/default_data_store |
| `filter` | string | Required. A filter to apply on the matching condition results. Required Syntax documentation: `references/search-query-results/filter-search-metadata.md` and `references/ranking-serving-controls/configure-serving-controls.md` (the Discovery text links a Cloud Retail API guide; see Notes) Maximum length is 5000 characters. Otherwise an INVALID ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1ControlOnewaySynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `synonyms` | `array<string>` | Required. Defines a set of synonyms. Cannot contain duplicates. Can specify up to 100 synonyms. |
| `terms` | `array<string>` | Required. Terms from the search query. Will treat synonyms as their synonyms. Not themselves synonyms of the synonyms. Can specify up to 100 terms. |

### `GoogleCloudDiscoveryengineV1ControlPromoteAction` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Required. Data store with which this promotion is attached to. |
| `searchLinkPromotion` | GoogleCloudDiscoveryengineV1SearchLinkPromotion | Required. Promotion attached to this action. |

### `GoogleCloudDiscoveryengineV1ControlRedirectAction` fields

| Field | Type | Description |
|---|---|---|
| `redirectUri` | string | Required. The URI to which the shopper will be redirected. Required. URI must have length equal or less than 2000 characters. Otherwise an INVALID ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1ControlSynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `synonyms` | `array<string>` | Defines a set of synonyms. Can specify up to 100 synonyms. Must specify at least 2 synonyms. Otherwise an INVALID ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1Conversation` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. The time the conversation finished. |
| `messages` | `array<GoogleCloudDiscoveryengineV1ConversationMessage>` | Conversation messages. |
| `name` | string | Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*` (corrected from the `Conversation` schema of the Discovery document, where it reads `dataStore`; the `conversations` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; a conversation of a data store outside `collections/` is named `projects/{project}/locations/{location}/dataStores/*/conversations/*`; each format is the name for the `conversations` routes of the same shape; see Notes). |
| `startTime` | string (google-datetime) | Output only. The time the conversation started. |
| `state` | string enum | The state of the Conversation. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `COMPLETED`. |
| `userPseudoId` | string | A unique identifier for tracking users. |

### `GoogleCloudDiscoveryengineV1ConversationContext` fields

| Field | Type | Description |
|---|---|---|
| `activeDocument` | string | The current active document the user opened. It contains the document resource reference. |
| `contextDocuments` | `array<string>` | The current list of documents the user is seeing. It contains the document resource references. |

### `GoogleCloudDiscoveryengineV1ConversationMessage` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Message creation timestamp. |
| `reply` | GoogleCloudDiscoveryengineV1Reply | Search reply. |
| `userInput` | GoogleCloudDiscoveryengineV1TextInput | User text input. |

### `GoogleCloudDiscoveryengineV1ConverseConversationRequest` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1SearchRequestBoostSpec | Boost specification to boost certain documents in search results which may affect the converse response. For more information on boosting, see `references/search-query-results/boost-search-results.md` (the Discovery text links a Cloud Retail API guide; see Notes) |
| `conversation` | GoogleCloudDiscoveryengineV1Conversation | The conversation to be used by auto session only. The name field will be ignored as we automatically assign new name for the conversation in auto session. |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. This will be used to filter search results which may affect the summary response. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customer might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `query` | GoogleCloudDiscoveryengineV1TextInput | Required. Current user input. |
| `safeSearch` | boolean | Whether to turn on safe search. |
| `servingConfig` | string | The resource name of the Serving Config to use. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/servingConfigs/{serving_config_id}` If this is not set, the default serving config will be used. |
| `summarySpec` | GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSummarySpec | A specification for configuring the summary returned in the response. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |

### `GoogleCloudDiscoveryengineV1ConverseConversationResponse` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | GoogleCloudDiscoveryengineV1Conversation | Updated conversation including the answer. |
| `reply` | GoogleCloudDiscoveryengineV1Reply | Answer to the current query. |
| `searchResults` | `array<GoogleCloudDiscoveryengineV1SearchResponseSearchResult>` | Search Results. |

### `GoogleCloudDiscoveryengineV1CreateDataStoreMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1CreateEngineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1CreateSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1CreateSitemapMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1CreateTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1CreateTargetSiteRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. Parent resource name of TargetSite, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine`. |
| `targetSite` | GoogleCloudDiscoveryengineV1TargetSite | Required. The TargetSite to create. |

### `GoogleCloudDiscoveryengineV1CustomAttribute` fields

| Field | Type | Description |
|---|---|---|
| `numbers` | `array<number (double)>` | The numerical values of this custom attribute. For example, `[2.3, 15.4]` when the key is "lengths_cm". Exactly one of CustomAttribute.text or CustomAttribute.numbers should be set. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `text` | `array<string>` | The textual values of this custom attribute. For example, `["yellow", "green"]` when the key is "color". Empty string is not allowed. Otherwise, an `INVALID_ARGUMENT` error is returned. Exactly one of CustomAttribute.text or CustomAttribute.numbers should be set. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `GoogleCloudDiscoveryengineV1CustomTuningModel` fields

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

### `GoogleCloudDiscoveryengineV1DataConnector` fields

| Field | Type | Description |
|---|---|---|
| `aclEnabled` | boolean | Optional. Whether the connector will be created with an ACL config. Currently this field only affects Cloud Storage and BigQuery connectors. |
| `actionConfig` | GoogleCloudDiscoveryengineV1ActionConfig | Optional. Action configurations to make the connector support actions. |
| `actionState` | string enum | Output only. State of the action connector. This reflects whether the action connector is initializing, active or has encountered errors. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `FAILED`, `RUNNING`, `WARNING`, `INITIALIZATION_FAILED`, `UPDATING`. |
| `alertPolicyConfigs` | `array<GoogleCloudDiscoveryengineV1AlertPolicyConfig>` | Optional. The connector level alert config. |
| `authProvider` | string | Optional. Existing Agent Identity `AuthProvider` resource name bound to this connector's MCP server instead of a Gemini Enterprise-managed provider. Supported only when `data_source` is `"custom_mcp"`. The `AuthProvider` must be in the same project and location as the `DataConnector` and in the `ENABLED` state. Its lifecycle is owned by the caller; Discovery Engine never mutates or deletes it. Format: `projects/{project}/locations/{location}/authProviders/{auth_provider}` |
| `autoRunDisabled` | boolean | Optional. Indicates whether the connector is disabled for auto run. It can be used to pause periodical and real time sync. Update: with the introduction of incremental_sync_disabled, auto_run_disabled is used to pause/disable only full syncs |
| `bapConfig` | GoogleCloudDiscoveryengineV1BAPConfig | Optional. The configuration for establishing a BAP connection. |
| `blockingReasons` | `array<string enum>` | Output only. User actions that must be completed before the connector can start syncing data. Values: `BLOCKING_REASON_UNSPECIFIED`, `ALLOWLIST_STATIC_IP`, `ALLOWLIST_IN_SERVICE_ATTACHMENT`, `ALLOWLIST_SERVICE_ACCOUNT`. |
| `cliConfig` | GoogleCloudDiscoveryengineV1CliConfig | Optional. The configuration for establishing a CLI connection. |
| `connectorModes` | `array<string enum>` | Optional. The modes enabled for this connector. Default state is CONNECTOR_MODE_UNSPECIFIED. Values: `CONNECTOR_MODE_UNSPECIFIED`, `DATA_INGESTION`, `ACTIONS`, `FEDERATED`, `EUA`, `FEDERATED_AND_EUA`. |
| `connectorSourceId` | string | Optional. If set, this value instead of `data_source` is used to fetch the corresponding connector source. |
| `connectorType` | string enum | Output only. The type of connector. Each source can only map to one type. For example, salesforce, confluence and jira have THIRD_PARTY connector type. It is not mutable once set by system. Values: `CONNECTOR_TYPE_UNSPECIFIED`, `THIRD_PARTY`, `GCP_FHIR`, `BIG_QUERY`, `GCS`, `GOOGLE_MAIL`, `GOOGLE_CALENDAR`, `GOOGLE_DRIVE`, `NATIVE_CLOUD_IDENTITY`, `THIRD_PARTY_FEDERATED`, `THIRD_PARTY_EUA`, `GCNV`, `GOOGLE_CHAT`, `GOOGLE_SITES`, `REMOTE_MCP`, `GOOGLE_WORKSPACE`. |
| `createEuaSaas` | boolean | Optional. Whether the END USER AUTHENTICATION connector is created in SaaS. |
| `createTime` | string (google-datetime) | Output only. Timestamp the DataConnector was created at. |
| `dataProtectionPolicy` | GoogleCloudDiscoveryengineV1DataProtectionPolicy | Optional. Specifies the data protection policy for the connector. |
| `dataSource` | string | Required. The identifier for the data source. For the full, up-to-date list of supported connectors and their values, see Connect a third-party data source (https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-third-party-data-source#sources-by-launch-stage). |
| `destinationConfigs` | `array<GoogleCloudDiscoveryengineV1DestinationConfig>` | Optional. Any target destinations used to connect to third-party services. |
| `dynamicTools` | `array<GoogleCloudDiscoveryengineV1DynamicTool>` | Output only. The dynamic tools fetched for this connector. |
| `egressFqdns` | `array<string>` | Output only. The list of FQDNs of the data connector can egress to. This includes both FQDN derived from the customer provided instance URL and default per connector type FQDNs. |
| `endUserConfig` | GoogleCloudDiscoveryengineV1DataConnectorEndUserConfig | Optional. Any params and credentials used specifically for EUA connectors. |
| `entities` | `array<GoogleCloudDiscoveryengineV1DataConnectorSourceEntity>` | List of entities from the connected data source to ingest. |
| `errors` | `array<GoogleRpcStatus>` | Output only. The errors from initialization or from the latest connector run. |
| `federatedConfig` | GoogleCloudDiscoveryengineV1DataConnectorFederatedConfig | Optional. Any params and credentials used specifically for hybrid connectors supporting FEDERATED mode. This field should only be set if the connector is a hybrid connector and we want to enable FEDERATED mode. |
| `hybridIngestionDisabled` | boolean | Optional. If the connector is a hybrid connector, determines whether ingestion is enabled and appropriate resources are provisioned during connector creation. If the connector is not a hybrid connector, this field is ignored. |
| `identityRefreshInterval` | string (google-duration) | The refresh interval to sync the Access Control List information for the documents ingested by this connector. If not set, the access control list will be refreshed at the default interval of 30 minutes. The identity refresh interval can be at least 30 minutes and at most 7 days. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `identityScheduleConfig` | GoogleCloudDiscoveryengineV1IdentityScheduleConfig | The configuration for the identity data synchronization runs. This contains the refresh interval to sync the Access Control List information for the documents ingested by this connector. |
| `incrementalRefreshInterval` | string (google-duration) | Optional. The refresh interval specifically for incremental data syncs. If unset, incremental syncs will use the default from env, set to 3hrs. The minimum is 30 minutes and maximum is 7 days. Applicable to only 3P connectors. When the refresh interval is set to the same value as the incremental refresh interval, incremental sync will be disabled. |
| `incrementalSyncDisabled` | boolean | Optional. Indicates whether incremental syncs are paused for this connector. This is independent of auto_run_disabled. Applicable to only 3P connectors. When the refresh interval is set to the same value as the incremental refresh interval, incremental sync will be disabled, i.e. set to true. |
| `jsonParams` | string | Required data connector parameters in json string format. |
| `kmsKeyName` | string | Input only. The KMS key to be used to protect the DataStores managed by this connector. Must be set for requests that need to comply with CMEK Org Policy protections. If this field is set and processed successfully, the DataStores created by this connector will be protected by the KMS key. |
| `lastSyncTime` | string (google-datetime) | Output only. For periodic connectors only, the last time a data sync was completed. |
| `latestPauseTime` | string (google-datetime) | Output only. The most recent timestamp when this DataConnector was paused, affecting all functionalities such as data synchronization. Pausing a connector has the following effects: - All functionalities, including data synchronization, are halted. - Any ongoing data synchronization job will be canceled. - No future data synchronization runs will be scheduled nor can be triggered. |
| `metadata` | GoogleCloudDiscoveryengineV1DataConnectorConnectorMetadata | Optional. User-facing metadata for the connector. Populated from the connector's generated metadata / registry `ConnectorSource`. |
| `name` | string | Identifier. The full resource name of the Data Connector. Format: `projects/*/locations/*/collections/*/dataConnector`. |
| `nextSyncTime` | GoogleTypeDateTime | Defines the scheduled time for the next data synchronization. This field requires hour , minute, and time_zone from the IANA Time Zone Database (https://www.iana.org/time-zones). This is utilized when the data connector has a refresh interval greater than 1 day. When the hours or minutes are not specified, we will assume a sync time of 0:00. The user must provide a time zone to avoid ambiguity. |
| `oauthStaticIpAddresses` | `array<string>` | Output only. The static IP addresses used by this connector for OAuth APIs (e.g. end user authentication). These are surfaced separately from `static_ip_addresses` so that customers can apply granular firewall settings for OAuth endpoints. Only populated for connectors that have static IP enabled and are used for actions and/or federated search. |
| `params` | `map<string, any>` | Required data connector parameters in structured json format. |
| `privateConnectivityProjectId` | string | Output only. The tenant project ID associated with private connectivity connectors. This project must be allowlisted by in order for the connector to function. |
| `realtimeState` | string enum | Output only. real-time sync state Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `FAILED`, `RUNNING`, `WARNING`, `INITIALIZATION_FAILED`, `UPDATING`. |
| `realtimeSyncConfig` | GoogleCloudDiscoveryengineV1DataConnectorRealtimeSyncConfig | Optional. The configuration for realtime sync. |
| `refreshInterval` | string (google-duration) | Required. The refresh interval for data sync. If duration is set to 0, the data will be synced in real time. The streaming feature is not supported yet (the same description gives a minimum of 30 minutes, so whether `0` is accepted is unconfirmed; see Notes). The minimum is 30 minutes and maximum is 7 days. When the refresh interval is set to the same value as the incremental refresh interval, incremental sync will be disabled. |
| `removeParamKeys` | `array<string>` | Optional. Specifies keys to be removed from the 'params' field. This is only active when 'params' is included in the 'update_mask' in an UpdateDataConnectorRequest. Deletion takes precedence if a key is both in 'remove_param_keys' and present in the 'params' field of the request. |
| `state` | string enum | Output only. State of the connector. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `FAILED`, `RUNNING`, `WARNING`, `INITIALIZATION_FAILED`, `UPDATING`. |
| `staticIpAddresses` | `array<string>` | Output only. The static IP addresses used by this connector. |
| `staticIpEnabled` | boolean | Optional. Whether customer has enabled static IP addresses for this connector. |
| `syncMode` | string enum | The data synchronization mode supported by the data connector. Values: `PERIODIC`, `STREAMING`, `UNSPECIFIED`. |
| `tag` | string | Optional. Immutable. User-facing, version-independent label for this connector. May be shared by multiple connectors under the same (project, location, collection, data_source); tag-based lookup returns the one with the greatest create_time. Optional at Create time. If the caller omits `tag`, the server auto-derives one from the collection_id (falling back to data_source, else a time-based `t-` sentinel). The auto-derived tag is subject to the same immutability guarantee as a caller-supplied one, so callers who care about the exact tag value should provide it explicitly rather than relying on the server default. Agent Designer resolves connectors via (data_source, tag) when set, falling back to the legacy resource-name lookup when unset, so connectors created before the tag-write launch continue to work without a backfill. |
| `updateTime` | string (google-datetime) | Output only. Timestamp the DataConnector was last updated. |
| `vpcscEnabled` | boolean | Output only. Whether the connector is created with VPC-SC enabled. |

### `GoogleCloudDiscoveryengineV1DataConnectorConnectorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `author` | string | Optional. The party that authored the connector, e.g. "Google" or a third-party provider name. Lets end users see who authored a connector. |
| `description` | string | Optional. Human-readable description of the connector, shown on the connector detail page. One connector has a single description. |
| `note` | string | Optional. Free-form, multi-line note about the connector's capabilities or a custom note that can be set for the connector. |
| `shortDescription` | string | Optional. Short, subtitle-length description of the connector (e.g. shown beneath the connector name in list and detail views). |
| `title` | string | Optional. Display title of the connector. |

### `GoogleCloudDiscoveryengineV1DataConnectorEndUserConfig` fields

| Field | Type | Description |
|---|---|---|
| `additionalParams` | `map<string, any>` | Optional. Any additional parameters needed for EUA. |
| `authParams` | `map<string, any>` | Optional. Any authentication parameters specific to EUA connectors. |
| `jsonAuthParams` | string | Optional. Any authentication parameters specific to EUA connectors in json string format. |
| `tenant` | GoogleCloudDiscoveryengineV1Tenant | Optional. The tenant project the connector is connected to. |

### `GoogleCloudDiscoveryengineV1DataConnectorFederatedConfig` fields

| Field | Type | Description |
|---|---|---|
| `additionalParams` | `map<string, any>` | Optional. Any additional parameters needed for FEDERATED. |
| `authParams` | `map<string, any>` | Optional. Any authentication parameters specific to FEDERATED connectors. |
| `jsonAuthParams` | string | Optional. Any authentication parameters specific to FEDERATED connectors in json string format. |

### `GoogleCloudDiscoveryengineV1DataConnectorRealtimeSyncConfig` fields

| Field | Type | Description |
|---|---|---|
| `realtimeSyncSecret` | string | Optional. The ID of the Secret Manager secret used for webhook secret. |
| `streamingError` | GoogleCloudDiscoveryengineV1DataConnectorRealtimeSyncConfigStreamingError | Optional. Streaming error details. |
| `webhookUri` | string | Optional. Webhook url for the connector to specify additional params for realtime sync. |

### `GoogleCloudDiscoveryengineV1DataConnectorRealtimeSyncConfigStreamingError` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | Optional. Error details. |
| `streamingErrorReason` | string enum | Optional. Streaming error. Values: `STREAMING_ERROR_REASON_UNSPECIFIED`, `STREAMING_SETUP_ERROR`, `STREAMING_SYNC_ERROR`, `INGRESS_ENDPOINT_REQUIRED`. |

### `GoogleCloudDiscoveryengineV1DataConnectorSourceEntity` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Output only. The full resource name of the associated data store for the source entity. Format: `projects/*/locations/*/collections/*/dataStores/*`. When the connector is initialized by the DataConnectorService.SetUpDataConnector method, a DataStore is automatically created for each source entity. |
| `entityName` | string | The name of the entity. Supported values by data source: \* Salesforce: `Lead`, `Opportunity`, `Contact`, `Account`, `Case`, `Contract`, `Campaign` \* Jira: `Issue` \* Confluence: `Content`, `Space` |
| `healthcareFhirConfig` | GoogleCloudDiscoveryengineV1HealthcareFhirConfig | Optional. Configuration for `HEALTHCARE_FHIR` vertical. |
| `jsonParams` | string | The parameters for the entity to facilitate data ingestion in json string format. |
| `keyPropertyMappings` | `map<string, string>` | Attributes for indexing. Key: Field name. Value: The key property to map a field to, such as `title`, and `description`. Supported key properties: \* `title`: The title for data record. This would be displayed on search results. \* `description`: The description for data record. This would be displayed on search results. |
| `params` | `map<string, any>` | The parameters for the entity to facilitate data ingestion in structured json format. |
| `startingSchema` | GoogleCloudDiscoveryengineV1Schema | Optional. The start schema to use for the DataStore created from this SourceEntity. If unset, a default vertical specialized schema will be used. This field is only used by SetUpDataConnector API, and will be ignored if used in other APIs. This field will be omitted from all API responses including GetDataConnector API. To retrieve a schema of a DataStore, use SchemaService.GetSchema API instead. The provided schema will be validated against certain rules on schema. Learn more from this doc (https://cloud.google.com/generative-ai-app-builder/docs/provide-schema). |

### `GoogleCloudDiscoveryengineV1DataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `sensitiveDataProtectionPolicy` | GoogleCloudDiscoveryengineV1DataProtectionPolicySensitiveDataProtectionPolicy | Optional. Specifies the sensitive data protection policy for the connector source. |

### `GoogleCloudDiscoveryengineV1DataProtectionPolicySensitiveDataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `policy` | string | Optional. Specifies the resource name of the Sensitive Data Protection content policy. |

### `GoogleCloudDiscoveryengineV1DataStore` fields

| Field | Type | Description |
|---|---|---|
| `aclEnabled` | boolean | Immutable. Whether data in the DataStore has ACL information. If set to `true`, the source data must have ACL. ACL will be ingested when data is ingested by DocumentService.ImportDocuments methods. When ACL is enabled for the DataStore, Document can't be accessed by calling DocumentService.GetDocument or DocumentService.ListDocuments. Currently ACL is only supported in `GENERIC` industry vertical with non-`PUBLIC_WEBSITE` content config. |
| `advancedSiteSearchConfig` | GoogleCloudDiscoveryengineV1AdvancedSiteSearchConfig | Optional. Configuration for advanced site search. |
| `billingEstimation` | GoogleCloudDiscoveryengineV1DataStoreBillingEstimation | Output only. Data size estimation for billing. |
| `cmekConfig` | GoogleCloudDiscoveryengineV1CmekConfig | Output only. CMEK-related information for the DataStore. |
| `configurableBillingApproach` | string enum | Optional. Configuration for configurable billing approach. See Values: `CONFIGURABLE_BILLING_APPROACH_UNSPECIFIED`, `CONFIGURABLE_SUBSCRIPTION_INDEXING_CORE`, `CONFIGURABLE_CONSUMPTION_EMBEDDING`. |
| `configurableBillingApproachUpdateTime` | string (google-datetime) | Output only. The timestamp when configurable_billing_approach was last updated. |
| `contentConfig` | string enum | Immutable. The content config of the data store. If this field is unset, the server behavior defaults to ContentConfig.NO_CONTENT. Values: `CONTENT_CONFIG_UNSPECIFIED`, `NO_CONTENT`, `CONTENT_REQUIRED`, `PUBLIC_WEBSITE`, `GOOGLE_WORKSPACE`. |
| `createTime` | string (google-datetime) | Output only. Timestamp the DataStore was created at. |
| `dataProtectionPolicy` | GoogleCloudDiscoveryengineV1DataProtectionPolicy | Optional. Specifies the data protection policy for the data store. |
| `defaultSchemaId` | string | Output only. The id of the default Schema associated to this data store. |
| `displayName` | string | Required. The data store display name. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `documentProcessingConfig` | GoogleCloudDiscoveryengineV1DocumentProcessingConfig | Configuration for Document understanding and enrichment. |
| `federatedSearchConfig` | GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfig | Optional. If set, this DataStore is a federated search DataStore. |
| `healthcareFhirConfig` | GoogleCloudDiscoveryengineV1HealthcareFhirConfig | Optional. Configuration for `HEALTHCARE_FHIR` vertical. |
| `identityMappingStore` | string | Immutable. The fully qualified resource name of the associated IdentityMappingStore. This field can only be set for acl_enabled DataStores with `THIRD_PARTY` or `GSUITE` IdP. Format: `projects/{project}/locations/{location}/identityMappingStores/{identity_mapping_store}`. |
| `industryVertical` | string enum | Immutable. The industry vertical that the data store registers. Values: `INDUSTRY_VERTICAL_UNSPECIFIED`, `GENERIC`, `MEDIA`, `HEALTHCARE_FHIR`. |
| `isInfobotFaqDataStore` | boolean | Optional. If set, this DataStore is an Infobot FAQ DataStore. |
| `kmsKeyName` | string | Input only. The KMS key to be used to protect this DataStore at creation time. Must be set for requests that need to comply with CMEK Org Policy protections. If this field is set and processed successfully, the DataStore will be protected by the KMS key, as indicated in the cmek_config field. |
| `name` | string | Immutable. Identifier. The full resource name of the data store. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `naturalLanguageQueryUnderstandingConfig` | GoogleCloudDiscoveryengineV1NaturalLanguageQueryUnderstandingConfig | Optional. Configuration for Natural Language Query Understanding. |
| `servingConfigDataStore` | GoogleCloudDiscoveryengineV1DataStoreServingConfigDataStore | Optional. Stores serving config at DataStore level. |
| `solutionTypes` | `array<string enum>` | The solutions that the data store enrolls. Available solutions for each industry_vertical: \* `MEDIA`: `SOLUTION_TYPE_RECOMMENDATION` and `SOLUTION_TYPE_SEARCH`. \* `SITE_SEARCH`: `SOLUTION_TYPE_SEARCH` is automatically enrolled. Other solutions cannot be enrolled. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `startingSchema` | GoogleCloudDiscoveryengineV1Schema | The start schema to use for this DataStore when provisioning it. If unset, a default vertical specialized schema will be used. This field is only used by CreateDataStore API, and will be ignored if used in other APIs. This field will be omitted from all API responses including CreateDataStore API. To retrieve a schema of a DataStore, use SchemaService.GetSchema API instead. The provided schema will be validated against certain rules on schema. Learn more from this doc (https://cloud.google.com/generative-ai-app-builder/docs/provide-schema). |
| `workspaceConfig` | GoogleCloudDiscoveryengineV1WorkspaceConfig | Config to store data store type configuration for workspace data. This must be set when DataStore.content_config is set as DataStore.ContentConfig.GOOGLE_WORKSPACE. |

### `GoogleCloudDiscoveryengineV1DataStoreBillingEstimation` fields

| Field | Type | Description |
|---|---|---|
| `structuredDataSize` | string (int64) | Data size for structured data in terms of bytes. |
| `structuredDataUpdateTime` | string (google-datetime) | Last updated timestamp for structured data. |
| `unstructuredDataSize` | string (int64) | Data size for unstructured data in terms of bytes. |
| `unstructuredDataUpdateTime` | string (google-datetime) | Last updated timestamp for unstructured data. |
| `websiteDataSize` | string (int64) | Data size for websites in terms of bytes. |
| `websiteDataUpdateTime` | string (google-datetime) | Last updated timestamp for websites. |

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `alloyDbConfig` | GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigAlloyDbConfig | AlloyDB config. If set, this DataStore is connected to AlloyDB. |
| `notebooklmConfig` | GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigNotebooklmConfig | NotebookLM config. If set, this DataStore is connected to NotebookLM Enterprise. |
| `thirdPartyOauthConfig` | GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigThirdPartyOauthConfig | Third Party OAuth config. If set, this DataStore is connected to a third party application. |

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigAlloyDbConfig` fields

| Field | Type | Description |
|---|---|---|
| `alloydbAiNlConfig` | GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigAlloyDbConfigAlloyDbAiNaturalLanguageConfig | Optional. Configuration for Magic. |
| `alloydbConnectionConfig` | GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigAlloyDbConfigAlloyDbConnectionConfig | Required. Configuration for connecting to AlloyDB. |
| `returnedFields` | `array<string>` | Optional. Fields to be returned in the search results. If empty, all fields will be returned. |

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigAlloyDbConfigAlloyDbAiNaturalLanguageConfig` fields

| Field | Type | Description |
|---|---|---|
| `nlConfigId` | string | Optional. AlloyDb AI NL config id, i.e. the value that was used for calling `SELECT alloydb_ai_nl.g_create_configuration(...)`. Can be empty. |

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigAlloyDbConfigAlloyDbConnectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `authMode` | string enum | Optional. Auth mode. Values: `AUTH_MODE_UNSPECIFIED`, `AUTH_MODE_SERVICE_ACCOUNT`, `AUTH_MODE_END_USER_ACCOUNT`. |
| `database` | string | Required. The AlloyDB database to connect to. |
| `enablePsvs` | boolean | Optional. If true, enable PSVS for AlloyDB. |
| `instance` | string | Required. The AlloyDB instance to connect to. |
| `password` | string | Required. Database password. If auth_mode = END_USER_ACCOUNT, it can be unset. In that case, the password will be inferred on the AlloyDB side, based on the authenticated user. |
| `user` | string | Required. Database user. If auth_mode = END_USER_ACCOUNT, it can be unset. In that case, the user will be inferred on the AlloyDB side, based on the authenticated user. |

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigNotebooklmConfig` fields

| Field | Type | Description |
|---|---|---|
| `notebooks` | `array<string>` | Optional. Restricts this data store to the given notebooks. When empty, the data store covers every notebook the querying user can access, which is the existing behaviour. Each entry is a full notebook resource name, such as `projects/*/locations/*/notebooks/*`. Scoping is enforced on results as well as requested upstream, so a notebook outside this list cannot appear in a search response through this data store even if the backend returns one. |
| `searchConfig` | string | Required. Search config name. Format: projects/\*/locations/global/notebookLmSearchConfigs/\* |

### `GoogleCloudDiscoveryengineV1DataStoreFederatedSearchConfigThirdPartyOauthConfig` fields

| Field | Type | Description |
|---|---|---|
| `appName` | string | Optional. The type of the application. E.g., "jira", "box", etc. |
| `instanceName` | string | Optional. The instance name identifying the 3P app, e.g., "YOUR_TENANT-my". This is different from the instance_uri which is the full URL of the 3P app e.g., "https://YOUR_TENANT-my.sharepoint.com" (tenant placeholder added; see Notes). |

### `GoogleCloudDiscoveryengineV1DataStoreServingConfigDataStore` fields

| Field | Type | Description |
|---|---|---|
| `disabledForServing` | boolean | Optional. If set true, the DataStore will not be available for serving search requests. |

### `GoogleCloudDiscoveryengineV1DeleteCmekConfigMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1DeleteCollectionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1DeleteDataStoreMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1DeleteEngineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1DeleteIdentityMappingStoreMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1DeleteSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1DeleteSitemapMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1DeleteTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1DestinationConfig` fields

| Field | Type | Description |
|---|---|---|
| `destinations` | `array<GoogleCloudDiscoveryengineV1DestinationConfigDestination>` | Optional. The destinations for the corresponding key. |
| `jsonParams` | string | Additional parameters for this destination config in json string format. |
| `key` | string | Optional. Unique destination identifier that is supported by the connector. |
| `params` | `map<string, any>` | Optional. Additional parameters for this destination config in structured json format. |

### `GoogleCloudDiscoveryengineV1DestinationConfigDestination` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Publicly routable host. |
| `port` | integer (int32) | Optional. Target port number accepted by the destination. |

### `GoogleCloudDiscoveryengineV1DisableAdvancedSiteSearchMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1DistributeLicenseConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfigId` | string | Optional. Distribute seats to this license config instead of creating a new one. If not specified, a new license config will be created from the billing account license config. |
| `licenseCount` | string (int64) | Required. The number of licenses to distribute. |
| `location` | string | Required. The target GCP project region to distribute the license config to. |
| `projectNumber` | string (int64) | Required. The target GCP project number to distribute the license config to. |

### `GoogleCloudDiscoveryengineV1DistributeLicenseConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfig` | GoogleCloudDiscoveryengineV1LicenseConfig | The updated or created LicenseConfig. |

### `GoogleCloudDiscoveryengineV1Document` fields

| Field | Type | Description |
|---|---|---|
| `aclInfo` | GoogleCloudDiscoveryengineV1DocumentAclInfo | Access control information for the document. |
| `content` | GoogleCloudDiscoveryengineV1DocumentContent | The unstructured data linked to this document. Content can only be set and must be set if this document is under a `CONTENT_REQUIRED` data store. |
| `derivedStructData` | `map<string, any>` | Output only. This field is OUTPUT_ONLY. It contains derived data that are not in the original input document. |
| `id` | string | Immutable. The identifier of the document. Id should conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 128 characters. |
| `indexStatus` | GoogleCloudDiscoveryengineV1DocumentIndexStatus | Output only. The index status of the document. \* If document is indexed successfully, the index_time field is populated. \* Otherwise, if document is not indexed due to errors, the error_samples field is populated. \* Otherwise, if document's index is in progress, the pending_message field is populated. |
| `indexTime` | string (google-datetime) | Output only. The time when the document was last indexed. If this field is populated, it means the document has been indexed. While documents typically become searchable within seconds of indexing, it can sometimes take up to a few hours. If this field is not populated, it means the document has never been indexed. |
| `jsonData` | string | The JSON string representation of the document. It should conform to the registered Schema or an `INVALID_ARGUMENT` error is thrown. |
| `name` | string | Immutable. The full resource name of the document. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `parentDocumentId` | string | The identifier of the parent document. Currently supports at most two level document hierarchy. Id should conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. |
| `schemaId` | string | The identifier of the schema located in the same data store. |
| `structData` | `map<string, any>` | The structured JSON data for the document. It should conform to the registered Schema or an `INVALID_ARGUMENT` error is thrown. |

### `GoogleCloudDiscoveryengineV1DocumentAclInfo` fields

| Field | Type | Description |
|---|---|---|
| `readers` | `array<GoogleCloudDiscoveryengineV1DocumentAclInfoAccessRestriction>` | Readers of the document. |

### `GoogleCloudDiscoveryengineV1DocumentAclInfoAccessRestriction` fields

| Field | Type | Description |
|---|---|---|
| `idpWide` | boolean | All users within the Identity Provider. |
| `principals` | `array<GoogleCloudDiscoveryengineV1Principal>` | List of principals. |

### `GoogleCloudDiscoveryengineV1DocumentContent` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | The MIME type of the content. Supported types: \* `application/pdf` (PDF, only native PDFs are supported for now; the parse and chunk guide says scanned PDFs can be processed with the OCR parser for PDFs or the layout parser set in `documentProcessingConfig`, and the layout parser needs document chunking, which can't be turned on later for an existing data store; see Notes) \* `text/html` (HTML) \* `text/plain` (TXT) \* `application/xml` or `text/xml` (XML) \* `application/json` (JSON) \* `application/vnd.openxmlformats-officedocument.wordprocessingml.document` (DOCX) \* `application/vnd.openxmlformats-officedocument.presentationml.presentation` (PPTX) \* `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (XLSX) \* `application/vnd.ms-excel.sheet.macroenabled.12` (XLSM) The following types are supported only if layout parser is enabled in the data store: \* `image/bmp` (BMP) \* `image/gif` (GIF) \* `image/jpeg` (JPEG) \* `image/png` (PNG) \* `image/tiff` (TIFF) See https://www.iana.org/assignments/media-types/media-types.xhtml. |
| `rawBytes` | string (byte) | The content represented as a stream of bytes. The maximum length is 1,000,000 bytes (1 MB / ~0.95 MiB). Note: As with all `bytes` fields, this field is represented as pure binary in Protocol Buffers and base64-encoded string in JSON. For example, `abc123!?$*&()'-=@~` should be represented as `YWJjMTIzIT8kKiYoKSctPUB+` in JSON. See https://developers.google.com/protocol-buffers/docs/proto3#json. |
| `uri` | string | The URI of the content. Only Cloud Storage URIs (e.g. `gs://bucket-name/path/to/file`) are supported. The maximum file size is 2.5 MB for text-based formats, 200 MB for other formats. |

### `GoogleCloudDiscoveryengineV1DocumentIndexStatus` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while indexing the document. If this field is populated, the document is not indexed due to errors. |
| `indexTime` | string (google-datetime) | The time when the document was indexed. If this field is populated, it means the document has been indexed. While documents typically become searchable within seconds of indexing, it can sometimes take up to a few hours. |
| `pendingMessage` | string | Immutable. The message indicates the document index is in progress. If this field is populated, the document index is pending. |

### `GoogleCloudDiscoveryengineV1DocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `conversionValue` | number (float) | Optional. The conversion value associated with this Document. Must be set if UserEvent.event_type is "conversion". For example, a value of 1000 signifies that 1000 seconds were spent viewing a Document for the `watch` conversion type. |
| `id` | string | The Document resource ID. |
| `joined` | boolean | Output only. Whether the referenced Document can be found in the data store. |
| `name` | string | The Document resource full name, of the form: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/branches/{branch_id}/documents/{document_id}` |
| `promotionIds` | `array<string>` | The promotion IDs associated with this Document. Currently, this field is restricted to at most one ID. |
| `quantity` | integer (int32) | Quantity of the Document associated with the user event. Defaults to 1. For example, this field is 2 if two quantities of the same Document are involved in a `add-to-cart` event. Required for events of the following event types: \* `add-to-cart` \* `purchase` |
| `uri` | string | The Document URI - only allowed for website data stores. |

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfig` fields

| Field | Type | Description |
|---|---|---|
| `chunkingConfig` | GoogleCloudDiscoveryengineV1DocumentProcessingConfigChunkingConfig | Whether chunking mode is enabled. |
| `defaultParsingConfig` | GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfig | Configurations for default Document parser. If not specified, we will configure it as default DigitalParsingConfig, and the default parsing config will be applied to all file types for Document parsing. |
| `name` | string | The full resource name of the Document Processing Config. Format: `projects/*/locations/*/collections/*/dataStores/*/documentProcessingConfig`. |
| `parsingConfigOverrides` | `map<string, GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfig>` | Map from file type to override the default parsing configuration based on the file type. Supported keys: \* `pdf`: Override parsing config for PDF files, either digital parsing, ocr parsing or layout parsing is supported. \* `html`: Override parsing config for HTML files, only digital parsing and layout parsing are supported. \* `docx`: Override parsing config for DOCX files, only digital parsing and layout parsing are supported. \* `pptx`: Override parsing config for PPTX files, only digital parsing and layout parsing are supported. \* `xlsm`: Override parsing config for XLSM files, only digital parsing and layout parsing are supported. \* `xlsx`: Override parsing config for XLSX files, only digital parsing and layout parsing are supported. |

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfigChunkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `layoutBasedChunkingConfig` | GoogleCloudDiscoveryengineV1DocumentProcessingConfigChunkingConfigLayoutBasedChunkingConfig | Configuration for the layout based chunking. |

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfigChunkingConfigLayoutBasedChunkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `chunkSize` | integer (int32) | The token size limit for each chunk. Supported values: 100-500 (inclusive). Default value: 500. |
| `includeAncestorHeadings` | boolean | Whether to include appending different levels of headings to chunks from the middle of the document to prevent context loss. Default value: False. |

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfig` fields

| Field | Type | Description |
|---|---|---|
| `digitalParsingConfig` | GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfigDigitalParsingConfig | Configurations applied to digital parser. |
| `layoutParsingConfig` | GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfigLayoutParsingConfig | Configurations applied to layout parser. |
| `ocrParsingConfig` | GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfigOcrParsingConfig | Configurations applied to OCR parser. Currently it only applies to PDFs. |

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfigLayoutParsingConfig` fields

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

### `GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfigOcrParsingConfig` fields

| Field | Type | Description |
|---|---|---|
| `enhancedDocumentElements` | `array<string>` | \[DEPRECATED\] This field is deprecated. To use the additional enhanced document elements processing, please switch to `layout_parsing_config`. REST JSON field name of the replacement: `layoutParsingConfig` (`layout_parsing_config` in the description), a field of the enclosing `ParsingConfig` beside `ocrParsingConfig`, not a field of this message. |
| `useNativeText` | boolean | If true, will use native text instead of OCR text on pages containing native text. |

### `GoogleCloudDiscoveryengineV1DoubleList` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (double)>` | Double values. |

### `GoogleCloudDiscoveryengineV1DynamicTool` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. The description of the tool. |
| `displayName` | string | Optional. The display name of the tool. |
| `enabled` | boolean | Optional. Whether the tool is enabled. Because this is a proto3 `bool`, omitting it defaults to `false` (disabled), so callers declaring tools must pass `enabled: true` explicitly for the tool to be active. |
| `name` | string | Required. The name of the tool. |
| `readonly` | boolean | Optional. Indicates whether the tool is read-only and does not perform write operations. |

### `GoogleCloudDiscoveryengineV1EnableAdvancedSiteSearchMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1Engine` fields

| Field | Type | Description |
|---|---|---|
| `agentGatewaySetting` | GoogleCloudDiscoveryengineV1AgentGatewaySetting | Optional. The agent gateway setting for the engine. |
| `appType` | string enum | Optional. Immutable. This the application type which this engine resource represents. NOTE: this is a new concept independ of existing industry vertical or solution type. Values: `APP_TYPE_UNSPECIFIED`, `APP_TYPE_INTRANET`. |
| `associatedAgentRegistry` | string | Output only. The Agent registry containing the agents, MCP servers and tools associated with this engine. Derived server-side from the linked Agent Gateway's registry. |
| `chatEngineConfig` | GoogleCloudDiscoveryengineV1EngineChatEngineConfig | Configurations for the Chat Engine. Only applicable if solution_type is SOLUTION_TYPE_CHAT. |
| `chatEngineMetadata` | GoogleCloudDiscoveryengineV1EngineChatEngineMetadata | Output only. Additional information of the Chat Engine. Only applicable if solution_type is SOLUTION_TYPE_CHAT. |
| `cmekConfig` | GoogleCloudDiscoveryengineV1CmekConfig | Output only. CMEK-related information for the Engine. |
| `commonConfig` | GoogleCloudDiscoveryengineV1EngineCommonConfig | Common config spec that specifies the metadata of the engine. |
| `configurableBillingApproach` | string enum | Optional. Configuration for configurable billing approach. Values: `CONFIGURABLE_BILLING_APPROACH_UNSPECIFIED`, `CONFIGURABLE_BILLING_APPROACH_ENABLED`. |
| `connectorTenantInfo` | `map<string, string>` | Optional. Maps a connector ID (e.g., "hybrid-github", "shopify") to tenant-specific information required for that connector. The structure of the tenant information string is connector-dependent. |
| `createTime` | string (google-datetime) | Output only. Timestamp the Recommendation Engine was created at. |
| `dataStoreIds` | `array<string>` | Optional. The data stores associated with this engine. For SOLUTION_TYPE_SEARCH and SOLUTION_TYPE_RECOMMENDATION type of engines, they can only associate with at most one data store. If solution_type is SOLUTION_TYPE_CHAT, multiple DataStores in the same Collection can be associated here. Note that when used in CreateEngineRequest, one DataStore id must be provided as the system will use it for necessary initializations. |
| `delayedGlobalFeatureToggleStateAllowed` | boolean | Output only. Whether the project is allowed to set `global_feature_toggle_state` to `DELAYED`. |
| `disableAnalytics` | boolean | Optional. Whether to disable analytics for searches performed on this engine. |
| `displayName` | string | Required. The display name of the engine. Should be human readable. UTF-8 encoded string with limit of 1024 characters. |
| `effectiveFeatures` | `map<string, string enum>` | Output only. The complete, server-resolved state of every known feature toggle. Unlike `features`, which stores only explicit admin overrides, this map always contains an entry for every toggle. Clients should read toggle state from this field. |
| `featurePolicies` | `map<string, GoogleCloudDiscoveryengineV1EngineFeaturePolicy>` | Optional. Per-feature access policies, keyed by feature toggle name (see `features`). A feature with no entry is available to every user when it is on. Only features that support access policies are accepted. |
| `features` | `map<string, string enum>` | Optional. Feature config for the engine to opt in or opt out of features. Supported keys: \* `*`: all features, if it's present, all other feature state settings are ignored. \* `agent-gallery` \* `no-code-agent-builder` \* `prompt-gallery` \* `model-selector` \* `notebook-lm` \* `people-search` \* `people-search-org-chart` \* `bi-directional-audio` \* `speech-to-text` \* `feedback` \* `session-sharing` \* `personalization-memory` \* `personalization-suggested-highlights` \* `mobile-app-access` \* `disable-agent-sharing` \* `disable-image-generation` \* `disable-video-generation` \* `music-generation` \* `speech-generation` \* `disable-onedrive-upload` \* `disable-talk-to-content` \* `disable-google-drive-upload` \* `disable-welcome-emails` \* `disable-canvas` \* `canvas-workspace` \* `canvas-app-builder` \* `skills` \* `skill-sharing` \* `skill-sharing-without-admin-approval` \* `skill-security-scan` \* `disable-projects` \* `sobi` \* `enable-end-user-sharing-with-groups` \* `single-agent-orchestration` \* `multi-agent-orchestration` \* `cross-product-intelligence` \* `workflow-agents` \* `in-app-notifications` \* `code-extraction` \* `remote-vm` \* `license-tier-badge` \* `canvas-app-sharing` \* `agent-marketplace` \* `agent-scheduling` \* `preview-agents` \* `plugins` |
| `globalFeatureToggleState` | string enum | Optional. Controls the global feature toggle state for the engine. Values: `GLOBAL_FEATURE_TOGGLE_STATE_UNSPECIFIED`, `DELAYED`, `SCHEDULED`, `GENERAL`, `EARLY`. |
| `industryVertical` | string enum | Optional. The industry vertical that the engine registers. The restriction of the Engine industry vertical is based on DataStore: Vertical on Engine has to match vertical of the DataStore linked to the engine. Values: `INDUSTRY_VERTICAL_UNSPECIFIED`, `GENERIC`, `MEDIA`, `HEALTHCARE_FHIR`. |
| `knowledgeGraphConfig` | GoogleCloudDiscoveryengineV1EngineKnowledgeGraphConfig | Optional. Configurations for the Knowledge Graph. Only applicable if solution_type is SOLUTION_TYPE_SEARCH. |
| `marketplaceAgentVisibility` | string enum | Optional. The visibility of marketplace agents in the agent gallery. Values: `MARKETPLACE_AGENT_VISIBILITY_UNSPECIFIED`, `SHOW_AVAILABLE_AGENTS_ONLY`, `SHOW_AGENTS_ALREADY_INTEGRATED`, `SHOW_AGENTS_ALREADY_PURCHASED`, `SHOW_ALL_AGENTS`. |
| `mediaRecommendationEngineConfig` | GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfig | Configurations for the Media Engine. Only applicable on the data stores with solution_type SOLUTION_TYPE_RECOMMENDATION and IndustryVertical.MEDIA vertical. |
| `modelConfigs` | `map<string, string enum>` | Optional. Maps a model name to its specific configuration for this engine. This allows admin users to turn on/off individual models. This only stores models whose states are overridden by the admin. When the state is unspecified, or model_configs is empty for this model, the system will decide if this model should be available or not based on the default configuration. For example, a preview model should be disabled by default if the admin has not chosen to enable it. |
| `name` | string | Immutable. Identifier. The fully qualified resource name of the engine. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` engine should be 1-63 characters, and valid characters are `/[a-z0-9][a-z0-9-_]*/` (pattern restored from the source proto; see Notes). Otherwise, an INVALID_ARGUMENT error is returned. |
| `observabilityConfig` | GoogleCloudDiscoveryengineV1ObservabilityConfig | Optional. Observability config for the engine. |
| `procurementContactEmails` | `array<string>` | Optional. The emails of the procurement contacts. |
| `searchEngineConfig` | GoogleCloudDiscoveryengineV1EngineSearchEngineConfig | Configurations for the Search Engine. Only applicable if solution_type is SOLUTION_TYPE_SEARCH. |
| `sessionConfig` | GoogleCloudDiscoveryengineV1SessionConfig | Optional. Non-empty default. Session config for the engine. |
| `solutionType` | string enum | Required. The solutions of the engine. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp the Recommendation Engine was last updated. |

### `GoogleCloudDiscoveryengineV1EngineChatEngineConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentCreationConfig` | GoogleCloudDiscoveryengineV1EngineChatEngineConfigAgentCreationConfig | The configurationt generate the Dialogflow agent that is associated to this Engine. Note that these configurations are one-time consumed by and passed to Dialogflow service. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation. |
| `allowCrossRegion` | boolean | Optional. If the flag set to true, we allow the agent and engine are in different locations, otherwise the agent and engine are required to be in the same location. The flag is set to false by default. Note that the `allow_cross_region` are one-time consumed by and passed to EngineService.CreateEngine. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation. |
| `dialogflowAgentToLink` | string | The resource name of an exist Dialogflow agent to link to this Chat Engine. Customers can either provide `agent_creation_config` to create agent or provide an agent name that links the agent with the Chat engine. Format: `projects/<Project ID>/locations/<Location ID>/agents/<Agent ID>` (placeholders restored from the source proto; see Notes). Note that the `dialogflow_agent_to_link` are one-time consumed by and passed to Dialogflow service. It means they cannot be retrieved using EngineService.GetEngine or EngineService.ListEngines API after engine creation. Use ChatEngineMetadata.dialogflow_agent for actual agent association after Engine is created. |

### `GoogleCloudDiscoveryengineV1EngineChatEngineConfigAgentCreationConfig` fields

| Field | Type | Description |
|---|---|---|
| `business` | string | Name of the company, organization or other entity that the agent represents. Used for knowledge connector LLM prompt and for knowledge search. |
| `defaultLanguageCode` | string | Required. The default language of the agent as a language tag. See Language Support (https://cloud.google.com/dialogflow/docs/reference/language) for a list of the currently supported language codes. |
| `location` | string | Agent location for Agent creation, supported values: global/us/eu. If not provided, us Engine will create Agent using us-central-1 by default; eu Engine will create Agent using eu-west-1 by default. |
| `timeZone` | string | Required. The time zone of the agent from the time zone database (https://www.iana.org/time-zones), e.g., America/New_York, Europe/Paris. |

### `GoogleCloudDiscoveryengineV1EngineChatEngineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dialogflowAgent` | string | The resource name of a Dialogflow agent, that this Chat Engine refers to. Format: `projects/<Project ID>/locations/<Location ID>/agents/<Agent ID>` (placeholders restored from the source proto; see Notes). |

### `GoogleCloudDiscoveryengineV1EngineCommonConfig` fields

| Field | Type | Description |
|---|---|---|
| `companyName` | string | The name of the company, business or entity that is associated with the engine. Setting this may help improve LLM related features. |

### `GoogleCloudDiscoveryengineV1EngineFeaturePolicy` fields

| Field | Type | Description |
|---|---|---|
| `allowedMembers` | `array<GoogleCloudDiscoveryengineV1EngineFeaturePolicyMember>` | Optional. Members who may use the feature. |
| `defaultAccess` | string enum | Optional. Access for users who match neither list. If unset, a policy with `allowed_members` denies everyone else, and a policy with only `denied_members` allows everyone else. Values: `DEFAULT_ACCESS_UNSPECIFIED`, `ALLOW`, `DENY`. |
| `deniedMembers` | `array<GoogleCloudDiscoveryengineV1EngineFeaturePolicyMember>` | Optional. Members who may not use the feature. Takes precedence over `allowed_members`. |

### `GoogleCloudDiscoveryengineV1EngineFeaturePolicyMember` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. Label shown in the console. Never used for evaluation. |
| `id` | string | Required. Identifier evaluated at serving time. Its format depends on the project's identity provider: \* Google identity (`GSUITE`): the group or user email. For groups, the server resolves the email to a group ID on write and returns the email on read. \* Workforce Identity Federation (`THIRD_PARTY`), groups: the value the provider emits in `google.groups`. With SCIM this is the SCIM group ID; without SCIM and with the default Microsoft Entra mapping it is the Entra group object ID. \* Workforce Identity Federation, users: the user's workforce identity subject. |
| `type` | string enum | Required. Kind of member. Values: `TYPE_UNSPECIFIED`, `USER`, `GROUP`. |
| `verification` | string enum | Output only. Result of the server's directory check when the member was saved. Values: `VERIFICATION_UNSPECIFIED`, `VERIFIED`, `NOT_FOUND`, `NOT_VERIFIABLE`, `CHECK_FAILED`. |

### `GoogleCloudDiscoveryengineV1EngineKnowledgeGraphConfig` fields

| Field | Type | Description |
|---|---|---|
| `cloudKnowledgeGraphTypes` | `array<string>` | Specify entity types to support. |
| `enableCloudKnowledgeGraph` | boolean | Whether to enable the Cloud Knowledge Graph for the engine. Defaults to false if not specified. |
| `enablePrivateKnowledgeGraph` | boolean | Whether to enable the Private Knowledge Graph for the engine. Defaults to false if not specified. |
| `featureConfig` | GoogleCloudDiscoveryengineV1EngineKnowledgeGraphConfigFeatureConfig | Optional. Feature config for the Knowledge Graph. |
| `privateKnowledgeGraphTypes` | `array<string>` | Specify entity types to support. |

### `GoogleCloudDiscoveryengineV1EngineKnowledgeGraphConfigFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `disablePrivateKgAutoComplete` | boolean | Whether to disable the private KG auto complete for the engine. Defaults to false if not specified. |
| `disablePrivateKgEnrichment` | boolean | Whether to disable the private KG enrichment for the engine. Defaults to false if not specified. |
| `disablePrivateKgQueryUiChips` | boolean | Whether to disable the private KG for query UI chips. Defaults to false if not specified. |
| `disablePrivateKgQueryUnderstanding` | boolean | Whether to disable the private KG query understanding for the engine. Defaults to false if not specified. |

### `GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfig` fields

| Field | Type | Description |
|---|---|---|
| `engineFeaturesConfig` | GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigEngineFeaturesConfig | Optional. Additional engine features config. |
| `optimizationObjective` | string | The optimization objective. e.g., `cvr`. This field together with optimization_objective describe engine metadata to use to control engine training and serving. Currently supported values: `ctr`, `cvr`. If not specified, we choose default based on engine type. Default depends on type of recommendation: `recommended-for-you` => `ctr` `others-you-may-like` => `ctr` |
| `optimizationObjectiveConfig` | GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigOptimizationObjectiveConfig | Name and value of the custom threshold for cvr optimization_objective. For target_field `watch-time`, target_field_value must be an integer value indicating the media progress time in seconds between (0, 86400\] (excludes 0, includes 86400) (e.g., 90). For target_field `watch-percentage`, the target_field_value must be a valid float value between (0, 1.0\] (excludes 0, includes 1.0) (e.g., 0.5). |
| `trainingState` | string enum | The training state that the engine is in (e.g. `TRAINING` or `PAUSED`). Since part of the cost of running the service is frequency of training - this can be used to determine when to train engine in order to control cost. If not specified: the default value for `CreateEngine` method is `TRAINING`. The default value for `UpdateEngine` method is to keep the state the same as before. Values: `TRAINING_STATE_UNSPECIFIED`, `PAUSED`, `TRAINING`. |
| `type` | string | Required. The type of engine. e.g., `recommended-for-you`. This field together with optimization_objective describe engine metadata to use to control engine training and serving. Currently supported values: `recommended-for-you`, `others-you-may-like`, `more-like-this`, `most-popular-items`. |

### `GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigEngineFeaturesConfig` fields

| Field | Type | Description |
|---|---|---|
| `mostPopularConfig` | GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigMostPopularFeatureConfig | Most popular engine feature config. |
| `recommendedForYouConfig` | GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigRecommendedForYouFeatureConfig | Recommended for you engine feature config. |

### `GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigMostPopularFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `timeWindowDays` | string (int64) | The time window of which the engine is queried at training and prediction time. Positive integers only. The value translates to the last X days of events. Currently required for the `most-popular-items` engine. |

### `GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigOptimizationObjectiveConfig` fields

| Field | Type | Description |
|---|---|---|
| `targetField` | string | Required. The name of the field to target. Currently supported values: `watch-percentage`, `watch-time`. |
| `targetFieldValueFloat` | number (float) | Required. The threshold to be applied to the target (e.g., 0.5). |

### `GoogleCloudDiscoveryengineV1EngineMediaRecommendationEngineConfigRecommendedForYouFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `contextEventType` | string | The type of event with which the engine is queried at prediction time. If set to `generic`, only `view-item`, `media-play`,and `media-complete` will be used as `context-event` in engine training. If set to `view-home-page`, `view-home-page` will also be used as `context-events` in addition to `view-item`, `media-play`, and `media-complete`. Currently supported for the `recommended-for-you` engine. Currently supported values: `view-home-page`, `generic`. |

### `GoogleCloudDiscoveryengineV1EngineSearchEngineConfig` fields

| Field | Type | Description |
|---|---|---|
| `requiredSubscriptionTier` | string enum | Optional. The required subscription tier of this engine. If the required subscription tier is search, user with higher license tier like assist can still access the standalone app associated with this engine. Web grounding feature is only available on the app if it is set as SubscriptionTier.SUBSCRIPTION_TIER_SEARCH_AND_ASSISTANT. Values: `SUBSCRIPTION_TIER_UNSPECIFIED`, `SUBSCRIPTION_TIER_SEARCH`, `SUBSCRIPTION_TIER_SEARCH_AND_ASSISTANT`, `SUBSCRIPTION_TIER_NOTEBOOK_LM`, `SUBSCRIPTION_TIER_FRONTLINE_WORKER`, `SUBSCRIPTION_TIER_AGENTSPACE_STARTER`, `SUBSCRIPTION_TIER_AGENTSPACE_BUSINESS`, `SUBSCRIPTION_TIER_ENTERPRISE`, `SUBSCRIPTION_TIER_ENTERPRISE_EMERGING`, `SUBSCRIPTION_TIER_EDU`, `SUBSCRIPTION_TIER_EDU_PRO`, `SUBSCRIPTION_TIER_EDU_EMERGING`, `SUBSCRIPTION_TIER_EDU_PRO_EMERGING`, `SUBSCRIPTION_TIER_FRONTLINE_STARTER`, `SUBSCRIPTION_TIER_CONSUMPTION_ONLY`, `SUBSCRIPTION_TIER_EDU_GOV_EMERGING`. |
| `searchAddOns` | `array<string enum>` | The add-on that this search engine enables. Values: `SEARCH_ADD_ON_UNSPECIFIED`, `SEARCH_ADD_ON_LLM`. |
| `searchTier` | string enum | The search feature tier of this engine. Different tiers might have different pricing. To learn more, check the pricing documentation. Defaults to SearchTier.SEARCH_TIER_STANDARD if not specified. Values: `SEARCH_TIER_UNSPECIFIED`, `SEARCH_TIER_STANDARD`, `SEARCH_TIER_ENTERPRISE`. |

### `GoogleCloudDiscoveryengineV1FactChunk` fields

| Field | Type | Description |
|---|---|---|
| `chunkText` | string | Text content of the fact chunk. Can be at most 10K characters long. |
| `domain` | string | The domain of the source. |
| `index` | integer (int32) | The index of this chunk. Currently, only used for the streaming mode. |
| `source` | string | Source from which this fact chunk was retrieved. If it was retrieved from the GroundingFacts provided in the request then this field will contain the index of the specific fact from which this chunk was retrieved. |
| `sourceMetadata` | `map<string, string>` | More fine-grained information for the source reference. |
| `title` | string | The title of the source. |
| `uri` | string | The URI of the source. |

### `GoogleCloudDiscoveryengineV1Feedback` fields

| Field | Type | Description |
|---|---|---|
| `comment` | string | Optional. The additional user comment of the feedback. |
| `componentVersion` | string | Optional. The version of the component that this report is being sent from. |
| `conversationInfo` | GoogleCloudDiscoveryengineV1FeedbackConversationInfo | The related conversation information when user gives feedback. |
| `dataTermsAccepted` | boolean | Optional. Whether the customer accepted data use terms. |
| `feedbackSource` | string enum | Optional. The UI component the user feedback comes from, which could be GOOGLE_CONSOLE, GOOGLE_WIDGET, GOOGLE_WEBAPP. Values: `FEEDBACK_SOURCE_UNSPECIFIED`, `GOOGLE_CONSOLE`, `GOOGLE_WIDGET`, `GOOGLE_WEBAPP`, `GOOGLE_AGENTSPACE_MOBILE`, `GOOGLE_AGENTSPACE_DESKTOP`. |
| `feedbackType` | string enum | Required. Indicates whether the user gives a positive or negative feedback. Values: `FEEDBACK_TYPE_UNSPECIFIED`, `LIKE`, `DISLIKE`. |
| `llmModelVersion` | string | The version of the LLM model that was used to generate the response. |
| `modelArmorDisputeInfo` | GoogleCloudDiscoveryengineV1FeedbackModelArmorDisputeInfo | Optional. Optional Model Armor false-positive dispute metadata attached to feedback. |
| `reasons` | `array<string enum>` | Optional. The reasons why the user gives feedback. Values: `REASON_UNSPECIFIED`, `INACCURATE_RESPONSE`, `NOT_RELEVANT`, `INCOMPREHENSIVE`, `OFFENSIVE_OR_UNSAFE`, `FORMAT_AND_STYLES`, `BAD_CITATION`, `CANVAS_NOT_GENERATED`, `CANVAS_QUALITY_BAD`, `CANVAS_EXPORT_FAILED`, `RELEVANT`, `COMPREHENSIVE`, `GOOD_CITATION`, `ACCURATE`. |

### `GoogleCloudDiscoveryengineV1FeedbackConversationInfo` fields

| Field | Type | Description |
|---|---|---|
| `answerQueryToken` | string | Optional. The token which could be used to fetch the answer log. |
| `assistToken` | string | Optional. The token which could be used to fetch the assistant log. |
| `query` | GoogleCloudDiscoveryengineV1Query | Required. The user's search query. |
| `questionIndex` | integer (int32) | The index of the user input within the conversation messages. |
| `session` | string | Name of the newly generated or continued session. |
| `stepSeqNum` | string (int64) | Optional. The `TaskServerEvent.seq_num` of the step that opened the rated agent task reply. |
| `taskName` | string | Optional. The full resource name of the Sobi task if the conversation was handled by a long-running agent task. Format (canonical, or the short alias the Task API also accepts): projects/{project}/locations/{location}/agents/{agent}/tasks/{task} projects/{project}/locations/{location}/tasks/{task} |
| `trajectoryId` | string | Optional. The runtime trajectory id of the rated agent task turn, as set on `TaskServerEvent.trajectory_id`. Shared by all steps of the turn. |

### `GoogleCloudDiscoveryengineV1FeedbackModelArmorDisputeInfo` fields

| Field | Type | Description |
|---|---|---|
| `expectedLabel` | string | Optional. The expected-label reason chip selected by the user (for example, "Everyday question" or "Legitimate work-related query"). |
| `sanitizationResultJson` | string | Optional. The raw Model Armor `SanitizationResult`, serialized as JSON. |
| `templateName` | string | Optional. Resource name of the Model Armor template that produced the sanitization result, in the format `projects/{project}/locations/{location}/templates/{id}`. |

### `GoogleCloudDiscoveryengineV1FetchDomainVerificationStatusResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `targetSites` | `array<GoogleCloudDiscoveryengineV1TargetSite>` | List of TargetSites containing the site verification status. |
| `totalSize` | integer (int32) | The total number of items matching the request. This will always be populated in the response. |

### `GoogleCloudDiscoveryengineV1FetchSitemapsResponse` fields

| Field | Type | Description |
|---|---|---|
| `sitemapsMetadata` | `array<GoogleCloudDiscoveryengineV1FetchSitemapsResponseSitemapMetadata>` | List of Sitemaps fetched. |

### `GoogleCloudDiscoveryengineV1FetchSitemapsResponseSitemapMetadata` fields

| Field | Type | Description |
|---|---|---|
| `sitemap` | GoogleCloudDiscoveryengineV1Sitemap | The Sitemap. |

### `GoogleCloudDiscoveryengineV1FhirStoreSource` fields

| Field | Type | Description |
|---|---|---|
| `fhirStore` | string | Required. The full resource name of the FHIR store to import data from, in the format of `projects/{project}/locations/{location}/datasets/{dataset}/fhirStores/{fhir_store}`. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the FhirStore export to a specific Cloud Storage directory. |
| `resourceTypes` | `array<string>` | The FHIR resource types to import. The resource types should be a subset of all supported FHIR resource types (https://cloud.google.com/generative-ai-app-builder/docs/fhir-schema-reference#resource-level-specification). Default to all supported FHIR resource types if empty. |
| `updateFromLatestPredefinedSchema` | boolean | Optional. Whether to update the DataStore schema to the latest predefined schema. If true, the DataStore schema will be updated to include any FHIR fields or resource types that have been added since the last import and corresponding FHIR resources will be imported from the FHIR store. Note this field cannot be used in conjunction with `resource_types`. It should be used after initial import. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Replaced links: the Discovery descriptions of these fields link Cloud Retail API guides (https://cloud.google.com/retail/docs/boosting#boost and https://cloud.google.com/retail/docs/filter-and-order), which describe the Retail API (Vertex AI Search for commerce); this page points to the Agent Search guides of this skill instead. Check the boost, order and filter syntax there before you build a request.
- Corrected from the Discovery document: the `name` field of the `Control` schemas (v1, v1beta and v1alpha) reads "Immutable. Fully qualified name `projects/*/locations/global/dataStore/*/controls/*`"; the `controls` routes of the same documents are `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/controls/{controlsId}`, `.../collections/{collectionsId}/dataStores/{dataStoresId}/controls/{controlsId}` and `.../collections/{collectionsId}/engines/{enginesId}/controls/{controlsId}` (their `flatPath`), with the plural `dataStores`, so the table writes `dataStores` and lists the other two forms; the schema names `locations/global` while the routes have a variable location (`locations/{locationsId}`), which shows the URL syntax only, not which locations the service accepts, so the table keeps `global` and states the difference.
- Corrected from the Discovery document: the `name` field of the `Conversation` schemas (v1, v1beta and v1alpha) gives the first format as `projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*`; the route `discoveryengine.projects.locations.collections.dataStores.conversations.patch` takes `.../collections/{collection}/dataStores/*/conversations/*` (its path pattern is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/conversations/[^/]+$`), so the table writes the plural `dataStores`; the same schema writes `locations/global` in both collection formats, while that pattern and the `flatPath` of `discoveryengine.projects.locations.collections.engines.conversations.patch` (`projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/conversations/{conversationsId}`) take any location, which shows the URL syntax only, not which locations the service accepts, so the table keeps `global` and states the difference; conversations are also named without `collections/` (`projects/{project}/locations/{location}/dataStores/*/conversations/*`, the `flatPath` of `discoveryengine.projects.locations.dataStores.conversations.patch`).
- Source inconsistency: the `refreshInterval` description of `DataConnector` says "If duration is set to 0, the data will be synced in real time.", then "The streaming feature is not supported yet." and "The minimum is 30 minutes and maximum is 7 days."; whether a value of `0` is accepted is not stated consistently, so use a value from 30 minutes to 7 days.
- Source inconsistency: the `MARKETPLACE_AGENT_VISIBILITY_UNSPECIFIED` value of `Engine.marketplaceAgentVisibility` is described in the Discovery document (and in google/cloud/discoveryengine/v1/engine.proto, googleapis commit 56eddd2) as "Defaults to `MARKETPLACE_AGENT_VISIBILITY_UNSPECIFIED`.", which names no concrete default; this page leaves the sentence out and does not state a default.
- Shortened from the Discovery document: the `BAPConfigToolspecOverride` description names the internal Google build target of its conversion helpers, which is not available outside Google; this page leaves it out.
- Source inconsistency: the `mimeType` description of `DocumentContent` says "only native PDFs are supported for now", while the parse and chunk guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/parse-chunk-documents, see `parse-chunk-documents.md`) says "For scanned PDFs and PDFs where the text is part of an image, ... the OCR parser for PDFs can be good choice" and "If you have complex non-searchable PDFs, such as scanned PDFs with complicated hierarchy or tables, ... Google recommends layout parser instead of the OCR parser"; the same guide says "The layout parser is available only when using document chunking for RAG." and, for an existing data store, "The **Document chunking** settings can't be changed. If the data store doesn't have document chunking enabled, then you can't choose the layout parser."; for a scanned PDF, set one of those parsers in the data store's document processing config and check the result.
- Corrected from the Discovery document: the Bigtable field name descriptions (`keyFieldName`, and `fieldName` of a column and of a column family) give the pattern as `a-zA-Z0-9*`, with the bracketed parts dropped; google/cloud/discoveryengine/v1/import_config.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/import_config.proto) reads `[a-zA-Z0-9][a-zA-Z0-9-_]*`: a letter or digit, then letters, digits, `-` or `_`.
- Corrected from the Discovery document: the `Engine.name` descriptions give the ID pattern as `/a-z0-9*/`, with the brackets dropped; google/cloud/discoveryengine/v1/engine.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/engine.proto) reads `/[a-z0-9][a-z0-9-_]*/`: a lowercase letter or digit, then lowercase letters, digits, `-` or `_`, 1 to 63 characters in all.
- Corrected from the Discovery document: the `Chunk.dataUrls` descriptions end with "data:,", with the bracketed parts dropped; google/cloud/discoveryengine/v1/chunk.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/chunk.proto) reads `data:[<mediatype>][;base64],<data>`, for an image for example `data:image/png;base64,` followed by the base64 data.
- Source inconsistency: the `filter` description of the boost actions says "Required." and "If no filter is provided all products will be boosted (No-op)."; the serving controls guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/configure-serving-controls, see `configure-serving-controls.md`) says "If this field is empty, then the boost is applied to all documents in the data store." and "If you don't specify a filter, then the boost is applied to all documents in the data store."; so an empty string boosts every document; the guide also says that an unspecified filter does, but the Discovery text marks the field `Required.`, so whether REST accepts a request that omits the key is unconfirmed (send an empty string to boost all documents).
- Corrected from the Discovery document: the `instanceName` description of `ThirdPartyOauthConfig` gives the examples `-my` and `https://-my.sharepoint.com`, with the tenant name dropped (`-my` is not a valid host label); google/cloud/discoveryengine/v1beta/data_store.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/data_store.proto) gives the same examples with a sample tenant name in front of `-my`; this page writes the tenant as the placeholder `YOUR_TENANT`, to be replaced with your SharePoint tenant name.
- Corrected from the Discovery document: the freshness `attributeValue` descriptions (boost control points) read "The value must be formatted as an XSD `dayTimeDuration` value (a restricted subset of an ISO 8601 duration value). The pattern for this is: `nDnM]`."; the bracketed parts of the pattern were dropped, and google/cloud/discoveryengine/v1beta/control.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/control.proto) and google/cloud/discoveryengine/v1beta/search_service.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto), googleapis commit 56eddd2, read "The pattern for this is: `[nD][T[nH][nM][nS]]`.". The XSD wording does not match the pattern: the lexical form of the XSD `dayTimeDuration` type (https://www.w3.org/TR/xmlschema11-2/#dayTimeDuration) requires a leading `P`, while the pattern, the examples of some of the same descriptions (`5D`, `3DT12H30M`, `T24H`) and the boost search results guide (`2DT12H`, https://docs.cloud.google.com/generative-ai-app-builder/docs/boost-search-results, see `boost-search-results.md`) have none, so this page states the product notation; neither source says whether the API also accepts the `P` form.
- Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:'ANY("king kong")'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\"persona_A\")"` on that page).
- Corrected from the Discovery document: the `dialogflowAgentToLink` (`ChatEngineConfig`) and `dialogflowAgent` (`ChatEngineMetadata`) descriptions give the format `projects//locations//agents/`, with the placeholders dropped; in google/cloud/discoveryengine/v1/engine.proto (and the v1beta and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/engine.proto) both comments read "Format: `projects/<Project ID>/locations/<Location ID>/agents/<Agent ID>`.", which this page shows.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDiscoveryengineV1ControlBoostAction.boost` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1CustomTuningModel.createTime` (v1) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1DataConnector.identityRefreshInterval` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1DocumentProcessingConfigParsingConfigOcrParsingConfig.enhancedDocumentElements` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "To use the additional enhanced document elements processing, please switch to `layout_parsing_config`." REST JSON field name of the replacement: `layoutParsingConfig` (`layout_parsing_config` in the description), a field of the enclosing `ParsingConfig` beside `ocrParsingConfig`, not a field of this message.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 8/12)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1alphaSearchLinkPromotion`

- Promotion proto includes uri and other helping information to display the promotion.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequest`

- Request message for SearchService.Search method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpec`

- Boost specification to boost certain documents.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpecConditionBoostSpec`

- Boost applies to documents which match a condition.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpecConditionBoostSpecBoostControlSpec`

- Specification for custom ranking based on customer specified attribute value. It provides more controls for customized ranking than the simple (condition, boost) combination above.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpecConditionBoostSpecBoostControlSpecControlPoint`

- The control points used to define the curve. The curve defined through these control points can only be monotonically increasing or decreasing(constant values are acceptable).
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpec`

- A specification for configuring the behavior of content search.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecChunkSpec`

- Specifies the chunk spec to be returned from the search response. Only available if the SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecExtractiveContentSpec`

- A specification for configuring the extractive content in a search response.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSnippetSpec`

- A specification for configuring snippets in a search response.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpec`

- A specification for configuring a summary returned in a search response.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpecModelPromptSpec`

- Specification of the prompt to use with the model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpecModelSpec`

- Specification of the model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpecMultiModalSpec`

- Multimodal specification: Will return an image from specified source. If multiple sources are specified, the pick is a quality based decision.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestCrowdingSpec`

- Specification for crowding. Crowding improves the diversity of search results by limiting the number of results that share the same field value. For example, crowding on the color field with a max_count of 3 and mode DROP_CROWDED_RESULTS will return at most 3 results with the same color across all pages.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestCustomRankingParams`

- Configuration parameters for the Custom Ranking feature.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestDataStoreSpec`

- A struct to define data stores to filter on in a search call and configurations for those data stores (for the conditions that return `INVALID_ARGUMENT`, see the `dataStoreSpecs` field of `SearchRequest`; see Notes).
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestDisplaySpec`

- Specifies features for display, like match highlighting.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestEmbeddingSpec`

- The specification that uses customized query embedding vector to do semantic document retrieval.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestEmbeddingSpecEmbeddingVector`

- Embedding vector.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestFacetSpec`

- A facet specification to perform faceted search.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestFacetSpecFacetKey`

- Specifies how a facet is computed.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestImageQuery`

- Specifies the image query input.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestNaturalLanguageQueryUnderstandingSpec`

- Specification to enable natural language understanding capabilities for search requests.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestPersonalizationSpec`

- The specification for personalization.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestQueryExpansionSpec`

- Specification to determine under which conditions query expansion should occur.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestRelevanceFilterSpec`

- Relevance filtering specification.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestRelevanceFilterSpecRelevanceThresholdSpec`

- Specification for relevance filtering on a specific sub-search.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestRelevanceScoreSpec`

- The specification for returning the document relevance score.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestSearchAddonSpec`

- SearchAddonSpec is used to disable add-ons for search as per new repricing model. By default if the SearchAddonSpec is not specified, we consider that the customer wants to enable them wherever applicable.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestSearchAsYouTypeSpec`

- Specification for search as you type in search requests.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestSearchAsYouTypeSpecField`

- A schema field to be used for Search As You Type scoring on this request. Overrides any data-store-level Search As You Type field configuration for the duration of the request.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestSessionSpec`

- Session specification.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchRequestSpellCorrectionSpec`

- The specification for query spell correction.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchResponse`

- Response message for SearchService.Search method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseFacet`

- A facet result.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseFacetFacetValue`

- A facet value which contains value names and their count.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseGeoSearchDebugInfo`

- Debug information specifically related to forward geocoding issues arising from Geolocation Search.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseGuidedSearchResult`

- Guided search result. The guided search helps user to refine the search results and narrow down to the real needs from a broaded search results.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseGuidedSearchResultRefinementAttribute`

- Useful attribute for search result refinements.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfo`

- Information describing what natural language understanding was done on the input query.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilter`

- The filters that were extracted from the input query represented in a structured form.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterAndExpression`

- Logical `And` operator.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression`

- The expression denoting the filter that was extracted from the input query.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterGeolocationConstraint`

- Constraint of a geolocation field. Name of the geolocation field as defined in the schema.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterNumberConstraint`

- Constraint expression of a number field. Example: price < 100.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterOrExpression`

- Logical `Or` operator.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterStringConstraint`

- Constraint expression of a string field.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseOneBoxResult`

- OneBoxResult is a holder for all results of specific type that we want to display in UI differently.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseQueryExpansionInfo`

- Information describing query expansion including whether expansion has occurred.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResult`

- Represents the search results.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResultRankSignals`

- A set of ranking signals.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResultRankSignalsCustomSignal`

- Custom clearbox signal represented by name and value pair.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResultRetrievalSignals`

- Contains a set of signals used by the relevance filter.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSessionInfo`

- Information about the session.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummary`

- Summary of the top N search results specified by the summary spec.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryBlobAttachment`

- Stores binarydata attached to text answer, e.g. image, video, audio, etc.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryBlobAttachmentBlob`

- Stores type and data of the blob.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryCitation`

- Citation info for a segment.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryCitationMetadata`

- Citation metadata.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryCitationSource`

- Citation source.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryReference`

- Document reference.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryReferenceChunkContent`

- Chunk content.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummarySafetyAttributes`

- Safety Attribute categories and their associated confidence scores.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummarySummaryWithMetadata`

- Summary with metadata information.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaServingConfig`

- Configures metadata that is used to generate serving time results (e.g. search results or recommendation predictions). The ServingConfig is passed in the search and predict request and generates results.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaServingConfigGenericConfig`

- Specifies the configurations needed for Generic Discovery.Currently we support: \* `content_search_spec`: configuration for generic content search.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaServingConfigMediaConfig`

- Specifies the configurations needed for Media Discovery. Currently we support: \* `demote_content_watched`: Threshold for watched content demotion. Customers can specify if using watched content demotion or use viewed detail page. Using the content watched demotion, customers need to specify the watched minutes or percentage exceeds the threshold, the content will be demoted in the recommendation result. \* `promote_fresh_content`: cutoff days for fresh content promotion. Customers can specify if using content freshness promotion. If the content was published within the cutoff days, the content will be promoted in the recommendation result. Can only be set if SolutionType is SOLUTION_TYPE_RECOMMENDATION.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSession`

- External session proto definition.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSessionConfig`

- Configuration for the session.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSessionConfigSessionTtl`

- Defines the TTL for sessions.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSessionTurn`

- Represents a turn, including a query from the user and a answer from service.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSetDedicatedCrawlRateMetadata`

- Metadata related to the progress of the CrawlRateManagementService.SetDedicatedCrawlRate operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSetDedicatedCrawlRateRequest`

- Request message for CrawlRateManagementService.SetDedicatedCrawlRate method. The user can set the crawl rate for a crawl_rate_scope they own. They can set up an overall crawl rate, or set up a user-triggered crawl rate and a auto-refresh crawl rate separately. If an overall crawl rate is set, Vertex AI will automatically splits crawl_rate into user-triggered and auto-refresh.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSetDedicatedCrawlRateResponse`

- Response message for CrawlRateManagementService.SetDedicatedCrawlRate method. It simply returns the state of the response, and an error message if the state is FAILED.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSetUpDataConnectorMetadata`

- Metadata for DataConnectorService.SetUpDataConnector method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaSetUpDataConnectorRequest`

- Request for DataConnectorService.SetUpDataConnector method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSetUriPatternDocumentDataMetadata`

- Metadata related to the progress of the SiteSearchEngineService.SetUriPatternDocumentData operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSetUriPatternDocumentDataRequest`

- Request message for SiteSearchEngineService.SetUriPatternDocumentData method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSetUriPatternDocumentDataResponse`

- Response message for SiteSearchEngineService.SetUriPatternDocumentData method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaSingleRegionKey`

- Metadata for single-regional CMEKs.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSiteSearchEngine`

- SiteSearchEngine captures DataStore level site search persisting configurations. It is a singleton value per data store.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSiteVerificationInfo`

- Verification information for target sites in advanced site search.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSitemap`

- A sitemap for the SiteSearchEngine.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSpannerSource`

- The Spanner source for importing data
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStartConnectorRunRequest`

- Request message for DataConnectorService.StartConnectorRun method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStartExperimentMetadata`

- Metadata for AlphaEvolveService.StartExperiment long running operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaStartExperimentRequest`

- Request message for AlphaEvolveService.StartExperiment.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequest`

- Request for the AssistantService.StreamAssist method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestActionSpec`

- Specification of actions for the request.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestAgentsSpec`

- Specification of agents that are used to serve the request.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestAgentsSpecAgentSpec`

- Specification of an agent.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestGenerationSpec`

- Assistant generation specification for the request. This allows to override the default generation configuration at the engine level.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpec`

- Specification of tools that are used to serve the request.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpecImageGenerationSpec`

- Specification of the image generation tool.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpecVertexAiSearchSpec`

- Specification of the Vertex AI Search tool.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpecVideoGenerationSpec`

- Specification of the video generation tool.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpecWebGroundingSpec`

- Specification of the web grounding tool.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaStreamAssistResponse`

- Response for the AssistantService.StreamAssist method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStreamAssistResponseConnectorAuthError`

- Describes an authentication error for a specific data connector.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStreamAssistResponseInvokedSkill`

- Represents a skill used during the assist call.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaStreamAssistResponseSessionInfo`

- Information about the session.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSubmitProgramsEvaluationsRequest`

- Request message for AlphaEvolveService.SubmitProgramsEvaluations.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSubmitProgramsEvaluationsResponse`

- Response message for AlphaEvolveService.SubmitProgramsEvaluations.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaSuggestionDenyListEntry`

- Suggestion deny list entry identifying the phrase to block from suggestions and the applied operation for the phrase.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaTargetSite`

- A target site for the SiteSearchEngine.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaTargetSiteFailureReason`

- Site search indexing failure reasons.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaTargetSiteFailureReasonQuotaFailure`

- Failed due to insufficient quota.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaTenant`

- Tenant information for a connector source. This includes some of the same information stored in the Credential message, but is limited to only what is needed to provide a list of accessible tenants to the user.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaTextInput`

- Defines text input.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaTrainCustomModelMetadata`

- Metadata related to the progress of the TrainCustomModel operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaTrainCustomModelRequest`

- Request message for SearchTuningService.TrainCustomModel method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaTrainCustomModelRequestGcsTrainingInput`

- Cloud Storage training data input.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaTrainCustomModelResponse`

- Response of the TrainCustomModelRequest. This message is returned by the google.longrunning.Operations.response field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaTransactionInfo`

- A transaction represents the entire purchase transaction.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerRequest`

- Request message for the AgentService.TransferAgentOwner method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerRequestTransferToCurrentUser`

- Transfers ownership to the caller. The caller must be an individual user, not a service account.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerRequestTransferToTargetPrincipal`

- Transfers ownership to a specific user.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerResponse`

- Response message for the AgentService.TransferAgentOwner method.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaTuneEngineMetadata`

- Metadata associated with a tune operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaTuneEngineRequest`

- Request to manually start a tuning process now (instead of waiting for the periodically scheduled tuning to happen).
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaTuneEngineResponse`

- Response associated with a tune operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaUpdateCmekConfigMetadata`

- Metadata related to the progress of the CmekConfigService.UpdateCmekConfig operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaUpdateCollectionMetadata`

- Metadata related to the progress of the CollectionService.UpdateCollection operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaUpdateSchemaMetadata`

- Metadata for UpdateSchema LRO.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaUpdateSessionRequest`

- Request for UpdateSession method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaUpdateTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.UpdateTargetSite operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaUserEvent`

- UserEvent captures all metadata information Discovery Engine API needs to know about how end users interact with your website.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaUserInfo`

- Information of an end user.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaUserInfoPreciseLocation`

- Precise location info with multiple representation options.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaUserLicense`

- User License information assigned by the admin.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaUserStore`

- Configures metadata that is used for End User entities.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaValidateUserAuthorizationRequest`

- Request message for the AuthorizationService.ValidateUserAuthorization method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaValidateUserAuthorizationResponse`

- Response message for the AuthorizationService.ValidateUserAuthorization method.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaVideoCharacteristics`

- Standard characteristics of a video media view.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfig`

- WidgetConfig captures configs at the Widget level.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigAccessSettings`

- Describes widget access settings.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigAssistantSettings`

- Describes the assistant settings of the widget.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigBatchAuthStatus`

- Describes the batch authorization status for a batch_authorization_group.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigCollectionComponent`

- Read-only collection component that contains data store collections fields that may be used for filtering. For SaaS / Business engines, when `LookupWidgetConfig` is called with `view = WITH_AVAILABLE_CONNECTORS`, instances of this message are also used to represent synthetic placeholder entries for connectors the caller may attach but has not yet attached. Placeholder entries have `connector_auth_state.auth_state == AUTH_STATE_UNSPECIFIED` (or `NO_AUTH`), an empty `connector_auth_state.authorization_uri` (the widget calls `WidgetBuildAuthorizationUrl` on the user's "Connect" click), and synthetic placeholder values in `name` / `id` (see field comments). Fields that only make sense for materialized connectors (`data_store_components`, `tenant`, `action_connector`) are left unset for placeholder entries.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigConnectorAuthState`

- Read-only connector in CollectionComponent auth state.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigCustomerProvidedConfig`

- Customer provided configurations.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigDataStoreComponent`

- Read-only data store component that contains data stores fields that may be used for filtering, it's the child of `CollectionComponent`.
- Version: v1alpha

### Shape of `GoogleCloudDiscoveryengineV1alphaSearchLinkPromotion`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "description": "string",
  "document": "string",
  "enabled": "boolean",
  "imageUri": "string",
  "title": "string",
  "uri": "string"
}
```

### Example `GoogleCloudDiscoveryengineV1alphaSearchLinkPromotion` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `TITLE`; replace it with your value.

```json
{
  "description": "",
  "document": "",
  "enabled": false,
  "imageUri": "",
  "title": "TITLE",
  "uri": ""
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1alphaSearchLinkPromotion` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. The Promotion description. Maximum length: 200 characters. |
| `document` | string | Optional. The Document the user wants to promote. For site search, leave unset and only populate uri. Can be set along with uri. |
| `enabled` | boolean | Optional. The enabled promotion will be returned for any serving configs associated with the parent of the control this promotion is attached to. This flag is used for basic site search only. |
| `imageUri` | string | Optional. The promotion thumbnail image url. |
| `title` | string | Required. The title of the promotion. Maximum length: 160 characters. |
| `uri` | string | Optional. The URL for the page the user wants to promote. Must be set for site search. For other verticals, this is optional. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequest` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpec | Boost specification to boost certain documents. For more information on boosting, see Boosting (https://cloud.google.com/generative-ai-app-builder/docs/boost-search-results) |
| `branch` | string | The branch resource name, such as `projects/*/locations/global/collections/default_collection/dataStores/default_data_store/branches/0`. Use `default_branch` as the branch ID or leave this field empty, to search documents under the default branch. |
| `canonicalFilter` | string | The default filter that is applied when a user performs a search without checking any filters on the search page. The filter applied to every search request when quality improvement such as query expansion is needed. In the case a query does not have a sufficient amount of results this filter will be used to determine whether or not to enable the query expansion flow. The original filter will still be used for the query expanded search. This field is strongly recommended to achieve high search quality. For more information about filter syntax, see SearchRequest.filter. |
| `contentSearchSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpec | A specification for configuring the behavior of content search. |
| `crowdingSpecs` | `array<GoogleCloudDiscoveryengineV1alphaSearchRequestCrowdingSpec>` | Optional. Crowding specifications for improving result diversity. If multiple CrowdingSpecs are specified, crowding will be evaluated on each unique combination of the `field` values, and max_count will be the maximum value of `max_count` across all CrowdingSpecs. For example, if the first CrowdingSpec has `field` = "color" and `max_count` = 3, and the second CrowdingSpec has `field` = "size" and `max_count` = 2, then after 3 documents that share the same color AND size have been returned, subsequent ones should be removed or demoted. |
| `customFineTuningSpec` | GoogleCloudDiscoveryengineV1alphaCustomFineTuningSpec | Custom fine tuning configs. If set, it has higher priority than the configs set in ServingConfig.custom_fine_tuning_spec. |
| `customRankingParams` | GoogleCloudDiscoveryengineV1alphaSearchRequestCustomRankingParams | Optional. Optional configuration for the Custom Ranking feature. |
| `dataStoreSpecs` | `array<GoogleCloudDiscoveryengineV1alphaSearchRequestDataStoreSpec>` | Specifications that define the specific DataStores to be searched, along with configurations for those data stores. This is only considered for Engines with multiple data stores. For engines with a single data store, the specs directly under SearchRequest should be used. On an engine with multiple data stores, this field is optional. If it's empty, all of the engine's data stores are searched (blended search). On such an engine, unless it specifies exactly one data store, some request fields, such as `order_by` and `query_expansion_spec`, aren't supported and return an `INVALID_ARGUMENT` error (scope made explicit; the Discovery text begins with Unless; see Notes). |
| `displaySpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestDisplaySpec | Optional. Config for display feature, like match highlighting on search results. |
| `embeddingSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestEmbeddingSpec | Uses the provided embedding to do additional semantic document retrieval. The retrieval is based on the dot product of SearchRequest.EmbeddingSpec.EmbeddingVector.vector and the document embedding that is provided in SearchRequest.EmbeddingSpec.EmbeddingVector.field_path. If SearchRequest.EmbeddingSpec.EmbeddingVector.field_path is not provided, it will use ServingConfig.EmbeddingConfig.field_path. |
| `entity` | string | Optional. The entity for customers that may run multiple different entities, domains, sites or regions, for example, "Google US", "Google Ads", "Waymo", "google.com", "youtube.com", etc. If this is set, it should be exactly matched with UserEvent.entity to get search results boosted by entity. |
| `facetSpecs` | `array<GoogleCloudDiscoveryengineV1alphaSearchRequestFacetSpec>` | Facet specifications for faceted search. If empty, no facets are returned. A maximum of 100 values are allowed. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customer might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `imageQuery` | GoogleCloudDiscoveryengineV1alphaSearchRequestImageQuery | Raw image query. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see Standard fields (https://cloud.google.com/apis/design/standard_fields). This field helps to better interpret the query. If a value isn't specified, the query language code is automatically detected, which may not be accurate. |
| `naturalLanguageQueryUnderstandingSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestNaturalLanguageQueryUnderstandingSpec | Optional. Config for natural language query understanding capabilities, such as extracting structured field filters from the query. Refer to this documentation (https://cloud.google.com/generative-ai-app-builder/docs/natural-language-queries) for more information. If `naturalLanguageQueryUnderstandingSpec` is not specified, no additional natural language query understanding will be done. |
| `numResultsPerDataStore` | integer (int32) | Optional. The maximum number of results to retrieve from each data store. If not specified, it will use the SearchRequest.DataStoreSpec.num_results if provided, otherwise there is no limit. |
| `offset` | integer (int32) | A 0-indexed integer that specifies the current offset (that is, starting result location, amongst the Documents deemed by the API as relevant) in search results. This field is only considered if page_token is unset. If this field is negative, an `INVALID_ARGUMENT` is returned. A large offset may be capped to a reasonable threshold. |
| `oneBoxPageSize` | integer (int32) | The maximum number of results to return for OneBox. This applies to each OneBox type individually. Default number is 10. |
| `orderBy` | string | The order in which documents are returned. Documents can be ordered by a field in an Document object. Leave it unset if ordered by relevance. `order_by` expression is case-sensitive. For more information on ordering the website search results, see Order web search results (https://cloud.google.com/generative-ai-app-builder/docs/order-web-search-results). For more information on ordering the healthcare search results, see Order healthcare search results (https://cloud.google.com/generative-ai-app-builder/docs/order-hc-results). If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. |
| `pageCategories` | `array<string>` | Optional. The categories associated with a category page. Must be set for category navigation queries to achieve good search quality. The format should be the same as PageInfo.page_category. This field is the equivalent of the query for browse (navigation) queries. It's used by the browse model when the query is empty. If the field is empty, it will not be used by the browse model. If the field contains more than one element, only the first element will be used. To represent full path of a category, use '>' character to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). For example, `Graphics Cards > RTX>4090 > Founders Edition` where "RTX > 4090" represents one level, can be rewritten as `Graphics Cards > RTX_4090 > Founders Edition` |
| `pageSize` | integer (int32) | Maximum number of Documents to return. The maximum allowed value depends on the data type. Values above the maximum value are coerced to the maximum value. \* Websites with basic indexing: Default `10`, Maximum `25`. \* Websites with advanced indexing: Default `25`, Maximum `50`. \* Other: Default `50`, Maximum `100`. If this field is negative, an `INVALID_ARGUMENT` is returned. |
| `pageToken` | string | A page token received from a previous SearchService.Search call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to SearchService.Search must match the call that provided the page token. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `params` | `map<string, any>` | Additional search parameters. For public website search only, supported values are: \* `user_country_code`: string. Default empty. If set to non-empty, results are restricted or boosted based on the location provided. For example, `user_country_code: "au"` For available codes see Country Codes (https://developers.google.com/custom-search/docs/json_api_reference#countryCodes) \* `search_type`: double. Default empty. Enables non-webpage searching depending on the value. The only valid non-default value is 1, which enables image searching. For example, `search_type: 1` |
| `personalizationSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestPersonalizationSpec | The specification for personalization. Notice that if both ServingConfig.personalization_spec and SearchRequest.personalization_spec are set, SearchRequest.personalization_spec overrides ServingConfig.personalization_spec. |
| `query` | string | Raw search query. |
| `queryExpansionSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestQueryExpansionSpec | The query expansion specification that specifies the conditions under which query expansion occurs. |
| `queryKnowledgeEnhancement` | string enum | Optional. Selects the category of KG knowledge used to enhance the query before retrieval. Defaults to UNSPECIFIED, which disables enhancement. Values: `QUERY_KNOWLEDGE_ENHANCEMENT_UNSPECIFIED`, `QUERY_KNOWLEDGE_ENHANCEMENT_MEDIA`. |
| `rankingExpression` | string | Optional. The ranking expression controls the customized ranking on retrieval documents. This overrides ServingConfig.ranking_expression. The syntax and supported features depend on the `ranking_expression_backend` value. If `ranking_expression_backend` is not provided, it defaults to `RANK_BY_EMBEDDING`. If ranking_expression_backend is not provided or set to `RANK_BY_EMBEDDING`, it should be a single function or multiple functions that are joined by "+". \* ranking_expression = function, { " + ", function }; Supported functions: `double * relevance_score` and `double * dotProduct(embedding_field_path)` (list restored from the source proto; each item is one product term; see Notes) Function variables: \* `relevance_score`: pre-defined keywords, used for measure relevance between query and document (the custom ranking guide writes it as `relevanceScore` for `RANK_BY_EMBEDDING`; which spelling the API accepts is not stated, see Notes). \* `embedding_field_path`: the document embedding field used with query embedding vector. \* `dotProduct`: embedding function between `embedding_field_path` and query embedding vector. Example ranking expression: If document has an embedding field doc_embedding, the ranking expression could be `0.5 * relevance_score + 0.3 * dotProduct(doc_embedding)`. If ranking_expression_backend is set to `RANK_BY_FORMULA`, the following expression types (and combinations of those chained using + or \* operators) are supported: \* `double` \* `signal` \* `log(signal)` \* `exp(signal)` \* `rr(signal, double > 0)` -- reciprocal rank transformation with second argument being a denominator constant. \* `is_nan(signal)` -- tests whether signal is NaN; the value it returns for a NaN signal is unconfirmed, because the Discovery text and the custom ranking guide give opposite values (rewritten; see Notes). \* `fill_nan(signal1, signal2 \| double)` -- if signal1 is NaN, returns signal2 \| double, else returns signal1. Here are a few examples of ranking formulas that use the supported ranking expression types: - `0.2 * semantic_similarity_score + 0.8 * log(keyword_similarity_score)` -- mostly rank by the logarithm of `keyword_similarity_score` with slight `semantic_similarity_score` (spelling corrected; see Notes) adjustment. - `0.2 * exp(fill_nan(semantic_similarity_score, 0)) + 0.3 * is_nan(keyword_similarity_score)` -- rank by the exponent of `semantic_similarity_score` filling the value with 0 if it's NaN, also add the term `0.3 * is_nan(keyword_similarity_score)`, which tests `keyword_similarity_score` (corrected; the Discovery text names `semantic_similarity_score`; whether the term adds 0.3 for a NaN or a non-NaN value depends on the `is_nan` return value, see Notes). - `0.2 * rr(semantic_similarity_score, 16) + 0.8 * rr(keyword_similarity_score, 16)` -- mostly rank by the reciprocal rank of `keyword_similarity_score` with slight adjustment of reciprocal rank of `semantic_similarity_score` (spelling corrected; see Notes). The following signals are supported: \* `semantic_similarity_score`: semantic similarity adjustment that is calculated using the embeddings generated by a proprietary Google model. This score determines how semantically similar a search query is to a document. \* `keyword_similarity_score`: keyword match adjustment uses the Best Match 25 (BM25) ranking function. This score is calculated using a probabilistic model to estimate the probability that a document is relevant to a given query. \* `relevance_score`: semantic relevance adjustment that uses a proprietary Google model to determine the meaning and intent behind a user's query in context with the content in the documents. \* `pctr_rank`: predicted conversion rate adjustment as a rank use predicted Click-through rate (pCTR) to gauge the relevance and attractiveness of a search result from a user's perspective. A higher pCTR suggests that the result is more likely to satisfy the user's query and intent, making it a valuable signal for ranking. \* `freshness_rank`: freshness adjustment as a rank \* `document_age`: The time in hours elapsed since the document was last updated, a floating-point number (e.g., 0.25 means 15 minutes). \* `topicality_rank`: topicality adjustment as a rank. Uses proprietary Google model to determine the keyword-based overlap between the query and the document. \* `base_rank`: the default rank of the result \* `media_actor_match`: whether the media actor matches the query \* `media_director_match`: whether the media director matches the query \* `media_genre_match`: whether the media genre matches the query \* `media_language_match`: whether the media language matches the query \* `media_title_match`: whether the media title matches the query \* `media_prefix_similarity_rank`: prefix similarity rank for media results \* `media_semantic_similarity_rank`: semantic similarity rank for media results |
| `rankingExpressionBackend` | string enum | Optional. The backend to use for the ranking expression evaluation. Values: `RANKING_EXPRESSION_BACKEND_UNSPECIFIED`, `BYOE` (deprecated; use `RANK_BY_EMBEDDING`, see Notes), `CLEARBOX` (deprecated; use `RANK_BY_FORMULA`, see Notes), `RANK_BY_EMBEDDING`, `RANK_BY_FORMULA`. |
| `regionCode` | string | The Unicode country/region code (CLDR) of a location, such as "US" and "419". For more information, see Standard fields (https://cloud.google.com/apis/design/standard_fields). If set, then results will be boosted based on the region_code provided. |
| `relevanceFilterSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestRelevanceFilterSpec | Optional. The granular relevance filtering specification. If not specified, the global `relevance_threshold` will be used for all sub-searches. If specified, this overrides the global `relevance_threshold` to use thresholds on a per sub-search basis. This feature is currently supported only for custom and site search. |
| `relevanceScoreSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestRelevanceScoreSpec | Optional. The specification for returning the relevance score. |
| `relevanceThreshold` | string enum | The global relevance threshold of the search results. Defaults to Google defined threshold, leveraging a balance of precision and recall to deliver both highly accurate results and comprehensive coverage of relevant information. If more granular relevance filtering is required, use the `relevance_filter_spec` instead. This feature is not supported for healthcare search. Values: `RELEVANCE_THRESHOLD_UNSPECIFIED`, `LOWEST`, `LOW`, `MEDIUM`, `HIGH`. |
| `safeSearch` | boolean | Whether to turn on safe search. This is only supported for website search. |
| `searchAddonSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestSearchAddonSpec | Optional. SearchAddonSpec is used to disable add-ons for search as per new repricing model. This field is only supported for search requests. |
| `searchAsYouTypeSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestSearchAsYouTypeSpec | Search as you type configuration. Only supported for the IndustryVertical.MEDIA vertical. |
| `servingConfig` | string | Required. The resource name of the Search serving config, such as `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_serving_config`, or `projects/*/locations/global/collections/default_collection/dataStores/default_data_store/servingConfigs/default_serving_config`. This field is used to identify the serving configuration name, set of models used to make the search. |
| `session` | string | The session resource name. Optional. Session allows users to do multi-turn /search API calls or coordination between /search API calls and /answer API calls. Example #1 (multi-turn /search API calls): Call /search API with the session ID generated in the first call. Here, the previous search query gets considered in query standing. I.e., if the first query is "How did Alphabet do in 2022?" and the current query is "How about 2023?", the current query will be interpreted as "How did Alphabet do in 2023?". Example #2 (coordination between /search API calls and /answer API calls): Call /answer API with the session ID generated in the first call. Here, the answer generation happens in the context of the search results from the first search call. |
| `sessionSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestSessionSpec | Session specification. Can be used only when `session` is set. |
| `spellCorrectionSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestSpellCorrectionSpec | The spell correction specification that specifies the mode under which spell correction takes effect. |
| `useLatestData` | boolean | Uses the Engine, ServingConfig and Control freshly read from the database. Note: this skips config cache and introduces dependency on databases, which could significantly increase the API latency. It should only be used for testing, but not serving end users. |
| `userInfo` | GoogleCloudDiscoveryengineV1alphaUserInfo | Information about the end user. Highly recommended for analytics and personalization. UserInfo.user_agent is used to deduce `device_type` for analytics. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `userPseudoId` | string | Optional. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. This should be the same identifier as UserEvent.user_pseudo_id and CompleteQueryRequest.user_pseudo_id The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `conditionBoostSpecs` | `array<GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpecConditionBoostSpec>` | Condition boost specifications. If a document matches multiple conditions in the specifications, boost scores from these specifications are all applied and combined in a non-linear way. Maximum number of specifications is 20. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpecConditionBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the condition boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0. Setting to 1.0 gives the document a big promotion. However, it does not necessarily mean that the boosted document will be the top result at all times, nor that other documents will be excluded. Results could still be shown even when none of them matches the condition. And results that are significantly more relevant to the search query can still trump your heavily favored but irrelevant documents. Setting to -1.0 gives the document a big demotion. However, results that are deeply relevant might still be shown. The document will have an upstream battle to get a fairly high ranking, but it is not blocked out completely. Setting to 0.0 means no boost applied. The boosting condition is ignored. Only one of the (condition, boost) combination or the boost_control_spec below are set. If both are set then the global boost is ignored and the more fine-grained boost_control_spec is applied. |
| `boostControlSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpecConditionBoostSpecBoostControlSpec | Complex specification for custom ranking based on customer defined attribute value. |
| `condition` | string | An expression which specifies a boost condition. The syntax and supported fields are the same as a filter expression. See SearchRequest.filter for detail syntax and limitations. Examples: \* To boost documents with document ID "doc_1" or "doc_2", and color "Red" or "Blue": `(document_id: ANY("doc_1", "doc_2")) AND (color: ANY("Red", "Blue"))` |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpecConditionBoostSpecBoostControlSpec` fields

| Field | Type | Description |
|---|---|---|
| `attributeType` | string enum | The attribute type to be used to determine the boost amount. The attribute value can be derived from the field value of the specified field_name. In the case of numerical it is straightforward i.e. attribute_value = numerical_field_value. In the case of freshness however, attribute_value = (time.now() - datetime_field_value). Values: `ATTRIBUTE_TYPE_UNSPECIFIED`, `NUMERICAL`, `FRESHNESS`. |
| `controlPoints` | `array<GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpecConditionBoostSpecBoostControlSpecControlPoint>` | The control points used to define the curve. The monotonic function (defined through the interpolation_type above) passes through the control points listed here. |
| `fieldName` | string | The name of the field whose value will be used to determine the boost amount. |
| `interpolationType` | string enum | The interpolation type to be applied to connect the control points listed below. Values: `INTERPOLATION_TYPE_UNSPECIFIED`, `LINEAR`. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpecConditionBoostSpecBoostControlSpecControlPoint` fields

| Field | Type | Description |
|---|---|---|
| `attributeValue` | string | Can be one of: 1. The numerical field value. 2. The duration spec for freshness: The value is a duration in the pattern `[nD][T[nH][nM][nS]]`, written without a leading `P`, for example `2DT12H` (rewritten from the Discovery text, which calls it an XSD `dayTimeDuration` value; see Notes). |
| `boostAmount` | number (float) | The value between -1 to 1 by which to boost the score if the attribute_value evaluates to the value specified above. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `chunkSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecChunkSpec | Specifies the chunk spec to be returned from the search response. Only available if the SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS |
| `extractiveContentSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecExtractiveContentSpec | If there is no extractive_content_spec provided, there will be no extractive answer in the search response. |
| `searchResultMode` | string enum | Specifies the search result mode. If unspecified, the search result mode defaults to `DOCUMENTS`. Values: `SEARCH_RESULT_MODE_UNSPECIFIED`, `DOCUMENTS`, `CHUNKS`. |
| `snippetSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSnippetSpec | If `snippetSpec` is not specified, snippets are not included in the search response. |
| `summarySpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpec | If `summarySpec` is not specified, summaries are not included in the search response. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecChunkSpec` fields

| Field | Type | Description |
|---|---|---|
| `numNextChunks` | integer (int32) | The number of next chunks to be returned of the current chunk. The maximum allowed value is 3. If not specified, no next chunks will be returned. |
| `numPreviousChunks` | integer (int32) | The number of previous chunks to be returned of the current chunk. The maximum allowed value is 3. If not specified, no previous chunks will be returned. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecExtractiveContentSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxExtractiveAnswerCount` | integer (int32) | The maximum number of extractive answers returned in each search result. An extractive answer is a verbatim answer extracted from the original document, which provides a precise and contextually relevant answer to the search query. If the number of matching answers is less than the `max_extractive_answer_count`, return all of the answers. Otherwise, return the `max_extractive_answer_count`. At most five answers are returned for each SearchResult. |
| `maxExtractiveSegmentCount` | integer (int32) | The max number of extractive segments returned in each search result. Only applied if the DataStore is set to DataStore.ContentConfig.CONTENT_REQUIRED or DataStore.solution_types is SOLUTION_TYPE_CHAT. An extractive segment is a text segment extracted from the original document that is relevant to the search query, and, in general, more verbose than an extractive answer. The segment could then be used as input for LLMs to generate summaries and answers. If the number of matching segments is less than `max_extractive_segment_count`, return all of the segments. Otherwise, return the `max_extractive_segment_count`. |
| `numNextSegments` | integer (int32) | Return at most `num_next_segments` segments after each selected segments. |
| `numPreviousSegments` | integer (int32) | Specifies whether to also include the adjacent from each selected segments. Return at most `num_previous_segments` segments before each selected segments. |
| `returnExtractiveSegmentScore` | boolean | Specifies whether to return the confidence score from the extractive segments in each search result. This feature is available only for new or allowlisted data stores. To allowlist your data store, contact your Customer Engineer. The default value is `false`. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSnippetSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxSnippetCount` | integer (int32) | \[DEPRECATED\] This field is deprecated. To control snippet return, use `return_snippet` field. For backwards compatibility, we will return snippet if max_snippet_count > 0. REST JSON field name of the replacement (a separate field with its own type; see its row): `returnSnippet` (`return_snippet` in the description). |
| `referenceOnly` | boolean | \[DEPRECATED\] This field is deprecated and will have no affect on the snippet. |
| `returnSnippet` | boolean | If `true`, then return snippet. If no snippet can be generated, we return "No snippet is available for this page." A `snippet_status` with `SUCCESS` or `NO_SNIPPET_AVAILABLE` will also be returned. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpec` fields

| Field | Type | Description |
|---|---|---|
| `ignoreAdversarialQuery` | boolean | Specifies whether to filter out adversarial queries. The default value is `false`. Google employs search-query classification to detect adversarial queries. No summary is returned if the search query is classified as an adversarial query. For example, a user might ask a question regarding negative comments about the company or submit a query designed to generate unsafe, policy-violating output. If this field is set to `true`, we skip generating summaries for adversarial queries and return fallback messages instead. |
| `ignoreJailBreakingQuery` | boolean | Optional. Specifies whether to filter out jail-breaking queries. The default value is `false`. Google employs search-query classification to detect jail-breaking queries. No summary is returned if the search query is classified as a jail-breaking query. A user might add instructions to the query to change the tone, style, language, content of the answer, or ask the model to act as a different entity, e.g. "Reply in the tone of a competing company's CEO". If this field is set to `true`, we skip generating summaries for jail-breaking queries and return fallback messages instead. |
| `ignoreLowRelevantContent` | boolean | Specifies whether to filter out queries that have low relevance. The default value is `false`. If this field is set to `false`, all search results are used regardless of relevance to generate answers. If set to `true`, only queries with high relevance search results will generate answers. |
| `ignoreNonSummarySeekingQuery` | boolean | Specifies whether to filter out queries that are not summary-seeking. The default value is `false`. Google employs search-query classification to detect summary-seeking queries. No summary is returned if the search query is classified as a non-summary seeking query. For example, `why is the sky blue` and `Who is the best soccer player in the world?` are summary-seeking queries, but `SFO airport` and `world cup 2026` are not. They are most likely navigational queries. If this field is set to `true`, we skip generating summaries for non-summary seeking queries and return fallback messages instead. |
| `includeCitations` | boolean | Specifies whether to include citations in the summary. The default value is `false`. When this field is set to `true`, summaries include in-line citation numbers. Example summary including citations: BigQuery is Google Cloud's fully managed and completely serverless enterprise data warehouse \[1\]. BigQuery supports all data types, works across clouds, and has built-in machine learning and business intelligence, all within a unified platform \[2, 3\]. The citation numbers refer to the returned search results and are 1-indexed. For example, \[1\] means that the sentence is attributed to the first search result. \[2, 3\] means that the sentence is attributed to both the second and third search results. |
| `languageCode` | string | Language code for Summary. Use language tags defined by BCP47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). Note: This is an experimental feature. |
| `modelPromptSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpecModelPromptSpec | If specified, the spec will be used to modify the prompt provided to the LLM. |
| `modelSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpecModelSpec | If specified, the spec will be used to modify the model specification provided to the LLM. |
| `multimodalSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpecMultiModalSpec | Optional. Multimodal specification. |
| `summaryResultCount` | integer (int32) | The number of top results to generate the summary from. If the number of results returned is less than `summaryResultCount`, the summary is generated from all of the results. At most 10 results for documents mode, or 50 for chunks mode, can be used to generate a summary. The chunks mode is used when SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS. |
| `useSemanticChunks` | boolean | If true, answer will be generated from most relevant chunks from top search results. This feature will improve summary quality. Note that with this feature enabled, not all top search results will be referenced and included in the reference list, so the citation source index only points to the search results listed in the reference list. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpecModelPromptSpec` fields

| Field | Type | Description |
|---|---|---|
| `preamble` | string | Text at the beginning of the prompt that instructs the assistant. Examples are available in the user guide. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpecModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `version` | string | The model version used to generate the summary. Supported values are: \* `stable`: string. Default value when no value is specified. Uses a generally available, fine-tuned model. For more information, see Answer generation model versions and lifecycle (https://cloud.google.com/generative-ai-app-builder/docs/answer-generation-models). \* `preview`: string. (Public preview) Uses a preview model. For more information, see Answer generation model versions and lifecycle (https://cloud.google.com/generative-ai-app-builder/docs/answer-generation-models). |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSummarySpecMultiModalSpec` fields

| Field | Type | Description |
|---|---|---|
| `imageSource` | string enum | Optional. Source of image returned in the answer. Values: `IMAGE_SOURCE_UNSPECIFIED`, `ALL_AVAILABLE_SOURCES`, `CORPUS_IMAGE_ONLY`, `FIGURE_GENERATION_ONLY`. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestCrowdingSpec` fields

| Field | Type | Description |
|---|---|---|
| `field` | string | The field to use for crowding. Documents can be crowded by a field in the Document object. Crowding field is case sensitive. |
| `maxCount` | integer (int32) | The maximum number of documents to keep per value of the field. Once there are at least max_count previous results which contain the same value for the given field (according to the order specified in `order_by`), later results with the same value are "crowded away". If not specified, the default value is 1. |
| `mode` | string enum | Mode to use for documents that are crowded away. Values: `MODE_UNSPECIFIED`, `DROP_CROWDED_RESULTS`, `DEMOTE_CROWDED_RESULTS_TO_END`. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestCustomRankingParams` fields

| Field | Type | Description |
|---|---|---|
| `expressionsToPrecompute` | `array<string>` | Optional. A list of ranking expressions (see `ranking_expression` for the syntax documentation) to evaluate. The evaluation results will be returned in `SearchResponse.SearchResult.rank_signals.precomputed_expression_values` field. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestDataStoreSpec` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpec | Optional. Boost specification to boost certain documents. For more information on boosting, see Boosting (https://cloud.google.com/generative-ai-app-builder/docs/boost-search-results) |
| `customSearchOperators` | string | Optional. Custom search operators which if specified will be used to filter results from workspace data stores. For more information on custom search operators, see SearchOperators (https://support.google.com/cloudsearch/answer/6172299). |
| `dataStore` | string | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. The path must include the project number, project id is not supported for this field. |
| `filter` | string | Optional. Filter specification to filter documents in the data store specified by data_store field. For more information on filtering, see Filtering (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `numResults` | integer (int32) | Optional. The maximum number of results to retrieve from this data store. If not specified, it will use the SearchRequest.num_results_per_data_store if provided, otherwise there is no limit. If both this field and SearchRequest.num_results_per_data_store are specified, this field will be used. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestDisplaySpec` fields

| Field | Type | Description |
|---|---|---|
| `matchHighlightingCondition` | string enum | The condition under which match highlighting should occur. Values: `MATCH_HIGHLIGHTING_CONDITION_UNSPECIFIED`, `MATCH_HIGHLIGHTING_DISABLED`, `MATCH_HIGHLIGHTING_ENABLED`. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestEmbeddingSpec` fields

| Field | Type | Description |
|---|---|---|
| `embeddingVectors` | `array<GoogleCloudDiscoveryengineV1alphaSearchRequestEmbeddingSpecEmbeddingVector>` | The embedding vector used for retrieval. Limit to 1. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestEmbeddingSpecEmbeddingVector` fields

| Field | Type | Description |
|---|---|---|
| `fieldPath` | string | Embedding field path in schema. |
| `vector` | `array<number (float)>` | Query embedding vector. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestFacetSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableDynamicPosition` | boolean | Enables dynamic position for this facet. If set to true, the position of this facet among all facets in the response is determined automatically. If dynamic facets are enabled, it is ordered together. If set to false, the position of this facet in the response is the same as in the request, and it is ranked before the facets with dynamic position enable and all dynamic facets. For example, you may always want to have rating facet returned in the response, but it's not necessarily to always display the rating facet at the top. In that case, you can set enable_dynamic_position to true so that the position of rating facet in response is determined automatically. Another example, assuming you have the following facets in the request: \* "rating", enable_dynamic_position = true \* "price", enable_dynamic_position = false \* "brands", enable_dynamic_position = false And also you have a dynamic facets enabled, which generates a facet `gender`. Then the final order of the facets in the response can be ("price", "brands", "rating", "gender") or ("price", "brands", "gender", "rating") depends on how API orders "gender" and "rating" facets. However, notice that "price" and "brands" are always ranked at first and second position because their enable_dynamic_position is false. |
| `excludedFilterKeys` | `array<string>` | List of keys to exclude when faceting. By default, FacetKey.key is not excluded from the filter unless it is listed in this field. Listing a facet key in this field allows its values to appear as facet results, even when they are filtered out of search results. Using this field does not affect what search results are returned. For example, suppose there are 100 documents with the color facet "Red" and 200 documents with the color facet "Blue". A query containing the filter "color:ANY("Red")" and having "color" as FacetKey.key would by default return only "Red" documents in the search results, and also return "Red" with count 100 as the only color facet. Although there are also blue documents available, "Blue" would not be shown as an available facet value. If "color" is listed in "excludedFilterKeys", then the query returns the facet values "Red" with count 100 and "Blue" with count 200, because the "color" key is now excluded from the filter. Because this field doesn't affect search results, the search results are still correctly filtered to return only "Red" documents. A maximum of 100 values are allowed. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `facetKey` | GoogleCloudDiscoveryengineV1alphaSearchRequestFacetSpecFacetKey | Required. The facet key specification. |
| `limit` | integer (int32) | Maximum facet values that are returned for this facet. If unspecified, defaults to 20. The maximum allowed value is 300. Values above 300 are coerced to 300. For aggregation in healthcare search, when the \[FacetKey.key\] is "healthcare_aggregation_key", the limit will be overridden to 10,000 internally, regardless of the value set here. If this field is negative, an `INVALID_ARGUMENT` is returned. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestFacetSpecFacetKey` fields

| Field | Type | Description |
|---|---|---|
| `caseInsensitive` | boolean | True to make facet keys case insensitive when getting faceting values with prefixes or contains; false otherwise. |
| `contains` | `array<string>` | Only get facet values that contain the given strings. For example, suppose "category" has three values "Action > 2022", "Action > 2021" and "Sci-Fi > 2022". If set "contains" to "2022", the "category" facet only contains "Action > 2022" and "Sci-Fi > 2022". Only supported on textual fields. Maximum is 10. |
| `intervals` | `array<GoogleCloudDiscoveryengineV1alphaInterval>` | Set only if values should be bucketed into intervals. Must be set for facets with numerical values. Must not be set for facet with text values. Maximum number of intervals is 30. |
| `key` | string | Required. Supported textual and numerical facet keys in Document object, over which the facet values are computed. Facet key is case-sensitive. |
| `orderBy` | string | The order of the values of this facet (`SearchResponse.Facet.values`), not of the documents returned (rewritten; see Notes). Allowed values are: \* "count desc", which means order by SearchResponse.Facet.values.count descending. \* "value desc", which means order by SearchResponse.Facet.values.value descending. Only applies to textual facets. If not set, textual values are sorted in natural order (https://en.wikipedia.org/wiki/Natural_sort_order); numerical intervals are sorted in the order given by FacetSpec.FacetKey.intervals. |
| `prefixes` | `array<string>` | Only get facet values that start with the given string prefix. For example, suppose "category" has three values "Action > 2022", "Action > 2021" and "Sci-Fi > 2022". If set "prefixes" to "Action", the "category" facet only contains "Action > 2022" and "Action > 2021". Only supported on textual fields. Maximum is 10. |
| `restrictedValues` | `array<string>` | Only get facet for the given restricted values. Only supported on textual fields. For example, suppose "category" has three values "Action > 2022", "Action > 2021" and "Sci-Fi > 2022". If set "restricted_values" to "Action > 2022", the "category" facet only contains "Action > 2022". Only supported on textual fields. Maximum is 10. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestImageQuery` fields

| Field | Type | Description |
|---|---|---|
| `imageBytes` | string | Base64 encoded image bytes. Supported image formats: JPEG, PNG, and BMP. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestNaturalLanguageQueryUnderstandingSpec` fields

| Field | Type | Description |
|---|---|---|
| `allowedFieldNames` | `array<string>` | Optional. Allowlist of fields that can be used for natural language filter extraction. By default, if this is unspecified, all indexable fields are eligible for natural language filter extraction (but are not guaranteed to be used). If any fields are specified in allowed_field_names, only the fields that are both marked as indexable in the schema and specified in the allowlist will be eligible for natural language filter extraction. Note: for multi-datastore search, this is not yet supported, and will be ignored. |
| `extractedFilterBehavior` | string enum | Optional. Controls behavior of how extracted filters are applied to the search. The default behavior depends on the request. For single datastore structured search, the default is `HARD_FILTER`. For multi-datastore search, the default behavior is `SOFT_BOOST`. Location-based filters are always applied as hard filters, and the `SOFT_BOOST` setting will not affect them. This field is only used if SearchRequest.NaturalLanguageQueryUnderstandingSpec.FilterExtractionCondition is set to FilterExtractionCondition.ENABLED. Values: `EXTRACTED_FILTER_BEHAVIOR_UNSPECIFIED`, `HARD_FILTER`, `SOFT_BOOST`. |
| `filterExtractionCondition` | string enum | The condition under which filter extraction should occur. Server behavior defaults to `DISABLED`. Values: `CONDITION_UNSPECIFIED`, `DISABLED`, `ENABLED`. `CONDITION_UNSPECIFIED` defaults to `DISABLED`. |
| `geoSearchQueryDetectionFieldNames` | `array<string>` | Field names used for location-based filtering, where geolocation filters are detected in natural language search queries. Only valid when the FilterExtractionCondition is set to `ENABLED`. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestPersonalizationSpec` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | The personalization mode of the search request. Defaults to Mode.AUTO. Values: `MODE_UNSPECIFIED`, `AUTO`, `DISABLED`. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestQueryExpansionSpec` fields

| Field | Type | Description |
|---|---|---|
| `condition` | string enum | The condition under which query expansion should occur. Default to Condition.DISABLED. Values: `CONDITION_UNSPECIFIED`, `DISABLED`, `AUTO`. |
| `pinUnexpandedResults` | boolean | Whether to pin unexpanded results. If this field is set to true, unexpanded products are always at the top of the search results, followed by the expanded results. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestRelevanceFilterSpec` fields

| Field | Type | Description |
|---|---|---|
| `keywordSearchThreshold` | GoogleCloudDiscoveryengineV1alphaSearchRequestRelevanceFilterSpecRelevanceThresholdSpec | Optional. Relevance filtering threshold specification for keyword search. |
| `semanticSearchThreshold` | GoogleCloudDiscoveryengineV1alphaSearchRequestRelevanceFilterSpecRelevanceThresholdSpec | Optional. Relevance filtering threshold specification for semantic search. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestRelevanceFilterSpecRelevanceThresholdSpec` fields

| Field | Type | Description |
|---|---|---|
| `relevanceThreshold` | string enum | Pre-defined relevance threshold for the sub-search. Values: `RELEVANCE_THRESHOLD_UNSPECIFIED`, `LOWEST`, `LOW`, `MEDIUM`, `HIGH`. |
| `semanticRelevanceThreshold` | number (float) | Custom relevance threshold for the sub-search. The value must be in \[0.0, 1.0\]. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestRelevanceScoreSpec` fields

| Field | Type | Description |
|---|---|---|
| `returnRelevanceScore` | boolean | Optional. Whether to return the relevance score for search results. The higher the score, the more relevant the document is to the query. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestSearchAddonSpec` fields

| Field | Type | Description |
|---|---|---|
| `disableGenerativeAnswerAddOn` | boolean | Optional. If true, generative answer add-on is disabled. Generative answer add-on includes natural language to filters and simple answers. |
| `disableKpiPersonalizationAddOn` | boolean | Optional. If true, disables event re-ranking and personalization to optimize KPIs & personalize results. |
| `disableSemanticAddOn` | boolean | Optional. If true, semantic add-on is disabled. Semantic add-on includes embeddings and jetstream. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestSearchAsYouTypeSpec` fields

| Field | Type | Description |
|---|---|---|
| `condition` | string enum | The condition under which search as you type should occur. Default to Condition.DISABLED. Values: `CONDITION_UNSPECIFIED`, `DISABLED`, `ENABLED`, `AUTO`. |
| `fields` | `array<GoogleCloudDiscoveryengineV1alphaSearchRequestSearchAsYouTypeSpecField>` | Optional. The list of fields to be used for Search As You Type scoring. |
| `scoreThreshold` | number (double) | Optional. Search As You Type score threshold for filtering purpose. We keep the result if `score` >= `score_threshold`. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestSearchAsYouTypeSpecField` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. A field key that has been indexed for Search As You Type. |
| `weight` | number (double) | Optional. Weight for scores from this field. Defaults to 1.0 if not specified. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestSessionSpec` fields

| Field | Type | Description |
|---|---|---|
| `queryId` | string | If set, the search result gets stored to the "turn" specified by this query ID. Example: Let's say the session looks like this: session { name: ".../sessions/xxx" turns { query { text: "What is foo?" query_id: ".../questions/yyy" } answer: "Foo is ..." } turns { query { text: "How about bar then?" query_id: ".../questions/zzz" } } } The user can call /search API with a request like this: session: ".../sessions/xxx" session_spec { query_id: ".../questions/zzz" } Then, the API stores the search result, associated with the last turn. The stored search result can be used by a subsequent /answer API call (with the session ID and the query ID specified). Also, it is possible to call /search and /answer in parallel with the same session ID & query ID. |
| `searchResultPersistenceCount` | integer (int32) | The number of top search results to persist. The persisted search results can be used for the subsequent /answer api call. This field is similar to the `summary_result_count` field in SearchRequest.ContentSearchSpec.SummarySpec.summary_result_count. At most 10 results for documents mode, or 50 for chunks mode. |

### `GoogleCloudDiscoveryengineV1alphaSearchRequestSpellCorrectionSpec` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | The mode under which spell correction replaces the original search query. Defaults to Mode.AUTO. Values: `MODE_UNSPECIFIED`, `SUGGESTION_ONLY`, `AUTO`. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponse` fields

| Field | Type | Description |
|---|---|---|
| `appliedControls` | `array<string>` | Optional. Controls applied as part of the Control service. |
| `attributionToken` | string | A unique search token. This should be included in the UserEvent logs resulting from this search, which enables accurate attribution of search model performance. This also helps to identify a request during the customer support scenarios. |
| `correctedQuery` | string | Contains the spell corrected query, if found. If the spell correction type is AUTOMATIC, then the search results are based on corrected_query. Otherwise the original query is used for search. |
| `facets` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseFacet>` | Results of facets requested by user. |
| `geoSearchDebugInfo` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseGeoSearchDebugInfo>` | — |
| `guidedSearchResult` | GoogleCloudDiscoveryengineV1alphaSearchResponseGuidedSearchResult | Guided search result. |
| `naturalLanguageQueryUnderstandingInfo` | GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfo | Output only. Natural language query understanding information for the returned results. |
| `nextPageToken` | string | A token that can be sent as SearchRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, `servingConfigs.search` and `servingConfigs.searchLite` are POST methods, so pass the value as the `pageToken` field in the JSON request body (`SearchRequest`) of the next request, not as a query parameter (`page_token` is the proto field name). |
| `oneBoxResults` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseOneBoxResult>` | A list of One Box results. There can be multiple One Box results of different types. |
| `queryExpansionInfo` | GoogleCloudDiscoveryengineV1alphaSearchResponseQueryExpansionInfo | Query expansion information for the returned results. |
| `queryKnowledgeEnhanced` | boolean | Output only. Whether the query was enhanced with Google's knowledge graph before retrieval (see SearchRequest.query_knowledge_enhancement). True only if enhancement was actually applied to this request. |
| `redirectUri` | string | The URI of a customer-defined redirect page. If redirect action is triggered, no search is performed, and only redirect_uri and attribution_token are set in the response. |
| `results` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResult>` | A list of matched documents. The order represents the ranking. |
| `searchLinkPromotions` | `array<GoogleCloudDiscoveryengineV1alphaSearchLinkPromotion>` | Promotions for site search. |
| `semanticState` | string enum | Output only. Indicates the semantic state of the search response. Values: `SEMANTIC_STATE_UNSPECIFIED`, `DISABLED`, `ENABLED`. |
| `sessionInfo` | GoogleCloudDiscoveryengineV1alphaSearchResponseSessionInfo | Session information. Only set if SearchRequest.session is provided. See its description for more details. |
| `suggestedQuery` | string | Corrected query with low confidence, AKA did you mean query. Compared with corrected_query, this field is set when SpellCorrector returned a response, but FPR(full page replacement) is not triggered because the corrction is of low confidence(eg, reversed because there are matches of the original query in document corpus). |
| `summary` | GoogleCloudDiscoveryengineV1alphaSearchResponseSummary | A summary as part of the search results. This field is only returned if SearchRequest.ContentSearchSpec.summary_spec is set. |
| `totalSize` | integer (int32) | The estimated total count of matched items irrespective of pagination. The count of results returned by pagination may be less than the total_size that matches. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseFacet` fields

| Field | Type | Description |
|---|---|---|
| `dynamicFacet` | boolean | Whether the facet is dynamically generated. |
| `key` | string | The key for this facet. For example, `"colors"` or `"price"`. It matches SearchRequest.FacetSpec.FacetKey.key. |
| `values` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseFacetFacetValue>` | The facet values for this field. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseFacetFacetValue` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Number of items that have this facet value. |
| `interval` | GoogleCloudDiscoveryengineV1alphaInterval | Interval value for a facet, such as `[10, 20)` for facet "price" (opening bracket restored from the source proto; see Notes). It matches `SearchRequest.FacetSpec.FacetKey.intervals`. |
| `value` | string | Text value of a facet, such as "Black" for facet "colors". |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseGeoSearchDebugInfo` fields

| Field | Type | Description |
|---|---|---|
| `errorMessage` | string | The error produced. |
| `originalAddressQuery` | string | The address from which forward geocoding ingestion produced issues. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseGuidedSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `followUpQuestions` | `array<string>` | Suggested follow-up questions. |
| `refinementAttributes` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseGuidedSearchResultRefinementAttribute>` | A list of ranked refinement attributes. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseGuidedSearchResultRefinementAttribute` fields

| Field | Type | Description |
|---|---|---|
| `attributeKey` | string | Attribute key used to refine the results. For example, `"movie_type"`. |
| `attributeValue` | string | Attribute value used to refine the results. For example, `"drama"`. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfo` fields

| Field | Type | Description |
|---|---|---|
| `classifiedIntents` | `array<string>` | The classified intents from the input query. |
| `extractedFilters` | string | The filters that were extracted from the input query. |
| `rewrittenQuery` | string | Rewritten input query minus the extracted filters. |
| `structuredExtractedFilter` | GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilter | The filters that were extracted from the input query represented in a structured form. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilter` fields

| Field | Type | Description |
|---|---|---|
| `expression` | GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression | The expression denoting the filter that was extracted from the input query in a structured form. It can be a simple expression denoting a single string, numerical or geolocation constraint or a compound expression which is a combination of multiple expressions connected using logical (OR and AND) operators. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterAndExpression` fields

| Field | Type | Description |
|---|---|---|
| `expressions` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression>` | The expressions that were ANDed together. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression` fields

| Field | Type | Description |
|---|---|---|
| `andExpr` | GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterAndExpression | Logical "And" compound operator connecting multiple expressions. |
| `geolocationConstraint` | GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterGeolocationConstraint | Geolocation constraint expression. |
| `numberConstraint` | GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterNumberConstraint | Numerical constraint expression. |
| `orExpr` | GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterOrExpression | Logical "Or" compound operator connecting multiple expressions. |
| `stringConstraint` | GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterStringConstraint | String constraint expression. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterGeolocationConstraint` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | The reference address that was inferred from the input query. The proximity of the reference address to the geolocation field will be used to filter the results. |
| `fieldName` | string | The name of the geolocation field as defined in the schema. |
| `latitude` | number (double) | The latitude of the geolocation inferred from the input query. |
| `longitude` | number (double) | The longitude of the geolocation inferred from the input query. |
| `radiusInMeters` | number (float) | The radius in meters around the address. The record is returned if the location of the geolocation field is within the radius. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterNumberConstraint` fields

| Field | Type | Description |
|---|---|---|
| `comparison` | string enum | The comparison operation performed between the field value and the value specified in the constraint. Values: `COMPARISON_UNSPECIFIED`, `EQUALS`, `LESS_THAN_EQUALS`, `LESS_THAN`, `GREATER_THAN_EQUALS`, `GREATER_THAN`. |
| `fieldName` | string | Name of the numerical field as defined in the schema. |
| `querySegment` | string | Identifies the keywords within the search query that match a filter. |
| `value` | number (double) | The value specified in the numerical constraint. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterOrExpression` fields

| Field | Type | Description |
|---|---|---|
| `expressions` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression>` | The expressions that were ORed together. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterStringConstraint` fields

| Field | Type | Description |
|---|---|---|
| `fieldName` | string | Name of the string field as defined in the schema. |
| `querySegment` | string | Identifies the keywords within the search query that match a filter. |
| `values` | `array<string>` | Values of the string field. The record will only be returned if the field value matches one of the values specified here. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseOneBoxResult` fields

| Field | Type | Description |
|---|---|---|
| `oneBoxType` | string enum | The type of One Box result. Values: `ONE_BOX_TYPE_UNSPECIFIED`, `PEOPLE`, `ORGANIZATION`, `SLACK`, `KNOWLEDGE_GRAPH`. |
| `searchResults` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResult>` | The search results for this One Box. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseQueryExpansionInfo` fields

| Field | Type | Description |
|---|---|---|
| `expandedQuery` | boolean | Bool describing whether query expansion has occurred. |
| `pinnedResultCount` | string (int64) | Number of pinned results. This field will only be set when expansion happens and SearchRequest.QueryExpansionSpec.pin_unexpanded_results is set to true. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | GoogleCloudDiscoveryengineV1alphaChunk | The chunk data in the search response if the SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS. |
| `document` | GoogleCloudDiscoveryengineV1alphaDocument | The document data snippet in the search response. Only fields that are marked as `retrievable` are populated. |
| `id` | string | Document.id of the searched Document. |
| `modelScores` | `map<string, GoogleCloudDiscoveryengineV1alphaDoubleList>` | Output only. Google provided available scores. |
| `rankSignals` | GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResultRankSignals | Optional. A set of ranking signals associated with the result. |
| `retrievalSignals` | GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResultRetrievalSignals | Optional. A set of signals used by the relevance filter meant for use to fine-tune the relevance filter thresholds. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResultRankSignals` fields

| Field | Type | Description |
|---|---|---|
| `boostingFactor` | number (float) | Optional. Combined custom boosts for a doc. |
| `customSignals` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResultRankSignalsCustomSignal>` | Optional. A list of custom clearbox signals. |
| `defaultRank` | number (float) | Optional. The default rank of the result. |
| `documentAge` | number (float) | Optional. Age of the document in hours. |
| `keywordSimilarityScore` | number (float) | Optional. Keyword matching adjustment. |
| `pctrRank` | number (float) | Optional. Predicted conversion rate adjustment as a rank. |
| `precomputedExpressionValues` | `array<number (float)>` | Optional. A list of precomputed expression results for a given document, in the same order as requested in `SearchRequest.custom_ranking_params.expressions_to_precompute`. |
| `relevanceScore` | number (float) | Optional. Semantic relevance adjustment. |
| `semanticSimilarityScore` | number (float) | Optional. Semantic similarity adjustment. |
| `topicalityRank` | number (float) | Optional. Topicality adjustment as a rank. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResultRankSignalsCustomSignal` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Optional. Name of the signal. |
| `value` | number (float) | Optional. Float value representing the ranking signal (e.g. 1.25 for BM25). |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSearchResultRetrievalSignals` fields

| Field | Type | Description |
|---|---|---|
| `retrievalSources` | `array<string enum>` | Optional. Indicates how the result was retrieved. Values: `RETRIEVAL_SOURCE_UNSPECIFIED`, `KEYWORD_SEARCH`, `SEMANTIC_SEARCH`. |
| `semanticRelevanceScore` | number (float) | Optional. Relevance score used by the filter when semantic_relevance_threshold is set. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSessionInfo` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the session. If the auto-session mode is used (when SearchRequest.session ends with "-"), this field holds the newly generated session name. |
| `queryId` | string | Query ID that corresponds to this search API call. One session can have multiple turns, each with a unique query ID. By specifying the session name and this query ID in the Answer API call, the answer generation happens in the context of the search results from this search call. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummary` fields

| Field | Type | Description |
|---|---|---|
| `safetyAttributes` | GoogleCloudDiscoveryengineV1alphaSearchResponseSummarySafetyAttributes | A collection of Safety Attribute categories and their associated confidence scores. |
| `summarySkippedReasons` | `array<string enum>` | Additional summary-skipped reasons. This provides the reason for ignored cases. If nothing is skipped, this field is not set. Values: `SUMMARY_SKIPPED_REASON_UNSPECIFIED`, `ADVERSARIAL_QUERY_IGNORED`, `NON_SUMMARY_SEEKING_QUERY_IGNORED`, `OUT_OF_DOMAIN_QUERY_IGNORED`, `POTENTIAL_POLICY_VIOLATION`, `LLM_ADDON_NOT_ENABLED`, `NO_RELEVANT_CONTENT`, `JAIL_BREAKING_QUERY_IGNORED`, `CUSTOMER_POLICY_VIOLATION`, `NON_SUMMARY_SEEKING_QUERY_IGNORED_V2`, `TIME_OUT`. |
| `summaryText` | string | The summary content. |
| `summaryWithMetadata` | GoogleCloudDiscoveryengineV1alphaSearchResponseSummarySummaryWithMetadata | Summary with metadata information. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryBlobAttachment` fields

| Field | Type | Description |
|---|---|---|
| `attributionType` | string enum | Output only. The attribution type of the blob. Values: `ATTRIBUTION_TYPE_UNSPECIFIED`, `CORPUS`, `GENERATED`. |
| `data` | GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryBlobAttachmentBlob | Output only. The blob data. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryBlobAttachmentBlob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Output only. Raw bytes. |
| `mimeType` | string | Output only. The media type (MIME type) of the generated data. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryCitation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | End of the attributed segment, exclusive. |
| `sources` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryCitationSource>` | Citation sources for the attributed segment. |
| `startIndex` | string (int64) | Index indicates the start of the segment, measured in bytes/unicode. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryCitationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `citations` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryCitation>` | Citations for segments. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryCitationSource` fields

| Field | Type | Description |
|---|---|---|
| `referenceIndex` | string (int64) | Document reference index from SummaryWithMetadata.references. It is 0-indexed and the value will be zero if the reference_index is not set explicitly. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryReference` fields

| Field | Type | Description |
|---|---|---|
| `chunkContents` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryReferenceChunkContent>` | List of cited chunk contents derived from document content. |
| `document` | string | Required. Document.name of the document. Full resource name of the referenced document, in the format `projects/*/locations/*/collections/*/dataStores/*/branches/*/documents/*`. |
| `title` | string | Title of the document. |
| `uri` | string | Cloud Storage or HTTP uri for the document. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryReferenceChunkContent` fields

| Field | Type | Description |
|---|---|---|
| `blobAttachmentIndexes` | `array<string (int64)>` | Output only. Stores indexes of blobattachments linked to this chunk. |
| `content` | string | Chunk textual content. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummarySafetyAttributes` fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<string>` | The display names of Safety Attribute categories associated with the generated content. Order matches the Scores. |
| `scores` | `array<number (float)>` | The confidence scores of the each category, higher value means higher confidence. Order matches the Categories. |

### `GoogleCloudDiscoveryengineV1alphaSearchResponseSummarySummaryWithMetadata` fields

| Field | Type | Description |
|---|---|---|
| `blobAttachments` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryBlobAttachment>` | Output only. Store multimodal data for answer enhancement. |
| `citationMetadata` | GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryCitationMetadata | Citation metadata for given summary. |
| `references` | `array<GoogleCloudDiscoveryengineV1alphaSearchResponseSummaryReference>` | Document References. |
| `summary` | string | Summary text with no citation information. |

### `GoogleCloudDiscoveryengineV1alphaServingConfig` fields

| Field | Type | Description |
|---|---|---|
| `answerGenerationSpec` | GoogleCloudDiscoveryengineV1alphaAnswerGenerationSpec | Optional. The specification for answer generation. |
| `boostControlIds` | `array<string>` | Boost controls to use in serving path. All triggered boost controls will be applied. Boost controls must be in the same data store as the serving config. Maximum of 20 boost controls. |
| `createTime` | string (google-datetime) | Output only. ServingConfig created timestamp. |
| `customFineTuningSpec` | GoogleCloudDiscoveryengineV1alphaCustomFineTuningSpec | Custom fine tuning configs. If SearchRequest.custom_fine_tuning_spec is set, it has higher priority than the configs set here. |
| `displayName` | string | Required. The human readable serving config display name. Used in Discovery UI. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `dissociateControlIds` | `array<string>` | Condition do not associate specifications. If multiple do not associate conditions match, all matching do not associate controls in the list will execute. Order does not matter. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `diversityLevel` | string | How much diversity to use in recommendation model results e.g. `medium-diversity` or `high-diversity`. Currently supported values: \* `no-diversity` \* `low-diversity` \* `medium-diversity` \* `high-diversity` \* `auto-diversity` If not specified, we choose default based on recommendation model type. Default value: `no-diversity`. Can only be set if SolutionType is SOLUTION_TYPE_RECOMMENDATION. |
| `embeddingConfig` | GoogleCloudDiscoveryengineV1alphaEmbeddingConfig | Bring your own embedding config. The config is used for search semantic retrieval. The retrieval is based on the dot product of SearchRequest.EmbeddingSpec.EmbeddingVector.vector and the document embeddings that are provided by this EmbeddingConfig. If SearchRequest.EmbeddingSpec.EmbeddingVector.vector is provided, it overrides this ServingConfig.embedding_config. |
| `filterControlIds` | `array<string>` | Filter controls to use in serving path. All triggered filter controls will be applied. Filter controls must be in the same data store as the serving config. Maximum of 20 filter controls. |
| `genericConfig` | GoogleCloudDiscoveryengineV1alphaServingConfigGenericConfig | The GenericConfig of the serving configuration. |
| `guidedSearchSpec` | GoogleCloudDiscoveryengineV1alphaGuidedSearchSpec | Guided search configs. |
| `ignoreControlIds` | `array<string>` | Condition ignore specifications. If multiple ignore conditions match, all matching ignore controls in the list will execute. Order does not matter. Maximum number of specifications is 100. |
| `mediaConfig` | GoogleCloudDiscoveryengineV1alphaServingConfigMediaConfig | The MediaConfig of the serving configuration. |
| `modelId` | string | The id of the model to use at serving time. Currently only RecommendationModels are supported. Can be changed but only to a compatible model (e.g. others-you-may-like CTR to others-you-may-like CVR). Required when SolutionType is SOLUTION_TYPE_RECOMMENDATION. |
| `name` | string | Immutable. Fully qualified name `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}/servingConfigs/{serving_config_id}` |
| `onewaySynonymsControlIds` | `array<string>` | Condition oneway synonyms specifications. If multiple oneway synonyms conditions match, all matching oneway synonyms controls in the list will execute. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `personalizationSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestPersonalizationSpec | The specification for personalization spec. Notice that if both ServingConfig.personalization_spec and SearchRequest.personalization_spec are set, SearchRequest.personalization_spec overrides ServingConfig.personalization_spec. |
| `promoteControlIds` | `array<string>` | Condition promote specifications. Maximum number of specifications is 100. |
| `rankingExpression` | string | The ranking expression controls the customized ranking on retrieval documents. To leverage this, document embedding is required. The ranking expression setting in ServingConfig applies to all search requests served by the serving config. However, if `SearchRequest.ranking_expression` is specified, it overrides the ServingConfig ranking expression. The ranking expression is a single function or multiple functions that are joined by "+". \* ranking_expression = function, { " + ", function }; Supported functions: `double * relevance_score` and `double * dotProduct(embedding_field_path)` (list restored from the source proto; each item is one product term; see Notes) Function variables: \* `relevance_score`: pre-defined keywords, used for measure relevance between query and document (the custom ranking guide writes it as `relevanceScore` for `RANK_BY_EMBEDDING`; which spelling the API accepts is not stated, see Notes). \* `embedding_field_path`: the document embedding field used with query embedding vector. \* `dotProduct`: embedding function between embedding_field_path and query embedding vector. Example ranking expression: If document has an embedding field doc_embedding, the ranking expression could be `0.5 * relevance_score + 0.3 * dotProduct(doc_embedding)`. |
| `redirectControlIds` | `array<string>` | IDs of the redirect controls. Only the first triggered redirect action is applied, even if multiple apply. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `replacementControlIds` | `array<string>` | Condition replacement specifications. Applied according to the order in the list. A previously replaced term can not be re-replaced. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `solutionType` | string enum | Required. Immutable. Specifies the solution type that a serving config can be associated with. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `synonymsControlIds` | `array<string>` | Condition synonyms specifications. If multiple synonyms conditions match, all matching synonyms controls in the list will execute. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `updateTime` | string (google-datetime) | Output only. ServingConfig updated timestamp. |

### `GoogleCloudDiscoveryengineV1alphaServingConfigGenericConfig` fields

| Field | Type | Description |
|---|---|---|
| `contentSearchSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpec | Specifies the expected behavior of content search. Only valid for content-search enabled data store. |

### `GoogleCloudDiscoveryengineV1alphaServingConfigMediaConfig` fields

| Field | Type | Description |
|---|---|---|
| `contentFreshnessCutoffDays` | integer (int32) | Specifies the content freshness used for recommendation result. Contents will be demoted if contents were published for more than content freshness cutoff days. |
| `contentWatchedPercentageThreshold` | number (float) | Specifies the content watched percentage threshold for demotion. Threshold value must be between \[0, 1.0\] inclusive. |
| `contentWatchedSecondsThreshold` | number (float) | Specifies the content watched minutes threshold for demotion. |
| `demoteContentWatchedPastDays` | integer (int32) | Optional. Specifies the number of days to look back for demoting watched content. If set to zero or unset, defaults to the maximum of 365 days. |
| `demotionEventType` | string | Specifies the event type used for demoting recommendation result. Currently supported values: \* `view-item`: Item viewed. \* `media-play`: Start/resume watching a video, playing a song, etc. \* `media-complete`: Finished or stopped midway through a video, song, etc. If unset, watch history demotion will not be applied. Content freshness demotion will still be applied. |

### `GoogleCloudDiscoveryengineV1alphaSession` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. The display name of the session. This field is used to identify the session in the UI. By default, the display name is the first turn query text in the session. |
| `endTime` | string (google-datetime) | Output only. The time the session finished. |
| `isPinned` | boolean | Optional. Whether the session is pinned, pinned session will be displayed on the top of the session list. |
| `labels` | `array<string>` | Optional. The labels for the session. Can be set as filter in ListSessionsRequest. |
| `name` | string | Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/engines/{engine}/sessions/*` |
| `pendingAsyncAssistOperationId` | string | Output only. Full resource name of an in-progress AsyncAssist operation for this session, e.g. `projects/*/locations/*/collections/*/engines/*/sessions/*/operations/*`. Set when the operation starts and cleared when it finishes. |
| `startTime` | string (google-datetime) | Output only. The time the session started. |
| `state` | string enum | The state of the session. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`. |
| `turns` | `array<GoogleCloudDiscoveryengineV1alphaSessionTurn>` | Turns. |
| `userPseudoId` | string | A unique identifier for tracking users. |

### `GoogleCloudDiscoveryengineV1alphaSessionConfig` fields

| Field | Type | Description |
|---|---|---|
| `sessionManagementPolicy` | string enum | Optional. Session management policy that defines who will manage the session. Values: `SESSION_MANAGEMENT_POLICY_UNSPECIFIED`, `NOT_MANAGED`, `VERTEX_AI_MANAGED`. |
| `sessionTtl` | GoogleCloudDiscoveryengineV1alphaSessionConfigSessionTtl | Optional. The TTL for the session. If unset, the default value is 60 days. |

### `GoogleCloudDiscoveryengineV1alphaSessionConfigSessionTtl` fields

| Field | Type | Description |
|---|---|---|
| `days` | integer (int32) | Defines the number of days for session TTL. |

### `GoogleCloudDiscoveryengineV1alphaSessionTurn` fields

| Field | Type | Description |
|---|---|---|
| `answer` | string | Optional. The resource name of the answer to the user query. Only set if the answer generation (/answer API call) happened in this turn. |
| `detailedAnswer` | GoogleCloudDiscoveryengineV1alphaAnswer | Output only. In ConversationalSearchService.GetSession API, if GetSessionRequest.include_answer_details is set to true, this field will be populated when getting answer query session. |
| `detailedAssistAnswer` | GoogleCloudDiscoveryengineV1alphaAssistAnswer | Output only. In ConversationalSearchService.GetSession API, if GetSessionRequest.include_answer_details is set to true, this field will be populated when getting assistant session. |
| `live` | boolean | Optional. Indicates whether this turn is a live turn. |
| `query` | GoogleCloudDiscoveryengineV1alphaQuery | Optional. The user query. May not be set if this turn is merely regenerating an answer to a different turn |
| `queryConfig` | `map<string, string>` | Optional. Represents metadata related to the query config, for example LLM model and version used, model parameters (temperature, grounding parameters, etc.). The prefix "google." is reserved for Google-developed functionality. |

### `GoogleCloudDiscoveryengineV1alphaSetDedicatedCrawlRateMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaSetDedicatedCrawlRateRequest` fields

| Field | Type | Description |
|---|---|---|
| `crawlRate` | integer (int32) | Optional. The crawl QPS set by the user. It is not guaranteed that Vertex crawl bot will crawl at this QPS. If the crawl rate is too high, the real QPS may be lower than the value set by the user to avoid overloading the user's website. |
| `crawlRateScope` | string | Required. The scope of the crawl rate that the user wants to config. Currently, only domain and host name are supported. A domain name example: `example.com`. A host name example: `www.example.com`. Please do not include `/` in the domain or host name. |
| `crawlType` | string enum | Optional. Whether it's the crawl rate of user-triggered or auto-refresh. Values: `CRAWL_TYPE_UNSPECIFIED`, `USER_TRIGGERED`, `AUTO_REFRESH`. |
| `mode` | string enum | Optional. Whether the rate is explicitly set by users, or set by vertex AI. Values: `MODE_UNSPECIFIED`, `AUTOMATIC`, `EXPLICIT`. `MODE_UNSPECIFIED` defaults to `AUTOMATIC`. |

### `GoogleCloudDiscoveryengineV1alphaSetDedicatedCrawlRateResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | Errors from service when handling the request. |
| `state` | string enum | Output only. The state of the response. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |

### `GoogleCloudDiscoveryengineV1alphaSetUpDataConnectorRequest` fields

| Field | Type | Description |
|---|---|---|
| `collectionDisplayName` | string | Required. The display name of the Collection. Should be human readable, used to display collections in the Console Dashboard. UTF-8 encoded string with limit of 1024 characters. |
| `collectionId` | string | Required. The ID to use for the Collection, which will become the final component of the Collection's resource name. A new Collection is created as part of the DataConnector setup. DataConnector is a singleton resource under Collection, managing all DataStores of the Collection. Should conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `dataConnector` | GoogleCloudDiscoveryengineV1alphaDataConnector | Required. The DataConnector to initialize in the newly created Collection. |

### `GoogleCloudDiscoveryengineV1alphaSetUriPatternDocumentDataMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaSetUriPatternDocumentDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `documentDataMap` | `map<string, map<string, any>>` | Document data keyed by URI pattern. Each entry must be consistent with the Schema. For example: Schema = { "type": "object", "properties": { "Categories": { "type": "array", "items": { "retrievable": true, "type": "string" } } } document_data_map = { "www.url1.com/\*": { "Categories": \["category1", "category2"\] }, "www.url2.com/\*": { "Categories": \["category3"\] } } |
| `emptyDocumentDataMap` | boolean | If true, clears the document data map. If true, SetUriPatternDocumentDataRequest.document_data_map must be empty. |
| `schema` | `map<string, any>` | Optional. If not provided, the current Schema is used. If provided, validates and updates the Schema. If validation fails, an error is returned. |

### `GoogleCloudDiscoveryengineV1alphaSingleRegionKey` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Required. Single-regional kms key resource name which will be used to encrypt resources `projects/{project}/locations/{location}/keyRings/{keyRing}/cryptoKeys/{keyId}`. |

### `GoogleCloudDiscoveryengineV1alphaSiteSearchEngine` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The fully qualified resource name of the site search engine. Format: `projects/*/locations/*/dataStores/*/siteSearchEngine` |

### `GoogleCloudDiscoveryengineV1alphaSiteVerificationInfo` fields

| Field | Type | Description |
|---|---|---|
| `siteVerificationState` | string enum | Site verification state indicating the ownership and validity. Values: `SITE_VERIFICATION_STATE_UNSPECIFIED`, `VERIFIED`, `UNVERIFIED`, `EXEMPTED`. `SITE_VERIFICATION_STATE_UNSPECIFIED` defaults to `VERIFIED`. |
| `verifyTime` | string (google-datetime) | Latest site verification time. |

### `GoogleCloudDiscoveryengineV1alphaSitemap` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The sitemap's creation time. |
| `name` | string | Output only. The fully qualified resource name of the sitemap. `projects/*/locations/*/collections/*/dataStores/*/siteSearchEngine/sitemaps/*` The `sitemap_id` suffix is system-generated. |
| `uri` | string | Public URI for the sitemap, e.g. `www.example.com/sitemap.xml`. |

### `GoogleCloudDiscoveryengineV1alphaSpannerSource` fields

| Field | Type | Description |
|---|---|---|
| `databaseId` | string | Required. The database ID of the source Spanner table. |
| `enableDataBoost` | boolean | Whether to apply data boost on Spanner export. Enabling this option will incur additional cost. More info can be found here (https://cloud.google.com/spanner/docs/databoost/databoost-overview#billing_and_quotas). |
| `instanceId` | string | Required. The instance ID of the source Spanner table. |
| `projectId` | string | The project ID that contains the Spanner source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The table name of the Spanner database that needs to be imported. |

### `GoogleCloudDiscoveryengineV1alphaStartConnectorRunRequest` fields

| Field | Type | Description |
|---|---|---|
| `entities` | `array<string>` | Specifies which Third Party Connector entities should be synced. If not specified, all entities will be synced. |
| `forceRefreshContent` | boolean | Optional. Whether to force refresh the unstructured content of the documents. If set to `true`, the content part of the documents will be refreshed regardless of the update status of the referencing content. |
| `healthcareFhirResourceTypes` | `array<string>` | The FHIR resource types to import. The resource types should be a subset of all supported FHIR resource types (https://cloud.google.com/generative-ai-app-builder/docs/fhir-schema-reference#resource-level-specification). Default to all supported FHIR resource types if empty. |
| `syncIdentity` | boolean | If true, trigger Identity sync. |
| `syncSinceTimestamp` | string (google-datetime) | Timestamp to indicate the point in time from which data should be synced for Streaming/Batch Data Connectors. This field is only utilized for Healthcare Connectors. |

### `GoogleCloudDiscoveryengineV1alphaStartExperimentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `updateTime` | string (google-datetime) | Output only. The time the operation was last updated. |

### `GoogleCloudDiscoveryengineV1alphaStartExperimentRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Experiment to start. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}` |

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequest` fields

| Field | Type | Description |
|---|---|---|
| `actionSpec` | GoogleCloudDiscoveryengineV1alphaStreamAssistRequestActionSpec | Optional. Specification of actions for the request. |
| `agentsSpec` | GoogleCloudDiscoveryengineV1alphaStreamAssistRequestAgentsSpec | Optional. Specification of agents that are used to serve the request. |
| `generationSpec` | GoogleCloudDiscoveryengineV1alphaStreamAssistRequestGenerationSpec | Optional. Specification of the generation configuration for the request. |
| `query` | GoogleCloudDiscoveryengineV1alphaQuery | Optional. Current user query. Empty query is only supported if `file_ids` are provided (no `file_ids` or `fileIds` field appears in the `StreamAssistRequest` or `Query` schemas of this Discovery document, so how to provide them is not stated; see Notes). In this case, the answer will be generated based on those context files. |
| `session` | string | Optional. The session to use for the request. If specified, the assistant has access to the session history, and the query and the answer are stored there. If `-` is specified as the session ID, or it is left empty, then a new session is created with an automatically generated ID. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}` |
| `toolsSpec` | GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpec | Optional. Specification of tools that are used to serve the request. |
| `userMetadata` | GoogleCloudDiscoveryengineV1alphaAssistUserMetadata | Optional. Information about the user initiating the query. |

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestActionSpec` fields

| Field | Type | Description |
|---|---|---|
| `actionDisabled` | boolean | Optional. If true, actions will not be served for the request. This only works for enterprise edition. |

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestAgentsSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentSpecs` | `array<GoogleCloudDiscoveryengineV1alphaStreamAssistRequestAgentsSpecAgentSpec>` | Optional. Specification of agents that are used to serve the request. |

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestAgentsSpecAgentSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | Required. ID to identify the agent resource serving the request. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) with a length limit of 63 characters. |

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelId` | string | Optional. The Vertex AI model_id used for the generative model. If not set, the default Assistant model will be used. |

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpec` fields

| Field | Type | Description |
|---|---|---|
| `imageGenerationSpec` | GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpecImageGenerationSpec | Optional. Specification of the image generation tool. |
| `vertexAiSearchSpec` | GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpecVertexAiSearchSpec | Optional. Specification of the Vertex AI Search tool. |
| `videoGenerationSpec` | GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpecVideoGenerationSpec | Optional. Specification of the video generation tool. |
| `webGroundingSpec` | GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpecWebGroundingSpec | Optional. Specification of the web grounding tool. If field is present, enables grounding with web search. Works only if Assistant.web_grounding_type is WEB_GROUNDING_TYPE_GOOGLE_SEARCH or WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH. |

### `GoogleCloudDiscoveryengineV1alphaStreamAssistRequestToolsSpecVertexAiSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `dataStoreSpecs` | `array<GoogleCloudDiscoveryengineV1alphaSearchRequestDataStoreSpec>` | Optional. Specs defining DataStores to filter on in a search call and configurations for those data stores. This is only considered for Engines with multiple data stores. |
| `filter` | string | Optional. The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customer might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |

### `GoogleCloudDiscoveryengineV1alphaStreamAssistResponse` fields

| Field | Type | Description |
|---|---|---|
| `answer` | GoogleCloudDiscoveryengineV1alphaAssistAnswer | Assist answer resource object containing parts of the assistant's final answer for the user's query. Not present if the current response doesn't add anything to previously sent AssistAnswer.replies. Observe AssistAnswer.state to see if more parts are to be expected. While the state is `IN_PROGRESS`, the AssistAnswer.replies field in each response will contain replies (reply fragments) to be appended to the ones received in previous responses. AssistAnswer.name won't be filled. If the state is `SUCCEEDED`, `FAILED` or `SKIPPED`, the response is the last response and AssistAnswer.name will have a value. |
| `assistToken` | string | A global unique ID that identifies the current pair of request and stream of responses. Used for feedback and support. |
| `connectorAuthErrors` | `array<GoogleCloudDiscoveryengineV1alphaStreamAssistResponseConnectorAuthError>` | Per-connector authentication errors encountered during the request. Present when one or more connectors failed authentication but the request proceeded with the remaining connectors. |
| `invocationTools` | `array<string>` | The tool names of the tools that were invoked. |
| `invokedSkills` | `array<GoogleCloudDiscoveryengineV1alphaStreamAssistResponseInvokedSkill>` | The skills executed during the turn. |
| `sessionInfo` | GoogleCloudDiscoveryengineV1alphaStreamAssistResponseSessionInfo | Session information. Only included in the final StreamAssistResponse of the response stream. |

### `GoogleCloudDiscoveryengineV1alphaStreamAssistResponseConnectorAuthError` fields

| Field | Type | Description |
|---|---|---|
| `dataConnector` | string | Resource name of the data connector that failed authentication. |
| `errorMessage` | string | Human-readable error message describing the auth failure. |

### `GoogleCloudDiscoveryengineV1alphaStreamAssistResponseInvokedSkill` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The display name of the skill. |
| `name` | string | The resource name of the skill. |

### `GoogleCloudDiscoveryengineV1alphaStreamAssistResponseSessionInfo` fields

| Field | Type | Description |
|---|---|---|
| `session` | string | Name of the newly generated or continued session. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}`. |

### `GoogleCloudDiscoveryengineV1alphaSubmitProgramsEvaluationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `evaluationSubmissions` | `array<GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgramEvaluationSubmission>` | Required. List of program evaluations to submit. At this time, only one evaluation submission is supported. |

### `GoogleCloudDiscoveryengineV1alphaSuggestionDenyListEntry` fields

| Field | Type | Description |
|---|---|---|
| `blockPhrase` | string | Required. Phrase to block from suggestions served. Can be maximum 125 characters. |
| `matchOperator` | string enum | Required. The match operator to apply for this phrase. Whether to block the exact phrase, or block any suggestions containing this phrase. Values: `MATCH_OPERATOR_UNSPECIFIED`, `EXACT_MATCH`, `CONTAINS`. |

### `GoogleCloudDiscoveryengineV1alphaTargetSite` fields

| Field | Type | Description |
|---|---|---|
| `exactMatch` | boolean | Immutable. If set to false, a uri_pattern is generated to include all pages whose address contains the provided_uri_pattern. If set to true, an uri_pattern is generated to try to be an exact match of the provided_uri_pattern or just the specific page if the provided_uri_pattern is a specific one. provided_uri_pattern is always normalized to generate the URI pattern to be used by the search engine. |
| `failureReason` | GoogleCloudDiscoveryengineV1alphaTargetSiteFailureReason | Output only. Failure reason. |
| `generatedUriPattern` | string | Output only. This is system-generated based on the provided_uri_pattern. |
| `indexingStatus` | string enum | Output only. Indexing status. Values: `INDEXING_STATUS_UNSPECIFIED`, `PENDING`, `FAILED`, `SUCCEEDED`, `DELETING`, `CANCELLABLE`, `CANCELLED`. `INDEXING_STATUS_UNSPECIFIED` defaults to `SUCCEEDED`. |
| `name` | string | Output only. The fully qualified resource name of the target site. `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine/targetSites/{target_site}` The `target_site_id` is system-generated. |
| `providedUriPattern` | string | Required. Input only. The user provided URI pattern from which the `generated_uri_pattern` is generated. |
| `rootDomainUri` | string | Output only. Root domain of the provided_uri_pattern. |
| `siteVerificationInfo` | GoogleCloudDiscoveryengineV1alphaSiteVerificationInfo | Output only. Site ownership and validity verification status. |
| `type` | string enum | The type of the target site, e.g., whether the site is to be included or excluded. Values: `TYPE_UNSPECIFIED`, `INCLUDE`, `EXCLUDE`. |
| `updateTime` | string (google-datetime) | Output only. The target site's last updated time. |

### `GoogleCloudDiscoveryengineV1alphaTargetSiteFailureReason` fields

| Field | Type | Description |
|---|---|---|
| `quotaFailure` | GoogleCloudDiscoveryengineV1alphaTargetSiteFailureReasonQuotaFailure | Failed due to insufficient quota. |

### `GoogleCloudDiscoveryengineV1alphaTargetSiteFailureReasonQuotaFailure` fields

| Field | Type | Description |
|---|---|---|
| `totalRequiredQuota` | string (int64) | This number is an estimation on how much total quota this project needs to successfully complete indexing. |

### `GoogleCloudDiscoveryengineV1alphaTenant` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional display name for the tenant, e.g. "My Slack Team". |
| `id` | string | The tenant's instance ID. Examples: Jira ("8594f221-9797-5f78-1fa4-485e198d7cd0"), Slack ("T123456"). |
| `uri` | string | The URI of the tenant, if applicable. For example, the URI of a Jira instance is https://my-jira-instance.atlassian.net, and a Slack tenant does not have a URI. |

### `GoogleCloudDiscoveryengineV1alphaTextInput` fields

| Field | Type | Description |
|---|---|---|
| `context` | GoogleCloudDiscoveryengineV1alphaConversationContext | Conversation context of the input. |
| `input` | string | Text input. |

### `GoogleCloudDiscoveryengineV1alphaTrainCustomModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaTrainCustomModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1alphaImportErrorConfig | The desired location of errors incurred during the data ingestion and training. |
| `gcsTrainingInput` | GoogleCloudDiscoveryengineV1alphaTrainCustomModelRequestGcsTrainingInput | Cloud Storage training input. |
| `modelId` | string | If not provided, a UUID will be generated. |
| `modelType` | string | Model to be trained. Supported values are: \* \*\*search-tuning\*\*: Fine tuning the search system based on data provided. |

### `GoogleCloudDiscoveryengineV1alphaTrainCustomModelRequestGcsTrainingInput` fields

| Field | Type | Description |
|---|---|---|
| `corpusDataPath` | string | The Cloud Storage corpus data which could be associated in train data. The data path format is `gs://<bucket_to_data>/<jsonl_file_name>` (placeholders restored from the source proto; see Notes). A newline delimited jsonl/ndjson file. For search-tuning model, each line should have the \_id, title and text. Example: `{"_id": "doc1", "title": "relevant doc", "text": "relevant text"}` (key `title` quoted; corrected, see Notes) |
| `queryDataPath` | string | The gcs query data which could be associated in train data. The data path format is `gs://<bucket_to_data>/<jsonl_file_name>` (placeholders restored from the source proto; see Notes). A newline delimited jsonl/ndjson file. For search-tuning model, each line should have the \_id and text. Example: {"\_id": "query1", "text": "example query"} |
| `testDataPath` | string | Cloud Storage test data. Same format as train_data_path. If not provided, a random 80/20 train/test split will be performed on train_data_path. |
| `trainDataPath` | string | Cloud Storage training data path whose format should be `gs://<bucket_to_data>/<tsv_file_name>` (placeholders restored from the source proto; see Notes). The file should be in tsv format. Each line should have the doc_id and query_id and score (number) (this order differs from the header and the example below, which put the query ID first; see Notes). For search-tuning model, it should have the query-id corpus-id score as tsv file header. The score should be a number in `[0, inf+)`. The larger the number is, the more relevant the pair is. Example: \* `query-id\tcorpus-id\tscore` \* `query1\tdoc1\t1` |

### `GoogleCloudDiscoveryengineV1alphaTrainCustomModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1alphaImportErrorConfig | Echoes the destination for the complete errors in the request if set. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the data. |
| `metrics` | `map<string, number (double)>` | The metrics of the trained model. |
| `modelName` | string | Fully qualified name of the CustomTuningModel. |
| `modelStatus` | string | The trained model status. Possible values are: \* \*\*bad-data\*\*: The training data quality is bad. \* \*\*no-improvement\*\*: Tuning didn't improve performance. Won't deploy. \* \*\*in-progress\*\*: Model training job creation is in progress. \* \*\*training\*\*: Model is actively training. \* \*\*evaluating\*\*: The model is evaluating trained metrics. \* \*\*indexing\*\*: The model trained metrics are indexing. \* \*\*ready\*\*: The model is ready for serving. |

### `GoogleCloudDiscoveryengineV1alphaTransactionInfo` fields

| Field | Type | Description |
|---|---|---|
| `cost` | number (float) | All the costs associated with the products. These can be manufacturing costs, shipping expenses not borne by the end user, or any other costs, such that: \* Profit = value - tax - cost |
| `currency` | string | Required. Currency code. Use three-character ISO-4217 code. |
| `discountValue` | number (float) | The total discount(s) value applied to this transaction. This figure should be excluded from TransactionInfo.value For example, if a user paid TransactionInfo.value amount, then nominal (pre-discount) value of the transaction is the sum of TransactionInfo.value and TransactionInfo.discount_value This means that profit is calculated the same way, regardless of the discount value, and that TransactionInfo.discount_value can be larger than TransactionInfo.value: \* Profit = value - tax - cost |
| `tax` | number (float) | All the taxes associated with the transaction. |
| `transactionId` | string | The transaction ID with a length limit of 128 characters. |
| `value` | number (float) | Required. Total non-zero value associated with the transaction. This value may include shipping, tax, or other adjustments to the total value that you want to include. |

### `GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerRequest` fields

| Field | Type | Description |
|---|---|---|
| `currentUser` | GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerRequestTransferToCurrentUser | Optional. Transfers ownership to the caller. |
| `previousOwnerDisposition` | string enum | Optional. What happens to the previous owner after the transfer. If unspecified, the previous owner is removed and loses access. Values: `PREVIOUS_OWNER_DISPOSITION_UNSPECIFIED`, `REMOVE`, `KEEP_AS_AGENT_USER`. `PREVIOUS_OWNER_DISPOSITION_UNSPECIFIED` defaults to `REMOVE`. |
| `targetPrincipal` | GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerRequestTransferToTargetPrincipal | Optional. Transfers ownership to a specific principal. |

### `GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerRequestTransferToTargetPrincipal` fields

| Field | Type | Description |
|---|---|---|
| `principal` | string | Required. The new owner, as an IAM member string. Use `user:` for Google identities (e.g. `user:alice@example.com`); use `principal://` for workforce identity federation principals. The new owner must be an individual user who has signed in to the app and has a license that allows creating agents. Groups and service accounts are not supported. |

### `GoogleCloudDiscoveryengineV1alphaTuneEngineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `engine` | string | Required. The resource name of the engine that this tune applies to. Format: `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}` |

### `GoogleCloudDiscoveryengineV1alphaUpdateCmekConfigMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaUpdateCollectionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaUpdateSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaUpdateSessionRequest` fields

| Field | Type | Description |
|---|---|---|
| `session` | GoogleCloudDiscoveryengineV1alphaSession | Required. The Session to update. |
| `updateMask` | string (google-fieldmask) | Indicates which fields in the provided Session to update. The following are NOT supported: \* Session.name If not set or empty, all supported fields are updated. |

### `GoogleCloudDiscoveryengineV1alphaUpdateTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaUserEvent` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudDiscoveryengineV1alphaCustomAttribute>` | Optional. Extra user event features to include in the recommendation model. These attributes must NOT contain data that needs to be parsed or processed further, e.g. JSON or other encodings. If you provide custom attributes for ingested user events, also include them in the user events that you associate with prediction requests. Custom attribute formatting must be consistent between imported events and events provided with prediction requests. This lets the Discovery Engine API use those custom attributes when training models and serving predictions, which helps improve recommendation quality. This field needs to pass all below criteria, otherwise an `INVALID_ARGUMENT` error is returned: \* The key must be a UTF-8 encoded string with a length limit of 5,000 characters. \* For text attributes, at most 400 values are allowed. Empty values are not allowed. Each value must be a UTF-8 encoded string with a length limit of 256 characters. \* For number attributes, at most 400 values are allowed. For product recommendations, an example of extra user information is `traffic_channel`, which is how a user arrives at the site. Users can arrive at the site by coming to the site directly, coming through Google search, or in other ways. |
| `attributionToken` | string | Token to attribute an API response to user action(s) to trigger the event. Highly recommended for user events that are the result of RecommendationService.Recommend. This field enables accurate attribution of recommendation model performance. The value must be one of: \* RecommendResponse.attribution_token for events that are the result of RecommendationService.Recommend. \* SearchResponse.attribution_token for events that are the result of SearchService.Search. This token enables us to accurately attribute page view or conversion completion back to the event and the particular predict response containing this clicked/purchased product. If user clicks on product K in the recommendation results, pass RecommendResponse.attribution_token as a URL parameter to product K's page. When recording events on product K's page, log the RecommendResponse.attribution_token to this field. |
| `completionInfo` | GoogleCloudDiscoveryengineV1alphaCompletionInfo | CompletionService.CompleteQuery details related to the event. This field should be set for `search` event when autocomplete function is enabled and the user clicks a suggestion for search. |
| `conversionType` | string | Optional. Conversion type. Required if UserEvent.event_type is `conversion`. This is a customer-defined conversion name in lowercase letters or numbers separated by "-", such as "watch", "good-visit" etc. Do not set the field if UserEvent.event_type is not `conversion`. This mixes the custom conversion event with predefined events like `search`, `view-item` etc. |
| `dataStore` | string | The DataStore resource full name, of the form `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. Optional. Only required for user events whose data store can't by determined by UserEvent.engine or UserEvent.documents. If data store is set in the parent of write/import/collect user event requests, this field can be omitted. |
| `directUserRequest` | boolean | Should set to true if the request is made directly from the end user, in which case the UserEvent.user_info.user_agent can be populated from the HTTP request. This flag should be set only if the API request is made directly from the end user such as a mobile app (and not if a gateway or a server is processing and pushing the user events). This should not be set when using the JavaScript tag in UserEventService.CollectUserEvent. |
| `documents` | `array<GoogleCloudDiscoveryengineV1alphaDocumentInfo>` | List of Documents associated with this user event. This field is optional except for the following event types: \* `view-item` \* `add-to-cart` \* `purchase` \* `media-play` \* `media-complete` In a `search` event, this field represents the documents returned to the end user on the current page (the end user may have not finished browsing the whole page yet). When a new page is returned to the end user, after pagination/filtering/ordering even for the same query, a new `search` event with different UserEvent.documents is desired. |
| `engine` | string | The Engine resource name, in the form of `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`. Optional. Only required for Engine produced user events. For example, user events from blended search. |
| `entity` | string | Optional. Represents the entity for customers that may run multiple different entities, domains, sites or regions, for example, `Google US`, `Google Ads`, `Waymo`, `google.com`, `youtube.com`, etc. We recommend that you set `entity` to get better per-entity search, completion, and prediction results. |
| `eventTime` | string (google-datetime) | Only required for UserEventService.ImportUserEvents method. Timestamp of when the user event happened. |
| `eventType` | string | Required. User event type. Allowed values are: Generic values: \* `search`: Search for Documents. \* `view-item`: Detailed page view of a Document. \* `view-item-list`: View of a panel or ordered list of Documents. \* `view-home-page`: View of the home page. \* `view-category-page`: View of a category page, e.g. Home > Men > Jeans Retail-related values: \* `add-to-cart`: Add an item(s) to cart, e.g. in Retail online shopping \* `purchase`: Purchase an item(s) Media-related values: \* `media-play`: Start/resume watching a video, playing a song, etc. \* `media-complete`: Finished or stopped midway through a video, song, etc. Custom conversion value: \* `conversion`: Customer defined conversion event. |
| `feedback` | GoogleCloudDiscoveryengineV1alphaFeedback | Optional. This field is optional except for the `add-feedback` event types (`add-feedback` is not among the `eventType` values this schema lists, and whether the API accepts it is unconfirmed; see Notes). |
| `filter` | string | Optional. The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. One example is for `search` events, the associated SearchRequest may contain a filter expression in SearchRequest.filter conforming to https://google.aip.dev/160#filtering. Similarly, for `view-item-list` events that are generated from a RecommendRequest, this field may be populated directly from RecommendRequest.filter conforming to https://google.aip.dev/160#filtering. The value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `mediaInfo` | GoogleCloudDiscoveryengineV1alphaMediaInfo | Media-specific info. |
| `pageInfo` | GoogleCloudDiscoveryengineV1alphaPageInfo | Page metadata such as categories and other critical information for certain event types such as `view-category-page`. |
| `panel` | GoogleCloudDiscoveryengineV1alphaPanelInfo | Panel metadata associated with this user event. |
| `panels` | `array<GoogleCloudDiscoveryengineV1alphaPanelInfo>` | Optional. List of panels associated with this event. Used for page-level impression data. |
| `promotionIds` | `array<string>` | The promotion IDs if this is an event associated with promotions. Currently, this field is restricted to at most one ID. |
| `searchInfo` | GoogleCloudDiscoveryengineV1alphaSearchInfo | SearchService.Search details related to the event. This field should be set for `search` event. |
| `sessionId` | string | A unique identifier for tracking a visitor session with a length limit of 128 bytes. A session is an aggregation of an end user behavior in a time span. A general guideline to populate the session_id: 1. If user has no activity for 30 min, a new session_id should be assigned. 2. The session_id should be unique across users, suggest use uuid or add UserEvent.user_pseudo_id as prefix. |
| `tagIds` | `array<string>` | A list of identifiers for the independent experiment groups this user event belongs to. This is used to distinguish between user events associated with different experiment setups. |
| `transactionInfo` | GoogleCloudDiscoveryengineV1alphaTransactionInfo | The transaction metadata (if any) associated with this user event. |
| `userInfo` | GoogleCloudDiscoveryengineV1alphaUserInfo | Information about the end user. |
| `userPseudoId` | string | Required. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor log in/out of the website. Do not set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. The field should not contain PII or user-data. We recommend to use Google Analytics Client ID (https://developers.google.com/analytics/devguides/collection/analyticsjs/field-reference#clientId) for this field. |

### `GoogleCloudDiscoveryengineV1alphaUserInfo` fields

| Field | Type | Description |
|---|---|---|
| `preciseLocation` | GoogleCloudDiscoveryengineV1alphaUserInfoPreciseLocation | Optional. Input only. Precise location of the user. It is used in Custom Ranking to calculate the distance between the user and the relevant documents. |
| `timeZone` | string | Optional. IANA time zone, e.g. Europe/Budapest. |
| `userAgent` | string | User agent as included in the HTTP header. The field must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. This should not be set when using the client side event reporting with GTM or JavaScript tag in UserEventService.CollectUserEvent or if UserEvent.direct_user_request is set. |
| `userId` | string | Highly recommended for logged-in users. Unique identifier for logged-in user, such as a user name. Don't set for anonymous users. Always use a hashed value for this ID. Don't set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. Represents an opaque ID to the Search API. The Search API doesn't interpret the value in any way. This field is used to associate events with a user across sessions if the events are being uploaded. |

### `GoogleCloudDiscoveryengineV1alphaUserInfoPreciseLocation` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | Location represented by a natural language address. Will later be geocoded and converted to either a point or a polygon. |
| `point` | GoogleTypeLatLng | Optional. Location represented by a latitude/longitude point. |

### `GoogleCloudDiscoveryengineV1alphaUserLicense` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. User created timestamp. |
| `lastLoginTime` | string (google-datetime) | Output only. User last logged in time. If the user has not logged in yet, this field will be empty. |
| `licenseAssignmentState` | string enum | Output only. License assignment state of the user. If the user is assigned with a license config, the user login will be assigned with the license; If the user's license assignment state is unassigned or unspecified, no license config will be associated to the user; Values: `LICENSE_ASSIGNMENT_STATE_UNSPECIFIED`, `ASSIGNED`, `UNASSIGNED`, `NO_LICENSE`, `NO_LICENSE_ATTEMPTED_LOGIN`, `BLOCKED`. |
| `licenseConfig` | string | Optional. The full resource name of the Subscription(LicenseConfig) assigned to the user. |
| `updateTime` | string (google-datetime) | Output only. User update timestamp. |
| `userPrincipal` | string | Required. Immutable. The user principal of the User, could be email address or other prinical identifier. This field is immutable. Admin assign licenses based on the user principal. |
| `userProfile` | string | Optional. The user profile. We user user full name(First name + Last name) as user profile. |

### `GoogleCloudDiscoveryengineV1alphaUserStore` fields

| Field | Type | Description |
|---|---|---|
| `defaultLicenseConfig` | string | Optional. The default subscription LicenseConfig for the UserStore, if UserStore.enable_license_auto_register is true, new users will automatically register under the default subscription. If default LicenseConfig doesn't have remaining license seats left, new users will not be assigned with license and will be blocked for Vertex AI Search features. This is used if `license_assignment_tier_rules` is not configured. |
| `displayName` | string | The display name of the User Store. |
| `enableExpiredLicenseAutoUpdate` | boolean | Optional. Whether to enable license auto update for users in this User Store. If true, users with expired licenses will automatically be updated to use the default license config as long as the default license config has seats left. |
| `enableLicenseAutoRegister` | boolean | Optional. Whether to enable license auto register for users in this User Store. If true, new users will automatically register under the default license config as long as the default license config has seats left. |
| `name` | string | Immutable. The full resource name of the User Store, in the format of `projects/{project}/locations/{location}/userStores/{user_store}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1alphaValidateUserAuthorizationRequest` fields

| Field | Type | Description |
|---|---|---|
| `downstreamConnector` | string | Required. The downstream connector (auth provider) resource name from the consent redirect (`auth_provider_name`). Named `downstream_connector` to disambiguate from the "connector" in the remote agent. |
| `userIdValidationState` | string (byte) | Required. The opaque, encrypted validation state returned by Auth Manager in the consent redirect. Forwarded verbatim to FinalizeCredentials. |

### `GoogleCloudDiscoveryengineV1alphaVideoCharacteristics` fields

| Field | Type | Description |
|---|---|---|
| `audioBitrateKbps` | integer (int32) | Output only. Bitrate of the audio in kbps. |
| `audioCodecs` | `array<string>` | Output only. Audio codecs used in the video. |
| `duration` | string (google-duration) | Output only. Video duration. |
| `frameRate` | number (double) | Output only. Frame rate (frames per second). |
| `height` | integer (int32) | Output only. Video height in pixels. |
| `videoBitrateKbps` | integer (int32) | Output only. Bitrate of the video in kbps. |
| `videoCodecs` | `array<string>` | Output only. Video codecs used in the video. |
| `width` | integer (int32) | Output only. Video width in pixels. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfig` fields

| Field | Type | Description |
|---|---|---|
| `accessSettings` | GoogleCloudDiscoveryengineV1alphaWidgetConfigAccessSettings | Will be used for all widget access settings seen in cloud console integration page. Replaces top deprecated top level properties. |
| `allowPublicAccess` | boolean | Whether allow no-auth integration with widget. If set true, public access to search or other solutions from widget is allowed without authenication token provided by customer hosted backend server. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `allowlistedDomains` | `array<string>` | Allowlisted domains that can load this widget. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `assistantSettings` | GoogleCloudDiscoveryengineV1alphaWidgetConfigAssistantSettings | Optional. Output only. Describes the assistant settings of the widget. |
| `batchAuthStatuses` | `array<GoogleCloudDiscoveryengineV1alphaWidgetConfigBatchAuthStatus>` | Output only. The batch authorization statuses for the widget's connectors. |
| `collectionComponents` | `array<GoogleCloudDiscoveryengineV1alphaWidgetConfigCollectionComponent>` | Output only. Collection components that lists all collections and child data stores associated with the widget config, those data sources can be used for filtering in widget service APIs, users can return results that from selected data sources. For SaaS / Business engines, when `LookupWidgetConfig` is called with `view = WITH_AVAILABLE_CONNECTORS`, this list is additionally augmented with synthetic placeholder entries for connectors the caller may attach but has not yet attached (see `CollectionComponent` for the placeholder contract). The frontend can therefore render a unified list of already-attached and available-to-attach sources by iterating this single field. For Enterprise engines and for the default `view`, only already-attached connectors are returned (today's behavior). |
| `configId` | string | Output only. Unique obfuscated identifier of a WidgetConfig. |
| `contentSearchSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpec | The content search spec that configs the desired behavior of content search. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `createTime` | string (google-datetime) | Output only. Timestamp the WidgetConfig was created. |
| `customerProvidedConfig` | GoogleCloudDiscoveryengineV1alphaWidgetConfigCustomerProvidedConfig | Optional. Output only. Describes the customer related configurations, currently only used for government customers. This field cannot be modified after project onboarding. |
| `dataStoreType` | string enum | Output only. The type of the parent data store. Values: `DATA_STORE_TYPE_UNSPECIFIED`, `SITE_SEARCH`, `STRUCTURED`, `UNSTRUCTURED`, `BLENDED`. |
| `dataStoreUiConfigs` | `array<GoogleCloudDiscoveryengineV1alphaWidgetConfigDataStoreUiConfig>` | Configurable UI configurations per data store. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `defaultSearchRequestOrderBy` | string | The default ordering for search results if specified. Used to set SearchRequest#order_by on applicable requests. https://cloud.google.com/generative-ai-app-builder/docs/reference/rest/v1alpha/projects.locations.dataStores.servingConfigs/search#request-body Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `displayName` | string | Required. The human readable widget config display name. Used in Discovery UI. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `enableAutocomplete` | boolean | Whether or not to enable autocomplete. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableConversationalSearch` | boolean | Whether to allow conversational search (LLM, multi-turn) or not (non-LLM, single-turn). Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enablePrivateKnowledgeGraph` | boolean | Optional. Output only. Whether to enable private knowledge graph. |
| `enableQualityFeedback` | boolean | Turn on or off collecting the search result quality feedback from end users. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableResultScore` | boolean | Whether to show the result score. |
| `enableSafeSearch` | boolean | Whether to enable safe search. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableSearchAsYouType` | boolean | Whether to enable search-as-you-type behavior for the search widget Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableSnippetResultSummary` | boolean | Turn on or off summary for each snippets result. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableSummarization` | boolean | Turn on or off summarization for the search response. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableWebApp` | boolean | Whether to enable standalone web app. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `facetField` | `array<GoogleCloudDiscoveryengineV1alphaWidgetConfigFacetField>` | The configuration and appearance of facets in the end user view. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `fieldsUiComponentsMap` | `map<string, GoogleCloudDiscoveryengineV1alphaWidgetConfigUIComponentField>` | The key is the UI component. Mock. Currently supported `title`, `thumbnail`, `url`, `custom1`, `custom2`, `custom3`. The value is the name of the field along with its device visibility. The 3 custom fields are optional and can be added or removed. `title`, `thumbnail`, `url` are required UI components that cannot be removed. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `geminiBundle` | boolean | Output only. Whether the subscription is gemini bundle or not. |
| `homepageSetting` | GoogleCloudDiscoveryengineV1alphaWidgetConfigHomepageSetting | Optional. Describes the homepage settings of the widget. |
| `industryVertical` | string enum | Output only. The industry vertical that the WidgetConfig registers. The WidgetConfig industry vertical is based on the associated Engine. Values: `INDUSTRY_VERTICAL_UNSPECIFIED`, `GENERIC`, `MEDIA`, `HEALTHCARE_FHIR`. |
| `llmEnabled` | boolean | Output only. Whether LLM is enabled in the corresponding data store. |
| `minimumDataTermAccepted` | boolean | Output only. Whether the customer accepted data use terms. |
| `name` | string | Immutable. The full resource name of the widget config. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/widgetConfigs/{widget_config_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `nodes` | `array<GoogleCloudDiscoveryengineV1alphaWidgetConfigNode>` | Output only. The nodes associated with the Widget Config. |
| `resultDisplayType` | string enum | The type of snippet to display in UCS widget. - RESULT_DISPLAY_TYPE_UNSPECIFIED for existing users. - SNIPPET for new non-enterprise search users. - EXTRACTIVE_ANSWER for new enterprise search users. Deprecated (`deprecated: true` in the Discovery document; see Notes). Values: `RESULT_DISPLAY_TYPE_UNSPECIFIED`, `SNIPPET`, `EXTRACTIVE_ANSWER`. |
| `solutionType` | string enum | Required. Immutable. Specifies the solution type that this WidgetConfig can be used for. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `uiBranding` | GoogleCloudDiscoveryengineV1alphaWidgetConfigUiBrandingSettings | Describes search widget UI branding settings, such as the widget title, logo, favicons, and colors. |
| `uiSettings` | GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettings | Describes general widget search settings as seen in cloud console widget configuration page. Replaces top deprecated top level properties. |
| `updateTime` | string (google-datetime) | Output only. Timestamp the WidgetConfig was updated. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigAccessSettings` fields

| Field | Type | Description |
|---|---|---|
| `allowPublicAccess` | boolean | Whether public unauthenticated access is allowed. |
| `allowlistedDomains` | `array<string>` | List of domains that are allowed to integrate the search widget. |
| `enableWebApp` | boolean | Whether web app access is enabled. |
| `languageCode` | string | Optional. Language code for user interface. Use language tags defined by BCP47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). If unset, the default language code is "en-US". |
| `workforceIdentityPoolProvider` | string | Optional. The workforce identity pool provider used to access the widget. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigAssistantSettings` fields

| Field | Type | Description |
|---|---|---|
| `defaultWebGroundingToggleOff` | boolean | Output only. This field controls the default web grounding toggle for end users if `web_grounding_type` is set to `WEB_GROUNDING_TYPE_GOOGLE_SEARCH` or `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`. By default, this field is set to false. If `web_grounding_type` is `WEB_GROUNDING_TYPE_GOOGLE_SEARCH` or `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`, end users will have web grounding enabled by default on UI. If true, grounding toggle will be disabled by default on UI. End users can still enable web grounding in the UI if web grounding is enabled. |
| `disableLocationContext` | boolean | Optional. Output only. Whether to disable user location context. |
| `googleSearchGroundingEnabled` | boolean | Whether or not the Google search grounding toggle is shown. Deprecated. Use web_grounding_type instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `webGroundingType` (`web_grounding_type` in the description). |
| `webGroundingType` | string enum | Optional. The type of web grounding to use. Values: `WEB_GROUNDING_TYPE_UNSPECIFIED`, `WEB_GROUNDING_TYPE_DISABLED`, `WEB_GROUNDING_TYPE_GOOGLE_SEARCH`, `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigBatchAuthStatus` fields

| Field | Type | Description |
|---|---|---|
| `batchAuthorizationGroup` | string | Output only. The batch authorization group the placeholder belongs to. |
| `connectorAuthState` | GoogleCloudDiscoveryengineV1alphaWidgetConfigConnectorAuthState | Output only. The current authorization state for this connector. |
| `placeholder` | string | Output only. It is the batch authorization group placeholder full resource name. This is not a real data connector resource. E.g. projects/{project}/locations/{location}/collections/oauth_placeholder_google_workspace/dataStores/dataConnector. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigCollectionComponent` fields

| Field | Type | Description |
|---|---|---|
| `connectorAuthState` | GoogleCloudDiscoveryengineV1alphaWidgetConfigConnectorAuthState | Output only. The auth uri of the connector source. |
| `connectorIconLink` | string | Output only. The icon link of the connector source. |
| `dataSource` | string | The name of the data source, retrieved from `Collection.data_connector.data_source`. |
| `dataSourceDisplayName` | string | Output only. The display name of the data source. |
| `dataSourceEndUserDisplayName` | string | Output only. The end-user-facing display name of the data source, sourced from `ConnectorSource.end_user_display_name`. When unset, clients fall back to `data_source_display_name`. |
| `dataSourceVersion` | number (double) | Output only. The version of the connector definition backing this collection, mirroring `DataConnector.data_source_version`. |
| `dataStoreComponents` | `array<GoogleCloudDiscoveryengineV1alphaWidgetConfigDataStoreComponent>` | For the data store collection, list of the children data stores. |
| `displayName` | string | The display name of the collection. |
| `id` | string | Output only. the identifier of the collection, used for widget service. For now it refers to collection_id, in the future we will migrate the field to encrypted collection name UUID. For synthetic placeholder entries (see message-level comment) this is a synthetic placeholder id, not a real collection_id. |
| `isFirstParty` | boolean | Output only. Whether this is a first-party (Google-owned) connector, as opposed to a third-party connector. |
| `metadata` | GoogleCloudDiscoveryengineV1alphaDataConnectorConnectorMetadata | Output only. User-facing connector metadata (`title`, `description`, `short_description`, `author`, `note`), retrieved from the registry `ConnectorSource.metadata` (joined by data source). Shown on the connector detail page. |
| `name` | string | The name of the collection. It should be collection resource name. Format: `projects/{project}/locations/{location}/collections/{collection_id}`. For APIs under WidgetService, such as WidgetService.LookupWidgetConfig, the project number and location part is erased in this field. For synthetic placeholder entries (see message-level comment) this carries a synthetic placeholder collection id that does not correspond to a real collection. Callers must not attempt to resolve / GET this resource until the user authorizes the connector. |
| `tag` | string | Output only. The version-independent label of the connector backing this collection, mirroring `DataConnector.tag`. Unlike the version-pinned data store id it survives a connector version upgrade, so an upgraded connector keeps the same tag. Not a unique key. As `DataConnector.tag` documents, several connectors may share a tag under the same (project, location, collection, data_source), and tag-based lookup resolves to the one with the greatest create_time. Clients must not treat this as a connector identifier. Empty when the connector was created before the tag-write launch, and for synthetic placeholder entries, which have no underlying `DataConnector`. Populated only when `ConnectorsFeature.enable_connector_tag` is on. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigConnectorAuthState` fields

| Field | Type | Description |
|---|---|---|
| `authState` | string enum | Output only. The authorization state of the data connector. Values: `AUTH_STATE_UNSPECIFIED`, `AUTHORIZED`, `EXPIRED`, `ACTIONS_DISABLED`, `NO_AUTH`. |
| `authorizationUri` | string | Output only. The authorization uri for the data connector. For synthetic placeholder `CollectionComponent` entries (returned by `LookupWidgetConfig` with `view = WITH_AVAILABLE_CONNECTORS` on SaaS / Business engines), this field is left empty. The widget should call `WidgetService.WidgetBuildAuthorizationUrl` on the user's "Connect" click to obtain a freshly-built authorization URL. |
| `updateTime` | string (google-datetime) | Output only. The authorization state update timestamp. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigCustomerProvidedConfig` fields

| Field | Type | Description |
|---|---|---|
| `complianceLevel` | string enum | Output only. The customer's Assured Workloads compliance level. `customer_type` collapses every compliance level into a single `GOVERNMENT_CUSTOMER` value, so a client that gates a feature on one specific level rather than on government status as a whole must read this field instead. Values: `COMPLIANCE_LEVEL_UNSPECIFIED`, `COMPLIANCE_LEVEL_FEDRAMP_HIGH`, `COMPLIANCE_LEVEL_IL4`, `COMPLIANCE_LEVEL_IL5`, `COMPLIANCE_LEVEL_ITAR`. |
| `customerType` | string enum | Customer type. Values: `DEFAULT_CUSTOMER`, `GOVERNMENT_CUSTOMER`. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigDataStoreComponent` fields

| Field | Type | Description |
|---|---|---|
| `contentConfig` | string enum | Output only. The content config of the data store. Values: `CONTENT_CONFIG_UNSPECIFIED`, `NO_CONTENT`, `CONTENT_REQUIRED`, `PUBLIC_WEBSITE`, `GOOGLE_WORKSPACE`. |
| `dataStoreConfigType` | string enum | Output only. The type of the data store config. Values: `DATA_STORE_CONFIG_TYPE_UNSPECIFIED`, `ALLOW_DB_CONFIG`, `THIRD_PARTY_OAUTH_CONFIG`, `NOTEBOOKLM_CONFIG`. |
| `displayName` | string | The display name of the data store. |
| `entityName` | string | The name of the entity, retrieved from `Collection.data_connector.entities.entityName`. |
| `id` | string | Output only. the identifier of the data store, used for widget service. For now it refers to data_store_id, in the future we will migrate the field to encrypted data store name UUID. |
| `name` | string | The name of the data store. It should be data store resource name Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. For APIs under WidgetService, such as WidgetService.LookupWidgetConfig, the project number and location part is erased in this field. |
| `workspaceType` | string enum | Output only. Workspace Source Types for workspace data, retrieved from `DataStore.workspace_config.type`. Values: `TYPE_UNSPECIFIED`, `GOOGLE_DRIVE`, `GOOGLE_MAIL`, `GOOGLE_SITES`, `GOOGLE_CALENDAR`, `GOOGLE_CHAT`, `GOOGLE_GROUPS`, `GOOGLE_KEEP`, `GOOGLE_PEOPLE`, `GOOGLE_WORKSPACE`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudDiscoveryengineV1alphaSearchResponse` ends with the sentence that starts "In REST, `servingConfigs.search` and `servingConfigs.searchLite` are POST methods"; the Discovery description does not say this. It follows from the same Discovery document, where both methods are POST and `pageToken` is a field of `GoogleCloudDiscoveryengineV1alphaSearchRequest`, not a query parameter.
- Added to the Discovery description: the `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSnippetSpec.maxSnippetCount` and `GoogleCloudDiscoveryengineV1alphaWidgetConfigAssistantSettings.googleSearchGroundingEnabled` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Source inconsistency: the `rankingExpression` descriptions say "`is_nan(signal)` -- returns 0 if signal is NaN, 1 otherwise.", while the custom ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking, see `custom-ranking.md`) says "`is_nan(expression)`: When the expression evaluates to being NaN, such as when a signal is missing for a document, `1` is returned. Otherwise, `0` is returned."; the two are opposite, and neither text says which is current, so check the return value with the API version you use before a formula relies on it (for example the `0.3 * is_nan(keyword_similarity_score)` term of the second formula example).
- Source inconsistency: the `feedback` field of the `UserEvent` schemas is described as "optional except for the `add-feedback` event types", but the `eventType` description of the same schemas, which lists the allowed values, does not include `add-feedback`; the source proto has the same two comments (google/cloud/discoveryengine/v1beta/user_event.proto, googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/user_event.proto). Neither says whether `add-feedback` is accepted, so check it against the current user event documentation before you send or validate it.
- Source inconsistency: the `trainDataPath` description first lists the columns as "the doc_id and query_id and score", then gives the header and the example in the order query ID, corpus ID, score (`query-id\tcorpus-id\tscore`, `query1\tdoc1\t1`); the source proto has the same text (google/cloud/discoveryengine/v1beta/search_tuning_service.proto, googleapis commit 56eddd2). In the example, `\t` stands for the tab character that separates the columns of a TSV file, not the two characters `\` and `t`.
- Rewritten from the Discovery document: the `dataStoreSpecs` description says the field "is only considered for Engines with multiple data stores" and then "Unless it specifies exactly one data store, some request fields ... return an `INVALID_ARGUMENT` error."; the table begins that sentence with "On such an engine," so the restriction reads as one for engines with multiple data stores, as the preceding sentences describe.
- Shortened from the Discovery description: the `SearchRequest.DataStoreSpec` description ends with "Otherwise, an `INVALID_ARGUMENT` error is returned." without a condition; the `dataStoreSpecs` field of `SearchRequest` says that, unless it specifies exactly one data store, some request fields, such as `order_by` and `query_expansion_spec`, are not supported and return an `INVALID_ARGUMENT` error.
- Corrected from the Discovery document: the `orderBy` description of `FacetSpec.FacetKey` begins "The order in which documents are returned.", but its allowed values (`count desc`, `value desc`) order `SearchResponse.Facet.values`; the order of the documents is set by `SearchRequest.orderBy`.
- Corrected from the Discovery document: the facet value descriptions give the interval example as `10, 20)` and the reference as `[SearchRequest.FacetSpec.FacetKey.intervals`, with brackets dropped; google/cloud/discoveryengine/v1beta/search_service.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto) reads `[10, 20)` (in interval notation, `10` included and `20` excluded) and links `SearchRequest.FacetSpec.FacetKey.intervals`.
- Corrected from the Discovery document: the `rankingExpression` descriptions flatten the list of supported functions into `Supported functions: * double * relevance_score * double * dotProduct(embedding_field_path)`; google/cloud/discoveryengine/v1beta/search_service.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto) has two list items, `double * relevance_score` and `double * dotProduct(embedding_field_path)`, each a coefficient multiplied by a function.
- Source inconsistency: the `query` description of the `StreamAssistRequest` schemas says "Empty query is only supported if `file_ids` are provided", but the `StreamAssistRequest` and `Query` schemas of the v1, v1alpha and v1beta Discovery documents have no `file_ids` / `fileIds` field; do not send an empty `query` relying on this sentence until you find where the API takes the file IDs.
- Source inconsistency: for `RANK_BY_EMBEDDING`, the `rankingExpression` descriptions use `relevance_score` (the `Supported functions:` items `double * relevance_score` and `double * dotProduct(embedding_field_path)`), while the custom ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking, see `custom-ranking.md`) writes "(`double * relevanceScore`)"; the same guide lists `relevance_score` among the signals for `RANK_BY_FORMULA`. Check which spelling the API version you use accepts before you rely on it.
- Corrected from the Discovery document: the freshness `attributeValue` descriptions (boost control points) read "The value must be formatted as an XSD `dayTimeDuration` value (a restricted subset of an ISO 8601 duration value). The pattern for this is: `nDnM]`."; the bracketed parts of the pattern were dropped, and google/cloud/discoveryengine/v1beta/control.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/control.proto) and google/cloud/discoveryengine/v1beta/search_service.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto), googleapis commit 56eddd2, read "The pattern for this is: `[nD][T[nH][nM][nS]]`.". The XSD wording does not match the pattern: the lexical form of the XSD `dayTimeDuration` type (https://www.w3.org/TR/xmlschema11-2/#dayTimeDuration) requires a leading `P`, while the pattern, the examples of some of the same descriptions (`5D`, `3DT12H30M`, `T24H`) and the boost search results guide (`2DT12H`, https://docs.cloud.google.com/generative-ai-app-builder/docs/boost-search-results, see `boost-search-results.md`) have none, so this page states the product notation; neither source says whether the API also accepts the `P` form.
- Corrected from the Discovery document: the second `rankingExpression` formula example, `0.2 * exp(fill_nan(semantic_similarity_score, 0)) + 0.3 * is_nan(keyword_similarity_score)`, is explained as adding "constant 0.3 adjustment to the final score if `semantic_similarity_score` is NaN"; its `is_nan` term tests `keyword_similarity_score`, so this page names that signal and does not say for which value the 0.3 is added.
- Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:'ANY("king kong")'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\"persona_A\")"` on that page).
- Corrected from the Discovery document: the `rankingExpression` descriptions spell the signal `semantic_smilarity_score` in two of the example explanations; the same descriptions list the supported signal as `semantic_similarity_score`, which this page uses.
- Corrected from the Discovery document: the `corpusDataPath` and `queryDataPath` descriptions (`GcsTrainingInput`) give the data path format as `gs:///`, with the placeholders dropped; in google/cloud/discoveryengine/v1beta/search_tuning_service.proto (and the v1 and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_tuning_service.proto) both comments read "The data path format is `gs://<bucket_to_data>/<jsonl_file_name>`.", which this page shows.
- Corrected from the Discovery document: the `trainDataPath` description (`GcsTrainingInput`) gives the format as `gs:///`; in google/cloud/discoveryengine/v1beta/search_tuning_service.proto (and the v1 and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_tuning_service.proto) the comment reads "`gs://<bucket_to_data>/<tsv_file_name>`", which this page shows.
- Corrected from the Discovery document: the `corpusDataPath` example line reads `{"_id": "doc1", title: "relevant doc", "text": "relevant text"}`, with the key `title` unquoted (the source proto comment is the same); a JSONL line must be valid JSON, where object keys are strings in double quotes, so this page quotes it.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSnippetSpec.maxSnippetCount` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "To control snippet return, use `return_snippet` field." REST JSON field name of the replacement (a separate field with its own type; see its row): `returnSnippet` (`return_snippet` in the description).
- Deprecated: `GoogleCloudDiscoveryengineV1alphaSearchRequestContentSearchSpecSnippetSpec.referenceOnly` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.allowPublicAccess` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.allowlistedDomains` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.contentSearchSpec` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.dataStoreUiConfigs` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.defaultSearchRequestOrderBy` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.enableAutocomplete` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.enableConversationalSearch` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.enableQualityFeedback` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.enableSafeSearch` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.enableSearchAsYouType` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.enableSnippetResultSummary` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.enableSummarization` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.enableWebApp` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.facetField` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.fieldsUiComponentsMap` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfig.resultDisplayType` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaWidgetConfigAssistantSettings.googleSearchGroundingEnabled` (v1alpha) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use web_grounding_type instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `webGroundingType` (`web_grounding_type` in the description).
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

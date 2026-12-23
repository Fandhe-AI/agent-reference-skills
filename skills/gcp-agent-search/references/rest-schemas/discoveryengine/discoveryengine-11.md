---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 11/12)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1betaListServingConfigsResponse`

- Response for ListServingConfigs method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListSessionsResponse`

- Response for ListSessions method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListTargetSitesResponse`

- Response message for SiteSearchEngineService.ListTargetSites method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaListUserLicensesResponse`

- Response message for UserLicenseService.ListUserLicenses.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaMediaInfo`

- Media-specific user event information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaNaturalLanguageQueryUnderstandingConfig`

- Configuration for Natural Language Query Understanding.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaObservabilityConfig`

- Observability config for a resource.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaObtainCrawlRateRequest`

- Request message for CrawlRateManagementService.ObtainCrawlRate method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaObtainCrawlRateResponse`

- Response message for CrawlRateManagementService.ObtainCrawlRate method. The response contains organcic or dedicated crawl rate time series data for monitoring, depending on whether dedicated crawl rate is set.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaOrganicCrawlRateTimeSeries`

- The historical organic crawl rate timeseries data, used for monitoring. Organic crawl is auto-determined by Google to crawl the user's website when dedicate crawl is not set. Crawl rate is the QPS of crawl request Google sends to the user's website.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaPageInfo`

- Detailed page information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaPanelInfo`

- Detailed panel information associated with a user event.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaPauseEngineRequest`

- Request for pausing training of an engine.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaPrincipal`

- Principal identifier of a user or a group.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaProject`

- Metadata and configurations for a Google Cloud project in the service.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaProjectConfigurableBillingStatus`

- Represents the currently effective configurable billing parameters. These values are derived from the customer's subscription history stored internally and reflect the thresholds actively being used for billing purposes at the time of the GetProject call. This includes the start_time of the subscription and may differ from the values in `customer_provided_config` due to billing rules (e.g., scale-downs taking effect only at the start of a new month). We also include the update type to indicate the type of update performed on the configurable billing configuration in the UpdateProject operation.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaProjectConfigurableBillingStatusAgentSearchTokenSubscriptionStatus`

- Per-model Agent Search TPM subscription status. One entry per active `core_subscription.agent_search_token_subscriptions[*]` entry in the customer-provided config; populated by UpdateProject and GetProject. The lifecycle scalars on this message (`start_time`, `terminate_time`, `update_type`, `tpm_threshold_next_update_time`) are per (project, model_version) — siblings of the whole-relationship `start_time` / `terminate_time` / `update_type` on the enclosing ConfigurableBillingStatus, but scoped to this specific Agent Search TPM subscription instead of to the overall customer-configurable- pricing relationship. This per-instance granularity is intentional: the underlying SubV3 storage is per-(project, model_version), so each model has its own activation, termination, and deferred-update clock; surfacing that on the response gives customers the granularity they need to manage per-model commitments independently. QPM / IndexingCore differ — their storage is one row per (project, location), so their lifecycle is represented only by the whole- relationship scalars on ConfigurableBillingStatus.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfig`

- Customer provided configurations.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfig`

- Configuration for NotebookLM.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicy`

- Data protection policy config for NotebookLM.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicySensitiveDataProtectionPolicy`

- Specifies a Sensitive Data Protection (https://cloud.google.com/sensitive-data-protection/docs/sensitive-data-protection-overview) policy.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfigModelArmorConfig`

- Configuration for customer defined Model Armor templates to be used for sanitizing user prompts and LLM responses.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigResourceAccessControlConfig`

- Controls resource-level access control for Gemini Enterprise users.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaProjectServiceTerms`

- Metadata about the terms of service.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaProvisionProjectMetadata`

- Metadata associated with a project provision operation.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaProvisionProjectRequest`

- Request for ProjectService.ProvisionProject method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaProvisionProjectRequestSaasParams`

- Parameters for Agentspace.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaPurgeCompletionSuggestionsRequest`

- Request message for CompletionService.PurgeCompletionSuggestions method.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaPurgeDocumentsMetadata`

- Metadata related to the progress of the PurgeDocuments operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaPurgeDocumentsRequest`

- Request message for DocumentService.PurgeDocuments method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaPurgeDocumentsRequestInlineSource`

- The inline source for the input config for DocumentService.PurgeDocuments method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaPurgeDocumentsResponse`

- Response message for DocumentService.PurgeDocuments method. If the long running operation is successfully done, then this message is returned by the google.longrunning.Operations.response field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaPurgeErrorConfig`

- Configuration of destination for Purge related errors.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaPurgeIdentityMappingsRequest`

- Request message for IdentityMappingStoreService.PurgeIdentityMappings
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaPurgeIdentityMappingsRequestInlineSource`

- The inline source to purge identity mapping entries from.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaPurgeSuggestionDenyListEntriesMetadata`

- Metadata related to the progress of the PurgeSuggestionDenyListEntries operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaPurgeSuggestionDenyListEntriesRequest`

- Request message for CompletionService.PurgeSuggestionDenyListEntries method.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaPurgeSuggestionDenyListEntriesResponse`

- Response message for CompletionService.PurgeSuggestionDenyListEntries method.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaPurgeUserEventsRequest`

- Request message for PurgeUserEvents method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaQualityMetrics`

- Describes the metrics produced by the evaluation.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaQualityMetricsTopkMetrics`

- Stores the metric values at specific top-k levels.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaQuery`

- Defines a user inputed query.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaRankRequest`

- Request message for RankService.Rank method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaRankResponse`

- Response message for RankService.Rank method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaRankingRecord`

- Record message for RankService.Rank method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaRecommendRequest`

- Request message for Recommend method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaRecommendResponse`

- Response message for Recommend method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaRecommendResponseRecommendationResult`

- RecommendationResult represents a generic recommendation result with associated metadata.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaRecrawlUrisRequest`

- Request message for SiteSearchEngineService.RecrawlUris method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaRemoveDedicatedCrawlRateMetadata`

- Metadata related to the progress of the CrawlRateManagementService.RemoveDedicatedCrawlRate operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaRemoveDedicatedCrawlRateRequest`

- Request message for CrawlRateManagementService.RemoveDedicatedCrawlRate method. The user can remove the dedicated crawl rate for a crawl_rate_scope they own, and Google will fall back to organic crawl, and the crawl rate will be determined by Google.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaRemoveDedicatedCrawlRateResponse`

- Response message for CrawlRateManagementService.RemoveDedicatedCrawlRate method. It simply returns the state of the response, and an error message if the state is FAILED.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaRemoveSuggestionRequest`

- Request message for CompletionService.RemoveSuggestion method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaRemoveSuggestionResponse`

- Response message for CompletionService.RemoveSuggestion method.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaReply`

- Defines a reply message to user.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaReplyReference`

- Defines reference in reply.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaResumeEngineRequest`

- Request for resuming training of an engine.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaRetractLicenseConfigRequest`

- Request message for LicenseConfigService.RetractLicenseConfig method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaRetractLicenseConfigResponse`

- Response message for LicenseConfigService.RetractLicenseConfig method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSafetyRating`

- Safety rating corresponding to the generated content.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSampleQuery`

- Sample Query captures metadata to be used for evaluation.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSampleQueryQueryEntry`

- Query Entry captures metadata to be used for search evaluation.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSampleQueryQueryEntryTarget`

- Defines the parameters of the query's expected outcome.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSampleQuerySet`

- A SampleQuerySet is the parent resource of SampleQuery, and contains the configurations shared by all SampleQuery under it.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSchema`

- Defines the structure and layout of a type of document data.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchInfo`

- Detailed search information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchLinkPromotion`

- Promotion proto includes uri and other helping information to display the promotion.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequest`

- Request message for SearchService.Search method.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpec`

- Boost specification to boost certain documents.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpecConditionBoostSpec`

- Boost applies to documents which match a condition.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpecConditionBoostSpecBoostControlSpec`

- Specification for custom ranking based on customer specified attribute value. It provides more controls for customized ranking than the simple (condition, boost) combination above.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpecConditionBoostSpecBoostControlSpecControlPoint`

- The control points used to define the curve. The curve defined through these control points can only be monotonically increasing or decreasing(constant values are acceptable).
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpec`

- A specification for configuring the behavior of content search.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecChunkSpec`

- Specifies the chunk spec to be returned from the search response. Only available if the SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecExtractiveContentSpec`

- A specification for configuring the extractive content in a search response.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSnippetSpec`

- A specification for configuring snippets in a search response.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpec`

- A specification for configuring a summary returned in a search response.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpecModelPromptSpec`

- Specification of the prompt to use with the model.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpecModelSpec`

- Specification of the model.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpecMultiModalSpec`

- Multimodal specification: Will return an image from specified source. If multiple sources are specified, the pick is a quality based decision.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestCrowdingSpec`

- Specification for crowding. Crowding improves the diversity of search results by limiting the number of results that share the same field value. For example, crowding on the color field with a max_count of 3 and mode DROP_CROWDED_RESULTS will return at most 3 results with the same color across all pages.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestCustomRankingParams`

- Configuration parameters for the Custom Ranking feature.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestDataStoreSpec`

- A struct to define data stores to filter on in a search call and configurations for those data stores (for the conditions that return `INVALID_ARGUMENT`, see the `dataStoreSpecs` field of `SearchRequest`; see Notes).
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestDisplaySpec`

- Specifies features for display, like match highlighting.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestEmbeddingSpec`

- The specification that uses customized query embedding vector to do semantic document retrieval.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestEmbeddingSpecEmbeddingVector`

- Embedding vector.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestFacetSpec`

- A facet specification to perform faceted search.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestFacetSpecFacetKey`

- Specifies how a facet is computed.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestImageQuery`

- Specifies the image query input.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestNaturalLanguageQueryUnderstandingSpec`

- Specification to enable natural language understanding capabilities for search requests.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestPersonalizationSpec`

- The specification for personalization.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestQueryExpansionSpec`

- Specification to determine under which conditions query expansion should occur.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestRelevanceFilterSpec`

- Relevance filtering specification.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestRelevanceFilterSpecRelevanceThresholdSpec`

- Specification for relevance filtering on a specific sub-search.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestRelevanceScoreSpec`

- The specification for returning the document relevance score.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestSearchAddonSpec`

- SearchAddonSpec is used to disable add-ons for search as per new repricing model. By default if the SearchAddonSpec is not specified, we consider that the customer wants to enable them wherever applicable.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestSearchAsYouTypeSpec`

- Specification for search as you type in search requests.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestSearchAsYouTypeSpecField`

- A schema field to be used for Search As You Type scoring on this request. Overrides any data-store-level Search As You Type field configuration for the duration of the request.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestSessionSpec`

- Session specification.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchRequestSpellCorrectionSpec`

- The specification for query spell correction.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSearchResponse`

- Response message for SearchService.Search method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseFacet`

- A facet result.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseFacetFacetValue`

- A facet value which contains value names and their count.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseGeoSearchDebugInfo`

- Debug information specifically related to forward geocoding issues arising from Geolocation Search.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseGuidedSearchResult`

- Guided search result. The guided search helps user to refine the search results and narrow down to the real needs from a broaded search results.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseGuidedSearchResultRefinementAttribute`

- Useful attribute for search result refinements.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfo`

- Information describing what natural language understanding was done on the input query.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilter`

- The filters that were extracted from the input query represented in a structured form.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterAndExpression`

- Logical `And` operator.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression`

- The expression denoting the filter that was extracted from the input query.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterGeolocationConstraint`

- Constraint of a geolocation field. Name of the geolocation field as defined in the schema.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterNumberConstraint`

- Constraint expression of a number field. Example: price < 100.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterOrExpression`

- Logical `Or` operator.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterStringConstraint`

- Constraint expression of a string field.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseOneBoxResult`

- OneBoxResult is a holder for all results of specific type that we want to display in UI differently.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseQueryExpansionInfo`

- Information describing query expansion including whether expansion has occurred.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSearchResult`

- Represents the search results.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSearchResultRankSignals`

- A set of ranking signals.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSearchResultRankSignalsCustomSignal`

- Custom clearbox signal represented by name and value pair.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSearchResultRetrievalSignals`

- Contains a set of signals used by the relevance filter.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSessionInfo`

- Information about the session.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummary`

- Summary of the top N search results specified by the summary spec.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryBlobAttachment`

- Stores binarydata attached to text answer, e.g. image, video, audio, etc.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryBlobAttachmentBlob`

- Stores type and data of the blob.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryCitation`

- Citation info for a segment.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryCitationMetadata`

- Citation metadata.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryCitationSource`

- Citation source.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryReference`

- Document reference.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryReferenceChunkContent`

- Chunk content.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummarySafetyAttributes`

- Safety Attribute categories and their associated confidence scores.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummarySummaryWithMetadata`

- Summary with metadata information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaServingConfig`

- Configures metadata that is used to generate serving time results (e.g. search results or recommendation predictions). The ServingConfig is passed in the search and predict request and generates results.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaServingConfigGenericConfig`

- Specifies the configurations needed for Generic Discovery.Currently we support: \* `content_search_spec`: configuration for generic content search.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaServingConfigMediaConfig`

- Specifies the configurations needed for Media Discovery. Currently we support: \* `demote_content_watched`: Threshold for watched content demotion. Customers can specify if using watched content demotion or use viewed detail page. Using the content watched demotion, customers need to specify the watched minutes or percentage exceeds the threshold, the content will be demoted in the recommendation result. \* `promote_fresh_content`: cutoff days for fresh content promotion. Customers can specify if using content freshness promotion. If the content was published within the cutoff days, the content will be promoted in the recommendation result. Can only be set if SolutionType is SOLUTION_TYPE_RECOMMENDATION.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSession`

- External session proto definition.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSessionConfig`

- Configuration for the session.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSessionConfigSessionTtl`

- Defines the TTL for sessions.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSessionTurn`

- Represents a turn, including a query from the user and a answer from service.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSetDedicatedCrawlRateMetadata`

- Metadata related to the progress of the CrawlRateManagementService.SetDedicatedCrawlRate operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSetDedicatedCrawlRateRequest`

- Request message for CrawlRateManagementService.SetDedicatedCrawlRate method. The user can set the crawl rate for a crawl_rate_scope they own. They can set up an overall crawl rate, or set up a user-triggered crawl rate and a auto-refresh crawl rate separately. If an overall crawl rate is set, Vertex AI will automatically splits crawl_rate into user-triggered and auto-refresh.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSetDedicatedCrawlRateResponse`

- Response message for CrawlRateManagementService.SetDedicatedCrawlRate method. It simply returns the state of the response, and an error message if the state is FAILED.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSingleRegionKey`

- Metadata for single-regional CMEKs.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSiteSearchEngine`

- SiteSearchEngine captures DataStore level site search persisting configurations. It is a singleton value per data store.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSiteVerificationInfo`

- Verification information for target sites in advanced site search.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaSitemap`

- A sitemap for the SiteSearchEngine.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### Shape of `GoogleCloudDiscoveryengineV1betaListServingConfigsResponse`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "nextPageToken": "string",
  "servingConfigs": "array<GoogleCloudDiscoveryengineV1betaServingConfig>"
}
```

### Example `GoogleCloudDiscoveryengineV1betaListServingConfigsResponse` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "nextPageToken": "",
  "servingConfigs": []
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1betaListServingConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |
| `servingConfigs` | `array<GoogleCloudDiscoveryengineV1betaServingConfig>` | All the ServingConfigs for a given dataStore. |

### `GoogleCloudDiscoveryengineV1betaListSessionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |
| `sessions` | `array<GoogleCloudDiscoveryengineV1betaSession>` | All the Sessions for a given data store. |

### `GoogleCloudDiscoveryengineV1betaListTargetSitesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `targetSites` | `array<GoogleCloudDiscoveryengineV1betaTargetSite>` | List of TargetSites. |
| `totalSize` | integer (int32) | The total number of items matching the request. This will always be populated in the response. |

### `GoogleCloudDiscoveryengineV1betaListUserLicensesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `userLicenses` | `array<GoogleCloudDiscoveryengineV1betaUserLicense>` | All the customer's UserLicenses. |

### `GoogleCloudDiscoveryengineV1betaMediaInfo` fields

| Field | Type | Description |
|---|---|---|
| `mediaProgressDuration` | string (google-duration) | The media progress time in seconds, if applicable. For example, if the end user has finished 90 seconds of a playback video, then MediaInfo.media_progress_duration.seconds should be set to 90 (in REST JSON, `"mediaProgressDuration": "90s"`; see Notes). |
| `mediaProgressPercentage` | number (float) | Media progress should be computed using only the media_progress_duration relative to the media total length. This value must be between `[0, 1.0]` inclusive. If this is not a playback or the progress cannot be computed (e.g. ongoing livestream), this field should be unset. |

### `GoogleCloudDiscoveryengineV1betaNaturalLanguageQueryUnderstandingConfig` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Mode of Natural Language Query Understanding. If this field is unset, the behavior defaults to NaturalLanguageQueryUnderstandingConfig.Mode.DISABLED. Values: `MODE_UNSPECIFIED`, `DISABLED`, `ENABLED`. |

### `GoogleCloudDiscoveryengineV1betaObservabilityConfig` fields

| Field | Type | Description |
|---|---|---|
| `observabilityEnabled` | boolean | Optional. Enables observability. If `false`, all other flags are ignored. |
| `sensitiveLoggingEnabled` | boolean | Optional. Enables sensitive logging. Sensitive logging includes customer core content (e.g. prompts, responses). If `false`, will sanitize all sensitive fields. |

### `GoogleCloudDiscoveryengineV1betaObtainCrawlRateRequest` fields

| Field | Type | Description |
|---|---|---|
| `crawlRateScope` | string | Required. The scope of the crawl rate that the user wants to monitor. Currently, only domain and host name are supported. A domain name example: `example.com`. A host name example: `www.example.com`. Please do not include `/` in the domain or host name. |

### `GoogleCloudDiscoveryengineV1betaObtainCrawlRateResponse` fields

| Field | Type | Description |
|---|---|---|
| `dedicatedCrawlRateTimeSeries` | GoogleCloudDiscoveryengineV1betaDedicatedCrawlRateTimeSeries | The historical dedicated crawl rate timeseries data, used for monitoring. |
| `error` | GoogleRpcStatus | Errors from service when handling the request. |
| `organicCrawlRateTimeSeries` | GoogleCloudDiscoveryengineV1betaOrganicCrawlRateTimeSeries | The historical organic crawl rate timeseries data, used for monitoring. |
| `state` | string enum | Output only. The state of the response. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |

### `GoogleCloudDiscoveryengineV1betaOrganicCrawlRateTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `googleOrganicCrawlRate` | GoogleCloudDiscoveryengineV1betaCrawlRateTimeSeries | Google's organic crawl rate time series, which is the sum of all googlebots' crawl rate. Please refer to https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers for more details about googlebots. |
| `vertexAiOrganicCrawlRate` | GoogleCloudDiscoveryengineV1betaCrawlRateTimeSeries | Vertex AI's organic crawl rate time series, which is the crawl rate of Google-CloudVertexBot when dedicate crawl is not set. Please refer to https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers#google-cloudvertexbot for more details about Google-CloudVertexBot. |

### `GoogleCloudDiscoveryengineV1betaPageInfo` fields

| Field | Type | Description |
|---|---|---|
| `pageCategory` | string | The most specific category associated with a category page. To represent full path of category, use '>' sign to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). Category pages include special pages such as sales or promotions. For instance, a special sale page may have the category hierarchy: `"pageCategory" : "Sales > 2017 Black Friday Deals"`. Required for `view-category-page` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `pageviewId` | string | A unique ID of a web page view. This should be kept the same for all user events triggered from the same pageview. For example, an item detail page view could trigger multiple events as the user is browsing the page. The `pageview_id` property should be kept the same for all these events so that they can be grouped together properly. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. |
| `referrerUri` | string | The referrer URL of the current page. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. However, some browser privacy restrictions may cause this field to be empty. |
| `uri` | string | Complete URL (window.location.href) of the user's current page. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. Maximum length 5,000 characters. |

### `GoogleCloudDiscoveryengineV1betaPanelInfo` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The display name of the panel. |
| `documents` | `array<GoogleCloudDiscoveryengineV1betaDocumentInfo>` | Optional. The document IDs associated with this panel. |
| `panelId` | string | Required. The panel ID. |
| `panelPosition` | integer (int32) | The ordered position of the panel, if shown to the user with other panels. If set, then total_panels must also be set. |
| `totalPanels` | integer (int32) | The total number of panels, including this one, shown to the user. Must be set if panel_position is set. |

### `GoogleCloudDiscoveryengineV1betaPrincipal` fields

| Field | Type | Description |
|---|---|---|
| `externalEntityId` | string | For 3P application identities which are not present in the customer identity provider. |
| `groupId` | string | Group identifier. For Google Workspace user account, group_id should be the google workspace group email. For non-google identity provider user account, group_id is the mapped group identifier configured during the workforcepool config. |
| `userId` | string | User identifier. For Google Workspace user account, user_id should be the google workspace user email. For non-google identity provider user account, user_id is the mapped user identifier configured during the workforcepool config. |

### `GoogleCloudDiscoveryengineV1betaProject` fields

| Field | Type | Description |
|---|---|---|
| `configurableBillingStatus` | GoogleCloudDiscoveryengineV1betaProjectConfigurableBillingStatus | Output only. The current status of the project's configurable billing. |
| `createTime` | string (google-datetime) | Output only. The timestamp when this project is created. |
| `customerProvidedConfig` | GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfig | Optional. Customer provided configurations. |
| `experienceState` | string enum | Output only. The current experience state of the project. Values: `EXPERIENCE_STATE_UNSPECIFIED`, `SOBI_ONLY`, `LEGACY_ONLY`, `LEGACY_AND_SOBI`. |
| `name` | string | Output only. Full resource name of the project, for example `projects/{project}`. Note that when making requests, project number and project id are both acceptable, but the server will always respond in project number. |
| `provisionCompletionTime` | string (google-datetime) | Output only. The timestamp when this project is successfully provisioned. Empty value means this project is still provisioning and is not ready for use. |
| `serviceTermsMap` | `map<string, GoogleCloudDiscoveryengineV1betaProjectServiceTerms>` | Output only. A map of terms of services. The key is the `id` of ServiceTerms. |

### `GoogleCloudDiscoveryengineV1betaProjectConfigurableBillingStatus` fields

| Field | Type | Description |
|---|---|---|
| `agentSearchTokenSubscriptionStatuses` | `array<GoogleCloudDiscoveryengineV1betaProjectConfigurableBillingStatusAgentSearchTokenSubscriptionStatus>` | Output only. Per-model Agent Search TPM subscription status. |
| `effectiveIndexingCoreThreshold` | string (int64) | Optional. The currently effective Indexing Core threshold. This is the threshold against which Indexing Core usage is compared for overage calculations. |
| `effectiveSearchQpmThreshold` | string (int64) | Optional. The currently effective Search QPM threshold in queries per minute. This is the threshold against which QPM usage is compared for overage calculations. |
| `indexingCoreThresholdNextUpdateTime` | string (google-datetime) | Output only. The earliest next update time for the indexing core subscription threshold. This is based on the next_update_time returned by the underlying Cloud Billing Subscription V3 API. This field is populated only if an update indexing core subscription threshold request is succeeded. |
| `searchQpmThresholdNextUpdateTime` | string (google-datetime) | Output only. The earliest next update time for the search QPM subscription threshold. This is based on the next_update_time returned by the underlying Cloud Billing Subscription V3 API. This field is populated only if an update QPM subscription threshold request is succeeded. |
| `startTime` | string (google-datetime) | Optional. The start time of the currently active billing subscription. |
| `terminateTime` | string (google-datetime) | Output only. The latest terminate effective time of search qpm and indexing core subscriptions. |
| `updateType` | string enum | Output only. The type of update performed in this operation. This field is populated in the response of UpdateProject. Values: `UPDATE_TYPE_UNSPECIFIED`, `CREATE`, `DELETE`, `SCALE_UP`, `SCALE_DOWN`. |

### `GoogleCloudDiscoveryengineV1betaProjectConfigurableBillingStatusAgentSearchTokenSubscriptionStatus` fields

| Field | Type | Description |
|---|---|---|
| `effectiveTpmThreshold` | string (int64) | Output only. The currently effective TPM threshold. Reflects scale-up immediately and scale-down at the next billing cycle, matching `effective_search_qpm_threshold` semantics. |
| `modelVersion` | string | Output only. The Gemini model version this status corresponds to. Matches CoreSubscription.AgentSearchTokenSubscription.model_version (a stable Gemini model version from the Gemini Enterprise Agent Platform model-versions registry; see https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions#gemini-models). |
| `startTime` | string (google-datetime) | Output only. When this (project, model_version) Agent Search TPM subscription was first activated. Set once on first activation of this model version and never moved by subsequent threshold updates; on termination + re-activation a new value is recorded. Does NOT move the whole-relationship `start_time` on the enclosing ConfigurableBillingStatus, which continues to represent the first activation of the overall customer-configurable-pricing relationship. |
| `terminateTime` | string (google-datetime) | Output only. If set, the scheduled effective time at which this (project, model_version) Agent Search TPM subscription will terminate. Populated when the customer removes this entry from `core_subscription.agent_search_token_subscriptions[*]`. Does NOT move the whole-relationship `terminate_time` on the enclosing ConfigurableBillingStatus, which is populated only when the entire customer-configurable-pricing relationship is being torn down. |
| `tpmThresholdNextUpdateTime` | string (google-datetime) | Output only. The earliest next update time for the TPM subscription threshold for this (project, model_version). Populated only after a successful update. |
| `updateType` | string enum | Output only. The type of the most recent update to this (project, model_version) subscription, as performed by the most recent UpdateProject call. `UPDATE_TYPE_UNSPECIFIED` indicates this model_version was not touched by the most recent UpdateProject (its `effective_tpm_threshold` reflects an earlier update). The whole-relationship `update_type` on the enclosing ConfigurableBillingStatus continues to summarize the direction of the most recent update across all surfaces in the project (QPM, IndexingCore, and Agent Search TPM together). Values: `UPDATE_TYPE_UNSPECIFIED`, `CREATE`, `DELETE`, `SCALE_UP`, `SCALE_DOWN`. |

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfig` fields

| Field | Type | Description |
|---|---|---|
| `notebooklmConfig` | GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfig | Optional. Configuration for NotebookLM settings. |
| `resourceAccessControlConfig` | GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigResourceAccessControlConfig | Optional. Resource-level access control config for Gemini Enterprise users. |

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataProtectionPolicy` | GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicy | Optional. Specifies the data protection policy for NotebookLM. |
| `modelArmorConfig` | GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfigModelArmorConfig | Model Armor configuration to be used for sanitizing user prompts and LLM responses. |
| `observabilityConfig` | GoogleCloudDiscoveryengineV1betaObservabilityConfig | Optional. Observability config for NotebookLM. |
| `optOutNotebookSharing` | boolean | Optional. Whether to disable the notebook sharing feature for the project. Default to false if not specified. |

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `sensitiveDataProtectionPolicy` | GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicySensitiveDataProtectionPolicy | Optional. The sensitive data protection policy. |

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicySensitiveDataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `policy` | string | Optional. The Sensitive Data Protection policy resource name. |

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigNotebooklmConfigModelArmorConfig` fields

| Field | Type | Description |
|---|---|---|
| `responseTemplate` | string | Optional. The resource name of the Model Armor Template for sanitizing LLM responses. Format: projects/{project}/locations/{location}/templates/{template_id} If not specified, no sanitization will be applied to the LLM response. |
| `userPromptTemplate` | string | Optional. The resource name of the Model Armor Template for sanitizing user prompts. Format: projects/{project}/locations/{location}/templates/{template_id} If not specified, no sanitization will be applied to the user prompt. |

### `GoogleCloudDiscoveryengineV1betaProjectCustomerProvidedConfigResourceAccessControlConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataStoreAccessControlEnabled` | boolean | Optional. If `true`, the data stores and data connectors shown to Gemini Enterprise users are filtered to those the user has the required resource-level `.get` IAM permission on. |

### `GoogleCloudDiscoveryengineV1betaProjectServiceTerms` fields

| Field | Type | Description |
|---|---|---|
| `acceptTime` | string (google-datetime) | The last time when the project agreed to the terms of service. |
| `declineTime` | string (google-datetime) | The last time when the project declined or revoked the agreement to terms of service. |
| `id` | string | The unique identifier of this terms of service. Available terms: \* `GA_DATA_USE_TERMS`: Terms for data use (https://cloud.google.com/retail/data-use-terms). When using this as `id`, the acceptable version to provide is `2022-11-23`. |
| `state` | string enum | Whether the project has accepted/rejected the service terms or it is still pending. Values: `STATE_UNSPECIFIED`, `TERMS_ACCEPTED`, `TERMS_PENDING`, `TERMS_DECLINED`. |
| `version` | string | The version string of the terms of service. For acceptable values, see the comments for id above. |

### `GoogleCloudDiscoveryengineV1betaProvisionProjectRequest` fields

| Field | Type | Description |
|---|---|---|
| `acceptDataUseTerms` | boolean | Required. Set to `true` to specify that caller has read and would like to give consent to the Terms for data use (https://cloud.google.com/retail/data-use-terms). |
| `dataUseTermsVersion` | string | Required. The version of the Terms for data use (https://cloud.google.com/retail/data-use-terms) that caller has read and would like to give consent to. Acceptable version is `2022-11-23`, and this may change over time. |
| `idpConfig` | GoogleCloudDiscoveryengineV1betaIdpConfig | Optional. The identity provider for this location. When provided, the location's AclConfig is set from it as part of provisioning. |
| `preProvisionMode` | boolean | Optional. Runs only the common project-level pre-provisioning steps (agent identity pools, project-scoped extension bindings, App Hub registry, and Sobi agent default identity) without reading or writing the Customer, Collection, or UserStore tables, CapabilityConfig, tenant project, default engine, or trial licenses when `true`. Assumes no customer exists yet unless `provision_intent` is `PROVISION_INTENT_AGENT_INFRA`, which also runs when a Customer row already exists and ensures the project's `AGENT_MANAGEMENT` `CapabilityConfig`, service agents, and Sobi default Model Armor template. Customer-level or non-SOBI fields (`accept_data_use_terms`, `data_use_terms_version`, `saas_params`, `idp_config`, and `PROVISION_INTENT_LEGACY`) are rejected with `INVALID_ARGUMENT`, and the returned completed `Operation` has an empty response. |
| `provisionIntent` | string enum | Optional. The caller states whether the provisioning is for the new or the classic Gemini Enterprise experience. Values: `PROVISION_INTENT_UNSPECIFIED`, `PROVISION_INTENT_SOBI`, `PROVISION_INTENT_LEGACY`, `PROVISION_INTENT_AGENT_INFRA`. |
| `saasParams` | GoogleCloudDiscoveryengineV1betaProvisionProjectRequestSaasParams | Optional. Parameters for Agentspace. |

### `GoogleCloudDiscoveryengineV1betaProvisionProjectRequestSaasParams` fields

| Field | Type | Description |
|---|---|---|
| `acceptBizQos` | boolean | Optional. Set to `true` to specify that caller has read and would like to give consent to the \[Terms for Agent Space quality of service\]. |
| `isBiz` | boolean | Optional. Indicates if the current request is for Biz edition (= true) or not (= false). |

### `GoogleCloudDiscoveryengineV1betaPurgeDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `ignoredCount` | string (int64) | Count of entries that were ignored as entries were not found. |
| `successCount` | string (int64) | Count of entries that were deleted successfully. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaPurgeDocumentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1betaPurgeErrorConfig | The desired location of errors incurred during the purge. |
| `filter` | string | Required. Filter matching documents to purge. Only currently supported value is `*` (all items). |
| `force` | boolean | Actually performs the purge. If `force` is set to false, return the expected purge count without deleting any documents. |
| `gcsSource` | GoogleCloudDiscoveryengineV1betaGcsSource | Cloud Storage location for the input content. Supported `data_schema`: \* `document_id`: One valid Document.id per line. |
| `inlineSource` | GoogleCloudDiscoveryengineV1betaPurgeDocumentsRequestInlineSource | Inline source for the input content for purge. |

### `GoogleCloudDiscoveryengineV1betaPurgeDocumentsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<string>` | Required. A list of full resource name of documents to purge. In the format `projects/*/locations/*/collections/*/dataStores/*/branches/*/documents/*`. Recommended max of 100 items. |

### `GoogleCloudDiscoveryengineV1betaPurgeDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The total count of documents purged as a result of the operation. |
| `purgeSample` | `array<string>` | A sample of document names that will be deleted. Only populated if `force` is set to false. A max of 100 names will be returned and the names are chosen at random. |

### `GoogleCloudDiscoveryengineV1betaPurgeErrorConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Cloud Storage prefix for purge errors. This must be an empty, existing Cloud Storage directory. Purge errors are written to sharded files in this directory, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudDiscoveryengineV1betaPurgeIdentityMappingsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Filter matching identity mappings to purge. The eligible field for filtering is: \* `update_time`: in ISO 8601 "zulu" format. \* `external_id` Examples: \* Deleting all identity mappings updated in a time range: `update_time > "2012-04-23T18:25:43.511Z" AND update_time < "2012-04-23T18:30:43.511Z"` \* Deleting all identity mappings for a given external_id: `external_id = "id1"` \* Deleting all identity mappings inside an identity mapping store: `*` The filtering fields are assumed to have an implicit AND. Should not be used with source. An error will be thrown, if both are provided. |
| `force` | boolean | Actually performs the purge. If `force` is set to false, return the expected purge count without deleting any identity mappings. This field is only supported for purge with filter. For input source this field is ignored and data will be purged regardless of the value of this field. |
| `inlineSource` | GoogleCloudDiscoveryengineV1betaPurgeIdentityMappingsRequestInlineSource | The inline source to purge identity mapping entries from. |

### `GoogleCloudDiscoveryengineV1betaPurgeIdentityMappingsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingEntries` | `array<GoogleCloudDiscoveryengineV1betaIdentityMappingEntry>` | A maximum of 10000 entries can be purged at one time |

### `GoogleCloudDiscoveryengineV1betaPurgeSuggestionDenyListEntriesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaPurgeSuggestionDenyListEntriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `purgeCount` | string (int64) | Number of suggestion deny list entries purged. |

### `GoogleCloudDiscoveryengineV1betaPurgeUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. The filter string to specify the events to be deleted with a length limit of 5,000 characters. The eligible fields for filtering are: \* `eventType`: Double quoted UserEvent.event_type string. \* `eventTime`: in ISO 8601 "zulu" format. \* `userPseudoId`: Double quoted string. Specifying this will delete all events associated with a visitor. \* `userId`: Double quoted string. Specifying this will delete all events associated with a user. Note: This API only supports purging a max range of 30 days. Examples: \* Deleting all events in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z"` \* Deleting specific eventType in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z" eventType = "search"` \* Deleting all events for a specific visitor in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z" userPseudoId = "visitor1024"` \* Deleting the past 30 days of events inside a DataStore: `*` The filtering fields are assumed to have an implicit AND. |
| `force` | boolean | The `force` field is currently not supported. Purge user event requests will permanently delete all purgeable events. Once the development is complete: If `force` is set to false, the method will return the expected purge count without deleting any user events. This field will default to false if not included in the request. (Today, `force: false` or an omitted `force` does not protect anything: the request permanently deletes every purgeable event that matches `filter`; the purge-count behavior described for `false` applies only once development is complete. See Notes.) |

### `GoogleCloudDiscoveryengineV1betaQualityMetrics` fields

| Field | Type | Description |
|---|---|---|
| `docNdcg` | GoogleCloudDiscoveryengineV1betaQualityMetricsTopkMetrics | Normalized discounted cumulative gain (NDCG) per document, at various top-k cutoff levels. NDCG measures the ranking quality, giving higher relevance to top results. Example (top-3): Suppose SampleQuery with three retrieved documents (D1, D2, D3) and binary relevance judgements (1 for relevant, 0 for not relevant): Retrieved: \[D3 (0), D1 (1), D2 (1)\] Ideal: \[D1 (1), D2 (1), D3 (0)\] Calculate NDCG@3 for each SampleQuery: \* DCG@3: 0/log2(1+1) + 1/log2(2+1) + 1/log2(3+1) = 1.13 \* Ideal DCG@3: 1/log2(1+1) + 1/log2(2+1) + 0/log2(3+1) = 1.63 \* NDCG@3: 1.13/1.63 = 0.693 |
| `docPrecision` | GoogleCloudDiscoveryengineV1betaQualityMetricsTopkMetrics | Precision per document, at various top-k cutoff levels. Precision is the fraction of retrieved documents that are relevant. Example (top-5): \* For a single SampleQuery, If 4 out of 5 retrieved documents in the top-5 are relevant, precision@5 = 4/5 = 0.8 |
| `docRecall` | GoogleCloudDiscoveryengineV1betaQualityMetricsTopkMetrics | Recall per document, at various top-k cutoff levels. Recall is the fraction of relevant documents retrieved out of all relevant documents. Example (top-5): \* For a single SampleQuery, If 3 out of 5 relevant documents are retrieved in the top-5, recall@5 = 3/5 = 0.6 |
| `pageNdcg` | GoogleCloudDiscoveryengineV1betaQualityMetricsTopkMetrics | Normalized discounted cumulative gain (NDCG) per page, at various top-k cutoff levels. NDCG measures the ranking quality, giving higher relevance to top results. Example (top-3): Suppose SampleQuery with three retrieved pages (P1, P2, P3) and binary relevance judgements (1 for relevant, 0 for not relevant): Retrieved: \[P3 (0), P1 (1), P2 (1)\] Ideal: \[P1 (1), P2 (1), P3 (0)\] Calculate NDCG@3 for SampleQuery: \* DCG@3: 0/log2(1+1) + 1/log2(2+1) + 1/log2(3+1) = 1.13 \* Ideal DCG@3: 1/log2(1+1) + 1/log2(2+1) + 0/log2(3+1) = 1.63 \* NDCG@3: 1.13/1.63 = 0.693 |
| `pageRecall` | GoogleCloudDiscoveryengineV1betaQualityMetricsTopkMetrics | Recall per page, at various top-k cutoff levels. Recall is the fraction of relevant pages retrieved out of all relevant pages. Example (top-5): \* For a single SampleQuery, if 3 out of 5 relevant pages are retrieved in the top-5, recall@5 = 3/5 = 0.6 |

### `GoogleCloudDiscoveryengineV1betaQualityMetricsTopkMetrics` fields

| Field | Type | Description |
|---|---|---|
| `top1` | number (double) | The top-1 value. |
| `top10` | number (double) | The top-10 value. |
| `top3` | number (double) | The top-3 value. |
| `top5` | number (double) | The top-5 value. |

### `GoogleCloudDiscoveryengineV1betaQuery` fields

| Field | Type | Description |
|---|---|---|
| `queryId` | string | Output only. Unique Id for the query. |
| `text` | string | Plain text. |

### `GoogleCloudDiscoveryengineV1betaRankRequest` fields

| Field | Type | Description |
|---|---|---|
| `ignoreRecordDetailsInResponse` | boolean | If true, the response will contain only record ID and score. By default, it is false, the response will contain record details. |
| `model` | string | The identifier of the model to use. It is one of: \* `semantic-ranker-512@latest`: Semantic ranking model with maximum input token size 512. It is set to `semantic-ranker-512@latest` by default if unspecified (the ranking guide gives `semantic-ranker-default@latest` as the default; set `model` explicitly when you need a specific model; see Notes). |
| `query` | string | The query to use. |
| `records` | `array<GoogleCloudDiscoveryengineV1betaRankingRecord>` | Required. A list of records to rank. |
| `topN` | integer (int32) | The number of results to return. If this is unset or no bigger than zero, returns all results. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |

### `GoogleCloudDiscoveryengineV1betaRankResponse` fields

| Field | Type | Description |
|---|---|---|
| `records` | `array<GoogleCloudDiscoveryengineV1betaRankingRecord>` | A list of records sorted by descending score. |

### `GoogleCloudDiscoveryengineV1betaRankingRecord` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The content of the record. Empty by default. At least one of title or content should be set otherwise an INVALID_ARGUMENT error is thrown. |
| `id` | string | The unique ID to represent the record. |
| `score` | number (float) | The score of this record based on the given query and selected model. The score will be rounded to 4 decimal places. If the score is close to 0, it will be rounded to 0.00001 to avoid returning unset. |
| `title` | string | The title of the record. Empty by default. At least one of title or content should be set otherwise an INVALID_ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1betaRecommendRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Filter for restricting recommendation results with a length limit of 5,000 characters. Currently, only filter expressions on the `filter_tags` attribute is supported. Examples: \* `(filter_tags: ANY("Red", "Blue") OR filter_tags: ANY("Hot", "Cold"))` \* `(filter_tags: ANY("Red", "Blue")) AND NOT (filter_tags: ANY("Green"))` If `attributeFilteringSyntax` is set to true under the `params` field, then attribute-based expressions are expected instead of the above described tag-based syntax. Examples: \* (language: ANY("en", "es")) AND NOT (categories: ANY("Movie")) \* (available: true) AND (language: ANY("en", "es")) OR (categories: ANY("Movie")) If your filter blocks all results, the API returns generic (unfiltered) popular Documents (the `params` description of the same request says `strictFiltering` is true by default, which returns empty results instead; set `params.strictFiltering` explicitly to get the behavior you need; see Notes). If you only want results strictly matching the filters, set `strictFiltering` to `true` in RecommendRequest.params to receive empty results instead. Note that the API never returns Documents with `storageStatus` as `EXPIRED` or `DELETED` regardless of filter choices. |
| `pageSize` | integer (int32) | Maximum number of results to return. Set this property to the number of recommendation results needed. If zero, the service chooses a reasonable default. The maximum allowed value is 100. Values above 100 are set to 100. |
| `params` | `map<string, any>` | Additional domain specific parameters for the recommendations. Allowed values: \* `returnDocument`: Boolean. If set to `true`, the associated Document object is returned in RecommendResponse.RecommendationResult.document. \* `returnScore`: Boolean. If set to true, the recommendation score corresponding to each returned Document is set in RecommendResponse.RecommendationResult.metadata. The given score indicates the probability of a Document conversion given the user's context and history. \* `strictFiltering`: Boolean. True by default (the `filter` description of the same request implies the opposite when `params` is omitted, so the default is unconfirmed; set it explicitly, `true` for only matching results; see Notes). If set to `false`, the service returns generic (unfiltered) popular Documents instead of empty if your filter blocks all recommendation results. \* `diversityLevel`: String. Default empty. If set to be non-empty, then it needs to be one of: \* `no-diversity` \* `low-diversity` \* `medium-diversity` \* `high-diversity` \* `auto-diversity` This gives request-level control and adjusts recommendation results based on Document category. \* `attributeFilteringSyntax`: Boolean. False by default. If set to true, the `filter` field is interpreted according to the new, attribute-based syntax. |
| `userEvent` | GoogleCloudDiscoveryengineV1betaUserEvent | Required. Context about the user, what they are looking at and what action they took to trigger the Recommend request. Note that this user event detail won't be ingested to userEvent logs. Thus, a separate userEvent write request is required for event logging. Don't set UserEvent.user_pseudo_id or UserEvent.user_info.user_id to the same fixed ID for different users. If you are trying to receive non-personalized recommendations (not recommended; this can negatively impact model performance), instead set UserEvent.user_pseudo_id to a random unique ID and leave UserEvent.user_info.user_id unset. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Requirements for labels (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `validateOnly` | boolean | Use validate only mode for this recommendation query. If set to `true`, a fake model is used that returns arbitrary Document IDs. Note that the validate only mode should only be used for testing the API, or if the model is not ready. |

### `GoogleCloudDiscoveryengineV1betaRecommendResponse` fields

| Field | Type | Description |
|---|---|---|
| `attributionToken` | string | A unique attribution token. This should be included in the UserEvent logs resulting from this recommendation, which enables accurate attribution of recommendation model performance. |
| `missingIds` | `array<string>` | IDs of documents in the request that were missing from the default Branch associated with the requested ServingConfig. |
| `results` | `array<GoogleCloudDiscoveryengineV1betaRecommendResponseRecommendationResult>` | A list of recommended Documents. The order represents the ranking (from the most relevant Document to the least). |
| `validateOnly` | boolean | True if RecommendRequest.validate_only was set. |

### `GoogleCloudDiscoveryengineV1betaRecommendResponseRecommendationResult` fields

| Field | Type | Description |
|---|---|---|
| `document` | GoogleCloudDiscoveryengineV1betaDocument | Set if `returnDocument` is set to true in RecommendRequest.params. |
| `id` | string | Resource ID of the recommended Document. |
| `metadata` | `map<string, any>` | Additional Document metadata or annotations. Possible values: \* `score`: Recommendation score in double value. Is set if `returnScore` is set to true in RecommendRequest.params. |

### `GoogleCloudDiscoveryengineV1betaRecrawlUrisRequest` fields

| Field | Type | Description |
|---|---|---|
| `siteCredential` | string | Optional. Credential id to use for crawling. |
| `uris` | `array<string>` | Required. List of URIs to crawl. At most 10K URIs are supported, otherwise an INVALID_ARGUMENT error is thrown. Each URI should match at least one TargetSite in `site_search_engine`. |

### `GoogleCloudDiscoveryengineV1betaRemoveDedicatedCrawlRateMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaRemoveDedicatedCrawlRateRequest` fields

| Field | Type | Description |
|---|---|---|
| `crawlRateScope` | string | Required. The scope of the crawl rate change. Currently, only domain and host name are supported. A domain name example: `example.com`. A host name example: `www.example.com`. Please do not include `/` in the domain or host name. |

### `GoogleCloudDiscoveryengineV1betaRemoveDedicatedCrawlRateResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | Errors from service when handling the request. |
| `state` | string enum | Output only. The state of the response. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |

### `GoogleCloudDiscoveryengineV1betaRemoveSuggestionRequest` fields

| Field | Type | Description |
|---|---|---|
| `removeAllSearchHistorySuggestions` | boolean | Remove all search history suggestions for the user. |
| `removeTime` | string (google-datetime) | Required. Time at which the suggestion was removed. If not set, the current time will be used. |
| `searchHistorySuggestion` | string | The search history suggestion to be removed. |
| `userInfo` | GoogleCloudDiscoveryengineV1betaUserInfo | Optional. Information about the end user. This should be the same identifier information as UserEvent.user_info and SearchRequest.user_info. |
| `userPseudoId` | string | Required. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. This should be the same identifier as UserEvent.user_pseudo_id and SearchRequest.user_pseudo_id. The field must be a UTF-8 encoded string with a length limit of 128. |

### `GoogleCloudDiscoveryengineV1betaReply` fields

| Field | Type | Description |
|---|---|---|
| `references` | `array<GoogleCloudDiscoveryengineV1betaReplyReference>` | References in the reply. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `reply` | string | DEPRECATED: use `summary` instead. Text reply. |
| `summary` | GoogleCloudDiscoveryengineV1betaSearchResponseSummary | Summary based on search results. |

### `GoogleCloudDiscoveryengineV1betaReplyReference` fields

| Field | Type | Description |
|---|---|---|
| `anchorText` | string | Anchor text. |
| `end` | integer (int32) | Anchor text end index. |
| `start` | integer (int32) | Anchor text start index. |
| `uri` | string | URI link reference. |

### `GoogleCloudDiscoveryengineV1betaRetractLicenseConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `fullRetract` | boolean | Optional. If set to true, retract the entire license config. Otherwise, retract the specified license count. |
| `licenseConfig` | string | Required. Full resource name of LicenseConfig. Format: `projects/{project}/locations/{location}/licenseConfigs/{license_config_id}`. |
| `licenseCount` | string (int64) | Optional. The number of licenses to retract. Only used when full_retract is false. |

### `GoogleCloudDiscoveryengineV1betaRetractLicenseConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfig` | GoogleCloudDiscoveryengineV1betaLicenseConfig | The updated LicenseConfig. |

### `GoogleCloudDiscoveryengineV1betaSafetyRating` fields

| Field | Type | Description |
|---|---|---|
| `blocked` | boolean | Output only. Indicates whether the content was filtered out because of this rating. |
| `category` | string enum | Output only. Harm category. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY`. |
| `probability` | string enum | Output only. Harm probability levels in the content. Values: `HARM_PROBABILITY_UNSPECIFIED`, `NEGLIGIBLE`, `LOW`, `MEDIUM`, `HIGH`. |
| `probabilityScore` | number (float) | Output only. Harm probability score. |
| `severity` | string enum | Output only. Harm severity levels in the content. Values: `HARM_SEVERITY_UNSPECIFIED`, `HARM_SEVERITY_NEGLIGIBLE`, `HARM_SEVERITY_LOW`, `HARM_SEVERITY_MEDIUM`, `HARM_SEVERITY_HIGH`. |
| `severityScore` | number (float) | Output only. Harm severity score. |

### `GoogleCloudDiscoveryengineV1betaSampleQuery` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp the SampleQuery was created at. |
| `name` | string | Identifier. The full resource name of the sample query, in the format of `projects/{project}/locations/{location}/sampleQuerySets/{sample_query_set}/sampleQueries/{sample_query}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `queryEntry` | GoogleCloudDiscoveryengineV1betaSampleQueryQueryEntry | The query entry. |

### `GoogleCloudDiscoveryengineV1betaSampleQueryQueryEntry` fields

| Field | Type | Description |
|---|---|---|
| `query` | string | Required. The query. |
| `targets` | `array<GoogleCloudDiscoveryengineV1betaSampleQueryQueryEntryTarget>` | List of targets for the query. |

### `GoogleCloudDiscoveryengineV1betaSampleQueryQueryEntryTarget` fields

| Field | Type | Description |
|---|---|---|
| `pageNumbers` | `array<integer (int32)>` | Expected page numbers of the target. Each page number must be non negative. |
| `score` | number (double) | Relevance score of the target. |
| `uri` | string | Expected uri of the target. This field must be a UTF-8 encoded string with a length limit of 2048 characters. Example of valid uris: `https://example.com/abc`, `gcs://example/example.pdf`. |

### `GoogleCloudDiscoveryengineV1betaSampleQuerySet` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp the SampleQuerySet was created at. |
| `description` | string | The description of the SampleQuerySet. |
| `displayName` | string | Required. The sample query set display name. This field must be a UTF-8 encoded string with a length limit of 128 characters. |
| `name` | string | Identifier. The full resource name of the SampleQuerySet, in the format of `projects/{project}/locations/{location}/sampleQuerySets/{sample_query_set}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1betaSchema` fields

| Field | Type | Description |
|---|---|---|
| `jsonSchema` | string | The JSON representation of the schema. |
| `name` | string | Immutable. The full resource name of the schema, in the format of `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/schemas/{schema}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `structSchema` | `map<string, any>` | The structured representation of the schema. |

### `GoogleCloudDiscoveryengineV1betaSearchInfo` fields

| Field | Type | Description |
|---|---|---|
| `offset` | integer (int32) | An integer that specifies the current offset for pagination (the 0-indexed starting location, amongst the products deemed by the API as relevant). See SearchRequest.offset for definition. If this field is negative, an `INVALID_ARGUMENT` is returned. This can only be set for `search` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `orderBy` | string | The order in which products are returned, if applicable. See SearchRequest.order_by for definition and syntax. The value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. This can only be set for `search` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `searchQuery` | string | Optional. The user's search query. See SearchRequest.query for definition. The value must be a UTF-8 encoded string with a length limit of 5,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. At least one of search_query or PageInfo.page_category is required for `search` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `GoogleCloudDiscoveryengineV1betaSearchLinkPromotion` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. The Promotion description. Maximum length: 200 characters. |
| `document` | string | Optional. The Document the user wants to promote. For site search, leave unset and only populate uri. Can be set along with uri. |
| `enabled` | boolean | Optional. The enabled promotion will be returned for any serving configs associated with the parent of the control this promotion is attached to. This flag is used for basic site search only. |
| `imageUri` | string | Optional. The promotion thumbnail image url. |
| `title` | string | Required. The title of the promotion. Maximum length: 160 characters. |
| `uri` | string | Optional. The URL for the page the user wants to promote. Must be set for site search. For other verticals, this is optional. |

### `GoogleCloudDiscoveryengineV1betaSearchRequest` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpec | Boost specification to boost certain documents. For more information on boosting, see Boosting (https://cloud.google.com/generative-ai-app-builder/docs/boost-search-results) |
| `branch` | string | The branch resource name, such as `projects/*/locations/global/collections/default_collection/dataStores/default_data_store/branches/0`. Use `default_branch` as the branch ID or leave this field empty, to search documents under the default branch. |
| `canonicalFilter` | string | The default filter that is applied when a user performs a search without checking any filters on the search page. The filter applied to every search request when quality improvement such as query expansion is needed. In the case a query does not have a sufficient amount of results this filter will be used to determine whether or not to enable the query expansion flow. The original filter will still be used for the query expanded search. This field is strongly recommended to achieve high search quality. For more information about filter syntax, see SearchRequest.filter. |
| `contentSearchSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpec | A specification for configuring the behavior of content search. |
| `crowdingSpecs` | `array<GoogleCloudDiscoveryengineV1betaSearchRequestCrowdingSpec>` | Optional. Crowding specifications for improving result diversity. If multiple CrowdingSpecs are specified, crowding will be evaluated on each unique combination of the `field` values, and max_count will be the maximum value of `max_count` across all CrowdingSpecs. For example, if the first CrowdingSpec has `field` = "color" and `max_count` = 3, and the second CrowdingSpec has `field` = "size" and `max_count` = 2, then after 3 documents that share the same color AND size have been returned, subsequent ones should be removed or demoted. |
| `customRankingParams` | GoogleCloudDiscoveryengineV1betaSearchRequestCustomRankingParams | Optional. Optional configuration for the Custom Ranking feature. |
| `dataStoreSpecs` | `array<GoogleCloudDiscoveryengineV1betaSearchRequestDataStoreSpec>` | Specifications that define the specific DataStores to be searched, along with configurations for those data stores. This is only considered for Engines with multiple data stores. For engines with a single data store, the specs directly under SearchRequest should be used. On an engine with multiple data stores, this field is optional. If it's empty, all of the engine's data stores are searched (blended search). On such an engine, unless it specifies exactly one data store, some request fields, such as `order_by` and `query_expansion_spec`, aren't supported and return an `INVALID_ARGUMENT` error (scope made explicit; the Discovery text begins with Unless; see Notes). |
| `displaySpec` | GoogleCloudDiscoveryengineV1betaSearchRequestDisplaySpec | Optional. Config for display feature, like match highlighting on search results. |
| `embeddingSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestEmbeddingSpec | Uses the provided embedding to do additional semantic document retrieval. The retrieval is based on the dot product of SearchRequest.EmbeddingSpec.EmbeddingVector.vector and the document embedding that is provided in SearchRequest.EmbeddingSpec.EmbeddingVector.field_path. If SearchRequest.EmbeddingSpec.EmbeddingVector.field_path is not provided, it will use ServingConfig.EmbeddingConfig.field_path. |
| `entity` | string | Optional. The entity for customers that may run multiple different entities, domains, sites or regions, for example, "Google US", "Google Ads", "Waymo", "google.com", "youtube.com", etc. If this is set, it should be exactly matched with UserEvent.entity to get search results boosted by entity. |
| `facetSpecs` | `array<GoogleCloudDiscoveryengineV1betaSearchRequestFacetSpec>` | Facet specifications for faceted search. If empty, no facets are returned. A maximum of 100 values are allowed. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customer might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `imageQuery` | GoogleCloudDiscoveryengineV1betaSearchRequestImageQuery | Raw image query. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see Standard fields (https://cloud.google.com/apis/design/standard_fields). This field helps to better interpret the query. If a value isn't specified, the query language code is automatically detected, which may not be accurate. |
| `naturalLanguageQueryUnderstandingSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestNaturalLanguageQueryUnderstandingSpec | Optional. Config for natural language query understanding capabilities, such as extracting structured field filters from the query. Refer to this documentation (https://cloud.google.com/generative-ai-app-builder/docs/natural-language-queries) for more information. If `naturalLanguageQueryUnderstandingSpec` is not specified, no additional natural language query understanding will be done. |
| `numResultsPerDataStore` | integer (int32) | Optional. The maximum number of results to retrieve from each data store. If not specified, it will use the SearchRequest.DataStoreSpec.num_results if provided, otherwise there is no limit. |
| `offset` | integer (int32) | A 0-indexed integer that specifies the current offset (that is, starting result location, amongst the Documents deemed by the API as relevant) in search results. This field is only considered if page_token is unset. If this field is negative, an `INVALID_ARGUMENT` is returned. A large offset may be capped to a reasonable threshold. |
| `oneBoxPageSize` | integer (int32) | The maximum number of results to return for OneBox. This applies to each OneBox type individually. Default number is 10. |
| `orderBy` | string | The order in which documents are returned. Documents can be ordered by a field in an Document object. Leave it unset if ordered by relevance. `order_by` expression is case-sensitive. For more information on ordering the website search results, see Order web search results (https://cloud.google.com/generative-ai-app-builder/docs/order-web-search-results). For more information on ordering the healthcare search results, see Order healthcare search results (https://cloud.google.com/generative-ai-app-builder/docs/order-hc-results). If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. |
| `pageCategories` | `array<string>` | Optional. The categories associated with a category page. Must be set for category navigation queries to achieve good search quality. The format should be the same as PageInfo.page_category. This field is the equivalent of the query for browse (navigation) queries. It's used by the browse model when the query is empty. If the field is empty, it will not be used by the browse model. If the field contains more than one element, only the first element will be used. To represent full path of a category, use '>' character to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). For example, `Graphics Cards > RTX>4090 > Founders Edition` where "RTX > 4090" represents one level, can be rewritten as `Graphics Cards > RTX_4090 > Founders Edition` |
| `pageSize` | integer (int32) | Maximum number of Documents to return. The maximum allowed value depends on the data type. Values above the maximum value are coerced to the maximum value. \* Websites with basic indexing: Default `10`, Maximum `25`. \* Websites with advanced indexing: Default `25`, Maximum `50`. \* Other: Default `50`, Maximum `100`. If this field is negative, an `INVALID_ARGUMENT` is returned. |
| `pageToken` | string | A page token received from a previous SearchService.Search call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to SearchService.Search must match the call that provided the page token. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `params` | `map<string, any>` | Additional search parameters. For public website search only, supported values are: \* `user_country_code`: string. Default empty. If set to non-empty, results are restricted or boosted based on the location provided. For example, `user_country_code: "au"` For available codes see Country Codes (https://developers.google.com/custom-search/docs/json_api_reference#countryCodes) \* `search_type`: double. Default empty. Enables non-webpage searching depending on the value. The only valid non-default value is 1, which enables image searching. For example, `search_type: 1` |
| `personalizationSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestPersonalizationSpec | The specification for personalization. Notice that if both ServingConfig.personalization_spec and SearchRequest.personalization_spec are set, SearchRequest.personalization_spec overrides ServingConfig.personalization_spec. |
| `query` | string | Raw search query. |
| `queryExpansionSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestQueryExpansionSpec | The query expansion specification that specifies the conditions under which query expansion occurs. |
| `queryKnowledgeEnhancement` | string enum | Optional. Selects the category of KG knowledge used to enhance the query before retrieval. Defaults to UNSPECIFIED, which disables enhancement. Values: `QUERY_KNOWLEDGE_ENHANCEMENT_UNSPECIFIED`, `QUERY_KNOWLEDGE_ENHANCEMENT_MEDIA`. |
| `rankingExpression` | string | Optional. The ranking expression controls the customized ranking on retrieval documents. This overrides ServingConfig.ranking_expression. The syntax and supported features depend on the `ranking_expression_backend` value. If `ranking_expression_backend` is not provided, it defaults to `RANK_BY_EMBEDDING`. If ranking_expression_backend is not provided or set to `RANK_BY_EMBEDDING`, it should be a single function or multiple functions that are joined by "+". \* ranking_expression = function, { " + ", function }; Supported functions: `double * relevance_score` and `double * dotProduct(embedding_field_path)` (list restored from the source proto; each item is one product term; see Notes) Function variables: \* `relevance_score`: pre-defined keywords, used for measure relevance between query and document (the custom ranking guide writes it as `relevanceScore` for `RANK_BY_EMBEDDING`; which spelling the API accepts is not stated, see Notes). \* `embedding_field_path`: the document embedding field used with query embedding vector. \* `dotProduct`: embedding function between `embedding_field_path` and query embedding vector. Example ranking expression: If document has an embedding field doc_embedding, the ranking expression could be `0.5 * relevance_score + 0.3 * dotProduct(doc_embedding)`. If ranking_expression_backend is set to `RANK_BY_FORMULA`, the following expression types (and combinations of those chained using + or \* operators) are supported: \* `double` \* `signal` \* `log(signal)` \* `exp(signal)` \* `rr(signal, double > 0)` -- reciprocal rank transformation with second argument being a denominator constant. \* `is_nan(signal)` -- tests whether signal is NaN; the value it returns for a NaN signal is unconfirmed, because the Discovery text and the custom ranking guide give opposite values (rewritten; see Notes). \* `fill_nan(signal1, signal2 \| double)` -- if signal1 is NaN, returns signal2 \| double, else returns signal1. Here are a few examples of ranking formulas that use the supported ranking expression types: - `0.2 * semantic_similarity_score + 0.8 * log(keyword_similarity_score)` -- mostly rank by the logarithm of `keyword_similarity_score` with slight `semantic_similarity_score` (spelling corrected; see Notes) adjustment. - `0.2 * exp(fill_nan(semantic_similarity_score, 0)) + 0.3 * is_nan(keyword_similarity_score)` -- rank by the exponent of `semantic_similarity_score` filling the value with 0 if it's NaN, also add the term `0.3 * is_nan(keyword_similarity_score)`, which tests `keyword_similarity_score` (corrected; the Discovery text names `semantic_similarity_score`; whether the term adds 0.3 for a NaN or a non-NaN value depends on the `is_nan` return value, see Notes). - `0.2 * rr(semantic_similarity_score, 16) + 0.8 * rr(keyword_similarity_score, 16)` -- mostly rank by the reciprocal rank of `keyword_similarity_score` with slight adjustment of reciprocal rank of `semantic_similarity_score` (spelling corrected; see Notes). The following signals are supported: \* `semantic_similarity_score`: semantic similarity adjustment that is calculated using the embeddings generated by a proprietary Google model. This score determines how semantically similar a search query is to a document. \* `keyword_similarity_score`: keyword match adjustment uses the Best Match 25 (BM25) ranking function. This score is calculated using a probabilistic model to estimate the probability that a document is relevant to a given query. \* `relevance_score`: semantic relevance adjustment that uses a proprietary Google model to determine the meaning and intent behind a user's query in context with the content in the documents. \* `pctr_rank`: predicted conversion rate adjustment as a rank use predicted Click-through rate (pCTR) to gauge the relevance and attractiveness of a search result from a user's perspective. A higher pCTR suggests that the result is more likely to satisfy the user's query and intent, making it a valuable signal for ranking. \* `freshness_rank`: freshness adjustment as a rank \* `document_age`: The time in hours elapsed since the document was last updated, a floating-point number (e.g., 0.25 means 15 minutes). \* `topicality_rank`: topicality adjustment as a rank. Uses proprietary Google model to determine the keyword-based overlap between the query and the document. \* `base_rank`: the default rank of the result \* `media_actor_match`: whether the media actor matches the query \* `media_director_match`: whether the media director matches the query \* `media_genre_match`: whether the media genre matches the query \* `media_language_match`: whether the media language matches the query \* `media_title_match`: whether the media title matches the query \* `media_prefix_similarity_rank`: prefix similarity rank for media results \* `media_semantic_similarity_rank`: semantic similarity rank for media results |
| `rankingExpressionBackend` | string enum | Optional. The backend to use for the ranking expression evaluation. Values: `RANKING_EXPRESSION_BACKEND_UNSPECIFIED`, `BYOE` (deprecated; use `RANK_BY_EMBEDDING`, see Notes), `CLEARBOX` (deprecated; use `RANK_BY_FORMULA`, see Notes), `RANK_BY_EMBEDDING`, `RANK_BY_FORMULA`. |
| `regionCode` | string | The Unicode country/region code (CLDR) of a location, such as "US" and "419". For more information, see Standard fields (https://cloud.google.com/apis/design/standard_fields). If set, then results will be boosted based on the region_code provided. |
| `relevanceFilterSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestRelevanceFilterSpec | Optional. The granular relevance filtering specification. If not specified, the global `relevance_threshold` will be used for all sub-searches. If specified, this overrides the global `relevance_threshold` to use thresholds on a per sub-search basis. This feature is currently supported only for custom and site search. |
| `relevanceScoreSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestRelevanceScoreSpec | Optional. The specification for returning the relevance score. |
| `relevanceThreshold` | string enum | The global relevance threshold of the search results. Defaults to Google defined threshold, leveraging a balance of precision and recall to deliver both highly accurate results and comprehensive coverage of relevant information. If more granular relevance filtering is required, use the `relevance_filter_spec` instead. This feature is not supported for healthcare search. Values: `RELEVANCE_THRESHOLD_UNSPECIFIED`, `LOWEST`, `LOW`, `MEDIUM`, `HIGH`. |
| `safeSearch` | boolean | Whether to turn on safe search. This is only supported for website search. |
| `searchAddonSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestSearchAddonSpec | Optional. SearchAddonSpec is used to disable add-ons for search as per new repricing model. This field is only supported for search requests. |
| `searchAsYouTypeSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestSearchAsYouTypeSpec | Search as you type configuration. Only supported for the IndustryVertical.MEDIA vertical. |
| `servingConfig` | string | Required. The resource name of the Search serving config, such as `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_serving_config`, or `projects/*/locations/global/collections/default_collection/dataStores/default_data_store/servingConfigs/default_serving_config`. This field is used to identify the serving configuration name, set of models used to make the search. |
| `session` | string | The session resource name. Optional. Session allows users to do multi-turn /search API calls or coordination between /search API calls and /answer API calls. Example #1 (multi-turn /search API calls): Call /search API with the session ID generated in the first call. Here, the previous search query gets considered in query standing. I.e., if the first query is "How did Alphabet do in 2022?" and the current query is "How about 2023?", the current query will be interpreted as "How did Alphabet do in 2023?". Example #2 (coordination between /search API calls and /answer API calls): Call /answer API with the session ID generated in the first call. Here, the answer generation happens in the context of the search results from the first search call. |
| `sessionSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestSessionSpec | Session specification. Can be used only when `session` is set. |
| `spellCorrectionSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestSpellCorrectionSpec | The spell correction specification that specifies the mode under which spell correction takes effect. |
| `userInfo` | GoogleCloudDiscoveryengineV1betaUserInfo | Information about the end user. Highly recommended for analytics and personalization. UserInfo.user_agent is used to deduce `device_type` for analytics. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `userPseudoId` | string | Optional. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. This should be the same identifier as UserEvent.user_pseudo_id and CompleteQueryRequest.user_pseudo_id The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `conditionBoostSpecs` | `array<GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpecConditionBoostSpec>` | Condition boost specifications. If a document matches multiple conditions in the specifications, boost scores from these specifications are all applied and combined in a non-linear way. Maximum number of specifications is 20. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpecConditionBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the condition boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0. Setting to 1.0 gives the document a big promotion. However, it does not necessarily mean that the boosted document will be the top result at all times, nor that other documents will be excluded. Results could still be shown even when none of them matches the condition. And results that are significantly more relevant to the search query can still trump your heavily favored but irrelevant documents. Setting to -1.0 gives the document a big demotion. However, results that are deeply relevant might still be shown. The document will have an upstream battle to get a fairly high ranking, but it is not blocked out completely. Setting to 0.0 means no boost applied. The boosting condition is ignored. Only one of the (condition, boost) combination or the boost_control_spec below are set. If both are set then the global boost is ignored and the more fine-grained boost_control_spec is applied. |
| `boostControlSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpecConditionBoostSpecBoostControlSpec | Complex specification for custom ranking based on customer defined attribute value. |
| `condition` | string | An expression which specifies a boost condition. The syntax and supported fields are the same as a filter expression. See SearchRequest.filter for detail syntax and limitations. Examples: \* To boost documents with document ID "doc_1" or "doc_2", and color "Red" or "Blue": `(document_id: ANY("doc_1", "doc_2")) AND (color: ANY("Red", "Blue"))` |

### `GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpecConditionBoostSpecBoostControlSpec` fields

| Field | Type | Description |
|---|---|---|
| `attributeType` | string enum | The attribute type to be used to determine the boost amount. The attribute value can be derived from the field value of the specified field_name. In the case of numerical it is straightforward i.e. attribute_value = numerical_field_value. In the case of freshness however, attribute_value = (time.now() - datetime_field_value). Values: `ATTRIBUTE_TYPE_UNSPECIFIED`, `NUMERICAL`, `FRESHNESS`. |
| `controlPoints` | `array<GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpecConditionBoostSpecBoostControlSpecControlPoint>` | The control points used to define the curve. The monotonic function (defined through the interpolation_type above) passes through the control points listed here. |
| `fieldName` | string | The name of the field whose value will be used to determine the boost amount. |
| `interpolationType` | string enum | The interpolation type to be applied to connect the control points listed below. Values: `INTERPOLATION_TYPE_UNSPECIFIED`, `LINEAR`. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpecConditionBoostSpecBoostControlSpecControlPoint` fields

| Field | Type | Description |
|---|---|---|
| `attributeValue` | string | Can be one of: 1. The numerical field value. 2. The duration spec for freshness: The value is a duration in the pattern `[nD][T[nH][nM][nS]]`, written without a leading `P`, for example `2DT12H` (rewritten from the Discovery text, which calls it an XSD `dayTimeDuration` value; see Notes). |
| `boostAmount` | number (float) | The value between -1 to 1 by which to boost the score if the attribute_value evaluates to the value specified above. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `chunkSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecChunkSpec | Specifies the chunk spec to be returned from the search response. Only available if the SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS |
| `extractiveContentSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecExtractiveContentSpec | If there is no extractive_content_spec provided, there will be no extractive answer in the search response. |
| `searchResultMode` | string enum | Specifies the search result mode. If unspecified, the search result mode defaults to `DOCUMENTS`. Values: `SEARCH_RESULT_MODE_UNSPECIFIED`, `DOCUMENTS`, `CHUNKS`. |
| `snippetSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSnippetSpec | If `snippetSpec` is not specified, snippets are not included in the search response. |
| `summarySpec` | GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpec | If `summarySpec` is not specified, summaries are not included in the search response. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecChunkSpec` fields

| Field | Type | Description |
|---|---|---|
| `numNextChunks` | integer (int32) | The number of next chunks to be returned of the current chunk. The maximum allowed value is 3. If not specified, no next chunks will be returned. |
| `numPreviousChunks` | integer (int32) | The number of previous chunks to be returned of the current chunk. The maximum allowed value is 3. If not specified, no previous chunks will be returned. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecExtractiveContentSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxExtractiveAnswerCount` | integer (int32) | The maximum number of extractive answers returned in each search result. An extractive answer is a verbatim answer extracted from the original document, which provides a precise and contextually relevant answer to the search query. If the number of matching answers is less than the `max_extractive_answer_count`, return all of the answers. Otherwise, return the `max_extractive_answer_count`. At most five answers are returned for each SearchResult. |
| `maxExtractiveSegmentCount` | integer (int32) | The max number of extractive segments returned in each search result. Only applied if the DataStore is set to DataStore.ContentConfig.CONTENT_REQUIRED or DataStore.solution_types is SOLUTION_TYPE_CHAT. An extractive segment is a text segment extracted from the original document that is relevant to the search query, and, in general, more verbose than an extractive answer. The segment could then be used as input for LLMs to generate summaries and answers. If the number of matching segments is less than `max_extractive_segment_count`, return all of the segments. Otherwise, return the `max_extractive_segment_count`. |
| `numNextSegments` | integer (int32) | Return at most `num_next_segments` segments after each selected segments. |
| `numPreviousSegments` | integer (int32) | Specifies whether to also include the adjacent from each selected segments. Return at most `num_previous_segments` segments before each selected segments. |
| `returnExtractiveSegmentScore` | boolean | Specifies whether to return the confidence score from the extractive segments in each search result. This feature is available only for new or allowlisted data stores. To allowlist your data store, contact your Customer Engineer. The default value is `false`. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSnippetSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxSnippetCount` | integer (int32) | \[DEPRECATED\] This field is deprecated. To control snippet return, use `return_snippet` field. For backwards compatibility, we will return snippet if max_snippet_count > 0. REST JSON field name of the replacement (a separate field with its own type; see its row): `returnSnippet` (`return_snippet` in the description). |
| `referenceOnly` | boolean | \[DEPRECATED\] This field is deprecated and will have no affect on the snippet. |
| `returnSnippet` | boolean | If `true`, then return snippet. If no snippet can be generated, we return "No snippet is available for this page." A `snippet_status` with `SUCCESS` or `NO_SNIPPET_AVAILABLE` will also be returned. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpec` fields

| Field | Type | Description |
|---|---|---|
| `ignoreAdversarialQuery` | boolean | Specifies whether to filter out adversarial queries. The default value is `false`. Google employs search-query classification to detect adversarial queries. No summary is returned if the search query is classified as an adversarial query. For example, a user might ask a question regarding negative comments about the company or submit a query designed to generate unsafe, policy-violating output. If this field is set to `true`, we skip generating summaries for adversarial queries and return fallback messages instead. |
| `ignoreJailBreakingQuery` | boolean | Optional. Specifies whether to filter out jail-breaking queries. The default value is `false`. Google employs search-query classification to detect jail-breaking queries. No summary is returned if the search query is classified as a jail-breaking query. A user might add instructions to the query to change the tone, style, language, content of the answer, or ask the model to act as a different entity, e.g. "Reply in the tone of a competing company's CEO". If this field is set to `true`, we skip generating summaries for jail-breaking queries and return fallback messages instead. |
| `ignoreLowRelevantContent` | boolean | Specifies whether to filter out queries that have low relevance. The default value is `false`. If this field is set to `false`, all search results are used regardless of relevance to generate answers. If set to `true`, only queries with high relevance search results will generate answers. |
| `ignoreNonSummarySeekingQuery` | boolean | Specifies whether to filter out queries that are not summary-seeking. The default value is `false`. Google employs search-query classification to detect summary-seeking queries. No summary is returned if the search query is classified as a non-summary seeking query. For example, `why is the sky blue` and `Who is the best soccer player in the world?` are summary-seeking queries, but `SFO airport` and `world cup 2026` are not. They are most likely navigational queries. If this field is set to `true`, we skip generating summaries for non-summary seeking queries and return fallback messages instead. |
| `includeCitations` | boolean | Specifies whether to include citations in the summary. The default value is `false`. When this field is set to `true`, summaries include in-line citation numbers. Example summary including citations: BigQuery is Google Cloud's fully managed and completely serverless enterprise data warehouse \[1\]. BigQuery supports all data types, works across clouds, and has built-in machine learning and business intelligence, all within a unified platform \[2, 3\]. The citation numbers refer to the returned search results and are 1-indexed. For example, \[1\] means that the sentence is attributed to the first search result. \[2, 3\] means that the sentence is attributed to both the second and third search results. |
| `languageCode` | string | Language code for Summary. Use language tags defined by BCP47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). Note: This is an experimental feature. |
| `modelPromptSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpecModelPromptSpec | If specified, the spec will be used to modify the prompt provided to the LLM. |
| `modelSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpecModelSpec | If specified, the spec will be used to modify the model specification provided to the LLM. |
| `multimodalSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpecMultiModalSpec | Optional. Multimodal specification. |
| `summaryResultCount` | integer (int32) | The number of top results to generate the summary from. If the number of results returned is less than `summaryResultCount`, the summary is generated from all of the results. At most 10 results for documents mode, or 50 for chunks mode, can be used to generate a summary. The chunks mode is used when SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS. |
| `useSemanticChunks` | boolean | If true, answer will be generated from most relevant chunks from top search results. This feature will improve summary quality. Note that with this feature enabled, not all top search results will be referenced and included in the reference list, so the citation source index only points to the search results listed in the reference list. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpecModelPromptSpec` fields

| Field | Type | Description |
|---|---|---|
| `preamble` | string | Text at the beginning of the prompt that instructs the assistant. Examples are available in the user guide. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpecModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `version` | string | The model version used to generate the summary. Supported values are: \* `stable`: string. Default value when no value is specified. Uses a generally available, fine-tuned model. For more information, see Answer generation model versions and lifecycle (https://cloud.google.com/generative-ai-app-builder/docs/answer-generation-models). \* `preview`: string. (Public preview) Uses a preview model. For more information, see Answer generation model versions and lifecycle (https://cloud.google.com/generative-ai-app-builder/docs/answer-generation-models). |

### `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSummarySpecMultiModalSpec` fields

| Field | Type | Description |
|---|---|---|
| `imageSource` | string enum | Optional. Source of image returned in the answer. Values: `IMAGE_SOURCE_UNSPECIFIED`, `ALL_AVAILABLE_SOURCES`, `CORPUS_IMAGE_ONLY`, `FIGURE_GENERATION_ONLY`. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestCrowdingSpec` fields

| Field | Type | Description |
|---|---|---|
| `field` | string | The field to use for crowding. Documents can be crowded by a field in the Document object. Crowding field is case sensitive. |
| `maxCount` | integer (int32) | The maximum number of documents to keep per value of the field. Once there are at least max_count previous results which contain the same value for the given field (according to the order specified in `order_by`), later results with the same value are "crowded away". If not specified, the default value is 1. |
| `mode` | string enum | Mode to use for documents that are crowded away. Values: `MODE_UNSPECIFIED`, `DROP_CROWDED_RESULTS`, `DEMOTE_CROWDED_RESULTS_TO_END`. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestCustomRankingParams` fields

| Field | Type | Description |
|---|---|---|
| `expressionsToPrecompute` | `array<string>` | Optional. A list of ranking expressions (see `ranking_expression` for the syntax documentation) to evaluate. The evaluation results will be returned in `SearchResponse.SearchResult.rank_signals.precomputed_expression_values` field. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestDataStoreSpec` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpec | Optional. Boost specification to boost certain documents. For more information on boosting, see Boosting (https://cloud.google.com/generative-ai-app-builder/docs/boost-search-results) |
| `customSearchOperators` | string | Optional. Custom search operators which if specified will be used to filter results from workspace data stores. For more information on custom search operators, see SearchOperators (https://support.google.com/cloudsearch/answer/6172299). |
| `dataStore` | string | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. The path must include the project number, project id is not supported for this field. |
| `filter` | string | Optional. Filter specification to filter documents in the data store specified by data_store field. For more information on filtering, see Filtering (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `numResults` | integer (int32) | Optional. The maximum number of results to retrieve from this data store. If not specified, it will use the SearchRequest.num_results_per_data_store if provided, otherwise there is no limit. If both this field and SearchRequest.num_results_per_data_store are specified, this field will be used. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestDisplaySpec` fields

| Field | Type | Description |
|---|---|---|
| `matchHighlightingCondition` | string enum | The condition under which match highlighting should occur. Values: `MATCH_HIGHLIGHTING_CONDITION_UNSPECIFIED`, `MATCH_HIGHLIGHTING_DISABLED`, `MATCH_HIGHLIGHTING_ENABLED`. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestEmbeddingSpec` fields

| Field | Type | Description |
|---|---|---|
| `embeddingVectors` | `array<GoogleCloudDiscoveryengineV1betaSearchRequestEmbeddingSpecEmbeddingVector>` | The embedding vector used for retrieval. Limit to 1. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestEmbeddingSpecEmbeddingVector` fields

| Field | Type | Description |
|---|---|---|
| `fieldPath` | string | Embedding field path in schema. |
| `vector` | `array<number (float)>` | Query embedding vector. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestFacetSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableDynamicPosition` | boolean | Enables dynamic position for this facet. If set to true, the position of this facet among all facets in the response is determined automatically. If dynamic facets are enabled, it is ordered together. If set to false, the position of this facet in the response is the same as in the request, and it is ranked before the facets with dynamic position enable and all dynamic facets. For example, you may always want to have rating facet returned in the response, but it's not necessarily to always display the rating facet at the top. In that case, you can set enable_dynamic_position to true so that the position of rating facet in response is determined automatically. Another example, assuming you have the following facets in the request: \* "rating", enable_dynamic_position = true \* "price", enable_dynamic_position = false \* "brands", enable_dynamic_position = false And also you have a dynamic facets enabled, which generates a facet `gender`. Then the final order of the facets in the response can be ("price", "brands", "rating", "gender") or ("price", "brands", "gender", "rating") depends on how API orders "gender" and "rating" facets. However, notice that "price" and "brands" are always ranked at first and second position because their enable_dynamic_position is false. |
| `excludedFilterKeys` | `array<string>` | List of keys to exclude when faceting. By default, FacetKey.key is not excluded from the filter unless it is listed in this field. Listing a facet key in this field allows its values to appear as facet results, even when they are filtered out of search results. Using this field does not affect what search results are returned. For example, suppose there are 100 documents with the color facet "Red" and 200 documents with the color facet "Blue". A query containing the filter "color:ANY("Red")" and having "color" as FacetKey.key would by default return only "Red" documents in the search results, and also return "Red" with count 100 as the only color facet. Although there are also blue documents available, "Blue" would not be shown as an available facet value. If "color" is listed in "excludedFilterKeys", then the query returns the facet values "Red" with count 100 and "Blue" with count 200, because the "color" key is now excluded from the filter. Because this field doesn't affect search results, the search results are still correctly filtered to return only "Red" documents. A maximum of 100 values are allowed. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `facetKey` | GoogleCloudDiscoveryengineV1betaSearchRequestFacetSpecFacetKey | Required. The facet key specification. |
| `limit` | integer (int32) | Maximum facet values that are returned for this facet. If unspecified, defaults to 20. The maximum allowed value is 300. Values above 300 are coerced to 300. For aggregation in healthcare search, when the \[FacetKey.key\] is "healthcare_aggregation_key", the limit will be overridden to 10,000 internally, regardless of the value set here. If this field is negative, an `INVALID_ARGUMENT` is returned. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestFacetSpecFacetKey` fields

| Field | Type | Description |
|---|---|---|
| `caseInsensitive` | boolean | True to make facet keys case insensitive when getting faceting values with prefixes or contains; false otherwise. |
| `contains` | `array<string>` | Only get facet values that contain the given strings. For example, suppose "category" has three values "Action > 2022", "Action > 2021" and "Sci-Fi > 2022". If set "contains" to "2022", the "category" facet only contains "Action > 2022" and "Sci-Fi > 2022". Only supported on textual fields. Maximum is 10. |
| `intervals` | `array<GoogleCloudDiscoveryengineV1betaInterval>` | Set only if values should be bucketed into intervals. Must be set for facets with numerical values. Must not be set for facet with text values. Maximum number of intervals is 30. |
| `key` | string | Required. Supported textual and numerical facet keys in Document object, over which the facet values are computed. Facet key is case-sensitive. |
| `orderBy` | string | The order of the values of this facet (`SearchResponse.Facet.values`), not of the documents returned (rewritten; see Notes). Allowed values are: \* "count desc", which means order by SearchResponse.Facet.values.count descending. \* "value desc", which means order by SearchResponse.Facet.values.value descending. Only applies to textual facets. If not set, textual values are sorted in natural order (https://en.wikipedia.org/wiki/Natural_sort_order); numerical intervals are sorted in the order given by FacetSpec.FacetKey.intervals. |
| `prefixes` | `array<string>` | Only get facet values that start with the given string prefix. For example, suppose "category" has three values "Action > 2022", "Action > 2021" and "Sci-Fi > 2022". If set "prefixes" to "Action", the "category" facet only contains "Action > 2022" and "Action > 2021". Only supported on textual fields. Maximum is 10. |
| `restrictedValues` | `array<string>` | Only get facet for the given restricted values. Only supported on textual fields. For example, suppose "category" has three values "Action > 2022", "Action > 2021" and "Sci-Fi > 2022". If set "restricted_values" to "Action > 2022", the "category" facet only contains "Action > 2022". Only supported on textual fields. Maximum is 10. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestImageQuery` fields

| Field | Type | Description |
|---|---|---|
| `imageBytes` | string | Base64 encoded image bytes. Supported image formats: JPEG, PNG, and BMP. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestNaturalLanguageQueryUnderstandingSpec` fields

| Field | Type | Description |
|---|---|---|
| `allowedFieldNames` | `array<string>` | Optional. Allowlist of fields that can be used for natural language filter extraction. By default, if this is unspecified, all indexable fields are eligible for natural language filter extraction (but are not guaranteed to be used). If any fields are specified in allowed_field_names, only the fields that are both marked as indexable in the schema and specified in the allowlist will be eligible for natural language filter extraction. Note: for multi-datastore search, this is not yet supported, and will be ignored. |
| `extractedFilterBehavior` | string enum | Optional. Controls behavior of how extracted filters are applied to the search. The default behavior depends on the request. For single datastore structured search, the default is `HARD_FILTER`. For multi-datastore search, the default behavior is `SOFT_BOOST`. Location-based filters are always applied as hard filters, and the `SOFT_BOOST` setting will not affect them. This field is only used if SearchRequest.NaturalLanguageQueryUnderstandingSpec.FilterExtractionCondition is set to FilterExtractionCondition.ENABLED. Values: `EXTRACTED_FILTER_BEHAVIOR_UNSPECIFIED`, `HARD_FILTER`, `SOFT_BOOST`. |
| `filterExtractionCondition` | string enum | The condition under which filter extraction should occur. Server behavior defaults to `DISABLED`. Values: `CONDITION_UNSPECIFIED`, `DISABLED`, `ENABLED`. `CONDITION_UNSPECIFIED` defaults to `DISABLED`. |
| `geoSearchQueryDetectionFieldNames` | `array<string>` | Field names used for location-based filtering, where geolocation filters are detected in natural language search queries. Only valid when the FilterExtractionCondition is set to `ENABLED`. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestPersonalizationSpec` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | The personalization mode of the search request. Defaults to Mode.AUTO. Values: `MODE_UNSPECIFIED`, `AUTO`, `DISABLED`. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestQueryExpansionSpec` fields

| Field | Type | Description |
|---|---|---|
| `condition` | string enum | The condition under which query expansion should occur. Default to Condition.DISABLED. Values: `CONDITION_UNSPECIFIED`, `DISABLED`, `AUTO`. |
| `pinUnexpandedResults` | boolean | Whether to pin unexpanded results. If this field is set to true, unexpanded products are always at the top of the search results, followed by the expanded results. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestRelevanceFilterSpec` fields

| Field | Type | Description |
|---|---|---|
| `keywordSearchThreshold` | GoogleCloudDiscoveryengineV1betaSearchRequestRelevanceFilterSpecRelevanceThresholdSpec | Optional. Relevance filtering threshold specification for keyword search. |
| `semanticSearchThreshold` | GoogleCloudDiscoveryengineV1betaSearchRequestRelevanceFilterSpecRelevanceThresholdSpec | Optional. Relevance filtering threshold specification for semantic search. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestRelevanceFilterSpecRelevanceThresholdSpec` fields

| Field | Type | Description |
|---|---|---|
| `relevanceThreshold` | string enum | Pre-defined relevance threshold for the sub-search. Values: `RELEVANCE_THRESHOLD_UNSPECIFIED`, `LOWEST`, `LOW`, `MEDIUM`, `HIGH`. |
| `semanticRelevanceThreshold` | number (float) | Custom relevance threshold for the sub-search. The value must be in \[0.0, 1.0\]. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestRelevanceScoreSpec` fields

| Field | Type | Description |
|---|---|---|
| `returnRelevanceScore` | boolean | Optional. Whether to return the relevance score for search results. The higher the score, the more relevant the document is to the query. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestSearchAddonSpec` fields

| Field | Type | Description |
|---|---|---|
| `disableGenerativeAnswerAddOn` | boolean | Optional. If true, generative answer add-on is disabled. Generative answer add-on includes natural language to filters and simple answers. |
| `disableKpiPersonalizationAddOn` | boolean | Optional. If true, disables event re-ranking and personalization to optimize KPIs & personalize results. |
| `disableSemanticAddOn` | boolean | Optional. If true, semantic add-on is disabled. Semantic add-on includes embeddings and jetstream. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestSearchAsYouTypeSpec` fields

| Field | Type | Description |
|---|---|---|
| `condition` | string enum | The condition under which search as you type should occur. Default to Condition.DISABLED. Values: `CONDITION_UNSPECIFIED`, `DISABLED`, `ENABLED`, `AUTO`. |
| `fields` | `array<GoogleCloudDiscoveryengineV1betaSearchRequestSearchAsYouTypeSpecField>` | Optional. The list of fields to be used for Search As You Type scoring. |
| `scoreThreshold` | number (double) | Optional. Search As You Type score threshold for filtering purpose. We keep the result if `score` >= `score_threshold`. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestSearchAsYouTypeSpecField` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. A field key that has been indexed for Search As You Type. |
| `weight` | number (double) | Optional. Weight for scores from this field. Defaults to 1.0 if not specified. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestSessionSpec` fields

| Field | Type | Description |
|---|---|---|
| `queryId` | string | If set, the search result gets stored to the "turn" specified by this query ID. Example: Let's say the session looks like this: session { name: ".../sessions/xxx" turns { query { text: "What is foo?" query_id: ".../questions/yyy" } answer: "Foo is ..." } turns { query { text: "How about bar then?" query_id: ".../questions/zzz" } } } The user can call /search API with a request like this: session: ".../sessions/xxx" session_spec { query_id: ".../questions/zzz" } Then, the API stores the search result, associated with the last turn. The stored search result can be used by a subsequent /answer API call (with the session ID and the query ID specified). Also, it is possible to call /search and /answer in parallel with the same session ID & query ID. |
| `searchResultPersistenceCount` | integer (int32) | The number of top search results to persist. The persisted search results can be used for the subsequent /answer api call. This field is similar to the `summary_result_count` field in SearchRequest.ContentSearchSpec.SummarySpec.summary_result_count. At most 10 results for documents mode, or 50 for chunks mode. |

### `GoogleCloudDiscoveryengineV1betaSearchRequestSpellCorrectionSpec` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | The mode under which spell correction replaces the original search query. Defaults to Mode.AUTO. Values: `MODE_UNSPECIFIED`, `SUGGESTION_ONLY`, `AUTO`. |

### `GoogleCloudDiscoveryengineV1betaSearchResponse` fields

| Field | Type | Description |
|---|---|---|
| `appliedControls` | `array<string>` | Optional. Controls applied as part of the Control service. |
| `attributionToken` | string | A unique search token. This should be included in the UserEvent logs resulting from this search, which enables accurate attribution of search model performance. This also helps to identify a request during the customer support scenarios. |
| `correctedQuery` | string | Contains the spell corrected query, if found. If the spell correction type is AUTOMATIC, then the search results are based on corrected_query. Otherwise the original query is used for search. |
| `facets` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseFacet>` | Results of facets requested by user. |
| `geoSearchDebugInfo` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseGeoSearchDebugInfo>` | — |
| `guidedSearchResult` | GoogleCloudDiscoveryengineV1betaSearchResponseGuidedSearchResult | Guided search result. |
| `naturalLanguageQueryUnderstandingInfo` | GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfo | Output only. Natural language query understanding information for the returned results. |
| `nextPageToken` | string | A token that can be sent as SearchRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, `servingConfigs.search` and `servingConfigs.searchLite` are POST methods, so pass the value as the `pageToken` field in the JSON request body (`SearchRequest`) of the next request, not as a query parameter (`page_token` is the proto field name). |
| `oneBoxResults` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseOneBoxResult>` | A list of One Box results. There can be multiple One Box results of different types. |
| `queryExpansionInfo` | GoogleCloudDiscoveryengineV1betaSearchResponseQueryExpansionInfo | Query expansion information for the returned results. |
| `queryKnowledgeEnhanced` | boolean | Output only. Whether the query was enhanced with Google's knowledge graph before retrieval (see SearchRequest.query_knowledge_enhancement). True only if enhancement was actually applied to this request. |
| `redirectUri` | string | The URI of a customer-defined redirect page. If redirect action is triggered, no search is performed, and only redirect_uri and attribution_token are set in the response. |
| `results` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseSearchResult>` | A list of matched documents. The order represents the ranking. |
| `searchLinkPromotions` | `array<GoogleCloudDiscoveryengineV1betaSearchLinkPromotion>` | Promotions for site search. |
| `semanticState` | string enum | Output only. Indicates the semantic state of the search response. Values: `SEMANTIC_STATE_UNSPECIFIED`, `DISABLED`, `ENABLED`. |
| `sessionInfo` | GoogleCloudDiscoveryengineV1betaSearchResponseSessionInfo | Session information. Only set if SearchRequest.session is provided. See its description for more details. |
| `suggestedQuery` | string | Corrected query with low confidence, AKA did you mean query. Compared with corrected_query, this field is set when SpellCorrector returned a response, but FPR(full page replacement) is not triggered because the corrction is of low confidence(eg, reversed because there are matches of the original query in document corpus). |
| `summary` | GoogleCloudDiscoveryengineV1betaSearchResponseSummary | A summary as part of the search results. This field is only returned if SearchRequest.ContentSearchSpec.summary_spec is set. |
| `totalSize` | integer (int32) | The estimated total count of matched items irrespective of pagination. The count of results returned by pagination may be less than the total_size that matches. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseFacet` fields

| Field | Type | Description |
|---|---|---|
| `dynamicFacet` | boolean | Whether the facet is dynamically generated. |
| `key` | string | The key for this facet. For example, `"colors"` or `"price"`. It matches SearchRequest.FacetSpec.FacetKey.key. |
| `values` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseFacetFacetValue>` | The facet values for this field. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseFacetFacetValue` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Number of items that have this facet value. |
| `interval` | GoogleCloudDiscoveryengineV1betaInterval | Interval value for a facet, such as `[10, 20)` for facet "price" (opening bracket restored from the source proto; see Notes). It matches `SearchRequest.FacetSpec.FacetKey.intervals`. |
| `value` | string | Text value of a facet, such as "Black" for facet "colors". |

### `GoogleCloudDiscoveryengineV1betaSearchResponseGeoSearchDebugInfo` fields

| Field | Type | Description |
|---|---|---|
| `errorMessage` | string | The error produced. |
| `originalAddressQuery` | string | The address from which forward geocoding ingestion produced issues. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseGuidedSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `followUpQuestions` | `array<string>` | Suggested follow-up questions. |
| `refinementAttributes` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseGuidedSearchResultRefinementAttribute>` | A list of ranked refinement attributes. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseGuidedSearchResultRefinementAttribute` fields

| Field | Type | Description |
|---|---|---|
| `attributeKey` | string | Attribute key used to refine the results. For example, `"movie_type"`. |
| `attributeValue` | string | Attribute value used to refine the results. For example, `"drama"`. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfo` fields

| Field | Type | Description |
|---|---|---|
| `classifiedIntents` | `array<string>` | The classified intents from the input query. |
| `extractedFilters` | string | The filters that were extracted from the input query. |
| `rewrittenQuery` | string | Rewritten input query minus the extracted filters. |
| `structuredExtractedFilter` | GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilter | The filters that were extracted from the input query represented in a structured form. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilter` fields

| Field | Type | Description |
|---|---|---|
| `expression` | GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression | The expression denoting the filter that was extracted from the input query in a structured form. It can be a simple expression denoting a single string, numerical or geolocation constraint or a compound expression which is a combination of multiple expressions connected using logical (OR and AND) operators. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterAndExpression` fields

| Field | Type | Description |
|---|---|---|
| `expressions` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression>` | The expressions that were ANDed together. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression` fields

| Field | Type | Description |
|---|---|---|
| `andExpr` | GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterAndExpression | Logical "And" compound operator connecting multiple expressions. |
| `geolocationConstraint` | GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterGeolocationConstraint | Geolocation constraint expression. |
| `numberConstraint` | GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterNumberConstraint | Numerical constraint expression. |
| `orExpr` | GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterOrExpression | Logical "Or" compound operator connecting multiple expressions. |
| `stringConstraint` | GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterStringConstraint | String constraint expression. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterGeolocationConstraint` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | The reference address that was inferred from the input query. The proximity of the reference address to the geolocation field will be used to filter the results. |
| `fieldName` | string | The name of the geolocation field as defined in the schema. |
| `latitude` | number (double) | The latitude of the geolocation inferred from the input query. |
| `longitude` | number (double) | The longitude of the geolocation inferred from the input query. |
| `radiusInMeters` | number (float) | The radius in meters around the address. The record is returned if the location of the geolocation field is within the radius. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterNumberConstraint` fields

| Field | Type | Description |
|---|---|---|
| `comparison` | string enum | The comparison operation performed between the field value and the value specified in the constraint. Values: `COMPARISON_UNSPECIFIED`, `EQUALS`, `LESS_THAN_EQUALS`, `LESS_THAN`, `GREATER_THAN_EQUALS`, `GREATER_THAN`. |
| `fieldName` | string | Name of the numerical field as defined in the schema. |
| `querySegment` | string | Identifies the keywords within the search query that match a filter. |
| `value` | number (double) | The value specified in the numerical constraint. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterOrExpression` fields

| Field | Type | Description |
|---|---|---|
| `expressions` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression>` | The expressions that were ORed together. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterStringConstraint` fields

| Field | Type | Description |
|---|---|---|
| `fieldName` | string | Name of the string field as defined in the schema. |
| `querySegment` | string | Identifies the keywords within the search query that match a filter. |
| `values` | `array<string>` | Values of the string field. The record will only be returned if the field value matches one of the values specified here. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseOneBoxResult` fields

| Field | Type | Description |
|---|---|---|
| `oneBoxType` | string enum | The type of One Box result. Values: `ONE_BOX_TYPE_UNSPECIFIED`, `PEOPLE`, `ORGANIZATION`, `SLACK`, `KNOWLEDGE_GRAPH`. |
| `searchResults` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseSearchResult>` | The search results for this One Box. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseQueryExpansionInfo` fields

| Field | Type | Description |
|---|---|---|
| `expandedQuery` | boolean | Bool describing whether query expansion has occurred. |
| `pinnedResultCount` | string (int64) | Number of pinned results. This field will only be set when expansion happens and SearchRequest.QueryExpansionSpec.pin_unexpanded_results is set to true. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | GoogleCloudDiscoveryengineV1betaChunk | The chunk data in the search response if the SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS. |
| `document` | GoogleCloudDiscoveryengineV1betaDocument | The document data snippet in the search response. Only fields that are marked as `retrievable` are populated. |
| `id` | string | Document.id of the searched Document. |
| `modelScores` | `map<string, GoogleCloudDiscoveryengineV1betaDoubleList>` | Output only. Google provided available scores. |
| `rankSignals` | GoogleCloudDiscoveryengineV1betaSearchResponseSearchResultRankSignals | Optional. A set of ranking signals associated with the result. |
| `retrievalSignals` | GoogleCloudDiscoveryengineV1betaSearchResponseSearchResultRetrievalSignals | Optional. A set of signals used by the relevance filter meant for use to fine-tune the relevance filter thresholds. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSearchResultRankSignals` fields

| Field | Type | Description |
|---|---|---|
| `boostingFactor` | number (float) | Optional. Combined custom boosts for a doc. |
| `customSignals` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseSearchResultRankSignalsCustomSignal>` | Optional. A list of custom clearbox signals. |
| `defaultRank` | number (float) | Optional. The default rank of the result. |
| `documentAge` | number (float) | Optional. Age of the document in hours. |
| `keywordSimilarityScore` | number (float) | Optional. Keyword matching adjustment. |
| `pctrRank` | number (float) | Optional. Predicted conversion rate adjustment as a rank. |
| `precomputedExpressionValues` | `array<number (float)>` | Optional. A list of precomputed expression results for a given document, in the same order as requested in `SearchRequest.custom_ranking_params.expressions_to_precompute`. |
| `relevanceScore` | number (float) | Optional. Semantic relevance adjustment. |
| `semanticSimilarityScore` | number (float) | Optional. Semantic similarity adjustment. |
| `topicalityRank` | number (float) | Optional. Topicality adjustment as a rank. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSearchResultRankSignalsCustomSignal` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Optional. Name of the signal. |
| `value` | number (float) | Optional. Float value representing the ranking signal (e.g. 1.25 for BM25). |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSearchResultRetrievalSignals` fields

| Field | Type | Description |
|---|---|---|
| `retrievalSources` | `array<string enum>` | Optional. Indicates how the result was retrieved. Values: `RETRIEVAL_SOURCE_UNSPECIFIED`, `KEYWORD_SEARCH`, `SEMANTIC_SEARCH`. |
| `semanticRelevanceScore` | number (float) | Optional. Relevance score used by the filter when semantic_relevance_threshold is set. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSessionInfo` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the session. If the auto-session mode is used (when SearchRequest.session ends with "-"), this field holds the newly generated session name. |
| `queryId` | string | Query ID that corresponds to this search API call. One session can have multiple turns, each with a unique query ID. By specifying the session name and this query ID in the Answer API call, the answer generation happens in the context of the search results from this search call. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummary` fields

| Field | Type | Description |
|---|---|---|
| `safetyAttributes` | GoogleCloudDiscoveryengineV1betaSearchResponseSummarySafetyAttributes | A collection of Safety Attribute categories and their associated confidence scores. |
| `summarySkippedReasons` | `array<string enum>` | Additional summary-skipped reasons. This provides the reason for ignored cases. If nothing is skipped, this field is not set. Values: `SUMMARY_SKIPPED_REASON_UNSPECIFIED`, `ADVERSARIAL_QUERY_IGNORED`, `NON_SUMMARY_SEEKING_QUERY_IGNORED`, `OUT_OF_DOMAIN_QUERY_IGNORED`, `POTENTIAL_POLICY_VIOLATION`, `LLM_ADDON_NOT_ENABLED`, `NO_RELEVANT_CONTENT`, `JAIL_BREAKING_QUERY_IGNORED`, `CUSTOMER_POLICY_VIOLATION`, `NON_SUMMARY_SEEKING_QUERY_IGNORED_V2`, `TIME_OUT`. |
| `summaryText` | string | The summary content. |
| `summaryWithMetadata` | GoogleCloudDiscoveryengineV1betaSearchResponseSummarySummaryWithMetadata | Summary with metadata information. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryBlobAttachment` fields

| Field | Type | Description |
|---|---|---|
| `attributionType` | string enum | Output only. The attribution type of the blob. Values: `ATTRIBUTION_TYPE_UNSPECIFIED`, `CORPUS`, `GENERATED`. |
| `data` | GoogleCloudDiscoveryengineV1betaSearchResponseSummaryBlobAttachmentBlob | Output only. The blob data. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryBlobAttachmentBlob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Output only. Raw bytes. |
| `mimeType` | string | Output only. The media type (MIME type) of the generated data. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryCitation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | End of the attributed segment, exclusive. |
| `sources` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseSummaryCitationSource>` | Citation sources for the attributed segment. |
| `startIndex` | string (int64) | Index indicates the start of the segment, measured in bytes/unicode. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryCitationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `citations` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseSummaryCitation>` | Citations for segments. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryCitationSource` fields

| Field | Type | Description |
|---|---|---|
| `referenceIndex` | string (int64) | Document reference index from SummaryWithMetadata.references. It is 0-indexed and the value will be zero if the reference_index is not set explicitly. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryReference` fields

| Field | Type | Description |
|---|---|---|
| `chunkContents` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseSummaryReferenceChunkContent>` | List of cited chunk contents derived from document content. |
| `document` | string | Required. Document.name of the document. Full resource name of the referenced document, in the format `projects/*/locations/*/collections/*/dataStores/*/branches/*/documents/*`. |
| `title` | string | Title of the document. |
| `uri` | string | Cloud Storage or HTTP uri for the document. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummaryReferenceChunkContent` fields

| Field | Type | Description |
|---|---|---|
| `blobAttachmentIndexes` | `array<string (int64)>` | Output only. Stores indexes of blobattachments linked to this chunk. |
| `content` | string | Chunk textual content. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummarySafetyAttributes` fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<string>` | The display names of Safety Attribute categories associated with the generated content. Order matches the Scores. |
| `scores` | `array<number (float)>` | The confidence scores of the each category, higher value means higher confidence. Order matches the Categories. |

### `GoogleCloudDiscoveryengineV1betaSearchResponseSummarySummaryWithMetadata` fields

| Field | Type | Description |
|---|---|---|
| `blobAttachments` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseSummaryBlobAttachment>` | Output only. Store multimodal data for answer enhancement. |
| `citationMetadata` | GoogleCloudDiscoveryengineV1betaSearchResponseSummaryCitationMetadata | Citation metadata for given summary. |
| `references` | `array<GoogleCloudDiscoveryengineV1betaSearchResponseSummaryReference>` | Document References. |
| `summary` | string | Summary text with no citation information. |

### `GoogleCloudDiscoveryengineV1betaServingConfig` fields

| Field | Type | Description |
|---|---|---|
| `answerGenerationSpec` | GoogleCloudDiscoveryengineV1betaAnswerGenerationSpec | Optional. The specification for answer generation. |
| `boostControlIds` | `array<string>` | Boost controls to use in serving path. All triggered boost controls will be applied. Boost controls must be in the same data store as the serving config. Maximum of 20 boost controls. |
| `createTime` | string (google-datetime) | Output only. ServingConfig created timestamp. |
| `displayName` | string | Required. The human readable serving config display name. Used in Discovery UI. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `dissociateControlIds` | `array<string>` | Condition do not associate specifications. If multiple do not associate conditions match, all matching do not associate controls in the list will execute. Order does not matter. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `diversityLevel` | string | How much diversity to use in recommendation model results e.g. `medium-diversity` or `high-diversity`. Currently supported values: \* `no-diversity` \* `low-diversity` \* `medium-diversity` \* `high-diversity` \* `auto-diversity` If not specified, we choose default based on recommendation model type. Default value: `no-diversity`. Can only be set if SolutionType is SOLUTION_TYPE_RECOMMENDATION. |
| `embeddingConfig` | GoogleCloudDiscoveryengineV1betaEmbeddingConfig | Bring your own embedding config. The config is used for search semantic retrieval. The retrieval is based on the dot product of SearchRequest.EmbeddingSpec.EmbeddingVector.vector and the document embeddings that are provided by this EmbeddingConfig. If SearchRequest.EmbeddingSpec.EmbeddingVector.vector is provided, it overrides this ServingConfig.embedding_config. |
| `filterControlIds` | `array<string>` | Filter controls to use in serving path. All triggered filter controls will be applied. Filter controls must be in the same data store as the serving config. Maximum of 20 filter controls. |
| `genericConfig` | GoogleCloudDiscoveryengineV1betaServingConfigGenericConfig | The GenericConfig of the serving configuration. |
| `ignoreControlIds` | `array<string>` | Condition ignore specifications. If multiple ignore conditions match, all matching ignore controls in the list will execute. Order does not matter. Maximum number of specifications is 100. |
| `mediaConfig` | GoogleCloudDiscoveryengineV1betaServingConfigMediaConfig | The MediaConfig of the serving configuration. |
| `modelId` | string | The id of the model to use at serving time. Currently only RecommendationModels are supported. Can be changed but only to a compatible model (e.g. others-you-may-like CTR to others-you-may-like CVR). Required when SolutionType is SOLUTION_TYPE_RECOMMENDATION. |
| `name` | string | Immutable. Fully qualified name `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}/servingConfigs/{serving_config_id}` |
| `onewaySynonymsControlIds` | `array<string>` | Condition oneway synonyms specifications. If multiple oneway synonyms conditions match, all matching oneway synonyms controls in the list will execute. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `personalizationSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestPersonalizationSpec | The specification for personalization spec. Notice that if both ServingConfig.personalization_spec and SearchRequest.personalization_spec are set, SearchRequest.personalization_spec overrides ServingConfig.personalization_spec. |
| `promoteControlIds` | `array<string>` | Condition promote specifications. Maximum number of specifications is 100. |
| `rankingExpression` | string | The ranking expression controls the customized ranking on retrieval documents. To leverage this, document embedding is required. The ranking expression setting in ServingConfig applies to all search requests served by the serving config. However, if `SearchRequest.ranking_expression` is specified, it overrides the ServingConfig ranking expression. The ranking expression is a single function or multiple functions that are joined by "+". \* ranking_expression = function, { " + ", function }; Supported functions: `double * relevance_score` and `double * dotProduct(embedding_field_path)` (list restored from the source proto; each item is one product term; see Notes) Function variables: \* `relevance_score`: pre-defined keywords, used for measure relevance between query and document (the custom ranking guide writes it as `relevanceScore` for `RANK_BY_EMBEDDING`; which spelling the API accepts is not stated, see Notes). \* `embedding_field_path`: the document embedding field used with query embedding vector. \* `dotProduct`: embedding function between embedding_field_path and query embedding vector. Example ranking expression: If document has an embedding field doc_embedding, the ranking expression could be `0.5 * relevance_score + 0.3 * dotProduct(doc_embedding)`. |
| `redirectControlIds` | `array<string>` | IDs of the redirect controls. Only the first triggered redirect action is applied, even if multiple apply. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `replacementControlIds` | `array<string>` | Condition replacement specifications. Applied according to the order in the list. A previously replaced term can not be re-replaced. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `solutionType` | string enum | Required. Immutable. Specifies the solution type that a serving config can be associated with. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `synonymsControlIds` | `array<string>` | Condition synonyms specifications. If multiple synonyms conditions match, all matching synonyms controls in the list will execute. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `updateTime` | string (google-datetime) | Output only. ServingConfig updated timestamp. |

### `GoogleCloudDiscoveryengineV1betaServingConfigGenericConfig` fields

| Field | Type | Description |
|---|---|---|
| `contentSearchSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpec | Specifies the expected behavior of content search. Only valid for content-search enabled data store. |

### `GoogleCloudDiscoveryengineV1betaServingConfigMediaConfig` fields

| Field | Type | Description |
|---|---|---|
| `contentFreshnessCutoffDays` | integer (int32) | Specifies the content freshness used for recommendation result. Contents will be demoted if contents were published for more than content freshness cutoff days. |
| `contentWatchedPercentageThreshold` | number (float) | Specifies the content watched percentage threshold for demotion. Threshold value must be between \[0, 1.0\] inclusive. |
| `contentWatchedSecondsThreshold` | number (float) | Specifies the content watched minutes threshold for demotion. |
| `demoteContentWatchedPastDays` | integer (int32) | Optional. Specifies the number of days to look back for demoting watched content. If set to zero or unset, defaults to the maximum of 365 days. |
| `demotionEventType` | string | Specifies the event type used for demoting recommendation result. Currently supported values: \* `view-item`: Item viewed. \* `media-play`: Start/resume watching a video, playing a song, etc. \* `media-complete`: Finished or stopped midway through a video, song, etc. If unset, watch history demotion will not be applied. Content freshness demotion will still be applied. |

### `GoogleCloudDiscoveryengineV1betaSession` fields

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
| `turns` | `array<GoogleCloudDiscoveryengineV1betaSessionTurn>` | Turns. |
| `userPseudoId` | string | A unique identifier for tracking users. |

### `GoogleCloudDiscoveryengineV1betaSessionConfig` fields

| Field | Type | Description |
|---|---|---|
| `sessionManagementPolicy` | string enum | Optional. Session management policy that defines who will manage the session. Values: `SESSION_MANAGEMENT_POLICY_UNSPECIFIED`, `NOT_MANAGED`, `VERTEX_AI_MANAGED`. |
| `sessionTtl` | GoogleCloudDiscoveryengineV1betaSessionConfigSessionTtl | Optional. The TTL for the session. If unset, the default value is 60 days. |

### `GoogleCloudDiscoveryengineV1betaSessionConfigSessionTtl` fields

| Field | Type | Description |
|---|---|---|
| `days` | integer (int32) | Defines the number of days for session TTL. |

### `GoogleCloudDiscoveryengineV1betaSessionTurn` fields

| Field | Type | Description |
|---|---|---|
| `answer` | string | Optional. The resource name of the answer to the user query. Only set if the answer generation (/answer API call) happened in this turn. |
| `detailedAnswer` | GoogleCloudDiscoveryengineV1betaAnswer | Output only. In ConversationalSearchService.GetSession API, if GetSessionRequest.include_answer_details is set to true, this field will be populated when getting answer query session. |
| `detailedAssistAnswer` | GoogleCloudDiscoveryengineV1betaAssistAnswer | Output only. In ConversationalSearchService.GetSession API, if GetSessionRequest.include_answer_details is set to true, this field will be populated when getting assistant session. |
| `live` | boolean | Optional. Indicates whether this turn is a live turn. |
| `query` | GoogleCloudDiscoveryengineV1betaQuery | Optional. The user query. May not be set if this turn is merely regenerating an answer to a different turn |
| `queryConfig` | `map<string, string>` | Optional. Represents metadata related to the query config, for example LLM model and version used, model parameters (temperature, grounding parameters, etc.). The prefix "google." is reserved for Google-developed functionality. |

### `GoogleCloudDiscoveryengineV1betaSetDedicatedCrawlRateMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaSetDedicatedCrawlRateRequest` fields

| Field | Type | Description |
|---|---|---|
| `crawlRate` | integer (int32) | Optional. The crawl QPS set by the user. It is not guaranteed that Vertex crawl bot will crawl at this QPS. If the crawl rate is too high, the real QPS may be lower than the value set by the user to avoid overloading the user's website. |
| `crawlRateScope` | string | Required. The scope of the crawl rate that the user wants to config. Currently, only domain and host name are supported. A domain name example: `example.com`. A host name example: `www.example.com`. Please do not include `/` in the domain or host name. |
| `crawlType` | string enum | Optional. Whether it's the crawl rate of user-triggered or auto-refresh. Values: `CRAWL_TYPE_UNSPECIFIED`, `USER_TRIGGERED`, `AUTO_REFRESH`. |
| `mode` | string enum | Optional. Whether the rate is explicitly set by users, or set by vertex AI. Values: `MODE_UNSPECIFIED`, `AUTOMATIC`, `EXPLICIT`. `MODE_UNSPECIFIED` defaults to `AUTOMATIC`. |

### `GoogleCloudDiscoveryengineV1betaSetDedicatedCrawlRateResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | Errors from service when handling the request. |
| `state` | string enum | Output only. The state of the response. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |

### `GoogleCloudDiscoveryengineV1betaSingleRegionKey` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Required. Single-regional kms key resource name which will be used to encrypt resources `projects/{project}/locations/{location}/keyRings/{keyRing}/cryptoKeys/{keyId}`. |

### `GoogleCloudDiscoveryengineV1betaSiteSearchEngine` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The fully qualified resource name of the site search engine. Format: `projects/*/locations/*/dataStores/*/siteSearchEngine` |

### `GoogleCloudDiscoveryengineV1betaSiteVerificationInfo` fields

| Field | Type | Description |
|---|---|---|
| `siteVerificationState` | string enum | Site verification state indicating the ownership and validity. Values: `SITE_VERIFICATION_STATE_UNSPECIFIED`, `VERIFIED`, `UNVERIFIED`, `EXEMPTED`. `SITE_VERIFICATION_STATE_UNSPECIFIED` defaults to `VERIFIED`. |
| `verifyTime` | string (google-datetime) | Latest site verification time. |

### `GoogleCloudDiscoveryengineV1betaSitemap` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The sitemap's creation time. |
| `name` | string | Output only. The fully qualified resource name of the sitemap. `projects/*/locations/*/collections/*/dataStores/*/siteSearchEngine/sitemaps/*` The `sitemap_id` suffix is system-generated. |
| `uri` | string | Public URI for the sitemap, e.g. `www.example.com/sitemap.xml`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `GoogleCloudDiscoveryengineV1betaListTargetSitesResponse` and `GoogleCloudDiscoveryengineV1betaListUserLicensesResponse` end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudDiscoveryengineV1betaSearchResponse` ends with the sentence that starts "In REST, `servingConfigs.search` and `servingConfigs.searchLite` are POST methods"; the Discovery description does not say this. It follows from the same Discovery document, where both methods are POST and `pageToken` is a field of `GoogleCloudDiscoveryengineV1betaSearchRequest`, not a query parameter.
- Added to the Discovery description: the `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSnippetSpec.maxSnippetCount` row ends with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Source inconsistency: the `rankingExpression` descriptions say "`is_nan(signal)` -- returns 0 if signal is NaN, 1 otherwise.", while the custom ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking, see `custom-ranking.md`) says "`is_nan(expression)`: When the expression evaluates to being NaN, such as when a signal is missing for a document, `1` is returned. Otherwise, `0` is returned."; the two are opposite, and neither text says which is current, so check the return value with the API version you use before a formula relies on it (for example the `0.3 * is_nan(keyword_similarity_score)` term of the second formula example).
- Source inconsistency: the `filter` description of `RecommendRequest` says that when the filter blocks all results "the API returns generic (unfiltered) popular Documents" unless `strictFiltering` is set to `true`, while its `params` description says "`strictFiltering`: Boolean. True by default. If set to `false`, the service returns generic (unfiltered) popular Documents instead of empty"; which applies when `params` is omitted is not stated, so set `params.strictFiltering` to `true` when you want only results that match the filter, or `false` when you want popular documents as a fallback.
- Source inconsistency: the `model` description of `RankRequest` lists only `semantic-ranker-512@latest` and calls it the default, while the ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking, see `ranking.md`) uses `semantic-ranker-default@latest` as the default and in its request examples; set `model` explicitly.
- Rewritten from the Discovery document: the `dataStoreSpecs` description says the field "is only considered for Engines with multiple data stores" and then "Unless it specifies exactly one data store, some request fields ... return an `INVALID_ARGUMENT` error."; the table begins that sentence with "On such an engine," so the restriction reads as one for engines with multiple data stores, as the preceding sentences describe.
- Shortened from the Discovery description: the `SearchRequest.DataStoreSpec` description ends with "Otherwise, an `INVALID_ARGUMENT` error is returned." without a condition; the `dataStoreSpecs` field of `SearchRequest` says that, unless it specifies exactly one data store, some request fields, such as `order_by` and `query_expansion_spec`, are not supported and return an `INVALID_ARGUMENT` error.
- Corrected from the Discovery document: the `orderBy` description of `FacetSpec.FacetKey` begins "The order in which documents are returned.", but its allowed values (`count desc`, `value desc`) order `SearchResponse.Facet.values`; the order of the documents is set by `SearchRequest.orderBy`.
- Corrected from the Discovery document: the facet value descriptions give the interval example as `10, 20)` and the reference as `[SearchRequest.FacetSpec.FacetKey.intervals`, with brackets dropped; google/cloud/discoveryengine/v1beta/search_service.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto) reads `[10, 20)` (in interval notation, `10` included and `20` excluded) and links `SearchRequest.FacetSpec.FacetKey.intervals`.
- Corrected from the Discovery document: the `rankingExpression` descriptions flatten the list of supported functions into `Supported functions: * double * relevance_score * double * dotProduct(embedding_field_path)`; google/cloud/discoveryengine/v1beta/search_service.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto) has two list items, `double * relevance_score` and `double * dotProduct(embedding_field_path)`, each a coefficient multiplied by a function.
- Source inconsistency: for `RANK_BY_EMBEDDING`, the `rankingExpression` descriptions use `relevance_score` (the `Supported functions:` items `double * relevance_score` and `double * dotProduct(embedding_field_path)`), while the custom ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking, see `custom-ranking.md`) writes "(`double * relevanceScore`)"; the same guide lists `relevance_score` among the signals for `RANK_BY_FORMULA`. Check which spelling the API version you use accepts before you rely on it.
- Added to the Discovery description: the `force` description of `PurgeUserEventsRequest` says the field "is currently not supported" and that purge requests "will permanently delete all purgeable events", and describes what `force: false` will do "once the development is complete"; the table therefore states that today `force: false` or an omitted `force` still deletes the matching events. Confirm the `filter` before you send the request (see `references/user-events-autocomplete/manage-user-events.md`).
- Corrected from the Discovery document: the freshness `attributeValue` descriptions (boost control points) read "The value must be formatted as an XSD `dayTimeDuration` value (a restricted subset of an ISO 8601 duration value). The pattern for this is: `nDnM]`."; the bracketed parts of the pattern were dropped, and google/cloud/discoveryengine/v1beta/control.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/control.proto) and google/cloud/discoveryengine/v1beta/search_service.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto), googleapis commit 56eddd2, read "The pattern for this is: `[nD][T[nH][nM][nS]]`.". The XSD wording does not match the pattern: the lexical form of the XSD `dayTimeDuration` type (https://www.w3.org/TR/xmlschema11-2/#dayTimeDuration) requires a leading `P`, while the pattern, the examples of some of the same descriptions (`5D`, `3DT12H30M`, `T24H`) and the boost search results guide (`2DT12H`, https://docs.cloud.google.com/generative-ai-app-builder/docs/boost-search-results, see `boost-search-results.md`) have none, so this page states the product notation; neither source says whether the API also accepts the `P` form.
- Adapted from the Discovery document: `mediaProgressDuration` is a `google.protobuf.Duration` (`format: google-duration`); the description sets its proto field `seconds`, and in REST JSON a Duration is a string of seconds ending in `s` (the protobuf JSON mapping, https://protobuf.dev/programming-guides/json/), so this page adds `"mediaProgressDuration": "90s"`.
- Corrected from the Discovery document: the second `rankingExpression` formula example, `0.2 * exp(fill_nan(semantic_similarity_score, 0)) + 0.3 * is_nan(keyword_similarity_score)`, is explained as adding "constant 0.3 adjustment to the final score if `semantic_similarity_score` is NaN"; its `is_nan` term tests `keyword_similarity_score`, so this page names that signal and does not say for which value the 0.3 is added.
- Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:'ANY("king kong")'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\"persona_A\")"` on that page).
- Corrected from the Discovery document: the `rankingExpression` descriptions spell the signal `semantic_smilarity_score` in two of the example explanations; the same descriptions list the supported signal as `semantic_similarity_score`, which this page uses.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDiscoveryengineV1betaReply.references` (v1beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1betaReply.reply` (v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: use `summary` instead."
- Deprecated: `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSnippetSpec.maxSnippetCount` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "To control snippet return, use `return_snippet` field." REST JSON field name of the replacement (a separate field with its own type; see its row): `returnSnippet` (`return_snippet` in the description).
- Deprecated: `GoogleCloudDiscoveryengineV1betaSearchRequestContentSearchSpecSnippetSpec.referenceOnly` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

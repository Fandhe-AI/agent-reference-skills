---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 3/12)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1FirestoreSource`

- Firestore source import data from.
- Version: v1

### `GoogleCloudDiscoveryengineV1GcsSource`

- Cloud Storage location for input content.
- Version: v1

### `GoogleCloudDiscoveryengineV1GroundingFact`

- Grounding Fact.
- Version: v1

### `GoogleCloudDiscoveryengineV1HealthcareFhirConfig`

- Config to data store for `HEALTHCARE_FHIR` vertical.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1IdentityMappingEntry`

- Identity Mapping Entry that maps an external identity to an internal identity.
- Version: v1

### `GoogleCloudDiscoveryengineV1IdentityMappingEntryOperationMetadata`

- IdentityMappingEntry LongRunningOperation metadata for IdentityMappingStoreService.ImportIdentityMappings and IdentityMappingStoreService.PurgeIdentityMappings
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1IdentityMappingStore`

- Identity Mapping Store which contains Identity Mapping Entries.
- Version: v1

### `GoogleCloudDiscoveryengineV1IdentityScheduleConfig`

- The configuration for the identity data synchronization runs.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1IdpConfig`

- Identity Provider Config.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1IdpConfigExternalIdpConfig`

- Third party IDP Config.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsMetadata`

- Metadata related to the progress of the ImportCompletionSuggestions operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsRequest`

- Request message for CompletionService.ImportCompletionSuggestions method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsRequestInlineSource`

- The inline source for CompletionSuggestions.
- Version: v1

### `GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsResponse`

- Response of the CompletionService.ImportCompletionSuggestions method. If the long running operation is done, this message is returned by the google.longrunning.Operations.response field if the operation is successful.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ImportDocumentsMetadata`

- Metadata related to the progress of the ImportDocuments operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ImportDocumentsRequest`

- Request message for Import methods.
- Version: v1

### `GoogleCloudDiscoveryengineV1ImportDocumentsRequestInlineSource`

- The inline source for the input config for ImportDocuments method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ImportDocumentsResponse`

- Response of the ImportDocumentsRequest. If the long running operation is done, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ImportErrorConfig`

- Configuration of destination for Import related errors.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ImportIdentityMappingsRequest`

- Request message for IdentityMappingStoreService.ImportIdentityMappings
- Version: v1

### `GoogleCloudDiscoveryengineV1ImportIdentityMappingsRequestInlineSource`

- The inline source to import identity mapping entries from.
- Version: v1

### `GoogleCloudDiscoveryengineV1ImportIdentityMappingsResponse`

- Response message for IdentityMappingStoreService.ImportIdentityMappings
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ImportSuggestionDenyListEntriesMetadata`

- Metadata related to the progress of the ImportSuggestionDenyListEntries operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ImportSuggestionDenyListEntriesRequest`

- Request message for CompletionService.ImportSuggestionDenyListEntries method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ImportSuggestionDenyListEntriesRequestInlineSource`

- The inline source for SuggestionDenyListEntry.
- Version: v1

### `GoogleCloudDiscoveryengineV1ImportSuggestionDenyListEntriesResponse`

- Response message for CompletionService.ImportSuggestionDenyListEntries method.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ImportUserEventsMetadata`

- Metadata related to the progress of the Import operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ImportUserEventsRequest`

- Request message for the ImportUserEvents request.
- Version: v1

### `GoogleCloudDiscoveryengineV1ImportUserEventsRequestInlineSource`

- The inline source for the input config for ImportUserEvents method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ImportUserEventsResponse`

- Response of the ImportUserEventsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1Interval`

- A floating point interval.
- Version: v1

### `GoogleCloudDiscoveryengineV1LicenseConfig`

- Information about users' licenses.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1LicenseConfigUsageStats`

- Stats about users' licenses.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListAssistantsResponse`

- Response message for the AssistantService.ListAssistants method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListCmekConfigsResponse`

- Response message for CmekConfigService.ListCmekConfigs method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListControlsResponse`

- Response for ListControls method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListConversationsResponse`

- Response for ListConversations method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListCustomModelsResponse`

- Response message for SearchTuningService.ListCustomModels method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListDataStoresResponse`

- Response message for DataStoreService.ListDataStores method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListDocumentsResponse`

- Response message for DocumentService.ListDocuments method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListEnginesResponse`

- Response message for EngineService.ListEngines method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListIdentityMappingStoresResponse`

- Response message for IdentityMappingStoreService.ListIdentityMappingStores
- Version: v1

### `GoogleCloudDiscoveryengineV1ListIdentityMappingsResponse`

- Response message for IdentityMappingStoreService.ListIdentityMappings
- Version: v1

### `GoogleCloudDiscoveryengineV1ListLicenseConfigsResponse`

- Response message for LicenseConfigService.ListLicenseConfigs method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListLicenseConfigsUsageStatsResponse`

- Response message for UserLicenseService.ListLicenseConfigsUsageStats method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListSchemasResponse`

- Response message for SchemaService.ListSchemas method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListServingConfigsResponse`

- Response for ListServingConfigs method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListSessionsResponse`

- Response for ListSessions method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListTargetSitesResponse`

- Response message for SiteSearchEngineService.ListTargetSites method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ListUserLicensesResponse`

- Response message for UserLicenseService.ListUserLicenses.
- Version: v1

### `GoogleCloudDiscoveryengineV1MediaInfo`

- Media-specific user event information.
- Version: v1

### `GoogleCloudDiscoveryengineV1NaturalLanguageQueryUnderstandingConfig`

- Configuration for Natural Language Query Understanding.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ObservabilityConfig`

- Observability config for a resource.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1PageInfo`

- Detailed page information.
- Version: v1

### `GoogleCloudDiscoveryengineV1PanelInfo`

- Detailed panel information associated with a user event.
- Version: v1

### `GoogleCloudDiscoveryengineV1Principal`

- Principal identifier of a user or a group.
- Version: v1

### `GoogleCloudDiscoveryengineV1Project`

- Metadata and configurations for a Google Cloud project in the service.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ProjectConfigurableBillingStatus`

- Represents the currently effective configurable billing parameters. These values are derived from the customer's subscription history stored internally and reflect the thresholds actively being used for billing purposes at the time of the GetProject call. This includes the start_time of the subscription and may differ from the values in `customer_provided_config` due to billing rules (e.g., scale-downs taking effect only at the start of a new month). We also include the update type to indicate the type of update performed on the configurable billing configuration in the UpdateProject operation.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ProjectConfigurableBillingStatusAgentSearchTokenSubscriptionStatus`

- Per-model Agent Search TPM subscription status. One entry per active `core_subscription.agent_search_token_subscriptions[*]` entry in the customer-provided config; populated by UpdateProject and GetProject. The lifecycle scalars on this message (`start_time`, `terminate_time`, `update_type`, `tpm_threshold_next_update_time`) are per (project, model_version) — siblings of the whole-relationship `start_time` / `terminate_time` / `update_type` on the enclosing ConfigurableBillingStatus, but scoped to this specific Agent Search TPM subscription instead of to the overall customer-configurable- pricing relationship. This per-instance granularity is intentional: the underlying SubV3 storage is per-(project, model_version), so each model has its own activation, termination, and deferred-update clock; surfacing that on the response gives customers the granularity they need to manage per-model commitments independently. QPM / IndexingCore differ — their storage is one row per (project, location), so their lifecycle is represented only by the whole- relationship scalars on ConfigurableBillingStatus.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfig`

- Customer provided configurations.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfig`

- Configuration for NotebookLM.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicy`

- Data protection policy config for NotebookLM.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicySensitiveDataProtectionPolicy`

- Specifies a Sensitive Data Protection (https://cloud.google.com/sensitive-data-protection/docs/sensitive-data-protection-overview) policy.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfigModelArmorConfig`

- Configuration for customer defined Model Armor templates to be used for sanitizing user prompts and LLM responses.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigResourceAccessControlConfig`

- Controls resource-level access control for Gemini Enterprise users.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ProjectServiceTerms`

- Metadata about the terms of service.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ProvisionProjectMetadata`

- Metadata associated with a project provision operation.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1ProvisionProjectRequest`

- Request for ProjectService.ProvisionProject method.
- Version: v1

### `GoogleCloudDiscoveryengineV1ProvisionProjectRequestSaasParams`

- Parameters for Agentspace.
- Version: v1

### `GoogleCloudDiscoveryengineV1PurgeCompletionSuggestionsMetadata`

- Metadata related to the progress of the PurgeCompletionSuggestions operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1PurgeCompletionSuggestionsRequest`

- Request message for CompletionService.PurgeCompletionSuggestions method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1PurgeCompletionSuggestionsResponse`

- Response message for CompletionService.PurgeCompletionSuggestions method. If the long running operation is successfully done, then this message is returned by the google.longrunning.Operations.response field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1PurgeDocumentsMetadata`

- Metadata related to the progress of the PurgeDocuments operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1PurgeDocumentsRequest`

- Request message for DocumentService.PurgeDocuments method.
- Version: v1

### `GoogleCloudDiscoveryengineV1PurgeDocumentsRequestInlineSource`

- The inline source for the input config for DocumentService.PurgeDocuments method.
- Version: v1

### `GoogleCloudDiscoveryengineV1PurgeDocumentsResponse`

- Response message for DocumentService.PurgeDocuments method. If the long running operation is successfully done, then this message is returned by the google.longrunning.Operations.response field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1PurgeErrorConfig`

- Configuration of destination for Purge related errors.
- Version: v1

### `GoogleCloudDiscoveryengineV1PurgeIdentityMappingsRequest`

- Request message for IdentityMappingStoreService.PurgeIdentityMappings
- Version: v1

### `GoogleCloudDiscoveryengineV1PurgeIdentityMappingsRequestInlineSource`

- The inline source to purge identity mapping entries from.
- Version: v1

### `GoogleCloudDiscoveryengineV1PurgeSuggestionDenyListEntriesMetadata`

- Metadata related to the progress of the PurgeSuggestionDenyListEntries operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1PurgeSuggestionDenyListEntriesRequest`

- Request message for CompletionService.PurgeSuggestionDenyListEntries method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1PurgeSuggestionDenyListEntriesResponse`

- Response message for CompletionService.PurgeSuggestionDenyListEntries method.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1PurgeUserEventsRequest`

- Request message for PurgeUserEvents method.
- Version: v1

### `GoogleCloudDiscoveryengineV1Query`

- Defines a user inputed query.
- Version: v1

### `GoogleCloudDiscoveryengineV1RankRequest`

- Request message for RankService.Rank method.
- Version: v1

### `GoogleCloudDiscoveryengineV1RankResponse`

- Response message for RankService.Rank method.
- Version: v1

### `GoogleCloudDiscoveryengineV1RankingRecord`

- Record message for RankService.Rank method.
- Version: v1

### `GoogleCloudDiscoveryengineV1RecommendRequest`

- Request message for Recommend method.
- Version: v1

### `GoogleCloudDiscoveryengineV1RecommendResponse`

- Response message for Recommend method.
- Version: v1

### `GoogleCloudDiscoveryengineV1RecommendResponseRecommendationResult`

- RecommendationResult represents a generic recommendation result with associated metadata.
- Version: v1

### `GoogleCloudDiscoveryengineV1RecrawlUrisRequest`

- Request message for SiteSearchEngineService.RecrawlUris method.
- Version: v1

### `GoogleCloudDiscoveryengineV1Reply`

- Defines a reply message to user.
- Version: v1

### `GoogleCloudDiscoveryengineV1RetractLicenseConfigRequest`

- Request message for LicenseConfigService.RetractLicenseConfig method.
- Version: v1

### `GoogleCloudDiscoveryengineV1RetractLicenseConfigResponse`

- Response message for LicenseConfigService.RetractLicenseConfig method.
- Version: v1

### `GoogleCloudDiscoveryengineV1SafetyRating`

- Safety rating corresponding to the generated content.
- Version: v1

### `GoogleCloudDiscoveryengineV1Schema`

- Defines the structure and layout of a type of document data.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SearchInfo`

- Detailed search information.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchLinkPromotion`

- Promotion proto includes uri and other helping information to display the promotion.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SearchRequest`

- Request message for SearchService.Search method.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestBoostSpec`

- Boost specification to boost certain documents.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestBoostSpecConditionBoostSpec`

- Boost applies to documents which match a condition.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestBoostSpecConditionBoostSpecBoostControlSpec`

- Specification for custom ranking based on customer specified attribute value. It provides more controls for customized ranking than the simple (condition, boost) combination above.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestBoostSpecConditionBoostSpecBoostControlSpecControlPoint`

- The control points used to define the curve. The curve defined through these control points can only be monotonically increasing or decreasing(constant values are acceptable).
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpec`

- A specification for configuring the behavior of content search.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecChunkSpec`

- Specifies the chunk spec to be returned from the search response. Only available if the SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecExtractiveContentSpec`

- A specification for configuring the extractive content in a search response.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSnippetSpec`

- A specification for configuring snippets in a search response.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSummarySpec`

- A specification for configuring a summary returned in a search response.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSummarySpecModelPromptSpec`

- Specification of the prompt to use with the model.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSummarySpecModelSpec`

- Specification of the model.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SearchRequestCrowdingSpec`

- Specification for crowding. Crowding improves the diversity of search results by limiting the number of results that share the same field value. For example, crowding on the color field with a max_count of 3 and mode DROP_CROWDED_RESULTS will return at most 3 results with the same color across all pages.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestCustomRankingParams`

- Configuration parameters for the Custom Ranking feature.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestDataStoreSpec`

- A struct to define data stores to filter on in a search call and configurations for those data stores (for the conditions that return `INVALID_ARGUMENT`, see the `dataStoreSpecs` field of `SearchRequest`; see Notes).
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestDisplaySpec`

- Specifies features for display, like match highlighting.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestFacetSpec`

- A facet specification to perform faceted search.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestFacetSpecFacetKey`

- Specifies how a facet is computed.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestImageQuery`

- Specifies the image query input.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestNaturalLanguageQueryUnderstandingSpec`

- Specification to enable natural language understanding capabilities for search requests.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestQueryExpansionSpec`

- Specification to determine under which conditions query expansion should occur.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestRelevanceFilterSpec`

- Relevance filtering specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestRelevanceFilterSpecRelevanceThresholdSpec`

- Specification for relevance filtering on a specific sub-search.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestRelevanceScoreSpec`

- The specification for returning the document relevance score.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestSearchAddonSpec`

- SearchAddonSpec is used to disable add-ons for search as per new repricing model. By default if the SearchAddonSpec is not specified, we consider that the customer wants to enable them wherever applicable.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestSearchAsYouTypeSpec`

- Specification for search as you type in search requests.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestSearchAsYouTypeSpecField`

- A schema field to be used for Search As You Type scoring on this request. Overrides any data-store-level Search As You Type field configuration for the duration of the request.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestSessionSpec`

- Session specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchRequestSpellCorrectionSpec`

- The specification for query spell correction.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponse`

- Response message for SearchService.Search method.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseFacet`

- A facet result.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseFacetFacetValue`

- A facet value which contains value names and their count.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfo`

- Information describing what natural language understanding was done on the input query.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilter`

- The filters that were extracted from the input query represented in a structured form.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterAndExpression`

- Logical `And` operator.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression`

- The expression denoting the filter that was extracted from the input query.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterGeolocationConstraint`

- Constraint of a geolocation field. Name of the geolocation field as defined in the schema.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterNumberConstraint`

- Constraint expression of a number field. Example: price < 100.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterOrExpression`

- Logical `Or` operator.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterStringConstraint`

- Constraint expression of a string field.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseQueryExpansionInfo`

- Information describing query expansion including whether expansion has occurred.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSearchResult`

- Represents the search results.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSearchResultRankSignals`

- A set of ranking signals.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSearchResultRankSignalsCustomSignal`

- Custom clearbox signal represented by name and value pair.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSearchResultRetrievalSignals`

- Contains a set of signals used by the relevance filter.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSessionInfo`

- Information about the session.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSummary`

- Summary of the top N search results specified by the summary spec.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSummaryCitation`

- Citation info for a segment.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSummaryCitationMetadata`

- Citation metadata.
- Version: v1

### Shape of `GoogleCloudDiscoveryengineV1FirestoreSource`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "collectionId": "string",
  "databaseId": "string",
  "gcsStagingDir": "string",
  "projectId": "string"
}
```

### Example `GoogleCloudDiscoveryengineV1FirestoreSource` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `COLLECTION_ID`; replace it with your value.

```json
{
  "collectionId": "COLLECTION_ID",
  "databaseId": "DATABASE_ID",
  "gcsStagingDir": "",
  "projectId": ""
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1FirestoreSource` fields

| Field | Type | Description |
|---|---|---|
| `collectionId` | string | Required. The Firestore collection (or entity) to copy the data from with a length limit of 1,500 characters. |
| `databaseId` | string | Required. The Firestore database to copy the data from with a length limit of 256 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the Firestore export to a specific Cloud Storage directory. Ensure that the Firestore service account has the necessary Cloud Storage Admin permissions to access the specified Cloud Storage directory. |
| `projectId` | string | The project ID that the Firestore source is in (corrected from the `FirestoreSource` schema of the Discovery document, which says Cloud SQL; see Notes) with a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |

### `GoogleCloudDiscoveryengineV1GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | The schema to use when parsing the data from the source. Supported values for document imports: \* `document` (default): One JSON Document per line. Each document must have a valid Document.id. \* `content`: Unstructured data (e.g. PDF, HTML). Each file matched by `input_uris` becomes a document, with the ID set to the first 128 bits of SHA256(URI) encoded as a hex string. \* `custom`: One custom data JSON per row in arbitrary format that conforms to the defined Schema of the data store. This can only be used by the GENERIC Data Store vertical. \* `csv`: A CSV file with header conforming to the defined Schema of the data store. Each entry after the header is imported as a Document. This can only be used by the GENERIC Data Store vertical. Supported values for user event imports: \* `user_event` (default): One JSON UserEvent per line. |
| `inputUris` | `array<string>` | Required. Cloud Storage URIs to input files. Each URI can be up to 2000 characters long. URIs can match the full object path (for example, `gs://bucket/directory/object.json`) or a pattern matching one or more files, such as `gs://bucket/directory/*.json`. A request can contain at most 100 files (or 100,000 files if `data_schema` is `content`). Each file can be up to 2 GB (or 100 MB if `data_schema` is `content`). |

### `GoogleCloudDiscoveryengineV1GroundingFact` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, string>` | Attributes associated with the fact. Common attributes include `source` (indicating where the fact was sourced from), `author` (indicating the author of the fact), and so on. |
| `factText` | string | Text content of the fact. Can be at most 10K characters long. |

### `GoogleCloudDiscoveryengineV1HealthcareFhirConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableConfigurableSchema` | boolean | Whether to enable configurable schema for `HEALTHCARE_FHIR` vertical. If set to `true`, the predefined healthcare fhir schema can be extended for more customized searching and filtering. |
| `enableStaticIndexingForBatchIngestion` | boolean | Whether to enable static indexing for `HEALTHCARE_FHIR` batch ingestion. If set to `true`, the batch ingestion will be processed in a static indexing mode which is slower but more capable of handling larger volume. |
| `initialFilterGroups` | `array<string>` | Optional. Names of the Group resources to use as a basis for the initial patient filter, in format `projects/{project_id}/locations/{location_id}/datasets/{dataset_id}/fhirStores/{fhir_store_id}/fhir/Group/{group_id}`. The filter group must be a FHIR resource name of type Group, and the filter will be constructed from the direct members of the group which are Patient resources. |

### `GoogleCloudDiscoveryengineV1IdentityMappingEntry` fields

| Field | Type | Description |
|---|---|---|
| `externalIdentity` | string | Required. Identity outside the customer identity provider. The length limit of external identity will be of 100 characters. |
| `externalIdentityName` | string | Optional. The name of the external identity. |
| `groupId` | string | Group identifier. For Google Workspace user account, group_id should be the google workspace group email. For non-google identity provider, group_id is the mapped group identifier configured during the workforcepool config. |
| `userId` | string | User identifier. For Google Workspace user account, user_id should be the google workspace user email. For non-google identity provider, user_id is the mapped user identifier configured during the workforcepool config. |

### `GoogleCloudDiscoveryengineV1IdentityMappingEntryOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `failureCount` | string (int64) | The number of IdentityMappingEntries that failed to be processed. |
| `successCount` | string (int64) | The number of IdentityMappingEntries that were successfully processed. |
| `totalCount` | string (int64) | The total number of IdentityMappingEntries that were processed. |

### `GoogleCloudDiscoveryengineV1IdentityMappingStore` fields

| Field | Type | Description |
|---|---|---|
| `cmekConfig` | GoogleCloudDiscoveryengineV1CmekConfig | Output only. CMEK-related information for the Identity Mapping Store. |
| `kmsKeyName` | string | Input only. The KMS key to be used to protect this Identity Mapping Store at creation time. Must be set for requests that need to comply with CMEK Org Policy protections. If this field is set and processed successfully, the Identity Mapping Store will be protected by the KMS key, as indicated in the cmek_config field. |
| `name` | string | Immutable. The full resource name of the identity mapping store. Format: `projects/{project}/locations/{location}/identityMappingStores/{identity_mapping_store}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1IdentityScheduleConfig` fields

| Field | Type | Description |
|---|---|---|
| `nextSyncTime` | GoogleTypeDateTime | Optional. The UTC time when the next data sync is expected to start for the Data Connector. Customers are only able to specify the hour and minute to schedule the data sync. This is utilized when the data connector has a refresh interval greater than 1 day. |
| `refreshInterval` | string (google-duration) | Optional. The refresh interval to sync the Access Control List information for the documents ingested by this connector. If not set, the access control list will be refreshed at the default interval of 30 minutes. The identity refresh interval can be at least 30 minutes and at most 7 days. |

### `GoogleCloudDiscoveryengineV1IdpConfig` fields

| Field | Type | Description |
|---|---|---|
| `externalIdpConfig` | GoogleCloudDiscoveryengineV1IdpConfigExternalIdpConfig | External Identity provider config. |
| `idpType` | string enum | Identity provider type configured. Values: `IDP_TYPE_UNSPECIFIED`, `GSUITE`, `THIRD_PARTY`. |

### `GoogleCloudDiscoveryengineV1IdpConfigExternalIdpConfig` fields

| Field | Type | Description |
|---|---|---|
| `workforcePoolName` | string | Workforce pool name. Example: "locations/global/workforcePools/pool_id" |

### `GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of CompletionSuggestions that failed to be imported. |
| `successCount` | string (int64) | Count of CompletionSuggestions successfully imported. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudDiscoveryengineV1BigQuerySource | BigQuery input source. |
| `errorConfig` | GoogleCloudDiscoveryengineV1ImportErrorConfig | The desired location of errors incurred during the Import. |
| `gcsSource` | GoogleCloudDiscoveryengineV1GcsSource | Cloud Storage location for the input content. |
| `inlineSource` | GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsRequestInlineSource | The Inline source for suggestion entries. |

### `GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `suggestions` | `array<GoogleCloudDiscoveryengineV1CompletionSuggestion>` | Required. A list of all completion suggestions to import (corrected from the Discovery document, which says denylist entries; see Notes). Max of 1000 items. |

### `GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1ImportErrorConfig | The desired location of errors incurred during the Import. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudDiscoveryengineV1ImportDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `successCount` | string (int64) | Count of entries that were processed successfully. |
| `totalCount` | string (int64) | Total count of entries that were processed. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1ImportDocumentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `alloyDbSource` | GoogleCloudDiscoveryengineV1AlloyDbSource | AlloyDB input source. |
| `autoGenerateIds` | boolean | Whether to automatically generate IDs for the documents if absent. If set to `true`, Document.ids are automatically generated based on the hash of the payload, where IDs may not be consistent during multiple imports. In which case ReconciliationMode.FULL is highly recommended to avoid duplicate contents (`FULL` may delete existing documents that are not in the source location, so use it only when the source holds every document you want to keep; see Notes). If unset or set to `false`, Document.ids have to be specified using id_field, otherwise, documents without IDs fail to be imported. Supported data sources: \* GcsSource. GcsSource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* BigQuerySource. BigQuerySource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* SpannerSource. \* CloudSqlSource. \* FirestoreSource. \* BigtableSource. |
| `bigquerySource` | GoogleCloudDiscoveryengineV1BigQuerySource | BigQuery input source. |
| `bigtableSource` | GoogleCloudDiscoveryengineV1BigtableSource | Cloud Bigtable input source. |
| `cloudSqlSource` | GoogleCloudDiscoveryengineV1CloudSqlSource | Cloud SQL input source. |
| `errorConfig` | GoogleCloudDiscoveryengineV1ImportErrorConfig | The desired location of errors incurred during the Import. |
| `fhirStoreSource` | GoogleCloudDiscoveryengineV1FhirStoreSource | FhirStore input source. |
| `firestoreSource` | GoogleCloudDiscoveryengineV1FirestoreSource | Firestore input source. |
| `forceRefreshContent` | boolean | Optional. Whether to force refresh the unstructured content of the documents. If set to `true`, the content part of the documents will be refreshed regardless of the update status of the referencing content. |
| `gcsSource` | GoogleCloudDiscoveryengineV1GcsSource | Cloud Storage location for the input content. |
| `idField` | string | The field indicates the ID field or column to be used as unique IDs of the documents. For GcsSource it is the key of the JSON field. For instance, `my_id` for JSON `{"my_id": "some_uuid"}`. For others, it may be the column name of the table where the unique ids are stored. The values of the JSON field or the table column are used as the Document.ids. The JSON field or the table column must be of string type, and the values must be set as valid strings conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) with 1-63 characters. Otherwise, documents without valid IDs fail to be imported. Only set this field when auto_generate_ids is unset or set as `false`. Otherwise, an INVALID_ARGUMENT error is thrown. If it is unset, a default value `_id` is used when importing from the allowed data sources. Supported data sources: \* GcsSource. GcsSource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* BigQuerySource. BigQuerySource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* SpannerSource. \* CloudSqlSource. \* BigtableSource. |
| `inlineSource` | GoogleCloudDiscoveryengineV1ImportDocumentsRequestInlineSource | The Inline source for the input content for documents. |
| `reconciliationMode` | string enum | The mode of reconciliation between existing documents and the documents to be imported. Defaults to ReconciliationMode.INCREMENTAL. (`INCREMENTAL` inserts new documents or updates existing ones; `FULL` replaces the entire document dataset and may delete existing documents that are not in the source location; from the enum descriptions, see Notes.) Values: `RECONCILIATION_MODE_UNSPECIFIED`, `INCREMENTAL`, `FULL`. `RECONCILIATION_MODE_UNSPECIFIED` defaults to `INCREMENTAL`. |
| `spannerSource` | GoogleCloudDiscoveryengineV1SpannerSource | Spanner input source. |
| `updateMask` | string (google-fieldmask) | Indicates which fields in the provided imported documents to update. If not set, the default is to update all fields. |

### `GoogleCloudDiscoveryengineV1ImportDocumentsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDiscoveryengineV1Document>` | Required. A list of documents to update/create. Each document must have a valid Document.id. Recommended max of 100 items. |

### `GoogleCloudDiscoveryengineV1ImportDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1ImportErrorConfig | Echoes the destination for the complete errors in the request if set. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudDiscoveryengineV1ImportErrorConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Cloud Storage prefix for import errors. This must be an empty, existing Cloud Storage directory. Import errors are written to sharded files in this directory, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudDiscoveryengineV1ImportIdentityMappingsRequest` fields

| Field | Type | Description |
|---|---|---|
| `inlineSource` | GoogleCloudDiscoveryengineV1ImportIdentityMappingsRequestInlineSource | The inline source to import identity mapping entries from. |

### `GoogleCloudDiscoveryengineV1ImportIdentityMappingsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingEntries` | `array<GoogleCloudDiscoveryengineV1IdentityMappingEntry>` | A maximum of 10000 entries can be imported at one time |

### `GoogleCloudDiscoveryengineV1ImportIdentityMappingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudDiscoveryengineV1ImportSuggestionDenyListEntriesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1ImportSuggestionDenyListEntriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GoogleCloudDiscoveryengineV1GcsSource | Cloud Storage location for the input content. Only 1 file can be specified that contains all entries to import. Supported values `gcsSource.dataSchema` (corrected from `gcs_source.schema`; see Notes) for autocomplete suggestion deny list entry imports: \* `suggestion_deny_list` (default): One JSON \[SuggestionDenyListEntry\] per line. |
| `inlineSource` | GoogleCloudDiscoveryengineV1ImportSuggestionDenyListEntriesRequestInlineSource | The Inline source for the input content for suggestion deny list entries. |

### `GoogleCloudDiscoveryengineV1ImportSuggestionDenyListEntriesRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<GoogleCloudDiscoveryengineV1SuggestionDenyListEntry>` | Required. A list of all denylist entries to import. Max of 1000 items. |

### `GoogleCloudDiscoveryengineV1ImportSuggestionDenyListEntriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `failedEntriesCount` | string (int64) | Count of deny list entries that failed to be imported. |
| `importedEntriesCount` | string (int64) | Count of deny list entries successfully imported. |

### `GoogleCloudDiscoveryengineV1ImportUserEventsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `successCount` | string (int64) | Count of entries that were processed successfully. |
| `updateTime` | string (google-datetime) | Output only. Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1ImportUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudDiscoveryengineV1BigQuerySource | BigQuery input source. |
| `errorConfig` | GoogleCloudDiscoveryengineV1ImportErrorConfig | The desired location of errors incurred during the Import. Cannot be set for inline user event imports. |
| `gcsSource` | GoogleCloudDiscoveryengineV1GcsSource | Cloud Storage location for the input content. |
| `inlineSource` | GoogleCloudDiscoveryengineV1ImportUserEventsRequestInlineSource | The Inline source for the input content for UserEvents. |

### `GoogleCloudDiscoveryengineV1ImportUserEventsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `userEvents` | `array<GoogleCloudDiscoveryengineV1UserEvent>` | Required. A list of user events to import. Recommended max of 10k items. |

### `GoogleCloudDiscoveryengineV1ImportUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1ImportErrorConfig | Echoes the destination for the complete errors if this field was set in the request. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `joinedEventsCount` | string (int64) | Count of user events imported with complete existing Documents. |
| `unjoinedEventsCount` | string (int64) | Count of user events imported, but with Document information not found in the existing Branch. |

### `GoogleCloudDiscoveryengineV1Interval` fields

| Field | Type | Description |
|---|---|---|
| `exclusiveMaximum` | number (double) | Exclusive upper bound. |
| `exclusiveMinimum` | number (double) | Exclusive lower bound. |
| `maximum` | number (double) | Inclusive upper bound. |
| `minimum` | number (double) | Inclusive lower bound. |

### `GoogleCloudDiscoveryengineV1LicenseConfig` fields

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

### `GoogleCloudDiscoveryengineV1LicenseConfigUsageStats` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfig` | string | Required. The LicenseConfig name. |
| `usedLicenseCount` | string (int64) | Required. The number of licenses used. |

### `GoogleCloudDiscoveryengineV1ListAssistantsResponse` fields

| Field | Type | Description |
|---|---|---|
| `assistants` | `array<GoogleCloudDiscoveryengineV1Assistant>` | All the customer's Assistants. |
| `nextPageToken` | string | A token that can be sent as ListAssistantsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1ListCmekConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `cmekConfigs` | `array<GoogleCloudDiscoveryengineV1CmekConfig>` | All the customer's CmekConfigs. |

### `GoogleCloudDiscoveryengineV1ListControlsResponse` fields

| Field | Type | Description |
|---|---|---|
| `controls` | `array<GoogleCloudDiscoveryengineV1Control>` | All the Controls for a given data store. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudDiscoveryengineV1ListConversationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `conversations` | `array<GoogleCloudDiscoveryengineV1Conversation>` | All the Conversations for a given data store. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudDiscoveryengineV1ListCustomModelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `models` | `array<GoogleCloudDiscoveryengineV1CustomTuningModel>` | List of custom tuning models. |

### `GoogleCloudDiscoveryengineV1ListDataStoresResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataStores` | `array<GoogleCloudDiscoveryengineV1DataStore>` | All the customer's DataStores. |
| `nextPageToken` | string | A token that can be sent as ListDataStoresRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1ListDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDiscoveryengineV1Document>` | The Documents. |
| `nextPageToken` | string | A token that can be sent as ListDocumentsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1ListEnginesResponse` fields

| Field | Type | Description |
|---|---|---|
| `engines` | `array<GoogleCloudDiscoveryengineV1Engine>` | All the customer's Engines. |
| `nextPageToken` | string | Not supported. |

### `GoogleCloudDiscoveryengineV1ListIdentityMappingStoresResponse` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingStores` | `array<GoogleCloudDiscoveryengineV1IdentityMappingStore>` | The Identity Mapping Stores. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1ListIdentityMappingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingEntries` | `array<GoogleCloudDiscoveryengineV1IdentityMappingEntry>` | The Identity Mapping Entries. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1ListLicenseConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfigs` | `array<GoogleCloudDiscoveryengineV1LicenseConfig>` | All the customer's LicenseConfigs. |
| `nextPageToken` | string | Not supported. |

### `GoogleCloudDiscoveryengineV1ListLicenseConfigsUsageStatsResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfigUsageStats` | `array<GoogleCloudDiscoveryengineV1LicenseConfigUsageStats>` | All the customer's LicenseConfigUsageStats. |

### `GoogleCloudDiscoveryengineV1ListSchemasResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListSchemasRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `schemas` | `array<GoogleCloudDiscoveryengineV1Schema>` | The Schemas. |

### `GoogleCloudDiscoveryengineV1ListServingConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |
| `servingConfigs` | `array<GoogleCloudDiscoveryengineV1ServingConfig>` | All the ServingConfigs for a given dataStore. |

### `GoogleCloudDiscoveryengineV1ListSessionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |
| `sessions` | `array<GoogleCloudDiscoveryengineV1Session>` | All the Sessions for a given data store. |

### `GoogleCloudDiscoveryengineV1ListTargetSitesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `targetSites` | `array<GoogleCloudDiscoveryengineV1TargetSite>` | List of TargetSites. |
| `totalSize` | integer (int32) | The total number of items matching the request. This will always be populated in the response. |

### `GoogleCloudDiscoveryengineV1ListUserLicensesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `userLicenses` | `array<GoogleCloudDiscoveryengineV1UserLicense>` | All the customer's UserLicenses. |

### `GoogleCloudDiscoveryengineV1MediaInfo` fields

| Field | Type | Description |
|---|---|---|
| `mediaProgressDuration` | string (google-duration) | The media progress time in seconds, if applicable. For example, if the end user has finished 90 seconds of a playback video, then MediaInfo.media_progress_duration.seconds should be set to 90 (in REST JSON, `"mediaProgressDuration": "90s"`; see Notes). |
| `mediaProgressPercentage` | number (float) | Media progress should be computed using only the media_progress_duration relative to the media total length. This value must be between `[0, 1.0]` inclusive. If this is not a playback or the progress cannot be computed (e.g. ongoing livestream), this field should be unset. |

### `GoogleCloudDiscoveryengineV1NaturalLanguageQueryUnderstandingConfig` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Mode of Natural Language Query Understanding. If this field is unset, the behavior defaults to NaturalLanguageQueryUnderstandingConfig.Mode.DISABLED. Values: `MODE_UNSPECIFIED`, `DISABLED`, `ENABLED`. |

### `GoogleCloudDiscoveryengineV1ObservabilityConfig` fields

| Field | Type | Description |
|---|---|---|
| `observabilityEnabled` | boolean | Optional. Enables observability. If `false`, all other flags are ignored. |
| `sensitiveLoggingEnabled` | boolean | Optional. Enables sensitive logging. Sensitive logging includes customer core content (e.g. prompts, responses). If `false`, will sanitize all sensitive fields. |

### `GoogleCloudDiscoveryengineV1PageInfo` fields

| Field | Type | Description |
|---|---|---|
| `pageCategory` | string | The most specific category associated with a category page. To represent full path of category, use '>' sign to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). Category pages include special pages such as sales or promotions. For instance, a special sale page may have the category hierarchy: `"pageCategory" : "Sales > 2017 Black Friday Deals"`. Required for `view-category-page` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `pageviewId` | string | A unique ID of a web page view. This should be kept the same for all user events triggered from the same pageview. For example, an item detail page view could trigger multiple events as the user is browsing the page. The `pageview_id` property should be kept the same for all these events so that they can be grouped together properly. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. |
| `referrerUri` | string | The referrer URL of the current page. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. However, some browser privacy restrictions may cause this field to be empty. |
| `uri` | string | Complete URL (window.location.href) of the user's current page. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. Maximum length 5,000 characters. |

### `GoogleCloudDiscoveryengineV1PanelInfo` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The display name of the panel. |
| `documents` | `array<GoogleCloudDiscoveryengineV1DocumentInfo>` | Optional. The document IDs associated with this panel. |
| `panelId` | string | Required. The panel ID. |
| `panelPosition` | integer (int32) | The ordered position of the panel, if shown to the user with other panels. If set, then total_panels must also be set. |
| `totalPanels` | integer (int32) | The total number of panels, including this one, shown to the user. Must be set if panel_position is set. |

### `GoogleCloudDiscoveryengineV1Principal` fields

| Field | Type | Description |
|---|---|---|
| `externalEntityId` | string | For 3P application identities which are not present in the customer identity provider. |
| `groupId` | string | Group identifier. For Google Workspace user account, group_id should be the google workspace group email. For non-google identity provider user account, group_id is the mapped group identifier configured during the workforcepool config. |
| `userId` | string | User identifier. For Google Workspace user account, user_id should be the google workspace user email. For non-google identity provider user account, user_id is the mapped user identifier configured during the workforcepool config. |

### `GoogleCloudDiscoveryengineV1Project` fields

| Field | Type | Description |
|---|---|---|
| `configurableBillingStatus` | GoogleCloudDiscoveryengineV1ProjectConfigurableBillingStatus | Output only. The current status of the project's configurable billing. |
| `createTime` | string (google-datetime) | Output only. The timestamp when this project is created. |
| `customerProvidedConfig` | GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfig | Optional. Customer provided configurations. |
| `experienceState` | string enum | Output only. The current experience state of the project. Values: `EXPERIENCE_STATE_UNSPECIFIED`, `SOBI_ONLY`, `LEGACY_ONLY`, `LEGACY_AND_SOBI`. |
| `name` | string | Output only. Full resource name of the project, for example `projects/{project}`. Note that when making requests, project number and project id are both acceptable, but the server will always respond in project number. |
| `provisionCompletionTime` | string (google-datetime) | Output only. The timestamp when this project is successfully provisioned. Empty value means this project is still provisioning and is not ready for use. |
| `serviceTermsMap` | `map<string, GoogleCloudDiscoveryengineV1ProjectServiceTerms>` | Output only. A map of terms of services. The key is the `id` of ServiceTerms. |

### `GoogleCloudDiscoveryengineV1ProjectConfigurableBillingStatus` fields

| Field | Type | Description |
|---|---|---|
| `agentSearchTokenSubscriptionStatuses` | `array<GoogleCloudDiscoveryengineV1ProjectConfigurableBillingStatusAgentSearchTokenSubscriptionStatus>` | Output only. Per-model Agent Search TPM subscription status. |
| `effectiveIndexingCoreThreshold` | string (int64) | Optional. The currently effective Indexing Core threshold. This is the threshold against which Indexing Core usage is compared for overage calculations. |
| `effectiveSearchQpmThreshold` | string (int64) | Optional. The currently effective Search QPM threshold in queries per minute. This is the threshold against which QPM usage is compared for overage calculations. |
| `indexingCoreThresholdNextUpdateTime` | string (google-datetime) | Output only. The earliest next update time for the indexing core subscription threshold. This is based on the next_update_time returned by the underlying Cloud Billing Subscription V3 API. This field is populated only if an update indexing core subscription threshold request is succeeded. |
| `searchQpmThresholdNextUpdateTime` | string (google-datetime) | Output only. The earliest next update time for the search QPM subscription threshold. This is based on the next_update_time returned by the underlying Cloud Billing Subscription V3 API. This field is populated only if an update QPM subscription threshold request is succeeded. |
| `startTime` | string (google-datetime) | Optional. The start time of the currently active billing subscription. |
| `terminateTime` | string (google-datetime) | Output only. The latest terminate effective time of search qpm and indexing core subscriptions. |
| `updateType` | string enum | Output only. The type of update performed in this operation. This field is populated in the response of UpdateProject. Values: `UPDATE_TYPE_UNSPECIFIED`, `CREATE`, `DELETE`, `SCALE_UP`, `SCALE_DOWN`. |

### `GoogleCloudDiscoveryengineV1ProjectConfigurableBillingStatusAgentSearchTokenSubscriptionStatus` fields

| Field | Type | Description |
|---|---|---|
| `effectiveTpmThreshold` | string (int64) | Output only. The currently effective TPM threshold. Reflects scale-up immediately and scale-down at the next billing cycle, matching `effective_search_qpm_threshold` semantics. |
| `modelVersion` | string | Output only. The Gemini model version this status corresponds to. Matches CoreSubscription.AgentSearchTokenSubscription.model_version (a stable Gemini model version from the Gemini Enterprise Agent Platform model-versions registry; see https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions#gemini-models). |
| `startTime` | string (google-datetime) | Output only. When this (project, model_version) Agent Search TPM subscription was first activated. Set once on first activation of this model version and never moved by subsequent threshold updates; on termination + re-activation a new value is recorded. Does NOT move the whole-relationship `start_time` on the enclosing ConfigurableBillingStatus, which continues to represent the first activation of the overall customer-configurable-pricing relationship. |
| `terminateTime` | string (google-datetime) | Output only. If set, the scheduled effective time at which this (project, model_version) Agent Search TPM subscription will terminate. Populated when the customer removes this entry from `core_subscription.agent_search_token_subscriptions[*]`. Does NOT move the whole-relationship `terminate_time` on the enclosing ConfigurableBillingStatus, which is populated only when the entire customer-configurable-pricing relationship is being torn down. |
| `tpmThresholdNextUpdateTime` | string (google-datetime) | Output only. The earliest next update time for the TPM subscription threshold for this (project, model_version). Populated only after a successful update. |
| `updateType` | string enum | Output only. The type of the most recent update to this (project, model_version) subscription, as performed by the most recent UpdateProject call. `UPDATE_TYPE_UNSPECIFIED` indicates this model_version was not touched by the most recent UpdateProject (its `effective_tpm_threshold` reflects an earlier update). The whole-relationship `update_type` on the enclosing ConfigurableBillingStatus continues to summarize the direction of the most recent update across all surfaces in the project (QPM, IndexingCore, and Agent Search TPM together). Values: `UPDATE_TYPE_UNSPECIFIED`, `CREATE`, `DELETE`, `SCALE_UP`, `SCALE_DOWN`. |

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfig` fields

| Field | Type | Description |
|---|---|---|
| `notebooklmConfig` | GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfig | Optional. Configuration for NotebookLM settings. |
| `resourceAccessControlConfig` | GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigResourceAccessControlConfig | Optional. Resource-level access control config for Gemini Enterprise users. |

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataProtectionPolicy` | GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicy | Optional. Specifies the data protection policy for NotebookLM. |
| `modelArmorConfig` | GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfigModelArmorConfig | Model Armor configuration to be used for sanitizing user prompts and LLM responses. |
| `observabilityConfig` | GoogleCloudDiscoveryengineV1ObservabilityConfig | Optional. Observability config for NotebookLM. |
| `optOutNotebookSharing` | boolean | Optional. Whether to disable the notebook sharing feature for the project. Default to false if not specified. |

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `sensitiveDataProtectionPolicy` | GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicySensitiveDataProtectionPolicy | Optional. The sensitive data protection policy. |

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicySensitiveDataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `policy` | string | Optional. The Sensitive Data Protection policy resource name. |

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigNotebooklmConfigModelArmorConfig` fields

| Field | Type | Description |
|---|---|---|
| `responseTemplate` | string | Optional. The resource name of the Model Armor Template for sanitizing LLM responses. Format: projects/{project}/locations/{location}/templates/{template_id} If not specified, no sanitization will be applied to the LLM response. |
| `userPromptTemplate` | string | Optional. The resource name of the Model Armor Template for sanitizing user prompts. Format: projects/{project}/locations/{location}/templates/{template_id} If not specified, no sanitization will be applied to the user prompt. |

### `GoogleCloudDiscoveryengineV1ProjectCustomerProvidedConfigResourceAccessControlConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataStoreAccessControlEnabled` | boolean | Optional. If `true`, the data stores and data connectors shown to Gemini Enterprise users are filtered to those the user has the required resource-level `.get` IAM permission on. |

### `GoogleCloudDiscoveryengineV1ProjectServiceTerms` fields

| Field | Type | Description |
|---|---|---|
| `acceptTime` | string (google-datetime) | The last time when the project agreed to the terms of service. |
| `declineTime` | string (google-datetime) | The last time when the project declined or revoked the agreement to terms of service. |
| `id` | string | The unique identifier of this terms of service. Available terms: \* `GA_DATA_USE_TERMS`: Terms for data use (https://cloud.google.com/retail/data-use-terms). When using this as `id`, the acceptable version to provide is `2022-11-23`. |
| `state` | string enum | Whether the project has accepted/rejected the service terms or it is still pending. Values: `STATE_UNSPECIFIED`, `TERMS_ACCEPTED`, `TERMS_PENDING`, `TERMS_DECLINED`. |
| `version` | string | The version string of the terms of service. For acceptable values, see the comments for id above. |

### `GoogleCloudDiscoveryengineV1ProvisionProjectRequest` fields

| Field | Type | Description |
|---|---|---|
| `acceptDataUseTerms` | boolean | Required. Set to `true` to specify that caller has read and would like to give consent to the Terms for data use (https://cloud.google.com/retail/data-use-terms). |
| `dataUseTermsVersion` | string | Required. The version of the Terms for data use (https://cloud.google.com/retail/data-use-terms) that caller has read and would like to give consent to. Acceptable version is `2022-11-23`, and this may change over time. |
| `idpConfig` | GoogleCloudDiscoveryengineV1IdpConfig | Optional. The identity provider for this location. When provided, the location's AclConfig is set from it as part of provisioning. |
| `preProvisionMode` | boolean | Optional. Runs only the common project-level pre-provisioning steps (agent identity pools, project-scoped extension bindings, App Hub registry, and Sobi agent default identity) without reading or writing the Customer, Collection, or UserStore tables, CapabilityConfig, tenant project, default engine, or trial licenses when `true`. Assumes no customer exists yet unless `provision_intent` is `PROVISION_INTENT_AGENT_INFRA`, which also runs when a Customer row already exists and ensures the project's `AGENT_MANAGEMENT` `CapabilityConfig`, service agents, and Sobi default Model Armor template. Customer-level or non-SOBI fields (`accept_data_use_terms`, `data_use_terms_version`, `saas_params`, `idp_config`, and `PROVISION_INTENT_LEGACY`) are rejected with `INVALID_ARGUMENT`, and the returned completed `Operation` has an empty response. |
| `provisionIntent` | string enum | Optional. The caller states whether the provisioning is for the new or the classic Gemini Enterprise experience. Values: `PROVISION_INTENT_UNSPECIFIED`, `PROVISION_INTENT_SOBI`, `PROVISION_INTENT_LEGACY`, `PROVISION_INTENT_AGENT_INFRA`. |
| `saasParams` | GoogleCloudDiscoveryengineV1ProvisionProjectRequestSaasParams | Optional. Parameters for Agentspace. |

### `GoogleCloudDiscoveryengineV1ProvisionProjectRequestSaasParams` fields

| Field | Type | Description |
|---|---|---|
| `acceptBizQos` | boolean | Optional. Set to `true` to specify that caller has read and would like to give consent to the \[Terms for Agent Space quality of service\]. |
| `isBiz` | boolean | Optional. Indicates if the current request is for Biz edition (= true) or not (= false). |

### `GoogleCloudDiscoveryengineV1PurgeCompletionSuggestionsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1PurgeCompletionSuggestionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `purgeSucceeded` | boolean | Whether the completion suggestions were successfully purged. |

### `GoogleCloudDiscoveryengineV1PurgeDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `ignoredCount` | string (int64) | Count of entries that were ignored as entries were not found. |
| `successCount` | string (int64) | Count of entries that were deleted successfully. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1PurgeDocumentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1PurgeErrorConfig | The desired location of errors incurred during the purge. |
| `filter` | string | Required. Filter matching documents to purge. Only currently supported value is `*` (all items). |
| `force` | boolean | Actually performs the purge. If `force` is set to false, return the expected purge count without deleting any documents. |
| `gcsSource` | GoogleCloudDiscoveryengineV1GcsSource | Cloud Storage location for the input content. Supported `data_schema`: \* `document_id`: One valid Document.id per line. |
| `inlineSource` | GoogleCloudDiscoveryengineV1PurgeDocumentsRequestInlineSource | Inline source for the input content for purge. |

### `GoogleCloudDiscoveryengineV1PurgeDocumentsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<string>` | Required. A list of full resource name of documents to purge. In the format `projects/*/locations/*/collections/*/dataStores/*/branches/*/documents/*`. Recommended max of 100 items. |

### `GoogleCloudDiscoveryengineV1PurgeDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The total count of documents purged as a result of the operation. |
| `purgeSample` | `array<string>` | A sample of document names that will be deleted. Only populated if `force` is set to false. A max of 100 names will be returned and the names are chosen at random. |

### `GoogleCloudDiscoveryengineV1PurgeErrorConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Cloud Storage prefix for purge errors. This must be an empty, existing Cloud Storage directory. Purge errors are written to sharded files in this directory, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudDiscoveryengineV1PurgeIdentityMappingsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Filter matching identity mappings to purge. The eligible field for filtering is: \* `update_time`: in ISO 8601 "zulu" format. \* `external_id` Examples: \* Deleting all identity mappings updated in a time range: `update_time > "2012-04-23T18:25:43.511Z" AND update_time < "2012-04-23T18:30:43.511Z"` \* Deleting all identity mappings for a given external_id: `external_id = "id1"` \* Deleting all identity mappings inside an identity mapping store: `*` The filtering fields are assumed to have an implicit AND. Should not be used with source. An error will be thrown, if both are provided. |
| `force` | boolean | Actually performs the purge. If `force` is set to false, return the expected purge count without deleting any identity mappings. This field is only supported for purge with filter. For input source this field is ignored and data will be purged regardless of the value of this field. |
| `inlineSource` | GoogleCloudDiscoveryengineV1PurgeIdentityMappingsRequestInlineSource | The inline source to purge identity mapping entries from. |

### `GoogleCloudDiscoveryengineV1PurgeIdentityMappingsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingEntries` | `array<GoogleCloudDiscoveryengineV1IdentityMappingEntry>` | A maximum of 10000 entries can be purged at one time |

### `GoogleCloudDiscoveryengineV1PurgeSuggestionDenyListEntriesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1PurgeSuggestionDenyListEntriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `purgeCount` | string (int64) | Number of suggestion deny list entries purged. |

### `GoogleCloudDiscoveryengineV1PurgeUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. The filter string to specify the events to be deleted with a length limit of 5,000 characters. The eligible fields for filtering are: \* `eventType`: Double quoted UserEvent.event_type string. \* `eventTime`: in ISO 8601 "zulu" format. \* `userPseudoId`: Double quoted string. Specifying this will delete all events associated with a visitor. \* `userId`: Double quoted string. Specifying this will delete all events associated with a user. Note: This API only supports purging a max range of 30 days. Examples: \* Deleting all events in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z"` \* Deleting specific eventType in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z" eventType = "search"` \* Deleting all events for a specific visitor in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z" userPseudoId = "visitor1024"` \* Deleting the past 30 days of events inside a DataStore: `*` The filtering fields are assumed to have an implicit AND. |
| `force` | boolean | The `force` field is currently not supported. Purge user event requests will permanently delete all purgeable events. Once the development is complete: If `force` is set to false, the method will return the expected purge count without deleting any user events. This field will default to false if not included in the request. (Today, `force: false` or an omitted `force` does not protect anything: the request permanently deletes every purgeable event that matches `filter`; the purge-count behavior described for `false` applies only once development is complete. See Notes.) |

### `GoogleCloudDiscoveryengineV1Query` fields

| Field | Type | Description |
|---|---|---|
| `queryId` | string | Output only. Unique Id for the query. |
| `text` | string | Plain text. |

### `GoogleCloudDiscoveryengineV1RankRequest` fields

| Field | Type | Description |
|---|---|---|
| `ignoreRecordDetailsInResponse` | boolean | If true, the response will contain only record ID and score. By default, it is false, the response will contain record details. |
| `model` | string | The identifier of the model to use. It is one of: \* `semantic-ranker-512@latest`: Semantic ranking model with maximum input token size 512. It is set to `semantic-ranker-512@latest` by default if unspecified (the ranking guide gives `semantic-ranker-default@latest` as the default; set `model` explicitly when you need a specific model; see Notes). |
| `query` | string | The query to use. |
| `records` | `array<GoogleCloudDiscoveryengineV1RankingRecord>` | Required. A list of records to rank. |
| `topN` | integer (int32) | The number of results to return. If this is unset or no bigger than zero, returns all results. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |

### `GoogleCloudDiscoveryengineV1RankResponse` fields

| Field | Type | Description |
|---|---|---|
| `records` | `array<GoogleCloudDiscoveryengineV1RankingRecord>` | A list of records sorted by descending score. |

### `GoogleCloudDiscoveryengineV1RankingRecord` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The content of the record. Empty by default. At least one of title or content should be set otherwise an INVALID_ARGUMENT error is thrown. |
| `id` | string | The unique ID to represent the record. |
| `score` | number (float) | The score of this record based on the given query and selected model. The score will be rounded to 4 decimal places. If the score is close to 0, it will be rounded to 0.00001 to avoid returning unset. |
| `title` | string | The title of the record. Empty by default. At least one of title or content should be set otherwise an INVALID_ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1RecommendRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Filter for restricting recommendation results with a length limit of 5,000 characters. Currently, only filter expressions on the `filter_tags` attribute is supported. Examples: \* `(filter_tags: ANY("Red", "Blue") OR filter_tags: ANY("Hot", "Cold"))` \* `(filter_tags: ANY("Red", "Blue")) AND NOT (filter_tags: ANY("Green"))` If `attributeFilteringSyntax` is set to true under the `params` field, then attribute-based expressions are expected instead of the above described tag-based syntax. Examples: \* (language: ANY("en", "es")) AND NOT (categories: ANY("Movie")) \* (available: true) AND (language: ANY("en", "es")) OR (categories: ANY("Movie")) If your filter blocks all results, the API returns generic (unfiltered) popular Documents (the `params` description of the same request says `strictFiltering` is true by default, which returns empty results instead; set `params.strictFiltering` explicitly to get the behavior you need; see Notes). If you only want results strictly matching the filters, set `strictFiltering` to `true` in RecommendRequest.params to receive empty results instead. Note that the API never returns Documents with `storageStatus` as `EXPIRED` or `DELETED` regardless of filter choices. |
| `pageSize` | integer (int32) | Maximum number of results to return. Set this property to the number of recommendation results needed. If zero, the service chooses a reasonable default. The maximum allowed value is 100. Values above 100 are set to 100. |
| `params` | `map<string, any>` | Additional domain specific parameters for the recommendations. Allowed values: \* `returnDocument`: Boolean. If set to `true`, the associated Document object is returned in RecommendResponse.RecommendationResult.document. \* `returnScore`: Boolean. If set to true, the recommendation score corresponding to each returned Document is set in RecommendResponse.RecommendationResult.metadata. The given score indicates the probability of a Document conversion given the user's context and history. \* `strictFiltering`: Boolean. True by default (the `filter` description of the same request implies the opposite when `params` is omitted, so the default is unconfirmed; set it explicitly, `true` for only matching results; see Notes). If set to `false`, the service returns generic (unfiltered) popular Documents instead of empty if your filter blocks all recommendation results. \* `diversityLevel`: String. Default empty. If set to be non-empty, then it needs to be one of: \* `no-diversity` \* `low-diversity` \* `medium-diversity` \* `high-diversity` \* `auto-diversity` This gives request-level control and adjusts recommendation results based on Document category. \* `attributeFilteringSyntax`: Boolean. False by default. If set to true, the `filter` field is interpreted according to the new, attribute-based syntax. |
| `userEvent` | GoogleCloudDiscoveryengineV1UserEvent | Required. Context about the user, what they are looking at and what action they took to trigger the Recommend request. Note that this user event detail won't be ingested to userEvent logs. Thus, a separate userEvent write request is required for event logging. Don't set UserEvent.user_pseudo_id or UserEvent.user_info.user_id to the same fixed ID for different users. If you are trying to receive non-personalized recommendations (not recommended; this can negatively impact model performance), instead set UserEvent.user_pseudo_id to a random unique ID and leave UserEvent.user_info.user_id unset. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Requirements for labels (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `validateOnly` | boolean | Use validate only mode for this recommendation query. If set to `true`, a fake model is used that returns arbitrary Document IDs. Note that the validate only mode should only be used for testing the API, or if the model is not ready. |

### `GoogleCloudDiscoveryengineV1RecommendResponse` fields

| Field | Type | Description |
|---|---|---|
| `attributionToken` | string | A unique attribution token. This should be included in the UserEvent logs resulting from this recommendation, which enables accurate attribution of recommendation model performance. |
| `missingIds` | `array<string>` | IDs of documents in the request that were missing from the default Branch associated with the requested ServingConfig. |
| `results` | `array<GoogleCloudDiscoveryengineV1RecommendResponseRecommendationResult>` | A list of recommended Documents. The order represents the ranking (from the most relevant Document to the least). |
| `validateOnly` | boolean | True if RecommendRequest.validate_only was set. |

### `GoogleCloudDiscoveryengineV1RecommendResponseRecommendationResult` fields

| Field | Type | Description |
|---|---|---|
| `document` | GoogleCloudDiscoveryengineV1Document | Set if `returnDocument` is set to true in RecommendRequest.params. |
| `id` | string | Resource ID of the recommended Document. |
| `metadata` | `map<string, any>` | Additional Document metadata or annotations. Possible values: \* `score`: Recommendation score in double value. Is set if `returnScore` is set to true in RecommendRequest.params. |

### `GoogleCloudDiscoveryengineV1RecrawlUrisRequest` fields

| Field | Type | Description |
|---|---|---|
| `siteCredential` | string | Optional. Credential id to use for crawling. |
| `uris` | `array<string>` | Required. List of URIs to crawl. At most 10K URIs are supported, otherwise an INVALID_ARGUMENT error is thrown. Each URI should match at least one TargetSite in `site_search_engine`. |

### `GoogleCloudDiscoveryengineV1Reply` fields

| Field | Type | Description |
|---|---|---|
| `summary` | GoogleCloudDiscoveryengineV1SearchResponseSummary | Summary based on search results. |

### `GoogleCloudDiscoveryengineV1RetractLicenseConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `fullRetract` | boolean | Optional. If set to true, retract the entire license config. Otherwise, retract the specified license count. |
| `licenseConfig` | string | Required. Full resource name of LicenseConfig. Format: `projects/{project}/locations/{location}/licenseConfigs/{license_config_id}`. |
| `licenseCount` | string (int64) | Optional. The number of licenses to retract. Only used when full_retract is false. |

### `GoogleCloudDiscoveryengineV1RetractLicenseConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfig` | GoogleCloudDiscoveryengineV1LicenseConfig | The updated LicenseConfig. |

### `GoogleCloudDiscoveryengineV1SafetyRating` fields

| Field | Type | Description |
|---|---|---|
| `blocked` | boolean | Output only. Indicates whether the content was filtered out because of this rating. |
| `category` | string enum | Output only. Harm category. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY`. |
| `probability` | string enum | Output only. Harm probability levels in the content. Values: `HARM_PROBABILITY_UNSPECIFIED`, `NEGLIGIBLE`, `LOW`, `MEDIUM`, `HIGH`. |
| `probabilityScore` | number (float) | Output only. Harm probability score. |
| `severity` | string enum | Output only. Harm severity levels in the content. Values: `HARM_SEVERITY_UNSPECIFIED`, `HARM_SEVERITY_NEGLIGIBLE`, `HARM_SEVERITY_LOW`, `HARM_SEVERITY_MEDIUM`, `HARM_SEVERITY_HIGH`. |
| `severityScore` | number (float) | Output only. Harm severity score. |

### `GoogleCloudDiscoveryengineV1Schema` fields

| Field | Type | Description |
|---|---|---|
| `jsonSchema` | string | The JSON representation of the schema. |
| `name` | string | Immutable. The full resource name of the schema, in the format of `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/schemas/{schema}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `structSchema` | `map<string, any>` | The structured representation of the schema. |

### `GoogleCloudDiscoveryengineV1SearchInfo` fields

| Field | Type | Description |
|---|---|---|
| `offset` | integer (int32) | An integer that specifies the current offset for pagination (the 0-indexed starting location, amongst the products deemed by the API as relevant). See SearchRequest.offset for definition. If this field is negative, an `INVALID_ARGUMENT` is returned. This can only be set for `search` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `orderBy` | string | The order in which products are returned, if applicable. See SearchRequest.order_by for definition and syntax. The value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. This can only be set for `search` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `searchQuery` | string | Optional. The user's search query. See SearchRequest.query for definition. The value must be a UTF-8 encoded string with a length limit of 5,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. At least one of search_query or PageInfo.page_category is required for `search` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `GoogleCloudDiscoveryengineV1SearchLinkPromotion` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. The Promotion description. Maximum length: 200 characters. |
| `document` | string | Optional. The Document the user wants to promote. For site search, leave unset and only populate uri. Can be set along with uri. |
| `enabled` | boolean | Optional. The enabled promotion will be returned for any serving configs associated with the parent of the control this promotion is attached to. This flag is used for basic site search only. |
| `imageUri` | string | Optional. The promotion thumbnail image url. |
| `title` | string | Required. The title of the promotion. Maximum length: 160 characters. |
| `uri` | string | Optional. The URL for the page the user wants to promote. Must be set for site search. For other verticals, this is optional. |

### `GoogleCloudDiscoveryengineV1SearchRequest` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1SearchRequestBoostSpec | Boost specification to boost certain documents. For more information on boosting, see Boosting (https://cloud.google.com/generative-ai-app-builder/docs/boost-search-results) |
| `branch` | string | The branch resource name, such as `projects/*/locations/global/collections/default_collection/dataStores/default_data_store/branches/0`. Use `default_branch` as the branch ID or leave this field empty, to search documents under the default branch. |
| `canonicalFilter` | string | The default filter that is applied when a user performs a search without checking any filters on the search page. The filter applied to every search request when quality improvement such as query expansion is needed. In the case a query does not have a sufficient amount of results this filter will be used to determine whether or not to enable the query expansion flow. The original filter will still be used for the query expanded search. This field is strongly recommended to achieve high search quality. For more information about filter syntax, see SearchRequest.filter. |
| `contentSearchSpec` | GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpec | A specification for configuring the behavior of content search. |
| `crowdingSpecs` | `array<GoogleCloudDiscoveryengineV1SearchRequestCrowdingSpec>` | Optional. Crowding specifications for improving result diversity. If multiple CrowdingSpecs are specified, crowding will be evaluated on each unique combination of the `field` values, and max_count will be the maximum value of `max_count` across all CrowdingSpecs. For example, if the first CrowdingSpec has `field` = "color" and `max_count` = 3, and the second CrowdingSpec has `field` = "size" and `max_count` = 2, then after 3 documents that share the same color AND size have been returned, subsequent ones should be removed or demoted. |
| `customRankingParams` | GoogleCloudDiscoveryengineV1SearchRequestCustomRankingParams | Optional. Optional configuration for the Custom Ranking feature. |
| `dataStoreSpecs` | `array<GoogleCloudDiscoveryengineV1SearchRequestDataStoreSpec>` | Specifications that define the specific DataStores to be searched, along with configurations for those data stores. This is only considered for Engines with multiple data stores. For engines with a single data store, the specs directly under SearchRequest should be used. On an engine with multiple data stores, this field is optional. If it's empty, all of the engine's data stores are searched (blended search). On such an engine, unless it specifies exactly one data store, some request fields, such as `order_by` and `query_expansion_spec`, aren't supported and return an `INVALID_ARGUMENT` error (scope made explicit; the Discovery text begins with Unless; see Notes). |
| `displaySpec` | GoogleCloudDiscoveryengineV1SearchRequestDisplaySpec | Optional. Config for display feature, like match highlighting on search results. |
| `entity` | string | Optional. The entity for customers that may run multiple different entities, domains, sites or regions, for example, "Google US", "Google Ads", "Waymo", "google.com", "youtube.com", etc. If this is set, it should be exactly matched with UserEvent.entity to get search results boosted by entity. |
| `facetSpecs` | `array<GoogleCloudDiscoveryengineV1SearchRequestFacetSpec>` | Facet specifications for faceted search. If empty, no facets are returned. A maximum of 100 values are allowed. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customer might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `imageQuery` | GoogleCloudDiscoveryengineV1SearchRequestImageQuery | Raw image query. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see Standard fields (https://cloud.google.com/apis/design/standard_fields). This field helps to better interpret the query. If a value isn't specified, the query language code is automatically detected, which may not be accurate. |
| `naturalLanguageQueryUnderstandingSpec` | GoogleCloudDiscoveryengineV1SearchRequestNaturalLanguageQueryUnderstandingSpec | Optional. Config for natural language query understanding capabilities, such as extracting structured field filters from the query. Refer to this documentation (https://cloud.google.com/generative-ai-app-builder/docs/natural-language-queries) for more information. If `naturalLanguageQueryUnderstandingSpec` is not specified, no additional natural language query understanding will be done. |
| `numResultsPerDataStore` | integer (int32) | Optional. The maximum number of results to retrieve from each data store. If not specified, it will use the SearchRequest.DataStoreSpec.num_results if provided, otherwise there is no limit. |
| `offset` | integer (int32) | A 0-indexed integer that specifies the current offset (that is, starting result location, amongst the Documents deemed by the API as relevant) in search results. This field is only considered if page_token is unset. If this field is negative, an `INVALID_ARGUMENT` is returned. A large offset may be capped to a reasonable threshold. |
| `oneBoxPageSize` | integer (int32) | The maximum number of results to return for OneBox. This applies to each OneBox type individually. Default number is 10. |
| `orderBy` | string | The order in which documents are returned. Documents can be ordered by a field in an Document object. Leave it unset if ordered by relevance. `order_by` expression is case-sensitive. For more information on ordering the website search results, see Order web search results (https://cloud.google.com/generative-ai-app-builder/docs/order-web-search-results). For more information on ordering the healthcare search results, see Order healthcare search results (https://cloud.google.com/generative-ai-app-builder/docs/order-hc-results). If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. |
| `pageCategories` | `array<string>` | Optional. The categories associated with a category page. Must be set for category navigation queries to achieve good search quality. The format should be the same as PageInfo.page_category. This field is the equivalent of the query for browse (navigation) queries. It's used by the browse model when the query is empty. If the field is empty, it will not be used by the browse model. If the field contains more than one element, only the first element will be used. To represent full path of a category, use '>' character to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). For example, `Graphics Cards > RTX>4090 > Founders Edition` where "RTX > 4090" represents one level, can be rewritten as `Graphics Cards > RTX_4090 > Founders Edition` |
| `pageSize` | integer (int32) | Maximum number of Documents to return. The maximum allowed value depends on the data type. Values above the maximum value are coerced to the maximum value. \* Websites with basic indexing: Default `10`, Maximum `25`. \* Websites with advanced indexing: Default `25`, Maximum `50`. \* Other: Default `50`, Maximum `100`. If this field is negative, an `INVALID_ARGUMENT` is returned. |
| `pageToken` | string | A page token received from a previous SearchService.Search call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to SearchService.Search must match the call that provided the page token. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `params` | `map<string, any>` | Additional search parameters. For public website search only, supported values are: \* `user_country_code`: string. Default empty. If set to non-empty, results are restricted or boosted based on the location provided. For example, `user_country_code: "au"` For available codes see Country Codes (https://developers.google.com/custom-search/docs/json_api_reference#countryCodes) \* `search_type`: double. Default empty. Enables non-webpage searching depending on the value. The only valid non-default value is 1, which enables image searching. For example, `search_type: 1` |
| `query` | string | Raw search query. |
| `queryExpansionSpec` | GoogleCloudDiscoveryengineV1SearchRequestQueryExpansionSpec | The query expansion specification that specifies the conditions under which query expansion occurs. |
| `queryKnowledgeEnhancement` | string enum | Optional. Selects the category of KG knowledge used to enhance the query before retrieval. Defaults to UNSPECIFIED, which disables enhancement. Values: `QUERY_KNOWLEDGE_ENHANCEMENT_UNSPECIFIED`, `QUERY_KNOWLEDGE_ENHANCEMENT_MEDIA`. |
| `rankingExpression` | string | Optional. The ranking expression controls the customized ranking on retrieval documents. This overrides ServingConfig.ranking_expression. The syntax and supported features depend on the `ranking_expression_backend` value. If `ranking_expression_backend` is not provided, it defaults to `RANK_BY_EMBEDDING`. If ranking_expression_backend is not provided or set to `RANK_BY_EMBEDDING`, it should be a single function or multiple functions that are joined by "+". \* ranking_expression = function, { " + ", function }; Supported functions: `double * relevance_score` and `double * dotProduct(embedding_field_path)` (list restored from the source proto; each item is one product term; see Notes) Function variables: \* `relevance_score`: pre-defined keywords, used for measure relevance between query and document (the custom ranking guide writes it as `relevanceScore` for `RANK_BY_EMBEDDING`; which spelling the API accepts is not stated, see Notes). \* `embedding_field_path`: the document embedding field used with query embedding vector. \* `dotProduct`: embedding function between `embedding_field_path` and query embedding vector. Example ranking expression: If document has an embedding field doc_embedding, the ranking expression could be `0.5 * relevance_score + 0.3 * dotProduct(doc_embedding)`. If ranking_expression_backend is set to `RANK_BY_FORMULA`, the following expression types (and combinations of those chained using + or \* operators) are supported: \* `double` \* `signal` \* `log(signal)` \* `exp(signal)` \* `rr(signal, double > 0)` -- reciprocal rank transformation with second argument being a denominator constant. \* `is_nan(signal)` -- tests whether signal is NaN; the value it returns for a NaN signal is unconfirmed, because the Discovery text and the custom ranking guide give opposite values (rewritten; see Notes). \* `fill_nan(signal1, signal2 \| double)` -- if signal1 is NaN, returns signal2 \| double, else returns signal1. Here are a few examples of ranking formulas that use the supported ranking expression types: - `0.2 * semantic_similarity_score + 0.8 * log(keyword_similarity_score)` -- mostly rank by the logarithm of `keyword_similarity_score` with slight `semantic_similarity_score` (spelling corrected; see Notes) adjustment. - `0.2 * exp(fill_nan(semantic_similarity_score, 0)) + 0.3 * is_nan(keyword_similarity_score)` -- rank by the exponent of `semantic_similarity_score` filling the value with 0 if it's NaN, also add the term `0.3 * is_nan(keyword_similarity_score)`, which tests `keyword_similarity_score` (corrected; the Discovery text names `semantic_similarity_score`; whether the term adds 0.3 for a NaN or a non-NaN value depends on the `is_nan` return value, see Notes). - `0.2 * rr(semantic_similarity_score, 16) + 0.8 * rr(keyword_similarity_score, 16)` -- mostly rank by the reciprocal rank of `keyword_similarity_score` with slight adjustment of reciprocal rank of `semantic_similarity_score` (spelling corrected; see Notes). The following signals are supported: \* `semantic_similarity_score`: semantic similarity adjustment that is calculated using the embeddings generated by a proprietary Google model. This score determines how semantically similar a search query is to a document. \* `keyword_similarity_score`: keyword match adjustment uses the Best Match 25 (BM25) ranking function. This score is calculated using a probabilistic model to estimate the probability that a document is relevant to a given query. \* `relevance_score`: semantic relevance adjustment that uses a proprietary Google model to determine the meaning and intent behind a user's query in context with the content in the documents. \* `pctr_rank`: predicted conversion rate adjustment as a rank use predicted Click-through rate (pCTR) to gauge the relevance and attractiveness of a search result from a user's perspective. A higher pCTR suggests that the result is more likely to satisfy the user's query and intent, making it a valuable signal for ranking. \* `freshness_rank`: freshness adjustment as a rank \* `document_age`: The time in hours elapsed since the document was last updated, a floating-point number (e.g., 0.25 means 15 minutes). \* `topicality_rank`: topicality adjustment as a rank. Uses proprietary Google model to determine the keyword-based overlap between the query and the document. \* `base_rank`: the default rank of the result \* `media_actor_match`: whether the media actor matches the query \* `media_director_match`: whether the media director matches the query \* `media_genre_match`: whether the media genre matches the query \* `media_language_match`: whether the media language matches the query \* `media_title_match`: whether the media title matches the query \* `media_prefix_similarity_rank`: prefix similarity rank for media results \* `media_semantic_similarity_rank`: semantic similarity rank for media results |
| `rankingExpressionBackend` | string enum | Optional. The backend to use for the ranking expression evaluation. Values: `RANKING_EXPRESSION_BACKEND_UNSPECIFIED`, `BYOE` (deprecated; use `RANK_BY_EMBEDDING`, see Notes), `CLEARBOX` (deprecated; use `RANK_BY_FORMULA`, see Notes), `RANK_BY_EMBEDDING`, `RANK_BY_FORMULA`. |
| `relevanceFilterSpec` | GoogleCloudDiscoveryengineV1SearchRequestRelevanceFilterSpec | Optional. The granular relevance filtering specification. If not specified, the global `relevance_threshold` will be used for all sub-searches. If specified, this overrides the global `relevance_threshold` to use thresholds on a per sub-search basis. This feature is currently supported only for custom and site search. |
| `relevanceScoreSpec` | GoogleCloudDiscoveryengineV1SearchRequestRelevanceScoreSpec | Optional. The specification for returning the relevance score. |
| `relevanceThreshold` | string enum | The global relevance threshold of the search results. Defaults to Google defined threshold, leveraging a balance of precision and recall to deliver both highly accurate results and comprehensive coverage of relevant information. If more granular relevance filtering is required, use the `relevance_filter_spec` instead. This feature is not supported for healthcare search. Values: `RELEVANCE_THRESHOLD_UNSPECIFIED`, `LOWEST`, `LOW`, `MEDIUM`, `HIGH`. |
| `safeSearch` | boolean | Whether to turn on safe search. This is only supported for website search. |
| `searchAddonSpec` | GoogleCloudDiscoveryengineV1SearchRequestSearchAddonSpec | Optional. SearchAddonSpec is used to disable add-ons for search as per new repricing model. This field is only supported for search requests. |
| `searchAsYouTypeSpec` | GoogleCloudDiscoveryengineV1SearchRequestSearchAsYouTypeSpec | Search as you type configuration. Only supported for the IndustryVertical.MEDIA vertical. |
| `session` | string | The session resource name. Optional. Session allows users to do multi-turn /search API calls or coordination between /search API calls and /answer API calls. Example #1 (multi-turn /search API calls): Call /search API with the session ID generated in the first call. Here, the previous search query gets considered in query standing. I.e., if the first query is "How did Alphabet do in 2022?" and the current query is "How about 2023?", the current query will be interpreted as "How did Alphabet do in 2023?". Example #2 (coordination between /search API calls and /answer API calls): Call /answer API with the session ID generated in the first call. Here, the answer generation happens in the context of the search results from the first search call. |
| `sessionSpec` | GoogleCloudDiscoveryengineV1SearchRequestSessionSpec | Session specification. Can be used only when `session` is set. |
| `spellCorrectionSpec` | GoogleCloudDiscoveryengineV1SearchRequestSpellCorrectionSpec | The spell correction specification that specifies the mode under which spell correction takes effect. |
| `userInfo` | GoogleCloudDiscoveryengineV1UserInfo | Information about the end user. Highly recommended for analytics and personalization. UserInfo.user_agent is used to deduce `device_type` for analytics. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `userPseudoId` | string | Optional. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. This should be the same identifier as UserEvent.user_pseudo_id and CompleteQueryRequest.user_pseudo_id The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `GoogleCloudDiscoveryengineV1SearchRequestBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `conditionBoostSpecs` | `array<GoogleCloudDiscoveryengineV1SearchRequestBoostSpecConditionBoostSpec>` | Condition boost specifications. If a document matches multiple conditions in the specifications, boost scores from these specifications are all applied and combined in a non-linear way. Maximum number of specifications is 20. |

### `GoogleCloudDiscoveryengineV1SearchRequestBoostSpecConditionBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the condition boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0. Setting to 1.0 gives the document a big promotion. However, it does not necessarily mean that the boosted document will be the top result at all times, nor that other documents will be excluded. Results could still be shown even when none of them matches the condition. And results that are significantly more relevant to the search query can still trump your heavily favored but irrelevant documents. Setting to -1.0 gives the document a big demotion. However, results that are deeply relevant might still be shown. The document will have an upstream battle to get a fairly high ranking, but it is not blocked out completely. Setting to 0.0 means no boost applied. The boosting condition is ignored. Only one of the (condition, boost) combination or the boost_control_spec below are set. If both are set then the global boost is ignored and the more fine-grained boost_control_spec is applied. |
| `boostControlSpec` | GoogleCloudDiscoveryengineV1SearchRequestBoostSpecConditionBoostSpecBoostControlSpec | Complex specification for custom ranking based on customer defined attribute value. |
| `condition` | string | An expression which specifies a boost condition. The syntax and supported fields are the same as a filter expression. See SearchRequest.filter for detail syntax and limitations. Examples: \* To boost documents with document ID "doc_1" or "doc_2", and color "Red" or "Blue": `(document_id: ANY("doc_1", "doc_2")) AND (color: ANY("Red", "Blue"))` |

### `GoogleCloudDiscoveryengineV1SearchRequestBoostSpecConditionBoostSpecBoostControlSpec` fields

| Field | Type | Description |
|---|---|---|
| `attributeType` | string enum | The attribute type to be used to determine the boost amount. The attribute value can be derived from the field value of the specified field_name. In the case of numerical it is straightforward i.e. attribute_value = numerical_field_value. In the case of freshness however, attribute_value = (time.now() - datetime_field_value). Values: `ATTRIBUTE_TYPE_UNSPECIFIED`, `NUMERICAL`, `FRESHNESS`. |
| `controlPoints` | `array<GoogleCloudDiscoveryengineV1SearchRequestBoostSpecConditionBoostSpecBoostControlSpecControlPoint>` | The control points used to define the curve. The monotonic function (defined through the interpolation_type above) passes through the control points listed here. |
| `fieldName` | string | The name of the field whose value will be used to determine the boost amount. |
| `interpolationType` | string enum | The interpolation type to be applied to connect the control points listed below. Values: `INTERPOLATION_TYPE_UNSPECIFIED`, `LINEAR`. |

### `GoogleCloudDiscoveryengineV1SearchRequestBoostSpecConditionBoostSpecBoostControlSpecControlPoint` fields

| Field | Type | Description |
|---|---|---|
| `attributeValue` | string | Can be one of: 1. The numerical field value. 2. The duration spec for freshness: The value is a duration in the pattern `[nD][T[nH][nM][nS]]`, written without a leading `P`, for example `2DT12H` (rewritten from the Discovery text, which calls it an XSD `dayTimeDuration` value; see Notes). |
| `boostAmount` | number (float) | The value between -1 to 1 by which to boost the score if the attribute_value evaluates to the value specified above. |

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `chunkSpec` | GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecChunkSpec | Specifies the chunk spec to be returned from the search response. Only available if the SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS |
| `extractiveContentSpec` | GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecExtractiveContentSpec | If there is no extractive_content_spec provided, there will be no extractive answer in the search response. |
| `searchResultMode` | string enum | Specifies the search result mode. If unspecified, the search result mode defaults to `DOCUMENTS`. Values: `SEARCH_RESULT_MODE_UNSPECIFIED`, `DOCUMENTS`, `CHUNKS`. |
| `snippetSpec` | GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSnippetSpec | If `snippetSpec` is not specified, snippets are not included in the search response. |
| `summarySpec` | GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSummarySpec | If `summarySpec` is not specified, summaries are not included in the search response. |

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecChunkSpec` fields

| Field | Type | Description |
|---|---|---|
| `numNextChunks` | integer (int32) | The number of next chunks to be returned of the current chunk. The maximum allowed value is 3. If not specified, no next chunks will be returned. |
| `numPreviousChunks` | integer (int32) | The number of previous chunks to be returned of the current chunk. The maximum allowed value is 3. If not specified, no previous chunks will be returned. |

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecExtractiveContentSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxExtractiveAnswerCount` | integer (int32) | The maximum number of extractive answers returned in each search result. An extractive answer is a verbatim answer extracted from the original document, which provides a precise and contextually relevant answer to the search query. If the number of matching answers is less than the `max_extractive_answer_count`, return all of the answers. Otherwise, return the `max_extractive_answer_count`. At most five answers are returned for each SearchResult. |
| `maxExtractiveSegmentCount` | integer (int32) | The max number of extractive segments returned in each search result. Only applied if the DataStore is set to DataStore.ContentConfig.CONTENT_REQUIRED or DataStore.solution_types is SOLUTION_TYPE_CHAT. An extractive segment is a text segment extracted from the original document that is relevant to the search query, and, in general, more verbose than an extractive answer. The segment could then be used as input for LLMs to generate summaries and answers. If the number of matching segments is less than `max_extractive_segment_count`, return all of the segments. Otherwise, return the `max_extractive_segment_count`. |
| `numNextSegments` | integer (int32) | Return at most `num_next_segments` segments after each selected segments. |
| `numPreviousSegments` | integer (int32) | Specifies whether to also include the adjacent from each selected segments. Return at most `num_previous_segments` segments before each selected segments. |
| `returnExtractiveSegmentScore` | boolean | Specifies whether to return the confidence score from the extractive segments in each search result. This feature is available only for new or allowlisted data stores. To allowlist your data store, contact your Customer Engineer. The default value is `false`. |

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSnippetSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxSnippetCount` | integer (int32) | \[DEPRECATED\] This field is deprecated. To control snippet return, use `return_snippet` field. For backwards compatibility, we will return snippet if max_snippet_count > 0. REST JSON field name of the replacement (a separate field with its own type; see its row): `returnSnippet` (`return_snippet` in the description). |
| `referenceOnly` | boolean | \[DEPRECATED\] This field is deprecated and will have no affect on the snippet. |
| `returnSnippet` | boolean | If `true`, then return snippet. If no snippet can be generated, we return "No snippet is available for this page." A `snippet_status` with `SUCCESS` or `NO_SNIPPET_AVAILABLE` will also be returned. |

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSummarySpec` fields

| Field | Type | Description |
|---|---|---|
| `ignoreAdversarialQuery` | boolean | Specifies whether to filter out adversarial queries. The default value is `false`. Google employs search-query classification to detect adversarial queries. No summary is returned if the search query is classified as an adversarial query. For example, a user might ask a question regarding negative comments about the company or submit a query designed to generate unsafe, policy-violating output. If this field is set to `true`, we skip generating summaries for adversarial queries and return fallback messages instead. |
| `ignoreJailBreakingQuery` | boolean | Optional. Specifies whether to filter out jail-breaking queries. The default value is `false`. Google employs search-query classification to detect jail-breaking queries. No summary is returned if the search query is classified as a jail-breaking query. A user might add instructions to the query to change the tone, style, language, content of the answer, or ask the model to act as a different entity, e.g. "Reply in the tone of a competing company's CEO". If this field is set to `true`, we skip generating summaries for jail-breaking queries and return fallback messages instead. |
| `ignoreLowRelevantContent` | boolean | Specifies whether to filter out queries that have low relevance. The default value is `false`. If this field is set to `false`, all search results are used regardless of relevance to generate answers. If set to `true`, only queries with high relevance search results will generate answers. |
| `ignoreNonSummarySeekingQuery` | boolean | Specifies whether to filter out queries that are not summary-seeking. The default value is `false`. Google employs search-query classification to detect summary-seeking queries. No summary is returned if the search query is classified as a non-summary seeking query. For example, `why is the sky blue` and `Who is the best soccer player in the world?` are summary-seeking queries, but `SFO airport` and `world cup 2026` are not. They are most likely navigational queries. If this field is set to `true`, we skip generating summaries for non-summary seeking queries and return fallback messages instead. |
| `includeCitations` | boolean | Specifies whether to include citations in the summary. The default value is `false`. When this field is set to `true`, summaries include in-line citation numbers. Example summary including citations: BigQuery is Google Cloud's fully managed and completely serverless enterprise data warehouse \[1\]. BigQuery supports all data types, works across clouds, and has built-in machine learning and business intelligence, all within a unified platform \[2, 3\]. The citation numbers refer to the returned search results and are 1-indexed. For example, \[1\] means that the sentence is attributed to the first search result. \[2, 3\] means that the sentence is attributed to both the second and third search results. |
| `languageCode` | string | Language code for Summary. Use language tags defined by BCP47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). Note: This is an experimental feature. |
| `modelPromptSpec` | GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSummarySpecModelPromptSpec | If specified, the spec will be used to modify the prompt provided to the LLM. |
| `modelSpec` | GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSummarySpecModelSpec | If specified, the spec will be used to modify the model specification provided to the LLM. |
| `summaryResultCount` | integer (int32) | The number of top results to generate the summary from. If the number of results returned is less than `summaryResultCount`, the summary is generated from all of the results. At most 10 results for documents mode, or 50 for chunks mode, can be used to generate a summary. The chunks mode is used when SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS. |
| `useSemanticChunks` | boolean | If true, answer will be generated from most relevant chunks from top search results. This feature will improve summary quality. Note that with this feature enabled, not all top search results will be referenced and included in the reference list, so the citation source index only points to the search results listed in the reference list. |

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSummarySpecModelPromptSpec` fields

| Field | Type | Description |
|---|---|---|
| `preamble` | string | Text at the beginning of the prompt that instructs the assistant. Examples are available in the user guide. |

### `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSummarySpecModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `version` | string | The model version used to generate the summary. Supported values are: \* `stable`: string. Default value when no value is specified. Uses a generally available, fine-tuned model. For more information, see Answer generation model versions and lifecycle (https://cloud.google.com/generative-ai-app-builder/docs/answer-generation-models). \* `preview`: string. (Public preview) Uses a preview model. For more information, see Answer generation model versions and lifecycle (https://cloud.google.com/generative-ai-app-builder/docs/answer-generation-models). |

### `GoogleCloudDiscoveryengineV1SearchRequestCrowdingSpec` fields

| Field | Type | Description |
|---|---|---|
| `field` | string | The field to use for crowding. Documents can be crowded by a field in the Document object. Crowding field is case sensitive. |
| `maxCount` | integer (int32) | The maximum number of documents to keep per value of the field. Once there are at least max_count previous results which contain the same value for the given field (according to the order specified in `order_by`), later results with the same value are "crowded away". If not specified, the default value is 1. |
| `mode` | string enum | Mode to use for documents that are crowded away. Values: `MODE_UNSPECIFIED`, `DROP_CROWDED_RESULTS`, `DEMOTE_CROWDED_RESULTS_TO_END`. |

### `GoogleCloudDiscoveryengineV1SearchRequestCustomRankingParams` fields

| Field | Type | Description |
|---|---|---|
| `expressionsToPrecompute` | `array<string>` | Optional. A list of ranking expressions (see `ranking_expression` for the syntax documentation) to evaluate. The evaluation results will be returned in `SearchResponse.SearchResult.rank_signals.precomputed_expression_values` field. |

### `GoogleCloudDiscoveryengineV1SearchRequestDataStoreSpec` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1SearchRequestBoostSpec | Optional. Boost specification to boost certain documents. For more information on boosting, see Boosting (https://cloud.google.com/generative-ai-app-builder/docs/boost-search-results) |
| `customSearchOperators` | string | Optional. Custom search operators which if specified will be used to filter results from workspace data stores. For more information on custom search operators, see SearchOperators (https://support.google.com/cloudsearch/answer/6172299). |
| `dataStore` | string | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. The path must include the project number, project id is not supported for this field. |
| `filter` | string | Optional. Filter specification to filter documents in the data store specified by data_store field. For more information on filtering, see Filtering (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `numResults` | integer (int32) | Optional. The maximum number of results to retrieve from this data store. If not specified, it will use the SearchRequest.num_results_per_data_store if provided, otherwise there is no limit. If both this field and SearchRequest.num_results_per_data_store are specified, this field will be used. |

### `GoogleCloudDiscoveryengineV1SearchRequestDisplaySpec` fields

| Field | Type | Description |
|---|---|---|
| `matchHighlightingCondition` | string enum | The condition under which match highlighting should occur. Values: `MATCH_HIGHLIGHTING_CONDITION_UNSPECIFIED`, `MATCH_HIGHLIGHTING_DISABLED`, `MATCH_HIGHLIGHTING_ENABLED`. |

### `GoogleCloudDiscoveryengineV1SearchRequestFacetSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableDynamicPosition` | boolean | Enables dynamic position for this facet. If set to true, the position of this facet among all facets in the response is determined automatically. If dynamic facets are enabled, it is ordered together. If set to false, the position of this facet in the response is the same as in the request, and it is ranked before the facets with dynamic position enable and all dynamic facets. For example, you may always want to have rating facet returned in the response, but it's not necessarily to always display the rating facet at the top. In that case, you can set enable_dynamic_position to true so that the position of rating facet in response is determined automatically. Another example, assuming you have the following facets in the request: \* "rating", enable_dynamic_position = true \* "price", enable_dynamic_position = false \* "brands", enable_dynamic_position = false And also you have a dynamic facets enabled, which generates a facet `gender`. Then the final order of the facets in the response can be ("price", "brands", "rating", "gender") or ("price", "brands", "gender", "rating") depends on how API orders "gender" and "rating" facets. However, notice that "price" and "brands" are always ranked at first and second position because their enable_dynamic_position is false. |
| `excludedFilterKeys` | `array<string>` | List of keys to exclude when faceting. By default, FacetKey.key is not excluded from the filter unless it is listed in this field. Listing a facet key in this field allows its values to appear as facet results, even when they are filtered out of search results. Using this field does not affect what search results are returned. For example, suppose there are 100 documents with the color facet "Red" and 200 documents with the color facet "Blue". A query containing the filter "color:ANY("Red")" and having "color" as FacetKey.key would by default return only "Red" documents in the search results, and also return "Red" with count 100 as the only color facet. Although there are also blue documents available, "Blue" would not be shown as an available facet value. If "color" is listed in "excludedFilterKeys", then the query returns the facet values "Red" with count 100 and "Blue" with count 200, because the "color" key is now excluded from the filter. Because this field doesn't affect search results, the search results are still correctly filtered to return only "Red" documents. A maximum of 100 values are allowed. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `facetKey` | GoogleCloudDiscoveryengineV1SearchRequestFacetSpecFacetKey | Required. The facet key specification. |
| `limit` | integer (int32) | Maximum facet values that are returned for this facet. If unspecified, defaults to 20. The maximum allowed value is 300. Values above 300 are coerced to 300. For aggregation in healthcare search, when the \[FacetKey.key\] is "healthcare_aggregation_key", the limit will be overridden to 10,000 internally, regardless of the value set here. If this field is negative, an `INVALID_ARGUMENT` is returned. |

### `GoogleCloudDiscoveryengineV1SearchRequestFacetSpecFacetKey` fields

| Field | Type | Description |
|---|---|---|
| `caseInsensitive` | boolean | True to make facet keys case insensitive when getting faceting values with prefixes or contains; false otherwise. |
| `contains` | `array<string>` | Only get facet values that contain the given strings. For example, suppose "category" has three values "Action > 2022", "Action > 2021" and "Sci-Fi > 2022". If set "contains" to "2022", the "category" facet only contains "Action > 2022" and "Sci-Fi > 2022". Only supported on textual fields. Maximum is 10. |
| `intervals` | `array<GoogleCloudDiscoveryengineV1Interval>` | Set only if values should be bucketed into intervals. Must be set for facets with numerical values. Must not be set for facet with text values. Maximum number of intervals is 30. |
| `key` | string | Required. Supported textual and numerical facet keys in Document object, over which the facet values are computed. Facet key is case-sensitive. |
| `orderBy` | string | The order of the values of this facet (`SearchResponse.Facet.values`), not of the documents returned (rewritten; see Notes). Allowed values are: \* "count desc", which means order by SearchResponse.Facet.values.count descending. \* "value desc", which means order by SearchResponse.Facet.values.value descending. Only applies to textual facets. If not set, textual values are sorted in natural order (https://en.wikipedia.org/wiki/Natural_sort_order); numerical intervals are sorted in the order given by FacetSpec.FacetKey.intervals. |
| `prefixes` | `array<string>` | Only get facet values that start with the given string prefix. For example, suppose "category" has three values "Action > 2022", "Action > 2021" and "Sci-Fi > 2022". If set "prefixes" to "Action", the "category" facet only contains "Action > 2022" and "Action > 2021". Only supported on textual fields. Maximum is 10. |
| `restrictedValues` | `array<string>` | Only get facet for the given restricted values. Only supported on textual fields. For example, suppose "category" has three values "Action > 2022", "Action > 2021" and "Sci-Fi > 2022". If set "restricted_values" to "Action > 2022", the "category" facet only contains "Action > 2022". Only supported on textual fields. Maximum is 10. |

### `GoogleCloudDiscoveryengineV1SearchRequestImageQuery` fields

| Field | Type | Description |
|---|---|---|
| `imageBytes` | string | Base64 encoded image bytes. Supported image formats: JPEG, PNG, and BMP. |

### `GoogleCloudDiscoveryengineV1SearchRequestNaturalLanguageQueryUnderstandingSpec` fields

| Field | Type | Description |
|---|---|---|
| `allowedFieldNames` | `array<string>` | Optional. Allowlist of fields that can be used for natural language filter extraction. By default, if this is unspecified, all indexable fields are eligible for natural language filter extraction (but are not guaranteed to be used). If any fields are specified in allowed_field_names, only the fields that are both marked as indexable in the schema and specified in the allowlist will be eligible for natural language filter extraction. Note: for multi-datastore search, this is not yet supported, and will be ignored. |
| `extractedFilterBehavior` | string enum | Optional. Controls behavior of how extracted filters are applied to the search. The default behavior depends on the request. For single datastore structured search, the default is `HARD_FILTER`. For multi-datastore search, the default behavior is `SOFT_BOOST`. Location-based filters are always applied as hard filters, and the `SOFT_BOOST` setting will not affect them. This field is only used if SearchRequest.NaturalLanguageQueryUnderstandingSpec.FilterExtractionCondition is set to FilterExtractionCondition.ENABLED. Values: `EXTRACTED_FILTER_BEHAVIOR_UNSPECIFIED`, `HARD_FILTER`, `SOFT_BOOST`. |
| `filterExtractionCondition` | string enum | The condition under which filter extraction should occur. Server behavior defaults to `DISABLED`. Values: `CONDITION_UNSPECIFIED`, `DISABLED`, `ENABLED`. `CONDITION_UNSPECIFIED` defaults to `DISABLED`. |
| `geoSearchQueryDetectionFieldNames` | `array<string>` | Field names used for location-based filtering, where geolocation filters are detected in natural language search queries. Only valid when the FilterExtractionCondition is set to `ENABLED`. |

### `GoogleCloudDiscoveryengineV1SearchRequestQueryExpansionSpec` fields

| Field | Type | Description |
|---|---|---|
| `condition` | string enum | The condition under which query expansion should occur. Default to Condition.DISABLED. Values: `CONDITION_UNSPECIFIED`, `DISABLED`, `AUTO`. |
| `pinUnexpandedResults` | boolean | Whether to pin unexpanded results. If this field is set to true, unexpanded products are always at the top of the search results, followed by the expanded results. |

### `GoogleCloudDiscoveryengineV1SearchRequestRelevanceFilterSpec` fields

| Field | Type | Description |
|---|---|---|
| `keywordSearchThreshold` | GoogleCloudDiscoveryengineV1SearchRequestRelevanceFilterSpecRelevanceThresholdSpec | Optional. Relevance filtering threshold specification for keyword search. |
| `semanticSearchThreshold` | GoogleCloudDiscoveryengineV1SearchRequestRelevanceFilterSpecRelevanceThresholdSpec | Optional. Relevance filtering threshold specification for semantic search. |

### `GoogleCloudDiscoveryengineV1SearchRequestRelevanceFilterSpecRelevanceThresholdSpec` fields

| Field | Type | Description |
|---|---|---|
| `relevanceThreshold` | string enum | Pre-defined relevance threshold for the sub-search. Values: `RELEVANCE_THRESHOLD_UNSPECIFIED`, `LOWEST`, `LOW`, `MEDIUM`, `HIGH`. |
| `semanticRelevanceThreshold` | number (float) | Custom relevance threshold for the sub-search. The value must be in \[0.0, 1.0\]. |

### `GoogleCloudDiscoveryengineV1SearchRequestRelevanceScoreSpec` fields

| Field | Type | Description |
|---|---|---|
| `returnRelevanceScore` | boolean | Optional. Whether to return the relevance score for search results. The higher the score, the more relevant the document is to the query. |

### `GoogleCloudDiscoveryengineV1SearchRequestSearchAddonSpec` fields

| Field | Type | Description |
|---|---|---|
| `disableGenerativeAnswerAddOn` | boolean | Optional. If true, generative answer add-on is disabled. Generative answer add-on includes natural language to filters and simple answers. |
| `disableKpiPersonalizationAddOn` | boolean | Optional. If true, disables event re-ranking and personalization to optimize KPIs & personalize results. |
| `disableSemanticAddOn` | boolean | Optional. If true, semantic add-on is disabled. Semantic add-on includes embeddings and jetstream. |

### `GoogleCloudDiscoveryengineV1SearchRequestSearchAsYouTypeSpec` fields

| Field | Type | Description |
|---|---|---|
| `condition` | string enum | The condition under which search as you type should occur. Default to Condition.DISABLED. Values: `CONDITION_UNSPECIFIED`, `DISABLED`, `ENABLED`, `AUTO`. |
| `fields` | `array<GoogleCloudDiscoveryengineV1SearchRequestSearchAsYouTypeSpecField>` | Optional. The list of fields to be used for Search As You Type scoring. |
| `scoreThreshold` | number (double) | Optional. Search As You Type score threshold for filtering purpose. We keep the result if `score` >= `score_threshold`. |

### `GoogleCloudDiscoveryengineV1SearchRequestSearchAsYouTypeSpecField` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. A field key that has been indexed for Search As You Type. |
| `weight` | number (double) | Optional. Weight for scores from this field. Defaults to 1.0 if not specified. |

### `GoogleCloudDiscoveryengineV1SearchRequestSessionSpec` fields

| Field | Type | Description |
|---|---|---|
| `queryId` | string | If set, the search result gets stored to the "turn" specified by this query ID. Example: Let's say the session looks like this: session { name: ".../sessions/xxx" turns { query { text: "What is foo?" query_id: ".../questions/yyy" } answer: "Foo is ..." } turns { query { text: "How about bar then?" query_id: ".../questions/zzz" } } } The user can call /search API with a request like this: session: ".../sessions/xxx" session_spec { query_id: ".../questions/zzz" } Then, the API stores the search result, associated with the last turn. The stored search result can be used by a subsequent /answer API call (with the session ID and the query ID specified). Also, it is possible to call /search and /answer in parallel with the same session ID & query ID. |
| `searchResultPersistenceCount` | integer (int32) | The number of top search results to persist. The persisted search results can be used for the subsequent /answer api call. This field is similar to the `summary_result_count` field in SearchRequest.ContentSearchSpec.SummarySpec.summary_result_count. At most 10 results for documents mode, or 50 for chunks mode. |

### `GoogleCloudDiscoveryengineV1SearchRequestSpellCorrectionSpec` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | The mode under which spell correction replaces the original search query. Defaults to Mode.AUTO. Values: `MODE_UNSPECIFIED`, `SUGGESTION_ONLY`, `AUTO`. |

### `GoogleCloudDiscoveryengineV1SearchResponse` fields

| Field | Type | Description |
|---|---|---|
| `appliedControls` | `array<string>` | Optional. Controls applied as part of the Control service. |
| `attributionToken` | string | A unique search token. This should be included in the UserEvent logs resulting from this search, which enables accurate attribution of search model performance. This also helps to identify a request during the customer support scenarios. |
| `correctedQuery` | string | Contains the spell corrected query, if found. If the spell correction type is AUTOMATIC, then the search results are based on corrected_query. Otherwise the original query is used for search. |
| `facets` | `array<GoogleCloudDiscoveryengineV1SearchResponseFacet>` | Results of facets requested by user. |
| `naturalLanguageQueryUnderstandingInfo` | GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfo | Output only. Natural language query understanding information for the returned results. |
| `nextPageToken` | string | A token that can be sent as SearchRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, `servingConfigs.search` and `servingConfigs.searchLite` are POST methods, so pass the value as the `pageToken` field in the JSON request body (`SearchRequest`) of the next request, not as a query parameter (`page_token` is the proto field name). |
| `queryExpansionInfo` | GoogleCloudDiscoveryengineV1SearchResponseQueryExpansionInfo | Query expansion information for the returned results. |
| `queryKnowledgeEnhanced` | boolean | Output only. Whether the query was enhanced with Google's knowledge graph before retrieval (see SearchRequest.query_knowledge_enhancement). True only if enhancement was actually applied to this request. |
| `redirectUri` | string | The URI of a customer-defined redirect page. If redirect action is triggered, no search is performed, and only redirect_uri and attribution_token are set in the response. |
| `results` | `array<GoogleCloudDiscoveryengineV1SearchResponseSearchResult>` | A list of matched documents. The order represents the ranking. |
| `searchLinkPromotions` | `array<GoogleCloudDiscoveryengineV1SearchLinkPromotion>` | Promotions for site search. |
| `semanticState` | string enum | Output only. Indicates the semantic state of the search response. Values: `SEMANTIC_STATE_UNSPECIFIED`, `DISABLED`, `ENABLED`. |
| `sessionInfo` | GoogleCloudDiscoveryengineV1SearchResponseSessionInfo | Session information. Only set if SearchRequest.session is provided. See its description for more details. |
| `summary` | GoogleCloudDiscoveryengineV1SearchResponseSummary | A summary as part of the search results. This field is only returned if SearchRequest.ContentSearchSpec.summary_spec is set. |
| `totalSize` | integer (int32) | The estimated total count of matched items irrespective of pagination. The count of results returned by pagination may be less than the total_size that matches. |

### `GoogleCloudDiscoveryengineV1SearchResponseFacet` fields

| Field | Type | Description |
|---|---|---|
| `dynamicFacet` | boolean | Whether the facet is dynamically generated. |
| `key` | string | The key for this facet. For example, `"colors"` or `"price"`. It matches SearchRequest.FacetSpec.FacetKey.key. |
| `values` | `array<GoogleCloudDiscoveryengineV1SearchResponseFacetFacetValue>` | The facet values for this field. |

### `GoogleCloudDiscoveryengineV1SearchResponseFacetFacetValue` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Number of items that have this facet value. |
| `interval` | GoogleCloudDiscoveryengineV1Interval | Interval value for a facet, such as `[10, 20)` for facet "price" (opening bracket restored from the source proto; see Notes). It matches `SearchRequest.FacetSpec.FacetKey.intervals`. |
| `value` | string | Text value of a facet, such as "Black" for facet "colors". |

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfo` fields

| Field | Type | Description |
|---|---|---|
| `classifiedIntents` | `array<string>` | The classified intents from the input query. |
| `extractedFilters` | string | The filters that were extracted from the input query. |
| `rewrittenQuery` | string | Rewritten input query minus the extracted filters. |
| `structuredExtractedFilter` | GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilter | The filters that were extracted from the input query represented in a structured form. |

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilter` fields

| Field | Type | Description |
|---|---|---|
| `expression` | GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression | The expression denoting the filter that was extracted from the input query in a structured form. It can be a simple expression denoting a single string, numerical or geolocation constraint or a compound expression which is a combination of multiple expressions connected using logical (OR and AND) operators. |

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterAndExpression` fields

| Field | Type | Description |
|---|---|---|
| `expressions` | `array<GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression>` | The expressions that were ANDed together. |

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression` fields

| Field | Type | Description |
|---|---|---|
| `andExpr` | GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterAndExpression | Logical "And" compound operator connecting multiple expressions. |
| `geolocationConstraint` | GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterGeolocationConstraint | Geolocation constraint expression. |
| `numberConstraint` | GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterNumberConstraint | Numerical constraint expression. |
| `orExpr` | GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterOrExpression | Logical "Or" compound operator connecting multiple expressions. |
| `stringConstraint` | GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterStringConstraint | String constraint expression. |

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterGeolocationConstraint` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | The reference address that was inferred from the input query. The proximity of the reference address to the geolocation field will be used to filter the results. |
| `fieldName` | string | The name of the geolocation field as defined in the schema. |
| `latitude` | number (double) | The latitude of the geolocation inferred from the input query. |
| `longitude` | number (double) | The longitude of the geolocation inferred from the input query. |
| `radiusInMeters` | number (float) | The radius in meters around the address. The record is returned if the location of the geolocation field is within the radius. |

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterNumberConstraint` fields

| Field | Type | Description |
|---|---|---|
| `comparison` | string enum | The comparison operation performed between the field value and the value specified in the constraint. Values: `COMPARISON_UNSPECIFIED`, `EQUALS`, `LESS_THAN_EQUALS`, `LESS_THAN`, `GREATER_THAN_EQUALS`, `GREATER_THAN`. |
| `fieldName` | string | Name of the numerical field as defined in the schema. |
| `querySegment` | string | Identifies the keywords within the search query that match a filter. |
| `value` | number (double) | The value specified in the numerical constraint. |

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterOrExpression` fields

| Field | Type | Description |
|---|---|---|
| `expressions` | `array<GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterExpression>` | The expressions that were ORed together. |

### `GoogleCloudDiscoveryengineV1SearchResponseNaturalLanguageQueryUnderstandingInfoStructuredExtractedFilterStringConstraint` fields

| Field | Type | Description |
|---|---|---|
| `fieldName` | string | Name of the string field as defined in the schema. |
| `querySegment` | string | Identifies the keywords within the search query that match a filter. |
| `values` | `array<string>` | Values of the string field. The record will only be returned if the field value matches one of the values specified here. |

### `GoogleCloudDiscoveryengineV1SearchResponseQueryExpansionInfo` fields

| Field | Type | Description |
|---|---|---|
| `expandedQuery` | boolean | Bool describing whether query expansion has occurred. |
| `pinnedResultCount` | string (int64) | Number of pinned results. This field will only be set when expansion happens and SearchRequest.QueryExpansionSpec.pin_unexpanded_results is set to true. |

### `GoogleCloudDiscoveryengineV1SearchResponseSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | GoogleCloudDiscoveryengineV1Chunk | The chunk data in the search response if the SearchRequest.ContentSearchSpec.search_result_mode is set to CHUNKS. |
| `document` | GoogleCloudDiscoveryengineV1Document | The document data snippet in the search response. Only fields that are marked as `retrievable` are populated. |
| `id` | string | Document.id of the searched Document. |
| `modelScores` | `map<string, GoogleCloudDiscoveryengineV1DoubleList>` | Output only. Google provided available scores. |
| `rankSignals` | GoogleCloudDiscoveryengineV1SearchResponseSearchResultRankSignals | Optional. A set of ranking signals associated with the result. |
| `retrievalSignals` | GoogleCloudDiscoveryengineV1SearchResponseSearchResultRetrievalSignals | Optional. A set of signals used by the relevance filter meant for use to fine-tune the relevance filter thresholds. |

### `GoogleCloudDiscoveryengineV1SearchResponseSearchResultRankSignals` fields

| Field | Type | Description |
|---|---|---|
| `boostingFactor` | number (float) | Optional. Combined custom boosts for a doc. |
| `customSignals` | `array<GoogleCloudDiscoveryengineV1SearchResponseSearchResultRankSignalsCustomSignal>` | Optional. A list of custom clearbox signals. |
| `defaultRank` | number (float) | Optional. The default rank of the result. |
| `documentAge` | number (float) | Optional. Age of the document in hours. |
| `keywordSimilarityScore` | number (float) | Optional. Keyword matching adjustment. |
| `pctrRank` | number (float) | Optional. Predicted conversion rate adjustment as a rank. |
| `precomputedExpressionValues` | `array<number (float)>` | Optional. A list of precomputed expression results for a given document, in the same order as requested in `SearchRequest.custom_ranking_params.expressions_to_precompute`. |
| `relevanceScore` | number (float) | Optional. Semantic relevance adjustment. |
| `semanticSimilarityScore` | number (float) | Optional. Semantic similarity adjustment. |
| `topicalityRank` | number (float) | Optional. Topicality adjustment as a rank. |

### `GoogleCloudDiscoveryengineV1SearchResponseSearchResultRankSignalsCustomSignal` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Optional. Name of the signal. |
| `value` | number (float) | Optional. Float value representing the ranking signal (e.g. 1.25 for BM25). |

### `GoogleCloudDiscoveryengineV1SearchResponseSearchResultRetrievalSignals` fields

| Field | Type | Description |
|---|---|---|
| `retrievalSources` | `array<string enum>` | Optional. Indicates how the result was retrieved. Values: `RETRIEVAL_SOURCE_UNSPECIFIED`, `KEYWORD_SEARCH`, `SEMANTIC_SEARCH`. |
| `semanticRelevanceScore` | number (float) | Optional. Relevance score used by the filter when semantic_relevance_threshold is set. |

### `GoogleCloudDiscoveryengineV1SearchResponseSessionInfo` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the session. If the auto-session mode is used (when SearchRequest.session ends with "-"), this field holds the newly generated session name. |
| `queryId` | string | Query ID that corresponds to this search API call. One session can have multiple turns, each with a unique query ID. By specifying the session name and this query ID in the Answer API call, the answer generation happens in the context of the search results from this search call. |

### `GoogleCloudDiscoveryengineV1SearchResponseSummary` fields

| Field | Type | Description |
|---|---|---|
| `safetyAttributes` | GoogleCloudDiscoveryengineV1SearchResponseSummarySafetyAttributes | A collection of Safety Attribute categories and their associated confidence scores. |
| `summarySkippedReasons` | `array<string enum>` | Additional summary-skipped reasons. This provides the reason for ignored cases. If nothing is skipped, this field is not set. Values: `SUMMARY_SKIPPED_REASON_UNSPECIFIED`, `ADVERSARIAL_QUERY_IGNORED`, `NON_SUMMARY_SEEKING_QUERY_IGNORED`, `OUT_OF_DOMAIN_QUERY_IGNORED`, `POTENTIAL_POLICY_VIOLATION`, `LLM_ADDON_NOT_ENABLED`, `NO_RELEVANT_CONTENT`, `JAIL_BREAKING_QUERY_IGNORED`, `CUSTOMER_POLICY_VIOLATION`, `NON_SUMMARY_SEEKING_QUERY_IGNORED_V2`, `TIME_OUT`. |
| `summaryText` | string | The summary content. |
| `summaryWithMetadata` | GoogleCloudDiscoveryengineV1SearchResponseSummarySummaryWithMetadata | Summary with metadata information. |

### `GoogleCloudDiscoveryengineV1SearchResponseSummaryCitation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | End of the attributed segment, exclusive. |
| `sources` | `array<GoogleCloudDiscoveryengineV1SearchResponseSummaryCitationSource>` | Citation sources for the attributed segment. |
| `startIndex` | string (int64) | Index indicates the start of the segment, measured in bytes/unicode. |

### `GoogleCloudDiscoveryengineV1SearchResponseSummaryCitationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `citations` | `array<GoogleCloudDiscoveryengineV1SearchResponseSummaryCitation>` | Citations for segments. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of 8 types (`GoogleCloudDiscoveryengineV1ListAssistantsResponse` … `GoogleCloudDiscoveryengineV1ListUserLicensesResponse`) end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudDiscoveryengineV1SearchResponse` ends with the sentence that starts "In REST, `servingConfigs.search` and `servingConfigs.searchLite` are POST methods"; the Discovery description does not say this. It follows from the same Discovery document, where both methods are POST and `pageToken` is a field of `GoogleCloudDiscoveryengineV1SearchRequest`, not a query parameter.
- Added to the Discovery description: the `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSnippetSpec.maxSnippetCount` row ends with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Corrected from the Discovery document: the `suggestions` field of `ImportCompletionSuggestionsRequest.InlineSource` reads "A list of all denylist entries to import.", the text of `ImportSuggestionDenyListEntriesRequest.InlineSource.entries`; its items are `CompletionSuggestion`, so this page writes completion suggestions (deny list entries are imported with `ImportSuggestionDenyListEntriesRequest`).
- Corrected from the Discovery document: the `projectId` field of the `FirestoreSource` schemas (v1, v1alpha and v1beta) reads "The project ID that the Cloud SQL source is in", the text of `CloudSqlSource.projectId`; this page writes "the Firestore source", the source that `FirestoreSource` describes.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Source inconsistency: the `rankingExpression` descriptions say "`is_nan(signal)` -- returns 0 if signal is NaN, 1 otherwise.", while the custom ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking, see `custom-ranking.md`) says "`is_nan(expression)`: When the expression evaluates to being NaN, such as when a signal is missing for a document, `1` is returned. Otherwise, `0` is returned."; the two are opposite, and neither text says which is current, so check the return value with the API version you use before a formula relies on it (for example the `0.3 * is_nan(keyword_similarity_score)` term of the second formula example).
- Source inconsistency: the `filter` description of `RecommendRequest` says that when the filter blocks all results "the API returns generic (unfiltered) popular Documents" unless `strictFiltering` is set to `true`, while its `params` description says "`strictFiltering`: Boolean. True by default. If set to `false`, the service returns generic (unfiltered) popular Documents instead of empty"; which applies when `params` is omitted is not stated, so set `params.strictFiltering` to `true` when you want only results that match the filter, or `false` when you want popular documents as a fallback.
- Source inconsistency: the `model` description of `RankRequest` lists only `semantic-ranker-512@latest` and calls it the default, while the ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking, see `ranking.md`) uses `semantic-ranker-default@latest` as the default and in its request examples; set `model` explicitly.
- Rewritten from the Discovery document: the `dataStoreSpecs` description says the field "is only considered for Engines with multiple data stores" and then "Unless it specifies exactly one data store, some request fields ... return an `INVALID_ARGUMENT` error."; the table begins that sentence with "On such an engine," so the restriction reads as one for engines with multiple data stores, as the preceding sentences describe.
- Shortened from the Discovery description: the `SearchRequest.DataStoreSpec` description ends with "Otherwise, an `INVALID_ARGUMENT` error is returned." without a condition; the `dataStoreSpecs` field of `SearchRequest` says that, unless it specifies exactly one data store, some request fields, such as `order_by` and `query_expansion_spec`, are not supported and return an `INVALID_ARGUMENT` error.
- Corrected from the Discovery document: the `orderBy` description of `FacetSpec.FacetKey` begins "The order in which documents are returned.", but its allowed values (`count desc`, `value desc`) order `SearchResponse.Facet.values`; the order of the documents is set by `SearchRequest.orderBy`.
- Added to the Discovery description: the `FULL` value of `reconciliationMode` is described as "Calculates diff and replaces the entire document dataset. Existing documents may be deleted if they are not present in the source location." (its `enumDescriptions` entry); the table repeats this where `autoGenerateIds` recommends `FULL` and in the `reconciliationMode` row, because an import of only new or changed documents in `FULL` mode can delete the others.
- Corrected from the Discovery document: the `gcsSource` description of `ImportSuggestionDenyListEntriesRequest` names the field `gcs_source.schema`, but `GcsSource` has no `schema` field; its fields are `dataSchema` and `inputUris` (proto `data_schema`), so the table writes `gcsSource.dataSchema`.
- Corrected from the Discovery document: the facet value descriptions give the interval example as `10, 20)` and the reference as `[SearchRequest.FacetSpec.FacetKey.intervals`, with brackets dropped; google/cloud/discoveryengine/v1beta/search_service.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto) reads `[10, 20)` (in interval notation, `10` included and `20` excluded) and links `SearchRequest.FacetSpec.FacetKey.intervals`.
- Corrected from the Discovery document: the `rankingExpression` descriptions flatten the list of supported functions into `Supported functions: * double * relevance_score * double * dotProduct(embedding_field_path)`; google/cloud/discoveryengine/v1beta/search_service.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto) has two list items, `double * relevance_score` and `double * dotProduct(embedding_field_path)`, each a coefficient multiplied by a function.
- Source inconsistency: for `RANK_BY_EMBEDDING`, the `rankingExpression` descriptions use `relevance_score` (the `Supported functions:` items `double * relevance_score` and `double * dotProduct(embedding_field_path)`), while the custom ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking, see `custom-ranking.md`) writes "(`double * relevanceScore`)"; the same guide lists `relevance_score` among the signals for `RANK_BY_FORMULA`. Check which spelling the API version you use accepts before you rely on it.
- Added to the Discovery description: the `force` description of `PurgeUserEventsRequest` says the field "is currently not supported" and that purge requests "will permanently delete all purgeable events", and describes what `force: false` will do "once the development is complete"; the table therefore states that today `force: false` or an omitted `force` still deletes the matching events. Confirm the `filter` before you send the request (see `references/user-events-autocomplete/manage-user-events.md`).
- Corrected from the Discovery document: the freshness `attributeValue` descriptions (boost control points) read "The value must be formatted as an XSD `dayTimeDuration` value (a restricted subset of an ISO 8601 duration value). The pattern for this is: `nDnM]`."; the bracketed parts of the pattern were dropped, and google/cloud/discoveryengine/v1beta/control.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/control.proto) and google/cloud/discoveryengine/v1beta/search_service.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto), googleapis commit 56eddd2, read "The pattern for this is: `[nD][T[nH][nM][nS]]`.". The XSD wording does not match the pattern: the lexical form of the XSD `dayTimeDuration` type (https://www.w3.org/TR/xmlschema11-2/#dayTimeDuration) requires a leading `P`, while the pattern, the examples of some of the same descriptions (`5D`, `3DT12H30M`, `T24H`) and the boost search results guide (`2DT12H`, https://docs.cloud.google.com/generative-ai-app-builder/docs/boost-search-results, see `boost-search-results.md`) have none, so this page states the product notation; neither source says whether the API also accepts the `P` form.
- Adapted from the Discovery document: `mediaProgressDuration` is a `google.protobuf.Duration` (`format: google-duration`); the description sets its proto field `seconds`, and in REST JSON a Duration is a string of seconds ending in `s` (the protobuf JSON mapping, https://protobuf.dev/programming-guides/json/), so this page adds `"mediaProgressDuration": "90s"`.
- Corrected from the Discovery document: the second `rankingExpression` formula example, `0.2 * exp(fill_nan(semantic_similarity_score, 0)) + 0.3 * is_nan(keyword_similarity_score)`, is explained as adding "constant 0.3 adjustment to the final score if `semantic_similarity_score` is NaN"; its `is_nan` term tests `keyword_similarity_score`, so this page names that signal and does not say for which value the 0.3 is added.
- Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:'ANY("king kong")'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\"persona_A\")"` on that page).
- Corrected from the Discovery document: the `rankingExpression` descriptions spell the signal `semantic_smilarity_score` in two of the example explanations; the same descriptions list the supported signal as `semantic_similarity_score`, which this page uses.
- Deprecated: `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSnippetSpec.maxSnippetCount` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "To control snippet return, use `return_snippet` field." REST JSON field name of the replacement (a separate field with its own type; see its row): `returnSnippet` (`return_snippet` in the description).
- Deprecated: `GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpecSnippetSpec.referenceOnly` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

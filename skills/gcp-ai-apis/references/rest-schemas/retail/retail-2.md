---
source:
  - https://retail.googleapis.com/$discovery/rest?version=v2
  - https://retail.googleapis.com/$discovery/rest?version=v2beta
  - https://retail.googleapis.com/$discovery/rest?version=v2alpha
---

# AI Commerce Search API message schemas (retail) (part 2/4)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/retail/`.

### `GoogleCloudRetailV2SearchRequestConversationalSearchSpecUserAnswer`

- This field specifies the current user answer during the conversational search. This can be either user selected from suggested answers or user input plain text.
- Version: v2

### `GoogleCloudRetailV2SearchRequestConversationalSearchSpecUserAnswerSelectedAnswer`

- This field specifies the selected answers during the conversational search.
- Version: v2

### `GoogleCloudRetailV2SearchRequestDynamicFacetSpec`

- The specifications of dynamically generated facets.
- Version: v2

### `GoogleCloudRetailV2SearchRequestFacetSpec`

- A facet specification to perform faceted search.
- Version: v2

### `GoogleCloudRetailV2SearchRequestFacetSpecFacetKey`

- Specifies how a facet is computed.
- Version: v2

### `GoogleCloudRetailV2SearchRequestPersonalizationSpec`

- The specification for personalization.
- Version: v2

### `GoogleCloudRetailV2SearchRequestQueryExpansionSpec`

- Specification to determine under which conditions query expansion should occur.
- Version: v2

### `GoogleCloudRetailV2SearchRequestSpellCorrectionSpec`

- The specification for query spell correction.
- Version: v2

### `GoogleCloudRetailV2SearchRequestTileNavigationSpec`

- This field specifies tile navigation related parameters.
- Version: v2

### `GoogleCloudRetailV2SearchResponse`

- Response message for SearchService.Search method.
- Version: v2

### `GoogleCloudRetailV2SearchResponseConversationalSearchResult`

- This field specifies all related information that is needed on client side for UI rendering of conversational retail search.
- Version: v2

### `GoogleCloudRetailV2SearchResponseConversationalSearchResultAdditionalFilter`

- Additional filter that client side need to apply.
- Version: v2

### `GoogleCloudRetailV2SearchResponseConversationalSearchResultSuggestedAnswer`

- Suggested answers to the follow-up question.
- Version: v2

### `GoogleCloudRetailV2SearchResponseFacet`

- A facet result.
- Version: v2

### `GoogleCloudRetailV2SearchResponseFacetFacetValue`

- A facet value which contains value names and their count.
- Version: v2

### `GoogleCloudRetailV2SearchResponseQueryExpansionInfo`

- Information describing query expansion including whether expansion has occurred.
- Version: v2

### `GoogleCloudRetailV2SearchResponseSearchResult`

- Represents the search results.
- Version: v2

### `GoogleCloudRetailV2SearchResponseTileNavigationResult`

- This field specifies all related information for tile navigation that will be used in client side.
- Version: v2

### `GoogleCloudRetailV2ServingConfig`

- Configures metadata that is used to generate serving time results (e.g. search results or recommendation predictions).
- Version: v2

### `GoogleCloudRetailV2SetDefaultBranchRequest`

- Request message to set a specified branch as new default_branch.
- Version: v2

### `GoogleCloudRetailV2SetInventoryMetadata`

- Metadata related to the progress of the SetInventory operation. Currently empty because there is no meaningful metadata populated from the ProductService.SetInventory method.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2SetInventoryRequest`

- Request message for ProductService.SetInventory method.
- Version: v2

### `GoogleCloudRetailV2SetInventoryResponse`

- Response of the SetInventoryRequest. Currently empty because there is no meaningful response populated from the ProductService.SetInventory method.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2StringList`

- A list of string values.
- Version: v2

### `GoogleCloudRetailV2Tile`

- This field specifies the tile information including an attribute key, attribute value. More fields will be added in the future, eg: product id or product counts, etc.
- Version: v2

### `GoogleCloudRetailV2TuneModelMetadata`

- Metadata associated with a tune operation.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2TuneModelRequest`

- Request to manually start a tuning process now (instead of waiting for the periodically scheduled tuning to happen).
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2TuneModelResponse`

- Response associated with a tune operation.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2UpdateGenerativeQuestionConfigRequest`

- Request for UpdateGenerativeQuestionConfig method.
- Version: v2

### `GoogleCloudRetailV2UserEvent`

- UserEvent captures all metadata information AI Commerce Search API needs to know about how end users interact with customers' website.
- Version: v2

### `GoogleCloudRetailV2UserEventImportSummary`

- A summary of import result. The UserEventImportSummary summarizes the import status for user events.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2UserEventInlineSource`

- The inline source for the input config for ImportUserEvents method.
- Version: v2

### `GoogleCloudRetailV2UserEventInputConfig`

- The input config source for user events.
- Version: v2

### `GoogleCloudRetailV2UserInfo`

- Information of an end user.
- Version: v2

### `GoogleCloudRetailV2alphaAcceptTermsRequest`

- Request for AcceptTerms method.
- Version: v2alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2alphaAddCatalogAttributeRequest`

- Request for CatalogService.AddCatalogAttribute method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaAddControlRequest`

- Request for AddControl method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaAddFulfillmentPlacesMetadata`

- Metadata related to the progress of the AddFulfillmentPlaces operation. Currently empty because there is no meaningful metadata populated from the ProductService.AddFulfillmentPlaces method.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2alphaAddFulfillmentPlacesRequest`

- Request message for ProductService.AddFulfillmentPlaces method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaAddFulfillmentPlacesResponse`

- Response of the AddFulfillmentPlacesRequest. Currently empty because there is no meaningful response populated from the ProductService.AddFulfillmentPlaces method.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2alphaAddLocalInventoriesMetadata`

- Metadata related to the progress of the AddLocalInventories operation. Currently empty because there is no meaningful metadata populated from the ProductService.AddLocalInventories method.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2alphaAddLocalInventoriesRequest`

- Request message for ProductService.AddLocalInventories method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaAddLocalInventoriesResponse`

- Response of the ProductService.AddLocalInventories API. Currently empty because there is no meaningful response populated from the ProductService.AddLocalInventories method.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2alphaAlertConfig`

- Project level alert config.
- Version: v2alpha

### `GoogleCloudRetailV2alphaAlertConfigAlertPolicy`

- Alert policy for a customer.
- Version: v2alpha

### `GoogleCloudRetailV2alphaAlertConfigAlertPolicyRecipient`

- Recipient contact information.
- Version: v2alpha

### `GoogleCloudRetailV2alphaAttributesConfig`

- Catalog level attribute config.
- Version: v2alpha

### `GoogleCloudRetailV2alphaAudience`

- An intended audience of the Product for whom it's sold.
- Version: v2alpha

### `GoogleCloudRetailV2alphaBatchRemoveCatalogAttributesRequest`

- Request for CatalogService.BatchRemoveCatalogAttributes method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaBatchRemoveCatalogAttributesResponse`

- Response of the CatalogService.BatchRemoveCatalogAttributes.
- Version: v2alpha

### `GoogleCloudRetailV2alphaBatchUpdateGenerativeQuestionConfigsRequest`

- Request for BatchUpdateGenerativeQuestionConfig method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaBatchUpdateGenerativeQuestionConfigsResponse`

- Aggregated response for UpdateGenerativeQuestionConfig method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaBigQueryOutputResult`

- A BigQuery output result.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaBigQuerySource`

- BigQuery source import data from.
- Version: v2alpha

### `GoogleCloudRetailV2alphaBranch`

- A data branch that stores all instances of Products.
- Version: v2alpha

### `GoogleCloudRetailV2alphaBranchProductCountStatistic`

- A statistic about the number of products in a branch.
- Version: v2alpha

### `GoogleCloudRetailV2alphaBranchQualityMetric`

- Metric measured on a group of Products against a certain quality requirement. Contains the number of products that pass the check and the number of products that don't.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCatalog`

- The catalog configuration.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCatalogAttribute`

- Catalog level attribute config for an attribute. For example, if customers want to enable/disable facet for a specific attribute.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCatalogAttributeFacetConfig`

- Possible options for the facet that corresponds to the current attribute config.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCatalogAttributeFacetConfigIgnoredFacetValues`

- Facet values to ignore on facets during the specified time range for the given SearchResponse.Facet.key attribute.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCatalogAttributeFacetConfigMergedFacet`

- The current facet key (i.e. attribute config) maps into the merged_facet_key. A facet key can have at most one child. The current facet key and the merged facet key need both to be textual custom attributes or both numerical custom attributes (same type).
- Version: v2alpha

### `GoogleCloudRetailV2alphaCatalogAttributeFacetConfigMergedFacetValue`

- Replaces a set of textual facet values by the same (possibly different) merged facet value. Each facet value should appear at most once as a value per CatalogAttribute. This feature is available only for textual custom attributes.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCatalogAttributeFacetConfigRerankConfig`

- Options to rerank based on facet values engaged by the user for the current key. That key needs to be a custom textual key and facetable. To use this control, you also need to pass all the facet keys engaged by the user in the request using the field \[SearchRequest.FacetSpec\]. In particular, if you don't pass the facet keys engaged that you want to rerank on, this control won't be effective. Moreover, to obtain better results, the facet values that you want to rerank on should be close to English (ideally made of words, underscores, and spaces).
- Version: v2alpha

### `GoogleCloudRetailV2alphaCollectUserEventRequest`

- Request message for CollectUserEvent method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaColorInfo`

- The color information of a Product.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCompleteQueryResponse`

- Response of the autocomplete query.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCompleteQueryResponseAgentPrompt`

- A conversational prompt to trigger agents like Shopping Agent.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCompleteQueryResponseAttributeResult`

- Resource that represents attribute results.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCompleteQueryResponseCompletionResult`

- Resource that represents completion results.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCompleteQueryResponseRecentSearchResult`

- Deprecated: Recent search of this user.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCompletionConfig`

- Catalog level autocomplete config for customers to customize autocomplete feature's settings.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCompletionDataInputConfig`

- The input config source for completion data.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCompletionDetail`

- Detailed completion information including completion attribution token and clicked completion info.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCondition`

- Metadata that is used to define a condition that triggers an action. A valid condition must specify at least one of 'query_terms' or 'products_filter'. If multiple fields are specified, the condition is met if all the fields are satisfied e.g. if a set of query terms and product_filter are set, then only items matching the product_filter for requests with a query matching the query terms wil get boosted.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConditionQueryTerm`

- Query terms that we want to match on.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConditionTimeRange`

- Used for time-dependent conditions. Example: Want to have rule applied for week long sale.
- Version: v2alpha

### `GoogleCloudRetailV2alphaControl`

- Configures dynamic metadata that can be linked to a ServingConfig and affect search or recommendation results at serving time.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchCustomizationConfig`

- The public proto to represent the conversational search customization config. It will be converted to the internal proto in the backend.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchRequest`

- Request message for ConversationalSearchService.ConversationalSearch method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchRequestConversationalFilteringSpec`

- This field specifies all conversational filtering related parameters addition to conversational retail search.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchRequestSearchParams`

- Search parameters.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchRequestUserAnswer`

- This field specifies the current user answer during the conversational filtering search. This can be either user selected from suggested answers or user input plain text.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchRequestUserAnswerSelectedAnswer`

- This field specifies the selected answers during the conversational search.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchResponse`

- Response message for ConversationalSearchService.ConversationalSearch method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchResponseConversationalFilteringResult`

- This field specifies all related information that is needed on client side for UI rendering of conversational filtering search.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchResponseConversationalFilteringResultAdditionalFilter`

- Additional filter that client side need to apply.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchResponseFollowupQuestion`

- The conversational followup question generated for Intent refinement.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchResponseFollowupQuestionSuggestedAnswer`

- Suggested answers to the follow-up question. If it's numerical attribute, only ProductAttributeInterval will be set. If it's textual attribute, only productAttributeValue will be set.
- Version: v2alpha

### `GoogleCloudRetailV2alphaConversationalSearchResponseRefinedSearch`

- The proposed refined search for intent-refinement/bundled shopping conversation. When using CONVERSATIONAL_FILTER_ONLY mode, the refined_query from search response will be populated here.
- Version: v2alpha

### `GoogleCloudRetailV2alphaCreateMerchantCenterAccountLinkMetadata`

- Common metadata related to the progress of the operations.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaCreateModelMetadata`

- Metadata associated with a create operation.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaCustomAttribute`

- A custom attribute that is not explicitly modeled in Product.
- Version: v2alpha

### `GoogleCloudRetailV2alphaDoubleList`

- A message with a list of double values.
- Version: v2alpha

### `GoogleCloudRetailV2alphaEnrollSolutionMetadata`

- Metadata related to the EnrollSolution method. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2alphaEnrollSolutionRequest`

- Request for EnrollSolution method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaEnrollSolutionResponse`

- Response for EnrollSolution method.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaExperimentInfo`

- Metadata for active A/B testing experiment.
- Version: v2alpha

### `GoogleCloudRetailV2alphaExperimentInfoServingConfigExperiment`

- Metadata for active serving config A/B tests.
- Version: v2alpha

### `GoogleCloudRetailV2alphaExportAnalyticsMetricsRequest`

- Request message for the `ExportAnalyticsMetrics` method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaExportAnalyticsMetricsResponse`

- Response of the ExportAnalyticsMetricsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaExportErrorsConfig`

- Configuration of destination for Export related errors.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaExportMetadata`

- Metadata related to the progress of the Export operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaExportProductsRequest`

- Request message for ExportProducts method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaExportProductsResponse`

- Response of the ExportProductsRequest. If the long running operation is done, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaExportUserEventsRequest`

- Request message for the `ExportUserEvents` method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaExportUserEventsResponse`

- Response of the ExportUserEventsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaFulfillmentInfo`

- Fulfillment information, such as the store IDs for in-store pickup or region IDs for different shipping methods.
- Version: v2alpha

### `GoogleCloudRetailV2alphaGcsOutputResult`

- A Gcs output result.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaGcsSource`

- Google Cloud Storage location for input content.
- Version: v2alpha

### `GoogleCloudRetailV2alphaGenerativeQuestionConfig`

- Configuration for a single generated question.
- Version: v2alpha

### `GoogleCloudRetailV2alphaGenerativeQuestionsFeatureConfig`

- Configuration for overall generative question feature state.
- Version: v2alpha

### `GoogleCloudRetailV2alphaGetDefaultBranchResponse`

- Response message of CatalogService.GetDefaultBranch.
- Version: v2alpha

### `GoogleCloudRetailV2alphaImage`

- Product image. Recommendations AI and Retail Search use product images to improve prediction and search results. Product images can be returned in results, and are shown in prediction or search previews in the console. Please try to provide correct product images and avoid using images with size too small.
- Version: v2alpha

### `GoogleCloudRetailV2alphaImportCompletionDataRequest`

- Request message for ImportCompletionData methods.
- Version: v2alpha

### `GoogleCloudRetailV2alphaImportCompletionDataResponse`

- Response of the ImportCompletionDataRequest. If the long running operation is done, this message is returned by the google.longrunning.Operations.response field if the operation is successful.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaImportErrorsConfig`

- Configuration of destination for Import related errors.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaImportMetadata`

- Metadata related to the progress of the Import operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaImportProductsRequest`

- Request message for Import methods.
- Version: v2alpha

### `GoogleCloudRetailV2alphaImportProductsResponse`

- Response of the ImportProductsRequest. If the long running operation is done, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaImportUserEventsRequest`

- Request message for the ImportUserEvents request.
- Version: v2alpha

### `GoogleCloudRetailV2alphaImportUserEventsResponse`

- Response of the ImportUserEventsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaIntentClassificationConfig`

- The public proto to represent the intent classification config. It will be converted to the internal proto in the backend.
- Version: v2alpha

### `GoogleCloudRetailV2alphaIntentClassificationConfigExample`

- An example for intent classification.
- Version: v2alpha

### `GoogleCloudRetailV2alphaIntentClassificationConfigInlineForceIntent`

- An inline force intent classification configuration.
- Version: v2alpha

### `GoogleCloudRetailV2alphaIntentClassificationConfigInlineSource`

- Inline source for intent classifications.
- Version: v2alpha

### `GoogleCloudRetailV2alphaInterval`

- A floating point interval.
- Version: v2alpha

### `GoogleCloudRetailV2alphaListBranchesResponse`

- Response for BranchService.ListBranches method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaListCatalogsResponse`

- Response for CatalogService.ListCatalogs method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaListControlsResponse`

- Response for ListControls method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaListEnrolledSolutionsResponse`

- Response for ListEnrolledSolutions method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaListGenerativeQuestionConfigsResponse`

- Response for ListQuestions method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaListMerchantCenterAccountLinksResponse`

- Response for MerchantCenterAccountLinkService.ListMerchantCenterAccountLinks method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaListModelsResponse`

- Response to a ListModelRequest.
- Version: v2alpha

### `GoogleCloudRetailV2alphaListProductsResponse`

- Response message for ProductService.ListProducts method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaListServingConfigsResponse`

- Response for ListServingConfigs method.
- Version: v2alpha

### `GoogleCloudRetailV2alphaLocalInventory`

- The inventory information at a place (e.g. a store) identified by a place ID.
- Version: v2alpha

### `GoogleCloudRetailV2alphaLoggingConfig`

- Project level logging config to control what level of log will be generated and written to Cloud Logging.
- Version: v2alpha

### `GoogleCloudRetailV2alphaLoggingConfigLogGenerationRule`

- The logging configurations for services supporting log generation.
- Version: v2alpha

### `GoogleCloudRetailV2alphaLoggingConfigServiceLogGenerationRule`

- The granular logging configurations for supported services.
- Version: v2alpha

### `GoogleCloudRetailV2alphaMerchantCenterAccountLink`

- Represents a link between a Merchant Center account and a branch. After a link is established, products from the linked Merchant Center account are streamed to the linked branch.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaMerchantCenterAccountLinkMerchantCenterFeedFilter`

- Merchant Center Feed filter criterion.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaMerchantCenterFeedFilter`

- Merchant Center Feed filter criterion.
- Version: v2alpha

### `GoogleCloudRetailV2alphaMerchantCenterLink`

- Represents a link between a Merchant Center account and a branch. After a link is established, products from the linked Merchant Center account are streamed to the linked branch.
- Version: v2alpha

### `GoogleCloudRetailV2alphaMerchantCenterLinkingConfig`

- Configures Merchant Center linking. Links contained in the config will be used to sync data from a Merchant Center account to a Cloud Retail branch.
- Version: v2alpha

### `GoogleCloudRetailV2alphaModel`

- Metadata that describes the training and serving parameters of a Model. A Model can be associated with a ServingConfig and then queried through the Predict API.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaModelFrequentlyBoughtTogetherFeaturesConfig`

- Additional configs for the frequently-bought-together model type.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaModelModelFeaturesConfig`

- Additional model features config.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaModelPageOptimizationConfig`

- The PageOptimizationConfig for model training. This determines how many panels to optimize for, and which serving configs to consider for each panel. The purpose of this model is to optimize which ServingConfig to show on which panels in way that optimizes the visitors shopping journey.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaModelPageOptimizationConfigCandidate`

- A candidate to consider for a given panel. Currently only ServingConfig are valid candidates.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2alphaModelPageOptimizationConfigPanel`

- An individual panel with a list of ServingConfigs to consider for it.
- Version: v2 (the Discovery document version; the type name carries `V2alpha`, see Notes) (same fields in v2beta, v2alpha)

### Shape of `GoogleCloudRetailV2SearchRequestConversationalSearchSpecUserAnswer`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "selectedAnswer": "GoogleCloudRetailV2SearchRequestConversationalSearchSpecUserAnswerSelectedAnswer",
  "textAnswer": "string"
}
```

### Example `GoogleCloudRetailV2SearchRequestConversationalSearchSpecUserAnswer` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "selectedAnswer": {},
  "textAnswer": ""
}
```

## Options / Props

### `GoogleCloudRetailV2SearchRequestConversationalSearchSpecUserAnswer` fields

| Field | Type | Description |
|---|---|---|
| `selectedAnswer` | GoogleCloudRetailV2SearchRequestConversationalSearchSpecUserAnswerSelectedAnswer | This field specifies the selected attributes during the conversational search. This should be a subset of SearchResponse.ConversationalSearchResult.suggested_answers. |
| `textAnswer` | string | This field specifies the incremental input text from the user during the conversational search. |

### `GoogleCloudRetailV2SearchRequestConversationalSearchSpecUserAnswerSelectedAnswer` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2ProductAttributeValue | This field specifies the selected answer which is a attribute key-value. |
| `productAttributeValues` | `array<GoogleCloudRetailV2ProductAttributeValue>` | This field is deprecated and should not be set. |

### `GoogleCloudRetailV2SearchRequestDynamicFacetSpec` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Mode of the DynamicFacet feature. Defaults to Mode.DISABLED if it's unset. Values: `MODE_UNSPECIFIED`, `DISABLED`, `ENABLED`. |

### `GoogleCloudRetailV2SearchRequestFacetSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableDynamicPosition` | boolean | Enables dynamic position for this facet. If set to true, the position of this facet among all facets in the response is determined by Google Retail Search. It is ordered together with dynamic facets if dynamic facets is enabled. If set to false, the position of this facet in the response is the same as in the request, and it is ranked before the facets with dynamic position enable and all dynamic facets. For example, you may always want to have rating facet returned in the response, but it's not necessarily to always display the rating facet at the top. In that case, you can set enable_dynamic_position to true so that the position of rating facet in response is determined by Google Retail Search. Another example, assuming you have the following facets in the request: \* "rating", enable_dynamic_position = true \* "price", enable_dynamic_position = false \* "brands", enable_dynamic_position = false And also you have a dynamic facets enable, which generates a facet "gender". Then, the final order of the facets in the response can be ("price", "brands", "rating", "gender") or ("price", "brands", "gender", "rating") depends on how Google Retail Search orders "gender" and "rating" facets. However, notice that "price" and "brands" are always ranked at first and second position because their enable_dynamic_position values are false. |
| `excludedFilterKeys` | `array<string>` | List of keys to exclude when faceting. By default, FacetKey.key is not excluded from the filter unless it is listed in this field. Listing a facet key in this field allows its values to appear as facet results, even when they are filtered out of search results. Using this field does not affect what search results are returned. For example, suppose there are 100 products with the color facet "Red" and 200 products with the color facet "Blue". A query containing the filter "colorFamilies:ANY("Red")" and having "colorFamilies" as FacetKey.key would by default return only "Red" products in the search results, and also return "Red" with count 100 as the only color facet. Although there are also blue products available, "Blue" would not be shown as an available facet value. If "colorFamilies" is listed in "excludedFilterKeys", then the query returns the facet values "Red" with count 100 and "Blue" with count 200, because the "colorFamilies" key is now excluded from the filter. Because this field doesn't affect search results, the search results are still correctly filtered to return only "Red" products. A maximum of 100 values are allowed. Otherwise, an INVALID_ARGUMENT error is returned. |
| `facetKey` | GoogleCloudRetailV2SearchRequestFacetSpecFacetKey | Required. The facet key specification. |
| `limit` | integer (int32) | Maximum of facet values that should be returned for this facet. If unspecified, defaults to 50. The maximum allowed value is 300. Values above 300 will be coerced to 300. If this field is negative, an INVALID_ARGUMENT is returned. |

### `GoogleCloudRetailV2SearchRequestFacetSpecFacetKey` fields

| Field | Type | Description |
|---|---|---|
| `caseInsensitive` | boolean | True to make facet keys case insensitive when getting faceting values with prefixes or contains; false otherwise. |
| `contains` | `array<string>` | Only get facet values that contains the given strings. For example, suppose "categories" has three values "Women > Shoe", "Women > Dress" and "Men > Shoe". If set "contains" to "Shoe", the "categories" facet gives only "Women > Shoe" and "Men > Shoe". Only supported on textual fields. Maximum is 10. |
| `intervals` | `array<GoogleCloudRetailV2Interval>` | Set only if values should be bucketized into intervals. Must be set for facets with numerical values. Must not be set for facet with text values. Maximum number of intervals is 40. For all numerical facet keys that appear in the list of products from the catalog, the percentiles 0, 10, 30, 50, 70, 90, and 100 are computed from their distribution weekly. If the model assigns a high score to a numerical facet key and its intervals are not specified in the search request, these percentiles become the bounds for its intervals and are returned in the response. If the facet key intervals are specified in the request, then the specified intervals are returned instead. |
| `key` | string | Required. Supported textual and numerical facet keys in Product object, over which the facet values are computed. Facet key is case-sensitive. Allowed facet keys when FacetKey.query is not specified: \* textual_field = \* "brands" \* "categories" \* "genders" \* "ageGroups" \* "availability" \* "colorFamilies" \* "colors" \* "sizes" \* "materials" \* "patterns" \* "conditions" \* "attributes.key" \* "pickupInStore" \* "shipToStore" \* "sameDayDelivery" \* "nextDayDelivery" \* "customFulfillment1" \* "customFulfillment2" \* "customFulfillment3" \* "customFulfillment4" \* "customFulfillment5" \* "inventory(place_id,attributes.key)" \* numerical_field = \* "price" \* "discount" \* "rating" \* "ratingCount" \* "attributes.key" \* "inventory(place_id,price)" \* "inventory(place_id,original_price)" \* "inventory(place_id,attributes.key)" |
| `orderBy` | string | The order in which SearchResponse.Facet.values are returned. Allowed values are: \* "count desc", which means order by SearchResponse.Facet.values.count descending. \* "value desc", which means order by SearchResponse.Facet.values.value descending. Only applies to textual facets. If not set, textual values are sorted in natural order (https://en.wikipedia.org/wiki/Natural_sort_order); numerical intervals are sorted in the order given by FacetSpec.FacetKey.intervals; FulfillmentInfo.place_ids are sorted in the order given by FacetSpec.FacetKey.restricted_values. |
| `prefixes` | `array<string>` | Only get facet values that start with the given string prefix. For example, suppose "categories" has three values "Women > Shoe", "Women > Dress" and "Men > Shoe". If set "prefixes" to "Women", the "categories" facet gives only "Women > Shoe" and "Women > Dress". Only supported on textual fields. Maximum is 10. |
| `query` | string | The query that is used to compute facet for the given facet key. When provided, it overrides the default behavior of facet computation. The query syntax is the same as a filter expression. See SearchRequest.filter for detail syntax and limitations. Notice that there is no limitation on FacetKey.key when query is specified. In the response, SearchResponse.Facet.values.value is always "1" and SearchResponse.Facet.values.count is the number of results that match the query. For example, you can set a customized facet for "shipToStore", where FacetKey.key is "customizedShipToStore", and FacetKey.query is "availability: ANY(\\"IN_STOCK\\") AND shipToStore: ANY(\\"123\\")". Then the facet counts the products that are both in stock and ship to store "123". |
| `restrictedValues` | `array<string>` | Only get facet for the given restricted values. For example, when using "pickupInStore" as key and set restricted values to \["store123", "store456"\], only facets for "store123" and "store456" are returned. Only supported on predefined textual fields, custom textual attributes and fulfillments. Maximum is 20. Must be set for the fulfillment facet keys: \* pickupInStore \* shipToStore \* sameDayDelivery \* nextDayDelivery \* customFulfillment1 \* customFulfillment2 \* customFulfillment3 \* customFulfillment4 \* customFulfillment5 |
| `returnMinMax` | boolean | Returns the min and max value for each numerical facet intervals. Ignored for textual facets. |

### `GoogleCloudRetailV2SearchRequestPersonalizationSpec` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Defaults to Mode.AUTO. Values: `MODE_UNSPECIFIED`, `AUTO`, `DISABLED`. |

### `GoogleCloudRetailV2SearchRequestQueryExpansionSpec` fields

| Field | Type | Description |
|---|---|---|
| `condition` | string enum | The condition under which query expansion should occur. Default to Condition.DISABLED. Values: `CONDITION_UNSPECIFIED`, `DISABLED`, `AUTO`. |
| `pinUnexpandedResults` | boolean | Whether to pin unexpanded results. The default value is false. If this field is set to true, unexpanded products are always at the top of the search results, followed by the expanded results. |

### `GoogleCloudRetailV2SearchRequestSpellCorrectionSpec` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | The mode under which spell correction should take effect to replace the original search query. Default to Mode.AUTO. Values: `MODE_UNSPECIFIED`, `SUGGESTION_ONLY`, `AUTO`. |

### `GoogleCloudRetailV2SearchRequestTileNavigationSpec` fields

| Field | Type | Description |
|---|---|---|
| `appliedTiles` | `array<GoogleCloudRetailV2Tile>` | This optional field specifies the tiles which are already clicked in client side. While the feature works without this field set, particularly for an initial query, it is highly recommended to set this field because it can improve the quality of the search response and removes possible duplicate tiles. NOTE: This field is not being used for filtering search products. Client side should also put all the applied tiles in SearchRequest.filter. |
| `tileNavigationRequested` | boolean | This field specifies whether the customer would like to request tile navigation. |

### `GoogleCloudRetailV2SearchResponse` fields

| Field | Type | Description |
|---|---|---|
| `appliedControls` | `array<string>` | The fully qualified resource name of applied controls (https://cloud.google.com/retail/docs/serving-control-rules). |
| `attributionToken` | string | A unique search token. This should be included in the UserEvent logs resulting from this search, which enables accurate attribution of search model performance. |
| `conversationalSearchResult` | GoogleCloudRetailV2SearchResponseConversationalSearchResult | This field specifies all related information that is needed on client side for UI rendering of conversational retail search. |
| `correctedQuery` | string | Contains the spell corrected query, if found. The search results are based on corrected_query by default. However, if SearchRequest.SpellCorrectionSpec.mode is set to SearchRequest.SpellCorrectionSpec.Mode.SUGGESTION_ONLY, the original query is used for search. |
| `experimentInfo` | `array<GoogleCloudRetailV2ExperimentInfo>` | Metadata related to A/B testing experiment associated with this response. Only exists when an experiment is triggered. |
| `facets` | `array<GoogleCloudRetailV2SearchResponseFacet>` | Results of facets requested by user. |
| `invalidConditionBoostSpecs` | `array<GoogleCloudRetailV2SearchRequestBoostSpecConditionBoostSpec>` | The invalid SearchRequest.BoostSpec.condition_boost_specs that are not applied during serving. |
| `nextPageToken` | string | A token that can be sent as SearchRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name). |
| `pinControlMetadata` | GoogleCloudRetailV2PinControlMetadata | Metadata for pin controls which were applicable to the request. This contains two map fields, one for all matched pins and one for pins which were matched but not applied. The two maps are keyed by pin position, and the values are the product ids which were matched to that pin. |
| `queryExpansionInfo` | GoogleCloudRetailV2SearchResponseQueryExpansionInfo | Query expansion information for the returned results. |
| `redirectUri` | string | The URI of a customer-defined redirect page. If redirect action is triggered, no search is performed, and only redirect_uri and attribution_token are set in the response. |
| `results` | `array<GoogleCloudRetailV2SearchResponseSearchResult>` | A list of matched items. The order represents the ranking. |
| `tileNavigationResult` | GoogleCloudRetailV2SearchResponseTileNavigationResult | This field specifies all related information for tile navigation that will be used in client side. |
| `totalSize` | integer (int32) | The estimated total count of matched items irrespective of pagination. The count of results returned by pagination may be less than the total_size that matches. |

### `GoogleCloudRetailV2SearchResponseConversationalSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `additionalFilter` | GoogleCloudRetailV2SearchResponseConversationalSearchResultAdditionalFilter | This is the incremental additional filters implied from the current user answer. User should add the suggested addition filters to the previous SearchRequest.filter, and use the merged filter in the follow up search request. |
| `additionalFilters` | `array<GoogleCloudRetailV2SearchResponseConversationalSearchResultAdditionalFilter>` | This field is deprecated but will be kept for backward compatibility. There is expected to have only one additional filter and the value will be the same to the same as field `additional_filter`. |
| `conversationId` | string | Conversation UUID. This field will be stored in client side storage to maintain the conversation session with server and will be used for next search request's SearchRequest.ConversationalSearchSpec.conversation_id to restore conversation state in server. |
| `followupQuestion` | string | The follow-up question. e.g., `What is the color?` |
| `refinedQuery` | string | The current refined query for the conversational search. This field will be used in customer UI that the query in the search bar should be replaced with the refined query. For example, if SearchRequest.query is `dress` and next SearchRequest.ConversationalSearchSpec.UserAnswer.text_answer is `red color`, which does not match any product attribute value filters, the refined query will be `dress, red color`. |
| `suggestedAnswers` | `array<GoogleCloudRetailV2SearchResponseConversationalSearchResultSuggestedAnswer>` | The answer options provided to client for the follow-up question. |

### `GoogleCloudRetailV2SearchResponseConversationalSearchResultAdditionalFilter` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2ProductAttributeValue | Product attribute value, including an attribute key and an attribute value. Other types can be added here in the future. |

### `GoogleCloudRetailV2SearchResponseConversationalSearchResultSuggestedAnswer` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2ProductAttributeValue | Product attribute value, including an attribute key and an attribute value. Other types can be added here in the future. |

### `GoogleCloudRetailV2SearchResponseFacet` fields

| Field | Type | Description |
|---|---|---|
| `dynamicFacet` | boolean | Whether the facet is dynamically generated. |
| `key` | string | The key for this facet. E.g., "colorFamilies" or "price" or "attributes.attr1". |
| `values` | `array<GoogleCloudRetailV2SearchResponseFacetFacetValue>` | The facet values for this field. |

### `GoogleCloudRetailV2SearchResponseFacetFacetValue` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Number of items that have this facet value. |
| `interval` | GoogleCloudRetailV2Interval | Interval value for a facet, such as \[10, 20) for facet "price". |
| `maxValue` | number (double) | The maximum value in the FacetValue.interval. Only supported on numerical facets and returned if SearchRequest.FacetSpec.FacetKey.return_min_max is true. |
| `minValue` | number (double) | The minimum value in the FacetValue.interval. Only supported on numerical facets and returned if SearchRequest.FacetSpec.FacetKey.return_min_max is true. |
| `value` | string | Text value of a facet, such as "Black" for facet "colorFamilies". |

### `GoogleCloudRetailV2SearchResponseQueryExpansionInfo` fields

| Field | Type | Description |
|---|---|---|
| `expandedQuery` | boolean | Bool describing whether query expansion has occurred. |
| `pinnedResultCount` | string (int64) | Number of pinned results. This field will only be set when expansion happens and SearchRequest.QueryExpansionSpec.pin_unexpanded_results is set to true. |

### `GoogleCloudRetailV2SearchResponseSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Product.id of the searched Product. |
| `matchingVariantCount` | integer (int32) | The count of matched variant Products. |
| `matchingVariantFields` | `map<string, string (google-fieldmask)>` | If a variant Product matches the search query, this map indicates which Product fields are matched. The key is the Product.name, the value is a field mask of the matched Product fields. If matched attributes cannot be determined, this map will be empty. For example, a key "sku1" with field mask "products.color_info" indicates there is a match between "sku1" ColorInfo and the query. |
| `modelScores` | `map<string, GoogleCloudRetailV2DoubleList>` | Google provided available scores. |
| `personalLabels` | `array<string>` | Specifies previous events related to this product for this user based on UserEvent with same SearchRequest.visitor_id or UserInfo.user_id. This is set only when SearchRequest.PersonalizationSpec.mode is SearchRequest.PersonalizationSpec.Mode.AUTO. Possible values: \* `purchased`: Indicates that this product has been purchased before. |
| `product` | GoogleCloudRetailV2Product | The product data snippet in the search response. Only Product.name is guaranteed to be populated. Product.variants contains the product variants that match the search query. If there are multiple product variants matching the query, top 5 most relevant product variants are returned and ordered by relevancy. If relevancy can be deternmined, use matching_variant_fields to look up matched product variants fields. If relevancy cannot be determined, e.g. when searching "shoe" all products in a shoe product can be a match, 5 product variants are returned but order is meaningless. |
| `variantRollupValues` | `map<string, any>` | The rollup matching variant Product attributes. The key is one of the SearchRequest.variant_rollup_keys. The values are the merged and de-duplicated Product attributes. Notice that the rollup values are respect filter. For example, when filtering by "colorFamilies:ANY(\\"red\\")" and rollup "colorFamilies", only "red" is returned. For textual and numerical attributes, the rollup values is a list of string or double values with type google.protobuf.ListValue. For example, if there are two variants with colors "red" and "blue", the rollup values are { key: "colorFamilies" value { list_value { values { string_value: "red" } values { string_value: "blue" } } } } For FulfillmentInfo, the rollup values is a double value with type google.protobuf.Value. For example, `{key: "pickupInStore.store1" value { number_value: 10 }}` means a there are 10 variants in this product are available in the store "store1". |

### `GoogleCloudRetailV2SearchResponseTileNavigationResult` fields

| Field | Type | Description |
|---|---|---|
| `tiles` | `array<GoogleCloudRetailV2Tile>` | The current tiles that are used for tile navigation, sorted by engagement. |

### `GoogleCloudRetailV2ServingConfig` fields

| Field | Type | Description |
|---|---|---|
| `boostControlIds` | `array<string>` | Condition boost specifications. If a product matches multiple conditions in the specifications, boost scores from these specifications are all applied and combined in a non-linear way. Maximum number of specifications is 100. Notice that if both ServingConfig.boost_control_ids and SearchRequest.boost_spec are set, the boost conditions from both places are evaluated. If a search request matches multiple boost conditions, the final boost score is equal to the sum of the boost scores from all matched boost conditions. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `displayName` | string | Required. The human readable serving config display name. Used in Retail UI. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `diversityLevel` | string | How much diversity to use in recommendation model results e.g. `medium-diversity` or `high-diversity`. Currently supported values: \* `no-diversity` \* `low-diversity` \* `medium-diversity` \* `high-diversity` \* `auto-diversity` If not specified, we choose default based on recommendation model type. Default value: `no-diversity`. Can only be set if solution_types is SOLUTION_TYPE_RECOMMENDATION. |
| `diversityType` | string enum | What kind of diversity to use - data driven or rule based. If unset, the server behavior defaults to RULE_BASED_DIVERSITY. Values: `DIVERSITY_TYPE_UNSPECIFIED`, `RULE_BASED_DIVERSITY`, `DATA_DRIVEN_DIVERSITY`. |
| `doNotAssociateControlIds` | `array<string>` | Condition do not associate specifications. If multiple do not associate conditions match, all matching do not associate controls in the list will execute. - Order does not matter. - Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `dynamicFacetSpec` | GoogleCloudRetailV2SearchRequestDynamicFacetSpec | The specification for dynamically generated facets. Notice that only textual facets can be dynamically generated. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `enableCategoryFilterLevel` | string | Whether to add additional category filters on the `similar-items` model. If not specified, we enable it by default. Allowed values are: \* `no-category-match`: No additional filtering of original results from the model and the customer's filters. \* `relaxed-category-match`: Only keep results with categories that match at least one item categories in the PredictRequests's context item. \* If customer also sends filters in the PredictRequest, then the results will satisfy both conditions (user given and category match). Can only be set if solution_types is SOLUTION_TYPE_RECOMMENDATION. |
| `facetControlIds` | `array<string>` | Facet specifications for faceted search. If empty, no facets are returned. The ids refer to the ids of Control resources with only the Facet control set. These controls are assumed to be in the same Catalog as the ServingConfig. A maximum of 100 values are allowed. Otherwise, an INVALID_ARGUMENT error is returned. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `filterControlIds` | `array<string>` | Condition filter specifications. If a product matches multiple conditions in the specifications, filters from these specifications are all applied and combined via the AND operator. Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `ignoreControlIds` | `array<string>` | Condition ignore specifications. If multiple ignore conditions match, all matching ignore controls in the list will execute. - Order does not matter. - Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `ignoreRecsDenylist` | boolean | When the flag is enabled, the products in the denylist will not be filtered out in the recommendation filtering results. |
| `modelId` | string | The id of the model in the same Catalog to use at serving time. Currently only RecommendationModels are supported: https://cloud.google.com/retail/recommendations-ai/docs/create-models Can be changed but only to a compatible model (e.g. others-you-may-like CTR to others-you-may-like CVR). Required when solution_types is SOLUTION_TYPE_RECOMMENDATION. |
| `name` | string | Immutable. Fully qualified name `projects/*/locations/global/catalogs/*/servingConfig/*` |
| `onewaySynonymsControlIds` | `array<string>` | Condition oneway synonyms specifications. If multiple oneway synonyms conditions match, all matching oneway synonyms controls in the list will execute. Order of controls in the list will not matter. Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `personalizationSpec` | GoogleCloudRetailV2SearchRequestPersonalizationSpec | The specification for personalization spec. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. Notice that if both ServingConfig.personalization_spec and SearchRequest.personalization_spec are set. SearchRequest.personalization_spec will override ServingConfig.personalization_spec. |
| `priceRerankingLevel` | string | How much price ranking we want in serving results. Price reranking causes product items with a similar recommendation probability to be ordered by price, with the highest-priced items first. This setting could result in a decrease in click-through and conversion rates. Allowed values are: \* `no-price-reranking` \* `low-price-reranking` \* `medium-price-reranking` \* `high-price-reranking` If not specified, we choose default based on model type. Default value: `no-price-reranking`. Can only be set if solution_types is SOLUTION_TYPE_RECOMMENDATION. |
| `redirectControlIds` | `array<string>` | Condition redirect specifications. Only the first triggered redirect action is applied, even if multiple apply. Maximum number of specifications is 1000. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `replacementControlIds` | `array<string>` | Condition replacement specifications. - Applied according to the order in the list. - A previously replaced term can not be re-replaced. - Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `solutionTypes` | `array<string enum>` | Required. Immutable. Specifies the solution types that a serving config can be associated with. Currently we support setting only one type of solution. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`. |
| `twowaySynonymsControlIds` | `array<string>` | Condition synonyms specifications. If multiple syonyms conditions match, all matching synonyms control in the list will execute. Order of controls in the list will not matter. Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |

### `GoogleCloudRetailV2SetDefaultBranchRequest` fields

| Field | Type | Description |
|---|---|---|
| `branchId` | string | The final component of the resource name of a branch. This field must be one of "0", "1" or "2". Otherwise, an INVALID_ARGUMENT error is returned. If there are no sufficient active products in the targeted branch and force is not set, a FAILED_PRECONDITION error is returned. |
| `force` | boolean | If set to true, it permits switching to a branch with branch_id even if it has no sufficient active products. |
| `note` | string | Some note on this request, this can be retrieved by CatalogService.GetDefaultBranch before next valid default branch set occurs. This field must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2SetInventoryRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowMissing` | boolean | If set to true, and the Product with name Product.name is not found, the inventory update will still be processed and retained for at most 1 day until the Product is created. If set to false, a NOT_FOUND error is returned if the Product is not found. |
| `inventory` | GoogleCloudRetailV2Product | Required. The inventory information to update. The allowable fields to update are: \* Product.price_info \* Product.availability \* Product.available_quantity \* Product.fulfillment_info The updated inventory fields must be specified in SetInventoryRequest.set_mask. If SetInventoryRequest.inventory.name is empty or invalid, an INVALID_ARGUMENT error is returned. If the caller does not have permission to update the Product named in Product.name, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the Product to update does not have existing inventory information, the provided inventory information will be inserted. If the Product to update has existing inventory information, the provided inventory information will be merged while respecting the last update time for each inventory field, using the provided or default value for SetInventoryRequest.set_time. The caller can replace place IDs for a subset of fulfillment types in the following ways: \* Adds "fulfillment_info" in SetInventoryRequest.set_mask \* Specifies only the desired fulfillment types and corresponding place IDs to update in SetInventoryRequest.inventory.fulfillment_info The caller can clear all place IDs from a subset of fulfillment types in the following ways: \* Adds "fulfillment_info" in SetInventoryRequest.set_mask \* Specifies only the desired fulfillment types to clear in SetInventoryRequest.inventory.fulfillment_info \* Checks that only the desired fulfillment info types have empty SetInventoryRequest.inventory.fulfillment_info.place_ids The last update time is recorded for the following inventory fields: \* Product.price_info \* Product.availability \* Product.available_quantity \* Product.fulfillment_info If a full overwrite of inventory information while ignoring timestamps is needed, ProductService.UpdateProduct should be invoked instead. |
| `setMask` | string (google-fieldmask) | Indicates which inventory fields in the provided Product to update. At least one field must be provided. If an unsupported or unknown field is provided, an INVALID_ARGUMENT error is returned and the entire update will be ignored. |
| `setTime` | string (google-datetime) | The time when the request is issued, used to prevent out-of-order updates on inventory fields with the last update time recorded. If not provided, the internal system time will be used. |

### `GoogleCloudRetailV2StringList` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | String values. |

### `GoogleCloudRetailV2Tile` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeInterval` | GoogleCloudRetailV2ProductAttributeInterval | The product attribute key-numeric interval. |
| `productAttributeValue` | GoogleCloudRetailV2ProductAttributeValue | The product attribute key-value. |
| `representativeProductId` | string | The representative product id for this tile. |

### `GoogleCloudRetailV2TuneModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | The resource name of the model that this tune applies to. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` |

### `GoogleCloudRetailV2UpdateGenerativeQuestionConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `generativeQuestionConfig` | GoogleCloudRetailV2GenerativeQuestionConfig | Required. The question to update. |
| `updateMask` | string (google-fieldmask) | Optional. Indicates which fields in the provided GenerativeQuestionConfig to update. The following are NOT supported: \* GenerativeQuestionConfig.frequency If not set or empty, all supported fields are updated. |

### `GoogleCloudRetailV2UserEvent` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudRetailV2CustomAttribute>` | Extra user event features to include in the recommendation model. If you provide custom attributes for ingested user events, also include them in the user events that you associate with prediction requests. Custom attribute formatting must be consistent between imported events and events provided with prediction requests. This lets the AI Commerce Search API use those custom attributes when training models and serving predictions, which helps improve recommendation quality. This field needs to pass all below criteria, otherwise an INVALID_ARGUMENT error is returned: \* The key must be a UTF-8 encoded string with a length limit of 5,000 characters. \* For text attributes, at most 400 values are allowed. Empty values are not allowed. Each value must be a UTF-8 encoded string with a length limit of 256 characters. \* For number attributes, at most 400 values are allowed. For product recommendations, an example of extra user information is traffic_channel, which is how a user arrives at the site. Users can arrive at the site by coming to the site directly, coming through Google search, or in other ways. |
| `attributionToken` | string | Highly recommended for user events that are the result of PredictionService.Predict. This field enables accurate attribution of recommendation model performance. The value must be a valid PredictResponse.attribution_token for user events that are the result of PredictionService.Predict. The value must be a valid SearchResponse.attribution_token for user events that are the result of SearchService.Search. This token enables us to accurately attribute page view or purchase back to the event and the particular predict response containing this clicked/purchased product. If user clicks on product K in the recommendation results, pass PredictResponse.attribution_token as a URL parameter to product K's page. When recording events on product K's page, log the PredictResponse.attribution_token to this field. |
| `cartId` | string | The ID or name of the associated shopping cart. This ID is used to associate multiple items added or present in the cart before purchase. This can only be set for `add-to-cart`, `purchase-complete`, or `shopping-cart-page-view` events. |
| `completionDetail` | GoogleCloudRetailV2CompletionDetail | The main auto-completion details related to the event. This field should be set for `search` event when autocomplete function is enabled and the user clicks a suggestion for search. |
| `entity` | string | The entity for customers that may run multiple different entities, domains, sites or regions, for example, `Google US`, `Google Ads`, `Waymo`, `google.com`, `youtube.com`, etc. We recommend that you set this field to get better per-entity search, completion, and prediction results. |
| `eventTime` | string (google-datetime) | Only required for UserEventService.ImportUserEvents method. Timestamp of when the user event happened. |
| `eventType` | string | Required. User event type. Allowed values are: \* `add-to-cart`: Products being added to cart. \* `remove-from-cart`: Products being removed from cart. \* `category-page-view`: Special pages such as sale or promotion pages viewed. \* `detail-page-view`: Products detail page viewed. \* `home-page-view`: Homepage viewed. \* `purchase-complete`: User finishing a purchase. \* `search`: Product search. \* `shopping-cart-page-view`: User viewing a shopping cart. |
| `experimentIds` | `array<string>` | A list of identifiers for the independent experiment groups this user event belongs to. This is used to distinguish between user events associated with different experiment setups (such as by using AI Commerce Search API, or using different recommendation models). |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the products being filtered. See SearchRequest.filter for definition and syntax. The value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `offset` | integer (int32) | An integer that specifies the current offset for pagination (the 0-indexed starting location, amongst the products deemed by the API as relevant). See SearchRequest.offset for definition. If this field is negative, an INVALID_ARGUMENT is returned. This can only be set for `search` events. Other event types should not set this field. Otherwise, an INVALID_ARGUMENT error is returned. |
| `orderBy` | string | The order in which products are returned. See SearchRequest.order_by for definition and syntax. The value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. This can only be set for `search` events. Other event types should not set this field. Otherwise, an INVALID_ARGUMENT error is returned. |
| `pageCategories` | `array<string>` | Optional. The categories associated with a category page. To represent the full path of category, use the '>' sign, with one space on each side, to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). Category pages include special pages such as sales or promotions. For instance, a special sale page may have the category hierarchy: "pageCategories" : \["Sales > 2017 Black Friday Deals"\]. Required for `category-page-view` events. At least one of search_query or page_categories is required for `search` events. Other event types should not set this field. Otherwise, an INVALID_ARGUMENT error is returned. |
| `pageViewId` | string | A unique ID of a web page view. This should be kept the same for all user events triggered from the same pageview. For example, an item detail page view could trigger multiple events as the user is browsing the page. The `pageViewId` property should be kept the same for all these events so that they can be grouped together properly. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. |
| `panels` | `array<GoogleCloudRetailV2PanelInfo>` | Optional. List of panels associated with this event. Used for panel-level impression data. |
| `productDetails` | `array<GoogleCloudRetailV2ProductDetail>` | The main product details related to the event. This field is optional except for the following event types: \* `add-to-cart` \* `detail-page-view` \* `purchase-complete` In a `search` event, this field represents the products returned to the end user on the current page (the end user may have not finished browsing the whole page yet). When a new page is returned to the end user, after pagination/filtering/ordering even for the same query, a new `search` event with different product_details is desired. The end user may have not finished browsing the whole page yet. |
| `purchaseTransaction` | GoogleCloudRetailV2PurchaseTransaction | A transaction represents the entire purchase transaction. Required for `purchase-complete` events. Other event types should not set this field. Otherwise, an INVALID_ARGUMENT error is returned. |
| `referrerUri` | string | The referrer URL of the current page. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. |
| `searchQuery` | string | The user's search query. See SearchRequest.query for definition. The value must be a UTF-8 encoded string with a length limit of 5,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. At least one of search_query or page_categories is required for `search` events. Other event types should not set this field. Otherwise, an INVALID_ARGUMENT error is returned. |
| `sessionId` | string | A unique identifier for tracking a visitor session with a length limit of 128 bytes. A session is an aggregation of an end user behavior in a time span. A general guideline to populate the session_id: 1. If user has no activity for 30 min, a new session_id should be assigned. 2. The session_id should be unique across users, suggest use uuid or add visitor_id as prefix. |
| `uri` | string | Complete URL (window.location.href) of the user's current page. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. Maximum length 5,000 characters. |
| `userInfo` | GoogleCloudRetailV2UserInfo | User information. |
| `visitorId` | string | Required. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor log in/out of the website. Don't set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. The field should not contain PII or user-data. We recommend to use Google Analytics Client ID (https://developers.google.com/analytics/devguides/collection/analyticsjs/field-reference#clientId) for this field. |

### `GoogleCloudRetailV2UserEventImportSummary` fields

| Field | Type | Description |
|---|---|---|
| `joinedEventsCount` | string (int64) | Count of user events imported with complete existing catalog information. |
| `unjoinedEventsCount` | string (int64) | Count of user events imported, but with catalog information not found in the imported catalog. |

### `GoogleCloudRetailV2UserEventInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `userEvents` | `array<GoogleCloudRetailV2UserEvent>` | Required. A list of user events to import. Recommended max of 10k items. |

### `GoogleCloudRetailV2UserEventInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySource` | GoogleCloudRetailV2BigQuerySource | Required. BigQuery input source. |
| `gcsSource` | GoogleCloudRetailV2GcsSource | Required. Google Cloud Storage location for the input content. |
| `userEventInlineSource` | GoogleCloudRetailV2UserEventInlineSource | Required. The Inline source for the input content for UserEvents. |

### `GoogleCloudRetailV2UserInfo` fields

| Field | Type | Description |
|---|---|---|
| `directUserRequest` | boolean | True if the request is made directly from the end user, in which case the ip_address and user_agent can be populated from the HTTP request. This flag should be set only if the API request is made directly from the end user such as a mobile app (and not if a gateway or a server is processing and pushing the user events). This should not be set when using the JavaScript tag in UserEventService.CollectUserEvent. |
| `ipAddress` | string | The end user's IP address. This field is used to extract location information for personalization. This field must be either an IPv4 address (e.g. "104.133.9.80") or an IPv6 address (e.g. "2001:0db8:85a3:0000:0000:8a2e:0370:7334"). Otherwise, an INVALID_ARGUMENT error is returned. This should not be set when: \* setting SearchRequest.user_info. \* using the JavaScript tag in UserEventService.CollectUserEvent or if direct_user_request is set. |
| `userAgent` | string | User agent as included in the HTTP header. The field must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. This should not be set when using the client side event reporting with GTM or JavaScript tag in UserEventService.CollectUserEvent or if direct_user_request is set. |
| `userId` | string | Highly recommended for logged-in users. Unique identifier for logged-in user, such as a user name. Don't set for anonymous users. Always use a hashed value for this ID. Don't set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2alphaAddCatalogAttributeRequest` fields

| Field | Type | Description |
|---|---|---|
| `catalogAttribute` | GoogleCloudRetailV2alphaCatalogAttribute | Required. The CatalogAttribute to add. |

### `GoogleCloudRetailV2alphaAddControlRequest` fields

| Field | Type | Description |
|---|---|---|
| `controlId` | string | Required. The id of the control to apply. Assumed to be in the same catalog as the serving config - if id is not found a NOT_FOUND error is returned. |

### `GoogleCloudRetailV2alphaAddFulfillmentPlacesRequest` fields

| Field | Type | Description |
|---|---|---|
| `addTime` | string (google-datetime) | The time when the fulfillment updates are issued, used to prevent out-of-order updates on fulfillment information. If not provided, the internal system time will be used. |
| `allowMissing` | boolean | If set to true, and the Product is not found, the fulfillment information will still be processed and retained for at most 1 day and processed once the Product is created. If set to false, a NOT_FOUND error is returned if the Product is not found. |
| `placeIds` | `array<string>` | Required. The IDs for this type, such as the store IDs for "pickup-in-store" or the region IDs for "same-day-delivery" to be added for this type. Duplicate IDs will be automatically ignored. At least 1 value is required, and a maximum of 2000 values are allowed. Each value must be a string with a length limit of 10 characters, matching the pattern `[a-zA-Z0-9_-]+`, such as "store1" or "REGION-2". Otherwise, an INVALID_ARGUMENT error is returned. If the total number of place IDs exceeds 2000 for this type after adding, then the update will be rejected. |
| `type` | string | Required. The fulfillment type, including commonly used types (such as pickup in store and same day delivery), and custom types. Supported values: \* "pickup-in-store" \* "ship-to-store" \* "same-day-delivery" \* "next-day-delivery" \* "custom-type-1" \* "custom-type-2" \* "custom-type-3" \* "custom-type-4" \* "custom-type-5" If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. This field directly corresponds to Product.fulfillment_info.type. |

### `GoogleCloudRetailV2alphaAddLocalInventoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `addMask` | string (google-fieldmask) | Indicates which inventory fields in the provided list of LocalInventory to update. The field is updated to the provided value. If a field is set while the place does not have a previous local inventory, the local inventory at that store is created. If a field is set while the value of that field is not provided, the original field value, if it exists, is deleted. If the mask is not set or set with empty paths, all inventory fields will be updated. If an unsupported or unknown field is provided, an INVALID_ARGUMENT error is returned and the entire update will be ignored. |
| `addTime` | string (google-datetime) | The time when the inventory updates are issued. Used to prevent out-of-order updates on local inventory fields. If not provided, the internal system time will be used. |
| `allowMissing` | boolean | If set to true, and the Product is not found, the local inventory will still be processed and retained for at most 1 day and processed once the Product is created. If set to false, a NOT_FOUND error is returned if the Product is not found. |
| `localInventories` | `array<GoogleCloudRetailV2alphaLocalInventory>` | Required. A list of inventory information at difference places. Each place is identified by its place ID. At most 3000 inventories are allowed per request. |

### `GoogleCloudRetailV2alphaAlertConfig` fields

| Field | Type | Description |
|---|---|---|
| `alertPolicies` | `array<GoogleCloudRetailV2alphaAlertConfigAlertPolicy>` | Alert policies for a customer. They must be unique by \[AlertPolicy.alert_group\] |
| `name` | string | Required. Immutable. The name of the AlertConfig singleton resource. Format: projects/\*/alertConfig |

### `GoogleCloudRetailV2alphaAlertConfigAlertPolicy` fields

| Field | Type | Description |
|---|---|---|
| `alertGroup` | string | The feature that provides alerting capability. Supported value: - `search-data-quality` for retail search customers. - `conv-data-quality` for retail conversation customers. |
| `enrollStatus` | string enum | The enrollment status of a customer. Values: `ENROLL_STATUS_UNSPECIFIED`, `ENROLLED`, `DECLINED`. |
| `recipients` | `array<GoogleCloudRetailV2alphaAlertConfigAlertPolicyRecipient>` | Recipients for the alert policy. One alert policy should not exceed 20 recipients. |

### `GoogleCloudRetailV2alphaAlertConfigAlertPolicyRecipient` fields

| Field | Type | Description |
|---|---|---|
| `emailAddress` | string | Email address of the recipient. |

### `GoogleCloudRetailV2alphaAttributesConfig` fields

| Field | Type | Description |
|---|---|---|
| `attributeConfigLevel` | string enum | Output only. The AttributeConfigLevel used for this catalog. Values: `ATTRIBUTE_CONFIG_LEVEL_UNSPECIFIED`, `PRODUCT_LEVEL_ATTRIBUTE_CONFIG`, `CATALOG_LEVEL_ATTRIBUTE_CONFIG`. `ATTRIBUTE_CONFIG_LEVEL_UNSPECIFIED` defaults to `CATALOG_LEVEL_ATTRIBUTE_CONFIG`. |
| `catalogAttributes` | `map<string, GoogleCloudRetailV2alphaCatalogAttribute>` | Enable attribute(s) config at catalog level. For example, indexable, dynamic_facetable, or searchable for each attribute. The key is catalog attribute's name. For example: `color`, `brands`, `attributes.custom_attribute`, such as `attributes.xyz`. The maximum number of catalog attributes allowed in a request is 1000. |
| `name` | string | Required. Immutable. The fully qualified resource name of the attribute config. Format: `projects/*/locations/*/catalogs/*/attributesConfig` |

### `GoogleCloudRetailV2alphaAudience` fields

| Field | Type | Description |
|---|---|---|
| `ageGroups` | `array<string>` | The age groups of the audience. Strongly encouraged to use the standard values: "newborn" (up to 3 months old), "infant" (3–12 months old), "toddler" (1–5 years old), "kids" (5–13 years old), "adult" (typically teens or older). At most 5 values are allowed. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Google Merchant Center property age_group (https://support.google.com/merchants/answer/6324463). Schema.org property Product.audience.suggestedMinAge (https://schema.org/suggestedMinAge) and Product.audience.suggestedMaxAge (https://schema.org/suggestedMaxAge). |
| `genders` | `array<string>` | The genders of the audience. Strongly encouraged to use the standard values: "male", "female", "unisex". At most 5 values are allowed. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Google Merchant Center property gender (https://support.google.com/merchants/answer/6324479). Schema.org property Product.audience.suggestedGender (https://schema.org/suggestedGender). |

### `GoogleCloudRetailV2alphaBatchRemoveCatalogAttributesRequest` fields

| Field | Type | Description |
|---|---|---|
| `attributeKeys` | `array<string>` | Required. The attribute name keys of the CatalogAttributes to delete. A maximum of 1000 catalog attributes can be deleted in a batch. |

### `GoogleCloudRetailV2alphaBatchRemoveCatalogAttributesResponse` fields

| Field | Type | Description |
|---|---|---|
| `deletedCatalogAttributes` | `array<string>` | Catalog attributes that were deleted. Only pre-loaded catalog attributes that are neither in use by products nor predefined can be deleted. |
| `resetCatalogAttributes` | `array<string>` | Catalog attributes that were reset. Catalog attributes that are either in use by products or are predefined attributes cannot be deleted; however, their configuration properties will reset to default values upon removal request. |

### `GoogleCloudRetailV2alphaBatchUpdateGenerativeQuestionConfigsRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudRetailV2alphaUpdateGenerativeQuestionConfigRequest>` | Required. The updates question configs. |

### `GoogleCloudRetailV2alphaBatchUpdateGenerativeQuestionConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `generativeQuestionConfigs` | `array<GoogleCloudRetailV2alphaGenerativeQuestionConfig>` | Optional. The updates question configs. |

### `GoogleCloudRetailV2alphaBigQueryOutputResult` fields

| Field | Type | Description |
|---|---|---|
| `datasetId` | string | The ID of a BigQuery Dataset. |
| `tableId` | string | The ID of a BigQuery Table. |

### `GoogleCloudRetailV2alphaBigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | The schema to use when parsing the data from the source. Supported values for product imports: \* `product` (default): One JSON Product per line. Each product must have a valid Product.id. \* `product_merchant_center`: See Importing catalog data from Merchant Center (https://cloud.google.com/retail/recommendations-ai/docs/upload-catalog#mc). Supported values for user events imports: \* `user_event` (default): One JSON UserEvent per line. \* `user_event_ga360`: The schema is available here: https://support.google.com/analytics/answer/3437719. \* `user_event_ga4`: The schema is available here: https://support.google.com/analytics/answer/7029846. Supported values for autocomplete imports: \* `suggestions` (default): One JSON completion suggestion per line. \* `denylist`: One JSON deny suggestion per line. \* `allowlist`: One JSON allow suggestion per line. |
| `datasetId` | string | Required. The BigQuery data set to copy the data from with a length limit of 1,024 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the BigQuery export to a specific Cloud Storage directory. |
| `partitionDate` | GoogleTypeDate | BigQuery time partitioned table's \_PARTITIONDATE in YYYY-MM-DD format. |
| `projectId` | string | The project ID (can be project # or ID) that the BigQuery source is in with a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The BigQuery table to copy the data from with a length limit of 1,024 characters. |

### `GoogleCloudRetailV2alphaBranch` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. Human readable name of the branch to display in the UI. |
| `isDefault` | boolean | Output only. Indicates whether this branch is set as the default branch of its parent catalog. |
| `lastProductImportTime` | string (google-datetime) | Output only. Timestamp of last import through ProductService.ImportProducts. Empty value means no import has been made to this branch. |
| `name` | string | Immutable. Full resource name of the branch, such as `projects/*/locations/global/catalogs/default_catalog/branches/branch_id`. |
| `productCountStats` | `array<GoogleCloudRetailV2alphaBranchProductCountStatistic>` | Output only. Statistics for number of products in the branch, provided for different scopes. This field is not populated in BranchView.BRANCH_VIEW_BASIC view. |
| `qualityMetrics` | `array<GoogleCloudRetailV2alphaBranchQualityMetric>` | Output only. The quality metrics measured among products of this branch. See QualityMetric.requirement_key for supported metrics. Metrics could be missing if failed to retrieve. This field is not populated in BranchView.BRANCH_VIEW_BASIC view. |

### `GoogleCloudRetailV2alphaBranchProductCountStatistic` fields

| Field | Type | Description |
|---|---|---|
| `counts` | `map<string, string (int64)>` | The number of products in scope broken down into different groups. The key is a group representing a set of products, and the value is the number of products in that group. Note: keys in this map may change over time. Possible keys: \* "primary-in-stock", products have Product.Type.PRIMARY type and Product.Availability.IN_STOCK availability. \* "primary-out-of-stock", products have Product.Type.PRIMARY type and Product.Availability.OUT_OF_STOCK availability. \* "primary-preorder", products have Product.Type.PRIMARY type and Product.Availability.PREORDER availability. \* "primary-backorder", products have Product.Type.PRIMARY type and Product.Availability.BACKORDER availability. \* "variant-in-stock", products have Product.Type.VARIANT type and Product.Availability.IN_STOCK availability. \* "variant-out-of-stock", products have Product.Type.VARIANT type and Product.Availability.OUT_OF_STOCK availability. \* "variant-preorder", products have Product.Type.VARIANT type and Product.Availability.PREORDER availability. \* "variant-backorder", products have Product.Type.VARIANT type and Product.Availability.BACKORDER availability. \* "price-discounted", products have \[Product.price_info.price\] < \[Product.price_info.original_price\]. |
| `scope` | string enum | \[ProductCountScope\] of the \[counts\]. Values: `PRODUCT_COUNT_SCOPE_UNSPECIFIED`, `ALL_PRODUCTS`, `LAST_24_HOUR_UPDATE`. |

### `GoogleCloudRetailV2alphaBranchQualityMetric` fields

| Field | Type | Description |
|---|---|---|
| `qualifiedProductCount` | integer (int32) | Number of products passing the quality requirement check. We only check searchable products. |
| `requirementKey` | string | The key that represents a quality requirement rule. Supported keys: \* "has-valid-uri": product has a valid and accessible uri. \* "available-expire-time-conformance": Product.available_time is early than "now", and Product.expire_time is greater than "now". \* "has-searchable-attributes": product has at least one attribute set to searchable. \* "has-description": product has non-empty description. \* "has-at-least-bigram-title": Product title has at least two words. A comprehensive title helps to improve search quality. \* "variant-has-image": the variant products has at least one image. You may ignore this metric if all your products are at primary level. \* "variant-has-price-info": the variant products has price_info set. You may ignore this metric if all your products are at primary level. \* "has-publish-time": product has non-empty publish_time. |
| `suggestedQualityPercentThreshold` | number (double) | Value from 0 to 100 representing the suggested percentage of products that meet the quality requirements to get good search and recommendation performance. 100 \* (qualified_product_count) / (qualified_product_count + unqualified_product_count) should be greater or equal to this suggestion. |
| `unqualifiedProductCount` | integer (int32) | Number of products failing the quality requirement check. We only check searchable products. |
| `unqualifiedSampleProducts` | `array<GoogleCloudRetailV2alphaProduct>` | A list of a maximum of 100 sample products that do not qualify for this requirement. This field is only populated in the response to BranchService.GetBranch API, and is always empty for BranchService.ListBranches. Only the following fields are set in the Product. \* Product.name \* Product.id \* Product.title |

### `GoogleCloudRetailV2alphaCatalog` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Required. Immutable. The catalog display name. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `merchantCenterLinkingConfig` | GoogleCloudRetailV2alphaMerchantCenterLinkingConfig | The Merchant Center linking configuration. After a link is added, the data stream from Merchant Center to Cloud Retail will be enabled automatically. The requester must have access to the Merchant Center account in order to make changes to this field. |
| `name` | string | Required. Immutable. The fully qualified resource name of the catalog. |
| `productLevelConfig` | GoogleCloudRetailV2alphaProductLevelConfig | Required. The product level configuration. |

### `GoogleCloudRetailV2alphaCatalogAttribute` fields

| Field | Type | Description |
|---|---|---|
| `dynamicFacetableOption` | string enum | If DYNAMIC_FACETABLE_ENABLED, attribute values are available for dynamic facet. Could only be DYNAMIC_FACETABLE_DISABLED if CatalogAttribute.indexable_option is INDEXABLE_DISABLED. Otherwise, an INVALID_ARGUMENT error is returned. Must be specified, otherwise throws INVALID_FORMAT error. Values: `DYNAMIC_FACETABLE_OPTION_UNSPECIFIED`, `DYNAMIC_FACETABLE_ENABLED`, `DYNAMIC_FACETABLE_DISABLED`. |
| `exactSearchableOption` | string enum | If EXACT_SEARCHABLE_ENABLED, attribute values will be exact searchable. This property only applies to textual custom attributes and requires indexable set to enabled to enable exact-searchable. If unset, the server behavior defaults to EXACT_SEARCHABLE_DISABLED. Values: `EXACT_SEARCHABLE_OPTION_UNSPECIFIED`, `EXACT_SEARCHABLE_ENABLED`, `EXACT_SEARCHABLE_DISABLED`. |
| `facetConfig` | GoogleCloudRetailV2alphaCatalogAttributeFacetConfig | Contains facet options. |
| `inUse` | boolean | Output only. Indicates whether this attribute has been used by any products. `True` if at least one Product is using this attribute in Product.attributes. Otherwise, this field is `False`. CatalogAttribute can be pre-loaded by using CatalogService.AddCatalogAttribute or CatalogService.UpdateAttributesConfig APIs. This field is `False` for pre-loaded CatalogAttributes. Only pre-loaded catalog attributes that are neither in use by products nor predefined can be deleted. Catalog attributes that are either in use by products or are predefined attributes cannot be deleted; however, their configuration properties will reset to default values upon removal request. After catalog changes, it takes about 10 minutes for this field to update. |
| `indexableOption` | string enum | When AttributesConfig.attribute_config_level is CATALOG_LEVEL_ATTRIBUTE_CONFIG, if INDEXABLE_ENABLED attribute values are indexed so that it can be filtered, faceted, or boosted in SearchService.Search. Must be specified when AttributesConfig.attribute_config_level is CATALOG_LEVEL_ATTRIBUTE_CONFIG, otherwise throws INVALID_FORMAT error. Values: `INDEXABLE_OPTION_UNSPECIFIED`, `INDEXABLE_ENABLED`, `INDEXABLE_DISABLED`. |
| `key` | string | Required. Attribute name. For example: `color`, `brands`, `attributes.custom_attribute`, such as `attributes.xyz`. To be indexable, the attribute name can contain only alpha-numeric characters and underscores. For example, an attribute named `attributes.abc_xyz` can be indexed, but an attribute named `attributes.abc-xyz` cannot be indexed. If the attribute key starts with `attributes.`, then the attribute is a custom attribute. Attributes such as `brands`, `patterns`, and `title` are built-in and called system attributes. |
| `recommendationsFilteringOption` | string enum | When AttributesConfig.attribute_config_level is CATALOG_LEVEL_ATTRIBUTE_CONFIG, if RECOMMENDATIONS_FILTERING_ENABLED, attribute values are filterable for recommendations. This option works for categorical features only, does not work for numerical features, inventory filtering. Values: `RECOMMENDATIONS_FILTERING_OPTION_UNSPECIFIED`, `RECOMMENDATIONS_FILTERING_DISABLED`, `RECOMMENDATIONS_FILTERING_ENABLED`. `RECOMMENDATIONS_FILTERING_OPTION_UNSPECIFIED` defaults to `RECOMMENDATIONS_FILTERING_DISABLED`. |
| `retrievableOption` | string enum | If RETRIEVABLE_ENABLED, attribute values are retrievable in the search results. If unset, the server behavior defaults to RETRIEVABLE_DISABLED. Values: `RETRIEVABLE_OPTION_UNSPECIFIED`, `RETRIEVABLE_ENABLED`, `RETRIEVABLE_DISABLED`. |
| `searchableOption` | string enum | When AttributesConfig.attribute_config_level is CATALOG_LEVEL_ATTRIBUTE_CONFIG, if SEARCHABLE_ENABLED, attribute values are searchable by text queries in SearchService.Search. If SEARCHABLE_ENABLED but attribute type is numerical, attribute values will not be searchable by text queries in SearchService.Search, as there are no text values associated to numerical attributes. Must be specified, when AttributesConfig.attribute_config_level is CATALOG_LEVEL_ATTRIBUTE_CONFIG, otherwise throws INVALID_FORMAT error. Values: `SEARCHABLE_OPTION_UNSPECIFIED`, `SEARCHABLE_ENABLED`, `SEARCHABLE_DISABLED`. |
| `type` | string enum | Output only. The type of this attribute. This is derived from the attribute in Product.attributes. Values: `UNKNOWN`, `TEXTUAL`, `NUMERICAL`. |

### `GoogleCloudRetailV2alphaCatalogAttributeFacetConfig` fields

| Field | Type | Description |
|---|---|---|
| `facetIntervals` | `array<GoogleCloudRetailV2alphaInterval>` | If you don't set the facet SearchRequest.FacetSpec.FacetKey.intervals in the request to a numerical attribute, then we use the computed intervals with rounded bounds obtained from all its product numerical attribute values. The computed intervals might not be ideal for some attributes. Therefore, we give you the option to overwrite them with the facet_intervals field. The maximum of facet intervals per CatalogAttribute is 40. Each interval must have a lower bound or an upper bound. If both bounds are provided, then the lower bound must be smaller or equal than the upper bound. |
| `ignoredFacetValues` | `array<GoogleCloudRetailV2alphaCatalogAttributeFacetConfigIgnoredFacetValues>` | Each instance represents a list of attribute values to ignore as facet values for a specific time range. The maximum number of instances per CatalogAttribute is 25. |
| `mergedFacet` | GoogleCloudRetailV2alphaCatalogAttributeFacetConfigMergedFacet | Use this field only if you want to merge a facet key into another facet key. |
| `mergedFacetValues` | `array<GoogleCloudRetailV2alphaCatalogAttributeFacetConfigMergedFacetValue>` | Each instance replaces a list of facet values by a merged facet value. If a facet value is not in any list, then it will stay the same. To avoid conflicts, only paths of length 1 are accepted. In other words, if "dark_blue" merged into "BLUE", then the latter can't merge into "blues" because this would create a path of length 2. The maximum number of instances of MergedFacetValue per CatalogAttribute is 100. This feature is available only for textual custom attributes. |
| `rerankConfig` | GoogleCloudRetailV2alphaCatalogAttributeFacetConfigRerankConfig | Set this field only if you want to rerank based on facet values engaged by the user for the current key. This option is only possible for custom facetable textual keys. |

### `GoogleCloudRetailV2alphaCatalogAttributeFacetConfigIgnoredFacetValues` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | If start time is empty and end time is not empty, then ignore these facet values before end time. |
| `startTime` | string (google-datetime) | Time range for the current list of facet values to ignore. If multiple time ranges are specified for an facet value for the current attribute, consider all of them. If both are empty, ignore always. If start time and end time are set, then start time must be before end time. If start time is not empty and end time is empty, then will ignore these facet values after the start time. |
| `values` | `array<string>` | List of facet values to ignore for the following time range. The facet values are the same as the attribute values. There is a limit of 10 values per instance of IgnoredFacetValues. Each value can have at most 128 characters. |

### `GoogleCloudRetailV2alphaCatalogAttributeFacetConfigMergedFacet` fields

| Field | Type | Description |
|---|---|---|
| `mergedFacetKey` | string | The merged facet key should be a valid facet key that is different than the facet key of the current catalog attribute. We refer this is merged facet key as the child of the current catalog attribute. This merged facet key can't be a parent of another facet key (i.e. no directed path of length 2). This merged facet key needs to be either a textual custom attribute or a numerical custom attribute. |

### `GoogleCloudRetailV2alphaCatalogAttributeFacetConfigMergedFacetValue` fields

| Field | Type | Description |
|---|---|---|
| `mergedValue` | string | All the previous values are replaced by this merged facet value. This merged_value must be non-empty and can have up to 128 characters. |
| `values` | `array<string>` | All the facet values that are replaces by the same merged_value that follows. The maximum number of values per MergedFacetValue is 25. Each value can have up to 128 characters. |

### `GoogleCloudRetailV2alphaCatalogAttributeFacetConfigRerankConfig` fields

| Field | Type | Description |
|---|---|---|
| `facetValues` | `array<string>` | If empty, rerank on all facet values for the current key. Otherwise, will rerank on the facet values from this list only. |
| `rerankFacet` | boolean | If set to true, then we also rerank the dynamic facets based on the facet values engaged by the user for the current attribute key during serving. |

### `GoogleCloudRetailV2alphaCollectUserEventRequest` fields

| Field | Type | Description |
|---|---|---|
| `ets` | string (int64) | The event timestamp in milliseconds. This prevents browser caching of otherwise identical get requests. The name is abbreviated to reduce the payload bytes. |
| `prebuiltRule` | string | The prebuilt rule name that can convert a specific type of raw_json. For example: "ga4_bq" rule for the GA4 user event schema. |
| `rawJson` | string | An arbitrary serialized JSON string that contains necessary information that can comprise a user event. When this field is specified, the user_event field will be ignored. Note: line-delimited JSON is not supported, a single JSON only. |
| `uri` | string | The URL including cgi-parameters but excluding the hash fragment with a length limit of 5,000 characters. This is often more useful than the referer URL, because many browsers only send the domain for 3rd party requests. |
| `userEvent` | string | Required. URL encoded UserEvent proto with a length limit of 2,000,000 characters. |

### `GoogleCloudRetailV2alphaColorInfo` fields

| Field | Type | Description |
|---|---|---|
| `colorFamilies` | `array<string>` | The standard color families. Strongly recommended to use the following standard color groups: "Red", "Pink", "Orange", "Yellow", "Purple", "Green", "Cyan", "Blue", "Brown", "White", "Gray", "Black" and "Mixed". Normally it is expected to have only 1 color family. May consider using single "Mixed" instead of multiple values. A maximum of 5 values are allowed. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Google Merchant Center property color (https://support.google.com/merchants/answer/6324487). Schema.org property Product.color (https://schema.org/color). The colorFamilies field as a system attribute is not a required field but strongly recommended to be specified. Google Search models treat this field as more important than a custom product attribute when specified. |
| `colors` | `array<string>` | The color display names, which may be different from standard color family names, such as the color aliases used in the website frontend. Normally it is expected to have only 1 color. May consider using single "Mixed" instead of multiple values. A maximum of 75 colors are allowed. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Google Merchant Center property color (https://support.google.com/merchants/answer/6324487). Schema.org property Product.color (https://schema.org/color). |

### `GoogleCloudRetailV2alphaCompleteQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `agentPrompts` | `array<GoogleCloudRetailV2alphaCompleteQueryResponseAgentPrompt>` | Conversational prompts to trigger agents like Shopping Agent. This is an experimental feature for select customers. |
| `attributeResults` | `map<string, GoogleCloudRetailV2alphaCompleteQueryResponseAttributeResult>` | A map of matched attribute suggestions. This field is only available for `cloud-retail` dataset. Current supported keys: \* `brands` \* `categories` |
| `attributionToken` | string | A unique complete token. This should be included in the UserEvent.completion_detail for search events resulting from this completion, which enables accurate attribution of complete model performance. |
| `completionResults` | `array<GoogleCloudRetailV2alphaCompleteQueryResponseCompletionResult>` | Results of the matching suggestions. The result list is ordered and the first result is top suggestion. |
| `recentSearchResults` | `array<GoogleCloudRetailV2alphaCompleteQueryResponseRecentSearchResult>` | Deprecated. Matched recent searches of this user. The maximum number of recent searches is 10. This field is a restricted feature. If you want to enable it, contact Retail Search support. This feature is only available when CompleteQueryRequest.visitor_id field is set and UserEvent is imported. The recent searches satisfy the follow rules: \* They are ordered from latest to oldest. \* They are matched with CompleteQueryRequest.query case insensitively. \* They are transformed to lower case. \* They are UTF-8 safe. Recent searches are deduplicated. More recent searches will be reserved when duplication happens. |

### `GoogleCloudRetailV2alphaCompleteQueryResponseAgentPrompt` fields

| Field | Type | Description |
|---|---|---|
| `prompt` | string | The conversational prompt string. |

### `GoogleCloudRetailV2alphaCompleteQueryResponseAttributeResult` fields

| Field | Type | Description |
|---|---|---|
| `suggestions` | `array<string>` | The list of suggestions for the attribute. |

### `GoogleCloudRetailV2alphaCompleteQueryResponseCompletionResult` fields

| Field | Type | Description |
|---|---|---|
| `agentPrompts` | `array<GoogleCloudRetailV2alphaCompleteQueryResponseAgentPrompt>` | Deprecated: Use CompleteQueryResponse.agent_prompts instead. Conversational prompts to trigger agents like Shopping Agent. There may be multiple prompts for a single suggestion. This is an experimental feature for select customers. |
| `attributes` | `map<string, GoogleCloudRetailV2alphaCustomAttribute>` | Custom attributes for the suggestion term. \* For `user-data`, the attributes are additional custom attributes ingested through BigQuery. \* For `cloud-retail`, the attributes are product attributes generated by Cloud Retail. It requires UserEvent.product_details is imported properly. |
| `facets` | `array<GoogleCloudRetailV2alphaSearchResponseFacet>` | Facet information for the suggestion term. Gives the number of items resulting from a search with this suggestion term for each facet. This is an experimental feature for limited customers. If you want to receive this facet information, reach out to the Retail support team. |
| `suggestion` | string | The suggestion for the query. |
| `totalProductCount` | integer (int32) | Total number of products associated with a search with this suggestion. This is an experimental feature for limited customers. If you want to receive this product count information, reach out to the Retail support team. |

### `GoogleCloudRetailV2alphaCompleteQueryResponseRecentSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `recentSearch` | string | The recent search query. |

### `GoogleCloudRetailV2alphaCompletionConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowlistInputConfig` | GoogleCloudRetailV2alphaCompletionDataInputConfig | Output only. The source data for the latest import of the autocomplete allowlist phrases. |
| `autoLearning` | boolean | If set to true, the auto learning function is enabled. Auto learning uses user data to generate suggestions using ML techniques. Default value is false. Only after enabling auto learning can users use `cloud-retail` data in CompleteQueryRequest. |
| `denylistInputConfig` | GoogleCloudRetailV2alphaCompletionDataInputConfig | Output only. The source data for the latest import of the autocomplete denylist phrases. |
| `enableAgentPrompts` | boolean | Optional. If set to true, the conversational shopping agent prompts will be served. Default value is false. |
| `lastAllowlistImportOperation` | string | Output only. Name of the LRO corresponding to the latest allowlist import. Can use GetOperation API to retrieve the latest state of the Long Running Operation. |
| `lastDenylistImportOperation` | string | Output only. Name of the LRO corresponding to the latest denylist import. Can use GetOperation API to retrieve the latest state of the Long Running Operation. |
| `lastSuggestionsImportOperation` | string | Output only. Name of the LRO corresponding to the latest suggestion terms list import. Can use GetOperation API method to retrieve the latest state of the Long Running Operation. |
| `matchingOrder` | string | Specifies the matching order for autocomplete suggestions, e.g., a query consisting of 'sh' with 'out-of-order' specified would suggest "women's shoes", whereas a query of 'red s' with 'exact-prefix' specified would suggest "red shoes". Currently supported values: \* 'out-of-order' \* 'exact-prefix' Default value: 'exact-prefix'. |
| `maxSuggestions` | integer (int32) | The maximum number of autocomplete suggestions returned per term. Default value is 20. If left unset or set to 0, then will fallback to default value. Value range is 1 to 20. |
| `minPrefixLength` | integer (int32) | The minimum number of characters needed to be typed in order to get suggestions. Default value is 2. If left unset or set to 0, then will fallback to default value. Value range is 1 to 20. |
| `name` | string | Required. Immutable. Fully qualified name `projects/*/locations/*/catalogs/*/completionConfig` |
| `suggestionsInputConfig` | GoogleCloudRetailV2alphaCompletionDataInputConfig | Output only. The source data for the latest import of the autocomplete suggestion phrases. |

### `GoogleCloudRetailV2alphaCompletionDataInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySource` | GoogleCloudRetailV2alphaBigQuerySource | Required. BigQuery input source. Add the IAM permission "BigQuery Data Viewer" for cloud-retail-customer-data-access@system.gserviceaccount.com before using this feature otherwise an error is thrown. |

### `GoogleCloudRetailV2alphaCompletionDetail` fields

| Field | Type | Description |
|---|---|---|
| `completionAttributionToken` | string | Completion attribution token in CompleteQueryResponse.attribution_token. |
| `selectedPosition` | integer (int32) | End user selected CompleteQueryResponse.CompletionResult.suggestion position, starting from 0. |
| `selectedSuggestion` | string | End user selected CompleteQueryResponse.CompletionResult.suggestion. |

### `GoogleCloudRetailV2alphaCondition` fields

| Field | Type | Description |
|---|---|---|
| `activeTimeRange` | `array<GoogleCloudRetailV2alphaConditionTimeRange>` | Range of time(s) specifying when Condition is active. Condition true if any time range matches. |
| `pageCategories` | `array<string>` | Used to support browse uses cases. A list (up to 10 entries) of categories or departments. The format should be the same as UserEvent.page_categories; |
| `queryTerms` | `array<GoogleCloudRetailV2alphaConditionQueryTerm>` | A list (up to 10 entries) of terms to match the query on. If not specified, match all queries. If many query terms are specified, the condition is matched if any of the terms is a match (i.e. using the OR operator). |

### `GoogleCloudRetailV2alphaConditionQueryTerm` fields

| Field | Type | Description |
|---|---|---|
| `fullMatch` | boolean | Whether this is supposed to be a full or partial match. |
| `value` | string | The value of the term to match on. Value cannot be empty. Value can have at most 3 terms if specified as a partial match. Each space separated string is considered as one term. For example, "a b c" is 3 terms and allowed, but " a b c d" is 4 terms and not allowed for a partial match. |

### `GoogleCloudRetailV2alphaConditionTimeRange` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | End of time range. Range is inclusive. |
| `startTime` | string (google-datetime) | Start of time range. Range is inclusive. |

### `GoogleCloudRetailV2alphaControl` fields

| Field | Type | Description |
|---|---|---|
| `associatedServingConfigIds` | `array<string>` | Output only. List of serving config ids that are associated with this control in the same Catalog. Note the association is managed via the ServingConfig, this is an output only denormalized view. |
| `displayName` | string | Required. The human readable control display name. Used in Retail UI. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is thrown. |
| `name` | string | Immutable. Fully qualified name `projects/*/locations/global/catalogs/*/controls/*` |
| `rule` | GoogleCloudRetailV2alphaRule | A rule control - a condition-action pair. Enacts a set action when the condition is triggered. For example: Boost "gShoe" when query full matches "Running Shoes". |
| `searchSolutionUseCase` | `array<string enum>` | Specifies the use case for the control. Affects what condition fields can be set. Only settable by search controls. Will default to SEARCH_SOLUTION_USE_CASE_SEARCH if not specified. Currently only allow one search_solution_use_case per control. Values: `SEARCH_SOLUTION_USE_CASE_UNSPECIFIED`, `SEARCH_SOLUTION_USE_CASE_SEARCH`, `SEARCH_SOLUTION_USE_CASE_BROWSE`. `SEARCH_SOLUTION_USE_CASE_UNSPECIFIED` defaults to `SEARCH_SOLUTION_USE_CASE_SEARCH`. |
| `solutionTypes` | `array<string enum>` | Required. Immutable. The solution types that the control is used for. Currently we support setting only one type of solution at creation time. Only `SOLUTION_TYPE_SEARCH` value is supported at the moment. If no solution type is provided at creation time, will default to SOLUTION_TYPE_SEARCH. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`. |

### `GoogleCloudRetailV2alphaConversationalSearchCustomizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `catalog` | string | Required. Resource name of the catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |
| `intentClassificationConfig` | GoogleCloudRetailV2alphaIntentClassificationConfig | Optional. The configs for intent classification. |
| `retailerDisplayName` | string | Optional. The retailer's display name that could be used in our LLM answers. Example - "Google" |

### `GoogleCloudRetailV2alphaConversationalSearchRequest` fields

| Field | Type | Description |
|---|---|---|
| `branch` | string | Required. The branch resource name, such as `projects/*/locations/global/catalogs/default_catalog/branches/0`. Use "default_branch" as the branch ID or leave this field empty, to search products under the default branch. |
| `conversationId` | string | Optional. This field specifies the conversation id, which maintains the state of the conversation between client side and server side. Use the value from the previous ConversationalSearchResponse.conversation_id. For the initial request, this should be empty. |
| `conversationalFilteringSpec` | GoogleCloudRetailV2alphaConversationalSearchRequestConversationalFilteringSpec | Optional. This field specifies all conversational filtering related parameters. |
| `pageCategories` | `array<string>` | Optional. The categories associated with a category page. Must be set for category navigation queries to achieve good search quality. The format should be the same as UserEvent.page_categories; To represent the full path of category, use the '>' sign, with one space on each side, to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). Category pages include special pages such as sales or promotions. For instance, a special sale page may have the category hierarchy: "pageCategories" : \["Sales > 2017 Black Friday Deals"\]. |
| `query` | string | Optional. Raw search query to be searched for. If this field is empty, the request is considered a category browsing request. |
| `safetySettings` | `array<GoogleCloudRetailV2alphaSafetySetting>` | Optional. The safety settings to be applied to the generated content. |
| `searchParams` | GoogleCloudRetailV2alphaConversationalSearchRequestSearchParams | Optional. Search parameters. |
| `userInfo` | GoogleCloudRetailV2alphaUserInfo | Optional. User information. |
| `userLabels` | `map<string, string>` | Optional. The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `visitorId` | string | Required. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This should be the same identifier as UserEvent.visitor_id. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2alphaConversationalSearchRequestConversationalFilteringSpec` fields

| Field | Type | Description |
|---|---|---|
| `conversationalFilteringMode` | string enum | Optional. Mode to control Conversational Filtering. Defaults to Mode.DISABLED if it's unset. Values: `MODE_UNSPECIFIED`, `DISABLED`, `ENABLED`, `CONVERSATIONAL_FILTER_ONLY`. |
| `enableConversationalFiltering` | boolean | Optional. This field is deprecated. Please use ConversationalFilteringSpec.conversational_filtering_mode instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `conversationalFilteringMode` (`conversational_filtering_mode` in the description). |
| `userAnswer` | GoogleCloudRetailV2alphaConversationalSearchRequestUserAnswer | Optional. This field specifies the current user answer during the conversational filtering search. It can be either user selected from suggested answers or user input plain text. |

### `GoogleCloudRetailV2alphaConversationalSearchRequestSearchParams` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudRetailV2alphaSearchRequestBoostSpec | Optional. The boost spec to specify the boosting of search results. The syntax of the boost spec is the same as SearchRequest.boost_spec. |
| `canonicalFilter` | string | Optional. The canonical filter string to restrict search results. The syntax of the canonical filter string is the same as SearchRequest.canonical_filter. |
| `filter` | string | Optional. The filter string to restrict search results. The syntax of the filter string is the same as SearchRequest.filter. |
| `sortBy` | string | Optional. The sort string to specify the sorting of search results. The syntax of the sort string is the same as SearchRequest.order_by. |

### `GoogleCloudRetailV2alphaConversationalSearchRequestUserAnswer` fields

| Field | Type | Description |
|---|---|---|
| `selectedAnswer` | GoogleCloudRetailV2alphaConversationalSearchRequestUserAnswerSelectedAnswer | Optional. This field specifies the selected answer during the conversational search. This should be a subset of ConversationalSearchResponse.FollowupQuestion.SuggestedAnswer. |
| `textAnswer` | string | This field specifies the incremental input text from the user during the conversational search. |

### `GoogleCloudRetailV2alphaConversationalSearchRequestUserAnswerSelectedAnswer` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2alphaProductAttributeValue | Optional. This field specifies the selected answer which is a attribute key-value. |

### `GoogleCloudRetailV2alphaConversationalSearchResponse` fields

| Field | Type | Description |
|---|---|---|
| `conversationId` | string | Conversation UUID. This field will be stored in client side storage to maintain the conversation session with server and will be used for next search request's ConversationalSearchRequest.conversation_id to restore conversation state in server. |
| `conversationalFilteringResult` | GoogleCloudRetailV2alphaConversationalSearchResponseConversationalFilteringResult | This field specifies all related information that is needed on client side for UI rendering of conversational filtering search. |
| `conversationalTextResponse` | string | The conversational answer-based text response generated by the Server. |
| `followupQuestion` | GoogleCloudRetailV2alphaConversationalSearchResponseFollowupQuestion | The conversational followup question generated for Intent refinement. |
| `refinedSearch` | `array<GoogleCloudRetailV2alphaConversationalSearchResponseRefinedSearch>` | The proposed refined search queries. They can be used to fetch the relevant search results. When using CONVERSATIONAL_FILTER_ONLY mode, the refined_query from search response will be populated here. |
| `state` | string enum | Output only. The state of the response generation. Values: `STATE_UNSPECIFIED`, `STREAMING`, `SUCCEEDED`. |
| `userQueryTypes` | `array<string>` | The types Retail classifies the search query as. Supported values are: - "ORDER_SUPPORT" - "SIMPLE_PRODUCT_SEARCH" - "INTENT_REFINEMENT" - "PRODUCT_DETAILS" - "PRODUCT_COMPARISON" - "DEALS_AND_COUPONS" - "STORE_RELEVANT" - "BLOCKLISTED" - "BEST_PRODUCT" - "RETAIL_SUPPORT" - "DISABLED" |

### `GoogleCloudRetailV2alphaConversationalSearchResponseConversationalFilteringResult` fields

| Field | Type | Description |
|---|---|---|
| `additionalFilter` | GoogleCloudRetailV2alphaConversationalSearchResponseConversationalFilteringResultAdditionalFilter | This is the incremental additional filters implied from the current user answer. User should add the suggested addition filters to the previous ConversationalSearchRequest.SearchParams.filter and SearchRequest.filter, and use the merged filter in the follow up requests. |
| `followupQuestion` | GoogleCloudRetailV2alphaConversationalSearchResponseFollowupQuestion | The conversational filtering question. |

### `GoogleCloudRetailV2alphaConversationalSearchResponseConversationalFilteringResultAdditionalFilter` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2alphaProductAttributeValue | Product attribute value, including an attribute key and an attribute value. Other types can be added here in the future. |

### `GoogleCloudRetailV2alphaConversationalSearchResponseFollowupQuestion` fields

| Field | Type | Description |
|---|---|---|
| `followupQuestion` | string | The conversational followup question generated for Intent refinement. |
| `suggestedAnswers` | `array<GoogleCloudRetailV2alphaConversationalSearchResponseFollowupQuestionSuggestedAnswer>` | The answer options provided to client for the follow-up question. |

### `GoogleCloudRetailV2alphaConversationalSearchResponseFollowupQuestionSuggestedAnswer` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2alphaProductAttributeValue | Product attribute value, including an attribute key and an attribute value. Other types can be added here in the future. |

### `GoogleCloudRetailV2alphaConversationalSearchResponseRefinedSearch` fields

| Field | Type | Description |
|---|---|---|
| `query` | string | The query to be used for search. |

### `GoogleCloudRetailV2alphaCreateMerchantCenterAccountLinkMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudRetailV2alphaCreateModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | The resource name of the model that this create applies to. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` |

### `GoogleCloudRetailV2alphaCustomAttribute` fields

| Field | Type | Description |
|---|---|---|
| `indexable` | boolean | This field is normally ignored unless AttributesConfig.attribute_config_level of the Catalog is set to the deprecated 'PRODUCT_LEVEL_ATTRIBUTE_CONFIG' mode. For information about product-level attribute configuration, see Configuration modes (https://cloud.google.com/retail/docs/attribute-config#config-modes). If true, custom attribute values are indexed, so that they can be filtered, faceted or boosted in SearchService.Search. This field is ignored in a UserEvent. See SearchRequest.filter, SearchRequest.facet_specs and SearchRequest.boost_spec for more details. |
| `numbers` | `array<number (double)>` | The numerical values of this custom attribute. For example, `[2.3, 15.4]` when the key is "lengths_cm". Exactly one of text or numbers should be set. Otherwise, an INVALID_ARGUMENT error is returned. |
| `searchable` | boolean | This field is normally ignored unless AttributesConfig.attribute_config_level of the Catalog is set to the deprecated 'PRODUCT_LEVEL_ATTRIBUTE_CONFIG' mode. For information about product-level attribute configuration, see Configuration modes (https://cloud.google.com/retail/docs/attribute-config#config-modes). If true, custom attribute values are searchable by text queries in SearchService.Search. This field is ignored in a UserEvent. Only set if type text is set. Otherwise, a INVALID_ARGUMENT error is returned. |
| `text` | `array<string>` | The textual values of this custom attribute. For example, `["yellow", "green"]` when the key is "color". Empty string is not allowed. Otherwise, an INVALID_ARGUMENT error is returned. Exactly one of text or numbers should be set. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2alphaDoubleList` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (double)>` | The list of double values. |

### `GoogleCloudRetailV2alphaEnrollSolutionRequest` fields

| Field | Type | Description |
|---|---|---|
| `solution` | string enum | Required. Solution to enroll. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`. |

### `GoogleCloudRetailV2alphaEnrollSolutionResponse` fields

| Field | Type | Description |
|---|---|---|
| `enrolledSolution` | string enum | AI Commerce Search API solution that the project has enrolled. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`. |

### `GoogleCloudRetailV2alphaExperimentInfo` fields

| Field | Type | Description |
|---|---|---|
| `experiment` | string | The fully qualified resource name of the experiment that provides the serving config under test, should an active experiment exist. For example: `projects/*/locations/global/catalogs/default_catalog/experiments/experiment_id` |
| `servingConfigExperiment` | GoogleCloudRetailV2alphaExperimentInfoServingConfigExperiment | A/B test between existing Cloud Retail Search ServingConfigs. |

### `GoogleCloudRetailV2alphaExperimentInfoServingConfigExperiment` fields

| Field | Type | Description |
|---|---|---|
| `experimentServingConfig` | string | The fully qualified resource name of the serving config `Experiment.VariantArm.serving_config_id` responsible for generating the search response. For example: `projects/*/locations/*/catalogs/*/servingConfigs/*`. |
| `originalServingConfig` | string | The fully qualified resource name of the original SearchRequest.placement in the search request prior to reassignment by experiment API. For example: `projects/*/locations/*/catalogs/*/servingConfigs/*`. |

### `GoogleCloudRetailV2alphaExportAnalyticsMetricsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filtering expression to specify restrictions on returned metrics. The expression is a sequence of terms. Each term applies a restriction to the returned metrics. Use this expression to restrict results to a specific time range. Currently we expect only one types of fields: \* `timestamp`: This can be specified twice, once with a less than operator and once with a greater than operator. The `timestamp` restriction should result in one, contiguous, valid, `timestamp` range. Some examples of valid filters expressions: \* Example 1: `timestamp > "2012-04-23T18:25:43.511Z" timestamp < "2012-04-23T18:30:43.511Z"` \* Example 2: `timestamp > "2012-04-23T18:25:43.511Z"` |
| `outputConfig` | GoogleCloudRetailV2alphaOutputConfig | Required. The output location of the data. Only `bigquery_destination` is supported, and `bigquery_destination.table_type` must be set to `view`. |

### `GoogleCloudRetailV2alphaExportAnalyticsMetricsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2alphaExportErrorsConfig | This field is never set. |
| `outputResult` | GoogleCloudRetailV2alphaOutputResult | Output result indicating where the data were exported to. |

### `GoogleCloudRetailV2alphaExportErrorsConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Google Cloud Storage path for import errors. This must be an empty, existing Cloud Storage bucket. Export errors will be written to a file in this bucket, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudRetailV2alphaExportMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudRetailV2alphaExportProductsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Deprecated: This field is deprecated. Any filter provided will be ignored. |
| `outputConfig` | GoogleCloudRetailV2alphaOutputConfig | Required. The output location of the data. Only `bigquery_destination` is supported, and `bigquery_destination.table_type` must be set to `view`. |

### `GoogleCloudRetailV2alphaExportProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2alphaExportErrorsConfig | This field is never set. |
| `outputResult` | GoogleCloudRetailV2alphaOutputResult | Output result indicating where the data were exported to. |

### `GoogleCloudRetailV2alphaExportUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Deprecated: This field is deprecated. Any filter provided will be ignored. |
| `outputConfig` | GoogleCloudRetailV2alphaOutputConfig | Required. The output location of the data. Only `bigquery_destination` is supported, and `bigquery_destination.table_type` must be set to `view`. |

### `GoogleCloudRetailV2alphaExportUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2alphaExportErrorsConfig | This field is never set. |
| `outputResult` | GoogleCloudRetailV2alphaOutputResult | Output result indicating where the data were exported to. |

### `GoogleCloudRetailV2alphaFulfillmentInfo` fields

| Field | Type | Description |
|---|---|---|
| `placeIds` | `array<string>` | The IDs for this type, such as the store IDs for FulfillmentInfo.type.pickup-in-store or the region IDs for FulfillmentInfo.type.same-day-delivery. A maximum of 3000 values are allowed. Each value must be a string with a length limit of 30 characters, matching the pattern `[a-zA-Z0-9_-]+`, such as "store1" or "REGION-2". Otherwise, an INVALID_ARGUMENT error is returned. |
| `type` | string | The fulfillment type, including commonly used types (such as pickup in store and same day delivery), and custom types. Customers have to map custom types to their display names before rendering UI. Supported values: \* "pickup-in-store" \* "ship-to-store" \* "same-day-delivery" \* "next-day-delivery" \* "custom-type-1" \* "custom-type-2" \* "custom-type-3" \* "custom-type-4" \* "custom-type-5" If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2alphaGcsOutputResult` fields

| Field | Type | Description |
|---|---|---|
| `outputUri` | string | The uri of Gcs output |

### `GoogleCloudRetailV2alphaGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | The schema to use when parsing the data from the source. Supported values for product imports: \* `product` (default): One JSON Product per line. Each product must have a valid Product.id. \* `product_merchant_center`: See Importing catalog data from Merchant Center (https://cloud.google.com/retail/recommendations-ai/docs/upload-catalog#mc). Supported values for user events imports: \* `user_event` (default): One JSON UserEvent per line. \* `user_event_ga360`: Using https://support.google.com/analytics/answer/3437719. Supported values for control imports: \* `control` (default): One JSON Control per line. Supported values for catalog attribute imports: \* `catalog_attribute` (default): One CSV CatalogAttribute per line. |
| `inputUris` | `array<string>` | Required. Google Cloud Storage URIs to input files. URI can be up to 2000 characters long. URIs can match the full object path (for example, `gs://bucket/directory/object.json`) or a pattern matching one or more files, such as `gs://bucket/directory/*.json`. A request can contain at most 100 files, and each file can be up to 2 GB. See Importing product information (https://cloud.google.com/retail/recommendations-ai/docs/upload-catalog) for the expected file format and setup instructions. |

### `GoogleCloudRetailV2alphaGenerativeQuestionConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedInConversation` | boolean | Optional. Whether the question is asked at serving time. |
| `catalog` | string | Required. Resource name of the catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |
| `exampleValues` | `array<string>` | Output only. Values that can be used to answer the question. |
| `facet` | string | Required. The facet to which the question is associated. |
| `finalQuestion` | string | Optional. The question that will be used at serving time. Question can have a max length of 300 bytes. When not populated, generated_question should be used. |
| `frequency` | number (float) | Output only. The ratio of how often a question was asked. |
| `generatedQuestion` | string | Output only. The LLM generated question. |

### `GoogleCloudRetailV2alphaGenerativeQuestionsFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `catalog` | string | Required. Resource name of the affected catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |
| `featureEnabled` | boolean | Optional. Determines whether questions will be used at serving time. Note: This feature cannot be enabled until initial data requirements are satisfied. |
| `minimumProducts` | integer (int32) | Optional. Minimum number of products in the response to trigger follow-up questions. Value must be 0 or positive. |

### `GoogleCloudRetailV2alphaGetDefaultBranchResponse` fields

| Field | Type | Description |
|---|---|---|
| `branch` | string | Full resource name of the branch id currently set as default branch. |
| `note` | string | This corresponds to SetDefaultBranchRequest.note field, when this branch was set as default. |
| `setTime` | string (google-datetime) | The time when this branch is set to default. |

### `GoogleCloudRetailV2alphaImage` fields

| Field | Type | Description |
|---|---|---|
| `height` | integer (int32) | Height of the image in number of pixels. This field must be nonnegative. Otherwise, an INVALID_ARGUMENT error is returned. |
| `uri` | string | Required. URI of the image. This field must be a valid UTF-8 encoded URI with a length limit of 5,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Google Merchant Center property image_link (https://support.google.com/merchants/answer/6324350). Schema.org property Product.image (https://schema.org/image). |
| `width` | integer (int32) | Width of the image in number of pixels. This field must be nonnegative. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2alphaImportCompletionDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputConfig` | GoogleCloudRetailV2alphaCompletionDataInputConfig | Required. The desired input location of the data. |
| `notificationPubsubTopic` | string | Pub/Sub topic for receiving notification. If this field is set, when the import is finished, a notification is sent to specified Pub/Sub topic. The message data is JSON string of a Operation. Format of the Pub/Sub topic is `projects/{project}/topics/{topic}`. |

### `GoogleCloudRetailV2alphaImportCompletionDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudRetailV2alphaImportErrorsConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Google Cloud Storage prefix for import errors. This must be an empty, existing Cloud Storage directory. Import errors are written to sharded files in this directory, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudRetailV2alphaImportMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `notificationPubsubTopic` | string | Pub/Sub topic for receiving notification. If this field is set, when the import is finished, a notification is sent to specified Pub/Sub topic. The message data is JSON string of a Operation. Format of the Pub/Sub topic is `projects/{project}/topics/{topic}`. |
| `requestId` | string | Deprecated. This field is never set. |
| `successCount` | string (int64) | Count of entries that were processed successfully. |
| `transformedUserEventsMetadata` | GoogleCloudRetailV2alphaTransformedUserEventsMetadata | Metadata related to transform user events. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudRetailV2alphaImportProductsRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorsConfig` | GoogleCloudRetailV2alphaImportErrorsConfig | The desired location of errors incurred during the Import. |
| `inputConfig` | GoogleCloudRetailV2alphaProductInputConfig | Required. The desired input location of the data. |
| `notificationPubsubTopic` | string | Full Pub/Sub topic name for receiving notification. If this field is set, when the import is finished, a notification is sent to specified Pub/Sub topic. The message data is JSON string of a Operation. Format of the Pub/Sub topic is `projects/{project}/topics/{topic}`. It has to be within the same project as ImportProductsRequest.parent. Make sure that both `cloud-retail-customer-data-access@system.gserviceaccount.com` and `service-<project number>@gcp-sa-retail.iam.gserviceaccount.com` have the `pubsub.topics.publish` IAM permission on the topic. Only supported when ImportProductsRequest.reconciliation_mode is set to `FULL`. |
| `reconciliationMode` | string enum | The mode of reconciliation between existing products and the products to be imported. Defaults to ReconciliationMode.INCREMENTAL. Values: `RECONCILIATION_MODE_UNSPECIFIED`, `INCREMENTAL`, `FULL`. `RECONCILIATION_MODE_UNSPECIFIED` defaults to `INCREMENTAL`. |
| `requestId` | string | Deprecated. This field has no effect. |
| `skipDefaultBranchProtection` | boolean | If true, this performs the FULL import even if it would delete a large proportion of the products in the default branch, which could potentially cause outages if you have live predict/search traffic. Only supported when ImportProductsRequest.reconciliation_mode is set to `FULL`. |
| `updateMask` | string (google-fieldmask) | Indicates which fields in the provided imported `products` to update. If not set, all fields are updated. If provided, only the existing product fields are updated. Missing products will not be created. |

### `GoogleCloudRetailV2alphaImportProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2alphaImportErrorsConfig | Echoes the destination for the complete errors in the request if set. |

### `GoogleCloudRetailV2alphaImportUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorsConfig` | GoogleCloudRetailV2alphaImportErrorsConfig | The desired location of errors incurred during the Import. Cannot be set for inline user event imports. |
| `inputConfig` | GoogleCloudRetailV2alphaUserEventInputConfig | Required. The desired input location of the data. |

### `GoogleCloudRetailV2alphaImportUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2alphaImportErrorsConfig | Echoes the destination for the complete errors if this field was set in the request. |
| `importSummary` | GoogleCloudRetailV2alphaUserEventImportSummary | Aggregated statistics of user event import status. |

### `GoogleCloudRetailV2alphaIntentClassificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `blocklistKeywords` | `array<string>` | Optional. A list of keywords that will be used to classify the query to the "BLOCKLISTED" intent type. The keywords are case insensitive. |
| `disabledIntentTypes` | `array<string>` | Optional. A list of intent types that will be disabled for this customer. The intent types must match one of the predefined intent types defined at https://cloud.google.com/retail/docs/reference/rpc/google.cloud.retail.v2alpha#querytype |
| `example` | `array<GoogleCloudRetailV2alphaIntentClassificationConfigExample>` | Optional. A list of examples for intent classification. |
| `inlineSource` | GoogleCloudRetailV2alphaIntentClassificationConfigInlineSource | Optional. Inline source for intent classifications. |
| `modelPreamble` | string | Optional. Customers can use the preamble to specify any requirements for blocklisting intent classification. This preamble will be added to the blocklisting intent classification model prompt. |

### `GoogleCloudRetailV2alphaIntentClassificationConfigExample` fields

| Field | Type | Description |
|---|---|---|
| `classifiedPositive` | boolean | Required. Whether the example is classified positively. |
| `intentType` | string | Optional. The intent_type must match one of the predefined intent types defined at https://cloud.google.com/retail/docs/reference/rpc/google.cloud.retail.v2alpha#querytype |
| `query` | string | Required. Example query. |
| `reason` | string | Optional. The reason for the intent classification. This is used to explain the intent classification decision. |

### `GoogleCloudRetailV2alphaIntentClassificationConfigInlineForceIntent` fields

| Field | Type | Description |
|---|---|---|
| `intentType` | string | Optional. The intent_type must match one of the predefined intent types defined at https://cloud.google.com/retail/docs/reference/rpc/google.cloud.retail.v2alpha#querytype |
| `operation` | string enum | Optional. The operation to perform for the query. Values: `OPERATION_UNSPECIFIED`, `EXACT_MATCH`, `CONTAINS`. |
| `query` | string | Optional. A example query. |

### `GoogleCloudRetailV2alphaIntentClassificationConfigInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `inlineForceIntents` | `array<GoogleCloudRetailV2alphaIntentClassificationConfigInlineForceIntent>` | Optional. A list of inline force intent classifications. |

### `GoogleCloudRetailV2alphaInterval` fields

| Field | Type | Description |
|---|---|---|
| `exclusiveMaximum` | number (double) | Exclusive upper bound. |
| `exclusiveMinimum` | number (double) | Exclusive lower bound. |
| `maximum` | number (double) | Inclusive upper bound. |
| `minimum` | number (double) | Inclusive lower bound. |

### `GoogleCloudRetailV2alphaListBranchesResponse` fields

| Field | Type | Description |
|---|---|---|
| `branches` | `array<GoogleCloudRetailV2alphaBranch>` | The Branches. |

### `GoogleCloudRetailV2alphaListCatalogsResponse` fields

| Field | Type | Description |
|---|---|---|
| `catalogs` | `array<GoogleCloudRetailV2alphaCatalog>` | All the customer's Catalogs. |
| `nextPageToken` | string | A token that can be sent as ListCatalogsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudRetailV2alphaListControlsResponse` fields

| Field | Type | Description |
|---|---|---|
| `controls` | `array<GoogleCloudRetailV2alphaControl>` | All the Controls for a given catalog. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudRetailV2alphaListEnrolledSolutionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `enrolledSolutions` | `array<string enum>` | AI Commerce Search API solutions that the project has enrolled. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`. |

### `GoogleCloudRetailV2alphaListGenerativeQuestionConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `generativeQuestionConfigs` | `array<GoogleCloudRetailV2alphaGenerativeQuestionConfig>` | All the questions for a given catalog. |

### `GoogleCloudRetailV2alphaListMerchantCenterAccountLinksResponse` fields

| Field | Type | Description |
|---|---|---|
| `merchantCenterAccountLinks` | `array<GoogleCloudRetailV2alphaMerchantCenterAccountLink>` | The links. |

### `GoogleCloudRetailV2alphaListModelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `models` | `array<GoogleCloudRetailV2alphaModel>` | List of Models. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudRetailV2alphaListProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListProductsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `products` | `array<GoogleCloudRetailV2alphaProduct>` | The Products. |
| `totalSize` | integer (int32) | The total count of matched Products irrespective of pagination. The total number of Products returned by pagination may be less than the total_size that matches. This field is ignored if ListProductsRequest.require_total_size is not set or ListProductsRequest.page_token is not empty. |

### `GoogleCloudRetailV2alphaListServingConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |
| `servingConfigs` | `array<GoogleCloudRetailV2alphaServingConfig>` | All the ServingConfigs for a given catalog. |

### `GoogleCloudRetailV2alphaLocalInventory` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudRetailV2alphaCustomAttribute>` | Optional. Additional local inventory attributes, for example, store name, promotion tags, etc. This field needs to pass all below criteria, otherwise an INVALID_ARGUMENT error is returned: \* At most 30 attributes are allowed. \* The key must be a UTF-8 encoded string with a length limit of 32 characters. \* The key must match the pattern: `a-zA-Z0-9*`. For example, key0LikeThis or KEY_1_LIKE_THIS. \* The attribute values must be of the same type (text or number). \* Only 1 value is allowed for each attribute. \* For text values, the length limit is 256 UTF-8 characters. \* The attribute does not support search. The `searchable` field should be unset or set to false. \* The max summed total bytes of custom attribute keys and values per product is 5MiB. |
| `availability` | string enum | Optional. The availability of the Product at this place_id. Default to Availability.IN_STOCK. For primary products with variants set the availability of the primary as Availability.OUT_OF_STOCK and set the true availability at the variant level. This way the primary product will be considered "in stock" as long as it has at least one variant in stock. For primary products with no variants set the true availability at the primary level. Corresponding properties: Google Merchant Center property availability (https://support.google.com/merchants/answer/6324448). Schema.org property Offer.availability (https://schema.org/availability). This field is currently only used by the Recommendations API. For Search, please make use of fulfillment_types or custom attributes for similar behaviour. See \[here\]( https://cloud.google.com/retail/docs/local-inventory-updates#local-inventory-update-methods) for more details. Values: `AVAILABILITY_UNSPECIFIED`, `IN_STOCK`, `OUT_OF_STOCK`, `PREORDER`, `BACKORDER`. |
| `fulfillmentTypes` | `array<string>` | Optional. Supported fulfillment types. Valid fulfillment type values include commonly used types (such as pickup in store and same day delivery), and custom types. Customers have to map custom types to their display names before rendering UI. Supported values: \* "pickup-in-store" \* "ship-to-store" \* "same-day-delivery" \* "next-day-delivery" \* "custom-type-1" \* "custom-type-2" \* "custom-type-3" \* "custom-type-4" \* "custom-type-5" If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. All the elements must be distinct. Otherwise, an INVALID_ARGUMENT error is returned. |
| `placeId` | string | Optional. The place ID for the current set of inventory information. |
| `priceInfo` | GoogleCloudRetailV2alphaPriceInfo | Optional. Product price and cost information. Google Merchant Center property price (https://support.google.com/merchants/answer/6324371). |

### `GoogleCloudRetailV2alphaLoggingConfig` fields

| Field | Type | Description |
|---|---|---|
| `defaultLogGenerationRule` | GoogleCloudRetailV2alphaLoggingConfigLogGenerationRule | The log generation rule that applies by default to all services supporting log generation. It can be overridden by ServiceLogGenerationRule for service level control. |
| `name` | string | Required. Immutable. The name of the LoggingConfig singleton resource. Format: projects/\*/loggingConfig |
| `serviceLogGenerationRules` | `array<GoogleCloudRetailV2alphaLoggingConfigServiceLogGenerationRule>` | Controls logging configurations more granularly for each supported service. This overrides the default_log_generation_rule for the services specified. For those not mentioned, they will fallback to the default log generation rule. |

### `GoogleCloudRetailV2alphaLoggingConfigLogGenerationRule` fields

| Field | Type | Description |
|---|---|---|
| `infoLogSampleRate` | number (float) | The log sample rate for INFO level log entries. You can use this to reduce the number of entries generated for INFO level logs. DO NOT set this field if the logging_level is not LoggingLevel.LOG_ALL. Otherwise, an INVALID_ARGUMENT error is returned. Sample rate for INFO logs defaults to 1 when unset (generate and send all INFO logs to Cloud Logging). Its value must be greater than 0 and less than or equal to 1. |
| `loggingLevel` | string enum | The logging level. By default it is set to `LOG_WARNINGS_AND_ABOVE`. Values: `LOGGING_LEVEL_UNSPECIFIED`, `LOGGING_DISABLED`, `LOG_ERRORS_AND_ABOVE`, `LOG_WARNINGS_AND_ABOVE`, `LOG_ALL`. |

### `GoogleCloudRetailV2alphaLoggingConfigServiceLogGenerationRule` fields

| Field | Type | Description |
|---|---|---|
| `logGenerationRule` | GoogleCloudRetailV2alphaLoggingConfigLogGenerationRule | The log generation rule that applies to this service. |
| `serviceName` | string | Required. Supported service names: "CatalogService", "CompletionService", "ControlService", "MerchantCenterStreaming", "ModelService", "PredictionService", "ProductService", "ServingConfigService", "UserEventService", |

### `GoogleCloudRetailV2alphaMerchantCenterAccountLink` fields

| Field | Type | Description |
|---|---|---|
| `branchId` | string | Required. The branch ID (e.g. 0/1/2) within the catalog that products from merchant_center_account_id are streamed to. When updating this field, an empty value will use the currently configured default branch. However, changing the default branch later on won't change the linked branch here. A single branch ID can only have one linked Merchant Center account ID. |
| `feedFilters` | `array<GoogleCloudRetailV2alphaMerchantCenterAccountLinkMerchantCenterFeedFilter>` | Criteria for the Merchant Center feeds to be ingested via the link. All offers will be ingested if the list is empty. Otherwise the offers will be ingested from selected feeds. |
| `feedLabel` | string | The FeedLabel used to perform filtering. Note: this replaces region_id (https://developers.google.com/shopping-content/reference/rest/v2.1/products#Product.FIELDS.feed_label). Example value: `US`. Example value: `FeedLabel1`. |
| `id` | string | Output only. Immutable. MerchantCenterAccountLink identifier, which is the final component of name. This field is auto generated and follows the convention: `BranchId_MerchantCenterAccountId`. `projects/*/locations/global/catalogs/default_catalog/merchantCenterAccountLinks/id_1`. |
| `languageCode` | string | Language of the title/description and other string attributes. Use language tags defined by BCP 47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). ISO 639-1. This specifies the language of offers in Merchant Center that will be accepted. If empty, no language filtering will be performed. Example value: `en`. |
| `merchantCenterAccountId` | string (int64) | Required. The linked Merchant center account id (https://developers.google.com/shopping-content/guides/accountstatuses). The account must be a standalone account or a sub-account of a MCA. |
| `name` | string | Output only. Immutable. Full resource name of the Merchant Center Account Link, such as `projects/*/locations/global/catalogs/default_catalog/merchantCenterAccountLinks/merchant_center_account_link`. |
| `projectId` | string | Output only. Google Cloud project ID. |
| `source` | string | Optional. An optional arbitrary string that could be used as a tag for tracking link source. |
| `state` | string enum | Output only. Represents the state of the link. Values: `STATE_UNSPECIFIED`, `PENDING`, `ACTIVE`, `FAILED`. |

### `GoogleCloudRetailV2alphaMerchantCenterAccountLinkMerchantCenterFeedFilter` fields

| Field | Type | Description |
|---|---|---|
| `dataSourceId` | string (int64) | AFM data source ID. |
| `primaryFeedId` | string (int64) | Merchant Center primary feed ID. Deprecated: use data_source_id instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `dataSourceId` (`data_source_id` in the description). |
| `primaryFeedName` | string | Merchant Center primary feed name. The name is used for the display purposes only. |

### `GoogleCloudRetailV2alphaMerchantCenterFeedFilter` fields

| Field | Type | Description |
|---|---|---|
| `dataSourceId` | string (int64) | AFM data source ID. |
| `primaryFeedId` | string (int64) | Merchant Center primary feed ID. Deprecated: use data_source_id instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `dataSourceId` (`data_source_id` in the description). |
| `primaryFeedName` | string | Merchant Center primary feed name. The name is used for the display purposes only. |

### `GoogleCloudRetailV2alphaMerchantCenterLink` fields

| Field | Type | Description |
|---|---|---|
| `branchId` | string | The branch ID (e.g. 0/1/2) within this catalog that products from merchant_center_account_id are streamed to. When updating this field, an empty value will use the currently configured default branch. However, changing the default branch later on won't change the linked branch here. A single branch ID can only have one linked Merchant Center account ID. |
| `destinations` | `array<string>` | String representing the destination to import for, all if left empty. List of possible values is given in Included destination (https://support.google.com/merchants/answer/7501026). List of allowed string values: "Shopping_ads", "Buy_on_google_listings", "Display_ads", "Local_inventory \_ads", "Free_listings", "Free_local_listings" NOTE: The string values are case sensitive. |
| `feeds` | `array<GoogleCloudRetailV2alphaMerchantCenterFeedFilter>` | Criteria for the Merchant Center feeds to be ingested via the link. All offers will be ingested if the list is empty. Otherwise the offers will be ingested from selected feeds. |
| `languageCode` | string | Language of the title/description and other string attributes. Use language tags defined by BCP 47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). ISO 639-1. This specifies the language of offers in Merchant Center that will be accepted. If empty no language filtering will be performed. Example value: `en`. |
| `merchantCenterAccountId` | string (int64) | Required. The linked Merchant Center account ID (https://developers.google.com/shopping-content/guides/accountstatuses). The account must be a standalone account or a sub-account of a MCA. |
| `regionCode` | string | Region code of offers to accept. 2-letter Uppercase ISO 3166-1 alpha-2 code. List of values can be found here (https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry) under the `region` tag. If left blank no region filtering will be performed. Example value: `US`. |

### `GoogleCloudRetailV2alphaMerchantCenterLinkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `links` | `array<GoogleCloudRetailV2alphaMerchantCenterLink>` | Links between Merchant Center accounts and branches. |

### `GoogleCloudRetailV2alphaModel` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp the Recommendation Model was created at. |
| `dataState` | string enum | Output only. The state of data requirements for this model: `DATA_OK` and `DATA_ERROR`. Recommendation model cannot be trained if the data is in `DATA_ERROR` state. Recommendation model can have `DATA_ERROR` state even if serving state is `ACTIVE`: models were trained successfully before, but cannot be refreshed because model no longer has sufficient data for training. Values: `DATA_STATE_UNSPECIFIED`, `DATA_OK`, `DATA_ERROR`. |
| `displayName` | string | Required. The display name of the model. Should be human readable, used to display Recommendation Models in the Retail Cloud Console Dashboard. UTF-8 encoded string with limit of 1024 characters. |
| `filteringOption` | string enum | Optional. If `RECOMMENDATIONS_FILTERING_ENABLED`, recommendation filtering by attributes is enabled for the model. Values: `RECOMMENDATIONS_FILTERING_OPTION_UNSPECIFIED`, `RECOMMENDATIONS_FILTERING_DISABLED`, `RECOMMENDATIONS_FILTERING_ENABLED`. `RECOMMENDATIONS_FILTERING_OPTION_UNSPECIFIED` defaults to `RECOMMENDATIONS_FILTERING_DISABLED`. |
| `lastTuneTime` | string (google-datetime) | Output only. The timestamp when the latest successful tune finished. |
| `modelFeaturesConfig` | GoogleCloudRetailV2alphaModelModelFeaturesConfig | Optional. Additional model features config. |
| `name` | string | Required. The fully qualified resource name of the model. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` catalog_id has char limit of 50. recommendation_model_id has char limit of 40. |
| `optimizationObjective` | string | Optional. The optimization objective e.g. `cvr`. Currently supported values: `ctr`, `cvr`, `revenue-per-order`. If not specified, we choose default based on model type. Default depends on type of recommendation: `recommended-for-you` => `ctr` `others-you-may-like` => `ctr` `frequently-bought-together` => `revenue_per_order` This field together with optimization_objective describe model metadata to use to control model training and serving. See https://cloud.google.com/retail/docs/models for more details on what the model metadata control and which combination of parameters are valid. For invalid combinations of parameters (e.g. type = `frequently-bought-together` and optimization_objective = `ctr`), you receive an error 400 if you try to create/update a recommendation with this set of knobs. |
| `pageOptimizationConfig` | GoogleCloudRetailV2alphaModelPageOptimizationConfig | Optional. The page optimization config. |
| `periodicTuningState` | string enum | Optional. The state of periodic tuning. The period we use is 3 months - to do a one-off tune earlier use the `TuneModel` method. Default value is `PERIODIC_TUNING_ENABLED`. Values: `PERIODIC_TUNING_STATE_UNSPECIFIED`, `PERIODIC_TUNING_DISABLED`, `ALL_TUNING_DISABLED`, `PERIODIC_TUNING_ENABLED`. |
| `servingConfigLists` | `array<GoogleCloudRetailV2alphaModelServingConfigList>` | Output only. The list of valid serving configs associated with the PageOptimizationConfig. |
| `servingState` | string enum | Output only. The serving state of the model: `ACTIVE`, `NOT_ACTIVE`. Values: `SERVING_STATE_UNSPECIFIED`, `INACTIVE`, `ACTIVE`, `TUNED`. |
| `trainingState` | string enum | Optional. The training state that the model is in (e.g. `TRAINING` or `PAUSED`). Since part of the cost of running the service is frequency of training - this can be used to determine when to train model in order to control cost. If not specified: the default value for `CreateModel` method is `TRAINING`. The default value for `UpdateModel` method is to keep the state the same as before. Values: `TRAINING_STATE_UNSPECIFIED`, `PAUSED`, `TRAINING`. |
| `tuningOperation` | string | Output only. The tune operation associated with the model. Can be used to determine if there is an ongoing tune for this recommendation. Empty field implies no tune is goig on. |
| `type` | string | Required. The type of model e.g. `home-page`. Currently supported values: `recommended-for-you`, `others-you-may-like`, `frequently-bought-together`, `page-optimization`, `similar-items`, `buy-it-again`, `on-sale-items`, and `recently-viewed`(readonly value). This field together with optimization_objective describe model metadata to use to control model training and serving. See https://cloud.google.com/retail/docs/models for more details on what the model metadata control and which combination of parameters are valid. For invalid combinations of parameters (e.g. type = `frequently-bought-together` and optimization_objective = `ctr`), you receive an error 400 if you try to create/update a recommendation with this set of knobs. |
| `updateTime` | string (google-datetime) | Output only. Timestamp the Recommendation Model was last updated. E.g. if a Recommendation Model was paused - this would be the time the pause was initiated. |

### `GoogleCloudRetailV2alphaModelFrequentlyBoughtTogetherFeaturesConfig` fields

| Field | Type | Description |
|---|---|---|
| `contextProductsType` | string enum | Optional. Specifies the context of the model when it is used in predict requests. Can only be set for the `frequently-bought-together` type. If it isn't specified, it defaults to MULTIPLE_CONTEXT_PRODUCTS. Values: `CONTEXT_PRODUCTS_TYPE_UNSPECIFIED`, `SINGLE_CONTEXT_PRODUCT`, `MULTIPLE_CONTEXT_PRODUCTS`. `CONTEXT_PRODUCTS_TYPE_UNSPECIFIED` defaults to `MULTIPLE_CONTEXT_PRODUCTS`. |

### `GoogleCloudRetailV2alphaModelModelFeaturesConfig` fields

| Field | Type | Description |
|---|---|---|
| `frequentlyBoughtTogetherConfig` | GoogleCloudRetailV2alphaModelFrequentlyBoughtTogetherFeaturesConfig | Additional configs for frequently-bought-together models. |

### `GoogleCloudRetailV2alphaModelPageOptimizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `pageOptimizationEventType` | string | Required. The type of UserEvent this page optimization is shown for. Each page has an associated event type - this will be the corresponding event type for the page that the page optimization model is used on. Supported types: \* `add-to-cart`: Products being added to cart. \* `detail-page-view`: Products detail page viewed. \* `home-page-view`: Homepage viewed \* `category-page-view`: Homepage viewed \* `shopping-cart-page-view`: User viewing a shopping cart. `home-page-view` only allows models with type `recommended-for-you`. All other page_optimization_event_type allow all Model.types. |
| `panels` | `array<GoogleCloudRetailV2alphaModelPageOptimizationConfigPanel>` | Required. A list of panel configurations. Limit = 5. |
| `restriction` | string enum | Optional. How to restrict results across panels e.g. can the same ServingConfig be shown on multiple panels at once. If unspecified, default to `UNIQUE_MODEL_RESTRICTION`. Values: `RESTRICTION_UNSPECIFIED`, `NO_RESTRICTION`, `UNIQUE_SERVING_CONFIG_RESTRICTION`, `UNIQUE_MODEL_RESTRICTION`, `UNIQUE_MODEL_TYPE_RESTRICTION`. |

### `GoogleCloudRetailV2alphaModelPageOptimizationConfigCandidate` fields

| Field | Type | Description |
|---|---|---|
| `servingConfigId` | string | This has to be a valid ServingConfig identifier. For example, for a ServingConfig with full name: `projects/*/locations/global/catalogs/default_catalog/servingConfigs/my_candidate_config`, this would be `my_candidate_config`. |

### `GoogleCloudRetailV2alphaModelPageOptimizationConfigPanel` fields

| Field | Type | Description |
|---|---|---|
| `candidates` | `array<GoogleCloudRetailV2alphaModelPageOptimizationConfigCandidate>` | Required. The candidates to consider on the panel. |
| `defaultCandidate` | GoogleCloudRetailV2alphaModelPageOptimizationConfigCandidate | Required. The default candidate. If the model fails at serving time, we fall back to the default. |
| `displayName` | string | Optional. The name to display for the panel. |

## Notes

- Generated from the Discovery document(s) v2, v2beta, v2alpha of `retail` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/retail.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v2 (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/retail.v2.json, v2beta (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/retail.v2beta.json, v2alpha (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/retail.v2alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `GoogleCloudRetailV2alphaListCatalogsResponse` and `GoogleCloudRetailV2alphaListProductsResponse` end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudRetailV2SearchResponse` ends with "In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` field that the request body type of the method returning this type defines in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudRetailV2alphaConversationalSearchRequestConversationalFilteringSpec.enableConversationalFiltering`, `GoogleCloudRetailV2alphaMerchantCenterAccountLinkMerchantCenterFeedFilter.primaryFeedId` and `GoogleCloudRetailV2alphaMerchantCenterFeedFilter.primaryFeedId` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Corrected from the official docs (the Discovery text above is verbatim): `ServingConfig.name` and the `name` parameter of `retail.projects.locations.catalogs.servingConfigs.patch` give `projects/*/locations/global/catalogs/*/servingConfig/*` (singular `servingConfig`; the proto comment in google/cloud/retail/v2/serving_config.proto at googleapis commit `97f6460` has the same text); the Discovery path pattern is `^projects/[^/]+/locations/[^/]+/catalogs/[^/]+/servingConfigs/[^/]+$` and the proto resource pattern is `projects/{project}/locations/{location}/catalogs/{catalog}/servingConfigs/{serving_config}` (plural `servingConfigs`).
- Corrected from the source proto: Discovery dropped the `<project number>` placeholder of the Retail service agent address in the `ImportProductsRequest.notificationPubsubTopic` description (v2, v2alpha and v2beta, shown as `service-@gcp-sa-retail.iam.gserviceaccount.com`); in google/cloud/retail/v2/import_config.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/retail/v2/import_config.proto; v2alpha and v2beta are the same) it is `service-<project number>@gcp-sa-retail.iam.gserviceaccount.com`.
- Deprecated: `GoogleCloudRetailV2SearchRequestConversationalSearchSpecUserAnswerSelectedAnswer.productAttributeValues` (v2) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2SearchResponseConversationalSearchResult.additionalFilters` (v2) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2alphaCompleteQueryResponse.recentSearchResults` (v2alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2alphaCompleteQueryResponseCompletionResult.agentPrompts` (v2alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use CompleteQueryResponse.agent_prompts instead."
- Deprecated: `GoogleCloudRetailV2alphaCompleteQueryResponseRecentSearchResult` (v2alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2alphaConversationalSearchRequestConversationalFilteringSpec.enableConversationalFiltering` (v2alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Please use ConversationalFilteringSpec.conversational_filtering_mode instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `conversationalFilteringMode` (`conversational_filtering_mode` in the description).
- Deprecated: `GoogleCloudRetailV2alphaCustomAttribute.indexable` (v2alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2alphaCustomAttribute.searchable` (v2alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2alphaExportProductsRequest.filter` (v2alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2alphaExportUserEventsRequest.filter` (v2alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2alphaImportMetadata.requestId` (v2, v2beta, v2alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2alphaImportProductsRequest.requestId` (v2alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has no effect."
- Deprecated: `GoogleCloudRetailV2alphaMerchantCenterAccountLinkMerchantCenterFeedFilter.primaryFeedId` (v2, v2beta, v2alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: use data_source_id instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `dataSourceId` (`data_source_id` in the description).
- Deprecated: `GoogleCloudRetailV2alphaMerchantCenterFeedFilter.primaryFeedId` (v2alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: use data_source_id instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `dataSourceId` (`data_source_id` in the description).
- Source: https://retail.googleapis.com/$discovery/rest?version=v2, https://retail.googleapis.com/$discovery/rest?version=v2beta, https://retail.googleapis.com/$discovery/rest?version=v2alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

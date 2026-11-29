---
source:
  - https://retail.googleapis.com/$discovery/rest?version=v2
  - https://retail.googleapis.com/$discovery/rest?version=v2beta
  - https://retail.googleapis.com/$discovery/rest?version=v2alpha
---

# AI Commerce Search API message schemas (retail) (part 1/4)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/retail/`.

### `GoogleApiHttpBody`

- Message that represents an arbitrary HTTP body. It should only be used for payload formats that can't be represented as JSON, such as raw binary or an HTML page. This message can be used both in streaming and non-streaming API methods in the request as well as the response. It can be used as a top-level request field, which is convenient if one wants to extract parameters from either the URL or HTTP template into the request fields and also want access to the raw HTTP body. Example: message GetResourceRequest { // A unique request id. string request_id = 1; // The raw HTTP body is bound to this field. google.api.HttpBody http_body = 2; } service ResourceService { rpc GetResource(GetResourceRequest) returns (google.api.HttpBody); rpc UpdateResource(google.api.HttpBody) returns (google.protobuf.Empty); } Example with streaming methods: service CaldavService { rpc GetCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); rpc UpdateCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); } Use of this type only changes how the request and response bodies are handled, all other features will continue to work unchanged.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailLoggingErrorContext`

- A description of the context in which an error occurred.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailLoggingErrorLog`

- An error log which is reported to the Error Reporting system. This proto a superset of google.devtools.clouderrorreporting.v1beta1.ReportedErrorEvent.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailLoggingHttpRequestContext`

- HTTP request data that is related to a reported error.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailLoggingImportErrorContext`

- The error payload that is populated on LRO import APIs, including "google.cloud.retail.v2.ProductService.ImportProducts" and "google.cloud.retail.v2.EventService.ImportUserEvents".
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailLoggingServiceContext`

- Describes a running service that sends errors.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailLoggingSourceLocation`

- Indicates a location in the source code of the service for which errors are reported.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2AddCatalogAttributeRequest`

- Request for CatalogService.AddCatalogAttribute method.
- Version: v2

### `GoogleCloudRetailV2AddControlRequest`

- Request for AddControl method.
- Version: v2

### `GoogleCloudRetailV2AddFulfillmentPlacesMetadata`

- Metadata related to the progress of the AddFulfillmentPlaces operation. Currently empty because there is no meaningful metadata populated from the ProductService.AddFulfillmentPlaces method.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2AddFulfillmentPlacesRequest`

- Request message for ProductService.AddFulfillmentPlaces method.
- Version: v2

### `GoogleCloudRetailV2AddFulfillmentPlacesResponse`

- Response of the AddFulfillmentPlacesRequest. Currently empty because there is no meaningful response populated from the ProductService.AddFulfillmentPlaces method.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2AddLocalInventoriesMetadata`

- Metadata related to the progress of the AddLocalInventories operation. Currently empty because there is no meaningful metadata populated from the ProductService.AddLocalInventories method.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2AddLocalInventoriesRequest`

- Request message for ProductService.AddLocalInventories method.
- Version: v2

### `GoogleCloudRetailV2AddLocalInventoriesResponse`

- Response of the ProductService.AddLocalInventories API. Currently empty because there is no meaningful response populated from the ProductService.AddLocalInventories method.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2AttributesConfig`

- Catalog level attribute config.
- Version: v2

### `GoogleCloudRetailV2Audience`

- An intended audience of the Product for whom it's sold.
- Version: v2

### `GoogleCloudRetailV2BatchUpdateGenerativeQuestionConfigsRequest`

- Request for BatchUpdateGenerativeQuestionConfig method.
- Version: v2

### `GoogleCloudRetailV2BatchUpdateGenerativeQuestionConfigsResponse`

- Aggregated response for UpdateGenerativeQuestionConfig method.
- Version: v2

### `GoogleCloudRetailV2BigQueryOutputResult`

- A BigQuery output result.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2BigQuerySource`

- BigQuery source import data from.
- Version: v2

### `GoogleCloudRetailV2Catalog`

- The catalog configuration.
- Version: v2

### `GoogleCloudRetailV2CatalogAttribute`

- Catalog level attribute config for an attribute. For example, if customers want to enable/disable facet for a specific attribute.
- Version: v2

### `GoogleCloudRetailV2CatalogAttributeFacetConfig`

- Possible options for the facet that corresponds to the current attribute config.
- Version: v2

### `GoogleCloudRetailV2CatalogAttributeFacetConfigIgnoredFacetValues`

- Facet values to ignore on facets during the specified time range for the given SearchResponse.Facet.key attribute.
- Version: v2

### `GoogleCloudRetailV2CatalogAttributeFacetConfigMergedFacet`

- The current facet key (i.e. attribute config) maps into the merged_facet_key. A facet key can have at most one child. The current facet key and the merged facet key need both to be textual custom attributes or both numerical custom attributes (same type).
- Version: v2

### `GoogleCloudRetailV2CatalogAttributeFacetConfigMergedFacetValue`

- Replaces a set of textual facet values by the same (possibly different) merged facet value. Each facet value should appear at most once as a value per CatalogAttribute. This feature is available only for textual custom attributes.
- Version: v2

### `GoogleCloudRetailV2CatalogAttributeFacetConfigRerankConfig`

- Options to rerank based on facet values engaged by the user for the current key. That key needs to be a custom textual key and facetable. To use this control, you also need to pass all the facet keys engaged by the user in the request using the field \[SearchRequest.FacetSpec\]. In particular, if you don't pass the facet keys engaged that you want to rerank on, this control won't be effective. Moreover, to obtain better results, the facet values that you want to rerank on should be close to English (ideally made of words, underscores, and spaces).
- Version: v2

### `GoogleCloudRetailV2CollectUserEventRequest`

- Request message for CollectUserEvent method.
- Version: v2

### `GoogleCloudRetailV2ColorInfo`

- The color information of a Product.
- Version: v2

### `GoogleCloudRetailV2CompleteQueryResponse`

- Response of the autocomplete query.
- Version: v2

### `GoogleCloudRetailV2CompleteQueryResponseAttributeResult`

- Resource that represents attribute results.
- Version: v2

### `GoogleCloudRetailV2CompleteQueryResponseCompletionResult`

- Resource that represents completion results.
- Version: v2

### `GoogleCloudRetailV2CompleteQueryResponseRecentSearchResult`

- Deprecated: Recent search of this user.
- Version: v2

### `GoogleCloudRetailV2CompletionConfig`

- Catalog level autocomplete config for customers to customize autocomplete feature's settings.
- Version: v2

### `GoogleCloudRetailV2CompletionDataInputConfig`

- The input config source for completion data.
- Version: v2

### `GoogleCloudRetailV2CompletionDetail`

- Detailed completion information including completion attribution token and clicked completion info.
- Version: v2

### `GoogleCloudRetailV2Condition`

- Metadata that is used to define a condition that triggers an action. A valid condition must specify at least one of 'query_terms' or 'products_filter'. If multiple fields are specified, the condition is met if all the fields are satisfied e.g. if a set of query terms and product_filter are set, then only items matching the product_filter for requests with a query matching the query terms wil get boosted.
- Version: v2

### `GoogleCloudRetailV2ConditionQueryTerm`

- Query terms that we want to match on.
- Version: v2

### `GoogleCloudRetailV2ConditionTimeRange`

- Used for time-dependent conditions. Example: Want to have rule applied for week long sale.
- Version: v2

### `GoogleCloudRetailV2Control`

- Configures dynamic metadata that can be linked to a ServingConfig and affect search or recommendation results at serving time.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchCustomizationConfig`

- The public proto to represent the conversational search customization config. It will be converted to the internal proto in the backend.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchRequest`

- Request message for ConversationalSearchService.ConversationalSearch method.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchRequestConversationalFilteringSpec`

- This field specifies all conversational filtering related parameters addition to conversational retail search.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchRequestSearchParams`

- Search parameters.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchRequestUserAnswer`

- This field specifies the current user answer during the conversational filtering search. This can be either user selected from suggested answers or user input plain text.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchRequestUserAnswerSelectedAnswer`

- This field specifies the selected answers during the conversational search.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchResponse`

- Response message for ConversationalSearchService.ConversationalSearch method.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchResponseConversationalFilteringResult`

- This field specifies all related information that is needed on client side for UI rendering of conversational filtering search.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchResponseConversationalFilteringResultAdditionalFilter`

- Additional filter that client side need to apply.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchResponseFollowupQuestion`

- The conversational followup question generated for Intent refinement.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchResponseFollowupQuestionSuggestedAnswer`

- Suggested answers to the follow-up question. If it's numerical attribute, only ProductAttributeInterval will be set. If it's textual attribute, only productAttributeValue will be set.
- Version: v2

### `GoogleCloudRetailV2ConversationalSearchResponseRefinedSearch`

- The proposed refined search for intent-refinement/bundled shopping conversation. When using CONVERSATIONAL_FILTER_ONLY mode, the refined_query from search response will be populated here.
- Version: v2

### `GoogleCloudRetailV2CreateModelMetadata`

- Metadata associated with a create operation.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2CustomAttribute`

- A custom attribute that is not explicitly modeled in Product.
- Version: v2

### `GoogleCloudRetailV2DoubleList`

- A message with a list of double values.
- Version: v2

### `GoogleCloudRetailV2ExperimentInfo`

- Metadata for active A/B testing experiment.
- Version: v2

### `GoogleCloudRetailV2ExperimentInfoServingConfigExperiment`

- Metadata for active serving config A/B tests.
- Version: v2

### `GoogleCloudRetailV2ExportAnalyticsMetricsRequest`

- Request message for the `ExportAnalyticsMetrics` method.
- Version: v2

### `GoogleCloudRetailV2ExportAnalyticsMetricsResponse`

- Response of the ExportAnalyticsMetricsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2ExportErrorsConfig`

- Configuration of destination for Export related errors.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2ExportMetadata`

- Metadata related to the progress of the Export operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2FulfillmentInfo`

- Fulfillment information, such as the store IDs for in-store pickup or region IDs for different shipping methods.
- Version: v2

### `GoogleCloudRetailV2GcsOutputResult`

- A Gcs output result.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2GcsSource`

- Google Cloud Storage location for input content.
- Version: v2

### `GoogleCloudRetailV2GenerativeQuestionConfig`

- Configuration for a single generated question.
- Version: v2

### `GoogleCloudRetailV2GenerativeQuestionsFeatureConfig`

- Configuration for overall generative question feature state.
- Version: v2

### `GoogleCloudRetailV2GetDefaultBranchResponse`

- Response message of CatalogService.GetDefaultBranch.
- Version: v2

### `GoogleCloudRetailV2Image`

- Product image. Recommendations AI and Retail Search use product images to improve prediction and search results. Product images can be returned in results, and are shown in prediction or search previews in the console. Please try to provide correct product images and avoid using images with size too small.
- Version: v2

### `GoogleCloudRetailV2ImportCompletionDataRequest`

- Request message for ImportCompletionData methods.
- Version: v2

### `GoogleCloudRetailV2ImportCompletionDataResponse`

- Response of the ImportCompletionDataRequest. If the long running operation is done, this message is returned by the google.longrunning.Operations.response field if the operation is successful.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2ImportErrorsConfig`

- Configuration of destination for Import related errors.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2ImportMetadata`

- Metadata related to the progress of the Import operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2ImportProductsRequest`

- Request message for Import methods.
- Version: v2

### `GoogleCloudRetailV2ImportProductsResponse`

- Response of the ImportProductsRequest. If the long running operation is done, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2ImportUserEventsRequest`

- Request message for the ImportUserEvents request.
- Version: v2

### `GoogleCloudRetailV2ImportUserEventsResponse`

- Response of the ImportUserEventsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2IntentClassificationConfig`

- The public proto to represent the intent classification config. It will be converted to the internal proto in the backend.
- Version: v2

### `GoogleCloudRetailV2IntentClassificationConfigExample`

- An example for intent classification.
- Version: v2

### `GoogleCloudRetailV2IntentClassificationConfigInlineForceIntent`

- An inline force intent classification configuration.
- Version: v2

### `GoogleCloudRetailV2IntentClassificationConfigInlineSource`

- Inline source for intent classifications.
- Version: v2

### `GoogleCloudRetailV2Interval`

- A floating point interval.
- Version: v2

### `GoogleCloudRetailV2ListCatalogsResponse`

- Response for CatalogService.ListCatalogs method.
- Version: v2

### `GoogleCloudRetailV2ListControlsResponse`

- Response for ListControls method.
- Version: v2

### `GoogleCloudRetailV2ListGenerativeQuestionConfigsResponse`

- Response for ListQuestions method.
- Version: v2

### `GoogleCloudRetailV2ListModelsResponse`

- Response to a ListModelRequest.
- Version: v2

### `GoogleCloudRetailV2ListProductsResponse`

- Response message for ProductService.ListProducts method.
- Version: v2

### `GoogleCloudRetailV2ListServingConfigsResponse`

- Response for ListServingConfigs method.
- Version: v2

### `GoogleCloudRetailV2LocalInventory`

- The inventory information at a place (e.g. a store) identified by a place ID.
- Version: v2

### `GoogleCloudRetailV2Model`

- Metadata that describes the training and serving parameters of a Model. A Model can be associated with a ServingConfig and then queried through the Predict API.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2ModelFrequentlyBoughtTogetherFeaturesConfig`

- Additional configs for the frequently-bought-together model type.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2ModelModelFeaturesConfig`

- Additional model features config.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2ModelServingConfigList`

- Represents an ordered combination of valid serving configs, which can be used for `PAGE_OPTIMIZATION` recommendations.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2OutputConfig`

- The output configuration setting.
- Version: v2

### `GoogleCloudRetailV2OutputConfigBigQueryDestination`

- The BigQuery output destination configuration.
- Version: v2

### `GoogleCloudRetailV2OutputConfigGcsDestination`

- The Google Cloud Storage output destination configuration.
- Version: v2

### `GoogleCloudRetailV2OutputResult`

- Output result that stores the information about where the exported data is stored.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2PanelInfo`

- Detailed panel information associated with a user event.
- Version: v2

### `GoogleCloudRetailV2PauseModelRequest`

- Request for pausing training of a model.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2PinControlMetadata`

- Metadata for pinning to be returned in the response. This is used for distinguishing between applied vs dropped pins.
- Version: v2

### `GoogleCloudRetailV2PinControlMetadataProductPins`

- List of product ids which have associated pins.
- Version: v2

### `GoogleCloudRetailV2PredictRequest`

- Request message for Predict method.
- Version: v2

### `GoogleCloudRetailV2PredictResponse`

- Response message for predict method.
- Version: v2

### `GoogleCloudRetailV2PredictResponsePredictionResult`

- PredictionResult represents the recommendation prediction results.
- Version: v2

### `GoogleCloudRetailV2PriceInfo`

- The price information of a Product.
- Version: v2

### `GoogleCloudRetailV2PriceInfoPriceRange`

- The price range of all variant Product having the same Product.primary_product_id.
- Version: v2

### `GoogleCloudRetailV2Product`

- Product captures all metadata information of items to be recommended or searched.
- Version: v2

### `GoogleCloudRetailV2ProductAttributeInterval`

- Product attribute name and numeric interval.
- Version: v2

### `GoogleCloudRetailV2ProductAttributeValue`

- Product attribute which structured by an attribute name and value. This structure is used in conversational search filters and answers. For example, if we have `name=color` and `value=red`, this means that the color is `red`.
- Version: v2

### `GoogleCloudRetailV2ProductDetail`

- Detailed product information associated with a user event.
- Version: v2

### `GoogleCloudRetailV2ProductInlineSource`

- The inline source for the input config for ImportProducts method.
- Version: v2

### `GoogleCloudRetailV2ProductInputConfig`

- The input config source for products.
- Version: v2

### `GoogleCloudRetailV2ProductLevelConfig`

- Configures what level the product should be uploaded with regards to how users will be send events and how predictions will be made.
- Version: v2

### `GoogleCloudRetailV2Promotion`

- Promotion specification.
- Version: v2

### `GoogleCloudRetailV2PurchaseTransaction`

- A transaction represents the entire purchase transaction.
- Version: v2

### `GoogleCloudRetailV2PurgeMetadata`

- Metadata related to the progress of the Purge operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2PurgeProductsMetadata`

- Metadata related to the progress of the PurgeProducts operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2PurgeProductsRequest`

- Request message for PurgeProducts method.
- Version: v2

### `GoogleCloudRetailV2PurgeProductsResponse`

- Response of the PurgeProductsRequest. If the long running operation is successfully done, then this message is returned by the google.longrunning.Operations.response field.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2PurgeUserEventsRequest`

- Request message for PurgeUserEvents method.
- Version: v2

### `GoogleCloudRetailV2PurgeUserEventsResponse`

- Response of the PurgeUserEventsRequest. If the long running operation is successfully done, then this message is returned by the google.longrunning.Operations.response field.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2Rating`

- The rating of a Product.
- Version: v2

### `GoogleCloudRetailV2RejoinUserEventsMetadata`

- Metadata for `RejoinUserEvents` method.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2RejoinUserEventsRequest`

- Request message for RejoinUserEvents method.
- Version: v2

### `GoogleCloudRetailV2RejoinUserEventsResponse`

- Response message for `RejoinUserEvents` method.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2RemoveCatalogAttributeRequest`

- Request for CatalogService.RemoveCatalogAttribute method.
- Version: v2

### `GoogleCloudRetailV2RemoveControlRequest`

- Request for RemoveControl method.
- Version: v2

### `GoogleCloudRetailV2RemoveFulfillmentPlacesMetadata`

- Metadata related to the progress of the RemoveFulfillmentPlaces operation. Currently empty because there is no meaningful metadata populated from the ProductService.RemoveFulfillmentPlaces method.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2RemoveFulfillmentPlacesRequest`

- Request message for ProductService.RemoveFulfillmentPlaces method.
- Version: v2

### `GoogleCloudRetailV2RemoveFulfillmentPlacesResponse`

- Response of the RemoveFulfillmentPlacesRequest. Currently empty because there is no meaningful response populated from the ProductService.RemoveFulfillmentPlaces method.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2RemoveLocalInventoriesMetadata`

- Metadata related to the progress of the RemoveLocalInventories operation. Currently empty because there is no meaningful metadata populated from the ProductService.RemoveLocalInventories method.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2RemoveLocalInventoriesRequest`

- Request message for ProductService.RemoveLocalInventories method.
- Version: v2

### `GoogleCloudRetailV2RemoveLocalInventoriesResponse`

- Response of the ProductService.RemoveLocalInventories API. Currently empty because there is no meaningful response populated from the ProductService.RemoveLocalInventories method.
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2ReplaceCatalogAttributeRequest`

- Request for CatalogService.ReplaceCatalogAttribute method.
- Version: v2

### `GoogleCloudRetailV2ResumeModelRequest`

- Request for resuming training of a model.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2Rule`

- A rule is a condition-action pair \* A condition defines when a rule is to be triggered. \* An action specifies what occurs on that trigger. Currently rules only work for controls with SOLUTION_TYPE_SEARCH.
- Version: v2

### `GoogleCloudRetailV2RuleBoostAction`

- A boost action to apply to results matching condition specified above.
- Version: v2

### `GoogleCloudRetailV2RuleDoNotAssociateAction`

- Prevents `query_term` from being associated with specified terms during search. Example: Don't associate "gShoe" and "cheap".
- Version: v2

### `GoogleCloudRetailV2RuleFilterAction`

- \* Rule Condition: - No Condition.query_terms provided is a global match. - 1 or more Condition.query_terms provided are combined with OR operator. \* Action Input: The request query and filter that are applied to the retrieved products, in addition to any filters already provided with the SearchRequest. The AND operator is used to combine the query's existing filters with the filter rule(s). NOTE: May result in 0 results when filters conflict. \* Action Result: Filters the returned objects to be ONLY those that passed the filter.
- Version: v2

### `GoogleCloudRetailV2RuleForceReturnFacetAction`

- Force returns an attribute/facet in the request around a certain position or above. \* Rule Condition: Must specify non-empty Condition.query_terms (for search only) or Condition.page_categories (for browse only), but can't specify both. \* Action Inputs: attribute name, position \* Action Result: Will force return a facet key around a certain position or above if the condition is satisfied. Example: Suppose the query is "shoes", the Condition.query_terms is "shoes", the ForceReturnFacetAction.FacetPositionAdjustment.attribute_name is "size" and the ForceReturnFacetAction.FacetPositionAdjustment.position is 8. Two cases: a) The facet key "size" is not already in the top 8 slots, then the facet "size" will appear at a position close to 8. b) The facet key "size" in among the top 8 positions in the request, then it will stay at its current rank.
- Version: v2

### `GoogleCloudRetailV2RuleForceReturnFacetActionFacetPositionAdjustment`

- Each facet position adjustment consists of a single attribute name (i.e. facet key) along with a specified position.
- Version: v2

### `GoogleCloudRetailV2RuleIgnoreAction`

- Prevents a term in the query from being used in search. Example: Don't search for "shoddy".
- Version: v2

### `GoogleCloudRetailV2RuleOnewaySynonymsAction`

- Maps a set of terms to a set of synonyms. Set of synonyms will be treated as synonyms of each query term only. `query_terms` will not be treated as synonyms of each other. Example: "sneakers" will use a synonym of "shoes". "shoes" will not use a synonym of "sneakers".
- Version: v2

### `GoogleCloudRetailV2RulePinAction`

- Pins one or more specified products to a specific position in the results. \* Rule Condition: Must specify non-empty Condition.query_terms (for search only) or Condition.page_categories (for browse only), but can't specify both. \* Action Input: mapping of `[pin_position, product_id]` pairs (pin position uses 1-based indexing). \* Action Result: Will pin products with matching ids to the position specified in the final result order. Example: Suppose the query is `shoes`, the Condition.query_terms is `shoes` and the pin_map has `{1, "pid1"}`, then product with `pid1` will be pinned to the top position in the final results. If multiple PinActions are matched to a single request the actions will be processed from most to least recently updated. Pins to positions larger than the max allowed page size of 120 are not allowed.
- Version: v2

### `GoogleCloudRetailV2RuleRedirectAction`

- Redirects a shopper to a specific page. \* Rule Condition: Must specify Condition.query_terms. \* Action Input: Request Query \* Action Result: Redirects shopper to provided uri.
- Version: v2

### `GoogleCloudRetailV2RuleRemoveFacetAction`

- Removes an attribute/facet in the request if is present. \* Rule Condition: Must specify non-empty Condition.query_terms (for search only) or Condition.page_categories (for browse only), but can't specify both. \* Action Input: attribute name \* Action Result: Will remove the attribute (as a facet) from the request if it is present. Example: Suppose the query is "shoes", the Condition.query_terms is "shoes" and the attribute name "size", then facet key "size" will be removed from the request (if it is present).
- Version: v2

### `GoogleCloudRetailV2RuleReplacementAction`

- Replaces a term in the query. Multiple replacement candidates can be specified. All `query_terms` will be replaced with the replacement term. Example: Replace "gShoe" with "google shoe".
- Version: v2

### `GoogleCloudRetailV2RuleTwowaySynonymsAction`

- Creates a set of terms that will be treated as synonyms of each other. Example: synonyms of "sneakers" and "shoes": \* "sneakers" will use a synonym of "shoes". \* "shoes" will use a synonym of "sneakers".
- Version: v2

### `GoogleCloudRetailV2SafetySetting`

- Safety settings.
- Version: v2

### `GoogleCloudRetailV2SearchRequest`

- Request message for SearchService.Search method.
- Version: v2

### `GoogleCloudRetailV2SearchRequestBoostSpec`

- Boost specification to boost certain items.
- Version: v2

### `GoogleCloudRetailV2SearchRequestBoostSpecConditionBoostSpec`

- Boost applies to products which match a condition.
- Version: v2

### `GoogleCloudRetailV2SearchRequestConversationalSearchSpec`

- This field specifies all conversational related parameters addition to traditional retail search.
- Version: v2

### Shape of `GoogleApiHttpBody`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "contentType": "string",
  "data": "string (byte)",
  "extensions": "array<map<string, any>>"
}
```

### Example `GoogleApiHttpBody` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "contentType": "",
  "data": "",
  "extensions": []
}
```

## Options / Props

### `GoogleApiHttpBody` fields

| Field | Type | Description |
|---|---|---|
| `contentType` | string | The HTTP Content-Type header value specifying the content type of the body. |
| `data` | string (byte) | The HTTP request/response body as raw binary. |
| `extensions` | `array<map<string, any>>` | Application specific response metadata. Must be set in the first response for streaming APIs. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleCloudRetailLoggingErrorContext` fields

| Field | Type | Description |
|---|---|---|
| `httpRequest` | GoogleCloudRetailLoggingHttpRequestContext | The HTTP request which was processed when the error was triggered. |
| `reportLocation` | GoogleCloudRetailLoggingSourceLocation | The location in the source code where the decision was made to report the error, usually the place where it was logged. |

### `GoogleCloudRetailLoggingErrorLog` fields

| Field | Type | Description |
|---|---|---|
| `context` | GoogleCloudRetailLoggingErrorContext | A description of the context in which the error occurred. |
| `importPayload` | GoogleCloudRetailLoggingImportErrorContext | The error payload that is populated on LRO import APIs. |
| `message` | string | A message describing the error. |
| `requestPayload` | `map<string, any>` | The API request payload, represented as a protocol buffer. Most API request types are supported. For example: "type.googleapis.com/google.cloud.retail.v2.ProductService.CreateProductRequest" "type.googleapis.com/google.cloud.retail.v2.UserEventService.WriteUserEventRequest" |
| `responsePayload` | `map<string, any>` | The API response payload, represented as a protocol buffer. This is used to log some "soft errors", where the response is valid but we consider there are some quality issues like unjoined events. The following API responses are supported and no PII is included: "google.cloud.retail.v2.PredictionService.Predict" "google.cloud.retail.v2.UserEventService.WriteUserEvent" "google.cloud.retail.v2.UserEventService.CollectUserEvent" |
| `serviceContext` | GoogleCloudRetailLoggingServiceContext | The service context in which this error has occurred. |
| `status` | GoogleRpcStatus | The RPC status associated with the error log. |

### `GoogleCloudRetailLoggingHttpRequestContext` fields

| Field | Type | Description |
|---|---|---|
| `responseStatusCode` | integer (int32) | The HTTP response status code for the request. |

### `GoogleCloudRetailLoggingImportErrorContext` fields

| Field | Type | Description |
|---|---|---|
| `catalogItem` | string | The detailed content which caused the error on importing a catalog item. |
| `gcsPath` | string | Cloud Storage file path of the import source. Can be set for batch operation error. |
| `lineNumber` | string | Line number of the content in file. Should be empty for permission or batch operation error. |
| `operationName` | string | The operation resource name of the LRO. |
| `product` | string | The detailed content which caused the error on importing a product. |
| `userEvent` | string | The detailed content which caused the error on importing a user event. |

### `GoogleCloudRetailLoggingServiceContext` fields

| Field | Type | Description |
|---|---|---|
| `service` | string | An identifier of the service. For example, "retail.googleapis.com". |

### `GoogleCloudRetailLoggingSourceLocation` fields

| Field | Type | Description |
|---|---|---|
| `functionName` | string | Human-readable name of a function or method. For example, "google.cloud.retail.v2.UserEventService.ImportUserEvents". |

### `GoogleCloudRetailV2AddCatalogAttributeRequest` fields

| Field | Type | Description |
|---|---|---|
| `catalogAttribute` | GoogleCloudRetailV2CatalogAttribute | Required. The CatalogAttribute to add. |

### `GoogleCloudRetailV2AddControlRequest` fields

| Field | Type | Description |
|---|---|---|
| `controlId` | string | Required. The id of the control to apply. Assumed to be in the same catalog as the serving config - if id is not found a NOT_FOUND error is returned. |

### `GoogleCloudRetailV2AddFulfillmentPlacesRequest` fields

| Field | Type | Description |
|---|---|---|
| `addTime` | string (google-datetime) | The time when the fulfillment updates are issued, used to prevent out-of-order updates on fulfillment information. If not provided, the internal system time will be used. |
| `allowMissing` | boolean | If set to true, and the Product is not found, the fulfillment information will still be processed and retained for at most 1 day and processed once the Product is created. If set to false, a NOT_FOUND error is returned if the Product is not found. |
| `placeIds` | `array<string>` | Required. The IDs for this type, such as the store IDs for "pickup-in-store" or the region IDs for "same-day-delivery" to be added for this type. Duplicate IDs will be automatically ignored. At least 1 value is required, and a maximum of 2000 values are allowed. Each value must be a string with a length limit of 10 characters, matching the pattern `[a-zA-Z0-9_-]+`, such as "store1" or "REGION-2". Otherwise, an INVALID_ARGUMENT error is returned. If the total number of place IDs exceeds 2000 for this type after adding, then the update will be rejected. |
| `type` | string | Required. The fulfillment type, including commonly used types (such as pickup in store and same day delivery), and custom types. Supported values: \* "pickup-in-store" \* "ship-to-store" \* "same-day-delivery" \* "next-day-delivery" \* "custom-type-1" \* "custom-type-2" \* "custom-type-3" \* "custom-type-4" \* "custom-type-5" If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. This field directly corresponds to Product.fulfillment_info.type. |

### `GoogleCloudRetailV2AddLocalInventoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `addMask` | string (google-fieldmask) | Indicates which inventory fields in the provided list of LocalInventory to update. The field is updated to the provided value. If a field is set while the place does not have a previous local inventory, the local inventory at that store is created. If a field is set while the value of that field is not provided, the original field value, if it exists, is deleted. If the mask is not set or set with empty paths, all inventory fields will be updated. If an unsupported or unknown field is provided, an INVALID_ARGUMENT error is returned and the entire update will be ignored. |
| `addTime` | string (google-datetime) | The time when the inventory updates are issued. Used to prevent out-of-order updates on local inventory fields. If not provided, the internal system time will be used. |
| `allowMissing` | boolean | If set to true, and the Product is not found, the local inventory will still be processed and retained for at most 1 day and processed once the Product is created. If set to false, a NOT_FOUND error is returned if the Product is not found. |
| `localInventories` | `array<GoogleCloudRetailV2LocalInventory>` | Required. A list of inventory information at difference places. Each place is identified by its place ID. At most 3000 inventories are allowed per request. |

### `GoogleCloudRetailV2AttributesConfig` fields

| Field | Type | Description |
|---|---|---|
| `attributeConfigLevel` | string enum | Output only. The AttributeConfigLevel used for this catalog. Values: `ATTRIBUTE_CONFIG_LEVEL_UNSPECIFIED`, `PRODUCT_LEVEL_ATTRIBUTE_CONFIG`, `CATALOG_LEVEL_ATTRIBUTE_CONFIG`. `ATTRIBUTE_CONFIG_LEVEL_UNSPECIFIED` defaults to `CATALOG_LEVEL_ATTRIBUTE_CONFIG`. |
| `catalogAttributes` | `map<string, GoogleCloudRetailV2CatalogAttribute>` | Enable attribute(s) config at catalog level. For example, indexable, dynamic_facetable, or searchable for each attribute. The key is catalog attribute's name. For example: `color`, `brands`, `attributes.custom_attribute`, such as `attributes.xyz`. The maximum number of catalog attributes allowed in a request is 1000. |
| `name` | string | Required. Immutable. The fully qualified resource name of the attribute config. Format: `projects/*/locations/*/catalogs/*/attributesConfig` |

### `GoogleCloudRetailV2Audience` fields

| Field | Type | Description |
|---|---|---|
| `ageGroups` | `array<string>` | The age groups of the audience. Strongly encouraged to use the standard values: "newborn" (up to 3 months old), "infant" (3–12 months old), "toddler" (1–5 years old), "kids" (5–13 years old), "adult" (typically teens or older). At most 5 values are allowed. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Google Merchant Center property age_group (https://support.google.com/merchants/answer/6324463). Schema.org property Product.audience.suggestedMinAge (https://schema.org/suggestedMinAge) and Product.audience.suggestedMaxAge (https://schema.org/suggestedMaxAge). |
| `genders` | `array<string>` | The genders of the audience. Strongly encouraged to use the standard values: "male", "female", "unisex". At most 5 values are allowed. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Google Merchant Center property gender (https://support.google.com/merchants/answer/6324479). Schema.org property Product.audience.suggestedGender (https://schema.org/suggestedGender). |

### `GoogleCloudRetailV2BatchUpdateGenerativeQuestionConfigsRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudRetailV2UpdateGenerativeQuestionConfigRequest>` | Required. The updates question configs. |

### `GoogleCloudRetailV2BatchUpdateGenerativeQuestionConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `generativeQuestionConfigs` | `array<GoogleCloudRetailV2GenerativeQuestionConfig>` | Optional. The updates question configs. |

### `GoogleCloudRetailV2BigQueryOutputResult` fields

| Field | Type | Description |
|---|---|---|
| `datasetId` | string | The ID of a BigQuery Dataset. |
| `tableId` | string | The ID of a BigQuery Table. |

### `GoogleCloudRetailV2BigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | The schema to use when parsing the data from the source. Supported values for product imports: \* `product` (default): One JSON Product per line. Each product must have a valid Product.id. \* `product_merchant_center`: See Importing catalog data from Merchant Center (https://cloud.google.com/retail/recommendations-ai/docs/upload-catalog#mc). Supported values for user events imports: \* `user_event` (default): One JSON UserEvent per line. \* `user_event_ga360`: The schema is available here: https://support.google.com/analytics/answer/3437719. \* `user_event_ga4`: The schema is available here: https://support.google.com/analytics/answer/7029846. Supported values for autocomplete imports: \* `suggestions` (default): One JSON completion suggestion per line. \* `denylist`: One JSON deny suggestion per line. \* `allowlist`: One JSON allow suggestion per line. |
| `datasetId` | string | Required. The BigQuery data set to copy the data from with a length limit of 1,024 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the BigQuery export to a specific Cloud Storage directory. |
| `partitionDate` | GoogleTypeDate | BigQuery time partitioned table's \_PARTITIONDATE in YYYY-MM-DD format. |
| `projectId` | string | The project ID (can be project # or ID) that the BigQuery source is in with a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The BigQuery table to copy the data from with a length limit of 1,024 characters. |

### `GoogleCloudRetailV2Catalog` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Required. Immutable. The catalog display name. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `name` | string | Required. Immutable. The fully qualified resource name of the catalog. |
| `productLevelConfig` | GoogleCloudRetailV2ProductLevelConfig | Required. The product level configuration. |

### `GoogleCloudRetailV2CatalogAttribute` fields

| Field | Type | Description |
|---|---|---|
| `dynamicFacetableOption` | string enum | If DYNAMIC_FACETABLE_ENABLED, attribute values are available for dynamic facet. Could only be DYNAMIC_FACETABLE_DISABLED if CatalogAttribute.indexable_option is INDEXABLE_DISABLED. Otherwise, an INVALID_ARGUMENT error is returned. Must be specified, otherwise throws INVALID_FORMAT error. Values: `DYNAMIC_FACETABLE_OPTION_UNSPECIFIED`, `DYNAMIC_FACETABLE_ENABLED`, `DYNAMIC_FACETABLE_DISABLED`. |
| `exactSearchableOption` | string enum | If EXACT_SEARCHABLE_ENABLED, attribute values will be exact searchable. This property only applies to textual custom attributes and requires indexable set to enabled to enable exact-searchable. If unset, the server behavior defaults to EXACT_SEARCHABLE_DISABLED. Values: `EXACT_SEARCHABLE_OPTION_UNSPECIFIED`, `EXACT_SEARCHABLE_ENABLED`, `EXACT_SEARCHABLE_DISABLED`. |
| `facetConfig` | GoogleCloudRetailV2CatalogAttributeFacetConfig | Contains facet options. |
| `inUse` | boolean | Output only. Indicates whether this attribute has been used by any products. `True` if at least one Product is using this attribute in Product.attributes. Otherwise, this field is `False`. CatalogAttribute can be pre-loaded by using CatalogService.AddCatalogAttribute or CatalogService.UpdateAttributesConfig APIs. This field is `False` for pre-loaded CatalogAttributes. Only pre-loaded catalog attributes that are neither in use by products nor predefined can be deleted. Catalog attributes that are either in use by products or are predefined attributes cannot be deleted; however, their configuration properties will reset to default values upon removal request. After catalog changes, it takes about 10 minutes for this field to update. |
| `indexableOption` | string enum | When AttributesConfig.attribute_config_level is CATALOG_LEVEL_ATTRIBUTE_CONFIG, if INDEXABLE_ENABLED attribute values are indexed so that it can be filtered, faceted, or boosted in SearchService.Search. Must be specified when AttributesConfig.attribute_config_level is CATALOG_LEVEL_ATTRIBUTE_CONFIG, otherwise throws INVALID_FORMAT error. Values: `INDEXABLE_OPTION_UNSPECIFIED`, `INDEXABLE_ENABLED`, `INDEXABLE_DISABLED`. |
| `key` | string | Required. Attribute name. For example: `color`, `brands`, `attributes.custom_attribute`, such as `attributes.xyz`. To be indexable, the attribute name can contain only alpha-numeric characters and underscores. For example, an attribute named `attributes.abc_xyz` can be indexed, but an attribute named `attributes.abc-xyz` cannot be indexed. If the attribute key starts with `attributes.`, then the attribute is a custom attribute. Attributes such as `brands`, `patterns`, and `title` are built-in and called system attributes. |
| `retrievableOption` | string enum | If RETRIEVABLE_ENABLED, attribute values are retrievable in the search results. If unset, the server behavior defaults to RETRIEVABLE_DISABLED. Values: `RETRIEVABLE_OPTION_UNSPECIFIED`, `RETRIEVABLE_ENABLED`, `RETRIEVABLE_DISABLED`. |
| `searchableOption` | string enum | When AttributesConfig.attribute_config_level is CATALOG_LEVEL_ATTRIBUTE_CONFIG, if SEARCHABLE_ENABLED, attribute values are searchable by text queries in SearchService.Search. If SEARCHABLE_ENABLED but attribute type is numerical, attribute values will not be searchable by text queries in SearchService.Search, as there are no text values associated to numerical attributes. Must be specified, when AttributesConfig.attribute_config_level is CATALOG_LEVEL_ATTRIBUTE_CONFIG, otherwise throws INVALID_FORMAT error. Values: `SEARCHABLE_OPTION_UNSPECIFIED`, `SEARCHABLE_ENABLED`, `SEARCHABLE_DISABLED`. |
| `type` | string enum | Output only. The type of this attribute. This is derived from the attribute in Product.attributes. Values: `UNKNOWN`, `TEXTUAL`, `NUMERICAL`. |

### `GoogleCloudRetailV2CatalogAttributeFacetConfig` fields

| Field | Type | Description |
|---|---|---|
| `facetIntervals` | `array<GoogleCloudRetailV2Interval>` | If you don't set the facet SearchRequest.FacetSpec.FacetKey.intervals in the request to a numerical attribute, then we use the computed intervals with rounded bounds obtained from all its product numerical attribute values. The computed intervals might not be ideal for some attributes. Therefore, we give you the option to overwrite them with the facet_intervals field. The maximum of facet intervals per CatalogAttribute is 40. Each interval must have a lower bound or an upper bound. If both bounds are provided, then the lower bound must be smaller or equal than the upper bound. |
| `ignoredFacetValues` | `array<GoogleCloudRetailV2CatalogAttributeFacetConfigIgnoredFacetValues>` | Each instance represents a list of attribute values to ignore as facet values for a specific time range. The maximum number of instances per CatalogAttribute is 25. |
| `mergedFacet` | GoogleCloudRetailV2CatalogAttributeFacetConfigMergedFacet | Use this field only if you want to merge a facet key into another facet key. |
| `mergedFacetValues` | `array<GoogleCloudRetailV2CatalogAttributeFacetConfigMergedFacetValue>` | Each instance replaces a list of facet values by a merged facet value. If a facet value is not in any list, then it will stay the same. To avoid conflicts, only paths of length 1 are accepted. In other words, if "dark_blue" merged into "BLUE", then the latter can't merge into "blues" because this would create a path of length 2. The maximum number of instances of MergedFacetValue per CatalogAttribute is 100. This feature is available only for textual custom attributes. |
| `rerankConfig` | GoogleCloudRetailV2CatalogAttributeFacetConfigRerankConfig | Set this field only if you want to rerank based on facet values engaged by the user for the current key. This option is only possible for custom facetable textual keys. |

### `GoogleCloudRetailV2CatalogAttributeFacetConfigIgnoredFacetValues` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | If start time is empty and end time is not empty, then ignore these facet values before end time. |
| `startTime` | string (google-datetime) | Time range for the current list of facet values to ignore. If multiple time ranges are specified for an facet value for the current attribute, consider all of them. If both are empty, ignore always. If start time and end time are set, then start time must be before end time. If start time is not empty and end time is empty, then will ignore these facet values after the start time. |
| `values` | `array<string>` | List of facet values to ignore for the following time range. The facet values are the same as the attribute values. There is a limit of 10 values per instance of IgnoredFacetValues. Each value can have at most 128 characters. |

### `GoogleCloudRetailV2CatalogAttributeFacetConfigMergedFacet` fields

| Field | Type | Description |
|---|---|---|
| `mergedFacetKey` | string | The merged facet key should be a valid facet key that is different than the facet key of the current catalog attribute. We refer this is merged facet key as the child of the current catalog attribute. This merged facet key can't be a parent of another facet key (i.e. no directed path of length 2). This merged facet key needs to be either a textual custom attribute or a numerical custom attribute. |

### `GoogleCloudRetailV2CatalogAttributeFacetConfigMergedFacetValue` fields

| Field | Type | Description |
|---|---|---|
| `mergedValue` | string | All the previous values are replaced by this merged facet value. This merged_value must be non-empty and can have up to 128 characters. |
| `values` | `array<string>` | All the facet values that are replaces by the same merged_value that follows. The maximum number of values per MergedFacetValue is 25. Each value can have up to 128 characters. |

### `GoogleCloudRetailV2CatalogAttributeFacetConfigRerankConfig` fields

| Field | Type | Description |
|---|---|---|
| `facetValues` | `array<string>` | If empty, rerank on all facet values for the current key. Otherwise, will rerank on the facet values from this list only. |
| `rerankFacet` | boolean | If set to true, then we also rerank the dynamic facets based on the facet values engaged by the user for the current attribute key during serving. |

### `GoogleCloudRetailV2CollectUserEventRequest` fields

| Field | Type | Description |
|---|---|---|
| `ets` | string (int64) | The event timestamp in milliseconds. This prevents browser caching of otherwise identical get requests. The name is abbreviated to reduce the payload bytes. |
| `prebuiltRule` | string | The prebuilt rule name that can convert a specific type of raw_json. For example: "ga4_bq" rule for the GA4 user event schema. |
| `rawJson` | string | An arbitrary serialized JSON string that contains necessary information that can comprise a user event. When this field is specified, the user_event field will be ignored. Note: line-delimited JSON is not supported, a single JSON only. |
| `uri` | string | The URL including cgi-parameters but excluding the hash fragment with a length limit of 5,000 characters. This is often more useful than the referer URL, because many browsers only send the domain for 3rd party requests. |
| `userEvent` | string | Required. URL encoded UserEvent proto with a length limit of 2,000,000 characters. |

### `GoogleCloudRetailV2ColorInfo` fields

| Field | Type | Description |
|---|---|---|
| `colorFamilies` | `array<string>` | The standard color families. Strongly recommended to use the following standard color groups: "Red", "Pink", "Orange", "Yellow", "Purple", "Green", "Cyan", "Blue", "Brown", "White", "Gray", "Black" and "Mixed". Normally it is expected to have only 1 color family. May consider using single "Mixed" instead of multiple values. A maximum of 5 values are allowed. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Google Merchant Center property color (https://support.google.com/merchants/answer/6324487). Schema.org property Product.color (https://schema.org/color). The colorFamilies field as a system attribute is not a required field but strongly recommended to be specified. Google Search models treat this field as more important than a custom product attribute when specified. |
| `colors` | `array<string>` | The color display names, which may be different from standard color family names, such as the color aliases used in the website frontend. Normally it is expected to have only 1 color. May consider using single "Mixed" instead of multiple values. A maximum of 75 colors are allowed. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Google Merchant Center property color (https://support.google.com/merchants/answer/6324487). Schema.org property Product.color (https://schema.org/color). |

### `GoogleCloudRetailV2CompleteQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `attributeResults` | `map<string, GoogleCloudRetailV2CompleteQueryResponseAttributeResult>` | A map of matched attribute suggestions. This field is only available for `cloud-retail` dataset. Current supported keys: \* `brands` \* `categories` |
| `attributionToken` | string | A unique complete token. This should be included in the UserEvent.completion_detail for search events resulting from this completion, which enables accurate attribution of complete model performance. |
| `completionResults` | `array<GoogleCloudRetailV2CompleteQueryResponseCompletionResult>` | Results of the matching suggestions. The result list is ordered and the first result is top suggestion. |
| `recentSearchResults` | `array<GoogleCloudRetailV2CompleteQueryResponseRecentSearchResult>` | Deprecated. Matched recent searches of this user. The maximum number of recent searches is 10. This field is a restricted feature. If you want to enable it, contact Retail Search support. This feature is only available when CompleteQueryRequest.visitor_id field is set and UserEvent is imported. The recent searches satisfy the follow rules: \* They are ordered from latest to oldest. \* They are matched with CompleteQueryRequest.query case insensitively. \* They are transformed to lower case. \* They are UTF-8 safe. Recent searches are deduplicated. More recent searches will be reserved when duplication happens. |

### `GoogleCloudRetailV2CompleteQueryResponseAttributeResult` fields

| Field | Type | Description |
|---|---|---|
| `suggestions` | `array<string>` | The list of suggestions for the attribute. |

### `GoogleCloudRetailV2CompleteQueryResponseCompletionResult` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudRetailV2CustomAttribute>` | Custom attributes for the suggestion term. \* For `user-data`, the attributes are additional custom attributes ingested through BigQuery. \* For `cloud-retail`, the attributes are product attributes generated by Cloud Retail. It requires UserEvent.product_details is imported properly. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudRetailV2CompleteQueryResponseRecentSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `recentSearch` | string | The recent search query. |

### `GoogleCloudRetailV2CompletionConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowlistInputConfig` | GoogleCloudRetailV2CompletionDataInputConfig | Output only. The source data for the latest import of the autocomplete allowlist phrases. |
| `autoLearning` | boolean | If set to true, the auto learning function is enabled. Auto learning uses user data to generate suggestions using ML techniques. Default value is false. Only after enabling auto learning can users use `cloud-retail` data in CompleteQueryRequest. |
| `denylistInputConfig` | GoogleCloudRetailV2CompletionDataInputConfig | Output only. The source data for the latest import of the autocomplete denylist phrases. |
| `lastAllowlistImportOperation` | string | Output only. Name of the LRO corresponding to the latest allowlist import. Can use GetOperation API to retrieve the latest state of the Long Running Operation. |
| `lastDenylistImportOperation` | string | Output only. Name of the LRO corresponding to the latest denylist import. Can use GetOperation API to retrieve the latest state of the Long Running Operation. |
| `lastSuggestionsImportOperation` | string | Output only. Name of the LRO corresponding to the latest suggestion terms list import. Can use GetOperation API method to retrieve the latest state of the Long Running Operation. |
| `matchingOrder` | string | Specifies the matching order for autocomplete suggestions, e.g., a query consisting of 'sh' with 'out-of-order' specified would suggest "women's shoes", whereas a query of 'red s' with 'exact-prefix' specified would suggest "red shoes". Currently supported values: \* 'out-of-order' \* 'exact-prefix' Default value: 'exact-prefix'. |
| `maxSuggestions` | integer (int32) | The maximum number of autocomplete suggestions returned per term. Default value is 20. If left unset or set to 0, then will fallback to default value. Value range is 1 to 20. |
| `minPrefixLength` | integer (int32) | The minimum number of characters needed to be typed in order to get suggestions. Default value is 2. If left unset or set to 0, then will fallback to default value. Value range is 1 to 20. |
| `name` | string | Required. Immutable. Fully qualified name `projects/*/locations/*/catalogs/*/completionConfig` |
| `suggestionsInputConfig` | GoogleCloudRetailV2CompletionDataInputConfig | Output only. The source data for the latest import of the autocomplete suggestion phrases. |

### `GoogleCloudRetailV2CompletionDataInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySource` | GoogleCloudRetailV2BigQuerySource | Required. BigQuery input source. Add the IAM permission "BigQuery Data Viewer" for cloud-retail-customer-data-access@system.gserviceaccount.com before using this feature otherwise an error is thrown. |

### `GoogleCloudRetailV2CompletionDetail` fields

| Field | Type | Description |
|---|---|---|
| `completionAttributionToken` | string | Completion attribution token in CompleteQueryResponse.attribution_token. |
| `selectedPosition` | integer (int32) | End user selected CompleteQueryResponse.CompletionResult.suggestion position, starting from 0. |
| `selectedSuggestion` | string | End user selected CompleteQueryResponse.CompletionResult.suggestion. |

### `GoogleCloudRetailV2Condition` fields

| Field | Type | Description |
|---|---|---|
| `activeTimeRange` | `array<GoogleCloudRetailV2ConditionTimeRange>` | Range of time(s) specifying when Condition is active. Condition true if any time range matches. |
| `pageCategories` | `array<string>` | Used to support browse uses cases. A list (up to 10 entries) of categories or departments. The format should be the same as UserEvent.page_categories; |
| `queryTerms` | `array<GoogleCloudRetailV2ConditionQueryTerm>` | A list (up to 10 entries) of terms to match the query on. If not specified, match all queries. If many query terms are specified, the condition is matched if any of the terms is a match (i.e. using the OR operator). |

### `GoogleCloudRetailV2ConditionQueryTerm` fields

| Field | Type | Description |
|---|---|---|
| `fullMatch` | boolean | Whether this is supposed to be a full or partial match. |
| `value` | string | The value of the term to match on. Value cannot be empty. Value can have at most 3 terms if specified as a partial match. Each space separated string is considered as one term. For example, "a b c" is 3 terms and allowed, but " a b c d" is 4 terms and not allowed for a partial match. |

### `GoogleCloudRetailV2ConditionTimeRange` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | End of time range. Range is inclusive. |
| `startTime` | string (google-datetime) | Start of time range. Range is inclusive. |

### `GoogleCloudRetailV2Control` fields

| Field | Type | Description |
|---|---|---|
| `associatedServingConfigIds` | `array<string>` | Output only. List of serving config ids that are associated with this control in the same Catalog. Note the association is managed via the ServingConfig, this is an output only denormalized view. |
| `displayName` | string | Required. The human readable control display name. Used in Retail UI. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is thrown. |
| `name` | string | Immutable. Fully qualified name `projects/*/locations/global/catalogs/*/controls/*` |
| `rule` | GoogleCloudRetailV2Rule | A rule control - a condition-action pair. Enacts a set action when the condition is triggered. For example: Boost "gShoe" when query full matches "Running Shoes". |
| `searchSolutionUseCase` | `array<string enum>` | Specifies the use case for the control. Affects what condition fields can be set. Only settable by search controls. Will default to SEARCH_SOLUTION_USE_CASE_SEARCH if not specified. Currently only allow one search_solution_use_case per control. Values: `SEARCH_SOLUTION_USE_CASE_UNSPECIFIED`, `SEARCH_SOLUTION_USE_CASE_SEARCH`, `SEARCH_SOLUTION_USE_CASE_BROWSE`. `SEARCH_SOLUTION_USE_CASE_UNSPECIFIED` defaults to `SEARCH_SOLUTION_USE_CASE_SEARCH`. |
| `solutionTypes` | `array<string enum>` | Required. Immutable. The solution types that the control is used for. Currently we support setting only one type of solution at creation time. Only `SOLUTION_TYPE_SEARCH` value is supported at the moment. If no solution type is provided at creation time, will default to SOLUTION_TYPE_SEARCH. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`. |

### `GoogleCloudRetailV2ConversationalSearchCustomizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `catalog` | string | Required. Resource name of the catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |
| `intentClassificationConfig` | GoogleCloudRetailV2IntentClassificationConfig | Optional. The configs for intent classification. |
| `retailerDisplayName` | string | Optional. The retailer's display name that could be used in our LLM answers. Example - "Google" |

### `GoogleCloudRetailV2ConversationalSearchRequest` fields

| Field | Type | Description |
|---|---|---|
| `branch` | string | Required. The branch resource name, such as `projects/*/locations/global/catalogs/default_catalog/branches/0`. Use "default_branch" as the branch ID or leave this field empty, to search products under the default branch. |
| `conversationId` | string | Optional. This field specifies the conversation id, which maintains the state of the conversation between client side and server side. Use the value from the previous ConversationalSearchResponse.conversation_id. For the initial request, this should be empty. |
| `conversationalFilteringSpec` | GoogleCloudRetailV2ConversationalSearchRequestConversationalFilteringSpec | Optional. This field specifies all conversational filtering related parameters. |
| `pageCategories` | `array<string>` | Optional. The categories associated with a category page. Must be set for category navigation queries to achieve good search quality. The format should be the same as UserEvent.page_categories; To represent the full path of category, use the '>' sign, with one space on each side, to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). Category pages include special pages such as sales or promotions. For instance, a special sale page may have the category hierarchy: "pageCategories" : \["Sales > 2017 Black Friday Deals"\]. |
| `query` | string | Optional. Raw search query to be searched for. If this field is empty, the request is considered a category browsing request. |
| `safetySettings` | `array<GoogleCloudRetailV2SafetySetting>` | Optional. The safety settings to be applied to the generated content. |
| `searchParams` | GoogleCloudRetailV2ConversationalSearchRequestSearchParams | Optional. Search parameters. |
| `userInfo` | GoogleCloudRetailV2UserInfo | Optional. User information. |
| `userLabels` | `map<string, string>` | Optional. The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `visitorId` | string | Required. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This should be the same identifier as UserEvent.visitor_id. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2ConversationalSearchRequestConversationalFilteringSpec` fields

| Field | Type | Description |
|---|---|---|
| `conversationalFilteringMode` | string enum | Optional. Mode to control Conversational Filtering. Defaults to Mode.DISABLED if it's unset. Values: `MODE_UNSPECIFIED`, `DISABLED`, `ENABLED`, `CONVERSATIONAL_FILTER_ONLY`. |
| `enableConversationalFiltering` | boolean | Optional. This field is deprecated. Please use ConversationalFilteringSpec.conversational_filtering_mode instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `conversationalFilteringMode` (`conversational_filtering_mode` in the description). |
| `userAnswer` | GoogleCloudRetailV2ConversationalSearchRequestUserAnswer | Optional. This field specifies the current user answer during the conversational filtering search. It can be either user selected from suggested answers or user input plain text. |

### `GoogleCloudRetailV2ConversationalSearchRequestSearchParams` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudRetailV2SearchRequestBoostSpec | Optional. The boost spec to specify the boosting of search results. The syntax of the boost spec is the same as SearchRequest.boost_spec. |
| `canonicalFilter` | string | Optional. The canonical filter string to restrict search results. The syntax of the canonical filter string is the same as SearchRequest.canonical_filter. |
| `filter` | string | Optional. The filter string to restrict search results. The syntax of the filter string is the same as SearchRequest.filter. |
| `sortBy` | string | Optional. The sort string to specify the sorting of search results. The syntax of the sort string is the same as SearchRequest.order_by. |

### `GoogleCloudRetailV2ConversationalSearchRequestUserAnswer` fields

| Field | Type | Description |
|---|---|---|
| `selectedAnswer` | GoogleCloudRetailV2ConversationalSearchRequestUserAnswerSelectedAnswer | Optional. This field specifies the selected answer during the conversational search. This should be a subset of ConversationalSearchResponse.FollowupQuestion.SuggestedAnswer. |
| `textAnswer` | string | This field specifies the incremental input text from the user during the conversational search. |

### `GoogleCloudRetailV2ConversationalSearchRequestUserAnswerSelectedAnswer` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2ProductAttributeValue | Optional. This field specifies the selected answer which is a attribute key-value. |

### `GoogleCloudRetailV2ConversationalSearchResponse` fields

| Field | Type | Description |
|---|---|---|
| `conversationId` | string | Conversation UUID. This field will be stored in client side storage to maintain the conversation session with server and will be used for next search request's ConversationalSearchRequest.conversation_id to restore conversation state in server. |
| `conversationalFilteringResult` | GoogleCloudRetailV2ConversationalSearchResponseConversationalFilteringResult | This field specifies all related information that is needed on client side for UI rendering of conversational filtering search. |
| `conversationalTextResponse` | string | The conversational answer-based text response generated by the Server. |
| `followupQuestion` | GoogleCloudRetailV2ConversationalSearchResponseFollowupQuestion | The conversational followup question generated for Intent refinement. |
| `refinedSearch` | `array<GoogleCloudRetailV2ConversationalSearchResponseRefinedSearch>` | The proposed refined search queries. They can be used to fetch the relevant search results. When using CONVERSATIONAL_FILTER_ONLY mode, the refined_query from search response will be populated here. |
| `state` | string enum | Output only. The state of the response generation. Values: `STATE_UNSPECIFIED`, `STREAMING`, `SUCCEEDED`. |
| `userQueryTypes` | `array<string>` | The types Retail classifies the search query as. Supported values are: - "ORDER_SUPPORT" - "SIMPLE_PRODUCT_SEARCH" - "INTENT_REFINEMENT" - "PRODUCT_DETAILS" - "PRODUCT_COMPARISON" - "DEALS_AND_COUPONS" - "STORE_RELEVANT" - "BLOCKLISTED" - "BEST_PRODUCT" - "RETAIL_SUPPORT" - "DISABLED" |

### `GoogleCloudRetailV2ConversationalSearchResponseConversationalFilteringResult` fields

| Field | Type | Description |
|---|---|---|
| `additionalFilter` | GoogleCloudRetailV2ConversationalSearchResponseConversationalFilteringResultAdditionalFilter | This is the incremental additional filters implied from the current user answer. User should add the suggested addition filters to the previous ConversationalSearchRequest.SearchParams.filter and SearchRequest.filter, and use the merged filter in the follow up requests. |
| `followupQuestion` | GoogleCloudRetailV2ConversationalSearchResponseFollowupQuestion | The conversational filtering question. |

### `GoogleCloudRetailV2ConversationalSearchResponseConversationalFilteringResultAdditionalFilter` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2ProductAttributeValue | Product attribute value, including an attribute key and an attribute value. Other types can be added here in the future. |

### `GoogleCloudRetailV2ConversationalSearchResponseFollowupQuestion` fields

| Field | Type | Description |
|---|---|---|
| `followupQuestion` | string | The conversational followup question generated for Intent refinement. |
| `suggestedAnswers` | `array<GoogleCloudRetailV2ConversationalSearchResponseFollowupQuestionSuggestedAnswer>` | The answer options provided to client for the follow-up question. |

### `GoogleCloudRetailV2ConversationalSearchResponseFollowupQuestionSuggestedAnswer` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2ProductAttributeValue | Product attribute value, including an attribute key and an attribute value. Other types can be added here in the future. |

### `GoogleCloudRetailV2ConversationalSearchResponseRefinedSearch` fields

| Field | Type | Description |
|---|---|---|
| `query` | string | The query to be used for search. |

### `GoogleCloudRetailV2CreateModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | The resource name of the model that this create applies to. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` |

### `GoogleCloudRetailV2CustomAttribute` fields

| Field | Type | Description |
|---|---|---|
| `indexable` | boolean | This field is normally ignored unless AttributesConfig.attribute_config_level of the Catalog is set to the deprecated 'PRODUCT_LEVEL_ATTRIBUTE_CONFIG' mode. For information about product-level attribute configuration, see Configuration modes (https://cloud.google.com/retail/docs/attribute-config#config-modes). If true, custom attribute values are indexed, so that they can be filtered, faceted or boosted in SearchService.Search. This field is ignored in a UserEvent. See SearchRequest.filter, SearchRequest.facet_specs and SearchRequest.boost_spec for more details. |
| `numbers` | `array<number (double)>` | The numerical values of this custom attribute. For example, `[2.3, 15.4]` when the key is "lengths_cm". Exactly one of text or numbers should be set. Otherwise, an INVALID_ARGUMENT error is returned. |
| `searchable` | boolean | This field is normally ignored unless AttributesConfig.attribute_config_level of the Catalog is set to the deprecated 'PRODUCT_LEVEL_ATTRIBUTE_CONFIG' mode. For information about product-level attribute configuration, see Configuration modes (https://cloud.google.com/retail/docs/attribute-config#config-modes). If true, custom attribute values are searchable by text queries in SearchService.Search. This field is ignored in a UserEvent. Only set if type text is set. Otherwise, a INVALID_ARGUMENT error is returned. |
| `text` | `array<string>` | The textual values of this custom attribute. For example, `["yellow", "green"]` when the key is "color". Empty string is not allowed. Otherwise, an INVALID_ARGUMENT error is returned. Exactly one of text or numbers should be set. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2DoubleList` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (double)>` | The list of double values. |

### `GoogleCloudRetailV2ExperimentInfo` fields

| Field | Type | Description |
|---|---|---|
| `experiment` | string | The fully qualified resource name of the experiment that provides the serving config under test, should an active experiment exist. For example: `projects/*/locations/global/catalogs/default_catalog/experiments/experiment_id` |
| `servingConfigExperiment` | GoogleCloudRetailV2ExperimentInfoServingConfigExperiment | A/B test between existing Cloud Retail Search ServingConfigs. |

### `GoogleCloudRetailV2ExperimentInfoServingConfigExperiment` fields

| Field | Type | Description |
|---|---|---|
| `experimentServingConfig` | string | The fully qualified resource name of the serving config `Experiment.VariantArm.serving_config_id` responsible for generating the search response. For example: `projects/*/locations/*/catalogs/*/servingConfigs/*`. |
| `originalServingConfig` | string | The fully qualified resource name of the original SearchRequest.placement in the search request prior to reassignment by experiment API. For example: `projects/*/locations/*/catalogs/*/servingConfigs/*`. |

### `GoogleCloudRetailV2ExportAnalyticsMetricsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filtering expression to specify restrictions on returned metrics. The expression is a sequence of terms. Each term applies a restriction to the returned metrics. Use this expression to restrict results to a specific time range. Currently we expect only one types of fields: \* `timestamp`: This can be specified twice, once with a less than operator and once with a greater than operator. The `timestamp` restriction should result in one, contiguous, valid, `timestamp` range. Some examples of valid filters expressions: \* Example 1: `timestamp > "2012-04-23T18:25:43.511Z" timestamp < "2012-04-23T18:30:43.511Z"` \* Example 2: `timestamp > "2012-04-23T18:25:43.511Z"` |
| `outputConfig` | GoogleCloudRetailV2OutputConfig | Required. The output location of the data. Only `bigquery_destination` is supported, and `bigquery_destination.table_type` must be set to `view`. |

### `GoogleCloudRetailV2ExportAnalyticsMetricsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2ExportErrorsConfig | This field is never set. |
| `outputResult` | GoogleCloudRetailV2OutputResult | Output result indicating where the data were exported to. |

### `GoogleCloudRetailV2ExportErrorsConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Google Cloud Storage path for import errors. This must be an empty, existing Cloud Storage bucket. Export errors will be written to a file in this bucket, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudRetailV2ExportMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudRetailV2FulfillmentInfo` fields

| Field | Type | Description |
|---|---|---|
| `placeIds` | `array<string>` | The IDs for this type, such as the store IDs for FulfillmentInfo.type.pickup-in-store or the region IDs for FulfillmentInfo.type.same-day-delivery. A maximum of 3000 values are allowed. Each value must be a string with a length limit of 30 characters, matching the pattern `[a-zA-Z0-9_-]+`, such as "store1" or "REGION-2". Otherwise, an INVALID_ARGUMENT error is returned. |
| `type` | string | The fulfillment type, including commonly used types (such as pickup in store and same day delivery), and custom types. Customers have to map custom types to their display names before rendering UI. Supported values: \* "pickup-in-store" \* "ship-to-store" \* "same-day-delivery" \* "next-day-delivery" \* "custom-type-1" \* "custom-type-2" \* "custom-type-3" \* "custom-type-4" \* "custom-type-5" If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2GcsOutputResult` fields

| Field | Type | Description |
|---|---|---|
| `outputUri` | string | The uri of Gcs output |

### `GoogleCloudRetailV2GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | The schema to use when parsing the data from the source. Supported values for product imports: \* `product` (default): One JSON Product per line. Each product must have a valid Product.id. \* `product_merchant_center`: See Importing catalog data from Merchant Center (https://cloud.google.com/retail/recommendations-ai/docs/upload-catalog#mc). Supported values for user events imports: \* `user_event` (default): One JSON UserEvent per line. \* `user_event_ga360`: Using https://support.google.com/analytics/answer/3437719. Supported values for control imports: \* `control` (default): One JSON Control per line. Supported values for catalog attribute imports: \* `catalog_attribute` (default): One CSV CatalogAttribute per line. |
| `inputUris` | `array<string>` | Required. Google Cloud Storage URIs to input files. URI can be up to 2000 characters long. URIs can match the full object path (for example, `gs://bucket/directory/object.json`) or a pattern matching one or more files, such as `gs://bucket/directory/*.json`. A request can contain at most 100 files, and each file can be up to 2 GB. See Importing product information (https://cloud.google.com/retail/recommendations-ai/docs/upload-catalog) for the expected file format and setup instructions. |

### `GoogleCloudRetailV2GenerativeQuestionConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedInConversation` | boolean | Optional. Whether the question is asked at serving time. |
| `catalog` | string | Required. Resource name of the catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |
| `exampleValues` | `array<string>` | Output only. Values that can be used to answer the question. |
| `facet` | string | Required. The facet to which the question is associated. |
| `finalQuestion` | string | Optional. The question that will be used at serving time. Question can have a max length of 300 bytes. When not populated, generated_question should be used. |
| `frequency` | number (float) | Output only. The ratio of how often a question was asked. |
| `generatedQuestion` | string | Output only. The LLM generated question. |

### `GoogleCloudRetailV2GenerativeQuestionsFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `catalog` | string | Required. Resource name of the affected catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |
| `featureEnabled` | boolean | Optional. Determines whether questions will be used at serving time. Note: This feature cannot be enabled until initial data requirements are satisfied. |
| `minimumProducts` | integer (int32) | Optional. Minimum number of products in the response to trigger follow-up questions. Value must be 0 or positive. |

### `GoogleCloudRetailV2GetDefaultBranchResponse` fields

| Field | Type | Description |
|---|---|---|
| `branch` | string | Full resource name of the branch id currently set as default branch. |
| `note` | string | This corresponds to SetDefaultBranchRequest.note field, when this branch was set as default. |
| `setTime` | string (google-datetime) | The time when this branch is set to default. |

### `GoogleCloudRetailV2Image` fields

| Field | Type | Description |
|---|---|---|
| `height` | integer (int32) | Height of the image in number of pixels. This field must be nonnegative. Otherwise, an INVALID_ARGUMENT error is returned. |
| `uri` | string | Required. URI of the image. This field must be a valid UTF-8 encoded URI with a length limit of 5,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Google Merchant Center property image_link (https://support.google.com/merchants/answer/6324350). Schema.org property Product.image (https://schema.org/image). |
| `width` | integer (int32) | Width of the image in number of pixels. This field must be nonnegative. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2ImportCompletionDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputConfig` | GoogleCloudRetailV2CompletionDataInputConfig | Required. The desired input location of the data. |
| `notificationPubsubTopic` | string | Pub/Sub topic for receiving notification. If this field is set, when the import is finished, a notification is sent to specified Pub/Sub topic. The message data is JSON string of a Operation. Format of the Pub/Sub topic is `projects/{project}/topics/{topic}`. |

### `GoogleCloudRetailV2ImportCompletionDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudRetailV2ImportErrorsConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Google Cloud Storage prefix for import errors. This must be an empty, existing Cloud Storage directory. Import errors are written to sharded files in this directory, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudRetailV2ImportMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `notificationPubsubTopic` | string | Pub/Sub topic for receiving notification. If this field is set, when the import is finished, a notification is sent to specified Pub/Sub topic. The message data is JSON string of a Operation. Format of the Pub/Sub topic is `projects/{project}/topics/{topic}`. |
| `requestId` | string | Deprecated. This field is never set. |
| `successCount` | string (int64) | Count of entries that were processed successfully. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudRetailV2ImportProductsRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorsConfig` | GoogleCloudRetailV2ImportErrorsConfig | The desired location of errors incurred during the Import. |
| `inputConfig` | GoogleCloudRetailV2ProductInputConfig | Required. The desired input location of the data. |
| `notificationPubsubTopic` | string | Full Pub/Sub topic name for receiving notification. If this field is set, when the import is finished, a notification is sent to specified Pub/Sub topic. The message data is JSON string of a Operation. Format of the Pub/Sub topic is `projects/{project}/topics/{topic}`. It has to be within the same project as ImportProductsRequest.parent. Make sure that both `cloud-retail-customer-data-access@system.gserviceaccount.com` and `service-<project number>@gcp-sa-retail.iam.gserviceaccount.com` have the `pubsub.topics.publish` IAM permission on the topic. Only supported when ImportProductsRequest.reconciliation_mode is set to `FULL`. |
| `reconciliationMode` | string enum | The mode of reconciliation between existing products and the products to be imported. Defaults to ReconciliationMode.INCREMENTAL. Values: `RECONCILIATION_MODE_UNSPECIFIED`, `INCREMENTAL`, `FULL`. `RECONCILIATION_MODE_UNSPECIFIED` defaults to `INCREMENTAL`. |
| `requestId` | string | Deprecated. This field has no effect. |
| `updateMask` | string (google-fieldmask) | Indicates which fields in the provided imported `products` to update. If not set, all fields are updated. If provided, only the existing product fields are updated. Missing products will not be created. |

### `GoogleCloudRetailV2ImportProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2ImportErrorsConfig | Echoes the destination for the complete errors in the request if set. |

### `GoogleCloudRetailV2ImportUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorsConfig` | GoogleCloudRetailV2ImportErrorsConfig | The desired location of errors incurred during the Import. Cannot be set for inline user event imports. |
| `inputConfig` | GoogleCloudRetailV2UserEventInputConfig | Required. The desired input location of the data. |

### `GoogleCloudRetailV2ImportUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2ImportErrorsConfig | Echoes the destination for the complete errors if this field was set in the request. |
| `importSummary` | GoogleCloudRetailV2UserEventImportSummary | Aggregated statistics of user event import status. |

### `GoogleCloudRetailV2IntentClassificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `blocklistKeywords` | `array<string>` | Optional. A list of keywords that will be used to classify the query to the "BLOCKLISTED" intent type. The keywords are case insensitive. |
| `disabledIntentTypes` | `array<string>` | Optional. A list of intent types that will be disabled for this customer. The intent types must match one of the predefined intent types defined at https://cloud.google.com/retail/docs/reference/rpc/google.cloud.retail.v2alpha#querytype |
| `example` | `array<GoogleCloudRetailV2IntentClassificationConfigExample>` | Optional. A list of examples for intent classification. |
| `inlineSource` | GoogleCloudRetailV2IntentClassificationConfigInlineSource | Optional. Inline source for intent classifications. |
| `modelPreamble` | string | Optional. Customers can use the preamble to specify any requirements for blocklisting intent classification. This preamble will be added to the blocklisting intent classification model prompt. |

### `GoogleCloudRetailV2IntentClassificationConfigExample` fields

| Field | Type | Description |
|---|---|---|
| `classifiedPositive` | boolean | Required. Whether the example is classified positively. |
| `intentType` | string | Optional. The intent_type must match one of the predefined intent types defined at https://cloud.google.com/retail/docs/reference/rpc/google.cloud.retail.v2alpha#querytype |
| `query` | string | Required. Example query. |
| `reason` | string | Optional. The reason for the intent classification. This is used to explain the intent classification decision. |

### `GoogleCloudRetailV2IntentClassificationConfigInlineForceIntent` fields

| Field | Type | Description |
|---|---|---|
| `intentType` | string | Optional. The intent_type must match one of the predefined intent types defined at https://cloud.google.com/retail/docs/reference/rpc/google.cloud.retail.v2alpha#querytype |
| `operation` | string enum | Optional. The operation to perform for the query. Values: `OPERATION_UNSPECIFIED`, `EXACT_MATCH`, `CONTAINS`. |
| `query` | string | Optional. A example query. |

### `GoogleCloudRetailV2IntentClassificationConfigInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `inlineForceIntents` | `array<GoogleCloudRetailV2IntentClassificationConfigInlineForceIntent>` | Optional. A list of inline force intent classifications. |

### `GoogleCloudRetailV2Interval` fields

| Field | Type | Description |
|---|---|---|
| `exclusiveMaximum` | number (double) | Exclusive upper bound. |
| `exclusiveMinimum` | number (double) | Exclusive lower bound. |
| `maximum` | number (double) | Inclusive upper bound. |
| `minimum` | number (double) | Inclusive lower bound. |

### `GoogleCloudRetailV2ListCatalogsResponse` fields

| Field | Type | Description |
|---|---|---|
| `catalogs` | `array<GoogleCloudRetailV2Catalog>` | All the customer's Catalogs. |
| `nextPageToken` | string | A token that can be sent as ListCatalogsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudRetailV2ListControlsResponse` fields

| Field | Type | Description |
|---|---|---|
| `controls` | `array<GoogleCloudRetailV2Control>` | All the Controls for a given catalog. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudRetailV2ListGenerativeQuestionConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `generativeQuestionConfigs` | `array<GoogleCloudRetailV2GenerativeQuestionConfig>` | All the questions for a given catalog. |

### `GoogleCloudRetailV2ListModelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `models` | `array<GoogleCloudRetailV2Model>` | List of Models. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudRetailV2ListProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListProductsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `products` | `array<GoogleCloudRetailV2Product>` | The Products. |

### `GoogleCloudRetailV2ListServingConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |
| `servingConfigs` | `array<GoogleCloudRetailV2ServingConfig>` | All the ServingConfigs for a given catalog. |

### `GoogleCloudRetailV2LocalInventory` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudRetailV2CustomAttribute>` | Optional. Additional local inventory attributes, for example, store name, promotion tags, etc. This field needs to pass all below criteria, otherwise an INVALID_ARGUMENT error is returned: \* At most 30 attributes are allowed. \* The key must be a UTF-8 encoded string with a length limit of 32 characters. \* The key must match the pattern: `a-zA-Z0-9*`. For example, key0LikeThis or KEY_1_LIKE_THIS. \* The attribute values must be of the same type (text or number). \* Only 1 value is allowed for each attribute. \* For text values, the length limit is 256 UTF-8 characters. \* The attribute does not support search. The `searchable` field should be unset or set to false. \* The max summed total bytes of custom attribute keys and values per product is 5MiB. |
| `fulfillmentTypes` | `array<string>` | Optional. Supported fulfillment types. Valid fulfillment type values include commonly used types (such as pickup in store and same day delivery), and custom types. Customers have to map custom types to their display names before rendering UI. Supported values: \* "pickup-in-store" \* "ship-to-store" \* "same-day-delivery" \* "next-day-delivery" \* "custom-type-1" \* "custom-type-2" \* "custom-type-3" \* "custom-type-4" \* "custom-type-5" If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. All the elements must be distinct. Otherwise, an INVALID_ARGUMENT error is returned. |
| `placeId` | string | Optional. The place ID for the current set of inventory information. |
| `priceInfo` | GoogleCloudRetailV2PriceInfo | Optional. Product price and cost information. Google Merchant Center property price (https://support.google.com/merchants/answer/6324371). |

### `GoogleCloudRetailV2Model` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp the Recommendation Model was created at. |
| `dataState` | string enum | Output only. The state of data requirements for this model: `DATA_OK` and `DATA_ERROR`. Recommendation model cannot be trained if the data is in `DATA_ERROR` state. Recommendation model can have `DATA_ERROR` state even if serving state is `ACTIVE`: models were trained successfully before, but cannot be refreshed because model no longer has sufficient data for training. Values: `DATA_STATE_UNSPECIFIED`, `DATA_OK`, `DATA_ERROR`. |
| `displayName` | string | Required. The display name of the model. Should be human readable, used to display Recommendation Models in the Retail Cloud Console Dashboard. UTF-8 encoded string with limit of 1024 characters. |
| `filteringOption` | string enum | Optional. If `RECOMMENDATIONS_FILTERING_ENABLED`, recommendation filtering by attributes is enabled for the model. Values: `RECOMMENDATIONS_FILTERING_OPTION_UNSPECIFIED`, `RECOMMENDATIONS_FILTERING_DISABLED`, `RECOMMENDATIONS_FILTERING_ENABLED`. `RECOMMENDATIONS_FILTERING_OPTION_UNSPECIFIED` defaults to `RECOMMENDATIONS_FILTERING_DISABLED`. |
| `lastTuneTime` | string (google-datetime) | Output only. The timestamp when the latest successful tune finished. |
| `modelFeaturesConfig` | GoogleCloudRetailV2ModelModelFeaturesConfig | Optional. Additional model features config. |
| `name` | string | Required. The fully qualified resource name of the model. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` catalog_id has char limit of 50. recommendation_model_id has char limit of 40. |
| `optimizationObjective` | string | Optional. The optimization objective e.g. `cvr`. Currently supported values: `ctr`, `cvr`, `revenue-per-order`. If not specified, we choose default based on model type. Default depends on type of recommendation: `recommended-for-you` => `ctr` `others-you-may-like` => `ctr` `frequently-bought-together` => `revenue_per_order` This field together with optimization_objective describe model metadata to use to control model training and serving. See https://cloud.google.com/retail/docs/models for more details on what the model metadata control and which combination of parameters are valid. For invalid combinations of parameters (e.g. type = `frequently-bought-together` and optimization_objective = `ctr`), you receive an error 400 if you try to create/update a recommendation with this set of knobs. |
| `periodicTuningState` | string enum | Optional. The state of periodic tuning. The period we use is 3 months - to do a one-off tune earlier use the `TuneModel` method. Default value is `PERIODIC_TUNING_ENABLED`. Values: `PERIODIC_TUNING_STATE_UNSPECIFIED`, `PERIODIC_TUNING_DISABLED`, `ALL_TUNING_DISABLED`, `PERIODIC_TUNING_ENABLED`. |
| `servingConfigLists` | `array<GoogleCloudRetailV2ModelServingConfigList>` | Output only. The list of valid serving configs associated with the PageOptimizationConfig. |
| `servingState` | string enum | Output only. The serving state of the model: `ACTIVE`, `NOT_ACTIVE`. Values: `SERVING_STATE_UNSPECIFIED`, `INACTIVE`, `ACTIVE`, `TUNED`. |
| `trainingState` | string enum | Optional. The training state that the model is in (e.g. `TRAINING` or `PAUSED`). Since part of the cost of running the service is frequency of training - this can be used to determine when to train model in order to control cost. If not specified: the default value for `CreateModel` method is `TRAINING`. The default value for `UpdateModel` method is to keep the state the same as before. Values: `TRAINING_STATE_UNSPECIFIED`, `PAUSED`, `TRAINING`. |
| `tuningOperation` | string | Output only. The tune operation associated with the model. Can be used to determine if there is an ongoing tune for this recommendation. Empty field implies no tune is goig on. |
| `type` | string | Required. The type of model e.g. `home-page`. Currently supported values: `recommended-for-you`, `others-you-may-like`, `frequently-bought-together`, `page-optimization`, `similar-items`, `buy-it-again`, `on-sale-items`, and `recently-viewed`(readonly value). This field together with optimization_objective describe model metadata to use to control model training and serving. See https://cloud.google.com/retail/docs/models for more details on what the model metadata control and which combination of parameters are valid. For invalid combinations of parameters (e.g. type = `frequently-bought-together` and optimization_objective = `ctr`), you receive an error 400 if you try to create/update a recommendation with this set of knobs. |
| `updateTime` | string (google-datetime) | Output only. Timestamp the Recommendation Model was last updated. E.g. if a Recommendation Model was paused - this would be the time the pause was initiated. |

### `GoogleCloudRetailV2ModelFrequentlyBoughtTogetherFeaturesConfig` fields

| Field | Type | Description |
|---|---|---|
| `contextProductsType` | string enum | Optional. Specifies the context of the model when it is used in predict requests. Can only be set for the `frequently-bought-together` type. If it isn't specified, it defaults to MULTIPLE_CONTEXT_PRODUCTS. Values: `CONTEXT_PRODUCTS_TYPE_UNSPECIFIED`, `SINGLE_CONTEXT_PRODUCT`, `MULTIPLE_CONTEXT_PRODUCTS`. `CONTEXT_PRODUCTS_TYPE_UNSPECIFIED` defaults to `MULTIPLE_CONTEXT_PRODUCTS`. |

### `GoogleCloudRetailV2ModelModelFeaturesConfig` fields

| Field | Type | Description |
|---|---|---|
| `frequentlyBoughtTogetherConfig` | GoogleCloudRetailV2ModelFrequentlyBoughtTogetherFeaturesConfig | Additional configs for frequently-bought-together models. |

### `GoogleCloudRetailV2ModelServingConfigList` fields

| Field | Type | Description |
|---|---|---|
| `servingConfigIds` | `array<string>` | Optional. A set of valid serving configs that may be used for `PAGE_OPTIMIZATION`. |

### `GoogleCloudRetailV2OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudRetailV2OutputConfigBigQueryDestination | The BigQuery location where the output is to be written to. |
| `gcsDestination` | GoogleCloudRetailV2OutputConfigGcsDestination | The Google Cloud Storage location where the output is to be written to. |

### `GoogleCloudRetailV2OutputConfigBigQueryDestination` fields

| Field | Type | Description |
|---|---|---|
| `datasetId` | string | Required. The ID of a BigQuery Dataset. |
| `tableIdPrefix` | string | Required. The prefix of exported BigQuery tables. |
| `tableType` | string | Required. Describes the table type. The following values are supported: \* `table`: A BigQuery native table. \* `view`: A virtual table defined by a SQL query. |

### `GoogleCloudRetailV2OutputConfigGcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputUriPrefix` | string | Required. The output uri prefix for saving output data to json files. Some mapping examples are as follows: output_uri_prefix sample output(assuming the object is foo.json) ======================== ============================================= gs://bucket/ gs://bucket/foo.json gs://bucket/folder/ gs://bucket/folder/foo.json gs://bucket/folder/item\_ gs://bucket/folder/item_foo.json |

### `GoogleCloudRetailV2OutputResult` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryResult` | `array<GoogleCloudRetailV2BigQueryOutputResult>` | The BigQuery location where the result is stored. |
| `gcsResult` | `array<GoogleCloudRetailV2GcsOutputResult>` | The Google Cloud Storage location where the result is stored. |

### `GoogleCloudRetailV2PanelInfo` fields

| Field | Type | Description |
|---|---|---|
| `attributionToken` | string | Optional. The attribution token of the panel. |
| `displayName` | string | Optional. The display name of the panel. |
| `panelId` | string | Required. The panel ID. |
| `panelPosition` | integer (int32) | Optional. The ordered position of the panel, if shown to the user with other panels. If set, then total_panels must also be set. |
| `productDetails` | `array<GoogleCloudRetailV2ProductDetail>` | Optional. The product details associated with the panel. |
| `totalPanels` | integer (int32) | Optional. The total number of panels, including this one, shown to the user. Must be set if panel_position is set. |

### `GoogleCloudRetailV2PinControlMetadata` fields

| Field | Type | Description |
|---|---|---|
| `allMatchedPins` | `map<string, GoogleCloudRetailV2PinControlMetadataProductPins>` | Map of all matched pins, keyed by pin position. |
| `droppedPins` | `map<string, GoogleCloudRetailV2PinControlMetadataProductPins>` | Map of pins that were dropped due to overlap with other matching pins, keyed by pin position. |

### `GoogleCloudRetailV2PinControlMetadataProductPins` fields

| Field | Type | Description |
|---|---|---|
| `productId` | `array<string>` | List of product ids which have associated pins. |

### `GoogleCloudRetailV2PredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Filter for restricting prediction results with a length limit of 5,000 characters. Accepts values for tags and the `filterOutOfStockItems` flag. \* Tag expressions. Restricts predictions to products that match all of the specified tags. Boolean operators `OR` and `NOT` are supported if the expression is enclosed in parentheses, and must be separated from the tag values by a space. `-"tagA"` is also supported and is equivalent to `NOT "tagA"`. Tag values must be double quoted UTF-8 encoded strings with a size limit of 1,000 characters. Note: "Recently viewed" models don't support tag filtering at the moment. \* filterOutOfStockItems. Restricts predictions to products that do not have a stockState value of OUT_OF_STOCK. Examples: \* tag=("Red" OR "Blue") tag="New-Arrival" tag=(NOT "promotional") \* filterOutOfStockItems tag=(-"promotional") \* filterOutOfStockItems If your filter blocks all prediction results, the API will return \*no\* results. If instead you want empty result sets to return generic (unfiltered) popular products, set `strictFiltering` to False in `PredictRequest.params`. Note that the API will never return items with storageStatus of "EXPIRED" or "DELETED" regardless of filter choices. If `filterSyntaxV2` is set to true under the `params` field, then attribute-based expressions are expected instead of the above described tag-based syntax. Examples: \* (colors: ANY("Red", "Blue")) AND NOT (categories: ANY("Phones")) \* (availability: ANY("IN_STOCK")) AND (colors: ANY("Red") OR categories: ANY("Phones")) For more information, see Filter recommendations (https://cloud.google.com/retail/docs/filter-recs). |
| `labels` | `map<string, string>` | The labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `pageSize` | integer (int32) | Maximum number of results to return. Set this property to the number of prediction results needed. If zero, the service will choose a reasonable default. The maximum allowed value is 100. Values above 100 will be coerced to 100. |
| `pageToken` | string | This field is not used; leave it unset. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `params` | `map<string, any>` | Additional domain specific parameters for the predictions. Allowed values: \* `returnProduct`: Boolean. If set to true, the associated product object will be returned in the `results.metadata` field in the prediction response. \* `returnScore`: Boolean. If set to true, the prediction 'score' corresponding to each returned product will be set in the `results.metadata` field in the prediction response. The given 'score' indicates the probability of a product being clicked/purchased given the user's context and history. \* `strictFiltering`: Boolean. True by default. If set to false, the service will return generic (unfiltered) popular products instead of empty if your filter blocks all prediction results. \* `priceRerankLevel`: String. Default empty. If set to be non-empty, then it needs to be one of {'no-price-reranking', 'low-price-reranking', 'medium-price-reranking', 'high-price-reranking'}. This gives request-level control and adjusts prediction results based on product price. \* `diversityLevel`: String. Default empty. If set to be non-empty, then it needs to be one of {'no-diversity', 'low-diversity', 'medium-diversity', 'high-diversity', 'auto-diversity'}. This gives request-level control and adjusts prediction results based on product category. \* `filterSyntaxV2`: Boolean. False by default. If set to true, the `filter` field is interpreteted according to the new, attribute-based syntax. |
| `userEvent` | GoogleCloudRetailV2UserEvent | Required. Context about the user, what they are looking at and what action they took to trigger the predict request. Note that this user event detail won't be ingested to userEvent logs. Thus, a separate userEvent write request is required for event logging. Don't set UserEvent.visitor_id or UserInfo.user_id to the same fixed ID for different users. If you are trying to receive non-personalized recommendations (not recommended; this can negatively impact model performance), instead set UserEvent.visitor_id to a random unique ID and leave UserInfo.user_id unset. |
| `validateOnly` | boolean | Use validate only mode for this prediction query. If set to true, a dummy model will be used that returns arbitrary products. Note that the validate only mode should only be used for testing the API, or if the model is not ready. |

### `GoogleCloudRetailV2PredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `attributionToken` | string | A unique attribution token. This should be included in the UserEvent logs resulting from this recommendation, which enables accurate attribution of recommendation model performance. |
| `missingIds` | `array<string>` | IDs of products in the request that were missing from the inventory. |
| `results` | `array<GoogleCloudRetailV2PredictResponsePredictionResult>` | A list of recommended products. The order represents the ranking (from the most relevant product to the least). |
| `validateOnly` | boolean | True if the validateOnly property was set in the request. |

### `GoogleCloudRetailV2PredictResponsePredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | ID of the recommended product |
| `metadata` | `map<string, any>` | Additional product metadata / annotations. Possible values: \* `product`: JSON representation of the product. Is set if `returnProduct` is set to true in `PredictRequest.params`. \* `score`: Prediction score in double value. Is set if `returnScore` is set to true in `PredictRequest.params`. |

### `GoogleCloudRetailV2PriceInfo` fields

| Field | Type | Description |
|---|---|---|
| `cost` | number (float) | The costs associated with the sale of a particular product. Used for gross profit reporting. \* Profit = price - cost Google Merchant Center property cost_of_goods_sold (https://support.google.com/merchants/answer/9017895). |
| `currencyCode` | string | The 3-letter currency code defined in ISO 4217 (https://www.iso.org/iso-4217-currency-codes.html). If this field is an unrecognizable currency code, an INVALID_ARGUMENT error is returned. The Product.Type.VARIANT Products with the same Product.primary_product_id must share the same currency_code. Otherwise, a FAILED_PRECONDITION error is returned. |
| `originalPrice` | number (float) | Price of the product without any discount. If zero, by default set to be the price. If set, original_price should be greater than or equal to price, otherwise an INVALID_ARGUMENT error is thrown. |
| `price` | number (float) | Price of the product. Google Merchant Center property price (https://support.google.com/merchants/answer/6324371). Schema.org property Offer.price (https://schema.org/price). |
| `priceEffectiveTime` | string (google-datetime) | The timestamp when the price starts to be effective. This can be set as a future timestamp, and the price is only used for search after price_effective_time. If so, the original_price must be set and original_price is used before price_effective_time. Do not set if price is always effective because it will cause additional latency during search. |
| `priceExpireTime` | string (google-datetime) | The timestamp when the price stops to be effective. The price is used for search before price_expire_time. If this field is set, the original_price must be set and original_price is used after price_expire_time. Do not set if price is always effective because it will cause additional latency during search. |
| `priceRange` | GoogleCloudRetailV2PriceInfoPriceRange | Output only. The price range of all the child Product.Type.VARIANT Products grouped together on the Product.Type.PRIMARY Product. Only populated for Product.Type.PRIMARY Products. Note: This field is OUTPUT_ONLY for ProductService.GetProduct. Do not set this field in API requests. |

### `GoogleCloudRetailV2PriceInfoPriceRange` fields

| Field | Type | Description |
|---|---|---|
| `originalPrice` | GoogleCloudRetailV2Interval | The inclusive Product.pricing_info.original_price internal of all variant Product having the same Product.primary_product_id. |
| `price` | GoogleCloudRetailV2Interval | The inclusive Product.pricing_info.price interval of all variant Product having the same Product.primary_product_id. |

### `GoogleCloudRetailV2Product` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudRetailV2CustomAttribute>` | Highly encouraged. Extra product attributes to be included. For example, for products, this could include the store name, vendor, style, color, etc. These are very strong signals for recommendation model, thus we highly recommend providing the attributes here. Features that can take on one of a limited number of possible values. Two types of features can be set are: Textual features. some examples would be the brand/maker of a product, or country of a customer. Numerical features. Some examples would be the height/weight of a product, or age of a customer. For example: `{ "vendor": {"text": ["vendor123", "vendor456"]}, "lengths_cm": {"numbers":[2.3, 15.4]}, "heights_cm": {"numbers":[8.1, 6.4]} }`. This field needs to pass all below criteria, otherwise an INVALID_ARGUMENT error is returned: \* Max entries count: 200. \* The key must be a UTF-8 encoded string with a length limit of 128 characters. \* For indexable attribute, the key must match the pattern: `a-zA-Z0-9*`. For example, `key0LikeThis` or `KEY_1_LIKE_THIS`. \* For text attributes, at most 400 values are allowed. Empty values are not allowed. Each value must be a non-empty UTF-8 encoded string with a length limit of 256 characters. \* For number attributes, at most 400 values are allowed. |
| `audience` | GoogleCloudRetailV2Audience | The target group associated with a given audience (e.g. male, veterans, car owners, musicians, etc.) of the product. |
| `availability` | string enum | The online availability of the Product. Default to Availability.IN_STOCK. For primary products with variants set the availability of the primary as Availability.OUT_OF_STOCK and set the true availability at the variant level. This way the primary product will be considered "in stock" as long as it has at least one variant in stock. For primary products with no variants set the true availability at the primary level. Corresponding properties: Google Merchant Center property availability (https://support.google.com/merchants/answer/6324448). Schema.org property Offer.availability (https://schema.org/availability). Values: `AVAILABILITY_UNSPECIFIED`, `IN_STOCK`, `OUT_OF_STOCK`, `PREORDER`, `BACKORDER`. |
| `availableQuantity` | integer (int32) | The available quantity of the item. |
| `availableTime` | string (google-datetime) | The timestamp when this Product becomes available for SearchService.Search. Note that this is only applicable to Type.PRIMARY and Type.COLLECTION, and ignored for Type.VARIANT. |
| `brands` | `array<string>` | The brands of the product. A maximum of 30 brands are allowed unless overridden through the Google Cloud console. Each brand must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property brand (https://support.google.com/merchants/answer/6324351). Schema.org property Product.brand (https://schema.org/brand). |
| `categories` | `array<string>` | Optional. Product categories. This field is repeated for supporting one product belonging to several parallel categories. Strongly recommended using the full path for better search / recommendation quality. To represent the full path of category, use the '>' sign, with one space on each side, to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). For example, if a shoes product belongs to both \["Shoes & Accessories" -> "Shoes"\] and \["Sports & Fitness" -> "Athletic Clothing" -> "Shoes"\], it could be represented as: "categories": \[ "Shoes & Accessories > Shoes", "Sports & Fitness > Athletic Clothing > Shoes" \] Must be set for Type.PRIMARY Product otherwise an INVALID_ARGUMENT error is returned. At most 250 values are allowed per Product unless overridden through the Google Cloud console. Empty values are not allowed. Each value must be a UTF-8 encoded string with a length limit of 5,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property google_product_category. Schema.org property Product.category (https://schema.org/category). \[mc_google_product_category\]: https://support.google.com/merchants/answer/6324436 |
| `collectionMemberIds` | `array<string>` | The id of the collection members when type is Type.COLLECTION. Non-existent product ids are allowed. The type of the members must be either Type.PRIMARY or Type.VARIANT otherwise an INVALID_ARGUMENT error is thrown. Should not set it for other types. A maximum of 1000 values are allowed. Otherwise, an INVALID_ARGUMENT error is return. |
| `colorInfo` | GoogleCloudRetailV2ColorInfo | The color of the product. Corresponding properties: Google Merchant Center property color (https://support.google.com/merchants/answer/6324487). Schema.org property Product.color (https://schema.org/color). |
| `conditions` | `array<string>` | The condition of the product. Strongly encouraged to use the standard values: "new", "refurbished", "used". A maximum of 1 value is allowed per Product. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property condition (https://support.google.com/merchants/answer/6324469). Schema.org property Offer.itemCondition (https://schema.org/itemCondition). |
| `description` | string | Product description. This field must be a UTF-8 encoded string with a length limit of 5,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property description (https://support.google.com/merchants/answer/6324468). Schema.org property Product.description (https://schema.org/description). |
| `expireTime` | string (google-datetime) | The timestamp when this product becomes unavailable for SearchService.Search. If it is set, the Product is not available for SearchService.Search after expire_time. However, the product can still be retrieved by ProductService.GetProduct and ProductService.ListProducts. Note that this field is applied in the following ways: \* If the Product is already expired when it is uploaded, this product is not indexed for search. \* If the Product is not expired when it is uploaded, only the Type.PRIMARY's and Type.COLLECTION's expireTime is respected, and Type.VARIANT's expireTime is not used. In general, we suggest the users to delete the stale products explicitly, instead of using this field to determine staleness. expire_time must be later than available_time and publish_time, otherwise an INVALID_ARGUMENT error is thrown. Corresponding properties: Google Merchant Center property expiration_date (https://support.google.com/merchants/answer/6324499). |
| `fulfillmentInfo` | `array<GoogleCloudRetailV2FulfillmentInfo>` | Fulfillment information, such as the store IDs for in-store pickup or region IDs for different shipping methods. All the elements must have distinct FulfillmentInfo.type. Otherwise, an INVALID_ARGUMENT error is returned. |
| `gtin` | string | The Global Trade Item Number (GTIN) of the product. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. This field must be a Unigram. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property gtin (https://support.google.com/merchants/answer/6324461). Schema.org property Product.isbn (https://schema.org/isbn), Product.gtin8 (https://schema.org/gtin8), Product.gtin12 (https://schema.org/gtin12), Product.gtin13 (https://schema.org/gtin13), or Product.gtin14 (https://schema.org/gtin14). If the value is not a valid GTIN, an INVALID_ARGUMENT error is returned. |
| `id` | string | Immutable. Product identifier, which is the final component of name. For example, this field is "id_1", if name is `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/id_1`. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property id (https://support.google.com/merchants/answer/6324405). Schema.org property Product.sku (https://schema.org/sku). |
| `images` | `array<GoogleCloudRetailV2Image>` | Product images for the product. We highly recommend putting the main image first. A maximum of 300 images are allowed. Corresponding properties: Google Merchant Center property image_link (https://support.google.com/merchants/answer/6324350). Schema.org property Product.image (https://schema.org/image). |
| `languageCode` | string | Language of the title/description and other string attributes. Use language tags defined by BCP 47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). For product prediction, this field is ignored and the model automatically detects the text language. The Product can include text in different languages, but duplicating Products to provide text in multiple languages can result in degraded model performance. For product search this field is in use. It defaults to "en-US" if unset. |
| `localInventories` | `array<GoogleCloudRetailV2LocalInventory>` | Output only. A list of local inventories specific to different places. This field can be managed by ProductService.AddLocalInventories and ProductService.RemoveLocalInventories APIs if fine-grained, high-volume updates are necessary. |
| `materials` | `array<string>` | The material of the product. For example, "leather", "wooden". A maximum of 20 values are allowed. Each value must be a UTF-8 encoded string with a length limit of 200 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property material (https://support.google.com/merchants/answer/6324410). Schema.org property Product.material (https://schema.org/material). |
| `name` | string | Immutable. Full resource name of the product, such as `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/product_id`. |
| `patterns` | `array<string>` | The pattern or graphic print of the product. For example, "striped", "polka dot", "paisley". A maximum of 20 values are allowed per Product. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property pattern (https://support.google.com/merchants/answer/6324483). Schema.org property Product.pattern (https://schema.org/pattern). |
| `priceInfo` | GoogleCloudRetailV2PriceInfo | Product price and cost information. Corresponding properties: Google Merchant Center property price (https://support.google.com/merchants/answer/6324371). |
| `primaryProductId` | string | Variant group identifier. Must be an id, with the same parent branch with this product. Otherwise, an error is thrown. For Type.PRIMARY Products, this field can only be empty or set to the same value as id. For VARIANT Products, this field cannot be empty. A maximum of 2,000 products are allowed to share the same Type.PRIMARY Product. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property item_group_id (https://support.google.com/merchants/answer/6324507). Schema.org property Product.inProductGroupWithID (https://schema.org/inProductGroupWithID). |
| `promotions` | `array<GoogleCloudRetailV2Promotion>` | The promotions applied to the product. A maximum of 10 values are allowed per Product. Only Promotion.promotion_id will be used, other fields will be ignored if set. |
| `publishTime` | string (google-datetime) | The timestamp when the product is published by the retailer for the first time, which indicates the freshness of the products. Note that this field is different from available_time, given it purely describes product freshness regardless of when it is available on search and recommendation. |
| `rating` | GoogleCloudRetailV2Rating | The rating of this product. |
| `retrievableFields` | string (google-fieldmask) | Indicates which fields in the Products are returned in SearchResponse. Supported fields for all types: \* audience \* availability \* brands \* color_info \* conditions \* gtin \* materials \* name \* patterns \* price_info \* rating \* sizes \* title \* uri Supported fields only for Type.PRIMARY and Type.COLLECTION: \* categories \* description \* images Supported fields only for Type.VARIANT: \* Only the first image in images To mark attributes as retrievable, include paths of the form "attributes.key" where "key" is the key of a custom attribute, as specified in attributes. For Type.PRIMARY and Type.COLLECTION, the following fields are always returned in SearchResponse by default: \* name For Type.VARIANT, the following fields are always returned in by default: \* name \* color_info Note: Returning more fields in SearchResponse can increase response payload size and serving latency. This field is deprecated. Use the retrievable site-wide control instead. |
| `sizes` | `array<string>` | The size of the product. To represent different size systems or size types, consider using this format: \[\[\[size_system:\]size_type:\]size_value\]. For example, in "US:MENS:M", "US" represents size system; "MENS" represents size type; "M" represents size value. In "GIRLS:27", size system is empty; "GIRLS" represents size type; "27" represents size value. In "32 inches", both size system and size type are empty, while size value is "32 inches". A maximum of 20 values are allowed per Product by default. This limit can be increased using dynamic override configurations. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property size (https://support.google.com/merchants/answer/6324492), size_type (https://support.google.com/merchants/answer/6324497), and size_system (https://support.google.com/merchants/answer/6324502). Schema.org property Product.size (https://schema.org/size). |
| `tags` | `array<string>` | Custom tags associated with the product. At most 250 values are allowed per Product. This value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. This tag can be used for filtering recommendation results by passing the tag as part of the PredictRequest.filter. Corresponding properties: Google Merchant Center property custom_label_0–4 (https://support.google.com/merchants/answer/6324473). |
| `title` | string | Required. Product title. This field must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property title (https://support.google.com/merchants/answer/6324415). Schema.org property Product.name (https://schema.org/name). |
| `ttl` | string (google-duration) | Input only. The TTL (time to live) of the product. Note that this is only applicable to Type.PRIMARY and Type.COLLECTION, and ignored for Type.VARIANT. In general, we suggest the users to delete the stale products explicitly, instead of using this field to determine staleness. If it is set, it must be a non-negative value, and expire_time is set as current timestamp plus ttl. The derived expire_time is returned in the output and ttl is left blank when retrieving the Product. If it is set, the product is not available for SearchService.Search after current timestamp plus ttl. However, the product can still be retrieved by ProductService.GetProduct and ProductService.ListProducts. |
| `type` | string enum | Immutable. The type of the product. Default to Catalog.product_level_config.ingestion_product_type if unset. Values: `TYPE_UNSPECIFIED`, `PRIMARY`, `VARIANT`, `COLLECTION`. |
| `uri` | string | Canonical URL directly linking to the product detail page. It is strongly recommended to provide a valid uri for the product, otherwise the service performance could be significantly degraded. This field must be a UTF-8 encoded string with a length limit of 5,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property link (https://support.google.com/merchants/answer/6324416). Schema.org property Offer.url (https://schema.org/url). |
| `variants` | `array<GoogleCloudRetailV2Product>` | Output only. Product variants grouped together on primary product which share similar product attributes. It's automatically grouped by primary_product_id for all the product variants. Only populated for Type.PRIMARY Products. Note: This field is OUTPUT_ONLY for ProductService.GetProduct. Do not set this field in API requests. |

### `GoogleCloudRetailV2ProductAttributeInterval` fields

| Field | Type | Description |
|---|---|---|
| `interval` | GoogleCloudRetailV2Interval | The numeric interval (e.g. \[10, 20)) |
| `name` | string | The attribute name (e.g. "length") |

### `GoogleCloudRetailV2ProductAttributeValue` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The attribute name. |
| `value` | string | The attribute value. |

### `GoogleCloudRetailV2ProductDetail` fields

| Field | Type | Description |
|---|---|---|
| `product` | GoogleCloudRetailV2Product | Required. Product information. Required field(s): \* Product.id Optional override field(s): \* Product.price_info If any supported optional fields are provided, we will treat them as a full override when looking up product information from the catalog. Thus, it is important to ensure that the overriding fields are accurate and complete. All other product fields are ignored and instead populated via catalog lookup after event ingestion. |
| `quantity` | integer (int32) | Quantity of the product associated with the user event. For example, this field will be 2 if two products are added to the shopping cart for `purchase-complete` event. Required for `add-to-cart` and `purchase-complete` event types. |

### `GoogleCloudRetailV2ProductInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `products` | `array<GoogleCloudRetailV2Product>` | Required. A list of products to update/create. Each product must have a valid Product.id. Recommended max of 100 items. |

### `GoogleCloudRetailV2ProductInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySource` | GoogleCloudRetailV2BigQuerySource | BigQuery input source. |
| `gcsSource` | GoogleCloudRetailV2GcsSource | Google Cloud Storage location for the input content. |
| `productInlineSource` | GoogleCloudRetailV2ProductInlineSource | The Inline source for the input content for products. |

### `GoogleCloudRetailV2ProductLevelConfig` fields

| Field | Type | Description |
|---|---|---|
| `ingestionProductType` | string | The type of Products allowed to be ingested into the catalog. Acceptable values are: \* `primary` (default): You can ingest Products of all types. When ingesting a Product, its type will default to Product.Type.PRIMARY if unset. \* `variant` (incompatible with Retail Search): You can only ingest Product.Type.VARIANT Products. This means Product.primary_product_id cannot be empty. If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. If this field is `variant` and merchant_center_product_id_field is `itemGroupId`, an INVALID_ARGUMENT error is returned. See Product levels (https://cloud.google.com/retail/docs/catalog#product-levels) for more details. |
| `merchantCenterProductIdField` | string | Which field of Merchant Center Product should be imported as Product.id. Acceptable values are: \* `offerId` (default): Import `offerId` as the product ID. \* `itemGroupId`: Import `itemGroupId` as the product ID. Notice that Retail API will choose one item from the ones with the same `itemGroupId`, and use it to represent the item group. If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. If this field is `itemGroupId` and ingestion_product_type is `variant`, an INVALID_ARGUMENT error is returned. See Product levels (https://cloud.google.com/retail/docs/catalog#product-levels) for more details. |

### `GoogleCloudRetailV2Promotion` fields

| Field | Type | Description |
|---|---|---|
| `promotionId` | string | Promotion identifier, which is the final component of name. For example, this field is "free_gift", if name is `projects/*/locations/global/catalogs/default_catalog/promotions/free_gift`. The value must be a UTF-8 encoded string with a length limit of 128 characters, and match the pattern: `a-zA-Z*`. For example, id0LikeThis or ID_1_LIKE_THIS. Otherwise, an INVALID_ARGUMENT error is returned. Corresponds to Google Merchant Center property promotion_id (https://support.google.com/merchants/answer/7050148). |

### `GoogleCloudRetailV2PurchaseTransaction` fields

| Field | Type | Description |
|---|---|---|
| `cost` | number (float) | All the costs associated with the products. These can be manufacturing costs, shipping expenses not borne by the end user, or any other costs, such that: \* Profit = revenue - tax - cost |
| `currencyCode` | string | Required. Currency code. Use three-character ISO-4217 code. |
| `id` | string | The transaction ID with a length limit of 128 characters. |
| `revenue` | number (float) | Required. Total non-zero revenue or grand total associated with the transaction. This value include shipping, tax, or other adjustments to total revenue that you want to include as part of your revenue calculations. |
| `tax` | number (float) | All the taxes associated with the transaction. |

### `GoogleCloudRetailV2PurgeProductsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `successCount` | string (int64) | Count of entries that were deleted successfully. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudRetailV2PurgeProductsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. The filter string to specify the products to be deleted with a length limit of 5,000 characters. Empty string filter is not allowed. "\*" implies delete all items in a branch. The eligible fields for filtering are: \* `availability`: Double quoted Product.availability string. \* `create_time` : in ISO 8601 "zulu" format. Supported syntax: \* Comparators (">", "<", ">=", "<=", "="). Examples: \* create_time <= "2015-02-13T17:05:46Z" \* availability = "IN_STOCK" \* Conjunctions ("AND") Examples: \* create_time <= "2015-02-13T17:05:46Z" AND availability = "PREORDER" \* Disjunctions ("OR") Examples: \* create_time <= "2015-02-13T17:05:46Z" OR availability = "IN_STOCK" \* Can support nested queries. Examples: \* (create_time <= "2015-02-13T17:05:46Z" AND availability = "PREORDER") OR (create_time >= "2015-02-14T13:03:32Z" AND availability = "IN_STOCK") \* Filter Limits: \* Filter should not contain more than 6 conditions. \* Max nesting depth should not exceed 2 levels. Examples queries: \* Delete back order products created before a timestamp. create_time <= "2015-02-13T17:05:46Z" OR availability = "BACKORDER" |
| `force` | boolean | Actually perform the purge. If `force` is set to false, the method will return the expected purge count without deleting any products. |

### `GoogleCloudRetailV2PurgeProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The total count of products purged as a result of the operation. |
| `purgeSample` | `array<string>` | A sample of the product names that will be deleted. Only populated if `force` is set to false. A max of 100 names will be returned and the names are chosen at random. |

### `GoogleCloudRetailV2PurgeUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. The filter string to specify the events to be deleted with a length limit of 5,000 characters. Empty string filter is not allowed. The eligible fields for filtering are: \* `eventType`: Double quoted UserEvent.event_type string. \* `eventTime`: in ISO 8601 "zulu" format. \* `visitorId`: Double quoted string. Specifying this will delete all events associated with a visitor. \* `userId`: Double quoted string. Specifying this will delete all events associated with a user. Examples: \* Deleting all events in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z"` \* Deleting specific eventType in time range: `eventTime > "2012-04-23T18:25:43.511Z" eventType = "detail-page-view"` \* Deleting all events for a specific visitor: `visitorId = "visitor1024"` The filtering fields are assumed to have an implicit AND. |
| `force` | boolean | Actually perform the purge. If `force` is set to false, the method will return the expected purge count without deleting any user events. |

### `GoogleCloudRetailV2PurgeUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgedEventsCount` | string (int64) | The total count of events purged as a result of the operation. |

### `GoogleCloudRetailV2Rating` fields

| Field | Type | Description |
|---|---|---|
| `averageRating` | number (float) | The average rating of the Product. The rating is scaled at 1-5. Otherwise, an INVALID_ARGUMENT error is returned. |
| `ratingCount` | integer (int32) | The total number of ratings. This value is independent of the value of rating_histogram. This value must be nonnegative. Otherwise, an INVALID_ARGUMENT error is returned. |
| `ratingHistogram` | `array<integer (int32)>` | List of rating counts per rating value (index = rating - 1). The list is empty if there is no rating. If the list is non-empty, its size is always 5. Otherwise, an INVALID_ARGUMENT error is returned. For example, \[41, 14, 13, 47, 303\]. It means that the Product got 41 ratings with 1 star, 14 ratings with 2 star, and so on. |

### `GoogleCloudRetailV2RejoinUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `userEventRejoinScope` | string enum | The type of the user event rejoin to define the scope and range of the user events to be rejoined with the latest product catalog. Defaults to `USER_EVENT_REJOIN_SCOPE_UNSPECIFIED` if this field is not set, or set to an invalid integer value. Values: `USER_EVENT_REJOIN_SCOPE_UNSPECIFIED`, `JOINED_EVENTS`, `UNJOINED_EVENTS`. |

### `GoogleCloudRetailV2RejoinUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `rejoinedUserEventsCount` | string (int64) | Number of user events that were joined with latest product catalog. |

### `GoogleCloudRetailV2RemoveCatalogAttributeRequest` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. The attribute name key of the CatalogAttribute to remove. |

### `GoogleCloudRetailV2RemoveControlRequest` fields

| Field | Type | Description |
|---|---|---|
| `controlId` | string | Required. The id of the control to apply. Assumed to be in the same catalog as the serving config. |

### `GoogleCloudRetailV2RemoveFulfillmentPlacesRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowMissing` | boolean | If set to true, and the Product is not found, the fulfillment information will still be processed and retained for at most 1 day and processed once the Product is created. If set to false, a NOT_FOUND error is returned if the Product is not found. |
| `placeIds` | `array<string>` | Required. The IDs for this type, such as the store IDs for "pickup-in-store" or the region IDs for "same-day-delivery", to be removed for this type. At least 1 value is required, and a maximum of 2000 values are allowed. Each value must be a string with a length limit of 10 characters, matching the pattern `[a-zA-Z0-9_-]+`, such as "store1" or "REGION-2". Otherwise, an INVALID_ARGUMENT error is returned. |
| `removeTime` | string (google-datetime) | The time when the fulfillment updates are issued, used to prevent out-of-order updates on fulfillment information. If not provided, the internal system time will be used. |
| `type` | string | Required. The fulfillment type, including commonly used types (such as pickup in store and same day delivery), and custom types. Supported values: \* "pickup-in-store" \* "ship-to-store" \* "same-day-delivery" \* "next-day-delivery" \* "custom-type-1" \* "custom-type-2" \* "custom-type-3" \* "custom-type-4" \* "custom-type-5" If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. This field directly corresponds to Product.fulfillment_info.type. |

### `GoogleCloudRetailV2RemoveLocalInventoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowMissing` | boolean | If set to true, and the Product is not found, the local inventory removal request will still be processed and retained for at most 1 day and processed once the Product is created. If set to false, a NOT_FOUND error is returned if the Product is not found. |
| `placeIds` | `array<string>` | Required. A list of place IDs to have their inventory deleted. At most 3000 place IDs are allowed per request. |
| `removeTime` | string (google-datetime) | The time when the inventory deletions are issued. Used to prevent out-of-order updates and deletions on local inventory fields. If not provided, the internal system time will be used. |

### `GoogleCloudRetailV2ReplaceCatalogAttributeRequest` fields

| Field | Type | Description |
|---|---|---|
| `catalogAttribute` | GoogleCloudRetailV2CatalogAttribute | Required. The updated CatalogAttribute. |
| `updateMask` | string (google-fieldmask) | Optional. Indicates which fields in the provided CatalogAttribute to update. The following are NOT supported: \* CatalogAttribute.key If not set, all supported fields are updated. |

### `GoogleCloudRetailV2Rule` fields

| Field | Type | Description |
|---|---|---|
| `boostAction` | GoogleCloudRetailV2RuleBoostAction | A boost action. |
| `condition` | GoogleCloudRetailV2Condition | Required. The condition that triggers the rule. If the condition is empty, the rule will always apply. |
| `doNotAssociateAction` | GoogleCloudRetailV2RuleDoNotAssociateAction | Prevents term from being associated with other terms. |
| `filterAction` | GoogleCloudRetailV2RuleFilterAction | Filters results. |
| `forceReturnFacetAction` | GoogleCloudRetailV2RuleForceReturnFacetAction | Force returns an attribute as a facet in the request. |
| `ignoreAction` | GoogleCloudRetailV2RuleIgnoreAction | Ignores specific terms from query during search. |
| `onewaySynonymsAction` | GoogleCloudRetailV2RuleOnewaySynonymsAction | Treats specific term as a synonym with a group of terms. Group of terms will not be treated as synonyms with the specific term. |
| `pinAction` | GoogleCloudRetailV2RulePinAction | Pins one or more specified products to a specific position in the results. |
| `redirectAction` | GoogleCloudRetailV2RuleRedirectAction | Redirects a shopper to a specific page. |
| `removeFacetAction` | GoogleCloudRetailV2RuleRemoveFacetAction | Remove an attribute as a facet in the request (if present). |
| `replacementAction` | GoogleCloudRetailV2RuleReplacementAction | Replaces specific terms in the query. |
| `twowaySynonymsAction` | GoogleCloudRetailV2RuleTwowaySynonymsAction | Treats a set of terms as synonyms of one another. |

### `GoogleCloudRetailV2RuleBoostAction` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the condition boost, which must be in \[-1, 1\]. Negative boost means demotion. Default is 0.0. Setting to 1.0 gives the item a big promotion. However, it does not necessarily mean that the boosted item will be the top result at all times, nor that other items will be excluded. Results could still be shown even when none of them matches the condition. And results that are significantly more relevant to the search query can still trump your heavily favored but irrelevant items. Setting to -1.0 gives the item a big demotion. However, results that are deeply relevant might still be shown. The item will have an upstream battle to get a fairly high ranking, but it is not blocked out completely. Setting to 0.0 means no boost applied. The boosting condition is ignored. |
| `productsFilter` | string | The filter can have a max size of 5000 characters. An expression which specifies which products to apply an action to. The syntax and supported fields are the same as a filter expression. See SearchRequest.filter for detail syntax and limitations. Examples: \* To boost products with product ID "product_1" or "product_2", and color "Red" or "Blue": \*(id: ANY("product_1", "product_2")) \* \*AND \* \*(colorFamilies: ANY("Red", "Blue")) \* |

### `GoogleCloudRetailV2RuleDoNotAssociateAction` fields

| Field | Type | Description |
|---|---|---|
| `doNotAssociateTerms` | `array<string>` | Cannot contain duplicates or the query term. Can specify up to 100 terms. |
| `queryTerms` | `array<string>` | Terms from the search query. Will not consider do_not_associate_terms for search if in search query. Can specify up to 100 terms. |
| `terms` | `array<string>` | Will be \[deprecated = true\] post migration; |

### `GoogleCloudRetailV2RuleFilterAction` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filter to apply on the matching condition results. Supported features: \* filter must be set. \* Filter syntax is identical to SearchRequest.filter. For more information, see Filter. \* To filter products with product ID "product_1" or "product_2", and color "Red" or "Blue": \*(id: ANY("product_1", "product_2")) \* \*AND \* \*(colorFamilies: ANY("Red", "Blue")) \* |

### `GoogleCloudRetailV2RuleForceReturnFacetAction` fields

| Field | Type | Description |
|---|---|---|
| `facetPositionAdjustments` | `array<GoogleCloudRetailV2RuleForceReturnFacetActionFacetPositionAdjustment>` | Each instance corresponds to a force return attribute for the given condition. There can't be more 15 instances here. |

### `GoogleCloudRetailV2RuleForceReturnFacetActionFacetPositionAdjustment` fields

| Field | Type | Description |
|---|---|---|
| `attributeName` | string | The attribute name to force return as a facet. Each attribute name should be a valid attribute name, be non-empty and contain at most 80 characters long. |
| `position` | integer (int32) | This is the position in the request as explained above. It should be strictly positive be at most 100. |

### `GoogleCloudRetailV2RuleIgnoreAction` fields

| Field | Type | Description |
|---|---|---|
| `ignoreTerms` | `array<string>` | Terms to ignore in the search query. |

### `GoogleCloudRetailV2RuleOnewaySynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `onewayTerms` | `array<string>` | Will be \[deprecated = true\] post migration; |
| `queryTerms` | `array<string>` | Terms from the search query. Will treat synonyms as their synonyms. Not themselves synonyms of the synonyms. Can specify up to 100 terms. |
| `synonyms` | `array<string>` | Defines a set of synonyms. Cannot contain duplicates. Can specify up to 100 synonyms. |

### `GoogleCloudRetailV2RulePinAction` fields

| Field | Type | Description |
|---|---|---|
| `pinMap` | `map<string, string>` | Required. A map of positions to product_ids. Partial matches per action are allowed, if a certain position in the map is already filled that `[position, product_id]` pair will be ignored but the rest may still be applied. This case will only occur if multiple pin actions are matched to a single request, as the map guarantees that pin positions are unique within the same action. Duplicate product_ids are not permitted within a single pin map. The max size of this map is 120, equivalent to the max request page size (https://cloud.google.com/retail/docs/reference/rest/v2/projects.locations.catalogs.placements/search#request-body). |

### `GoogleCloudRetailV2RuleRedirectAction` fields

| Field | Type | Description |
|---|---|---|
| `redirectUri` | string | URL must have length equal or less than 2000 characters. |

### `GoogleCloudRetailV2RuleRemoveFacetAction` fields

| Field | Type | Description |
|---|---|---|
| `attributeNames` | `array<string>` | The attribute names (i.e. facet keys) to remove from the dynamic facets (if present in the request). There can't be more 3 attribute names. Each attribute name should be a valid attribute name, be non-empty and contain at most 80 characters. |

### `GoogleCloudRetailV2RuleReplacementAction` fields

| Field | Type | Description |
|---|---|---|
| `queryTerms` | `array<string>` | Terms from the search query. Will be replaced by replacement term. Can specify up to 100 terms. |
| `replacementTerm` | string | Term that will be used for replacement. |
| `term` | string | Will be \[deprecated = true\] post migration; |

### `GoogleCloudRetailV2RuleTwowaySynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `synonyms` | `array<string>` | Defines a set of synonyms. Can specify up to 100 synonyms. Must specify at least 2 synonyms. |

### `GoogleCloudRetailV2SafetySetting` fields

| Field | Type | Description |
|---|---|---|
| `category` | string enum | Harm category. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY`. |
| `method` | string enum | Optional. Specify if the threshold is used for probability or severity score. If not specified, the threshold is used for probability score. Values: `HARM_BLOCK_METHOD_UNSPECIFIED`, `SEVERITY`, `PROBABILITY`. |
| `threshold` | string enum | The harm block threshold. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |

### `GoogleCloudRetailV2SearchRequest` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudRetailV2SearchRequestBoostSpec | Boost specification to boost certain products. For more information, see Boost results (https://cloud.google.com/retail/docs/boosting). Notice that if both ServingConfig.boost_control_ids and SearchRequest.boost_spec are set, the boost conditions from both places are evaluated. If a search request matches multiple boost conditions, the final boost score is equal to the sum of the boost scores from all matched boost conditions. |
| `branch` | string | The branch resource name, such as `projects/*/locations/global/catalogs/default_catalog/branches/0`. Use "default_branch" as the branch ID or leave this field empty, to search products under the default branch. |
| `canonicalFilter` | string | The default filter that is applied when a user performs a search without checking any filters on the search page. The filter applied to every search request when quality improvement such as query expansion is needed. In the case a query does not have a sufficient amount of results this filter will be used to determine whether or not to enable the query expansion flow. The original filter will still be used for the query expanded search. This field is strongly recommended to achieve high search quality. For more information about filter syntax, see SearchRequest.filter. |
| `conversationalSearchSpec` | GoogleCloudRetailV2SearchRequestConversationalSearchSpec | Optional. This field specifies all conversational related parameters addition to traditional retail search. |
| `dynamicFacetSpec` | GoogleCloudRetailV2SearchRequestDynamicFacetSpec | Deprecated. Refer to https://cloud.google.com/retail/docs/configs#dynamic to enable dynamic facets. Do not set this field. The specification for dynamically generated facets. Notice that only textual facets can be dynamically generated. |
| `entity` | string | The entity for customers that may run multiple different entities, domains, sites or regions, for example, `Google US`, `Google Ads`, `Waymo`, `google.com`, `youtube.com`, etc. If this is set, it should be exactly matched with UserEvent.entity to get search results boosted by entity. |
| `facetSpecs` | `array<GoogleCloudRetailV2SearchRequestFacetSpec>` | Facet specifications for faceted search. If empty, no facets are returned. A maximum of 200 values are allowed. Otherwise, an INVALID_ARGUMENT error is returned. |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the products being filtered. Filter expression is case-sensitive. For more information, see Filter (https://cloud.google.com/retail/docs/filter-and-order#filter). If this field is unrecognizable, an INVALID_ARGUMENT is returned. |
| `labels` | `map<string, string>` | The labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. For more information, see Requirements for labels (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) in the Resource Manager documentation. |
| `languageCode` | string | Optional. The BCP-47 language code, such as "en-US" or "sr-Latn" list (https://www.unicode.org/cldr/charts/46/summary/root.html). For more information, see Standardized codes (https://google.aip.dev/143). This field helps to better interpret the query. If a value isn't specified, the query language code is automatically detected, which may not be accurate. |
| `offset` | integer (int32) | A 0-indexed integer that specifies the current offset (that is, starting result location, amongst the Products deemed by the API as relevant) in search results. This field is only considered if page_token is unset. If this field is negative, an INVALID_ARGUMENT is returned. |
| `orderBy` | string | The order in which products are returned. Products can be ordered by a field in an Product object. Leave it unset if ordered by relevance. OrderBy expression is case-sensitive. For more information, see Order (https://cloud.google.com/retail/docs/filter-and-order#order). If this field is unrecognizable, an INVALID_ARGUMENT is returned. |
| `pageCategories` | `array<string>` | Optional. The categories associated with a category page. Must be set for category navigation queries to achieve good search quality. The format should be the same as UserEvent.page_categories; To represent the full path of category, use '>' sign, with one space on each side, to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). Category pages include special pages such as sales or promotions. For instance, a special sale page may have the category hierarchy: "pageCategories" : \["Sales > 2017 Black Friday Deals"\]. |
| `pageSize` | integer (int32) | Maximum number of Products to return. If unspecified, defaults to a reasonable value. The maximum allowed value is 120. Values above 120 will be coerced to 120. If this field is negative, an INVALID_ARGUMENT is returned. |
| `pageToken` | string | A page token SearchResponse.next_page_token, received from a previous SearchService.Search call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to SearchService.Search must match the call that provided the page token. Otherwise, an INVALID_ARGUMENT error is returned. |
| `personalizationSpec` | GoogleCloudRetailV2SearchRequestPersonalizationSpec | The specification for personalization. Notice that if both ServingConfig.personalization_spec and SearchRequest.personalization_spec are set. SearchRequest.personalization_spec will override ServingConfig.personalization_spec. |
| `placeId` | string | Optional. An id corresponding to a place, such as a store id or region id. When specified, we use the price from the local inventory with the matching product's LocalInventory.place_id for revenue optimization. Note, the currency of the local inventory's price must match the currency of the product's price. |
| `query` | string | Raw search query. If this field is empty, the request is considered a category browsing request and returned results are based on filter and page_categories. |
| `queryExpansionSpec` | GoogleCloudRetailV2SearchRequestQueryExpansionSpec | The query expansion specification that specifies the conditions under which query expansion occurs. For more information, see Query expansion (https://cloud.google.com/retail/docs/result-size#query_expansion). |
| `regionCode` | string | Optional. The Unicode country/region code (CLDR) of a location, such as "US" and "419" list (https://www.unicode.org/cldr/charts/46/supplemental/territory_information.html). For more information, see Standardized codes (https://google.aip.dev/143). If set, then results will be boosted based on the region_code provided. |
| `searchMode` | string enum | The search mode of the search request. If not specified, a single search request triggers both product search and faceted search. Values: `SEARCH_MODE_UNSPECIFIED`, `PRODUCT_SEARCH_ONLY`, `FACETED_SEARCH_ONLY`. |
| `spellCorrectionSpec` | GoogleCloudRetailV2SearchRequestSpellCorrectionSpec | The spell correction specification that specifies the mode under which spell correction will take effect. |
| `tileNavigationSpec` | GoogleCloudRetailV2SearchRequestTileNavigationSpec | Optional. This field specifies tile navigation related parameters. |
| `userAttributes` | `map<string, GoogleCloudRetailV2StringList>` | Optional. The user attributes that could be used for personalization of search results. \* Populate at most 100 key-value pairs per query. \* Only supports string keys and repeated string values. \* Duplicate keys are not allowed within a single query. Example: user_attributes: \[ { key: "pets" value { values: "dog" values: "cat" } }, { key: "state" value { values: "CA" } } \] |
| `userInfo` | GoogleCloudRetailV2UserInfo | User information. |
| `variantRollupKeys` | `array<string>` | The keys to fetch and rollup the matching variant Products attributes, FulfillmentInfo or LocalInventorys attributes. The attributes from all the matching variant Products or LocalInventorys are merged and de-duplicated. Notice that rollup attributes will lead to extra query latency. Maximum number of keys is 30. For FulfillmentInfo, a fulfillment type and a fulfillment ID must be provided in the format of "fulfillmentType.fulfillmentId". E.g., in "pickupInStore.store123", "pickupInStore" is fulfillment type and "store123" is the store ID. Supported keys are: \* colorFamilies \* price \* originalPrice \* discount \* variantId \* inventory(place_id,price) \* inventory(place_id,original_price) \* inventory(place_id,attributes.key), where key is any key in the Product.local_inventories.attributes map. \* attributes.key, where key is any key in the Product.attributes map. \* pickupInStore.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "pickup-in-store". \* shipToStore.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "ship-to-store". \* sameDayDelivery.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "same-day-delivery". \* nextDayDelivery.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "next-day-delivery". \* customFulfillment1.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "custom-type-1". \* customFulfillment2.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "custom-type-2". \* customFulfillment3.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "custom-type-3". \* customFulfillment4.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "custom-type-4". \* customFulfillment5.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "custom-type-5". If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. |
| `visitorId` | string | Required. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This should be the same identifier as UserEvent.visitor_id. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2SearchRequestBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `conditionBoostSpecs` | `array<GoogleCloudRetailV2SearchRequestBoostSpecConditionBoostSpec>` | Condition boost specifications. If a product matches multiple conditions in the specifications, boost scores from these specifications are all applied and combined in a non-linear way. Maximum number of specifications is 20. |
| `skipBoostSpecValidation` | boolean | Whether to skip boostspec validation. If this field is set to true, invalid BoostSpec.condition_boost_specs will be ignored and valid BoostSpec.condition_boost_specs will still be applied. |

### `GoogleCloudRetailV2SearchRequestBoostSpecConditionBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the condition boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0. Setting to 1.0 gives the item a big promotion. However, it does not necessarily mean that the boosted item will be the top result at all times, nor that other items will be excluded. Results could still be shown even when none of them matches the condition. And results that are significantly more relevant to the search query can still trump your heavily favored but irrelevant items. Setting to -1.0 gives the item a big demotion. However, results that are deeply relevant might still be shown. The item will have an upstream battle to get a fairly high ranking, but it is not blocked out completely. Setting to 0.0 means no boost applied. The boosting condition is ignored. |
| `condition` | string | An expression which specifies a boost condition. The syntax and supported fields are the same as a filter expression. See SearchRequest.filter for detail syntax and limitations. Examples: \* To boost products with product ID "product_1" or "product_2", and color "Red" or "Blue": \* (id: ANY("product_1", "product_2")) AND (colorFamilies: ANY("Red","Blue")) |

### `GoogleCloudRetailV2SearchRequestConversationalSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `conversationId` | string | This field specifies the conversation id, which maintains the state of the conversation between client side and server side. Use the value from the previous SearchResponse.ConversationalSearchResult.conversation_id. For the initial request, this should be empty. |
| `followupConversationRequested` | boolean | This field specifies whether the customer would like to do conversational search. If this field is set to true, conversational related extra information will be returned from server side, including follow-up question, answer options, etc. |
| `userAnswer` | GoogleCloudRetailV2SearchRequestConversationalSearchSpecUserAnswer | This field specifies the current user answer during the conversational search. This can be either user selected from suggested answers or user input plain text. |

## Notes

- Generated from the Discovery document(s) v2, v2beta, v2alpha of `retail` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/retail.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/retail.v2.json, v2beta (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/retail.v2beta.json, v2alpha (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/retail.v2alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the source proto: Discovery dropped the `<project number>` placeholder of the Retail service agent address in the `ImportProductsRequest.notificationPubsubTopic` description (v2, v2alpha and v2beta, shown as `service-@gcp-sa-retail.iam.gserviceaccount.com`); in google/cloud/retail/v2/import_config.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/retail/v2/import_config.proto; v2alpha and v2beta are the same) it is `service-<project number>@gcp-sa-retail.iam.gserviceaccount.com`.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudRetailV2CompleteQueryResponse.recentSearchResults` (v2) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2CompleteQueryResponseRecentSearchResult` (v2) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2ConversationalSearchRequestConversationalFilteringSpec.enableConversationalFiltering` (v2) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Please use ConversationalFilteringSpec.conversational_filtering_mode instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `conversationalFilteringMode` (`conversational_filtering_mode` in the description).
- Deprecated: `GoogleCloudRetailV2CustomAttribute.indexable` (v2) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2CustomAttribute.searchable` (v2) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2ImportMetadata.requestId` (v2, v2beta, v2alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2ImportProductsRequest.requestId` (v2) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has no effect."
- Deprecated: `GoogleCloudRetailV2PredictRequest.pageToken` (v2) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2Product.retrievableFields` (v2) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use the retrievable site-wide control instead."
- Deprecated: `GoogleCloudRetailV2SearchRequest.dynamicFacetSpec` (v2) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Source: https://retail.googleapis.com/$discovery/rest?version=v2, https://retail.googleapis.com/$discovery/rest?version=v2beta, https://retail.googleapis.com/$discovery/rest?version=v2alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

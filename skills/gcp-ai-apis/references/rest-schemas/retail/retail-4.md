---
source:
  - https://retail.googleapis.com/$discovery/rest?version=v2
  - https://retail.googleapis.com/$discovery/rest?version=v2beta
  - https://retail.googleapis.com/$discovery/rest?version=v2alpha
---

# AI Commerce Search API message schemas (retail) (part 4/4)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/retail/`.

### `GoogleCloudRetailV2betaExperimentInfo`

- Metadata for active A/B testing experiment.
- Version: v2beta

### `GoogleCloudRetailV2betaExperimentInfoServingConfigExperiment`

- Metadata for active serving config A/B tests.
- Version: v2beta

### `GoogleCloudRetailV2betaExportAnalyticsMetricsRequest`

- Request message for the `ExportAnalyticsMetrics` method.
- Version: v2beta

### `GoogleCloudRetailV2betaExportAnalyticsMetricsResponse`

- Response of the ExportAnalyticsMetricsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaExportErrorsConfig`

- Configuration of destination for Export related errors.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaExportMetadata`

- Metadata related to the progress of the Export operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaExportProductsRequest`

- Request message for ExportProducts method.
- Version: v2beta

### `GoogleCloudRetailV2betaExportProductsResponse`

- Response of the ExportProductsRequest. If the long running operation is done, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaExportUserEventsRequest`

- Request message for the `ExportUserEvents` method.
- Version: v2beta

### `GoogleCloudRetailV2betaExportUserEventsResponse`

- Response of the ExportUserEventsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaFulfillmentInfo`

- Fulfillment information, such as the store IDs for in-store pickup or region IDs for different shipping methods.
- Version: v2beta

### `GoogleCloudRetailV2betaGcsOutputResult`

- A Gcs output result.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaGcsSource`

- Google Cloud Storage location for input content.
- Version: v2beta

### `GoogleCloudRetailV2betaGenerativeQuestionConfig`

- Configuration for a single generated question.
- Version: v2beta

### `GoogleCloudRetailV2betaGenerativeQuestionsFeatureConfig`

- Configuration for overall generative question feature state.
- Version: v2beta

### `GoogleCloudRetailV2betaGetDefaultBranchResponse`

- Response message of CatalogService.GetDefaultBranch.
- Version: v2beta

### `GoogleCloudRetailV2betaImage`

- Product image. Recommendations AI and Retail Search use product images to improve prediction and search results. Product images can be returned in results, and are shown in prediction or search previews in the console. Please try to provide correct product images and avoid using images with size too small.
- Version: v2beta

### `GoogleCloudRetailV2betaImportCompletionDataRequest`

- Request message for ImportCompletionData methods.
- Version: v2beta

### `GoogleCloudRetailV2betaImportCompletionDataResponse`

- Response of the ImportCompletionDataRequest. If the long running operation is done, this message is returned by the google.longrunning.Operations.response field if the operation is successful.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaImportErrorsConfig`

- Configuration of destination for Import related errors.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaImportMetadata`

- Metadata related to the progress of the Import operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaImportProductsRequest`

- Request message for Import methods.
- Version: v2beta

### `GoogleCloudRetailV2betaImportProductsResponse`

- Response of the ImportProductsRequest. If the long running operation is done, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaImportUserEventsRequest`

- Request message for the ImportUserEvents request.
- Version: v2beta

### `GoogleCloudRetailV2betaImportUserEventsResponse`

- Response of the ImportUserEventsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaIntentClassificationConfig`

- The public proto to represent the intent classification config. It will be converted to the internal proto in the backend.
- Version: v2beta

### `GoogleCloudRetailV2betaIntentClassificationConfigExample`

- An example for intent classification.
- Version: v2beta

### `GoogleCloudRetailV2betaIntentClassificationConfigInlineForceIntent`

- An inline force intent classification configuration.
- Version: v2beta

### `GoogleCloudRetailV2betaIntentClassificationConfigInlineSource`

- Inline source for intent classifications.
- Version: v2beta

### `GoogleCloudRetailV2betaInterval`

- A floating point interval.
- Version: v2beta

### `GoogleCloudRetailV2betaListCatalogsResponse`

- Response for CatalogService.ListCatalogs method.
- Version: v2beta

### `GoogleCloudRetailV2betaListControlsResponse`

- Response for ListControls method.
- Version: v2beta

### `GoogleCloudRetailV2betaListGenerativeQuestionConfigsResponse`

- Response for ListQuestions method.
- Version: v2beta

### `GoogleCloudRetailV2betaListModelsResponse`

- Response to a ListModelRequest.
- Version: v2beta

### `GoogleCloudRetailV2betaListProductsResponse`

- Response message for ProductService.ListProducts method.
- Version: v2beta

### `GoogleCloudRetailV2betaListServingConfigsResponse`

- Response for ListServingConfigs method.
- Version: v2beta

### `GoogleCloudRetailV2betaLocalInventory`

- The inventory information at a place (e.g. a store) identified by a place ID.
- Version: v2beta

### `GoogleCloudRetailV2betaMerchantCenterFeedFilter`

- Merchant Center Feed filter criterion.
- Version: v2beta

### `GoogleCloudRetailV2betaMerchantCenterLink`

- Represents a link between a Merchant Center account and a branch. After a link is established, products from the linked Merchant Center account are streamed to the linked branch.
- Version: v2beta

### `GoogleCloudRetailV2betaMerchantCenterLinkingConfig`

- Configures Merchant Center linking. Links contained in the config will be used to sync data from a Merchant Center account to a Cloud Retail branch.
- Version: v2beta

### `GoogleCloudRetailV2betaModel`

- Metadata that describes the training and serving parameters of a Model. A Model can be associated with a ServingConfig and then queried through the Predict API.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaModelFrequentlyBoughtTogetherFeaturesConfig`

- Additional configs for the frequently-bought-together model type.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaModelModelFeaturesConfig`

- Additional model features config.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaModelServingConfigList`

- Represents an ordered combination of valid serving configs, which can be used for `PAGE_OPTIMIZATION` recommendations.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaOutputConfig`

- The output configuration setting.
- Version: v2beta

### `GoogleCloudRetailV2betaOutputConfigBigQueryDestination`

- The BigQuery output destination configuration.
- Version: v2beta

### `GoogleCloudRetailV2betaOutputConfigGcsDestination`

- The Google Cloud Storage output destination configuration.
- Version: v2beta

### `GoogleCloudRetailV2betaOutputResult`

- Output result that stores the information about where the exported data is stored.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaPanelInfo`

- Detailed panel information associated with a user event.
- Version: v2beta

### `GoogleCloudRetailV2betaPauseModelRequest`

- Request for pausing training of a model.
- Version: v2beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaPinControlMetadata`

- Metadata for pinning to be returned in the response. This is used for distinguishing between applied vs dropped pins.
- Version: v2beta

### `GoogleCloudRetailV2betaPinControlMetadataProductPins`

- List of product ids which have associated pins.
- Version: v2beta

### `GoogleCloudRetailV2betaPredictRequest`

- Request message for Predict method.
- Version: v2beta

### `GoogleCloudRetailV2betaPredictResponse`

- Response message for predict method.
- Version: v2beta

### `GoogleCloudRetailV2betaPredictResponsePredictionResult`

- PredictionResult represents the recommendation prediction results.
- Version: v2beta

### `GoogleCloudRetailV2betaPriceInfo`

- The price information of a Product.
- Version: v2beta

### `GoogleCloudRetailV2betaPriceInfoPriceRange`

- The price range of all variant Product having the same Product.primary_product_id.
- Version: v2beta

### `GoogleCloudRetailV2betaProduct`

- Product captures all metadata information of items to be recommended or searched.
- Version: v2beta

### `GoogleCloudRetailV2betaProductAttributeInterval`

- Product attribute name and numeric interval.
- Version: v2beta

### `GoogleCloudRetailV2betaProductAttributeValue`

- Product attribute which structured by an attribute name and value. This structure is used in conversational search filters and answers. For example, if we have `name=color` and `value=red`, this means that the color is `red`.
- Version: v2beta

### `GoogleCloudRetailV2betaProductDetail`

- Detailed product information associated with a user event.
- Version: v2beta

### `GoogleCloudRetailV2betaProductInlineSource`

- The inline source for the input config for ImportProducts method.
- Version: v2beta

### `GoogleCloudRetailV2betaProductInputConfig`

- The input config source for products.
- Version: v2beta

### `GoogleCloudRetailV2betaProductLevelConfig`

- Configures what level the product should be uploaded with regards to how users will be send events and how predictions will be made.
- Version: v2beta

### `GoogleCloudRetailV2betaPromotion`

- Promotion specification.
- Version: v2beta

### `GoogleCloudRetailV2betaPurchaseTransaction`

- A transaction represents the entire purchase transaction.
- Version: v2beta

### `GoogleCloudRetailV2betaPurgeMetadata`

- Metadata related to the progress of the Purge operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaPurgeProductsMetadata`

- Metadata related to the progress of the PurgeProducts operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaPurgeProductsRequest`

- Request message for PurgeProducts method.
- Version: v2beta

### `GoogleCloudRetailV2betaPurgeProductsResponse`

- Response of the PurgeProductsRequest. If the long running operation is successfully done, then this message is returned by the google.longrunning.Operations.response field.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaPurgeUserEventsRequest`

- Request message for PurgeUserEvents method.
- Version: v2beta

### `GoogleCloudRetailV2betaPurgeUserEventsResponse`

- Response of the PurgeUserEventsRequest. If the long running operation is successfully done, then this message is returned by the google.longrunning.Operations.response field.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaRating`

- The rating of a Product.
- Version: v2beta

### `GoogleCloudRetailV2betaRejoinUserEventsMetadata`

- Metadata for `RejoinUserEvents` method.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaRejoinUserEventsRequest`

- Request message for RejoinUserEvents method.
- Version: v2beta

### `GoogleCloudRetailV2betaRejoinUserEventsResponse`

- Response message for `RejoinUserEvents` method.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaRemoveCatalogAttributeRequest`

- Request for CatalogService.RemoveCatalogAttribute method.
- Version: v2beta

### `GoogleCloudRetailV2betaRemoveControlRequest`

- Request for RemoveControl method.
- Version: v2beta

### `GoogleCloudRetailV2betaRemoveFulfillmentPlacesMetadata`

- Metadata related to the progress of the RemoveFulfillmentPlaces operation. Currently empty because there is no meaningful metadata populated from the ProductService.RemoveFulfillmentPlaces method.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaRemoveFulfillmentPlacesRequest`

- Request message for ProductService.RemoveFulfillmentPlaces method.
- Version: v2beta

### `GoogleCloudRetailV2betaRemoveFulfillmentPlacesResponse`

- Response of the RemoveFulfillmentPlacesRequest. Currently empty because there is no meaningful response populated from the ProductService.RemoveFulfillmentPlaces method.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaRemoveLocalInventoriesMetadata`

- Metadata related to the progress of the RemoveLocalInventories operation. Currently empty because there is no meaningful metadata populated from the ProductService.RemoveLocalInventories method.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaRemoveLocalInventoriesRequest`

- Request message for ProductService.RemoveLocalInventories method.
- Version: v2beta

### `GoogleCloudRetailV2betaRemoveLocalInventoriesResponse`

- Response of the ProductService.RemoveLocalInventories API. Currently empty because there is no meaningful response populated from the ProductService.RemoveLocalInventories method.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaReplaceCatalogAttributeRequest`

- Request for CatalogService.ReplaceCatalogAttribute method.
- Version: v2beta

### `GoogleCloudRetailV2betaResumeModelRequest`

- Request for resuming training of a model.
- Version: v2beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaRule`

- A rule is a condition-action pair \* A condition defines when a rule is to be triggered. \* An action specifies what occurs on that trigger. Currently rules only work for controls with SOLUTION_TYPE_SEARCH.
- Version: v2beta

### `GoogleCloudRetailV2betaRuleBoostAction`

- A boost action to apply to results matching condition specified above.
- Version: v2beta

### `GoogleCloudRetailV2betaRuleDoNotAssociateAction`

- Prevents `query_term` from being associated with specified terms during search. Example: Don't associate "gShoe" and "cheap".
- Version: v2beta

### `GoogleCloudRetailV2betaRuleFilterAction`

- \* Rule Condition: - No Condition.query_terms provided is a global match. - 1 or more Condition.query_terms provided are combined with OR operator. \* Action Input: The request query and filter that are applied to the retrieved products, in addition to any filters already provided with the SearchRequest. The AND operator is used to combine the query's existing filters with the filter rule(s). NOTE: May result in 0 results when filters conflict. \* Action Result: Filters the returned objects to be ONLY those that passed the filter.
- Version: v2beta

### `GoogleCloudRetailV2betaRuleForceReturnFacetAction`

- Force returns an attribute/facet in the request around a certain position or above. \* Rule Condition: Must specify non-empty Condition.query_terms (for search only) or Condition.page_categories (for browse only), but can't specify both. \* Action Inputs: attribute name, position \* Action Result: Will force return a facet key around a certain position or above if the condition is satisfied. Example: Suppose the query is "shoes", the Condition.query_terms is "shoes", the ForceReturnFacetAction.FacetPositionAdjustment.attribute_name is "size" and the ForceReturnFacetAction.FacetPositionAdjustment.position is 8. Two cases: a) The facet key "size" is not already in the top 8 slots, then the facet "size" will appear at a position close to 8. b) The facet key "size" in among the top 8 positions in the request, then it will stay at its current rank.
- Version: v2beta

### `GoogleCloudRetailV2betaRuleForceReturnFacetActionFacetPositionAdjustment`

- Each facet position adjustment consists of a single attribute name (i.e. facet key) along with a specified position.
- Version: v2beta

### `GoogleCloudRetailV2betaRuleIgnoreAction`

- Prevents a term in the query from being used in search. Example: Don't search for "shoddy".
- Version: v2beta

### `GoogleCloudRetailV2betaRuleOnewaySynonymsAction`

- Maps a set of terms to a set of synonyms. Set of synonyms will be treated as synonyms of each query term only. `query_terms` will not be treated as synonyms of each other. Example: "sneakers" will use a synonym of "shoes". "shoes" will not use a synonym of "sneakers".
- Version: v2beta

### `GoogleCloudRetailV2betaRulePinAction`

- Pins one or more specified products to a specific position in the results. \* Rule Condition: Must specify non-empty Condition.query_terms (for search only) or Condition.page_categories (for browse only), but can't specify both. \* Action Input: mapping of `[pin_position, product_id]` pairs (pin position uses 1-based indexing). \* Action Result: Will pin products with matching ids to the position specified in the final result order. Example: Suppose the query is `shoes`, the Condition.query_terms is `shoes` and the pin_map has `{1, "pid1"}`, then product with `pid1` will be pinned to the top position in the final results. If multiple PinActions are matched to a single request the actions will be processed from most to least recently updated. Pins to positions larger than the max allowed page size of 120 are not allowed.
- Version: v2beta

### `GoogleCloudRetailV2betaRuleRedirectAction`

- Redirects a shopper to a specific page. \* Rule Condition: Must specify Condition.query_terms. \* Action Input: Request Query \* Action Result: Redirects shopper to provided uri.
- Version: v2beta

### `GoogleCloudRetailV2betaRuleRemoveFacetAction`

- Removes an attribute/facet in the request if is present. \* Rule Condition: Must specify non-empty Condition.query_terms (for search only) or Condition.page_categories (for browse only), but can't specify both. \* Action Input: attribute name \* Action Result: Will remove the attribute (as a facet) from the request if it is present. Example: Suppose the query is "shoes", the Condition.query_terms is "shoes" and the attribute name "size", then facet key "size" will be removed from the request (if it is present).
- Version: v2beta

### `GoogleCloudRetailV2betaRuleReplacementAction`

- Replaces a term in the query. Multiple replacement candidates can be specified. All `query_terms` will be replaced with the replacement term. Example: Replace "gShoe" with "google shoe".
- Version: v2beta

### `GoogleCloudRetailV2betaRuleTwowaySynonymsAction`

- Creates a set of terms that will be treated as synonyms of each other. Example: synonyms of "sneakers" and "shoes": \* "sneakers" will use a synonym of "shoes". \* "shoes" will use a synonym of "sneakers".
- Version: v2beta

### `GoogleCloudRetailV2betaSafetySetting`

- Safety settings.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequest`

- Request message for SearchService.Search method.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestBoostSpec`

- Boost specification to boost certain items.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestBoostSpecConditionBoostSpec`

- Boost applies to products which match a condition.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestConversationalSearchSpec`

- This field specifies all conversational related parameters addition to traditional retail search.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestConversationalSearchSpecUserAnswer`

- This field specifies the current user answer during the conversational search. This can be either user selected from suggested answers or user input plain text.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestConversationalSearchSpecUserAnswerSelectedAnswer`

- This field specifies the selected answers during the conversational search.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestDynamicFacetSpec`

- The specifications of dynamically generated facets.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestFacetSpec`

- A facet specification to perform faceted search.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestFacetSpecFacetKey`

- Specifies how a facet is computed.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestPersonalizationSpec`

- The specification for personalization.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestQueryExpansionSpec`

- Specification to determine under which conditions query expansion should occur.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestSpellCorrectionSpec`

- The specification for query spell correction.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchRequestTileNavigationSpec`

- This field specifies tile navigation related parameters.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchResponse`

- Response message for SearchService.Search method.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchResponseConversationalSearchResult`

- This field specifies all related information that is needed on client side for UI rendering of conversational retail search.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchResponseConversationalSearchResultAdditionalFilter`

- Additional filter that client side need to apply.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchResponseConversationalSearchResultSuggestedAnswer`

- Suggested answers to the follow-up question.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchResponseFacet`

- A facet result.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchResponseFacetFacetValue`

- A facet value which contains value names and their count.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchResponseQueryExpansionInfo`

- Information describing query expansion including whether expansion has occurred.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchResponseSearchResult`

- Represents the search results.
- Version: v2beta

### `GoogleCloudRetailV2betaSearchResponseTileNavigationResult`

- This field specifies all related information for tile navigation that will be used in client side.
- Version: v2beta

### `GoogleCloudRetailV2betaServingConfig`

- Configures metadata that is used to generate serving time results (e.g. search results or recommendation predictions).
- Version: v2beta

### `GoogleCloudRetailV2betaSetDefaultBranchRequest`

- Request message to set a specified branch as new default_branch.
- Version: v2beta

### `GoogleCloudRetailV2betaSetInventoryMetadata`

- Metadata related to the progress of the SetInventory operation. Currently empty because there is no meaningful metadata populated from the ProductService.SetInventory method.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaSetInventoryRequest`

- Request message for ProductService.SetInventory method.
- Version: v2beta

### `GoogleCloudRetailV2betaSetInventoryResponse`

- Response of the SetInventoryRequest. Currently empty because there is no meaningful response populated from the ProductService.SetInventory method.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaStringList`

- A list of string values.
- Version: v2beta

### `GoogleCloudRetailV2betaTile`

- This field specifies the tile information including an attribute key, attribute value. More fields will be added in the future, eg: product id or product counts, etc.
- Version: v2beta

### `GoogleCloudRetailV2betaTuneModelMetadata`

- Metadata associated with a tune operation.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaTuneModelRequest`

- Request to manually start a tuning process now (instead of waiting for the periodically scheduled tuning to happen).
- Version: v2beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaTuneModelResponse`

- Response associated with a tune operation.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRetailV2betaUpdateGenerativeQuestionConfigRequest`

- Request for UpdateGenerativeQuestionConfig method.
- Version: v2beta

### `GoogleCloudRetailV2betaUserEvent`

- UserEvent captures all metadata information AI Commerce Search API needs to know about how end users interact with customers' website.
- Version: v2beta

### `GoogleCloudRetailV2betaUserEventImportSummary`

- A summary of import result. The UserEventImportSummary summarizes the import status for user events.
- Version: v2 (the Discovery document version; the type name carries `V2beta`, see Notes) (same fields in v2beta, v2alpha)

### `GoogleCloudRetailV2betaUserEventInlineSource`

- The inline source for the input config for ImportUserEvents method.
- Version: v2beta

### `GoogleCloudRetailV2betaUserEventInputConfig`

- The input config source for user events.
- Version: v2beta

### `GoogleCloudRetailV2betaUserInfo`

- Information of an end user.
- Version: v2beta

### `GoogleLongrunningListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleLongrunningOperation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleProtobufEmpty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v2 (same fields in v2beta, v2alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v2 (same fields in v2beta, v2alpha)

### `GoogleTypeDate`

- Represents a whole or partial calendar date, such as a birthday. The time of day and time zone are either specified elsewhere or are insignificant. The date is relative to the Gregorian Calendar. This can represent one of the following: \* A full date, with non-zero year, month, and day values. \* A month and day, with a zero year (for example, an anniversary). \* A year on its own, with a zero month and a zero day. \* A year and month, with a zero day (for example, a credit card expiration date). Related types: \* google.type.TimeOfDay \* google.type.DateTime \* google.protobuf.Timestamp
- Version: v2 (same fields in v2beta, v2alpha)

### Shape of `GoogleCloudRetailV2betaExperimentInfo`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "experiment": "string",
  "servingConfigExperiment": "GoogleCloudRetailV2betaExperimentInfoServingConfigExperiment"
}
```

### Example `GoogleCloudRetailV2betaExperimentInfo` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "experiment": "",
  "servingConfigExperiment": {}
}
```

## Options / Props

### `GoogleCloudRetailV2betaExperimentInfo` fields

| Field | Type | Description |
|---|---|---|
| `experiment` | string | The fully qualified resource name of the experiment that provides the serving config under test, should an active experiment exist. For example: `projects/*/locations/global/catalogs/default_catalog/experiments/experiment_id` |
| `servingConfigExperiment` | GoogleCloudRetailV2betaExperimentInfoServingConfigExperiment | A/B test between existing Cloud Retail Search ServingConfigs. |

### `GoogleCloudRetailV2betaExperimentInfoServingConfigExperiment` fields

| Field | Type | Description |
|---|---|---|
| `experimentServingConfig` | string | The fully qualified resource name of the serving config `Experiment.VariantArm.serving_config_id` responsible for generating the search response. For example: `projects/*/locations/*/catalogs/*/servingConfigs/*`. |
| `originalServingConfig` | string | The fully qualified resource name of the original SearchRequest.placement in the search request prior to reassignment by experiment API. For example: `projects/*/locations/*/catalogs/*/servingConfigs/*`. |

### `GoogleCloudRetailV2betaExportAnalyticsMetricsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filtering expression to specify restrictions on returned metrics. The expression is a sequence of terms. Each term applies a restriction to the returned metrics. Use this expression to restrict results to a specific time range. Currently we expect only one types of fields: \* `timestamp`: This can be specified twice, once with a less than operator and once with a greater than operator. The `timestamp` restriction should result in one, contiguous, valid, `timestamp` range. Some examples of valid filters expressions: \* Example 1: `timestamp > "2012-04-23T18:25:43.511Z" timestamp < "2012-04-23T18:30:43.511Z"` \* Example 2: `timestamp > "2012-04-23T18:25:43.511Z"` |
| `outputConfig` | GoogleCloudRetailV2betaOutputConfig | Required. The output location of the data. Only `bigquery_destination` is supported, and `bigquery_destination.table_type` must be set to `view`. |

### `GoogleCloudRetailV2betaExportAnalyticsMetricsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2betaExportErrorsConfig | This field is never set. |
| `outputResult` | GoogleCloudRetailV2betaOutputResult | Output result indicating where the data were exported to. |

### `GoogleCloudRetailV2betaExportErrorsConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Google Cloud Storage path for import errors. This must be an empty, existing Cloud Storage bucket. Export errors will be written to a file in this bucket, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudRetailV2betaExportMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudRetailV2betaExportProductsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Deprecated: This field is deprecated. Any filter provided will be ignored. |
| `outputConfig` | GoogleCloudRetailV2betaOutputConfig | Required. The output location of the data. Only `bigquery_destination` is supported, and `bigquery_destination.table_type` must be set to `view`. |

### `GoogleCloudRetailV2betaExportProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2betaExportErrorsConfig | This field is never set. |
| `outputResult` | GoogleCloudRetailV2betaOutputResult | Output result indicating where the data were exported to. |

### `GoogleCloudRetailV2betaExportUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Deprecated: This field is deprecated. Any filter provided will be ignored. |
| `outputConfig` | GoogleCloudRetailV2betaOutputConfig | Required. The output location of the data. Only `bigquery_destination` is supported, and `bigquery_destination.table_type` must be set to `view`. |

### `GoogleCloudRetailV2betaExportUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2betaExportErrorsConfig | This field is never set. |
| `outputResult` | GoogleCloudRetailV2betaOutputResult | Output result indicating where the data were exported to. |

### `GoogleCloudRetailV2betaFulfillmentInfo` fields

| Field | Type | Description |
|---|---|---|
| `placeIds` | `array<string>` | The IDs for this type, such as the store IDs for FulfillmentInfo.type.pickup-in-store or the region IDs for FulfillmentInfo.type.same-day-delivery. A maximum of 3000 values are allowed. Each value must be a string with a length limit of 30 characters, matching the pattern `[a-zA-Z0-9_-]+`, such as "store1" or "REGION-2". Otherwise, an INVALID_ARGUMENT error is returned. |
| `type` | string | The fulfillment type, including commonly used types (such as pickup in store and same day delivery), and custom types. Customers have to map custom types to their display names before rendering UI. Supported values: \* "pickup-in-store" \* "ship-to-store" \* "same-day-delivery" \* "next-day-delivery" \* "custom-type-1" \* "custom-type-2" \* "custom-type-3" \* "custom-type-4" \* "custom-type-5" If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2betaGcsOutputResult` fields

| Field | Type | Description |
|---|---|---|
| `outputUri` | string | The uri of Gcs output |

### `GoogleCloudRetailV2betaGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | The schema to use when parsing the data from the source. Supported values for product imports: \* `product` (default): One JSON Product per line. Each product must have a valid Product.id. \* `product_merchant_center`: See Importing catalog data from Merchant Center (https://cloud.google.com/retail/recommendations-ai/docs/upload-catalog#mc). Supported values for user events imports: \* `user_event` (default): One JSON UserEvent per line. \* `user_event_ga360`: Using https://support.google.com/analytics/answer/3437719. Supported values for control imports: \* `control` (default): One JSON Control per line. Supported values for catalog attribute imports: \* `catalog_attribute` (default): One CSV CatalogAttribute per line. |
| `inputUris` | `array<string>` | Required. Google Cloud Storage URIs to input files. URI can be up to 2000 characters long. URIs can match the full object path (for example, `gs://bucket/directory/object.json`) or a pattern matching one or more files, such as `gs://bucket/directory/*.json`. A request can contain at most 100 files, and each file can be up to 2 GB. See Importing product information (https://cloud.google.com/retail/recommendations-ai/docs/upload-catalog) for the expected file format and setup instructions. |

### `GoogleCloudRetailV2betaGenerativeQuestionConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedInConversation` | boolean | Optional. Whether the question is asked at serving time. |
| `catalog` | string | Required. Resource name of the catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |
| `exampleValues` | `array<string>` | Output only. Values that can be used to answer the question. |
| `facet` | string | Required. The facet to which the question is associated. |
| `finalQuestion` | string | Optional. The question that will be used at serving time. Question can have a max length of 300 bytes. When not populated, generated_question should be used. |
| `frequency` | number (float) | Output only. The ratio of how often a question was asked. |
| `generatedQuestion` | string | Output only. The LLM generated question. |

### `GoogleCloudRetailV2betaGenerativeQuestionsFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `catalog` | string | Required. Resource name of the affected catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |
| `featureEnabled` | boolean | Optional. Determines whether questions will be used at serving time. Note: This feature cannot be enabled until initial data requirements are satisfied. |
| `minimumProducts` | integer (int32) | Optional. Minimum number of products in the response to trigger follow-up questions. Value must be 0 or positive. |

### `GoogleCloudRetailV2betaGetDefaultBranchResponse` fields

| Field | Type | Description |
|---|---|---|
| `branch` | string | Full resource name of the branch id currently set as default branch. |
| `note` | string | This corresponds to SetDefaultBranchRequest.note field, when this branch was set as default. |
| `setTime` | string (google-datetime) | The time when this branch is set to default. |

### `GoogleCloudRetailV2betaImage` fields

| Field | Type | Description |
|---|---|---|
| `height` | integer (int32) | Height of the image in number of pixels. This field must be nonnegative. Otherwise, an INVALID_ARGUMENT error is returned. |
| `uri` | string | Required. URI of the image. This field must be a valid UTF-8 encoded URI with a length limit of 5,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Google Merchant Center property image_link (https://support.google.com/merchants/answer/6324350). Schema.org property Product.image (https://schema.org/image). |
| `width` | integer (int32) | Width of the image in number of pixels. This field must be nonnegative. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2betaImportCompletionDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputConfig` | GoogleCloudRetailV2betaCompletionDataInputConfig | Required. The desired input location of the data. |
| `notificationPubsubTopic` | string | Pub/Sub topic for receiving notification. If this field is set, when the import is finished, a notification is sent to specified Pub/Sub topic. The message data is JSON string of a Operation. Format of the Pub/Sub topic is `projects/{project}/topics/{topic}`. |

### `GoogleCloudRetailV2betaImportCompletionDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudRetailV2betaImportErrorsConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Google Cloud Storage prefix for import errors. This must be an empty, existing Cloud Storage directory. Import errors are written to sharded files in this directory, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudRetailV2betaImportMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `notificationPubsubTopic` | string | Pub/Sub topic for receiving notification. If this field is set, when the import is finished, a notification is sent to specified Pub/Sub topic. The message data is JSON string of a Operation. Format of the Pub/Sub topic is `projects/{project}/topics/{topic}`. |
| `requestId` | string | Deprecated. This field is never set. |
| `successCount` | string (int64) | Count of entries that were processed successfully. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudRetailV2betaImportProductsRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorsConfig` | GoogleCloudRetailV2betaImportErrorsConfig | The desired location of errors incurred during the Import. |
| `inputConfig` | GoogleCloudRetailV2betaProductInputConfig | Required. The desired input location of the data. |
| `notificationPubsubTopic` | string | Full Pub/Sub topic name for receiving notification. If this field is set, when the import is finished, a notification is sent to specified Pub/Sub topic. The message data is JSON string of a Operation. Format of the Pub/Sub topic is `projects/{project}/topics/{topic}`. It has to be within the same project as ImportProductsRequest.parent. Make sure that both `cloud-retail-customer-data-access@system.gserviceaccount.com` and `service-<project number>@gcp-sa-retail.iam.gserviceaccount.com` have the `pubsub.topics.publish` IAM permission on the topic. Only supported when ImportProductsRequest.reconciliation_mode is set to `FULL`. |
| `reconciliationMode` | string enum | The mode of reconciliation between existing products and the products to be imported. Defaults to ReconciliationMode.INCREMENTAL. Values: `RECONCILIATION_MODE_UNSPECIFIED`, `INCREMENTAL`, `FULL`. `RECONCILIATION_MODE_UNSPECIFIED` defaults to `INCREMENTAL`. |
| `requestId` | string | Deprecated. This field has no effect. |
| `updateMask` | string (google-fieldmask) | Indicates which fields in the provided imported `products` to update. If not set, all fields are updated. If provided, only the existing product fields are updated. Missing products will not be created. |

### `GoogleCloudRetailV2betaImportProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2betaImportErrorsConfig | Echoes the destination for the complete errors in the request if set. |

### `GoogleCloudRetailV2betaImportUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorsConfig` | GoogleCloudRetailV2betaImportErrorsConfig | The desired location of errors incurred during the Import. Cannot be set for inline user event imports. |
| `inputConfig` | GoogleCloudRetailV2betaUserEventInputConfig | Required. The desired input location of the data. |

### `GoogleCloudRetailV2betaImportUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRetailV2betaImportErrorsConfig | Echoes the destination for the complete errors if this field was set in the request. |
| `importSummary` | GoogleCloudRetailV2betaUserEventImportSummary | Aggregated statistics of user event import status. |

### `GoogleCloudRetailV2betaIntentClassificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `blocklistKeywords` | `array<string>` | Optional. A list of keywords that will be used to classify the query to the "BLOCKLISTED" intent type. The keywords are case insensitive. |
| `disabledIntentTypes` | `array<string>` | Optional. A list of intent types that will be disabled for this customer. The intent types must match one of the predefined intent types defined at https://cloud.google.com/retail/docs/reference/rpc/google.cloud.retail.v2alpha#querytype |
| `example` | `array<GoogleCloudRetailV2betaIntentClassificationConfigExample>` | Optional. A list of examples for intent classification. |
| `inlineSource` | GoogleCloudRetailV2betaIntentClassificationConfigInlineSource | Optional. Inline source for intent classifications. |
| `modelPreamble` | string | Optional. Customers can use the preamble to specify any requirements for blocklisting intent classification. This preamble will be added to the blocklisting intent classification model prompt. |

### `GoogleCloudRetailV2betaIntentClassificationConfigExample` fields

| Field | Type | Description |
|---|---|---|
| `classifiedPositive` | boolean | Required. Whether the example is classified positively. |
| `intentType` | string | Optional. The intent_type must match one of the predefined intent types defined at https://cloud.google.com/retail/docs/reference/rpc/google.cloud.retail.v2alpha#querytype |
| `query` | string | Required. Example query. |
| `reason` | string | Optional. The reason for the intent classification. This is used to explain the intent classification decision. |

### `GoogleCloudRetailV2betaIntentClassificationConfigInlineForceIntent` fields

| Field | Type | Description |
|---|---|---|
| `intentType` | string | Optional. The intent_type must match one of the predefined intent types defined at https://cloud.google.com/retail/docs/reference/rpc/google.cloud.retail.v2alpha#querytype |
| `operation` | string enum | Optional. The operation to perform for the query. Values: `OPERATION_UNSPECIFIED`, `EXACT_MATCH`, `CONTAINS`. |
| `query` | string | Optional. A example query. |

### `GoogleCloudRetailV2betaIntentClassificationConfigInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `inlineForceIntents` | `array<GoogleCloudRetailV2betaIntentClassificationConfigInlineForceIntent>` | Optional. A list of inline force intent classifications. |

### `GoogleCloudRetailV2betaInterval` fields

| Field | Type | Description |
|---|---|---|
| `exclusiveMaximum` | number (double) | Exclusive upper bound. |
| `exclusiveMinimum` | number (double) | Exclusive lower bound. |
| `maximum` | number (double) | Inclusive upper bound. |
| `minimum` | number (double) | Inclusive lower bound. |

### `GoogleCloudRetailV2betaListCatalogsResponse` fields

| Field | Type | Description |
|---|---|---|
| `catalogs` | `array<GoogleCloudRetailV2betaCatalog>` | All the customer's Catalogs. |
| `nextPageToken` | string | A token that can be sent as ListCatalogsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudRetailV2betaListControlsResponse` fields

| Field | Type | Description |
|---|---|---|
| `controls` | `array<GoogleCloudRetailV2betaControl>` | All the Controls for a given catalog. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudRetailV2betaListGenerativeQuestionConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `generativeQuestionConfigs` | `array<GoogleCloudRetailV2betaGenerativeQuestionConfig>` | All the questions for a given catalog. |

### `GoogleCloudRetailV2betaListModelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `models` | `array<GoogleCloudRetailV2betaModel>` | List of Models. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudRetailV2betaListProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListProductsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `products` | `array<GoogleCloudRetailV2betaProduct>` | The Products. |

### `GoogleCloudRetailV2betaListServingConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |
| `servingConfigs` | `array<GoogleCloudRetailV2betaServingConfig>` | All the ServingConfigs for a given catalog. |

### `GoogleCloudRetailV2betaLocalInventory` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudRetailV2betaCustomAttribute>` | Optional. Additional local inventory attributes, for example, store name, promotion tags, etc. This field needs to pass all below criteria, otherwise an INVALID_ARGUMENT error is returned: \* At most 30 attributes are allowed. \* The key must be a UTF-8 encoded string with a length limit of 32 characters. \* The key must match the pattern: `a-zA-Z0-9*`. For example, key0LikeThis or KEY_1_LIKE_THIS. \* The attribute values must be of the same type (text or number). \* Only 1 value is allowed for each attribute. \* For text values, the length limit is 256 UTF-8 characters. \* The attribute does not support search. The `searchable` field should be unset or set to false. \* The max summed total bytes of custom attribute keys and values per product is 5MiB. |
| `fulfillmentTypes` | `array<string>` | Optional. Supported fulfillment types. Valid fulfillment type values include commonly used types (such as pickup in store and same day delivery), and custom types. Customers have to map custom types to their display names before rendering UI. Supported values: \* "pickup-in-store" \* "ship-to-store" \* "same-day-delivery" \* "next-day-delivery" \* "custom-type-1" \* "custom-type-2" \* "custom-type-3" \* "custom-type-4" \* "custom-type-5" If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. All the elements must be distinct. Otherwise, an INVALID_ARGUMENT error is returned. |
| `placeId` | string | Optional. The place ID for the current set of inventory information. |
| `priceInfo` | GoogleCloudRetailV2betaPriceInfo | Optional. Product price and cost information. Google Merchant Center property price (https://support.google.com/merchants/answer/6324371). |

### `GoogleCloudRetailV2betaMerchantCenterFeedFilter` fields

| Field | Type | Description |
|---|---|---|
| `dataSourceId` | string (int64) | AFM data source ID. |
| `primaryFeedId` | string (int64) | Merchant Center primary feed ID. Deprecated: use data_source_id instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `dataSourceId` (`data_source_id` in the description). |
| `primaryFeedName` | string | Merchant Center primary feed name. The name is used for the display purposes only. |

### `GoogleCloudRetailV2betaMerchantCenterLink` fields

| Field | Type | Description |
|---|---|---|
| `branchId` | string | The branch ID (e.g. 0/1/2) within this catalog that products from merchant_center_account_id are streamed to. When updating this field, an empty value will use the currently configured default branch. However, changing the default branch later on won't change the linked branch here. A single branch ID can only have one linked Merchant Center account ID. |
| `destinations` | `array<string>` | String representing the destination to import for, all if left empty. List of possible values is given in Included destination (https://support.google.com/merchants/answer/7501026). List of allowed string values: "Shopping_ads", "Buy_on_google_listings", "Display_ads", "Local_inventory \_ads", "Free_listings", "Free_local_listings" NOTE: The string values are case sensitive. |
| `feeds` | `array<GoogleCloudRetailV2betaMerchantCenterFeedFilter>` | Criteria for the Merchant Center feeds to be ingested via the link. All offers will be ingested if the list is empty. Otherwise the offers will be ingested from selected feeds. |
| `languageCode` | string | Language of the title/description and other string attributes. Use language tags defined by BCP 47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). ISO 639-1. This specifies the language of offers in Merchant Center that will be accepted. If empty no language filtering will be performed. Example value: `en`. |
| `merchantCenterAccountId` | string (int64) | Required. The linked Merchant Center account ID (https://developers.google.com/shopping-content/guides/accountstatuses). The account must be a standalone account or a sub-account of a MCA. |
| `regionCode` | string | Region code of offers to accept. 2-letter Uppercase ISO 3166-1 alpha-2 code. List of values can be found here (https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry) under the `region` tag. If left blank no region filtering will be performed. Example value: `US`. |

### `GoogleCloudRetailV2betaMerchantCenterLinkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `links` | `array<GoogleCloudRetailV2betaMerchantCenterLink>` | Links between Merchant Center accounts and branches. |

### `GoogleCloudRetailV2betaModel` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp the Recommendation Model was created at. |
| `dataState` | string enum | Output only. The state of data requirements for this model: `DATA_OK` and `DATA_ERROR`. Recommendation model cannot be trained if the data is in `DATA_ERROR` state. Recommendation model can have `DATA_ERROR` state even if serving state is `ACTIVE`: models were trained successfully before, but cannot be refreshed because model no longer has sufficient data for training. Values: `DATA_STATE_UNSPECIFIED`, `DATA_OK`, `DATA_ERROR`. |
| `displayName` | string | Required. The display name of the model. Should be human readable, used to display Recommendation Models in the Retail Cloud Console Dashboard. UTF-8 encoded string with limit of 1024 characters. |
| `filteringOption` | string enum | Optional. If `RECOMMENDATIONS_FILTERING_ENABLED`, recommendation filtering by attributes is enabled for the model. Values: `RECOMMENDATIONS_FILTERING_OPTION_UNSPECIFIED`, `RECOMMENDATIONS_FILTERING_DISABLED`, `RECOMMENDATIONS_FILTERING_ENABLED`. `RECOMMENDATIONS_FILTERING_OPTION_UNSPECIFIED` defaults to `RECOMMENDATIONS_FILTERING_DISABLED`. |
| `lastTuneTime` | string (google-datetime) | Output only. The timestamp when the latest successful tune finished. |
| `modelFeaturesConfig` | GoogleCloudRetailV2betaModelModelFeaturesConfig | Optional. Additional model features config. |
| `name` | string | Required. The fully qualified resource name of the model. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` catalog_id has char limit of 50. recommendation_model_id has char limit of 40. |
| `optimizationObjective` | string | Optional. The optimization objective e.g. `cvr`. Currently supported values: `ctr`, `cvr`, `revenue-per-order`. If not specified, we choose default based on model type. Default depends on type of recommendation: `recommended-for-you` => `ctr` `others-you-may-like` => `ctr` `frequently-bought-together` => `revenue_per_order` This field together with optimization_objective describe model metadata to use to control model training and serving. See https://cloud.google.com/retail/docs/models for more details on what the model metadata control and which combination of parameters are valid. For invalid combinations of parameters (e.g. type = `frequently-bought-together` and optimization_objective = `ctr`), you receive an error 400 if you try to create/update a recommendation with this set of knobs. |
| `periodicTuningState` | string enum | Optional. The state of periodic tuning. The period we use is 3 months - to do a one-off tune earlier use the `TuneModel` method. Default value is `PERIODIC_TUNING_ENABLED`. Values: `PERIODIC_TUNING_STATE_UNSPECIFIED`, `PERIODIC_TUNING_DISABLED`, `ALL_TUNING_DISABLED`, `PERIODIC_TUNING_ENABLED`. |
| `servingConfigLists` | `array<GoogleCloudRetailV2betaModelServingConfigList>` | Output only. The list of valid serving configs associated with the PageOptimizationConfig. |
| `servingState` | string enum | Output only. The serving state of the model: `ACTIVE`, `NOT_ACTIVE`. Values: `SERVING_STATE_UNSPECIFIED`, `INACTIVE`, `ACTIVE`, `TUNED`. |
| `trainingState` | string enum | Optional. The training state that the model is in (e.g. `TRAINING` or `PAUSED`). Since part of the cost of running the service is frequency of training - this can be used to determine when to train model in order to control cost. If not specified: the default value for `CreateModel` method is `TRAINING`. The default value for `UpdateModel` method is to keep the state the same as before. Values: `TRAINING_STATE_UNSPECIFIED`, `PAUSED`, `TRAINING`. |
| `tuningOperation` | string | Output only. The tune operation associated with the model. Can be used to determine if there is an ongoing tune for this recommendation. Empty field implies no tune is goig on. |
| `type` | string | Required. The type of model e.g. `home-page`. Currently supported values: `recommended-for-you`, `others-you-may-like`, `frequently-bought-together`, `page-optimization`, `similar-items`, `buy-it-again`, `on-sale-items`, and `recently-viewed`(readonly value). This field together with optimization_objective describe model metadata to use to control model training and serving. See https://cloud.google.com/retail/docs/models for more details on what the model metadata control and which combination of parameters are valid. For invalid combinations of parameters (e.g. type = `frequently-bought-together` and optimization_objective = `ctr`), you receive an error 400 if you try to create/update a recommendation with this set of knobs. |
| `updateTime` | string (google-datetime) | Output only. Timestamp the Recommendation Model was last updated. E.g. if a Recommendation Model was paused - this would be the time the pause was initiated. |

### `GoogleCloudRetailV2betaModelFrequentlyBoughtTogetherFeaturesConfig` fields

| Field | Type | Description |
|---|---|---|
| `contextProductsType` | string enum | Optional. Specifies the context of the model when it is used in predict requests. Can only be set for the `frequently-bought-together` type. If it isn't specified, it defaults to MULTIPLE_CONTEXT_PRODUCTS. Values: `CONTEXT_PRODUCTS_TYPE_UNSPECIFIED`, `SINGLE_CONTEXT_PRODUCT`, `MULTIPLE_CONTEXT_PRODUCTS`. `CONTEXT_PRODUCTS_TYPE_UNSPECIFIED` defaults to `MULTIPLE_CONTEXT_PRODUCTS`. |

### `GoogleCloudRetailV2betaModelModelFeaturesConfig` fields

| Field | Type | Description |
|---|---|---|
| `frequentlyBoughtTogetherConfig` | GoogleCloudRetailV2betaModelFrequentlyBoughtTogetherFeaturesConfig | Additional configs for frequently-bought-together models. |

### `GoogleCloudRetailV2betaModelServingConfigList` fields

| Field | Type | Description |
|---|---|---|
| `servingConfigIds` | `array<string>` | Optional. A set of valid serving configs that may be used for `PAGE_OPTIMIZATION`. |

### `GoogleCloudRetailV2betaOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudRetailV2betaOutputConfigBigQueryDestination | The BigQuery location where the output is to be written to. |
| `gcsDestination` | GoogleCloudRetailV2betaOutputConfigGcsDestination | The Google Cloud Storage location where the output is to be written to. |

### `GoogleCloudRetailV2betaOutputConfigBigQueryDestination` fields

| Field | Type | Description |
|---|---|---|
| `datasetId` | string | Required. The ID of a BigQuery Dataset. |
| `tableIdPrefix` | string | Required. The prefix of exported BigQuery tables. |
| `tableType` | string | Required. Describes the table type. The following values are supported: \* `table`: A BigQuery native table. \* `view`: A virtual table defined by a SQL query. |

### `GoogleCloudRetailV2betaOutputConfigGcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputUriPrefix` | string | Required. The output uri prefix for saving output data to json files. Some mapping examples are as follows: output_uri_prefix sample output(assuming the object is foo.json) ======================== ============================================= gs://bucket/ gs://bucket/foo.json gs://bucket/folder/ gs://bucket/folder/foo.json gs://bucket/folder/item\_ gs://bucket/folder/item_foo.json |

### `GoogleCloudRetailV2betaOutputResult` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryResult` | `array<GoogleCloudRetailV2betaBigQueryOutputResult>` | The BigQuery location where the result is stored. |
| `gcsResult` | `array<GoogleCloudRetailV2betaGcsOutputResult>` | The Google Cloud Storage location where the result is stored. |

### `GoogleCloudRetailV2betaPanelInfo` fields

| Field | Type | Description |
|---|---|---|
| `attributionToken` | string | Optional. The attribution token of the panel. |
| `displayName` | string | Optional. The display name of the panel. |
| `panelId` | string | Required. The panel ID. |
| `panelPosition` | integer (int32) | Optional. The ordered position of the panel, if shown to the user with other panels. If set, then total_panels must also be set. |
| `productDetails` | `array<GoogleCloudRetailV2betaProductDetail>` | Optional. The product details associated with the panel. |
| `totalPanels` | integer (int32) | Optional. The total number of panels, including this one, shown to the user. Must be set if panel_position is set. |

### `GoogleCloudRetailV2betaPinControlMetadata` fields

| Field | Type | Description |
|---|---|---|
| `allMatchedPins` | `map<string, GoogleCloudRetailV2betaPinControlMetadataProductPins>` | Map of all matched pins, keyed by pin position. |
| `droppedPins` | `map<string, GoogleCloudRetailV2betaPinControlMetadataProductPins>` | Map of pins that were dropped due to overlap with other matching pins, keyed by pin position. |

### `GoogleCloudRetailV2betaPinControlMetadataProductPins` fields

| Field | Type | Description |
|---|---|---|
| `productId` | `array<string>` | List of product ids which have associated pins. |

### `GoogleCloudRetailV2betaPredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Filter for restricting prediction results with a length limit of 5,000 characters. Accepts values for tags and the `filterOutOfStockItems` flag. \* Tag expressions. Restricts predictions to products that match all of the specified tags. Boolean operators `OR` and `NOT` are supported if the expression is enclosed in parentheses, and must be separated from the tag values by a space. `-"tagA"` is also supported and is equivalent to `NOT "tagA"`. Tag values must be double quoted UTF-8 encoded strings with a size limit of 1,000 characters. Note: "Recently viewed" models don't support tag filtering at the moment. \* filterOutOfStockItems. Restricts predictions to products that do not have a stockState value of OUT_OF_STOCK. Examples: \* tag=("Red" OR "Blue") tag="New-Arrival" tag=(NOT "promotional") \* filterOutOfStockItems tag=(-"promotional") \* filterOutOfStockItems If your filter blocks all prediction results, the API will return \*no\* results. If instead you want empty result sets to return generic (unfiltered) popular products, set `strictFiltering` to False in `PredictRequest.params`. Note that the API will never return items with storageStatus of "EXPIRED" or "DELETED" regardless of filter choices. If `filterSyntaxV2` is set to true under the `params` field, then attribute-based expressions are expected instead of the above described tag-based syntax. Examples: \* (colors: ANY("Red", "Blue")) AND NOT (categories: ANY("Phones")) \* (availability: ANY("IN_STOCK")) AND (colors: ANY("Red") OR categories: ANY("Phones")) For more information, see Filter recommendations (https://cloud.google.com/retail/docs/filter-recs). |
| `labels` | `map<string, string>` | The labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `pageSize` | integer (int32) | Maximum number of results to return. Set this property to the number of prediction results needed. If zero, the service will choose a reasonable default. The maximum allowed value is 100. Values above 100 will be coerced to 100. |
| `pageToken` | string | This field is not used; leave it unset. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `params` | `map<string, any>` | Additional domain specific parameters for the predictions. Allowed values: \* `returnProduct`: Boolean. If set to true, the associated product object will be returned in the `results.metadata` field in the prediction response. \* `returnScore`: Boolean. If set to true, the prediction 'score' corresponding to each returned product will be set in the `results.metadata` field in the prediction response. The given 'score' indicates the probability of a product being clicked/purchased given the user's context and history. \* `strictFiltering`: Boolean. True by default. If set to false, the service will return generic (unfiltered) popular products instead of empty if your filter blocks all prediction results. \* `priceRerankLevel`: String. Default empty. If set to be non-empty, then it needs to be one of {'no-price-reranking', 'low-price-reranking', 'medium-price-reranking', 'high-price-reranking'}. This gives request-level control and adjusts prediction results based on product price. \* `diversityLevel`: String. Default empty. If set to be non-empty, then it needs to be one of {'no-diversity', 'low-diversity', 'medium-diversity', 'high-diversity', 'auto-diversity'}. This gives request-level control and adjusts prediction results based on product category. \* `filterSyntaxV2`: Boolean. False by default. If set to true, the `filter` field is interpreteted according to the new, attribute-based syntax. |
| `userEvent` | GoogleCloudRetailV2betaUserEvent | Required. Context about the user, what they are looking at and what action they took to trigger the predict request. Note that this user event detail won't be ingested to userEvent logs. Thus, a separate userEvent write request is required for event logging. Don't set UserEvent.visitor_id or UserInfo.user_id to the same fixed ID for different users. If you are trying to receive non-personalized recommendations (not recommended; this can negatively impact model performance), instead set UserEvent.visitor_id to a random unique ID and leave UserInfo.user_id unset. |
| `validateOnly` | boolean | Use validate only mode for this prediction query. If set to true, a dummy model will be used that returns arbitrary products. Note that the validate only mode should only be used for testing the API, or if the model is not ready. |

### `GoogleCloudRetailV2betaPredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `attributionToken` | string | A unique attribution token. This should be included in the UserEvent logs resulting from this recommendation, which enables accurate attribution of recommendation model performance. |
| `missingIds` | `array<string>` | IDs of products in the request that were missing from the inventory. |
| `results` | `array<GoogleCloudRetailV2betaPredictResponsePredictionResult>` | A list of recommended products. The order represents the ranking (from the most relevant product to the least). |
| `validateOnly` | boolean | True if the validateOnly property was set in the request. |

### `GoogleCloudRetailV2betaPredictResponsePredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | ID of the recommended product |
| `metadata` | `map<string, any>` | Additional product metadata / annotations. Possible values: \* `product`: JSON representation of the product. Is set if `returnProduct` is set to true in `PredictRequest.params`. \* `score`: Prediction score in double value. Is set if `returnScore` is set to true in `PredictRequest.params`. |

### `GoogleCloudRetailV2betaPriceInfo` fields

| Field | Type | Description |
|---|---|---|
| `cost` | number (float) | The costs associated with the sale of a particular product. Used for gross profit reporting. \* Profit = price - cost Google Merchant Center property cost_of_goods_sold (https://support.google.com/merchants/answer/9017895). |
| `currencyCode` | string | The 3-letter currency code defined in ISO 4217 (https://www.iso.org/iso-4217-currency-codes.html). If this field is an unrecognizable currency code, an INVALID_ARGUMENT error is returned. The Product.Type.VARIANT Products with the same Product.primary_product_id must share the same currency_code. Otherwise, a FAILED_PRECONDITION error is returned. |
| `originalPrice` | number (float) | Price of the product without any discount. If zero, by default set to be the price. If set, original_price should be greater than or equal to price, otherwise an INVALID_ARGUMENT error is thrown. |
| `price` | number (float) | Price of the product. Google Merchant Center property price (https://support.google.com/merchants/answer/6324371). Schema.org property Offer.price (https://schema.org/price). |
| `priceEffectiveTime` | string (google-datetime) | The timestamp when the price starts to be effective. This can be set as a future timestamp, and the price is only used for search after price_effective_time. If so, the original_price must be set and original_price is used before price_effective_time. Do not set if price is always effective because it will cause additional latency during search. |
| `priceExpireTime` | string (google-datetime) | The timestamp when the price stops to be effective. The price is used for search before price_expire_time. If this field is set, the original_price must be set and original_price is used after price_expire_time. Do not set if price is always effective because it will cause additional latency during search. |
| `priceRange` | GoogleCloudRetailV2betaPriceInfoPriceRange | Output only. The price range of all the child Product.Type.VARIANT Products grouped together on the Product.Type.PRIMARY Product. Only populated for Product.Type.PRIMARY Products. Note: This field is OUTPUT_ONLY for ProductService.GetProduct. Do not set this field in API requests. |

### `GoogleCloudRetailV2betaPriceInfoPriceRange` fields

| Field | Type | Description |
|---|---|---|
| `originalPrice` | GoogleCloudRetailV2betaInterval | The inclusive Product.pricing_info.original_price internal of all variant Product having the same Product.primary_product_id. |
| `price` | GoogleCloudRetailV2betaInterval | The inclusive Product.pricing_info.price interval of all variant Product having the same Product.primary_product_id. |

### `GoogleCloudRetailV2betaProduct` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudRetailV2betaCustomAttribute>` | Highly encouraged. Extra product attributes to be included. For example, for products, this could include the store name, vendor, style, color, etc. These are very strong signals for recommendation model, thus we highly recommend providing the attributes here. Features that can take on one of a limited number of possible values. Two types of features can be set are: Textual features. some examples would be the brand/maker of a product, or country of a customer. Numerical features. Some examples would be the height/weight of a product, or age of a customer. For example: `{ "vendor": {"text": ["vendor123", "vendor456"]}, "lengths_cm": {"numbers":[2.3, 15.4]}, "heights_cm": {"numbers":[8.1, 6.4]} }`. This field needs to pass all below criteria, otherwise an INVALID_ARGUMENT error is returned: \* Max entries count: 200. \* The key must be a UTF-8 encoded string with a length limit of 128 characters. \* For indexable attribute, the key must match the pattern: `a-zA-Z0-9*`. For example, `key0LikeThis` or `KEY_1_LIKE_THIS`. \* For text attributes, at most 400 values are allowed. Empty values are not allowed. Each value must be a non-empty UTF-8 encoded string with a length limit of 256 characters. \* For number attributes, at most 400 values are allowed. |
| `audience` | GoogleCloudRetailV2betaAudience | The target group associated with a given audience (e.g. male, veterans, car owners, musicians, etc.) of the product. |
| `availability` | string enum | The online availability of the Product. Default to Availability.IN_STOCK. For primary products with variants set the availability of the primary as Availability.OUT_OF_STOCK and set the true availability at the variant level. This way the primary product will be considered "in stock" as long as it has at least one variant in stock. For primary products with no variants set the true availability at the primary level. Corresponding properties: Google Merchant Center property availability (https://support.google.com/merchants/answer/6324448). Schema.org property Offer.availability (https://schema.org/availability). Values: `AVAILABILITY_UNSPECIFIED`, `IN_STOCK`, `OUT_OF_STOCK`, `PREORDER`, `BACKORDER`. |
| `availableQuantity` | integer (int32) | The available quantity of the item. |
| `availableTime` | string (google-datetime) | The timestamp when this Product becomes available for SearchService.Search. Note that this is only applicable to Type.PRIMARY and Type.COLLECTION, and ignored for Type.VARIANT. |
| `brands` | `array<string>` | The brands of the product. A maximum of 30 brands are allowed unless overridden through the Google Cloud console. Each brand must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property brand (https://support.google.com/merchants/answer/6324351). Schema.org property Product.brand (https://schema.org/brand). |
| `categories` | `array<string>` | Optional. Product categories. This field is repeated for supporting one product belonging to several parallel categories. Strongly recommended using the full path for better search / recommendation quality. To represent the full path of category, use the '>' sign, with one space on each side, to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). For example, if a shoes product belongs to both \["Shoes & Accessories" -> "Shoes"\] and \["Sports & Fitness" -> "Athletic Clothing" -> "Shoes"\], it could be represented as: "categories": \[ "Shoes & Accessories > Shoes", "Sports & Fitness > Athletic Clothing > Shoes" \] Must be set for Type.PRIMARY Product otherwise an INVALID_ARGUMENT error is returned. At most 250 values are allowed per Product unless overridden through the Google Cloud console. Empty values are not allowed. Each value must be a UTF-8 encoded string with a length limit of 5,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property google_product_category. Schema.org property Product.category (https://schema.org/category). \[mc_google_product_category\]: https://support.google.com/merchants/answer/6324436 |
| `collectionMemberIds` | `array<string>` | The id of the collection members when type is Type.COLLECTION. Non-existent product ids are allowed. The type of the members must be either Type.PRIMARY or Type.VARIANT otherwise an INVALID_ARGUMENT error is thrown. Should not set it for other types. A maximum of 1000 values are allowed. Otherwise, an INVALID_ARGUMENT error is return. |
| `colorInfo` | GoogleCloudRetailV2betaColorInfo | The color of the product. Corresponding properties: Google Merchant Center property color (https://support.google.com/merchants/answer/6324487). Schema.org property Product.color (https://schema.org/color). |
| `conditions` | `array<string>` | The condition of the product. Strongly encouraged to use the standard values: "new", "refurbished", "used". A maximum of 1 value is allowed per Product. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property condition (https://support.google.com/merchants/answer/6324469). Schema.org property Offer.itemCondition (https://schema.org/itemCondition). |
| `description` | string | Product description. This field must be a UTF-8 encoded string with a length limit of 5,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property description (https://support.google.com/merchants/answer/6324468). Schema.org property Product.description (https://schema.org/description). |
| `expireTime` | string (google-datetime) | The timestamp when this product becomes unavailable for SearchService.Search. If it is set, the Product is not available for SearchService.Search after expire_time. However, the product can still be retrieved by ProductService.GetProduct and ProductService.ListProducts. Note that this field is applied in the following ways: \* If the Product is already expired when it is uploaded, this product is not indexed for search. \* If the Product is not expired when it is uploaded, only the Type.PRIMARY's and Type.COLLECTION's expireTime is respected, and Type.VARIANT's expireTime is not used. In general, we suggest the users to delete the stale products explicitly, instead of using this field to determine staleness. expire_time must be later than available_time and publish_time, otherwise an INVALID_ARGUMENT error is thrown. Corresponding properties: Google Merchant Center property expiration_date (https://support.google.com/merchants/answer/6324499). |
| `fulfillmentInfo` | `array<GoogleCloudRetailV2betaFulfillmentInfo>` | Fulfillment information, such as the store IDs for in-store pickup or region IDs for different shipping methods. All the elements must have distinct FulfillmentInfo.type. Otherwise, an INVALID_ARGUMENT error is returned. |
| `gtin` | string | The Global Trade Item Number (GTIN) of the product. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. This field must be a Unigram. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property gtin (https://support.google.com/merchants/answer/6324461). Schema.org property Product.isbn (https://schema.org/isbn), Product.gtin8 (https://schema.org/gtin8), Product.gtin12 (https://schema.org/gtin12), Product.gtin13 (https://schema.org/gtin13), or Product.gtin14 (https://schema.org/gtin14). If the value is not a valid GTIN, an INVALID_ARGUMENT error is returned. |
| `id` | string | Immutable. Product identifier, which is the final component of name. For example, this field is "id_1", if name is `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/id_1`. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property id (https://support.google.com/merchants/answer/6324405). Schema.org property Product.sku (https://schema.org/sku). |
| `images` | `array<GoogleCloudRetailV2betaImage>` | Product images for the product. We highly recommend putting the main image first. A maximum of 300 images are allowed. Corresponding properties: Google Merchant Center property image_link (https://support.google.com/merchants/answer/6324350). Schema.org property Product.image (https://schema.org/image). |
| `languageCode` | string | Language of the title/description and other string attributes. Use language tags defined by BCP 47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). For product prediction, this field is ignored and the model automatically detects the text language. The Product can include text in different languages, but duplicating Products to provide text in multiple languages can result in degraded model performance. For product search this field is in use. It defaults to "en-US" if unset. |
| `localInventories` | `array<GoogleCloudRetailV2betaLocalInventory>` | Output only. A list of local inventories specific to different places. This field can be managed by ProductService.AddLocalInventories and ProductService.RemoveLocalInventories APIs if fine-grained, high-volume updates are necessary. |
| `materials` | `array<string>` | The material of the product. For example, "leather", "wooden". A maximum of 20 values are allowed. Each value must be a UTF-8 encoded string with a length limit of 200 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property material (https://support.google.com/merchants/answer/6324410). Schema.org property Product.material (https://schema.org/material). |
| `name` | string | Immutable. Full resource name of the product, such as `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/product_id`. |
| `patterns` | `array<string>` | The pattern or graphic print of the product. For example, "striped", "polka dot", "paisley". A maximum of 20 values are allowed per Product. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property pattern (https://support.google.com/merchants/answer/6324483). Schema.org property Product.pattern (https://schema.org/pattern). |
| `priceInfo` | GoogleCloudRetailV2betaPriceInfo | Product price and cost information. Corresponding properties: Google Merchant Center property price (https://support.google.com/merchants/answer/6324371). |
| `primaryProductId` | string | Variant group identifier. Must be an id, with the same parent branch with this product. Otherwise, an error is thrown. For Type.PRIMARY Products, this field can only be empty or set to the same value as id. For VARIANT Products, this field cannot be empty. A maximum of 2,000 products are allowed to share the same Type.PRIMARY Product. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property item_group_id (https://support.google.com/merchants/answer/6324507). Schema.org property Product.inProductGroupWithID (https://schema.org/inProductGroupWithID). |
| `promotions` | `array<GoogleCloudRetailV2betaPromotion>` | The promotions applied to the product. A maximum of 10 values are allowed per Product. Only Promotion.promotion_id will be used, other fields will be ignored if set. |
| `publishTime` | string (google-datetime) | The timestamp when the product is published by the retailer for the first time, which indicates the freshness of the products. Note that this field is different from available_time, given it purely describes product freshness regardless of when it is available on search and recommendation. |
| `rating` | GoogleCloudRetailV2betaRating | The rating of this product. |
| `retrievableFields` | string (google-fieldmask) | Indicates which fields in the Products are returned in SearchResponse. Supported fields for all types: \* audience \* availability \* brands \* color_info \* conditions \* gtin \* materials \* name \* patterns \* price_info \* rating \* sizes \* title \* uri Supported fields only for Type.PRIMARY and Type.COLLECTION: \* categories \* description \* images Supported fields only for Type.VARIANT: \* Only the first image in images To mark attributes as retrievable, include paths of the form "attributes.key" where "key" is the key of a custom attribute, as specified in attributes. For Type.PRIMARY and Type.COLLECTION, the following fields are always returned in SearchResponse by default: \* name For Type.VARIANT, the following fields are always returned in by default: \* name \* color_info Note: Returning more fields in SearchResponse can increase response payload size and serving latency. This field is deprecated. Use the retrievable site-wide control instead. |
| `sizes` | `array<string>` | The size of the product. To represent different size systems or size types, consider using this format: \[\[\[size_system:\]size_type:\]size_value\]. For example, in "US:MENS:M", "US" represents size system; "MENS" represents size type; "M" represents size value. In "GIRLS:27", size system is empty; "GIRLS" represents size type; "27" represents size value. In "32 inches", both size system and size type are empty, while size value is "32 inches". A maximum of 20 values are allowed per Product by default. This limit can be increased using dynamic override configurations. Each value must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property size (https://support.google.com/merchants/answer/6324492), size_type (https://support.google.com/merchants/answer/6324497), and size_system (https://support.google.com/merchants/answer/6324502). Schema.org property Product.size (https://schema.org/size). |
| `tags` | `array<string>` | Custom tags associated with the product. At most 250 values are allowed per Product. This value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. This tag can be used for filtering recommendation results by passing the tag as part of the PredictRequest.filter. Corresponding properties: Google Merchant Center property custom_label_0–4 (https://support.google.com/merchants/answer/6324473). |
| `title` | string | Required. Product title. This field must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property title (https://support.google.com/merchants/answer/6324415). Schema.org property Product.name (https://schema.org/name). |
| `ttl` | string (google-duration) | Input only. The TTL (time to live) of the product. Note that this is only applicable to Type.PRIMARY and Type.COLLECTION, and ignored for Type.VARIANT. In general, we suggest the users to delete the stale products explicitly, instead of using this field to determine staleness. If it is set, it must be a non-negative value, and expire_time is set as current timestamp plus ttl. The derived expire_time is returned in the output and ttl is left blank when retrieving the Product. If it is set, the product is not available for SearchService.Search after current timestamp plus ttl. However, the product can still be retrieved by ProductService.GetProduct and ProductService.ListProducts. |
| `type` | string enum | Immutable. The type of the product. Default to Catalog.product_level_config.ingestion_product_type if unset. Values: `TYPE_UNSPECIFIED`, `PRIMARY`, `VARIANT`, `COLLECTION`. |
| `uri` | string | Canonical URL directly linking to the product detail page. It is strongly recommended to provide a valid uri for the product, otherwise the service performance could be significantly degraded. This field must be a UTF-8 encoded string with a length limit of 5,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. Corresponding properties: Google Merchant Center property link (https://support.google.com/merchants/answer/6324416). Schema.org property Offer.url (https://schema.org/url). |
| `variants` | `array<GoogleCloudRetailV2betaProduct>` | Output only. Product variants grouped together on primary product which share similar product attributes. It's automatically grouped by primary_product_id for all the product variants. Only populated for Type.PRIMARY Products. Note: This field is OUTPUT_ONLY for ProductService.GetProduct. Do not set this field in API requests. |

### `GoogleCloudRetailV2betaProductAttributeInterval` fields

| Field | Type | Description |
|---|---|---|
| `interval` | GoogleCloudRetailV2betaInterval | The numeric interval (e.g. \[10, 20)) |
| `name` | string | The attribute name (e.g. "length") |

### `GoogleCloudRetailV2betaProductAttributeValue` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The attribute name. |
| `value` | string | The attribute value. |

### `GoogleCloudRetailV2betaProductDetail` fields

| Field | Type | Description |
|---|---|---|
| `product` | GoogleCloudRetailV2betaProduct | Required. Product information. Required field(s): \* Product.id Optional override field(s): \* Product.price_info If any supported optional fields are provided, we will treat them as a full override when looking up product information from the catalog. Thus, it is important to ensure that the overriding fields are accurate and complete. All other product fields are ignored and instead populated via catalog lookup after event ingestion. |
| `quantity` | integer (int32) | Quantity of the product associated with the user event. For example, this field will be 2 if two products are added to the shopping cart for `purchase-complete` event. Required for `add-to-cart` and `purchase-complete` event types. |

### `GoogleCloudRetailV2betaProductInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `products` | `array<GoogleCloudRetailV2betaProduct>` | Required. A list of products to update/create. Each product must have a valid Product.id. Recommended max of 100 items. |

### `GoogleCloudRetailV2betaProductInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySource` | GoogleCloudRetailV2betaBigQuerySource | BigQuery input source. |
| `gcsSource` | GoogleCloudRetailV2betaGcsSource | Google Cloud Storage location for the input content. |
| `productInlineSource` | GoogleCloudRetailV2betaProductInlineSource | The Inline source for the input content for products. |

### `GoogleCloudRetailV2betaProductLevelConfig` fields

| Field | Type | Description |
|---|---|---|
| `ingestionProductType` | string | The type of Products allowed to be ingested into the catalog. Acceptable values are: \* `primary` (default): You can ingest Products of all types. When ingesting a Product, its type will default to Product.Type.PRIMARY if unset. \* `variant` (incompatible with Retail Search): You can only ingest Product.Type.VARIANT Products. This means Product.primary_product_id cannot be empty. If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. If this field is `variant` and merchant_center_product_id_field is `itemGroupId`, an INVALID_ARGUMENT error is returned. See Product levels (https://cloud.google.com/retail/docs/catalog#product-levels) for more details. |
| `merchantCenterProductIdField` | string | Which field of Merchant Center Product should be imported as Product.id. Acceptable values are: \* `offerId` (default): Import `offerId` as the product ID. \* `itemGroupId`: Import `itemGroupId` as the product ID. Notice that Retail API will choose one item from the ones with the same `itemGroupId`, and use it to represent the item group. If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. If this field is `itemGroupId` and ingestion_product_type is `variant`, an INVALID_ARGUMENT error is returned. See Product levels (https://cloud.google.com/retail/docs/catalog#product-levels) for more details. |

### `GoogleCloudRetailV2betaPromotion` fields

| Field | Type | Description |
|---|---|---|
| `promotionId` | string | Promotion identifier, which is the final component of name. For example, this field is "free_gift", if name is `projects/*/locations/global/catalogs/default_catalog/promotions/free_gift`. The value must be a UTF-8 encoded string with a length limit of 128 characters, and match the pattern: `a-zA-Z*`. For example, id0LikeThis or ID_1_LIKE_THIS. Otherwise, an INVALID_ARGUMENT error is returned. Corresponds to Google Merchant Center property promotion_id (https://support.google.com/merchants/answer/7050148). |

### `GoogleCloudRetailV2betaPurchaseTransaction` fields

| Field | Type | Description |
|---|---|---|
| `cost` | number (float) | All the costs associated with the products. These can be manufacturing costs, shipping expenses not borne by the end user, or any other costs, such that: \* Profit = revenue - tax - cost |
| `currencyCode` | string | Required. Currency code. Use three-character ISO-4217 code. |
| `id` | string | The transaction ID with a length limit of 128 characters. |
| `revenue` | number (float) | Required. Total non-zero revenue or grand total associated with the transaction. This value include shipping, tax, or other adjustments to total revenue that you want to include as part of your revenue calculations. |
| `tax` | number (float) | All the taxes associated with the transaction. |

### `GoogleCloudRetailV2betaPurgeProductsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `successCount` | string (int64) | Count of entries that were deleted successfully. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudRetailV2betaPurgeProductsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. The filter string to specify the products to be deleted with a length limit of 5,000 characters. Empty string filter is not allowed. "\*" implies delete all items in a branch. The eligible fields for filtering are: \* `availability`: Double quoted Product.availability string. \* `create_time` : in ISO 8601 "zulu" format. Supported syntax: \* Comparators (">", "<", ">=", "<=", "="). Examples: \* create_time <= "2015-02-13T17:05:46Z" \* availability = "IN_STOCK" \* Conjunctions ("AND") Examples: \* create_time <= "2015-02-13T17:05:46Z" AND availability = "PREORDER" \* Disjunctions ("OR") Examples: \* create_time <= "2015-02-13T17:05:46Z" OR availability = "IN_STOCK" \* Can support nested queries. Examples: \* (create_time <= "2015-02-13T17:05:46Z" AND availability = "PREORDER") OR (create_time >= "2015-02-14T13:03:32Z" AND availability = "IN_STOCK") \* Filter Limits: \* Filter should not contain more than 6 conditions. \* Max nesting depth should not exceed 2 levels. Examples queries: \* Delete back order products created before a timestamp. create_time <= "2015-02-13T17:05:46Z" OR availability = "BACKORDER" |
| `force` | boolean | Actually perform the purge. If `force` is set to false, the method will return the expected purge count without deleting any products. |

### `GoogleCloudRetailV2betaPurgeProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The total count of products purged as a result of the operation. |
| `purgeSample` | `array<string>` | A sample of the product names that will be deleted. Only populated if `force` is set to false. A max of 100 names will be returned and the names are chosen at random. |

### `GoogleCloudRetailV2betaPurgeUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. The filter string to specify the events to be deleted with a length limit of 5,000 characters. Empty string filter is not allowed. The eligible fields for filtering are: \* `eventType`: Double quoted UserEvent.event_type string. \* `eventTime`: in ISO 8601 "zulu" format. \* `visitorId`: Double quoted string. Specifying this will delete all events associated with a visitor. \* `userId`: Double quoted string. Specifying this will delete all events associated with a user. Examples: \* Deleting all events in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z"` \* Deleting specific eventType in time range: `eventTime > "2012-04-23T18:25:43.511Z" eventType = "detail-page-view"` \* Deleting all events for a specific visitor: `visitorId = "visitor1024"` The filtering fields are assumed to have an implicit AND. |
| `force` | boolean | Actually perform the purge. If `force` is set to false, the method will return the expected purge count without deleting any user events. |

### `GoogleCloudRetailV2betaPurgeUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgedEventsCount` | string (int64) | The total count of events purged as a result of the operation. |

### `GoogleCloudRetailV2betaRating` fields

| Field | Type | Description |
|---|---|---|
| `averageRating` | number (float) | The average rating of the Product. The rating is scaled at 1-5. Otherwise, an INVALID_ARGUMENT error is returned. |
| `ratingCount` | integer (int32) | The total number of ratings. This value is independent of the value of rating_histogram. This value must be nonnegative. Otherwise, an INVALID_ARGUMENT error is returned. |
| `ratingHistogram` | `array<integer (int32)>` | List of rating counts per rating value (index = rating - 1). The list is empty if there is no rating. If the list is non-empty, its size is always 5. Otherwise, an INVALID_ARGUMENT error is returned. For example, \[41, 14, 13, 47, 303\]. It means that the Product got 41 ratings with 1 star, 14 ratings with 2 star, and so on. |

### `GoogleCloudRetailV2betaRejoinUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `userEventRejoinScope` | string enum | The type of the user event rejoin to define the scope and range of the user events to be rejoined with the latest product catalog. Defaults to `USER_EVENT_REJOIN_SCOPE_UNSPECIFIED` if this field is not set, or set to an invalid integer value. Values: `USER_EVENT_REJOIN_SCOPE_UNSPECIFIED`, `JOINED_EVENTS`, `UNJOINED_EVENTS`. |

### `GoogleCloudRetailV2betaRejoinUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `rejoinedUserEventsCount` | string (int64) | Number of user events that were joined with latest product catalog. |

### `GoogleCloudRetailV2betaRemoveCatalogAttributeRequest` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. The attribute name key of the CatalogAttribute to remove. |

### `GoogleCloudRetailV2betaRemoveControlRequest` fields

| Field | Type | Description |
|---|---|---|
| `controlId` | string | Required. The id of the control to apply. Assumed to be in the same catalog as the serving config. |

### `GoogleCloudRetailV2betaRemoveFulfillmentPlacesRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowMissing` | boolean | If set to true, and the Product is not found, the fulfillment information will still be processed and retained for at most 1 day and processed once the Product is created. If set to false, a NOT_FOUND error is returned if the Product is not found. |
| `placeIds` | `array<string>` | Required. The IDs for this type, such as the store IDs for "pickup-in-store" or the region IDs for "same-day-delivery", to be removed for this type. At least 1 value is required, and a maximum of 2000 values are allowed. Each value must be a string with a length limit of 10 characters, matching the pattern `[a-zA-Z0-9_-]+`, such as "store1" or "REGION-2". Otherwise, an INVALID_ARGUMENT error is returned. |
| `removeTime` | string (google-datetime) | The time when the fulfillment updates are issued, used to prevent out-of-order updates on fulfillment information. If not provided, the internal system time will be used. |
| `type` | string | Required. The fulfillment type, including commonly used types (such as pickup in store and same day delivery), and custom types. Supported values: \* "pickup-in-store" \* "ship-to-store" \* "same-day-delivery" \* "next-day-delivery" \* "custom-type-1" \* "custom-type-2" \* "custom-type-3" \* "custom-type-4" \* "custom-type-5" If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. This field directly corresponds to Product.fulfillment_info.type. |

### `GoogleCloudRetailV2betaRemoveLocalInventoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowMissing` | boolean | If set to true, and the Product is not found, the local inventory removal request will still be processed and retained for at most 1 day and processed once the Product is created. If set to false, a NOT_FOUND error is returned if the Product is not found. |
| `placeIds` | `array<string>` | Required. A list of place IDs to have their inventory deleted. At most 3000 place IDs are allowed per request. |
| `removeTime` | string (google-datetime) | The time when the inventory deletions are issued. Used to prevent out-of-order updates and deletions on local inventory fields. If not provided, the internal system time will be used. |

### `GoogleCloudRetailV2betaReplaceCatalogAttributeRequest` fields

| Field | Type | Description |
|---|---|---|
| `catalogAttribute` | GoogleCloudRetailV2betaCatalogAttribute | Required. The updated CatalogAttribute. |
| `updateMask` | string (google-fieldmask) | Optional. Indicates which fields in the provided CatalogAttribute to update. The following are NOT supported: \* CatalogAttribute.key If not set, all supported fields are updated. |

### `GoogleCloudRetailV2betaRule` fields

| Field | Type | Description |
|---|---|---|
| `boostAction` | GoogleCloudRetailV2betaRuleBoostAction | A boost action. |
| `condition` | GoogleCloudRetailV2betaCondition | Required. The condition that triggers the rule. If the condition is empty, the rule will always apply. |
| `doNotAssociateAction` | GoogleCloudRetailV2betaRuleDoNotAssociateAction | Prevents term from being associated with other terms. |
| `filterAction` | GoogleCloudRetailV2betaRuleFilterAction | Filters results. |
| `forceReturnFacetAction` | GoogleCloudRetailV2betaRuleForceReturnFacetAction | Force returns an attribute as a facet in the request. |
| `ignoreAction` | GoogleCloudRetailV2betaRuleIgnoreAction | Ignores specific terms from query during search. |
| `onewaySynonymsAction` | GoogleCloudRetailV2betaRuleOnewaySynonymsAction | Treats specific term as a synonym with a group of terms. Group of terms will not be treated as synonyms with the specific term. |
| `pinAction` | GoogleCloudRetailV2betaRulePinAction | Pins one or more specified products to a specific position in the results. |
| `redirectAction` | GoogleCloudRetailV2betaRuleRedirectAction | Redirects a shopper to a specific page. |
| `removeFacetAction` | GoogleCloudRetailV2betaRuleRemoveFacetAction | Remove an attribute as a facet in the request (if present). |
| `replacementAction` | GoogleCloudRetailV2betaRuleReplacementAction | Replaces specific terms in the query. |
| `twowaySynonymsAction` | GoogleCloudRetailV2betaRuleTwowaySynonymsAction | Treats a set of terms as synonyms of one another. |

### `GoogleCloudRetailV2betaRuleBoostAction` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the condition boost, which must be in \[-1, 1\]. Negative boost means demotion. Default is 0.0. Setting to 1.0 gives the item a big promotion. However, it does not necessarily mean that the boosted item will be the top result at all times, nor that other items will be excluded. Results could still be shown even when none of them matches the condition. And results that are significantly more relevant to the search query can still trump your heavily favored but irrelevant items. Setting to -1.0 gives the item a big demotion. However, results that are deeply relevant might still be shown. The item will have an upstream battle to get a fairly high ranking, but it is not blocked out completely. Setting to 0.0 means no boost applied. The boosting condition is ignored. |
| `productsFilter` | string | The filter can have a max size of 5000 characters. An expression which specifies which products to apply an action to. The syntax and supported fields are the same as a filter expression. See SearchRequest.filter for detail syntax and limitations. Examples: \* To boost products with product ID "product_1" or "product_2", and color "Red" or "Blue": \*(id: ANY("product_1", "product_2")) \* \*AND \* \*(colorFamilies: ANY("Red", "Blue")) \* |

### `GoogleCloudRetailV2betaRuleDoNotAssociateAction` fields

| Field | Type | Description |
|---|---|---|
| `doNotAssociateTerms` | `array<string>` | Cannot contain duplicates or the query term. Can specify up to 100 terms. |
| `queryTerms` | `array<string>` | Terms from the search query. Will not consider do_not_associate_terms for search if in search query. Can specify up to 100 terms. |
| `terms` | `array<string>` | Will be \[deprecated = true\] post migration; |

### `GoogleCloudRetailV2betaRuleFilterAction` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filter to apply on the matching condition results. Supported features: \* filter must be set. \* Filter syntax is identical to SearchRequest.filter. For more information, see Filter. \* To filter products with product ID "product_1" or "product_2", and color "Red" or "Blue": \*(id: ANY("product_1", "product_2")) \* \*AND \* \*(colorFamilies: ANY("Red", "Blue")) \* |

### `GoogleCloudRetailV2betaRuleForceReturnFacetAction` fields

| Field | Type | Description |
|---|---|---|
| `facetPositionAdjustments` | `array<GoogleCloudRetailV2betaRuleForceReturnFacetActionFacetPositionAdjustment>` | Each instance corresponds to a force return attribute for the given condition. There can't be more 15 instances here. |

### `GoogleCloudRetailV2betaRuleForceReturnFacetActionFacetPositionAdjustment` fields

| Field | Type | Description |
|---|---|---|
| `attributeName` | string | The attribute name to force return as a facet. Each attribute name should be a valid attribute name, be non-empty and contain at most 80 characters long. |
| `position` | integer (int32) | This is the position in the request as explained above. It should be strictly positive be at most 100. |

### `GoogleCloudRetailV2betaRuleIgnoreAction` fields

| Field | Type | Description |
|---|---|---|
| `ignoreTerms` | `array<string>` | Terms to ignore in the search query. |

### `GoogleCloudRetailV2betaRuleOnewaySynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `onewayTerms` | `array<string>` | Will be \[deprecated = true\] post migration; |
| `queryTerms` | `array<string>` | Terms from the search query. Will treat synonyms as their synonyms. Not themselves synonyms of the synonyms. Can specify up to 100 terms. |
| `synonyms` | `array<string>` | Defines a set of synonyms. Cannot contain duplicates. Can specify up to 100 synonyms. |

### `GoogleCloudRetailV2betaRulePinAction` fields

| Field | Type | Description |
|---|---|---|
| `pinMap` | `map<string, string>` | Required. A map of positions to product_ids. Partial matches per action are allowed, if a certain position in the map is already filled that `[position, product_id]` pair will be ignored but the rest may still be applied. This case will only occur if multiple pin actions are matched to a single request, as the map guarantees that pin positions are unique within the same action. Duplicate product_ids are not permitted within a single pin map. The max size of this map is 120, equivalent to the max request page size (https://cloud.google.com/retail/docs/reference/rest/v2/projects.locations.catalogs.placements/search#request-body). |

### `GoogleCloudRetailV2betaRuleRedirectAction` fields

| Field | Type | Description |
|---|---|---|
| `redirectUri` | string | URL must have length equal or less than 2000 characters. |

### `GoogleCloudRetailV2betaRuleRemoveFacetAction` fields

| Field | Type | Description |
|---|---|---|
| `attributeNames` | `array<string>` | The attribute names (i.e. facet keys) to remove from the dynamic facets (if present in the request). There can't be more 3 attribute names. Each attribute name should be a valid attribute name, be non-empty and contain at most 80 characters. |

### `GoogleCloudRetailV2betaRuleReplacementAction` fields

| Field | Type | Description |
|---|---|---|
| `queryTerms` | `array<string>` | Terms from the search query. Will be replaced by replacement term. Can specify up to 100 terms. |
| `replacementTerm` | string | Term that will be used for replacement. |
| `term` | string | Will be \[deprecated = true\] post migration; |

### `GoogleCloudRetailV2betaRuleTwowaySynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `synonyms` | `array<string>` | Defines a set of synonyms. Can specify up to 100 synonyms. Must specify at least 2 synonyms. |

### `GoogleCloudRetailV2betaSafetySetting` fields

| Field | Type | Description |
|---|---|---|
| `category` | string enum | Harm category. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY`. |
| `method` | string enum | Optional. Specify if the threshold is used for probability or severity score. If not specified, the threshold is used for probability score. Values: `HARM_BLOCK_METHOD_UNSPECIFIED`, `SEVERITY`, `PROBABILITY`. |
| `threshold` | string enum | The harm block threshold. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |

### `GoogleCloudRetailV2betaSearchRequest` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudRetailV2betaSearchRequestBoostSpec | Boost specification to boost certain products. For more information, see Boost results (https://cloud.google.com/retail/docs/boosting). Notice that if both ServingConfig.boost_control_ids and SearchRequest.boost_spec are set, the boost conditions from both places are evaluated. If a search request matches multiple boost conditions, the final boost score is equal to the sum of the boost scores from all matched boost conditions. |
| `branch` | string | The branch resource name, such as `projects/*/locations/global/catalogs/default_catalog/branches/0`. Use "default_branch" as the branch ID or leave this field empty, to search products under the default branch. |
| `canonicalFilter` | string | The default filter that is applied when a user performs a search without checking any filters on the search page. The filter applied to every search request when quality improvement such as query expansion is needed. In the case a query does not have a sufficient amount of results this filter will be used to determine whether or not to enable the query expansion flow. The original filter will still be used for the query expanded search. This field is strongly recommended to achieve high search quality. For more information about filter syntax, see SearchRequest.filter. |
| `conversationalSearchSpec` | GoogleCloudRetailV2betaSearchRequestConversationalSearchSpec | Optional. This field specifies all conversational related parameters addition to traditional retail search. |
| `dynamicFacetSpec` | GoogleCloudRetailV2betaSearchRequestDynamicFacetSpec | Deprecated. Refer to https://cloud.google.com/retail/docs/configs#dynamic to enable dynamic facets. Do not set this field. The specification for dynamically generated facets. Notice that only textual facets can be dynamically generated. |
| `entity` | string | The entity for customers that may run multiple different entities, domains, sites or regions, for example, `Google US`, `Google Ads`, `Waymo`, `google.com`, `youtube.com`, etc. If this is set, it should be exactly matched with UserEvent.entity to get search results boosted by entity. |
| `facetSpecs` | `array<GoogleCloudRetailV2betaSearchRequestFacetSpec>` | Facet specifications for faceted search. If empty, no facets are returned. A maximum of 200 values are allowed. Otherwise, an INVALID_ARGUMENT error is returned. |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the products being filtered. Filter expression is case-sensitive. For more information, see Filter (https://cloud.google.com/retail/docs/filter-and-order#filter). If this field is unrecognizable, an INVALID_ARGUMENT is returned. |
| `labels` | `map<string, string>` | The labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. For more information, see Requirements for labels (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) in the Resource Manager documentation. |
| `languageCode` | string | Optional. The BCP-47 language code, such as "en-US" or "sr-Latn" list (https://www.unicode.org/cldr/charts/46/summary/root.html). For more information, see Standardized codes (https://google.aip.dev/143). This field helps to better interpret the query. If a value isn't specified, the query language code is automatically detected, which may not be accurate. |
| `offset` | integer (int32) | A 0-indexed integer that specifies the current offset (that is, starting result location, amongst the Products deemed by the API as relevant) in search results. This field is only considered if page_token is unset. If this field is negative, an INVALID_ARGUMENT is returned. |
| `orderBy` | string | The order in which products are returned. Products can be ordered by a field in an Product object. Leave it unset if ordered by relevance. OrderBy expression is case-sensitive. For more information, see Order (https://cloud.google.com/retail/docs/filter-and-order#order). If this field is unrecognizable, an INVALID_ARGUMENT is returned. |
| `pageCategories` | `array<string>` | Optional. The categories associated with a category page. Must be set for category navigation queries to achieve good search quality. The format should be the same as UserEvent.page_categories; To represent the full path of category, use '>' sign, with one space on each side, to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). Category pages include special pages such as sales or promotions. For instance, a special sale page may have the category hierarchy: "pageCategories" : \["Sales > 2017 Black Friday Deals"\]. |
| `pageSize` | integer (int32) | Maximum number of Products to return. If unspecified, defaults to a reasonable value. The maximum allowed value is 120. Values above 120 will be coerced to 120. If this field is negative, an INVALID_ARGUMENT is returned. |
| `pageToken` | string | A page token SearchResponse.next_page_token, received from a previous SearchService.Search call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to SearchService.Search must match the call that provided the page token. Otherwise, an INVALID_ARGUMENT error is returned. |
| `personalizationSpec` | GoogleCloudRetailV2betaSearchRequestPersonalizationSpec | The specification for personalization. Notice that if both ServingConfig.personalization_spec and SearchRequest.personalization_spec are set. SearchRequest.personalization_spec will override ServingConfig.personalization_spec. |
| `placeId` | string | Optional. An id corresponding to a place, such as a store id or region id. When specified, we use the price from the local inventory with the matching product's LocalInventory.place_id for revenue optimization. Note, the currency of the local inventory's price must match the currency of the product's price. |
| `query` | string | Raw search query. If this field is empty, the request is considered a category browsing request and returned results are based on filter and page_categories. |
| `queryExpansionSpec` | GoogleCloudRetailV2betaSearchRequestQueryExpansionSpec | The query expansion specification that specifies the conditions under which query expansion occurs. For more information, see Query expansion (https://cloud.google.com/retail/docs/result-size#query_expansion). |
| `regionCode` | string | Optional. The Unicode country/region code (CLDR) of a location, such as "US" and "419" list (https://www.unicode.org/cldr/charts/46/supplemental/territory_information.html). For more information, see Standardized codes (https://google.aip.dev/143). If set, then results will be boosted based on the region_code provided. |
| `searchMode` | string enum | The search mode of the search request. If not specified, a single search request triggers both product search and faceted search. Values: `SEARCH_MODE_UNSPECIFIED`, `PRODUCT_SEARCH_ONLY`, `FACETED_SEARCH_ONLY`. |
| `spellCorrectionSpec` | GoogleCloudRetailV2betaSearchRequestSpellCorrectionSpec | The spell correction specification that specifies the mode under which spell correction will take effect. |
| `tileNavigationSpec` | GoogleCloudRetailV2betaSearchRequestTileNavigationSpec | Optional. This field specifies tile navigation related parameters. |
| `userAttributes` | `map<string, GoogleCloudRetailV2betaStringList>` | Optional. The user attributes that could be used for personalization of search results. \* Populate at most 100 key-value pairs per query. \* Only supports string keys and repeated string values. \* Duplicate keys are not allowed within a single query. Example: user_attributes: \[ { key: "pets" value { values: "dog" values: "cat" } }, { key: "state" value { values: "CA" } } \] |
| `userInfo` | GoogleCloudRetailV2betaUserInfo | User information. |
| `variantRollupKeys` | `array<string>` | The keys to fetch and rollup the matching variant Products attributes, FulfillmentInfo or LocalInventorys attributes. The attributes from all the matching variant Products or LocalInventorys are merged and de-duplicated. Notice that rollup attributes will lead to extra query latency. Maximum number of keys is 30. For FulfillmentInfo, a fulfillment type and a fulfillment ID must be provided in the format of "fulfillmentType.fulfillmentId". E.g., in "pickupInStore.store123", "pickupInStore" is fulfillment type and "store123" is the store ID. Supported keys are: \* colorFamilies \* price \* originalPrice \* discount \* variantId \* inventory(place_id,price) \* inventory(place_id,original_price) \* inventory(place_id,attributes.key), where key is any key in the Product.local_inventories.attributes map. \* attributes.key, where key is any key in the Product.attributes map. \* pickupInStore.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "pickup-in-store". \* shipToStore.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "ship-to-store". \* sameDayDelivery.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "same-day-delivery". \* nextDayDelivery.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "next-day-delivery". \* customFulfillment1.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "custom-type-1". \* customFulfillment2.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "custom-type-2". \* customFulfillment3.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "custom-type-3". \* customFulfillment4.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "custom-type-4". \* customFulfillment5.id, where id is any FulfillmentInfo.place_ids for FulfillmentInfo.type "custom-type-5". If this field is set to an invalid value other than these, an INVALID_ARGUMENT error is returned. |
| `visitorId` | string | Required. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This should be the same identifier as UserEvent.visitor_id. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2betaSearchRequestBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `conditionBoostSpecs` | `array<GoogleCloudRetailV2betaSearchRequestBoostSpecConditionBoostSpec>` | Condition boost specifications. If a product matches multiple conditions in the specifications, boost scores from these specifications are all applied and combined in a non-linear way. Maximum number of specifications is 20. |
| `skipBoostSpecValidation` | boolean | Whether to skip boostspec validation. If this field is set to true, invalid BoostSpec.condition_boost_specs will be ignored and valid BoostSpec.condition_boost_specs will still be applied. |

### `GoogleCloudRetailV2betaSearchRequestBoostSpecConditionBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the condition boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0. Setting to 1.0 gives the item a big promotion. However, it does not necessarily mean that the boosted item will be the top result at all times, nor that other items will be excluded. Results could still be shown even when none of them matches the condition. And results that are significantly more relevant to the search query can still trump your heavily favored but irrelevant items. Setting to -1.0 gives the item a big demotion. However, results that are deeply relevant might still be shown. The item will have an upstream battle to get a fairly high ranking, but it is not blocked out completely. Setting to 0.0 means no boost applied. The boosting condition is ignored. |
| `condition` | string | An expression which specifies a boost condition. The syntax and supported fields are the same as a filter expression. See SearchRequest.filter for detail syntax and limitations. Examples: \* To boost products with product ID "product_1" or "product_2", and color "Red" or "Blue": \* (id: ANY("product_1", "product_2")) AND (colorFamilies: ANY("Red","Blue")) |

### `GoogleCloudRetailV2betaSearchRequestConversationalSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `conversationId` | string | This field specifies the conversation id, which maintains the state of the conversation between client side and server side. Use the value from the previous SearchResponse.ConversationalSearchResult.conversation_id. For the initial request, this should be empty. |
| `followupConversationRequested` | boolean | This field specifies whether the customer would like to do conversational search. If this field is set to true, conversational related extra information will be returned from server side, including follow-up question, answer options, etc. |
| `userAnswer` | GoogleCloudRetailV2betaSearchRequestConversationalSearchSpecUserAnswer | This field specifies the current user answer during the conversational search. This can be either user selected from suggested answers or user input plain text. |

### `GoogleCloudRetailV2betaSearchRequestConversationalSearchSpecUserAnswer` fields

| Field | Type | Description |
|---|---|---|
| `selectedAnswer` | GoogleCloudRetailV2betaSearchRequestConversationalSearchSpecUserAnswerSelectedAnswer | This field specifies the selected attributes during the conversational search. This should be a subset of SearchResponse.ConversationalSearchResult.suggested_answers. |
| `textAnswer` | string | This field specifies the incremental input text from the user during the conversational search. |

### `GoogleCloudRetailV2betaSearchRequestConversationalSearchSpecUserAnswerSelectedAnswer` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2betaProductAttributeValue | This field specifies the selected answer which is a attribute key-value. |
| `productAttributeValues` | `array<GoogleCloudRetailV2betaProductAttributeValue>` | This field is deprecated and should not be set. |

### `GoogleCloudRetailV2betaSearchRequestDynamicFacetSpec` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Mode of the DynamicFacet feature. Defaults to Mode.DISABLED if it's unset. Values: `MODE_UNSPECIFIED`, `DISABLED`, `ENABLED`. |

### `GoogleCloudRetailV2betaSearchRequestFacetSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableDynamicPosition` | boolean | Enables dynamic position for this facet. If set to true, the position of this facet among all facets in the response is determined by Google Retail Search. It is ordered together with dynamic facets if dynamic facets is enabled. If set to false, the position of this facet in the response is the same as in the request, and it is ranked before the facets with dynamic position enable and all dynamic facets. For example, you may always want to have rating facet returned in the response, but it's not necessarily to always display the rating facet at the top. In that case, you can set enable_dynamic_position to true so that the position of rating facet in response is determined by Google Retail Search. Another example, assuming you have the following facets in the request: \* "rating", enable_dynamic_position = true \* "price", enable_dynamic_position = false \* "brands", enable_dynamic_position = false And also you have a dynamic facets enable, which generates a facet "gender". Then, the final order of the facets in the response can be ("price", "brands", "rating", "gender") or ("price", "brands", "gender", "rating") depends on how Google Retail Search orders "gender" and "rating" facets. However, notice that "price" and "brands" are always ranked at first and second position because their enable_dynamic_position values are false. |
| `excludedFilterKeys` | `array<string>` | List of keys to exclude when faceting. By default, FacetKey.key is not excluded from the filter unless it is listed in this field. Listing a facet key in this field allows its values to appear as facet results, even when they are filtered out of search results. Using this field does not affect what search results are returned. For example, suppose there are 100 products with the color facet "Red" and 200 products with the color facet "Blue". A query containing the filter "colorFamilies:ANY("Red")" and having "colorFamilies" as FacetKey.key would by default return only "Red" products in the search results, and also return "Red" with count 100 as the only color facet. Although there are also blue products available, "Blue" would not be shown as an available facet value. If "colorFamilies" is listed in "excludedFilterKeys", then the query returns the facet values "Red" with count 100 and "Blue" with count 200, because the "colorFamilies" key is now excluded from the filter. Because this field doesn't affect search results, the search results are still correctly filtered to return only "Red" products. A maximum of 100 values are allowed. Otherwise, an INVALID_ARGUMENT error is returned. |
| `facetKey` | GoogleCloudRetailV2betaSearchRequestFacetSpecFacetKey | Required. The facet key specification. |
| `limit` | integer (int32) | Maximum of facet values that should be returned for this facet. If unspecified, defaults to 50. The maximum allowed value is 300. Values above 300 will be coerced to 300. If this field is negative, an INVALID_ARGUMENT is returned. |

### `GoogleCloudRetailV2betaSearchRequestFacetSpecFacetKey` fields

| Field | Type | Description |
|---|---|---|
| `caseInsensitive` | boolean | True to make facet keys case insensitive when getting faceting values with prefixes or contains; false otherwise. |
| `contains` | `array<string>` | Only get facet values that contains the given strings. For example, suppose "categories" has three values "Women > Shoe", "Women > Dress" and "Men > Shoe". If set "contains" to "Shoe", the "categories" facet gives only "Women > Shoe" and "Men > Shoe". Only supported on textual fields. Maximum is 10. |
| `intervals` | `array<GoogleCloudRetailV2betaInterval>` | Set only if values should be bucketized into intervals. Must be set for facets with numerical values. Must not be set for facet with text values. Maximum number of intervals is 40. For all numerical facet keys that appear in the list of products from the catalog, the percentiles 0, 10, 30, 50, 70, 90, and 100 are computed from their distribution weekly. If the model assigns a high score to a numerical facet key and its intervals are not specified in the search request, these percentiles become the bounds for its intervals and are returned in the response. If the facet key intervals are specified in the request, then the specified intervals are returned instead. |
| `key` | string | Required. Supported textual and numerical facet keys in Product object, over which the facet values are computed. Facet key is case-sensitive. Allowed facet keys when FacetKey.query is not specified: \* textual_field = \* "brands" \* "categories" \* "genders" \* "ageGroups" \* "availability" \* "colorFamilies" \* "colors" \* "sizes" \* "materials" \* "patterns" \* "conditions" \* "attributes.key" \* "pickupInStore" \* "shipToStore" \* "sameDayDelivery" \* "nextDayDelivery" \* "customFulfillment1" \* "customFulfillment2" \* "customFulfillment3" \* "customFulfillment4" \* "customFulfillment5" \* "inventory(place_id,attributes.key)" \* numerical_field = \* "price" \* "discount" \* "rating" \* "ratingCount" \* "attributes.key" \* "inventory(place_id,price)" \* "inventory(place_id,original_price)" \* "inventory(place_id,attributes.key)" |
| `orderBy` | string | The order in which SearchResponse.Facet.values are returned. Allowed values are: \* "count desc", which means order by SearchResponse.Facet.values.count descending. \* "value desc", which means order by SearchResponse.Facet.values.value descending. Only applies to textual facets. If not set, textual values are sorted in natural order (https://en.wikipedia.org/wiki/Natural_sort_order); numerical intervals are sorted in the order given by FacetSpec.FacetKey.intervals; FulfillmentInfo.place_ids are sorted in the order given by FacetSpec.FacetKey.restricted_values. |
| `prefixes` | `array<string>` | Only get facet values that start with the given string prefix. For example, suppose "categories" has three values "Women > Shoe", "Women > Dress" and "Men > Shoe". If set "prefixes" to "Women", the "categories" facet gives only "Women > Shoe" and "Women > Dress". Only supported on textual fields. Maximum is 10. |
| `query` | string | The query that is used to compute facet for the given facet key. When provided, it overrides the default behavior of facet computation. The query syntax is the same as a filter expression. See SearchRequest.filter for detail syntax and limitations. Notice that there is no limitation on FacetKey.key when query is specified. In the response, SearchResponse.Facet.values.value is always "1" and SearchResponse.Facet.values.count is the number of results that match the query. For example, you can set a customized facet for "shipToStore", where FacetKey.key is "customizedShipToStore", and FacetKey.query is "availability: ANY(\\"IN_STOCK\\") AND shipToStore: ANY(\\"123\\")". Then the facet counts the products that are both in stock and ship to store "123". |
| `restrictedValues` | `array<string>` | Only get facet for the given restricted values. For example, when using "pickupInStore" as key and set restricted values to \["store123", "store456"\], only facets for "store123" and "store456" are returned. Only supported on predefined textual fields, custom textual attributes and fulfillments. Maximum is 20. Must be set for the fulfillment facet keys: \* pickupInStore \* shipToStore \* sameDayDelivery \* nextDayDelivery \* customFulfillment1 \* customFulfillment2 \* customFulfillment3 \* customFulfillment4 \* customFulfillment5 |
| `returnMinMax` | boolean | Returns the min and max value for each numerical facet intervals. Ignored for textual facets. |

### `GoogleCloudRetailV2betaSearchRequestPersonalizationSpec` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Defaults to Mode.AUTO. Values: `MODE_UNSPECIFIED`, `AUTO`, `DISABLED`. |

### `GoogleCloudRetailV2betaSearchRequestQueryExpansionSpec` fields

| Field | Type | Description |
|---|---|---|
| `condition` | string enum | The condition under which query expansion should occur. Default to Condition.DISABLED. Values: `CONDITION_UNSPECIFIED`, `DISABLED`, `AUTO`. |
| `pinUnexpandedResults` | boolean | Whether to pin unexpanded results. The default value is false. If this field is set to true, unexpanded products are always at the top of the search results, followed by the expanded results. |

### `GoogleCloudRetailV2betaSearchRequestSpellCorrectionSpec` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | The mode under which spell correction should take effect to replace the original search query. Default to Mode.AUTO. Values: `MODE_UNSPECIFIED`, `SUGGESTION_ONLY`, `AUTO`. |

### `GoogleCloudRetailV2betaSearchRequestTileNavigationSpec` fields

| Field | Type | Description |
|---|---|---|
| `appliedTiles` | `array<GoogleCloudRetailV2betaTile>` | This optional field specifies the tiles which are already clicked in client side. While the feature works without this field set, particularly for an initial query, it is highly recommended to set this field because it can improve the quality of the search response and removes possible duplicate tiles. NOTE: This field is not being used for filtering search products. Client side should also put all the applied tiles in SearchRequest.filter. |
| `tileNavigationRequested` | boolean | This field specifies whether the customer would like to request tile navigation. |

### `GoogleCloudRetailV2betaSearchResponse` fields

| Field | Type | Description |
|---|---|---|
| `appliedControls` | `array<string>` | The fully qualified resource name of applied controls (https://cloud.google.com/retail/docs/serving-control-rules). |
| `attributionToken` | string | A unique search token. This should be included in the UserEvent logs resulting from this search, which enables accurate attribution of search model performance. |
| `conversationalSearchResult` | GoogleCloudRetailV2betaSearchResponseConversationalSearchResult | This field specifies all related information that is needed on client side for UI rendering of conversational retail search. |
| `correctedQuery` | string | Contains the spell corrected query, if found. The search results are based on corrected_query by default. However, if SearchRequest.SpellCorrectionSpec.mode is set to SearchRequest.SpellCorrectionSpec.Mode.SUGGESTION_ONLY, the original query is used for search. |
| `experimentInfo` | `array<GoogleCloudRetailV2betaExperimentInfo>` | Metadata related to A/B testing experiment associated with this response. Only exists when an experiment is triggered. |
| `facets` | `array<GoogleCloudRetailV2betaSearchResponseFacet>` | Results of facets requested by user. |
| `invalidConditionBoostSpecs` | `array<GoogleCloudRetailV2betaSearchRequestBoostSpecConditionBoostSpec>` | The invalid SearchRequest.BoostSpec.condition_boost_specs that are not applied during serving. |
| `nextPageToken` | string | A token that can be sent as SearchRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name). |
| `pinControlMetadata` | GoogleCloudRetailV2betaPinControlMetadata | Metadata for pin controls which were applicable to the request. This contains two map fields, one for all matched pins and one for pins which were matched but not applied. The two maps are keyed by pin position, and the values are the product ids which were matched to that pin. |
| `queryExpansionInfo` | GoogleCloudRetailV2betaSearchResponseQueryExpansionInfo | Query expansion information for the returned results. |
| `redirectUri` | string | The URI of a customer-defined redirect page. If redirect action is triggered, no search is performed, and only redirect_uri and attribution_token are set in the response. |
| `results` | `array<GoogleCloudRetailV2betaSearchResponseSearchResult>` | A list of matched items. The order represents the ranking. |
| `tileNavigationResult` | GoogleCloudRetailV2betaSearchResponseTileNavigationResult | This field specifies all related information for tile navigation that will be used in client side. |
| `totalSize` | integer (int32) | The estimated total count of matched items irrespective of pagination. The count of results returned by pagination may be less than the total_size that matches. |

### `GoogleCloudRetailV2betaSearchResponseConversationalSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `additionalFilter` | GoogleCloudRetailV2betaSearchResponseConversationalSearchResultAdditionalFilter | This is the incremental additional filters implied from the current user answer. User should add the suggested addition filters to the previous SearchRequest.filter, and use the merged filter in the follow up search request. |
| `additionalFilters` | `array<GoogleCloudRetailV2betaSearchResponseConversationalSearchResultAdditionalFilter>` | This field is deprecated but will be kept for backward compatibility. There is expected to have only one additional filter and the value will be the same to the same as field `additional_filter`. |
| `conversationId` | string | Conversation UUID. This field will be stored in client side storage to maintain the conversation session with server and will be used for next search request's SearchRequest.ConversationalSearchSpec.conversation_id to restore conversation state in server. |
| `followupQuestion` | string | The follow-up question. e.g., `What is the color?` |
| `refinedQuery` | string | The current refined query for the conversational search. This field will be used in customer UI that the query in the search bar should be replaced with the refined query. For example, if SearchRequest.query is `dress` and next SearchRequest.ConversationalSearchSpec.UserAnswer.text_answer is `red color`, which does not match any product attribute value filters, the refined query will be `dress, red color`. |
| `suggestedAnswers` | `array<GoogleCloudRetailV2betaSearchResponseConversationalSearchResultSuggestedAnswer>` | The answer options provided to client for the follow-up question. |

### `GoogleCloudRetailV2betaSearchResponseConversationalSearchResultAdditionalFilter` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2betaProductAttributeValue | Product attribute value, including an attribute key and an attribute value. Other types can be added here in the future. |

### `GoogleCloudRetailV2betaSearchResponseConversationalSearchResultSuggestedAnswer` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeValue` | GoogleCloudRetailV2betaProductAttributeValue | Product attribute value, including an attribute key and an attribute value. Other types can be added here in the future. |

### `GoogleCloudRetailV2betaSearchResponseFacet` fields

| Field | Type | Description |
|---|---|---|
| `dynamicFacet` | boolean | Whether the facet is dynamically generated. |
| `key` | string | The key for this facet. E.g., "colorFamilies" or "price" or "attributes.attr1". |
| `values` | `array<GoogleCloudRetailV2betaSearchResponseFacetFacetValue>` | The facet values for this field. |

### `GoogleCloudRetailV2betaSearchResponseFacetFacetValue` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Number of items that have this facet value. |
| `interval` | GoogleCloudRetailV2betaInterval | Interval value for a facet, such as \[10, 20) for facet "price". |
| `maxValue` | number (double) | The maximum value in the FacetValue.interval. Only supported on numerical facets and returned if SearchRequest.FacetSpec.FacetKey.return_min_max is true. |
| `minValue` | number (double) | The minimum value in the FacetValue.interval. Only supported on numerical facets and returned if SearchRequest.FacetSpec.FacetKey.return_min_max is true. |
| `value` | string | Text value of a facet, such as "Black" for facet "colorFamilies". |

### `GoogleCloudRetailV2betaSearchResponseQueryExpansionInfo` fields

| Field | Type | Description |
|---|---|---|
| `expandedQuery` | boolean | Bool describing whether query expansion has occurred. |
| `pinnedResultCount` | string (int64) | Number of pinned results. This field will only be set when expansion happens and SearchRequest.QueryExpansionSpec.pin_unexpanded_results is set to true. |

### `GoogleCloudRetailV2betaSearchResponseSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Product.id of the searched Product. |
| `matchingVariantCount` | integer (int32) | The count of matched variant Products. |
| `matchingVariantFields` | `map<string, string (google-fieldmask)>` | If a variant Product matches the search query, this map indicates which Product fields are matched. The key is the Product.name, the value is a field mask of the matched Product fields. If matched attributes cannot be determined, this map will be empty. For example, a key "sku1" with field mask "products.color_info" indicates there is a match between "sku1" ColorInfo and the query. |
| `modelScores` | `map<string, GoogleCloudRetailV2betaDoubleList>` | Google provided available scores. |
| `personalLabels` | `array<string>` | Specifies previous events related to this product for this user based on UserEvent with same SearchRequest.visitor_id or UserInfo.user_id. This is set only when SearchRequest.PersonalizationSpec.mode is SearchRequest.PersonalizationSpec.Mode.AUTO. Possible values: \* `purchased`: Indicates that this product has been purchased before. |
| `product` | GoogleCloudRetailV2betaProduct | The product data snippet in the search response. Only Product.name is guaranteed to be populated. Product.variants contains the product variants that match the search query. If there are multiple product variants matching the query, top 5 most relevant product variants are returned and ordered by relevancy. If relevancy can be deternmined, use matching_variant_fields to look up matched product variants fields. If relevancy cannot be determined, e.g. when searching "shoe" all products in a shoe product can be a match, 5 product variants are returned but order is meaningless. |
| `variantRollupValues` | `map<string, any>` | The rollup matching variant Product attributes. The key is one of the SearchRequest.variant_rollup_keys. The values are the merged and de-duplicated Product attributes. Notice that the rollup values are respect filter. For example, when filtering by "colorFamilies:ANY(\\"red\\")" and rollup "colorFamilies", only "red" is returned. For textual and numerical attributes, the rollup values is a list of string or double values with type google.protobuf.ListValue. For example, if there are two variants with colors "red" and "blue", the rollup values are { key: "colorFamilies" value { list_value { values { string_value: "red" } values { string_value: "blue" } } } } For FulfillmentInfo, the rollup values is a double value with type google.protobuf.Value. For example, `{key: "pickupInStore.store1" value { number_value: 10 }}` means a there are 10 variants in this product are available in the store "store1". |

### `GoogleCloudRetailV2betaSearchResponseTileNavigationResult` fields

| Field | Type | Description |
|---|---|---|
| `tiles` | `array<GoogleCloudRetailV2betaTile>` | The current tiles that are used for tile navigation, sorted by engagement. |

### `GoogleCloudRetailV2betaServingConfig` fields

| Field | Type | Description |
|---|---|---|
| `boostControlIds` | `array<string>` | Condition boost specifications. If a product matches multiple conditions in the specifications, boost scores from these specifications are all applied and combined in a non-linear way. Maximum number of specifications is 100. Notice that if both ServingConfig.boost_control_ids and SearchRequest.boost_spec are set, the boost conditions from both places are evaluated. If a search request matches multiple boost conditions, the final boost score is equal to the sum of the boost scores from all matched boost conditions. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `displayName` | string | Required. The human readable serving config display name. Used in Retail UI. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `diversityLevel` | string | How much diversity to use in recommendation model results e.g. `medium-diversity` or `high-diversity`. Currently supported values: \* `no-diversity` \* `low-diversity` \* `medium-diversity` \* `high-diversity` \* `auto-diversity` If not specified, we choose default based on recommendation model type. Default value: `no-diversity`. Can only be set if solution_types is SOLUTION_TYPE_RECOMMENDATION. |
| `diversityType` | string enum | What kind of diversity to use - data driven or rule based. If unset, the server behavior defaults to RULE_BASED_DIVERSITY. Values: `DIVERSITY_TYPE_UNSPECIFIED`, `RULE_BASED_DIVERSITY`, `DATA_DRIVEN_DIVERSITY`. |
| `doNotAssociateControlIds` | `array<string>` | Condition do not associate specifications. If multiple do not associate conditions match, all matching do not associate controls in the list will execute. - Order does not matter. - Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `dynamicFacetSpec` | GoogleCloudRetailV2betaSearchRequestDynamicFacetSpec | The specification for dynamically generated facets. Notice that only textual facets can be dynamically generated. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `enableCategoryFilterLevel` | string | Whether to add additional category filters on the `similar-items` model. If not specified, we enable it by default. Allowed values are: \* `no-category-match`: No additional filtering of original results from the model and the customer's filters. \* `relaxed-category-match`: Only keep results with categories that match at least one item categories in the PredictRequests's context item. \* If customer also sends filters in the PredictRequest, then the results will satisfy both conditions (user given and category match). Can only be set if solution_types is SOLUTION_TYPE_RECOMMENDATION. |
| `facetControlIds` | `array<string>` | Facet specifications for faceted search. If empty, no facets are returned. The ids refer to the ids of Control resources with only the Facet control set. These controls are assumed to be in the same Catalog as the ServingConfig. A maximum of 100 values are allowed. Otherwise, an INVALID_ARGUMENT error is returned. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `filterControlIds` | `array<string>` | Condition filter specifications. If a product matches multiple conditions in the specifications, filters from these specifications are all applied and combined via the AND operator. Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `ignoreControlIds` | `array<string>` | Condition ignore specifications. If multiple ignore conditions match, all matching ignore controls in the list will execute. - Order does not matter. - Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `ignoreRecsDenylist` | boolean | When the flag is enabled, the products in the denylist will not be filtered out in the recommendation filtering results. |
| `modelId` | string | The id of the model in the same Catalog to use at serving time. Currently only RecommendationModels are supported: https://cloud.google.com/retail/recommendations-ai/docs/create-models Can be changed but only to a compatible model (e.g. others-you-may-like CTR to others-you-may-like CVR). Required when solution_types is SOLUTION_TYPE_RECOMMENDATION. |
| `name` | string | Immutable. Fully qualified name `projects/*/locations/global/catalogs/*/servingConfig/*` |
| `onewaySynonymsControlIds` | `array<string>` | Condition oneway synonyms specifications. If multiple oneway synonyms conditions match, all matching oneway synonyms controls in the list will execute. Order of controls in the list will not matter. Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `personalizationSpec` | GoogleCloudRetailV2betaSearchRequestPersonalizationSpec | The specification for personalization spec. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. Notice that if both ServingConfig.personalization_spec and SearchRequest.personalization_spec are set. SearchRequest.personalization_spec will override ServingConfig.personalization_spec. |
| `priceRerankingLevel` | string | How much price ranking we want in serving results. Price reranking causes product items with a similar recommendation probability to be ordered by price, with the highest-priced items first. This setting could result in a decrease in click-through and conversion rates. Allowed values are: \* `no-price-reranking` \* `low-price-reranking` \* `medium-price-reranking` \* `high-price-reranking` If not specified, we choose default based on model type. Default value: `no-price-reranking`. Can only be set if solution_types is SOLUTION_TYPE_RECOMMENDATION. |
| `redirectControlIds` | `array<string>` | Condition redirect specifications. Only the first triggered redirect action is applied, even if multiple apply. Maximum number of specifications is 1000. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `replacementControlIds` | `array<string>` | Condition replacement specifications. - Applied according to the order in the list. - A previously replaced term can not be re-replaced. - Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |
| `solutionTypes` | `array<string enum>` | Required. Immutable. Specifies the solution types that a serving config can be associated with. Currently we support setting only one type of solution. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`. |
| `twowaySynonymsControlIds` | `array<string>` | Condition synonyms specifications. If multiple syonyms conditions match, all matching synonyms control in the list will execute. Order of controls in the list will not matter. Maximum number of specifications is 100. Can only be set if solution_types is SOLUTION_TYPE_SEARCH. |

### `GoogleCloudRetailV2betaSetDefaultBranchRequest` fields

| Field | Type | Description |
|---|---|---|
| `branchId` | string | The final component of the resource name of a branch. This field must be one of "0", "1" or "2". Otherwise, an INVALID_ARGUMENT error is returned. If there are no sufficient active products in the targeted branch and force is not set, a FAILED_PRECONDITION error is returned. |
| `force` | boolean | If set to true, it permits switching to a branch with branch_id even if it has no sufficient active products. |
| `note` | string | Some note on this request, this can be retrieved by CatalogService.GetDefaultBranch before next valid default branch set occurs. This field must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleCloudRetailV2betaSetInventoryRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowMissing` | boolean | If set to true, and the Product with name Product.name is not found, the inventory update will still be processed and retained for at most 1 day until the Product is created. If set to false, a NOT_FOUND error is returned if the Product is not found. |
| `inventory` | GoogleCloudRetailV2betaProduct | Required. The inventory information to update. The allowable fields to update are: \* Product.price_info \* Product.availability \* Product.available_quantity \* Product.fulfillment_info The updated inventory fields must be specified in SetInventoryRequest.set_mask. If SetInventoryRequest.inventory.name is empty or invalid, an INVALID_ARGUMENT error is returned. If the caller does not have permission to update the Product named in Product.name, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the Product to update does not have existing inventory information, the provided inventory information will be inserted. If the Product to update has existing inventory information, the provided inventory information will be merged while respecting the last update time for each inventory field, using the provided or default value for SetInventoryRequest.set_time. The caller can replace place IDs for a subset of fulfillment types in the following ways: \* Adds "fulfillment_info" in SetInventoryRequest.set_mask \* Specifies only the desired fulfillment types and corresponding place IDs to update in SetInventoryRequest.inventory.fulfillment_info The caller can clear all place IDs from a subset of fulfillment types in the following ways: \* Adds "fulfillment_info" in SetInventoryRequest.set_mask \* Specifies only the desired fulfillment types to clear in SetInventoryRequest.inventory.fulfillment_info \* Checks that only the desired fulfillment info types have empty SetInventoryRequest.inventory.fulfillment_info.place_ids The last update time is recorded for the following inventory fields: \* Product.price_info \* Product.availability \* Product.available_quantity \* Product.fulfillment_info If a full overwrite of inventory information while ignoring timestamps is needed, ProductService.UpdateProduct should be invoked instead. |
| `setMask` | string (google-fieldmask) | Indicates which inventory fields in the provided Product to update. At least one field must be provided. If an unsupported or unknown field is provided, an INVALID_ARGUMENT error is returned and the entire update will be ignored. |
| `setTime` | string (google-datetime) | The time when the request is issued, used to prevent out-of-order updates on inventory fields with the last update time recorded. If not provided, the internal system time will be used. |

### `GoogleCloudRetailV2betaStringList` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | String values. |

### `GoogleCloudRetailV2betaTile` fields

| Field | Type | Description |
|---|---|---|
| `productAttributeInterval` | GoogleCloudRetailV2betaProductAttributeInterval | The product attribute key-numeric interval. |
| `productAttributeValue` | GoogleCloudRetailV2betaProductAttributeValue | The product attribute key-value. |
| `representativeProductId` | string | The representative product id for this tile. |

### `GoogleCloudRetailV2betaTuneModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | The resource name of the model that this tune applies to. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` |

### `GoogleCloudRetailV2betaUpdateGenerativeQuestionConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `generativeQuestionConfig` | GoogleCloudRetailV2betaGenerativeQuestionConfig | Required. The question to update. |
| `updateMask` | string (google-fieldmask) | Optional. Indicates which fields in the provided GenerativeQuestionConfig to update. The following are NOT supported: \* GenerativeQuestionConfig.frequency If not set or empty, all supported fields are updated. |

### `GoogleCloudRetailV2betaUserEvent` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudRetailV2betaCustomAttribute>` | Extra user event features to include in the recommendation model. If you provide custom attributes for ingested user events, also include them in the user events that you associate with prediction requests. Custom attribute formatting must be consistent between imported events and events provided with prediction requests. This lets the AI Commerce Search API use those custom attributes when training models and serving predictions, which helps improve recommendation quality. This field needs to pass all below criteria, otherwise an INVALID_ARGUMENT error is returned: \* The key must be a UTF-8 encoded string with a length limit of 5,000 characters. \* For text attributes, at most 400 values are allowed. Empty values are not allowed. Each value must be a UTF-8 encoded string with a length limit of 256 characters. \* For number attributes, at most 400 values are allowed. For product recommendations, an example of extra user information is traffic_channel, which is how a user arrives at the site. Users can arrive at the site by coming to the site directly, coming through Google search, or in other ways. |
| `attributionToken` | string | Highly recommended for user events that are the result of PredictionService.Predict. This field enables accurate attribution of recommendation model performance. The value must be a valid PredictResponse.attribution_token for user events that are the result of PredictionService.Predict. The value must be a valid SearchResponse.attribution_token for user events that are the result of SearchService.Search. This token enables us to accurately attribute page view or purchase back to the event and the particular predict response containing this clicked/purchased product. If user clicks on product K in the recommendation results, pass PredictResponse.attribution_token as a URL parameter to product K's page. When recording events on product K's page, log the PredictResponse.attribution_token to this field. |
| `cartId` | string | The ID or name of the associated shopping cart. This ID is used to associate multiple items added or present in the cart before purchase. This can only be set for `add-to-cart`, `purchase-complete`, or `shopping-cart-page-view` events. |
| `completionDetail` | GoogleCloudRetailV2betaCompletionDetail | The main auto-completion details related to the event. This field should be set for `search` event when autocomplete function is enabled and the user clicks a suggestion for search. |
| `entity` | string | The entity for customers that may run multiple different entities, domains, sites or regions, for example, `Google US`, `Google Ads`, `Waymo`, `google.com`, `youtube.com`, etc. We recommend that you set this field to get better per-entity search, completion, and prediction results. |
| `eventTime` | string (google-datetime) | Only required for UserEventService.ImportUserEvents method. Timestamp of when the user event happened. |
| `eventType` | string | Required. User event type. Allowed values are: \* `add-to-cart`: Products being added to cart. \* `remove-from-cart`: Products being removed from cart. \* `category-page-view`: Special pages such as sale or promotion pages viewed. \* `detail-page-view`: Products detail page viewed. \* `home-page-view`: Homepage viewed. \* `purchase-complete`: User finishing a purchase. \* `search`: Product search. \* `shopping-cart-page-view`: User viewing a shopping cart. |
| `experimentIds` | `array<string>` | A list of identifiers for the independent experiment groups this user event belongs to. This is used to distinguish between user events associated with different experiment setups (such as by using AI Commerce Search API, or using different recommendation models). |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the products being filtered. See SearchRequest.filter for definition and syntax. The value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `offset` | integer (int32) | An integer that specifies the current offset for pagination (the 0-indexed starting location, amongst the products deemed by the API as relevant). See SearchRequest.offset for definition. If this field is negative, an INVALID_ARGUMENT is returned. This can only be set for `search` events. Other event types should not set this field. Otherwise, an INVALID_ARGUMENT error is returned. |
| `orderBy` | string | The order in which products are returned. See SearchRequest.order_by for definition and syntax. The value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. This can only be set for `search` events. Other event types should not set this field. Otherwise, an INVALID_ARGUMENT error is returned. |
| `pageCategories` | `array<string>` | Optional. The categories associated with a category page. To represent the full path of category, use the '>' sign, with one space on each side, to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). Category pages include special pages such as sales or promotions. For instance, a special sale page may have the category hierarchy: "pageCategories" : \["Sales > 2017 Black Friday Deals"\]. Required for `category-page-view` events. At least one of search_query or page_categories is required for `search` events. Other event types should not set this field. Otherwise, an INVALID_ARGUMENT error is returned. |
| `pageViewId` | string | A unique ID of a web page view. This should be kept the same for all user events triggered from the same pageview. For example, an item detail page view could trigger multiple events as the user is browsing the page. The `pageViewId` property should be kept the same for all these events so that they can be grouped together properly. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. |
| `panels` | `array<GoogleCloudRetailV2betaPanelInfo>` | Optional. List of panels associated with this event. Used for panel-level impression data. |
| `productDetails` | `array<GoogleCloudRetailV2betaProductDetail>` | The main product details related to the event. This field is optional except for the following event types: \* `add-to-cart` \* `detail-page-view` \* `purchase-complete` In a `search` event, this field represents the products returned to the end user on the current page (the end user may have not finished browsing the whole page yet). When a new page is returned to the end user, after pagination/filtering/ordering even for the same query, a new `search` event with different product_details is desired. The end user may have not finished browsing the whole page yet. |
| `purchaseTransaction` | GoogleCloudRetailV2betaPurchaseTransaction | A transaction represents the entire purchase transaction. Required for `purchase-complete` events. Other event types should not set this field. Otherwise, an INVALID_ARGUMENT error is returned. |
| `referrerUri` | string | The referrer URL of the current page. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. |
| `searchQuery` | string | The user's search query. See SearchRequest.query for definition. The value must be a UTF-8 encoded string with a length limit of 5,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. At least one of search_query or page_categories is required for `search` events. Other event types should not set this field. Otherwise, an INVALID_ARGUMENT error is returned. |
| `sessionId` | string | A unique identifier for tracking a visitor session with a length limit of 128 bytes. A session is an aggregation of an end user behavior in a time span. A general guideline to populate the session_id: 1. If user has no activity for 30 min, a new session_id should be assigned. 2. The session_id should be unique across users, suggest use uuid or add visitor_id as prefix. |
| `uri` | string | Complete URL (window.location.href) of the user's current page. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. Maximum length 5,000 characters. |
| `userInfo` | GoogleCloudRetailV2betaUserInfo | User information. |
| `visitorId` | string | Required. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor log in/out of the website. Don't set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. The field should not contain PII or user-data. We recommend to use Google Analytics Client ID (https://developers.google.com/analytics/devguides/collection/analyticsjs/field-reference#clientId) for this field. |

### `GoogleCloudRetailV2betaUserEventImportSummary` fields

| Field | Type | Description |
|---|---|---|
| `joinedEventsCount` | string (int64) | Count of user events imported with complete existing catalog information. |
| `unjoinedEventsCount` | string (int64) | Count of user events imported, but with catalog information not found in the imported catalog. |

### `GoogleCloudRetailV2betaUserEventInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `userEvents` | `array<GoogleCloudRetailV2betaUserEvent>` | Required. A list of user events to import. Recommended max of 10k items. |

### `GoogleCloudRetailV2betaUserEventInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySource` | GoogleCloudRetailV2betaBigQuerySource | Required. BigQuery input source. |
| `gcsSource` | GoogleCloudRetailV2betaGcsSource | Required. Google Cloud Storage location for the input content. |
| `userEventInlineSource` | GoogleCloudRetailV2betaUserEventInlineSource | Required. The Inline source for the input content for UserEvents. |

### `GoogleCloudRetailV2betaUserInfo` fields

| Field | Type | Description |
|---|---|---|
| `directUserRequest` | boolean | True if the request is made directly from the end user, in which case the ip_address and user_agent can be populated from the HTTP request. This flag should be set only if the API request is made directly from the end user such as a mobile app (and not if a gateway or a server is processing and pushing the user events). This should not be set when using the JavaScript tag in UserEventService.CollectUserEvent. |
| `ipAddress` | string | The end user's IP address. This field is used to extract location information for personalization. This field must be either an IPv4 address (e.g. "104.133.9.80") or an IPv6 address (e.g. "2001:0db8:85a3:0000:0000:8a2e:0370:7334"). Otherwise, an INVALID_ARGUMENT error is returned. This should not be set when: \* setting SearchRequest.user_info. \* using the JavaScript tag in UserEventService.CollectUserEvent or if direct_user_request is set. |
| `userAgent` | string | User agent as included in the HTTP header. The field must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an INVALID_ARGUMENT error is returned. This should not be set when using the client side event reporting with GTM or JavaScript tag in UserEventService.CollectUserEvent or if direct_user_request is set. |
| `userId` | string | Highly recommended for logged-in users. Unique identifier for logged-in user, such as a user name. Don't set for anonymous users. Always use a hashed value for this ID. Don't set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |

### `GoogleLongrunningListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<GoogleLongrunningOperation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `GoogleLongrunningOperation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | GoogleRpcStatus | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `GoogleTypeDate` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `month` | integer (int32) | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `year` | integer (int32) | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |

## Notes

- Generated from the Discovery document(s) v2, v2beta, v2alpha of `retail` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/retail.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v2 (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/retail.v2.json, v2beta (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/retail.v2beta.json, v2alpha (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/retail.v2alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `GoogleCloudRetailV2betaListCatalogsResponse` and `GoogleCloudRetailV2betaListProductsResponse` end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudRetailV2betaSearchResponse` ends with "In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` field that the request body type of the method returning this type defines in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudRetailV2betaMerchantCenterFeedFilter.primaryFeedId` row ends with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Corrected from the official docs (the Discovery text above is verbatim): `ServingConfig.name` and the `name` parameter of `retail.projects.locations.catalogs.servingConfigs.patch` give `projects/*/locations/global/catalogs/*/servingConfig/*` (singular `servingConfig`; the proto comment in google/cloud/retail/v2/serving_config.proto at googleapis commit `97f6460` has the same text); the Discovery path pattern is `^projects/[^/]+/locations/[^/]+/catalogs/[^/]+/servingConfigs/[^/]+$` and the proto resource pattern is `projects/{project}/locations/{location}/catalogs/{catalog}/servingConfigs/{serving_config}` (plural `servingConfigs`).
- Corrected from the source proto: Discovery dropped the `<project number>` placeholder of the Retail service agent address in the `ImportProductsRequest.notificationPubsubTopic` description (v2, v2alpha and v2beta, shown as `service-@gcp-sa-retail.iam.gserviceaccount.com`); in google/cloud/retail/v2/import_config.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/retail/v2/import_config.proto; v2alpha and v2beta are the same) it is `service-<project number>@gcp-sa-retail.iam.gserviceaccount.com`.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `GoogleCloudRetailV2betaExportProductsRequest.filter` (v2beta) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2betaExportUserEventsRequest.filter` (v2beta) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2betaImportMetadata.requestId` (v2, v2beta, v2alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2betaImportProductsRequest.requestId` (v2beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has no effect."
- Deprecated: `GoogleCloudRetailV2betaMerchantCenterFeedFilter.primaryFeedId` (v2beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: use data_source_id instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `dataSourceId` (`data_source_id` in the description).
- Deprecated: `GoogleCloudRetailV2betaPredictRequest.pageToken` (v2beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2betaProduct.retrievableFields` (v2beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use the retrievable site-wide control instead."
- Deprecated: `GoogleCloudRetailV2betaSearchRequest.dynamicFacetSpec` (v2beta) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2betaSearchRequestConversationalSearchSpecUserAnswerSelectedAnswer.productAttributeValues` (v2beta) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudRetailV2betaSearchResponseConversationalSearchResult.additionalFilters` (v2beta) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Source: https://retail.googleapis.com/$discovery/rest?version=v2, https://retail.googleapis.com/$discovery/rest?version=v2beta, https://retail.googleapis.com/$discovery/rest?version=v2alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

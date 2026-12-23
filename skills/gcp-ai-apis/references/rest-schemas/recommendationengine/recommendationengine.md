---
source: https://recommendationengine.googleapis.com/$discovery/rest?version=v1beta1
---

# Recommendations AI (Beta) message schemas (recommendationengine)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/recommendationengine/`.

### `GoogleApiHttpBody`

- Message that represents an arbitrary HTTP body. It should only be used for payload formats that can't be represented as JSON, such as raw binary or an HTML page. This message can be used both in streaming and non-streaming API methods in the request as well as the response. It can be used as a top-level request field, which is convenient if one wants to extract parameters from either the URL or HTTP template into the request fields and also want access to the raw HTTP body. Example: message GetResourceRequest { // A unique request id. string request_id = 1; // The raw HTTP body is bound to this field. google.api.HttpBody http_body = 2; } service ResourceService { rpc GetResource(GetResourceRequest) returns (google.api.HttpBody); rpc UpdateResource(google.api.HttpBody) returns (google.protobuf.Empty); } Example with streaming methods: service CaldavService { rpc GetCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); rpc UpdateCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); } Use of this type only changes how the request and response bodies are handled, all other features will continue to work unchanged.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1alphaRejoinCatalogMetadata`

- Metadata for TriggerCatalogRejoin method.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecommendationengineV1alphaRejoinCatalogResponse`

- Response message for TriggerCatalogRejoin method.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha`, see Notes)

### `GoogleCloudRecommendationengineV1alphaTuningMetadata`

- Metadata associated with a tune operation.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha`, see Notes)

### `GoogleCloudRecommendationengineV1alphaTuningResponse`

- Response associated with a tune operation.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecommendationengineV1beta1BigQuerySource`

- BigQuery source import data from.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1Catalog`

- The catalog configuration. Next ID: 5.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1CatalogInlineSource`

- The inline source for the input config for ImportCatalogItems method.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1CatalogItem`

- CatalogItem captures all metadata information of items to be recommended.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1CatalogItemCategoryHierarchy`

- Category represents catalog item category hierarchy.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1CatalogItemLevelConfig`

- Configures the catalog level that users send events to, and the level at which predictions are made.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1CreatePredictionApiKeyRegistrationRequest`

- Request message for the `CreatePredictionApiKeyRegistration` method.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1EventDetail`

- User event details shared by all recommendation types.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1FeatureMap`

- FeatureMap represents extra features that customers want to include in the recommendation model for catalogs/user events as categorical/numerical features.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1FeatureMapFloatList`

- A list of float features.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1FeatureMapStringList`

- A list of string features.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1GcsSource`

- Google Cloud Storage location for input content. format.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1Image`

- Catalog item thumbnail/detail image.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ImportCatalogItemsRequest`

- Request message for Import methods.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ImportCatalogItemsResponse`

- Response of the ImportCatalogItemsRequest. If the long running operation is done, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ImportErrorsConfig`

- Configuration of destination for Import related errors.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ImportMetadata`

- Metadata related to the progress of the Import operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ImportUserEventsRequest`

- Request message for the ImportUserEvents request.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ImportUserEventsResponse`

- Response of the ImportUserEventsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1InputConfig`

- The input config source.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ListCatalogItemsResponse`

- Response message for ListCatalogItems method.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ListCatalogsResponse`

- Response for ListCatalogs method.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ListPredictionApiKeyRegistrationsResponse`

- Response message for the `ListPredictionApiKeyRegistrations`.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ListUserEventsResponse`

- Response message for ListUserEvents method.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1PredictRequest`

- Request message for Predict method. Full resource name of the format: `{name=projects/*/locations/global/catalogs/default_catalog/eventStores/default_event_store/placements/*}` The id of the recommendation engine placement. This id is used to identify the set of models that will be used to make the prediction. We currently support three placements with the following IDs by default: // \* `shopping_cart`: Predicts items frequently bought together with one or more catalog items in the same shopping session. Commonly displayed after `add-to-cart` event, on product detail pages, or on the shopping cart page. \* `home_page`: Predicts the next product that a user will most likely engage with or purchase based on the shopping or viewing history of the specified `userId` or `visitorId`. For example - Recommendations for you. \* `product_detail`: Predicts the next product that a user will most likely engage with or purchase. The prediction is based on the shopping or viewing history of the specified `userId` or `visitorId` and its relevance to a specified `CatalogItem`. Typically used on product detail pages. For example - More items like this. \* `recently_viewed_default`: Returns up to 75 items recently viewed by the specified `userId` or `visitorId`, most recent ones first. Returns nothing if neither of them has viewed any items yet. For example - Recently viewed. The full list of available placements can be seen at https://console.cloud.google.com/recommendation/catalogs/default_catalog/placements
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1PredictResponse`

- Response message for predict method.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1PredictResponsePredictionResult`

- PredictionResult represents the recommendation prediction results.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1PredictionApiKeyRegistration`

- Registered Api Key.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ProductCatalogItem`

- ProductCatalogItem captures item metadata specific to retail products.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ProductCatalogItemExactPrice`

- Exact product price.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ProductCatalogItemPriceRange`

- Product price range when there are a range of prices for different variations of the same product.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ProductDetail`

- Detailed product information associated with a user event.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1ProductEventDetail`

- ProductEventDetail captures user event information specific to retail products.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1PurchaseTransaction`

- A transaction represents the entire purchase transaction.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1PurgeUserEventsMetadata`

- Metadata related to the progress of the PurgeUserEvents operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1PurgeUserEventsRequest`

- Request message for PurgeUserEvents method.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1PurgeUserEventsResponse`

- Response of the PurgeUserEventsRequest. If the long running operation is successfully done, then this message is returned by the google.longrunning.Operations.response field.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1RejoinUserEventsMetadata`

- Metadata for RejoinUserEvents method.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecommendationengineV1beta1RejoinUserEventsRequest`

- Request message for CatalogRejoin method.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1RejoinUserEventsResponse`

- Response message for RejoinUserEvents method.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1UserEvent`

- UserEvent captures all metadata information recommendation engine needs to know about how end users interact with customers' website.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1UserEventImportSummary`

- A summary of import result. The UserEventImportSummary summarizes the import status for user events.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1UserEventInlineSource`

- The inline source for the input config for ImportUserEvents method.
- Version: v1beta1

### `GoogleCloudRecommendationengineV1beta1UserInfo`

- Information of end users.
- Version: v1beta1

### `GoogleLongrunningListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1beta1

### `GoogleLongrunningOperation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1beta1

### `GoogleProtobufEmpty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1beta1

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

### `GoogleCloudRecommendationengineV1alphaRejoinCatalogResponse` fields

| Field | Type | Description |
|---|---|---|
| `rejoinedUserEventsCount` | string (int64) | Number of user events that were joined with latest catalog items. |

### `GoogleCloudRecommendationengineV1alphaTuningMetadata` fields

| Field | Type | Description |
|---|---|---|
| `recommendationModel` | string | The resource name of the recommendation model that this tune applies to. Format: projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/eventStores/{event_store_id}/recommendationModels/{recommendation_model_id} |

### `GoogleCloudRecommendationengineV1beta1BigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | Optional. The schema to use when parsing the data from the source. Supported values for catalog imports: 1: "catalog_recommendations_ai" using https://cloud.google.com/recommendations-ai/docs/upload-catalog#json (Default for catalogItems.import) 2: "catalog_merchant_center" using https://cloud.google.com/recommendations-ai/docs/upload-catalog#mc Supported values for user event imports: 1: "user_events_recommendations_ai" using https://cloud.google.com/recommendations-ai/docs/manage-user-events#import (Default for userEvents.import) 2. "user_events_ga360" using https://support.google.com/analytics/answer/3437719?hl=en |
| `datasetId` | string | Required. The BigQuery data set to copy the data from. |
| `gcsStagingDir` | string | Optional. Intermediate Cloud Storage directory used for the import. Can be specified if one wants to have the BigQuery export to a specific Cloud Storage directory. |
| `projectId` | string | Optional. The project id (can be project # or id) that the BigQuery source is in. If not specified, inherits the project id from the parent request. |
| `tableId` | string | Required. The BigQuery table to copy the data from. |

### `GoogleCloudRecommendationengineV1beta1Catalog` fields

| Field | Type | Description |
|---|---|---|
| `catalogItemLevelConfig` | GoogleCloudRecommendationengineV1beta1CatalogItemLevelConfig | Required. The catalog item level configuration. |
| `defaultEventStoreId` | string | Required. The ID of the default event store. |
| `displayName` | string | Required. The catalog display name. |
| `name` | string | The fully qualified resource name of the catalog. |

### `GoogleCloudRecommendationengineV1beta1CatalogInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `catalogItems` | `array<GoogleCloudRecommendationengineV1beta1CatalogItem>` | Optional. A list of catalog items to update/create. Recommended max of 10k items. |

### `GoogleCloudRecommendationengineV1beta1CatalogItem` fields

| Field | Type | Description |
|---|---|---|
| `categoryHierarchies` | `array<GoogleCloudRecommendationengineV1beta1CatalogItemCategoryHierarchy>` | Required. Catalog item categories. This field is repeated for supporting one catalog item belonging to several parallel category hierarchies. For example, if a shoes product belongs to both \["Shoes & Accessories" -> "Shoes"\] and \["Sports & Fitness" -> "Athletic Clothing" -> "Shoes"\], it could be represented as: "categoryHierarchies": \[ { "categories": \["Shoes & Accessories", "Shoes"\]}, { "categories": \["Sports & Fitness", "Athletic Clothing", "Shoes"\] } \] |
| `description` | string | Optional. Catalog item description. UTF-8 encoded string with a length limit of 5 KiB. |
| `id` | string | Required. Catalog item identifier. UTF-8 encoded string with a length limit of 128 bytes. This id must be unique among all catalog items within the same catalog. It should also be used when logging user events in order for the user events to be joined with the Catalog. |
| `itemAttributes` | GoogleCloudRecommendationengineV1beta1FeatureMap | Optional. Highly encouraged. Extra catalog item attributes to be included in the recommendation model. For example, for retail products, this could include the store name, vendor, style, color, etc. These are very strong signals for recommendation model, thus we highly recommend providing the item attributes here. |
| `itemGroupId` | string | Optional. Variant group identifier for prediction results. UTF-8 encoded string with a length limit of 128 bytes. This field must be enabled before it can be used. Learn more. |
| `languageCode` | string | Optional. Deprecated. The model automatically detects the text language. Your catalog can include text in different languages, but duplicating catalog items to provide text in multiple languages can result in degraded model performance. |
| `productMetadata` | GoogleCloudRecommendationengineV1beta1ProductCatalogItem | Optional. Metadata specific to retail products. |
| `tags` | `array<string>` | Optional. Filtering tags associated with the catalog item. Each tag should be a UTF-8 encoded string with a length limit of 1 KiB. This tag can be used for filtering recommendation results by passing the tag as part of the predict request filter. |
| `title` | string | Required. Catalog item title. UTF-8 encoded string with a length limit of 1 KiB. |

### `GoogleCloudRecommendationengineV1beta1CatalogItemCategoryHierarchy` fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<string>` | Required. Catalog item categories. Each category should be a UTF-8 encoded string with a length limit of 2 KiB. Note that the order in the list denotes the specificity (from least to most specific). |

### `GoogleCloudRecommendationengineV1beta1CatalogItemLevelConfig` fields

| Field | Type | Description |
|---|---|---|
| `eventItemLevel` | string enum | Optional. Level of the catalog at which events are uploaded. See https://cloud.google.com/recommendations-ai/docs/catalog#catalog-levels for more details. Values: `CATALOG_ITEM_LEVEL_UNSPECIFIED`, `VARIANT`, `MASTER`. |
| `predictItemLevel` | string enum | Optional. Level of the catalog at which predictions are made. See https://cloud.google.com/recommendations-ai/docs/catalog#catalog-levels for more details. Values: `CATALOG_ITEM_LEVEL_UNSPECIFIED`, `VARIANT`, `MASTER`. |

### `GoogleCloudRecommendationengineV1beta1CreatePredictionApiKeyRegistrationRequest` fields

| Field | Type | Description |
|---|---|---|
| `predictionApiKeyRegistration` | GoogleCloudRecommendationengineV1beta1PredictionApiKeyRegistration | Required. The prediction API key registration. |

### `GoogleCloudRecommendationengineV1beta1EventDetail` fields

| Field | Type | Description |
|---|---|---|
| `eventAttributes` | GoogleCloudRecommendationengineV1beta1FeatureMap | Optional. Extra user event features to include in the recommendation model. For product recommendation, an example of extra user information is traffic_channel, i.e. how user arrives at the site. Users can arrive at the site by coming to the site directly, or coming through Google search, and etc. |
| `experimentIds` | `array<string>` | Optional. A list of identifiers for the independent experiment groups this user event belongs to. This is used to distinguish between user events associated with different experiment setups (e.g. using Recommendation Engine system, using different recommendation models). |
| `pageViewId` | string | Optional. A unique id of a web page view. This should be kept the same for all user events triggered from the same pageview. For example, an item detail page view could trigger multiple events as the user is browsing the page. The `pageViewId` property should be kept the same for all these events so that they can be grouped together properly. This `pageViewId` will be automatically generated if using the JavaScript pixel. |
| `recommendationToken` | string | Optional. Recommendation token included in the recommendation prediction response. This field enables accurate attribution of recommendation model performance. This token enables us to accurately attribute page view or purchase back to the event and the particular predict response containing this clicked/purchased item. If user clicks on product K in the recommendation results, pass the `PredictResponse.recommendationToken` property as a url parameter to product K's page. When recording events on product K's page, log the PredictResponse.recommendation_token to this field. Optional, but highly encouraged for user events that are the result of a recommendation prediction query. |
| `referrerUri` | string | Optional. The referrer url of the current page. When using the JavaScript pixel, this value is filled in automatically. |
| `uri` | string | Optional. Complete url (window.location.href) of the user's current page. When using the JavaScript pixel, this value is filled in automatically. Maximum length 5KB. |

### `GoogleCloudRecommendationengineV1beta1FeatureMap` fields

| Field | Type | Description |
|---|---|---|
| `categoricalFeatures` | `map<string, GoogleCloudRecommendationengineV1beta1FeatureMapStringList>` | Categorical features that can take on one of a limited number of possible values. Some examples would be the brand/maker of a product, or country of a customer. Feature names and values must be UTF-8 encoded strings. For example: `{ "colors": {"value": ["yellow", "green"]}, "sizes": {"value":["S", "M"]}` |
| `numericalFeatures` | `map<string, GoogleCloudRecommendationengineV1beta1FeatureMapFloatList>` | Numerical features. Some examples would be the height/weight of a product, or age of a customer. Feature names must be UTF-8 encoded strings. For example: `{ "lengths_cm": {"value":[2.3, 15.4]}, "heights_cm": {"value":[8.1, 6.4]} }` |

### `GoogleCloudRecommendationengineV1beta1FeatureMapFloatList` fields

| Field | Type | Description |
|---|---|---|
| `value` | `array<number (float)>` | Float feature value. |

### `GoogleCloudRecommendationengineV1beta1FeatureMapStringList` fields

| Field | Type | Description |
|---|---|---|
| `value` | `array<string>` | String feature value with a length limit of 128 bytes. |

### `GoogleCloudRecommendationengineV1beta1GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `inputUris` | `array<string>` | Required. Google Cloud Storage URIs to input files. URI can be up to 2000 characters long. URIs can match the full object path (for example, `gs://bucket/directory/object.json`) or a pattern matching one or more files, such as `gs://bucket/directory/*.json`. A request can contain at most 100 files, and each file can be up to 2 GB. See Importing catalog information for the expected file format and setup instructions. |
| `jsonSchema` | string | Optional. The schema to use when parsing the data from the source. Supported values for catalog imports: 1: "catalog_recommendations_ai" using https://cloud.google.com/recommendations-ai/docs/upload-catalog#json (Default for catalogItems.import) 2: "catalog_merchant_center" using https://cloud.google.com/recommendations-ai/docs/upload-catalog#mc Supported values for user events imports: 1: "user_events_recommendations_ai" using https://cloud.google.com/recommendations-ai/docs/manage-user-events#import (Default for userEvents.import) 2. "user_events_ga360" using https://support.google.com/analytics/answer/3437719?hl=en |

### `GoogleCloudRecommendationengineV1beta1Image` fields

| Field | Type | Description |
|---|---|---|
| `height` | integer (int32) | Optional. Height of the image in number of pixels. |
| `uri` | string | Required. URL of the image with a length limit of 5 KiB. |
| `width` | integer (int32) | Optional. Width of the image in number of pixels. |

### `GoogleCloudRecommendationengineV1beta1ImportCatalogItemsRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorsConfig` | GoogleCloudRecommendationengineV1beta1ImportErrorsConfig | Optional. The desired location of errors incurred during the Import. |
| `inputConfig` | GoogleCloudRecommendationengineV1beta1InputConfig | Required. The desired input location of the data. |
| `requestId` | string | Optional. Unique identifier provided by client, within the ancestor dataset scope. Ensures idempotency and used for request deduplication. Server-generated if unspecified. Up to 128 characters long. This is returned as google.longrunning.Operation.name in the response. |
| `updateMask` | string (google-fieldmask) | Optional. Indicates which fields in the provided imported 'items' to update. If not set, will by default update all fields. |

### `GoogleCloudRecommendationengineV1beta1ImportCatalogItemsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRecommendationengineV1beta1ImportErrorsConfig | Echoes the destination for the complete errors in the request if set. |

### `GoogleCloudRecommendationengineV1beta1ImportErrorsConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Google Cloud Storage path for import errors. This must be an empty, existing Cloud Storage bucket. Import errors will be written to a file in this bucket, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudRecommendationengineV1beta1ImportMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `operationName` | string | Name of the operation. |
| `requestId` | string | Id of the request / operation. This is parroting back the requestId that was passed in the request. |
| `successCount` | string (int64) | Count of entries that were processed successfully. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudRecommendationengineV1beta1ImportUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorsConfig` | GoogleCloudRecommendationengineV1beta1ImportErrorsConfig | Optional. The desired location of errors incurred during the Import. |
| `inputConfig` | GoogleCloudRecommendationengineV1beta1InputConfig | Required. The desired input location of the data. |
| `requestId` | string | Optional. Unique identifier provided by client, within the ancestor dataset scope. Ensures idempotency for expensive long running operations. Server-generated if unspecified. Up to 128 characters long. This is returned as google.longrunning.Operation.name in the response. Note that this field must not be set if the desired input config is catalog_inline_source. |

### `GoogleCloudRecommendationengineV1beta1ImportUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `errorsConfig` | GoogleCloudRecommendationengineV1beta1ImportErrorsConfig | Echoes the destination for the complete errors if this field was set in the request. |
| `importSummary` | GoogleCloudRecommendationengineV1beta1UserEventImportSummary | Aggregated statistics of user event import status. |

### `GoogleCloudRecommendationengineV1beta1InputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySource` | GoogleCloudRecommendationengineV1beta1BigQuerySource | BigQuery input source. |
| `catalogInlineSource` | GoogleCloudRecommendationengineV1beta1CatalogInlineSource | The Inline source for the input content for Catalog items. |
| `gcsSource` | GoogleCloudRecommendationengineV1beta1GcsSource | Google Cloud Storage location for the input content. |
| `userEventInlineSource` | GoogleCloudRecommendationengineV1beta1UserEventInlineSource | The Inline source for the input content for UserEvents. |

### `GoogleCloudRecommendationengineV1beta1ListCatalogItemsResponse` fields

| Field | Type | Description |
|---|---|---|
| `catalogItems` | `array<GoogleCloudRecommendationengineV1beta1CatalogItem>` | The catalog items. |
| `nextPageToken` | string | If empty, the list is complete. If nonempty, the token to pass to the next request's ListCatalogItemRequest.page_token. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudRecommendationengineV1beta1ListCatalogsResponse` fields

| Field | Type | Description |
|---|---|---|
| `catalogs` | `array<GoogleCloudRecommendationengineV1beta1Catalog>` | Output only. All the customer's catalogs. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudRecommendationengineV1beta1ListPredictionApiKeyRegistrationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | If empty, the list is complete. If nonempty, pass the token to the next request's `ListPredictionApiKeysRegistrationsRequest.pageToken`. |
| `predictionApiKeyRegistrations` | `array<GoogleCloudRecommendationengineV1beta1PredictionApiKeyRegistration>` | The list of registered API keys. |

### `GoogleCloudRecommendationengineV1beta1ListUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | If empty, the list is complete. If nonempty, the token to pass to the next request's ListUserEvents.page_token. |
| `userEvents` | `array<GoogleCloudRecommendationengineV1beta1UserEvent>` | The user events. |

### `GoogleCloudRecommendationengineV1beta1PredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `dryRun` | boolean | Optional. Use dryRun mode for this prediction query. If set to true, a fake model will be used that returns arbitrary catalog items. Note that the dryRun mode should only be used for testing the API, or if the model is not ready. |
| `filter` | string | Optional. Filter for restricting prediction results. Accepts values for tags and the `filterOutOfStockItems` flag. \* Tag expressions. Restricts predictions to items that match all of the specified tags. Boolean operators `OR` and `NOT` are supported if the expression is enclosed in parentheses, and must be separated from the tag values by a space. `-"tagA"` is also supported and is equivalent to `NOT "tagA"`. Tag values must be double quoted UTF-8 encoded strings with a size limit of 1 KiB. \* filterOutOfStockItems. Restricts predictions to items that do not have a stockState value of OUT_OF_STOCK. Examples: \* tag=("Red" OR "Blue") tag="New-Arrival" tag=(NOT "promotional") \* filterOutOfStockItems tag=(-"promotional") \* filterOutOfStockItems If your filter blocks all prediction results, nothing will be returned. If you want generic (unfiltered) popular items to be returned instead, set `strictFiltering` to false in `PredictRequest.params`. |
| `labels` | `map<string, string>` | Optional. The labels for the predict request. \* Label keys can contain lowercase letters, digits and hyphens, must start with a letter, and must end with a letter or digit. \* Non-zero label values can contain lowercase letters, digits and hyphens, must start with a letter, and must end with a letter or digit. \* No more than 64 labels can be associated with a given request. See https://goo.gl/xmQnxf for more information on and examples of labels. |
| `pageSize` | integer (int32) | Optional. Maximum number of results to return per page. Set this property to the number of prediction results required. If zero, the service will choose a reasonable default. |
| `pageToken` | string | Optional. The previous PredictResponse.next_page_token. |
| `params` | `map<string, any>` | Optional. Additional domain specific parameters for the predictions. Allowed values: \* `returnCatalogItem`: Boolean. If set to true, the associated catalogItem object will be returned in the `PredictResponse.PredictionResult.itemMetadata` object in the method response. \* `returnItemScore`: Boolean. If set to true, the prediction 'score' corresponding to each returned item will be set in the `metadata` field in the prediction response. The given 'score' indicates the probability of an item being clicked/purchased given the user's context and history. \* `strictFiltering`: Boolean. True by default. If set to false, the service will return generic (unfiltered) popular items instead of empty if your filter blocks all prediction results. \* `priceRerankLevel`: String. Default empty. If set to be non-empty, then it needs to be one of {'no-price-reranking', 'low-price-reranking', 'medium-price-reranking', 'high-price-reranking'}. This gives request level control and adjust prediction results based on product price. \* `diversityLevel`: String. Default empty. If set to be non-empty, then it needs to be one of {'no-diversity', 'low-diversity', 'medium-diversity', 'high-diversity', 'auto-diversity'}. This gives request level control and adjust prediction results based on product category. |
| `userEvent` | GoogleCloudRecommendationengineV1beta1UserEvent | Required. Context about the user, what they are looking at and what action they took to trigger the predict request. Note that this user event detail won't be ingested to userEvent logs. Thus, a separate userEvent write request is required for event logging. Don't set UserInfo.visitor_id or UserInfo.user_id to the same fixed ID for different users. If you are trying to receive non-personalized recommendations (not recommended; this can negatively impact model performance), instead set UserInfo.visitor_id to a random unique ID and leave UserInfo.user_id unset. |

### `GoogleCloudRecommendationengineV1beta1PredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `dryRun` | boolean | True if the dryRun property was set in the request. |
| `itemsMissingInCatalog` | `array<string>` | IDs of items in the request that were missing from the catalog. |
| `metadata` | `map<string, any>` | Additional domain specific prediction response metadata. |
| `nextPageToken` | string | If empty, the list is complete. If nonempty, the token to pass to the next request's PredictRequest.page_token. In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name). |
| `recommendationToken` | string | A unique recommendation token. This should be included in the user event logs resulting from this recommendation, which enables accurate attribution of recommendation model performance. |
| `results` | `array<GoogleCloudRecommendationengineV1beta1PredictResponsePredictionResult>` | A list of recommended items. The order represents the ranking (from the most relevant item to the least). |

### `GoogleCloudRecommendationengineV1beta1PredictResponsePredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | ID of the recommended catalog item |
| `itemMetadata` | `map<string, any>` | Additional item metadata / annotations. Possible values: \* `catalogItem`: JSON representation of the catalogItem. Will be set if `returnCatalogItem` is set to true in `PredictRequest.params`. \* `score`: Prediction score in double value. Will be set if `returnItemScore` is set to true in `PredictRequest.params`. |

### `GoogleCloudRecommendationengineV1beta1PredictionApiKeyRegistration` fields

| Field | Type | Description |
|---|---|---|
| `apiKey` | string | The API key. |

### `GoogleCloudRecommendationengineV1beta1ProductCatalogItem` fields

| Field | Type | Description |
|---|---|---|
| `availableQuantity` | string (int64) | Optional. The available quantity of the item. |
| `canonicalProductUri` | string | Optional. Canonical URL directly linking to the item detail page with a length limit of 5 KiB.. |
| `costs` | `map<string, number (float)>` | Optional. A map to pass the costs associated with the product. For example: {"manufacturing": 45.5} The profit of selling this item is computed like so: \* If 'exactPrice' is provided, profit = displayPrice - sum(costs) \* If 'priceRange' is provided, profit = minPrice - sum(costs) |
| `currencyCode` | string | Optional. Only required if the price is set. Currency code for price/costs. Use three-character ISO-4217 code. |
| `exactPrice` | GoogleCloudRecommendationengineV1beta1ProductCatalogItemExactPrice | Optional. The exact product price. |
| `images` | `array<GoogleCloudRecommendationengineV1beta1Image>` | Optional. Product images for the catalog item. |
| `priceRange` | GoogleCloudRecommendationengineV1beta1ProductCatalogItemPriceRange | Optional. The product price range. |
| `stockState` | string enum | Optional. Online stock state of the catalog item. Default is `IN_STOCK`. Values: `STOCK_STATE_UNSPECIFIED`, `IN_STOCK`, `OUT_OF_STOCK`, `PREORDER`, `BACKORDER`. |

### `GoogleCloudRecommendationengineV1beta1ProductCatalogItemExactPrice` fields

| Field | Type | Description |
|---|---|---|
| `displayPrice` | number (float) | Optional. Display price of the product. |
| `originalPrice` | number (float) | Optional. Price of the product without any discount. If zero, by default set to be the 'displayPrice'. |

### `GoogleCloudRecommendationengineV1beta1ProductCatalogItemPriceRange` fields

| Field | Type | Description |
|---|---|---|
| `max` | number (float) | Required. The maximum product price. |
| `min` | number (float) | Required. The minimum product price. |

### `GoogleCloudRecommendationengineV1beta1ProductDetail` fields

| Field | Type | Description |
|---|---|---|
| `availableQuantity` | integer (int32) | Optional. Quantity of the products in stock when a user event happens. Optional. If provided, this overrides the available quantity in Catalog for this event. and can only be set if `stock_status` is set to `IN_STOCK`. Note that if an item is out of stock, you must set the `stock_state` field to be `OUT_OF_STOCK`. Leaving this field unspecified / as zero is not sufficient to mark the item out of stock. |
| `currencyCode` | string | Optional. Currency code for price/costs. Use three-character ISO-4217 code. Required only if originalPrice or displayPrice is set. |
| `displayPrice` | number (float) | Optional. Display price of the product (e.g. discounted price). If provided, this will override the display price in Catalog for this product. |
| `id` | string | Required. Catalog item ID. UTF-8 encoded string with a length limit of 128 characters. |
| `itemAttributes` | GoogleCloudRecommendationengineV1beta1FeatureMap | Optional. Extra features associated with a product in the user event. |
| `originalPrice` | number (float) | Optional. Original price of the product. If provided, this will override the original price in Catalog for this product. |
| `quantity` | integer (int32) | Optional. Quantity of the product associated with the user event. For example, this field will be 2 if two products are added to the shopping cart for `add-to-cart` event. Required for `add-to-cart`, `add-to-list`, `remove-from-cart`, `checkout-start`, `purchase-complete`, `refund` event types. |
| `stockState` | string enum | Optional. Item stock state. If provided, this overrides the stock state in Catalog for items in this event. Values: `STOCK_STATE_UNSPECIFIED`, `IN_STOCK`, `OUT_OF_STOCK`, `PREORDER`, `BACKORDER`. |

### `GoogleCloudRecommendationengineV1beta1ProductEventDetail` fields

| Field | Type | Description |
|---|---|---|
| `cartId` | string | Optional. The id or name of the associated shopping cart. This id is used to associate multiple items added or present in the cart before purchase. This can only be set for `add-to-cart`, `remove-from-cart`, `checkout-start`, `purchase-complete`, or `shopping-cart-page-view` events. |
| `listId` | string | Required for `add-to-list` and `remove-from-list` events. The id or name of the list that the item is being added to or removed from. Other event types should not set this field. |
| `pageCategories` | `array<GoogleCloudRecommendationengineV1beta1CatalogItemCategoryHierarchy>` | Required for `category-page-view` events. At least one of search_query or page_categories is required for `search` events. Other event types should not set this field. The categories associated with a category page. Category pages include special pages such as sales or promotions. For instance, a special sale page may have the category hierarchy: categories : \["Sales", "2017 Black Friday Deals"\]. |
| `productDetails` | `array<GoogleCloudRecommendationengineV1beta1ProductDetail>` | The main product details related to the event. This field is required for the following event types: \* `add-to-cart` \* `add-to-list` \* `checkout-start` \* `detail-page-view` \* `purchase-complete` \* `refund` \* `remove-from-cart` \* `remove-from-list` This field is optional for the following event types: \* `page-visit` \* `shopping-cart-page-view` - note that 'product_details' should be set for this unless the shopping cart is empty. \* `search` (highly encouraged) In a `search` event, this field represents the products returned to the end user on the current page (the end user may have not finished broswing the whole page yet). When a new page is returned to the end user, after pagination/filtering/ordering even for the same query, a new SEARCH event with different product_details is desired. The end user may have not finished broswing the whole page yet. This field is not allowed for the following event types: \* `category-page-view` \* `home-page-view` |
| `purchaseTransaction` | GoogleCloudRecommendationengineV1beta1PurchaseTransaction | Optional. A transaction represents the entire purchase transaction. Required for `purchase-complete` events. Optional for `checkout-start` events. Other event types should not set this field. |
| `searchQuery` | string | At least one of search_query or page_categories is required for `search` events. Other event types should not set this field. The user's search query as UTF-8 encoded text with a length limit of 5 KiB. |

### `GoogleCloudRecommendationengineV1beta1PurchaseTransaction` fields

| Field | Type | Description |
|---|---|---|
| `costs` | `map<string, number (float)>` | Optional. All the costs associated with the product. These can be manufacturing costs, shipping expenses not borne by the end user, or any other costs. Total product cost such that profit = revenue - (sum(taxes) + sum(costs)) If product_cost is not set, then profit = revenue - tax - shipping - sum(CatalogItem.costs). If CatalogItem.cost is not specified for one of the items, CatalogItem.cost based profit \*cannot\* be calculated for this Transaction. |
| `currencyCode` | string | Required. Currency code. Use three-character ISO-4217 code. This field is not required if the event type is `refund`. |
| `id` | string | Optional. The transaction ID with a length limit of 128 bytes. |
| `revenue` | number (float) | Required. Total revenue or grand total associated with the transaction. This value include shipping, tax, or other adjustments to total revenue that you want to include as part of your revenue calculations. This field is not required if the event type is `refund`. |
| `taxes` | `map<string, number (float)>` | Optional. All the taxes associated with the transaction. |

### `GoogleCloudRecommendationengineV1beta1PurgeUserEventsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `operationName` | string | The ID of the request / operation. |

### `GoogleCloudRecommendationengineV1beta1PurgeUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. The filter string to specify the events to be deleted. Empty string filter is not allowed. The eligible fields for filtering are: \* `eventType`: UserEvent.eventType field of type string. \* `eventTime`: in ISO 8601 "zulu" format. \* `visitorId`: field of type string. Specifying this will delete all events associated with a visitor. \* `userId`: field of type string. Specifying this will delete all events associated with a user. Examples: \* Deleting all events in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z"` \* Deleting specific eventType in time range: `eventTime > "2012-04-23T18:25:43.511Z" eventType = "detail-page-view"` \* Deleting all events for a specific visitor: `visitorId = "visitor1024"` The filtering fields are assumed to have an implicit AND. |
| `force` | boolean | Optional. The default value is false. Override this flag to true to actually perform the purge. If the field is not set to true, a sampling of events to be deleted will be returned. |

### `GoogleCloudRecommendationengineV1beta1PurgeUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgedEventsCount` | string (int64) | The total count of events purged as a result of the operation. |
| `userEventsSample` | `array<GoogleCloudRecommendationengineV1beta1UserEvent>` | A sampling of events deleted (or will be deleted) depending on the `force` property in the request. Max of 500 items will be returned. |

### `GoogleCloudRecommendationengineV1beta1RejoinUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `userEventRejoinScope` | string enum | Required. The type of the catalog rejoin to define the scope and range of the user events to be rejoined with catalog items. Values: `USER_EVENT_REJOIN_SCOPE_UNSPECIFIED`, `JOINED_EVENTS`, `UNJOINED_EVENTS`. |

### `GoogleCloudRecommendationengineV1beta1RejoinUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `rejoinedUserEventsCount` | string (int64) | Number of user events that were joined with latest catalog items. |

### `GoogleCloudRecommendationengineV1beta1UserEvent` fields

| Field | Type | Description |
|---|---|---|
| `eventDetail` | GoogleCloudRecommendationengineV1beta1EventDetail | Optional. User event detailed information common across different recommendation types. |
| `eventSource` | string enum | Optional. This field should \*not\* be set when using JavaScript pixel or the Recommendations AI Tag. Defaults to `EVENT_SOURCE_UNSPECIFIED`. Values: `EVENT_SOURCE_UNSPECIFIED`, `AUTOML`, `ECOMMERCE`, `BATCH_UPLOAD`. |
| `eventTime` | string (google-datetime) | Optional. Only required for ImportUserEvents method. Timestamp of user event created. |
| `eventType` | string | Required. User event type. Allowed values are: \* `add-to-cart` Products being added to cart. \* `add-to-list` Items being added to a list (shopping list, favorites etc). \* `category-page-view` Special pages such as sale or promotion pages viewed. \* `checkout-start` User starting a checkout process. \* `detail-page-view` Products detail page viewed. \* `home-page-view` Homepage viewed. \* `page-visit` Generic page visits not included in the event types above. \* `purchase-complete` User finishing a purchase. \* `refund` Purchased items being refunded or returned. \* `remove-from-cart` Products being removed from cart. \* `remove-from-list` Items being removed from a list. \* `search` Product search. \* `shopping-cart-page-view` User viewing a shopping cart. \* `impression` List of items displayed. Used by Google Tag Manager. |
| `productEventDetail` | GoogleCloudRecommendationengineV1beta1ProductEventDetail | Optional. Retail product specific user event metadata. This field is required for the following event types: \* `add-to-cart` \* `add-to-list` \* `category-page-view` \* `checkout-start` \* `detail-page-view` \* `purchase-complete` \* `refund` \* `remove-from-cart` \* `remove-from-list` \* `search` This field is optional for the following event types: \* `page-visit` \* `shopping-cart-page-view` - note that 'product_event_detail' should be set for this unless the shopping cart is empty. This field is not allowed for the following event types: \* `home-page-view` |
| `userInfo` | GoogleCloudRecommendationengineV1beta1UserInfo | Required. User information. |

### `GoogleCloudRecommendationengineV1beta1UserEventImportSummary` fields

| Field | Type | Description |
|---|---|---|
| `joinedEventsCount` | string (int64) | Count of user events imported with complete existing catalog information. |
| `unjoinedEventsCount` | string (int64) | Count of user events imported, but with catalog information not found in the imported catalog. |

### `GoogleCloudRecommendationengineV1beta1UserEventInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `userEvents` | `array<GoogleCloudRecommendationengineV1beta1UserEvent>` | Optional. A list of user events to import. Recommended max of 10k items. |

### `GoogleCloudRecommendationengineV1beta1UserInfo` fields

| Field | Type | Description |
|---|---|---|
| `directUserRequest` | boolean | Optional. Indicates if the request is made directly from the end user in which case the user_agent and ip_address fields can be populated from the HTTP request. This should \*not\* be set when using the javascript pixel. This flag should be set only if the API request is made directly from the end user such as a mobile app (and not if a gateway or a server is processing and pushing the user events). |
| `ipAddress` | string | Optional. IP address of the user. This could be either IPv4 (e.g. 104.133.9.80) or IPv6 (e.g. 2001:0db8:85a3:0000:0000:8a2e:0370:7334). This should \*not\* be set when using the javascript pixel or if `direct_user_request` is set. Used to extract location information for personalization. |
| `userAgent` | string | Optional. User agent as included in the HTTP header. UTF-8 encoded string with a length limit of 1 KiB. This should \*not\* be set when using the JavaScript pixel or if `directUserRequest` is set. |
| `userId` | string | Optional. Unique identifier for logged-in user with a length limit of 128 bytes. Required only for logged-in users. Don't set for anonymous users. Don't set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. |
| `visitorId` | string | Required. A unique identifier for tracking visitors with a length limit of 128 bytes. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. Maximum length 128 bytes. Cannot be empty. Don't set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. |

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

## Notes

- Generated from the Discovery document(s) v1beta1 of `recommendationengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/recommendationengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1beta1 (revision 20251113) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/recommendationengine.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudRecommendationengineV1beta1ListCatalogItemsResponse` ends with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudRecommendationengineV1beta1PredictResponse` ends with "In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` field that the request body type of the method returning this type defines in the same Discovery document.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://recommendationengine.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

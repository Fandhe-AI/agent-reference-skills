---
source:
  - https://vision.googleapis.com/$discovery/rest?version=v1
  - https://vision.googleapis.com/$discovery/rest?version=v1p2beta1
  - https://vision.googleapis.com/$discovery/rest?version=v1p1beta1
---

# Cloud Vision API message schemas (vision) (part 3/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/vision/`.

### `Product`

- A Product contains ReferenceImages.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `ProductSearchParams`

- Parameters for a product search request.
- Version: v1

### `ProductSearchResults`

- Results for a product search request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `ProductSet`

- A ProductSet contains Products. A ProductSet can contain a maximum of 1 million reference images. If the limit is exceeded, periodic indexing will fail.
- Version: v1

### `ProductSetPurgeConfig`

- Config to control which ProductSet contains the Products to be deleted.
- Version: v1

### `Property`

- A `Property` consists of a user-supplied name/value pair.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `PurgeProductsRequest`

- Request message for the `PurgeProducts` method.
- Version: v1

### `ReferenceImage`

- A `ReferenceImage` represents a product image and its associated metadata, such as bounding boxes.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `RemoveProductFromProductSetRequest`

- Request message for the `RemoveProductFromProductSet` method.
- Version: v1

### `Result`

- Information about a product.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `SafeSearchAnnotation`

- Set of features pertaining to the image, computed by computer vision methods over safe-search verticals (for example, adult, spoof, medical, violence).
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Symbol`

- A single symbol representation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `TextAnnotation`

- TextAnnotation contains a structured representation of OCR extracted text. The hierarchy of an OCR extracted text structure is like this: TextAnnotation -> Page -> Block -> Paragraph -> Word -> Symbol Each structural component, starting from Page, may further have their own properties. Properties describe detected languages, breaks etc.. Please refer to the TextAnnotation.TextProperty message definition below for more detail.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `TextDetectionParams`

- Parameters for text detections. This is used to control TEXT_DETECTION and DOCUMENT_TEXT_DETECTION features.
- Version: v1

### `TextProperty`

- Additional information detected on the structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Vertex`

- A vertex represents a 2D point in the image. NOTE: the vertex coordinates are in the same scale as the original image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `WebDetection`

- Relevant information for the image from the Internet.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `WebDetectionParams`

- Parameters for web detection request.
- Version: v1

### `WebEntity`

- Entity deduced from similar images on the Internet.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `WebImage`

- Metadata for online images.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `WebLabel`

- Label to provide extra metadata for the web detection.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `WebPage`

- Metadata for web pages.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Word`

- A word representation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### Shape of `Product`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "description": "string",
  "displayName": "string",
  "name": "string",
  "productCategory": "string",
  "productLabels": "array<KeyValue>"
}
```

### Example `Product` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "description": "",
  "displayName": "",
  "name": "",
  "productCategory": "",
  "productLabels": []
}
```

## Options / Props

### `Product` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | User-provided metadata to be stored with this product. Must be at most 4096 characters long. |
| `displayName` | string | The user-provided name for this Product. Must not be empty. Must be at most 4096 characters long. |
| `name` | string | The resource name of the product. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID`. This field is ignored when creating a product. |
| `productCategory` | string | Immutable. The category for the product identified by the reference image. This should be one of "homegoods-v2", "apparel-v2", "toys-v2", "packagedgoods-v1" or "general-v1". The legacy categories "homegoods", "apparel", and "toys" are still supported, but these should not be used for new products. |
| `productLabels` | `array<KeyValue>` | Key-value pairs that can be attached to a product. At query time, constraints can be specified based on the product_labels. Note that integer values can be provided as strings, e.g. "1199". Only strings with integer values can match a range-based restriction which is to be supported soon. Multiple values can be assigned to the same key. One product may have up to 500 product_labels. Notice that the total number of distinct product_labels over all products in one ProductSet cannot exceed 1M, otherwise the product search pipeline will refuse to work for that ProductSet. |

### `ProductSearchParams` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | BoundingPoly | The bounding polygon around the area of interest in the image. If it is not specified, system discretion will be applied. |
| `filter` | string | The filtering expression. This can be used to restrict search results based on Product labels. We currently support an AND of OR of key-value expressions, where each expression within an OR must have the same key. An '=' should be used to connect the key and value. For example, "(color = red OR color = blue) AND brand = Google" is acceptable, but "(color = red OR brand = Google)" is not acceptable. "color: red" is not acceptable because it uses a ':' instead of an '='. |
| `productCategories` | `array<string>` | The list of product categories to search in. Currently, we only consider the first category, and either "homegoods-v2", "apparel-v2", "toys-v2", "packagedgoods-v1", or "general-v1" should be specified. The legacy categories "homegoods", "apparel", and "toys" are still supported but will be deprecated. For new products, please use "homegoods-v2", "apparel-v2", or "toys-v2" for better product search accuracy. It is recommended to migrate existing products to these categories as well. |
| `productSet` | string | The resource name of a ProductSet to be searched for similar images. Format is: `projects/PROJECT_ID/locations/LOC_ID/productSets/PRODUCT_SET_ID`. |

### `ProductSearchResults` fields

| Field | Type | Description |
|---|---|---|
| `indexTime` | string (google-datetime) | Timestamp of the index which provided these results. Products added to the product set and products removed from the product set after this time are not reflected in the current results. |
| `productGroupedResults` | `array<GroupedResult>` | List of results grouped by products detected in the query image. Each entry corresponds to one bounding polygon in the query image, and contains the matching products specific to that region. There may be duplicate product matches in the union of all the per-product results. |
| `results` | `array<Result>` | List of results, one for each product match. |

### `ProductSet` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The user-provided name for this ProductSet. Must not be empty. Must be at most 4096 characters long. |
| `indexError` | Status | Output only. If there was an error with indexing the product set, the field is populated. This field is ignored when creating a ProductSet. |
| `indexTime` | string (google-datetime) | Output only. The time at which this ProductSet was last indexed. Query results will reflect all updates before this time. If this ProductSet has never been indexed, this timestamp is the default value "1970-01-01T00:00:00Z". This field is ignored when creating a ProductSet. |
| `name` | string | The resource name of the ProductSet. Format is: `projects/PROJECT_ID/locations/LOC_ID/productSets/PRODUCT_SET_ID`. This field is ignored when creating a ProductSet. |

### `ProductSetPurgeConfig` fields

| Field | Type | Description |
|---|---|---|
| `productSetId` | string | The ProductSet that contains the Products to delete. If a Product is a member of product_set_id in addition to other ProductSets, the Product will still be deleted. |

### `Property` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the property. |
| `uint64Value` | string (uint64) | Value of numeric properties. |
| `value` | string | Value of the property. |

### `PurgeProductsRequest` fields

| Field | Type | Description |
|---|---|---|
| `deleteOrphanProducts` | boolean | If delete_orphan_products is true, all Products that are not in any ProductSet will be deleted. |
| `force` | boolean | The default value is false. Override this value to true to actually perform the purge. |
| `productSetPurgeConfig` | ProductSetPurgeConfig | Specify which ProductSet contains the Products to be deleted. |

### `ReferenceImage` fields

| Field | Type | Description |
|---|---|---|
| `boundingPolys` | `array<BoundingPoly>` | Optional. Bounding polygons around the areas of interest in the reference image. If this field is empty, the system will try to detect regions of interest. At most 10 bounding polygons will be used. The provided shape is converted into a non-rotated rectangle. Once converted, the small edge of the rectangle must be greater than or equal to 300 pixels. The aspect ratio must be 1:4 or less (i.e. 1:3 is ok; 1:5 is not). |
| `name` | string | The resource name of the reference image. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID/referenceImages/IMAGE_ID`. This field is ignored when creating a reference image. |
| `uri` | string | Required. The Google Cloud Storage URI of the reference image. The URI must start with `gs://`. |

### `RemoveProductFromProductSetRequest` fields

| Field | Type | Description |
|---|---|---|
| `product` | string | Required. The resource name for the Product to be removed from this ProductSet. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID` |

### `Result` fields

| Field | Type | Description |
|---|---|---|
| `image` | string | The resource name of the image from the product that is the closest match to the query. |
| `product` | Product | The Product. |
| `score` | number (float) | A confidence level on the match, ranging from 0 (no confidence) to 1 (full confidence). |

### `SafeSearchAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `adult` | string enum | Represents the adult content likelihood for the image. Adult content may contain elements such as nudity, pornographic images or cartoons, or sexual activities. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `medical` | string enum | Likelihood that this is a medical image. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `racy` | string enum | Likelihood that the request image contains racy content. Racy content may include (but is not limited to) skimpy or sheer clothing, strategically covered nudity, lewd or provocative poses, or close-ups of sensitive body areas. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `spoof` | string enum | Spoof likelihood. The likelihood that an modification was made to the image's canonical version to make it appear funny or offensive. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `violence` | string enum | Likelihood that this image contains violent content. Violent content may include death, serious harm, or injury to individuals or groups of individuals. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `Symbol` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | BoundingPoly | The bounding box for the symbol. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the symbol. Range \[0, 1\]. |
| `property` | TextProperty | Additional information detected for the symbol. |
| `text` | string | The actual UTF-8 representation of the symbol. |

### `TextAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `pages` | `array<Page>` | List of pages detected by OCR. |
| `text` | string | UTF-8 text detected on the pages. |

### `TextDetectionParams` fields

| Field | Type | Description |
|---|---|---|
| `advancedOcrOptions` | `array<string>` | A list of advanced OCR options to further fine-tune OCR behavior. Current valid values are: - `legacy_layout`: a heuristics layout detection algorithm, which serves as an alternative to the current ML-based layout detection algorithm. Customers can choose the best suitable layout algorithm based on their situation. |
| `enableTextDetectionConfidenceScore` | boolean | By default, Cloud Vision API only includes confidence score for DOCUMENT_TEXT_DETECTION result. Set the flag to true to include confidence score for TEXT_DETECTION as well. |

### `TextProperty` fields

| Field | Type | Description |
|---|---|---|
| `detectedBreak` | DetectedBreak | Detected start or end of a text segment. |
| `detectedLanguages` | `array<DetectedLanguage>` | A list of detected languages together with confidence. |

### `Vertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | integer (int32) | X coordinate. |
| `y` | integer (int32) | Y coordinate. |

### `WebDetection` fields

| Field | Type | Description |
|---|---|---|
| `bestGuessLabels` | `array<WebLabel>` | The service's best guess as to the topic of the request image. Inferred from similar images on the open web. |
| `fullMatchingImages` | `array<WebImage>` | Fully matching images from the Internet. Can include resized copies of the query image. |
| `pagesWithMatchingImages` | `array<WebPage>` | Web pages containing the matching images from the Internet. |
| `partialMatchingImages` | `array<WebImage>` | Partial matching images from the Internet. Those images are similar enough to share some key-point features. For example an original image will likely have partial matching for its crops. |
| `visuallySimilarImages` | `array<WebImage>` | The visually similar image results. |
| `webEntities` | `array<WebEntity>` | Deduced entities from similar images on the Internet. |

### `WebDetectionParams` fields

| Field | Type | Description |
|---|---|---|
| `includeGeoResults` | boolean | This field has no effect on results. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `WebEntity` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Canonical description of the entity, in English. |
| `entityId` | string | Opaque entity ID. |
| `score` | number (float) | Overall relevancy score for the entity. Not normalized and not comparable across different image queries. |

### `WebImage` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | (Deprecated) Overall relevancy score for the image. |
| `url` | string | The result image URL. |

### `WebLabel` fields

| Field | Type | Description |
|---|---|---|
| `label` | string | Label for extra metadata. |
| `languageCode` | string | The BCP-47 language code for `label`, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |

### `WebPage` fields

| Field | Type | Description |
|---|---|---|
| `fullMatchingImages` | `array<WebImage>` | Fully matching images on the page. Can include resized copies of the query image. |
| `pageTitle` | string | Title for the web page, may contain HTML markups. |
| `partialMatchingImages` | `array<WebImage>` | Partial matching images on the page. Those images are similar enough to share some key-point features. For example an original image will likely have partial matching for its crops. |
| `score` | number (float) | (Deprecated) Overall relevancy score for the web page. |
| `url` | string | The result web page URL. |

### `Word` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | BoundingPoly | The bounding box for the word. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the word. Range \[0, 1\]. |
| `property` | TextProperty | Additional information detected for the word. |
| `symbols` | `array<Symbol>` | List of symbols in the word. The order of the symbols follows the natural reading order. |

## Notes

- Generated from the Discovery document(s) v1, v1p2beta1, v1p1beta1 of `vision` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/vision.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1.json, v1p2beta1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1p2beta1.json, v1p1beta1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1p1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `WebDetectionParams.includeGeoResults` (v1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "This field has no effect on results."
- Deprecated: `WebImage.score` (v1, v1p2beta1, v1p1beta1) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `WebPage.score` (v1, v1p2beta1, v1p1beta1) (its Discovery description). The Discovery document states no replacement.
- Source: https://vision.googleapis.com/$discovery/rest?version=v1, https://vision.googleapis.com/$discovery/rest?version=v1p2beta1, https://vision.googleapis.com/$discovery/rest?version=v1p1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

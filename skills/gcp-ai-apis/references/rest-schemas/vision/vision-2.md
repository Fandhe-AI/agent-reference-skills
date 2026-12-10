---
source:
  - https://vision.googleapis.com/$discovery/rest?version=v1
  - https://vision.googleapis.com/$discovery/rest?version=v1p2beta1
  - https://vision.googleapis.com/$discovery/rest?version=v1p1beta1
---

# Cloud Vision API message schemas (vision) (part 2/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/vision/`.

### `GoogleCloudVisionV1p2beta1SafeSearchAnnotation`

- Set of features pertaining to the image, computed by computer vision methods over safe-search verticals (for example, adult, spoof, medical, violence).
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1Symbol`

- A single symbol representation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1TextAnnotation`

- TextAnnotation contains a structured representation of OCR extracted text. The hierarchy of an OCR extracted text structure is like this: TextAnnotation -> Page -> Block -> Paragraph -> Word -> Symbol Each structural component, starting from Page, may further have their own properties. Properties describe detected languages, breaks etc.. Please refer to the TextAnnotation.TextProperty message definition below for more detail.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1TextAnnotationDetectedBreak`

- Detected start or end of a structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1TextAnnotationDetectedLanguage`

- Detected language for a structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1TextAnnotationTextProperty`

- Additional information detected on the structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1TextDetectionParams`

- Parameters for text detections. This is used to control TEXT_DETECTION and DOCUMENT_TEXT_DETECTION features.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1Vertex`

- A vertex represents a 2D point in the image. NOTE: the vertex coordinates are in the same scale as the original image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1WebDetection`

- Relevant information for the image from the Internet.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1WebDetectionParams`

- Parameters for web detection request.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1WebDetectionWebEntity`

- Entity deduced from similar images on the Internet.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1WebDetectionWebImage`

- Metadata for online images.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1WebDetectionWebLabel`

- Label to provide extra metadata for the web detection.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1WebDetectionWebPage`

- Metadata for web pages.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1Word`

- A word representation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1AnnotateFileResponse`

- Response to a single file annotation request. A file may contain one or more images, which individually have their own responses.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1AnnotateImageResponse`

- Response to an image annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1AsyncAnnotateFileResponse`

- The response for a single offline file annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1AsyncBatchAnnotateFilesResponse`

- Response to an async batch file annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1BatchOperationMetadata`

- Metadata for the batch operations such as the current state. This is included in the `metadata` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1Block`

- Logical element on the page.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1BoundingPoly`

- A bounding polygon for the detected image annotation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1ColorInfo`

- Color information consists of RGB channels, score, and the fraction of the image that the color occupies in the image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1CropHint`

- Single crop hint that is used to generate a new crop when serving an image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1CropHintsAnnotation`

- Set of crop hints that are used to generate new crops when serving images.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1DominantColorsAnnotation`

- Set of dominant colors and their corresponding scores.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1EntityAnnotation`

- Set of detected entity features.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1FaceAnnotation`

- A face annotation object contains the results of face detection.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1FaceAnnotationLandmark`

- A face-specific landmark (for example, a face feature). Landmark positions may fall outside the bounds of the image if the face is near one or more edges of the image. Therefore it is NOT guaranteed that `0 <= x < width` or `0 <= y < height`.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1GcsDestination`

- The Google Cloud Storage location where the output will be written to.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1GcsSource`

- The Google Cloud Storage location where the input will be read from.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1ImageAnnotationContext`

- If an image was produced from a file (e.g. a PDF), this message gives information about the source of that image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1ImageProperties`

- Stores image properties, such as dominant colors.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1ImportProductSetsResponse`

- Response message for the `ImportProductSets` method. This message is returned by the google.longrunning.Operations.GetOperation method in the returned google.longrunning.Operation.response field.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1InputConfig`

- The desired input location and metadata.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1LocalizedObjectAnnotation`

- Set of detected objects with bounding boxes.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1LocationInfo`

- Detected entity location information.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1NormalizedVertex`

- A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1OperationMetadata`

- Contains metadata for the BatchAnnotateImages operation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1OutputConfig`

- The desired output location and metadata.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1Page`

- Detected page from OCR.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1Paragraph`

- Structural unit of text representing a number of words in certain order.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1Position`

- A 3D position in the image, used primarily for Face detection landmarks. A valid Position must have both x and y coordinates. The position coordinates are in the same scale as the original image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1Product`

- A Product contains ReferenceImages.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1ProductKeyValue`

- A product label represented as a key-value pair.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1ProductSearchResults`

- Results for a product search request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1ProductSearchResultsGroupedResult`

- Information about the products similar to a single product in a query image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1ProductSearchResultsObjectAnnotation`

- Prediction for what the object in the bounding box is.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1ProductSearchResultsResult`

- Information about a product.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1Property`

- A `Property` consists of a user-supplied name/value pair.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1ReferenceImage`

- A `ReferenceImage` represents a product image and its associated metadata, such as bounding boxes.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1SafeSearchAnnotation`

- Set of features pertaining to the image, computed by computer vision methods over safe-search verticals (for example, adult, spoof, medical, violence).
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1Symbol`

- A single symbol representation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1TextAnnotation`

- TextAnnotation contains a structured representation of OCR extracted text. The hierarchy of an OCR extracted text structure is like this: TextAnnotation -> Page -> Block -> Paragraph -> Word -> Symbol Each structural component, starting from Page, may further have their own properties. Properties describe detected languages, breaks etc.. Please refer to the TextAnnotation.TextProperty message definition below for more detail.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1TextAnnotationDetectedBreak`

- Detected start or end of a structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1TextAnnotationDetectedLanguage`

- Detected language for a structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1TextAnnotationTextProperty`

- Additional information detected on the structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1Vertex`

- A vertex represents a 2D point in the image. NOTE: the vertex coordinates are in the same scale as the original image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1WebDetection`

- Relevant information for the image from the Internet.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1WebDetectionWebEntity`

- Entity deduced from similar images on the Internet.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1WebDetectionWebImage`

- Metadata for online images.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1WebDetectionWebLabel`

- Label to provide extra metadata for the web detection.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1WebDetectionWebPage`

- Metadata for web pages.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p3beta1Word`

- A word representation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1AnnotateFileResponse`

- Response to a single file annotation request. A file may contain one or more images, which individually have their own responses.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1AnnotateImageResponse`

- Response to an image annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1AsyncAnnotateFileResponse`

- The response for a single offline file annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1AsyncBatchAnnotateFilesResponse`

- Response to an async batch file annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1AsyncBatchAnnotateImagesResponse`

- Response to an async batch image annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1BatchAnnotateFilesResponse`

- A list of file annotation responses.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1BatchOperationMetadata`

- Metadata for the batch operations such as the current state. This is included in the `metadata` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1Block`

- Logical element on the page.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1BoundingPoly`

- A bounding polygon for the detected image annotation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1Celebrity`

- A Celebrity is a group of Faces with an identity.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1ColorInfo`

- Color information consists of RGB channels, score, and the fraction of the image that the color occupies in the image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1CropHint`

- Single crop hint that is used to generate a new crop when serving an image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1CropHintsAnnotation`

- Set of crop hints that are used to generate new crops when serving images.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1DominantColorsAnnotation`

- Set of dominant colors and their corresponding scores.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1EntityAnnotation`

- Set of detected entity features.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1FaceAnnotation`

- A face annotation object contains the results of face detection.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1FaceAnnotationLandmark`

- A face-specific landmark (for example, a face feature). Landmark positions may fall outside the bounds of the image if the face is near one or more edges of the image. Therefore it is NOT guaranteed that `0 <= x < width` or `0 <= y < height`.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1FaceRecognitionResult`

- Information about a face's identity.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1GcsDestination`

- The Google Cloud Storage location where the output will be written to.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1GcsSource`

- The Google Cloud Storage location where the input will be read from.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1ImageAnnotationContext`

- If an image was produced from a file (e.g. a PDF), this message gives information about the source of that image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1ImageProperties`

- Stores image properties, such as dominant colors.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1ImportProductSetsResponse`

- Response message for the `ImportProductSets` method. This message is returned by the google.longrunning.Operations.GetOperation method in the returned google.longrunning.Operation.response field.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1InputConfig`

- The desired input location and metadata.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1LocalizedObjectAnnotation`

- Set of detected objects with bounding boxes.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1LocationInfo`

- Detected entity location information.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1NormalizedVertex`

- A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1OperationMetadata`

- Contains metadata for the BatchAnnotateImages operation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1OutputConfig`

- The desired output location and metadata.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1Page`

- Detected page from OCR.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1Paragraph`

- Structural unit of text representing a number of words in certain order.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1Position`

- A 3D position in the image, used primarily for Face detection landmarks. A valid Position must have both x and y coordinates. The position coordinates are in the same scale as the original image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1Product`

- A Product contains ReferenceImages.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1ProductKeyValue`

- A product label represented as a key-value pair.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1ProductSearchResults`

- Results for a product search request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1ProductSearchResultsGroupedResult`

- Information about the products similar to a single product in a query image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1ProductSearchResultsObjectAnnotation`

- Prediction for what the object in the bounding box is.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1ProductSearchResultsResult`

- Information about a product.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1Property`

- A `Property` consists of a user-supplied name/value pair.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1ReferenceImage`

- A `ReferenceImage` represents a product image and its associated metadata, such as bounding boxes.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1SafeSearchAnnotation`

- Set of features pertaining to the image, computed by computer vision methods over safe-search verticals (for example, adult, spoof, medical, violence).
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1Symbol`

- A single symbol representation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1TextAnnotation`

- TextAnnotation contains a structured representation of OCR extracted text. The hierarchy of an OCR extracted text structure is like this: TextAnnotation -> Page -> Block -> Paragraph -> Word -> Symbol Each structural component, starting from Page, may further have their own properties. Properties describe detected languages, breaks etc.. Please refer to the TextAnnotation.TextProperty message definition below for more detail.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1TextAnnotationDetectedBreak`

- Detected start or end of a structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1TextAnnotationDetectedLanguage`

- Detected language for a structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1TextAnnotationTextProperty`

- Additional information detected on the structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1Vertex`

- A vertex represents a 2D point in the image. NOTE: the vertex coordinates are in the same scale as the original image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1WebDetection`

- Relevant information for the image from the Internet.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1WebDetectionWebEntity`

- Entity deduced from similar images on the Internet.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1WebDetectionWebImage`

- Metadata for online images.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1WebDetectionWebLabel`

- Label to provide extra metadata for the web detection.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1WebDetectionWebPage`

- Metadata for web pages.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p4beta1Word`

- A word representation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GroupedResult`

- Information about the products similar to a single product in a query image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Image`

- Client image to perform Google Cloud Vision API tasks over.
- Version: v1

### `ImageAnnotationContext`

- If an image was produced from a file (e.g. a PDF), this message gives information about the source of that image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `ImageContext`

- Image context and/or feature-specific parameters.
- Version: v1

### `ImageProperties`

- Stores image properties, such as dominant colors.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `ImageSource`

- External image source (Google Cloud Storage or web URL image location).
- Version: v1

### `ImportProductSetsGcsSource`

- The Google Cloud Storage location for a csv file which preserves a list of ImportProductSetRequests in each line.
- Version: v1

### `ImportProductSetsInputConfig`

- The input content for the `ImportProductSets` method.
- Version: v1

### `ImportProductSetsRequest`

- Request message for the `ImportProductSets` method.
- Version: v1

### `ImportProductSetsResponse`

- Response message for the `ImportProductSets` method. This message is returned by the google.longrunning.Operations.GetOperation method in the returned google.longrunning.Operation.response field.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `InputConfig`

- The desired input location and metadata.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `KeyValue`

- A product label represented as a key-value pair.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Landmark`

- A face-specific landmark (for example, a face feature). Landmark positions may fall outside the bounds of the image if the face is near one or more edges of the image. Therefore it is NOT guaranteed that `0 <= x < width` or `0 <= y < height`.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `LatLng`

- An object that represents a latitude/longitude pair. This is expressed as a pair of doubles to represent degrees latitude and degrees longitude. Unless specified otherwise, this object must conform to the WGS84 standard. Values must be within normalized ranges.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `LatLongRect`

- Rectangle determined by min and max `LatLng` pairs.
- Version: v1

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1

### `ListProductSetsResponse`

- Response message for the `ListProductSets` method.
- Version: v1

### `ListProductsInProductSetResponse`

- Response message for the `ListProductsInProductSet` method.
- Version: v1

### `ListProductsResponse`

- Response message for the `ListProducts` method.
- Version: v1

### `ListReferenceImagesResponse`

- Response message for the `ListReferenceImages` method.
- Version: v1

### `LocalizedObjectAnnotation`

- Set of detected objects with bounding boxes.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `LocationInfo`

- Detected entity location information.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `NormalizedVertex`

- A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `ObjectAnnotation`

- Prediction for what the object in the bounding box is.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `OperationMetadata`

- Contains metadata for the BatchAnnotateImages operation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `OutputConfig`

- The desired output location and metadata.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Page`

- Detected page from OCR.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Paragraph`

- Structural unit of text representing a number of words in certain order.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Position`

- A 3D position in the image, used primarily for Face detection landmarks. A valid Position must have both x and y coordinates. The position coordinates are in the same scale as the original image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### Shape of `GoogleCloudVisionV1p2beta1SafeSearchAnnotation`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "adult": "string enum",
  "medical": "string enum",
  "racy": "string enum",
  "spoof": "string enum",
  "violence": "string enum"
}
```

### Example `GoogleCloudVisionV1p2beta1SafeSearchAnnotation` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "adult": "UNKNOWN",
  "medical": "UNKNOWN",
  "racy": "UNKNOWN",
  "spoof": "UNKNOWN",
  "violence": "UNKNOWN"
}
```

## Options / Props

### `GoogleCloudVisionV1p2beta1SafeSearchAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `adult` | string enum | Represents the adult content likelihood for the image. Adult content may contain elements such as nudity, pornographic images or cartoons, or sexual activities. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `medical` | string enum | Likelihood that this is a medical image. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `racy` | string enum | Likelihood that the request image contains racy content. Racy content may include (but is not limited to) skimpy or sheer clothing, strategically covered nudity, lewd or provocative poses, or close-ups of sensitive body areas. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `spoof` | string enum | Spoof likelihood. The likelihood that an modification was made to the image's canonical version to make it appear funny or offensive. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `violence` | string enum | Likelihood that this image contains violent content. Violent content may include death, serious harm, or injury to individuals or groups of individuals. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `GoogleCloudVisionV1p2beta1Symbol` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p2beta1BoundingPoly | The bounding box for the symbol. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the symbol. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p2beta1TextAnnotationTextProperty | Additional information detected for the symbol. |
| `text` | string | The actual UTF-8 representation of the symbol. |

### `GoogleCloudVisionV1p2beta1TextAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `pages` | `array<GoogleCloudVisionV1p2beta1Page>` | List of pages detected by OCR. |
| `text` | string | UTF-8 text detected on the pages. |

### `GoogleCloudVisionV1p2beta1TextAnnotationDetectedBreak` fields

| Field | Type | Description |
|---|---|---|
| `isPrefix` | boolean | True if break prepends the element. |
| `type` | string enum | Detected break type. Values: `UNKNOWN`, `SPACE`, `SURE_SPACE`, `EOL_SURE_SPACE`, `HYPHEN`, `LINE_BREAK`. |

### `GoogleCloudVisionV1p2beta1TextAnnotationDetectedLanguage` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence of detected language. Range \[0, 1\]. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |

### `GoogleCloudVisionV1p2beta1TextAnnotationTextProperty` fields

| Field | Type | Description |
|---|---|---|
| `detectedBreak` | GoogleCloudVisionV1p2beta1TextAnnotationDetectedBreak | Detected start or end of a text segment. |
| `detectedLanguages` | `array<GoogleCloudVisionV1p2beta1TextAnnotationDetectedLanguage>` | A list of detected languages together with confidence. |

### `GoogleCloudVisionV1p2beta1TextDetectionParams` fields

| Field | Type | Description |
|---|---|---|
| `advancedOcrOptions` | `array<string>` | A list of advanced OCR options to further fine-tune OCR behavior. Current valid values are: - `legacy_layout`: a heuristics layout detection algorithm, which serves as an alternative to the current ML-based layout detection algorithm. Customers can choose the best suitable layout algorithm based on their situation. |
| `enableTextDetectionConfidenceScore` | boolean | By default, Cloud Vision API only includes confidence score for DOCUMENT_TEXT_DETECTION result. Set the flag to true to include confidence score for TEXT_DETECTION as well. |

### `GoogleCloudVisionV1p2beta1Vertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | integer (int32) | X coordinate. |
| `y` | integer (int32) | Y coordinate. |

### `GoogleCloudVisionV1p2beta1WebDetection` fields

| Field | Type | Description |
|---|---|---|
| `bestGuessLabels` | `array<GoogleCloudVisionV1p2beta1WebDetectionWebLabel>` | The service's best guess as to the topic of the request image. Inferred from similar images on the open web. |
| `fullMatchingImages` | `array<GoogleCloudVisionV1p2beta1WebDetectionWebImage>` | Fully matching images from the Internet. Can include resized copies of the query image. |
| `pagesWithMatchingImages` | `array<GoogleCloudVisionV1p2beta1WebDetectionWebPage>` | Web pages containing the matching images from the Internet. |
| `partialMatchingImages` | `array<GoogleCloudVisionV1p2beta1WebDetectionWebImage>` | Partial matching images from the Internet. Those images are similar enough to share some key-point features. For example an original image will likely have partial matching for its crops. |
| `visuallySimilarImages` | `array<GoogleCloudVisionV1p2beta1WebDetectionWebImage>` | The visually similar image results. |
| `webEntities` | `array<GoogleCloudVisionV1p2beta1WebDetectionWebEntity>` | Deduced entities from similar images on the Internet. |

### `GoogleCloudVisionV1p2beta1WebDetectionParams` fields

| Field | Type | Description |
|---|---|---|
| `includeGeoResults` | boolean | This field has no effect on results. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudVisionV1p2beta1WebDetectionWebEntity` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Canonical description of the entity, in English. |
| `entityId` | string | Opaque entity ID. |
| `score` | number (float) | Overall relevancy score for the entity. Not normalized and not comparable across different image queries. |

### `GoogleCloudVisionV1p2beta1WebDetectionWebImage` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | (Deprecated) Overall relevancy score for the image. |
| `url` | string | The result image URL. |

### `GoogleCloudVisionV1p2beta1WebDetectionWebLabel` fields

| Field | Type | Description |
|---|---|---|
| `label` | string | Label for extra metadata. |
| `languageCode` | string | The BCP-47 language code for `label`, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |

### `GoogleCloudVisionV1p2beta1WebDetectionWebPage` fields

| Field | Type | Description |
|---|---|---|
| `fullMatchingImages` | `array<GoogleCloudVisionV1p2beta1WebDetectionWebImage>` | Fully matching images on the page. Can include resized copies of the query image. |
| `pageTitle` | string | Title for the web page, may contain HTML markups. |
| `partialMatchingImages` | `array<GoogleCloudVisionV1p2beta1WebDetectionWebImage>` | Partial matching images on the page. Those images are similar enough to share some key-point features. For example an original image will likely have partial matching for its crops. |
| `score` | number (float) | (Deprecated) Overall relevancy score for the web page. |
| `url` | string | The result web page URL. |

### `GoogleCloudVisionV1p2beta1Word` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p2beta1BoundingPoly | The bounding box for the word. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the word. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p2beta1TextAnnotationTextProperty | Additional information detected for the word. |
| `symbols` | `array<GoogleCloudVisionV1p2beta1Symbol>` | List of symbols in the word. The order of the symbols follows the natural reading order. |

### `GoogleCloudVisionV1p3beta1AnnotateFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | Status | If set, represents the error message for the failed request. The `responses` field will not be set in this case. |
| `inputConfig` | GoogleCloudVisionV1p3beta1InputConfig | Information about the file for which this response is generated. |
| `responses` | `array<GoogleCloudVisionV1p3beta1AnnotateImageResponse>` | Individual responses to images found within the file. This field will be empty if the `error` field is set. |
| `totalPages` | integer (int32) | This field gives the total number of pages in the file. |

### `GoogleCloudVisionV1p3beta1AnnotateImageResponse` fields

| Field | Type | Description |
|---|---|---|
| `context` | GoogleCloudVisionV1p3beta1ImageAnnotationContext | If present, contextual information is needed to understand where this image comes from. |
| `cropHintsAnnotation` | GoogleCloudVisionV1p3beta1CropHintsAnnotation | If present, crop hints have completed successfully. |
| `error` | Status | If set, represents the error message for the operation. Note that filled-in image annotations are guaranteed to be correct, even when `error` is set. |
| `faceAnnotations` | `array<GoogleCloudVisionV1p3beta1FaceAnnotation>` | If present, face detection has completed successfully. |
| `fullTextAnnotation` | GoogleCloudVisionV1p3beta1TextAnnotation | If present, text (OCR) detection or document (OCR) text detection has completed successfully. This annotation provides the structural hierarchy for the OCR detected text. |
| `imagePropertiesAnnotation` | GoogleCloudVisionV1p3beta1ImageProperties | If present, image properties were extracted successfully. |
| `labelAnnotations` | `array<GoogleCloudVisionV1p3beta1EntityAnnotation>` | If present, label detection has completed successfully. |
| `landmarkAnnotations` | `array<GoogleCloudVisionV1p3beta1EntityAnnotation>` | If present, landmark detection has completed successfully. |
| `localizedObjectAnnotations` | `array<GoogleCloudVisionV1p3beta1LocalizedObjectAnnotation>` | If present, localized object detection has completed successfully. This will be sorted descending by confidence score. |
| `logoAnnotations` | `array<GoogleCloudVisionV1p3beta1EntityAnnotation>` | If present, logo detection has completed successfully. |
| `productSearchResults` | GoogleCloudVisionV1p3beta1ProductSearchResults | If present, product search has completed successfully. |
| `safeSearchAnnotation` | GoogleCloudVisionV1p3beta1SafeSearchAnnotation | If present, safe-search annotation has completed successfully. |
| `textAnnotations` | `array<GoogleCloudVisionV1p3beta1EntityAnnotation>` | If present, text (OCR) detection has completed successfully. |
| `webDetection` | GoogleCloudVisionV1p3beta1WebDetection | If present, web detection has completed successfully. |

### `GoogleCloudVisionV1p3beta1AsyncAnnotateFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | GoogleCloudVisionV1p3beta1OutputConfig | The output location and metadata from AsyncAnnotateFileRequest. |

### `GoogleCloudVisionV1p3beta1AsyncBatchAnnotateFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<GoogleCloudVisionV1p3beta1AsyncAnnotateFileResponse>` | The list of file annotation responses, one for each request in AsyncBatchAnnotateFilesRequest. |

### `GoogleCloudVisionV1p3beta1BatchOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The time when the batch request is finished and google.longrunning.Operation.done is set to true. |
| `state` | string enum | The current state of the batch operation. Values: `STATE_UNSPECIFIED`, `PROCESSING`, `SUCCESSFUL`, `FAILED`, `CANCELLED`. |
| `submitTime` | string (google-datetime) | The time when the batch request was submitted to the server. |

### `GoogleCloudVisionV1p3beta1Block` fields

| Field | Type | Description |
|---|---|---|
| `blockType` | string enum | Detected block type (text, image etc) for this block. Values: `UNKNOWN`, `TEXT`, `TABLE`, `PICTURE`, `RULER`, `BARCODE`. |
| `boundingBox` | GoogleCloudVisionV1p3beta1BoundingPoly | The bounding box for the block. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results on the block. Range \[0, 1\]. |
| `paragraphs` | `array<GoogleCloudVisionV1p3beta1Paragraph>` | List of paragraphs in this block (if this blocks is of type text). |
| `property` | GoogleCloudVisionV1p3beta1TextAnnotationTextProperty | Additional information detected for the block. |

### `GoogleCloudVisionV1p3beta1BoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `normalizedVertices` | `array<GoogleCloudVisionV1p3beta1NormalizedVertex>` | The bounding polygon normalized vertices. |
| `vertices` | `array<GoogleCloudVisionV1p3beta1Vertex>` | The bounding polygon vertices. |

### `GoogleCloudVisionV1p3beta1ColorInfo` fields

| Field | Type | Description |
|---|---|---|
| `color` | Color | RGB components of the color. |
| `pixelFraction` | number (float) | The fraction of pixels the color occupies in the image. Value in range \[0, 1\]. |
| `score` | number (float) | Image-specific score for this color. Value in range \[0, 1\]. |

### `GoogleCloudVisionV1p3beta1CropHint` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p3beta1BoundingPoly | The bounding polygon for the crop region. The coordinates of the bounding box are in the original image's scale. |
| `confidence` | number (float) | Confidence of this being a salient region. Range \[0, 1\]. |
| `importanceFraction` | number (float) | Fraction of importance of this salient region with respect to the original image. |

### `GoogleCloudVisionV1p3beta1CropHintsAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `cropHints` | `array<GoogleCloudVisionV1p3beta1CropHint>` | Crop hint results. |

### `GoogleCloudVisionV1p3beta1DominantColorsAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `colors` | `array<GoogleCloudVisionV1p3beta1ColorInfo>` | RGB color values with their score and pixel fraction. |

### `GoogleCloudVisionV1p3beta1EntityAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p3beta1BoundingPoly | Image region to which this entity belongs. Not produced for `LABEL_DETECTION` features. |
| `confidence` | number (float) | \*\*Deprecated. Use `score` instead.\*\* The accuracy of the entity detection in an image. For example, for an image in which the "Eiffel Tower" entity is detected, this field represents the confidence that there is a tower in the query image. Range \[0, 1\]. |
| `description` | string | Entity textual description, expressed in its `locale` language. |
| `locale` | string | The language code for the locale in which the entity textual `description` is expressed. |
| `locations` | `array<GoogleCloudVisionV1p3beta1LocationInfo>` | The location information for the detected entity. Multiple `LocationInfo` elements can be present because one location may indicate the location of the scene in the image, and another location may indicate the location of the place where the image was taken. Location information is usually present for landmarks. |
| `mid` | string | Opaque entity ID. Some IDs may be available in Google Knowledge Graph Search API (https://developers.google.com/knowledge-graph/). |
| `properties` | `array<GoogleCloudVisionV1p3beta1Property>` | Some entities may have optional user-supplied `Property` (name/value) fields, such a score or string that qualifies the entity. |
| `score` | number (float) | Overall score of the result. Range \[0, 1\]. |
| `topicality` | number (float) | The relevancy of the ICA (Image Content Annotation) label to the image. For example, the relevancy of "tower" is likely higher to an image containing the detected "Eiffel Tower" than to an image containing a detected distant towering building, even though the confidence that there is a tower in each image may be the same. Range \[0, 1\]. |

### `GoogleCloudVisionV1p3beta1FaceAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `angerLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `blurredLikelihood` | string enum | Blurred likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `boundingPoly` | GoogleCloudVisionV1p3beta1BoundingPoly | The bounding polygon around the face. The coordinates of the bounding box are in the original image's scale. The bounding box is computed to "frame" the face in accordance with human expectations. It is based on the landmarker results. Note that one or more x and/or y coordinates may not be generated in the `BoundingPoly` (the polygon will be unbounded) if only a partial face appears in the image to be annotated. |
| `detectionConfidence` | number (float) | Detection confidence. Range \[0, 1\]. |
| `fdBoundingPoly` | GoogleCloudVisionV1p3beta1BoundingPoly | The `fd_bounding_poly` bounding polygon is tighter than the `boundingPoly`, and encloses only the skin part of the face. Typically, it is used to eliminate the face from any image analysis that detects the "amount of skin" visible in an image. It is not based on the landmarker results, only on the initial face detection, hence the fd (face detection) prefix. |
| `headwearLikelihood` | string enum | Headwear likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `joyLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `landmarkingConfidence` | number (float) | Face landmarking confidence. Range \[0, 1\]. |
| `landmarks` | `array<GoogleCloudVisionV1p3beta1FaceAnnotationLandmark>` | Detected face landmarks. |
| `panAngle` | number (float) | Yaw angle, which indicates the leftward/rightward angle that the face is pointing relative to the vertical plane perpendicular to the image. Range \[-180,180\]. |
| `rollAngle` | number (float) | Roll angle, which indicates the amount of clockwise/anti-clockwise rotation of the face relative to the image vertical about the axis perpendicular to the face. Range \[-180,180\]. |
| `sorrowLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `surpriseLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `tiltAngle` | number (float) | Pitch angle, which indicates the upwards/downwards angle that the face is pointing relative to the image's horizontal plane. Range \[-180,180\]. |
| `underExposedLikelihood` | string enum | Under-exposed likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `GoogleCloudVisionV1p3beta1FaceAnnotationLandmark` fields

| Field | Type | Description |
|---|---|---|
| `position` | GoogleCloudVisionV1p3beta1Position | Face landmark position. |
| `type` | string enum | Face landmark type. Values: `UNKNOWN_LANDMARK`, `LEFT_EYE`, `RIGHT_EYE`, `LEFT_OF_LEFT_EYEBROW`, `RIGHT_OF_LEFT_EYEBROW`, `LEFT_OF_RIGHT_EYEBROW`, `RIGHT_OF_RIGHT_EYEBROW`, `MIDPOINT_BETWEEN_EYES`, `NOSE_TIP`, `UPPER_LIP`, `LOWER_LIP`, `MOUTH_LEFT`, `MOUTH_RIGHT`, `MOUTH_CENTER`, `NOSE_BOTTOM_RIGHT`, `NOSE_BOTTOM_LEFT`, `NOSE_BOTTOM_CENTER`, `LEFT_EYE_TOP_BOUNDARY`, `LEFT_EYE_RIGHT_CORNER`, `LEFT_EYE_BOTTOM_BOUNDARY`, `LEFT_EYE_LEFT_CORNER`, `RIGHT_EYE_TOP_BOUNDARY`, `RIGHT_EYE_RIGHT_CORNER`, `RIGHT_EYE_BOTTOM_BOUNDARY`, `RIGHT_EYE_LEFT_CORNER`, `LEFT_EYEBROW_UPPER_MIDPOINT`, `RIGHT_EYEBROW_UPPER_MIDPOINT`, `LEFT_EAR_TRAGION`, `RIGHT_EAR_TRAGION`, `LEFT_EYE_PUPIL`, `RIGHT_EYE_PUPIL`, `FOREHEAD_GLABELLA`, `CHIN_GNATHION`, `CHIN_LEFT_GONION`, `CHIN_RIGHT_GONION`, `LEFT_CHEEK_CENTER`, `RIGHT_CHEEK_CENTER`. |

### `GoogleCloudVisionV1p3beta1GcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Google Cloud Storage URI prefix where the results will be stored. Results will be in JSON format and preceded by its corresponding input URI prefix. This field can either represent a gcs file prefix or gcs directory. In either case, the uri should be unique because in order to get all of the output files, you will need to do a wildcard gcs search on the uri prefix you provide. Examples: \* File Prefix: gs://bucket-name/here/filenameprefix The output files will be created in gs://bucket-name/here/ and the names of the output files will begin with "filenameprefix". \* Directory Prefix: gs://bucket-name/some/location/ The output files will be created in gs://bucket-name/some/location/ and the names of the output files could be anything because there was no filename prefix specified. If multiple outputs, each response is still AnnotateFileResponse, each of which contains some subset of the full list of AnnotateImageResponse. Multiple outputs can happen if, for example, the output JSON is too large and overflows into multiple sharded files. |

### `GoogleCloudVisionV1p3beta1GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Google Cloud Storage URI for the input file. This must only be a Google Cloud Storage object. Wildcards are not currently supported. |

### `GoogleCloudVisionV1p3beta1ImageAnnotationContext` fields

| Field | Type | Description |
|---|---|---|
| `pageNumber` | integer (int32) | If the file was a PDF or TIFF, this field gives the page number within the file used to produce the image. |
| `uri` | string | The URI of the file used to produce the image. |

### `GoogleCloudVisionV1p3beta1ImageProperties` fields

| Field | Type | Description |
|---|---|---|
| `dominantColors` | GoogleCloudVisionV1p3beta1DominantColorsAnnotation | If present, dominant colors completed successfully. |

### `GoogleCloudVisionV1p3beta1ImportProductSetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `referenceImages` | `array<GoogleCloudVisionV1p3beta1ReferenceImage>` | The list of reference_images that are imported successfully. |
| `statuses` | `array<Status>` | The rpc status for each ImportProductSet request, including both successes and errors. The number of statuses here matches the number of lines in the csv file, and statuses\[i\] stores the success or failure status of processing the i-th line of the csv, starting from line 0. |

### `GoogleCloudVisionV1p3beta1InputConfig` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | File content, represented as a stream of bytes. Note: As with all `bytes` fields, protobuffers use a pure binary representation, whereas JSON representations use base64. Currently, this field only works for BatchAnnotateFiles requests. It does not work for AsyncBatchAnnotateFiles requests. |
| `gcsSource` | GoogleCloudVisionV1p3beta1GcsSource | The Google Cloud Storage location to read the input from. |
| `mimeType` | string | The type of the file. Currently only "application/pdf", "image/tiff" and "image/gif" are supported. Wildcards are not supported. |

### `GoogleCloudVisionV1p3beta1LocalizedObjectAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p3beta1BoundingPoly | Image region to which this object belongs. This must be populated. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |
| `mid` | string | Object ID that should align with EntityAnnotation mid. |
| `name` | string | Object name, expressed in its `language_code` language. |
| `score` | number (float) | Score of the result. Range \[0, 1\]. |

### `GoogleCloudVisionV1p3beta1LocationInfo` fields

| Field | Type | Description |
|---|---|---|
| `latLng` | LatLng | lat/long location coordinates. |

### `GoogleCloudVisionV1p3beta1NormalizedVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |

### `GoogleCloudVisionV1p3beta1OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time when the batch request was received. |
| `state` | string enum | Current state of the batch operation. Values: `STATE_UNSPECIFIED`, `CREATED`, `RUNNING`, `DONE`, `CANCELLED`. |
| `updateTime` | string (google-datetime) | The time when the operation result was last updated. |

### `GoogleCloudVisionV1p3beta1OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `batchSize` | integer (int32) | The max number of response protos to put into each output JSON file on Google Cloud Storage. The valid range is \[1, 100\]. If not specified, the default value is 20. For example, for one pdf file with 100 pages, 100 response protos will be generated. If `batch_size` = 20, then 5 json files each containing 20 response protos will be written under the prefix `gcs_destination`.`uri`. Currently, batch_size only applies to GcsDestination, with potential future support for other output configurations. |
| `gcsDestination` | GoogleCloudVisionV1p3beta1GcsDestination | The Google Cloud Storage location to write the output(s) to. |

### `GoogleCloudVisionV1p3beta1Page` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudVisionV1p3beta1Block>` | List of blocks of text, images etc on this page. |
| `confidence` | number (float) | Confidence of the OCR results on the page. Range \[0, 1\]. |
| `height` | integer (int32) | Page height. For PDFs the unit is points. For images (including TIFFs) the unit is pixels. |
| `property` | GoogleCloudVisionV1p3beta1TextAnnotationTextProperty | Additional information detected on the page. |
| `width` | integer (int32) | Page width. For PDFs the unit is points. For images (including TIFFs) the unit is pixels. |

### `GoogleCloudVisionV1p3beta1Paragraph` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p3beta1BoundingPoly | The bounding box for the paragraph. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the paragraph. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p3beta1TextAnnotationTextProperty | Additional information detected for the paragraph. |
| `words` | `array<GoogleCloudVisionV1p3beta1Word>` | List of all words in this paragraph. |

### `GoogleCloudVisionV1p3beta1Position` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |
| `z` | number (float) | Z coordinate (or depth). |

### `GoogleCloudVisionV1p3beta1Product` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | User-provided metadata to be stored with this product. Must be at most 4096 characters long. |
| `displayName` | string | The user-provided name for this Product. Must not be empty. Must be at most 4096 characters long. |
| `name` | string | The resource name of the product. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID`. This field is ignored when creating a product. |
| `productCategory` | string | Immutable. The category for the product identified by the reference image. This should be one of "homegoods-v2", "apparel-v2", "toys-v2", "packagedgoods-v1" or "general-v1". The legacy categories "homegoods", "apparel", and "toys" are still supported, but these should not be used for new products. |
| `productLabels` | `array<GoogleCloudVisionV1p3beta1ProductKeyValue>` | Key-value pairs that can be attached to a product. At query time, constraints can be specified based on the product_labels. Note that integer values can be provided as strings, e.g. "1199". Only strings with integer values can match a range-based restriction which is to be supported soon. Multiple values can be assigned to the same key. One product may have up to 500 product_labels. Notice that the total number of distinct product_labels over all products in one ProductSet cannot exceed 1M, otherwise the product search pipeline will refuse to work for that ProductSet. |

### `GoogleCloudVisionV1p3beta1ProductKeyValue` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | The key of the label attached to the product. Cannot be empty and cannot exceed 128 bytes. |
| `value` | string | The value of the label attached to the product. Cannot be empty and cannot exceed 128 bytes. |

### `GoogleCloudVisionV1p3beta1ProductSearchResults` fields

| Field | Type | Description |
|---|---|---|
| `indexTime` | string (google-datetime) | Timestamp of the index which provided these results. Products added to the product set and products removed from the product set after this time are not reflected in the current results. |
| `productGroupedResults` | `array<GoogleCloudVisionV1p3beta1ProductSearchResultsGroupedResult>` | List of results grouped by products detected in the query image. Each entry corresponds to one bounding polygon in the query image, and contains the matching products specific to that region. There may be duplicate product matches in the union of all the per-product results. |
| `results` | `array<GoogleCloudVisionV1p3beta1ProductSearchResultsResult>` | List of results, one for each product match. |

### `GoogleCloudVisionV1p3beta1ProductSearchResultsGroupedResult` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p3beta1BoundingPoly | The bounding polygon around the product detected in the query image. |
| `objectAnnotations` | `array<GoogleCloudVisionV1p3beta1ProductSearchResultsObjectAnnotation>` | List of generic predictions for the object in the bounding box. |
| `results` | `array<GoogleCloudVisionV1p3beta1ProductSearchResultsResult>` | List of results, one for each product match. |

### `GoogleCloudVisionV1p3beta1ProductSearchResultsObjectAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |
| `mid` | string | Object ID that should align with EntityAnnotation mid. |
| `name` | string | Object name, expressed in its `language_code` language. |
| `score` | number (float) | Score of the result. Range \[0, 1\]. |

### `GoogleCloudVisionV1p3beta1ProductSearchResultsResult` fields

| Field | Type | Description |
|---|---|---|
| `image` | string | The resource name of the image from the product that is the closest match to the query. |
| `product` | GoogleCloudVisionV1p3beta1Product | The Product. |
| `score` | number (float) | A confidence level on the match, ranging from 0 (no confidence) to 1 (full confidence). |

### `GoogleCloudVisionV1p3beta1Property` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the property. |
| `uint64Value` | string (uint64) | Value of numeric properties. |
| `value` | string | Value of the property. |

### `GoogleCloudVisionV1p3beta1ReferenceImage` fields

| Field | Type | Description |
|---|---|---|
| `boundingPolys` | `array<GoogleCloudVisionV1p3beta1BoundingPoly>` | Optional. Bounding polygons around the areas of interest in the reference image. If this field is empty, the system will try to detect regions of interest. At most 10 bounding polygons will be used. The provided shape is converted into a non-rotated rectangle. Once converted, the small edge of the rectangle must be greater than or equal to 300 pixels. The aspect ratio must be 1:4 or less (i.e. 1:3 is ok; 1:5 is not). |
| `name` | string | The resource name of the reference image. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID/referenceImages/IMAGE_ID`. This field is ignored when creating a reference image. |
| `uri` | string | Required. The Google Cloud Storage URI of the reference image. The URI must start with `gs://`. |

### `GoogleCloudVisionV1p3beta1SafeSearchAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `adult` | string enum | Represents the adult content likelihood for the image. Adult content may contain elements such as nudity, pornographic images or cartoons, or sexual activities. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `medical` | string enum | Likelihood that this is a medical image. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `racy` | string enum | Likelihood that the request image contains racy content. Racy content may include (but is not limited to) skimpy or sheer clothing, strategically covered nudity, lewd or provocative poses, or close-ups of sensitive body areas. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `spoof` | string enum | Spoof likelihood. The likelihood that an modification was made to the image's canonical version to make it appear funny or offensive. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `violence` | string enum | Likelihood that this image contains violent content. Violent content may include death, serious harm, or injury to individuals or groups of individuals. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `GoogleCloudVisionV1p3beta1Symbol` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p3beta1BoundingPoly | The bounding box for the symbol. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the symbol. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p3beta1TextAnnotationTextProperty | Additional information detected for the symbol. |
| `text` | string | The actual UTF-8 representation of the symbol. |

### `GoogleCloudVisionV1p3beta1TextAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `pages` | `array<GoogleCloudVisionV1p3beta1Page>` | List of pages detected by OCR. |
| `text` | string | UTF-8 text detected on the pages. |

### `GoogleCloudVisionV1p3beta1TextAnnotationDetectedBreak` fields

| Field | Type | Description |
|---|---|---|
| `isPrefix` | boolean | True if break prepends the element. |
| `type` | string enum | Detected break type. Values: `UNKNOWN`, `SPACE`, `SURE_SPACE`, `EOL_SURE_SPACE`, `HYPHEN`, `LINE_BREAK`. |

### `GoogleCloudVisionV1p3beta1TextAnnotationDetectedLanguage` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence of detected language. Range \[0, 1\]. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |

### `GoogleCloudVisionV1p3beta1TextAnnotationTextProperty` fields

| Field | Type | Description |
|---|---|---|
| `detectedBreak` | GoogleCloudVisionV1p3beta1TextAnnotationDetectedBreak | Detected start or end of a text segment. |
| `detectedLanguages` | `array<GoogleCloudVisionV1p3beta1TextAnnotationDetectedLanguage>` | A list of detected languages together with confidence. |

### `GoogleCloudVisionV1p3beta1Vertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | integer (int32) | X coordinate. |
| `y` | integer (int32) | Y coordinate. |

### `GoogleCloudVisionV1p3beta1WebDetection` fields

| Field | Type | Description |
|---|---|---|
| `bestGuessLabels` | `array<GoogleCloudVisionV1p3beta1WebDetectionWebLabel>` | The service's best guess as to the topic of the request image. Inferred from similar images on the open web. |
| `fullMatchingImages` | `array<GoogleCloudVisionV1p3beta1WebDetectionWebImage>` | Fully matching images from the Internet. Can include resized copies of the query image. |
| `pagesWithMatchingImages` | `array<GoogleCloudVisionV1p3beta1WebDetectionWebPage>` | Web pages containing the matching images from the Internet. |
| `partialMatchingImages` | `array<GoogleCloudVisionV1p3beta1WebDetectionWebImage>` | Partial matching images from the Internet. Those images are similar enough to share some key-point features. For example an original image will likely have partial matching for its crops. |
| `visuallySimilarImages` | `array<GoogleCloudVisionV1p3beta1WebDetectionWebImage>` | The visually similar image results. |
| `webEntities` | `array<GoogleCloudVisionV1p3beta1WebDetectionWebEntity>` | Deduced entities from similar images on the Internet. |

### `GoogleCloudVisionV1p3beta1WebDetectionWebEntity` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Canonical description of the entity, in English. |
| `entityId` | string | Opaque entity ID. |
| `score` | number (float) | Overall relevancy score for the entity. Not normalized and not comparable across different image queries. |

### `GoogleCloudVisionV1p3beta1WebDetectionWebImage` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | (Deprecated) Overall relevancy score for the image. |
| `url` | string | The result image URL. |

### `GoogleCloudVisionV1p3beta1WebDetectionWebLabel` fields

| Field | Type | Description |
|---|---|---|
| `label` | string | Label for extra metadata. |
| `languageCode` | string | The BCP-47 language code for `label`, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |

### `GoogleCloudVisionV1p3beta1WebDetectionWebPage` fields

| Field | Type | Description |
|---|---|---|
| `fullMatchingImages` | `array<GoogleCloudVisionV1p3beta1WebDetectionWebImage>` | Fully matching images on the page. Can include resized copies of the query image. |
| `pageTitle` | string | Title for the web page, may contain HTML markups. |
| `partialMatchingImages` | `array<GoogleCloudVisionV1p3beta1WebDetectionWebImage>` | Partial matching images on the page. Those images are similar enough to share some key-point features. For example an original image will likely have partial matching for its crops. |
| `score` | number (float) | (Deprecated) Overall relevancy score for the web page. |
| `url` | string | The result web page URL. |

### `GoogleCloudVisionV1p3beta1Word` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p3beta1BoundingPoly | The bounding box for the word. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the word. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p3beta1TextAnnotationTextProperty | Additional information detected for the word. |
| `symbols` | `array<GoogleCloudVisionV1p3beta1Symbol>` | List of symbols in the word. The order of the symbols follows the natural reading order. |

### `GoogleCloudVisionV1p4beta1AnnotateFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | Status | If set, represents the error message for the failed request. The `responses` field will not be set in this case. |
| `inputConfig` | GoogleCloudVisionV1p4beta1InputConfig | Information about the file for which this response is generated. |
| `responses` | `array<GoogleCloudVisionV1p4beta1AnnotateImageResponse>` | Individual responses to images found within the file. This field will be empty if the `error` field is set. |
| `totalPages` | integer (int32) | This field gives the total number of pages in the file. |

### `GoogleCloudVisionV1p4beta1AnnotateImageResponse` fields

| Field | Type | Description |
|---|---|---|
| `context` | GoogleCloudVisionV1p4beta1ImageAnnotationContext | If present, contextual information is needed to understand where this image comes from. |
| `cropHintsAnnotation` | GoogleCloudVisionV1p4beta1CropHintsAnnotation | If present, crop hints have completed successfully. |
| `error` | Status | If set, represents the error message for the operation. Note that filled-in image annotations are guaranteed to be correct, even when `error` is set. |
| `faceAnnotations` | `array<GoogleCloudVisionV1p4beta1FaceAnnotation>` | If present, face detection has completed successfully. |
| `fullTextAnnotation` | GoogleCloudVisionV1p4beta1TextAnnotation | If present, text (OCR) detection or document (OCR) text detection has completed successfully. This annotation provides the structural hierarchy for the OCR detected text. |
| `imagePropertiesAnnotation` | GoogleCloudVisionV1p4beta1ImageProperties | If present, image properties were extracted successfully. |
| `labelAnnotations` | `array<GoogleCloudVisionV1p4beta1EntityAnnotation>` | If present, label detection has completed successfully. |
| `landmarkAnnotations` | `array<GoogleCloudVisionV1p4beta1EntityAnnotation>` | If present, landmark detection has completed successfully. |
| `localizedObjectAnnotations` | `array<GoogleCloudVisionV1p4beta1LocalizedObjectAnnotation>` | If present, localized object detection has completed successfully. This will be sorted descending by confidence score. |
| `logoAnnotations` | `array<GoogleCloudVisionV1p4beta1EntityAnnotation>` | If present, logo detection has completed successfully. |
| `productSearchResults` | GoogleCloudVisionV1p4beta1ProductSearchResults | If present, product search has completed successfully. |
| `safeSearchAnnotation` | GoogleCloudVisionV1p4beta1SafeSearchAnnotation | If present, safe-search annotation has completed successfully. |
| `textAnnotations` | `array<GoogleCloudVisionV1p4beta1EntityAnnotation>` | If present, text (OCR) detection has completed successfully. |
| `webDetection` | GoogleCloudVisionV1p4beta1WebDetection | If present, web detection has completed successfully. |

### `GoogleCloudVisionV1p4beta1AsyncAnnotateFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | GoogleCloudVisionV1p4beta1OutputConfig | The output location and metadata from AsyncAnnotateFileRequest. |

### `GoogleCloudVisionV1p4beta1AsyncBatchAnnotateFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<GoogleCloudVisionV1p4beta1AsyncAnnotateFileResponse>` | The list of file annotation responses, one for each request in AsyncBatchAnnotateFilesRequest. |

### `GoogleCloudVisionV1p4beta1AsyncBatchAnnotateImagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | GoogleCloudVisionV1p4beta1OutputConfig | The output location and metadata from AsyncBatchAnnotateImagesRequest. |

### `GoogleCloudVisionV1p4beta1BatchAnnotateFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<GoogleCloudVisionV1p4beta1AnnotateFileResponse>` | The list of file annotation responses, each response corresponding to each AnnotateFileRequest in BatchAnnotateFilesRequest. |

### `GoogleCloudVisionV1p4beta1BatchOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The time when the batch request is finished and google.longrunning.Operation.done is set to true. |
| `state` | string enum | The current state of the batch operation. Values: `STATE_UNSPECIFIED`, `PROCESSING`, `SUCCESSFUL`, `FAILED`, `CANCELLED`. |
| `submitTime` | string (google-datetime) | The time when the batch request was submitted to the server. |

### `GoogleCloudVisionV1p4beta1Block` fields

| Field | Type | Description |
|---|---|---|
| `blockType` | string enum | Detected block type (text, image etc) for this block. Values: `UNKNOWN`, `TEXT`, `TABLE`, `PICTURE`, `RULER`, `BARCODE`. |
| `boundingBox` | GoogleCloudVisionV1p4beta1BoundingPoly | The bounding box for the block. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results on the block. Range \[0, 1\]. |
| `paragraphs` | `array<GoogleCloudVisionV1p4beta1Paragraph>` | List of paragraphs in this block (if this blocks is of type text). |
| `property` | GoogleCloudVisionV1p4beta1TextAnnotationTextProperty | Additional information detected for the block. |

### `GoogleCloudVisionV1p4beta1BoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `normalizedVertices` | `array<GoogleCloudVisionV1p4beta1NormalizedVertex>` | The bounding polygon normalized vertices. |
| `vertices` | `array<GoogleCloudVisionV1p4beta1Vertex>` | The bounding polygon vertices. |

### `GoogleCloudVisionV1p4beta1Celebrity` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | The Celebrity's description. |
| `displayName` | string | The Celebrity's display name. |
| `name` | string | The resource name of the preloaded Celebrity. Has the format `builtin/{mid}`. |

### `GoogleCloudVisionV1p4beta1ColorInfo` fields

| Field | Type | Description |
|---|---|---|
| `color` | Color | RGB components of the color. |
| `pixelFraction` | number (float) | The fraction of pixels the color occupies in the image. Value in range \[0, 1\]. |
| `score` | number (float) | Image-specific score for this color. Value in range \[0, 1\]. |

### `GoogleCloudVisionV1p4beta1CropHint` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p4beta1BoundingPoly | The bounding polygon for the crop region. The coordinates of the bounding box are in the original image's scale. |
| `confidence` | number (float) | Confidence of this being a salient region. Range \[0, 1\]. |
| `importanceFraction` | number (float) | Fraction of importance of this salient region with respect to the original image. |

### `GoogleCloudVisionV1p4beta1CropHintsAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `cropHints` | `array<GoogleCloudVisionV1p4beta1CropHint>` | Crop hint results. |

### `GoogleCloudVisionV1p4beta1DominantColorsAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `colors` | `array<GoogleCloudVisionV1p4beta1ColorInfo>` | RGB color values with their score and pixel fraction. |

### `GoogleCloudVisionV1p4beta1EntityAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p4beta1BoundingPoly | Image region to which this entity belongs. Not produced for `LABEL_DETECTION` features. |
| `confidence` | number (float) | \*\*Deprecated. Use `score` instead.\*\* The accuracy of the entity detection in an image. For example, for an image in which the "Eiffel Tower" entity is detected, this field represents the confidence that there is a tower in the query image. Range \[0, 1\]. |
| `description` | string | Entity textual description, expressed in its `locale` language. |
| `locale` | string | The language code for the locale in which the entity textual `description` is expressed. |
| `locations` | `array<GoogleCloudVisionV1p4beta1LocationInfo>` | The location information for the detected entity. Multiple `LocationInfo` elements can be present because one location may indicate the location of the scene in the image, and another location may indicate the location of the place where the image was taken. Location information is usually present for landmarks. |
| `mid` | string | Opaque entity ID. Some IDs may be available in Google Knowledge Graph Search API (https://developers.google.com/knowledge-graph/). |
| `properties` | `array<GoogleCloudVisionV1p4beta1Property>` | Some entities may have optional user-supplied `Property` (name/value) fields, such a score or string that qualifies the entity. |
| `score` | number (float) | Overall score of the result. Range \[0, 1\]. |
| `topicality` | number (float) | The relevancy of the ICA (Image Content Annotation) label to the image. For example, the relevancy of "tower" is likely higher to an image containing the detected "Eiffel Tower" than to an image containing a detected distant towering building, even though the confidence that there is a tower in each image may be the same. Range \[0, 1\]. |

### `GoogleCloudVisionV1p4beta1FaceAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `angerLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `blurredLikelihood` | string enum | Blurred likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `boundingPoly` | GoogleCloudVisionV1p4beta1BoundingPoly | The bounding polygon around the face. The coordinates of the bounding box are in the original image's scale. The bounding box is computed to "frame" the face in accordance with human expectations. It is based on the landmarker results. Note that one or more x and/or y coordinates may not be generated in the `BoundingPoly` (the polygon will be unbounded) if only a partial face appears in the image to be annotated. |
| `detectionConfidence` | number (float) | Detection confidence. Range \[0, 1\]. |
| `fdBoundingPoly` | GoogleCloudVisionV1p4beta1BoundingPoly | The `fd_bounding_poly` bounding polygon is tighter than the `boundingPoly`, and encloses only the skin part of the face. Typically, it is used to eliminate the face from any image analysis that detects the "amount of skin" visible in an image. It is not based on the landmarker results, only on the initial face detection, hence the fd (face detection) prefix. |
| `headwearLikelihood` | string enum | Headwear likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `joyLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `landmarkingConfidence` | number (float) | Face landmarking confidence. Range \[0, 1\]. |
| `landmarks` | `array<GoogleCloudVisionV1p4beta1FaceAnnotationLandmark>` | Detected face landmarks. |
| `panAngle` | number (float) | Yaw angle, which indicates the leftward/rightward angle that the face is pointing relative to the vertical plane perpendicular to the image. Range \[-180,180\]. |
| `recognitionResult` | `array<GoogleCloudVisionV1p4beta1FaceRecognitionResult>` | Additional recognition information. Only computed if image_context.face_recognition_params is provided, \*\*and\*\* a match is found to a Celebrity in the input CelebritySet. This field is sorted in order of decreasing confidence values. |
| `rollAngle` | number (float) | Roll angle, which indicates the amount of clockwise/anti-clockwise rotation of the face relative to the image vertical about the axis perpendicular to the face. Range \[-180,180\]. |
| `sorrowLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `surpriseLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `tiltAngle` | number (float) | Pitch angle, which indicates the upwards/downwards angle that the face is pointing relative to the image's horizontal plane. Range \[-180,180\]. |
| `underExposedLikelihood` | string enum | Under-exposed likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `GoogleCloudVisionV1p4beta1FaceAnnotationLandmark` fields

| Field | Type | Description |
|---|---|---|
| `position` | GoogleCloudVisionV1p4beta1Position | Face landmark position. |
| `type` | string enum | Face landmark type. Values: `UNKNOWN_LANDMARK`, `LEFT_EYE`, `RIGHT_EYE`, `LEFT_OF_LEFT_EYEBROW`, `RIGHT_OF_LEFT_EYEBROW`, `LEFT_OF_RIGHT_EYEBROW`, `RIGHT_OF_RIGHT_EYEBROW`, `MIDPOINT_BETWEEN_EYES`, `NOSE_TIP`, `UPPER_LIP`, `LOWER_LIP`, `MOUTH_LEFT`, `MOUTH_RIGHT`, `MOUTH_CENTER`, `NOSE_BOTTOM_RIGHT`, `NOSE_BOTTOM_LEFT`, `NOSE_BOTTOM_CENTER`, `LEFT_EYE_TOP_BOUNDARY`, `LEFT_EYE_RIGHT_CORNER`, `LEFT_EYE_BOTTOM_BOUNDARY`, `LEFT_EYE_LEFT_CORNER`, `RIGHT_EYE_TOP_BOUNDARY`, `RIGHT_EYE_RIGHT_CORNER`, `RIGHT_EYE_BOTTOM_BOUNDARY`, `RIGHT_EYE_LEFT_CORNER`, `LEFT_EYEBROW_UPPER_MIDPOINT`, `RIGHT_EYEBROW_UPPER_MIDPOINT`, `LEFT_EAR_TRAGION`, `RIGHT_EAR_TRAGION`, `LEFT_EYE_PUPIL`, `RIGHT_EYE_PUPIL`, `FOREHEAD_GLABELLA`, `CHIN_GNATHION`, `CHIN_LEFT_GONION`, `CHIN_RIGHT_GONION`, `LEFT_CHEEK_CENTER`, `RIGHT_CHEEK_CENTER`. |

### `GoogleCloudVisionV1p4beta1FaceRecognitionResult` fields

| Field | Type | Description |
|---|---|---|
| `celebrity` | GoogleCloudVisionV1p4beta1Celebrity | The Celebrity that this face was matched to. |
| `confidence` | number (float) | Recognition confidence. Range \[0, 1\]. |

### `GoogleCloudVisionV1p4beta1GcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Google Cloud Storage URI prefix where the results will be stored. Results will be in JSON format and preceded by its corresponding input URI prefix. This field can either represent a gcs file prefix or gcs directory. In either case, the uri should be unique because in order to get all of the output files, you will need to do a wildcard gcs search on the uri prefix you provide. Examples: \* File Prefix: gs://bucket-name/here/filenameprefix The output files will be created in gs://bucket-name/here/ and the names of the output files will begin with "filenameprefix". \* Directory Prefix: gs://bucket-name/some/location/ The output files will be created in gs://bucket-name/some/location/ and the names of the output files could be anything because there was no filename prefix specified. If multiple outputs, each response is still AnnotateFileResponse, each of which contains some subset of the full list of AnnotateImageResponse. Multiple outputs can happen if, for example, the output JSON is too large and overflows into multiple sharded files. |

### `GoogleCloudVisionV1p4beta1GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Google Cloud Storage URI for the input file. This must only be a Google Cloud Storage object. Wildcards are not currently supported. |

### `GoogleCloudVisionV1p4beta1ImageAnnotationContext` fields

| Field | Type | Description |
|---|---|---|
| `pageNumber` | integer (int32) | If the file was a PDF or TIFF, this field gives the page number within the file used to produce the image. |
| `uri` | string | The URI of the file used to produce the image. |

### `GoogleCloudVisionV1p4beta1ImageProperties` fields

| Field | Type | Description |
|---|---|---|
| `dominantColors` | GoogleCloudVisionV1p4beta1DominantColorsAnnotation | If present, dominant colors completed successfully. |

### `GoogleCloudVisionV1p4beta1ImportProductSetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `referenceImages` | `array<GoogleCloudVisionV1p4beta1ReferenceImage>` | The list of reference_images that are imported successfully. |
| `statuses` | `array<Status>` | The rpc status for each ImportProductSet request, including both successes and errors. The number of statuses here matches the number of lines in the csv file, and statuses\[i\] stores the success or failure status of processing the i-th line of the csv, starting from line 0. |

### `GoogleCloudVisionV1p4beta1InputConfig` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | File content, represented as a stream of bytes. Note: As with all `bytes` fields, protobuffers use a pure binary representation, whereas JSON representations use base64. Currently, this field only works for BatchAnnotateFiles requests. It does not work for AsyncBatchAnnotateFiles requests. |
| `gcsSource` | GoogleCloudVisionV1p4beta1GcsSource | The Google Cloud Storage location to read the input from. |
| `mimeType` | string | The type of the file. Currently only "application/pdf", "image/tiff" and "image/gif" are supported. Wildcards are not supported. |

### `GoogleCloudVisionV1p4beta1LocalizedObjectAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p4beta1BoundingPoly | Image region to which this object belongs. This must be populated. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |
| `mid` | string | Object ID that should align with EntityAnnotation mid. |
| `name` | string | Object name, expressed in its `language_code` language. |
| `score` | number (float) | Score of the result. Range \[0, 1\]. |

### `GoogleCloudVisionV1p4beta1LocationInfo` fields

| Field | Type | Description |
|---|---|---|
| `latLng` | LatLng | lat/long location coordinates. |

### `GoogleCloudVisionV1p4beta1NormalizedVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |

### `GoogleCloudVisionV1p4beta1OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time when the batch request was received. |
| `state` | string enum | Current state of the batch operation. Values: `STATE_UNSPECIFIED`, `CREATED`, `RUNNING`, `DONE`, `CANCELLED`. |
| `updateTime` | string (google-datetime) | The time when the operation result was last updated. |

### `GoogleCloudVisionV1p4beta1OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `batchSize` | integer (int32) | The max number of response protos to put into each output JSON file on Google Cloud Storage. The valid range is \[1, 100\]. If not specified, the default value is 20. For example, for one pdf file with 100 pages, 100 response protos will be generated. If `batch_size` = 20, then 5 json files each containing 20 response protos will be written under the prefix `gcs_destination`.`uri`. Currently, batch_size only applies to GcsDestination, with potential future support for other output configurations. |
| `gcsDestination` | GoogleCloudVisionV1p4beta1GcsDestination | The Google Cloud Storage location to write the output(s) to. |

### `GoogleCloudVisionV1p4beta1Page` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudVisionV1p4beta1Block>` | List of blocks of text, images etc on this page. |
| `confidence` | number (float) | Confidence of the OCR results on the page. Range \[0, 1\]. |
| `height` | integer (int32) | Page height. For PDFs the unit is points. For images (including TIFFs) the unit is pixels. |
| `property` | GoogleCloudVisionV1p4beta1TextAnnotationTextProperty | Additional information detected on the page. |
| `width` | integer (int32) | Page width. For PDFs the unit is points. For images (including TIFFs) the unit is pixels. |

### `GoogleCloudVisionV1p4beta1Paragraph` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p4beta1BoundingPoly | The bounding box for the paragraph. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the paragraph. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p4beta1TextAnnotationTextProperty | Additional information detected for the paragraph. |
| `words` | `array<GoogleCloudVisionV1p4beta1Word>` | List of all words in this paragraph. |

### `GoogleCloudVisionV1p4beta1Position` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |
| `z` | number (float) | Z coordinate (or depth). |

### `GoogleCloudVisionV1p4beta1Product` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | User-provided metadata to be stored with this product. Must be at most 4096 characters long. |
| `displayName` | string | The user-provided name for this Product. Must not be empty. Must be at most 4096 characters long. |
| `name` | string | The resource name of the product. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID`. This field is ignored when creating a product. |
| `productCategory` | string | Immutable. The category for the product identified by the reference image. This should be one of "homegoods-v2", "apparel-v2", "toys-v2", "packagedgoods-v1" or "general-v1". The legacy categories "homegoods", "apparel", and "toys" are still supported, but these should not be used for new products. |
| `productLabels` | `array<GoogleCloudVisionV1p4beta1ProductKeyValue>` | Key-value pairs that can be attached to a product. At query time, constraints can be specified based on the product_labels. Note that integer values can be provided as strings, e.g. "1199". Only strings with integer values can match a range-based restriction which is to be supported soon. Multiple values can be assigned to the same key. One product may have up to 500 product_labels. Notice that the total number of distinct product_labels over all products in one ProductSet cannot exceed 1M, otherwise the product search pipeline will refuse to work for that ProductSet. |

### `GoogleCloudVisionV1p4beta1ProductKeyValue` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | The key of the label attached to the product. Cannot be empty and cannot exceed 128 bytes. |
| `value` | string | The value of the label attached to the product. Cannot be empty and cannot exceed 128 bytes. |

### `GoogleCloudVisionV1p4beta1ProductSearchResults` fields

| Field | Type | Description |
|---|---|---|
| `indexTime` | string (google-datetime) | Timestamp of the index which provided these results. Products added to the product set and products removed from the product set after this time are not reflected in the current results. |
| `productGroupedResults` | `array<GoogleCloudVisionV1p4beta1ProductSearchResultsGroupedResult>` | List of results grouped by products detected in the query image. Each entry corresponds to one bounding polygon in the query image, and contains the matching products specific to that region. There may be duplicate product matches in the union of all the per-product results. |
| `results` | `array<GoogleCloudVisionV1p4beta1ProductSearchResultsResult>` | List of results, one for each product match. |

### `GoogleCloudVisionV1p4beta1ProductSearchResultsGroupedResult` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p4beta1BoundingPoly | The bounding polygon around the product detected in the query image. |
| `objectAnnotations` | `array<GoogleCloudVisionV1p4beta1ProductSearchResultsObjectAnnotation>` | List of generic predictions for the object in the bounding box. |
| `results` | `array<GoogleCloudVisionV1p4beta1ProductSearchResultsResult>` | List of results, one for each product match. |

### `GoogleCloudVisionV1p4beta1ProductSearchResultsObjectAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |
| `mid` | string | Object ID that should align with EntityAnnotation mid. |
| `name` | string | Object name, expressed in its `language_code` language. |
| `score` | number (float) | Score of the result. Range \[0, 1\]. |

### `GoogleCloudVisionV1p4beta1ProductSearchResultsResult` fields

| Field | Type | Description |
|---|---|---|
| `image` | string | The resource name of the image from the product that is the closest match to the query. |
| `product` | GoogleCloudVisionV1p4beta1Product | The Product. |
| `score` | number (float) | A confidence level on the match, ranging from 0 (no confidence) to 1 (full confidence). |

### `GoogleCloudVisionV1p4beta1Property` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the property. |
| `uint64Value` | string (uint64) | Value of numeric properties. |
| `value` | string | Value of the property. |

### `GoogleCloudVisionV1p4beta1ReferenceImage` fields

| Field | Type | Description |
|---|---|---|
| `boundingPolys` | `array<GoogleCloudVisionV1p4beta1BoundingPoly>` | Optional. Bounding polygons around the areas of interest in the reference image. If this field is empty, the system will try to detect regions of interest. At most 10 bounding polygons will be used. The provided shape is converted into a non-rotated rectangle. Once converted, the small edge of the rectangle must be greater than or equal to 300 pixels. The aspect ratio must be 1:4 or less (i.e. 1:3 is ok; 1:5 is not). |
| `name` | string | The resource name of the reference image. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID/referenceImages/IMAGE_ID`. This field is ignored when creating a reference image. |
| `uri` | string | Required. The Google Cloud Storage URI of the reference image. The URI must start with `gs://`. |

### `GoogleCloudVisionV1p4beta1SafeSearchAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `adult` | string enum | Represents the adult content likelihood for the image. Adult content may contain elements such as nudity, pornographic images or cartoons, or sexual activities. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `medical` | string enum | Likelihood that this is a medical image. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `racy` | string enum | Likelihood that the request image contains racy content. Racy content may include (but is not limited to) skimpy or sheer clothing, strategically covered nudity, lewd or provocative poses, or close-ups of sensitive body areas. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `spoof` | string enum | Spoof likelihood. The likelihood that an modification was made to the image's canonical version to make it appear funny or offensive. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `violence` | string enum | Likelihood that this image contains violent content. Violent content may include death, serious harm, or injury to individuals or groups of individuals. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `GoogleCloudVisionV1p4beta1Symbol` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p4beta1BoundingPoly | The bounding box for the symbol. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the symbol. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p4beta1TextAnnotationTextProperty | Additional information detected for the symbol. |
| `text` | string | The actual UTF-8 representation of the symbol. |

### `GoogleCloudVisionV1p4beta1TextAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `pages` | `array<GoogleCloudVisionV1p4beta1Page>` | List of pages detected by OCR. |
| `text` | string | UTF-8 text detected on the pages. |

### `GoogleCloudVisionV1p4beta1TextAnnotationDetectedBreak` fields

| Field | Type | Description |
|---|---|---|
| `isPrefix` | boolean | True if break prepends the element. |
| `type` | string enum | Detected break type. Values: `UNKNOWN`, `SPACE`, `SURE_SPACE`, `EOL_SURE_SPACE`, `HYPHEN`, `LINE_BREAK`. |

### `GoogleCloudVisionV1p4beta1TextAnnotationDetectedLanguage` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence of detected language. Range \[0, 1\]. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |

### `GoogleCloudVisionV1p4beta1TextAnnotationTextProperty` fields

| Field | Type | Description |
|---|---|---|
| `detectedBreak` | GoogleCloudVisionV1p4beta1TextAnnotationDetectedBreak | Detected start or end of a text segment. |
| `detectedLanguages` | `array<GoogleCloudVisionV1p4beta1TextAnnotationDetectedLanguage>` | A list of detected languages together with confidence. |

### `GoogleCloudVisionV1p4beta1Vertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | integer (int32) | X coordinate. |
| `y` | integer (int32) | Y coordinate. |

### `GoogleCloudVisionV1p4beta1WebDetection` fields

| Field | Type | Description |
|---|---|---|
| `bestGuessLabels` | `array<GoogleCloudVisionV1p4beta1WebDetectionWebLabel>` | The service's best guess as to the topic of the request image. Inferred from similar images on the open web. |
| `fullMatchingImages` | `array<GoogleCloudVisionV1p4beta1WebDetectionWebImage>` | Fully matching images from the Internet. Can include resized copies of the query image. |
| `pagesWithMatchingImages` | `array<GoogleCloudVisionV1p4beta1WebDetectionWebPage>` | Web pages containing the matching images from the Internet. |
| `partialMatchingImages` | `array<GoogleCloudVisionV1p4beta1WebDetectionWebImage>` | Partial matching images from the Internet. Those images are similar enough to share some key-point features. For example an original image will likely have partial matching for its crops. |
| `visuallySimilarImages` | `array<GoogleCloudVisionV1p4beta1WebDetectionWebImage>` | The visually similar image results. |
| `webEntities` | `array<GoogleCloudVisionV1p4beta1WebDetectionWebEntity>` | Deduced entities from similar images on the Internet. |

### `GoogleCloudVisionV1p4beta1WebDetectionWebEntity` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Canonical description of the entity, in English. |
| `entityId` | string | Opaque entity ID. |
| `score` | number (float) | Overall relevancy score for the entity. Not normalized and not comparable across different image queries. |

### `GoogleCloudVisionV1p4beta1WebDetectionWebImage` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | (Deprecated) Overall relevancy score for the image. |
| `url` | string | The result image URL. |

### `GoogleCloudVisionV1p4beta1WebDetectionWebLabel` fields

| Field | Type | Description |
|---|---|---|
| `label` | string | Label for extra metadata. |
| `languageCode` | string | The BCP-47 language code for `label`, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |

### `GoogleCloudVisionV1p4beta1WebDetectionWebPage` fields

| Field | Type | Description |
|---|---|---|
| `fullMatchingImages` | `array<GoogleCloudVisionV1p4beta1WebDetectionWebImage>` | Fully matching images on the page. Can include resized copies of the query image. |
| `pageTitle` | string | Title for the web page, may contain HTML markups. |
| `partialMatchingImages` | `array<GoogleCloudVisionV1p4beta1WebDetectionWebImage>` | Partial matching images on the page. Those images are similar enough to share some key-point features. For example an original image will likely have partial matching for its crops. |
| `score` | number (float) | (Deprecated) Overall relevancy score for the web page. |
| `url` | string | The result web page URL. |

### `GoogleCloudVisionV1p4beta1Word` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p4beta1BoundingPoly | The bounding box for the word. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the word. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p4beta1TextAnnotationTextProperty | Additional information detected for the word. |
| `symbols` | `array<GoogleCloudVisionV1p4beta1Symbol>` | List of symbols in the word. The order of the symbols follows the natural reading order. |

### `GroupedResult` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | BoundingPoly | The bounding polygon around the product detected in the query image. |
| `objectAnnotations` | `array<ObjectAnnotation>` | List of generic predictions for the object in the bounding box. |
| `results` | `array<Result>` | List of results, one for each product match. |

### `Image` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | Image content, represented as a stream of bytes. Note: As with all `bytes` fields, protobuffers use a pure binary representation, whereas JSON representations use base64. Currently, this field only works for BatchAnnotateImages requests. It does not work for AsyncBatchAnnotateImages requests. |
| `source` | ImageSource | Google Cloud Storage image location, or publicly-accessible image URL. If both `content` and `source` are provided for an image, `content` takes precedence and is used to perform the image annotation request. |

### `ImageAnnotationContext` fields

| Field | Type | Description |
|---|---|---|
| `pageNumber` | integer (int32) | If the file was a PDF or TIFF, this field gives the page number within the file used to produce the image. |
| `uri` | string | The URI of the file used to produce the image. |

### `ImageContext` fields

| Field | Type | Description |
|---|---|---|
| `cropHintsParams` | CropHintsParams | Parameters for crop hints annotation request. |
| `languageHints` | `array<string>` | List of languages to use for TEXT_DETECTION. In most cases, an empty value yields the best results since it enables automatic language detection. For languages based on the Latin alphabet, setting `language_hints` is not needed. In rare cases, when the language of the text in the image is known, setting a hint will help get better results (although it will be a significant hindrance if the hint is wrong). Text detection returns an error if one or more of the specified languages is not one of the supported languages (https://cloud.google.com/vision/docs/languages). |
| `latLongRect` | LatLongRect | Not used. |
| `productSearchParams` | ProductSearchParams | Parameters for product search. |
| `textDetectionParams` | TextDetectionParams | Parameters for text detection and document text detection. |
| `webDetectionParams` | WebDetectionParams | Parameters for web detection. |

### `ImageProperties` fields

| Field | Type | Description |
|---|---|---|
| `dominantColors` | DominantColorsAnnotation | If present, dominant colors completed successfully. |

### `ImageSource` fields

| Field | Type | Description |
|---|---|---|
| `gcsImageUri` | string | \*\*Use `image_uri` instead.\*\* The Google Cloud Storage URI of the form `gs://bucket_name/object_name`. Object versioning is not supported. See Google Cloud Storage Request URIs (https://cloud.google.com/storage/docs/reference-uris) for more info. |
| `imageUri` | string | The URI of the source image. Can be either: 1. A Google Cloud Storage URI of the form `gs://bucket_name/object_name`. Object versioning is not supported. See Google Cloud Storage Request URIs (https://cloud.google.com/storage/docs/reference-uris) for more info. 2. A publicly-accessible image HTTP/HTTPS URL. When fetching images from HTTP/HTTPS URLs, Google cannot guarantee that the request will be completed. Your request may fail if the specified host denies the request (e.g. due to request throttling or DOS prevention), or if Google throttles requests to the site for abuse prevention. You should not depend on externally-hosted images for production applications. When both `gcs_image_uri` and `image_uri` are specified, `image_uri` takes precedence. |

### `ImportProductSetsGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `csvFileUri` | string | The Google Cloud Storage URI of the input csv file. The URI must start with `gs://`. The format of the input csv file should be one image per line. In each line, there are 8 columns. 1. image-uri 2. image-id 3. product-set-id 4. product-id 5. product-category 6. product-display-name 7. labels 8. bounding-poly The `image-uri`, `product-set-id`, `product-id`, and `product-category` columns are required. All other columns are optional. If the `ProductSet` or `Product` specified by the `product-set-id` and `product-id` values does not exist, then the system will create a new `ProductSet` or `Product` for the image. In this case, the `product-display-name` column refers to display_name, the `product-category` column refers to product_category, and the `labels` column refers to product_labels. The `image-id` column is optional but must be unique if provided. If it is empty, the system will automatically assign a unique id to the image. The `product-display-name` column is optional. If it is empty, the system sets the display_name field for the product to a space (" "). You can update the `display_name` later by using the API. If a `Product` with the specified `product-id` already exists, then the system ignores the `product-display-name`, `product-category`, and `labels` columns. The `labels` column (optional) is a line containing a list of comma-separated key-value pairs, in the following format: "key_1=value_1,key_2=value_2,...,key_n=value_n" The `bounding-poly` column (optional) identifies one region of interest from the image in the same manner as `CreateReferenceImage`. If you do not specify the `bounding-poly` column, then the system will try to detect regions of interest automatically. At most one `bounding-poly` column is allowed per line. If the image contains multiple regions of interest, add a line to the CSV file that includes the same product information, and the `bounding-poly` values for each region of interest. The `bounding-poly` column must contain an even number of comma-separated numbers, in the format "p1_x,p1_y,p2_x,p2_y,...,pn_x,pn_y". Use non-negative integers for absolute bounding polygons, and float values in \[0, 1\] for normalized bounding polygons. The system will resize the image if the image resolution is too large to process (larger than 20MP). |

### `ImportProductSetsInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | ImportProductSetsGcsSource | The Google Cloud Storage location for a csv file which preserves a list of ImportProductSetRequests in each line. |

### `ImportProductSetsRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputConfig` | ImportProductSetsInputConfig | Required. The input content for the list of requests. |

### `ImportProductSetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `referenceImages` | `array<ReferenceImage>` | The list of reference_images that are imported successfully. |
| `statuses` | `array<Status>` | The rpc status for each ImportProductSet request, including both successes and errors. The number of statuses here matches the number of lines in the csv file, and statuses\[i\] stores the success or failure status of processing the i-th line of the csv, starting from line 0. |

### `InputConfig` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | File content, represented as a stream of bytes. Note: As with all `bytes` fields, protobuffers use a pure binary representation, whereas JSON representations use base64. Currently, this field only works for BatchAnnotateFiles requests. It does not work for AsyncBatchAnnotateFiles requests. |
| `gcsSource` | GcsSource | The Google Cloud Storage location to read the input from. |
| `mimeType` | string | The type of the file. Currently only "application/pdf", "image/tiff" and "image/gif" are supported. Wildcards are not supported. |

### `KeyValue` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | The key of the label attached to the product. Cannot be empty and cannot exceed 128 bytes. |
| `value` | string | The value of the label attached to the product. Cannot be empty and cannot exceed 128 bytes. |

### `Landmark` fields

| Field | Type | Description |
|---|---|---|
| `position` | Position | Face landmark position. |
| `type` | string enum | Face landmark type. Values: `UNKNOWN_LANDMARK`, `LEFT_EYE`, `RIGHT_EYE`, `LEFT_OF_LEFT_EYEBROW`, `RIGHT_OF_LEFT_EYEBROW`, `LEFT_OF_RIGHT_EYEBROW`, `RIGHT_OF_RIGHT_EYEBROW`, `MIDPOINT_BETWEEN_EYES`, `NOSE_TIP`, `UPPER_LIP`, `LOWER_LIP`, `MOUTH_LEFT`, `MOUTH_RIGHT`, `MOUTH_CENTER`, `NOSE_BOTTOM_RIGHT`, `NOSE_BOTTOM_LEFT`, `NOSE_BOTTOM_CENTER`, `LEFT_EYE_TOP_BOUNDARY`, `LEFT_EYE_RIGHT_CORNER`, `LEFT_EYE_BOTTOM_BOUNDARY`, `LEFT_EYE_LEFT_CORNER`, `RIGHT_EYE_TOP_BOUNDARY`, `RIGHT_EYE_RIGHT_CORNER`, `RIGHT_EYE_BOTTOM_BOUNDARY`, `RIGHT_EYE_LEFT_CORNER`, `LEFT_EYEBROW_UPPER_MIDPOINT`, `RIGHT_EYEBROW_UPPER_MIDPOINT`, `LEFT_EAR_TRAGION`, `RIGHT_EAR_TRAGION`, `LEFT_EYE_PUPIL`, `RIGHT_EYE_PUPIL`, `FOREHEAD_GLABELLA`, `CHIN_GNATHION`, `CHIN_LEFT_GONION`, `CHIN_RIGHT_GONION`, `LEFT_CHEEK_CENTER`, `RIGHT_CHEEK_CENTER`. |

### `LatLng` fields

| Field | Type | Description |
|---|---|---|
| `latitude` | number (double) | The latitude in degrees. It must be in the range \[-90.0, +90.0\]. |
| `longitude` | number (double) | The longitude in degrees. It must be in the range \[-180.0, +180.0\]. |

### `LatLongRect` fields

| Field | Type | Description |
|---|---|---|
| `maxLatLng` | LatLng | Max lat/long pair. |
| `minLatLng` | LatLng | Min lat/long pair. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListProductSetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results in the list. |
| `productSets` | `array<ProductSet>` | List of ProductSets. |

### `ListProductsInProductSetResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results in the list. |
| `products` | `array<Product>` | The list of Products. |

### `ListProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results in the list. |
| `products` | `array<Product>` | List of products. |

### `ListReferenceImagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The next_page_token returned from a previous List request, if any. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`next_page_token` in the description is the proto name of this response field, not a request parameter). |
| `pageSize` | integer (int32) | The maximum number of items to return. Default 10, maximum 100. |
| `referenceImages` | `array<ReferenceImage>` | The list of reference images. |

### `LocalizedObjectAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | BoundingPoly | Image region to which this object belongs. This must be populated. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |
| `mid` | string | Object ID that should align with EntityAnnotation mid. |
| `name` | string | Object name, expressed in its `language_code` language. |
| `score` | number (float) | Score of the result. Range \[0, 1\]. |

### `LocationInfo` fields

| Field | Type | Description |
|---|---|---|
| `latLng` | LatLng | lat/long location coordinates. |

### `NormalizedVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |

### `ObjectAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |
| `mid` | string | Object ID that should align with EntityAnnotation mid. |
| `name` | string | Object name, expressed in its `language_code` language. |
| `score` | number (float) | Score of the result. Range \[0, 1\]. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time when the batch request was received. |
| `state` | string enum | Current state of the batch operation. Values: `STATE_UNSPECIFIED`, `CREATED`, `RUNNING`, `DONE`, `CANCELLED`. |
| `updateTime` | string (google-datetime) | The time when the operation result was last updated. |

### `OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `batchSize` | integer (int32) | The max number of response protos to put into each output JSON file on Google Cloud Storage. The valid range is \[1, 100\]. If not specified, the default value is 20. For example, for one pdf file with 100 pages, 100 response protos will be generated. If `batch_size` = 20, then 5 json files each containing 20 response protos will be written under the prefix `gcs_destination`.`uri`. Currently, batch_size only applies to GcsDestination, with potential future support for other output configurations. |
| `gcsDestination` | GcsDestination | The Google Cloud Storage location to write the output(s) to. |

### `Page` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<Block>` | List of blocks of text, images etc on this page. |
| `confidence` | number (float) | Confidence of the OCR results on the page. Range \[0, 1\]. |
| `height` | integer (int32) | Page height. For PDFs the unit is points. For images (including TIFFs) the unit is pixels. |
| `property` | TextProperty | Additional information detected on the page. |
| `width` | integer (int32) | Page width. For PDFs the unit is points. For images (including TIFFs) the unit is pixels. |

### `Paragraph` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | BoundingPoly | The bounding box for the paragraph. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the paragraph. Range \[0, 1\]. |
| `property` | TextProperty | Additional information detected for the paragraph. |
| `words` | `array<Word>` | List of all words in this paragraph. |

### `Position` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |
| `z` | number (float) | Z coordinate (or depth). |

## Notes

- Generated from the Discovery document(s) v1, v1p2beta1, v1p1beta1 of `vision` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/vision.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1.json, v1p2beta1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1p2beta1.json, v1p1beta1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1p1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudVisionV1p2beta1WebDetectionParams.includeGeoResults` (v1p2beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "This field has no effect on results."
- Deprecated: `GoogleCloudVisionV1p2beta1WebDetectionWebImage.score` (v1, v1p2beta1, v1p1beta1) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudVisionV1p2beta1WebDetectionWebPage.score` (v1, v1p2beta1, v1p1beta1) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudVisionV1p3beta1EntityAnnotation.confidence` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use `score` instead.\*\* The accuracy of the entity detection in an image."
- Deprecated: `GoogleCloudVisionV1p3beta1FaceAnnotation.angerLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p3beta1FaceAnnotation.joyLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p3beta1FaceAnnotation.sorrowLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p3beta1FaceAnnotation.surpriseLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p3beta1WebDetectionWebImage.score` (v1, v1p2beta1, v1p1beta1) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudVisionV1p3beta1WebDetectionWebPage.score` (v1, v1p2beta1, v1p1beta1) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudVisionV1p4beta1EntityAnnotation.confidence` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use `score` instead.\*\* The accuracy of the entity detection in an image."
- Deprecated: `GoogleCloudVisionV1p4beta1FaceAnnotation.angerLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p4beta1FaceAnnotation.joyLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p4beta1FaceAnnotation.sorrowLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p4beta1FaceAnnotation.surpriseLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p4beta1WebDetectionWebImage.score` (v1, v1p2beta1, v1p1beta1) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudVisionV1p4beta1WebDetectionWebPage.score` (v1, v1p2beta1, v1p1beta1) (its Discovery description). The Discovery document states no replacement.
- Source: https://vision.googleapis.com/$discovery/rest?version=v1, https://vision.googleapis.com/$discovery/rest?version=v1p2beta1, https://vision.googleapis.com/$discovery/rest?version=v1p1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

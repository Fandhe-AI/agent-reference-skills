---
source:
  - https://vision.googleapis.com/$discovery/rest?version=v1
  - https://vision.googleapis.com/$discovery/rest?version=v1p2beta1
  - https://vision.googleapis.com/$discovery/rest?version=v1p1beta1
---

# Cloud Vision API message schemas (vision) (part 1/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/vision/`.

### `AddProductToProductSetRequest`

- Request message for the `AddProductToProductSet` method.
- Version: v1

### `AnnotateFileRequest`

- A request to annotate one single file, e.g. a PDF, TIFF or GIF file.
- Version: v1

### `AnnotateFileResponse`

- Response to a single file annotation request. A file may contain one or more images, which individually have their own responses.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `AnnotateImageRequest`

- Request for performing Google Cloud Vision API tasks over a user-provided image, with user-requested features, and with context information.
- Version: v1

### `AnnotateImageResponse`

- Response to an image annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `AsyncAnnotateFileRequest`

- An offline file annotation request.
- Version: v1

### `AsyncAnnotateFileResponse`

- The response for a single offline file annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `AsyncBatchAnnotateFilesRequest`

- Multiple async file annotation requests are batched into a single service call.
- Version: v1

### `AsyncBatchAnnotateFilesResponse`

- Response to an async batch file annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `AsyncBatchAnnotateImagesRequest`

- Request for async image annotation for a list of images.
- Version: v1

### `AsyncBatchAnnotateImagesResponse`

- Response to an async batch image annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `BatchAnnotateFilesRequest`

- A list of requests to annotate files using the BatchAnnotateFiles API.
- Version: v1

### `BatchAnnotateFilesResponse`

- A list of file annotation responses.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `BatchAnnotateImagesRequest`

- Multiple image annotation requests are batched into a single service call.
- Version: v1

### `BatchAnnotateImagesResponse`

- Response to a batch image annotation request.
- Version: v1

### `BatchOperationMetadata`

- Metadata for the batch operations such as the current state. This is included in the `metadata` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Block`

- Logical element on the page.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `BoundingPoly`

- A bounding polygon for the detected image annotation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Color`

- Represents a color in the RGBA color space. This representation is designed for simplicity of conversion to and from color representations in various languages over compactness. For example, the fields of this representation can be trivially provided to the constructor of `java.awt.Color` in Java; it can also be trivially provided to UIColor's `+colorWithRed:green:blue:alpha` method in iOS; and, with just a little work, it can be easily formatted into a CSS `rgba()` string in JavaScript. This reference page doesn't have information about the absolute color space that should be used to interpret the RGB value—for example, sRGB, Adobe RGB, DCI-P3, and BT.2020. By default, applications should assume the sRGB color space. When color equality needs to be decided, implementations, unless documented otherwise, treat two colors as equal if all their red, green, blue, and alpha values each differ by at most `1e-5`. Example (Java): import com.google.type.Color; // ... public static java.awt.Color fromProto(Color protocolor) { float alpha = protocolor.hasAlpha() ? protocolor.getAlpha().getValue() : 1.0; return new java.awt.Color( protocolor.getRed(), protocolor.getGreen(), protocolor.getBlue(), alpha); } public static Color toProto(java.awt.Color color) { float red = (float) color.getRed(); float green = (float) color.getGreen(); float blue = (float) color.getBlue(); float denominator = 255.0; Color.Builder resultBuilder = Color .newBuilder() .setRed(red / denominator) .setGreen(green / denominator) .setBlue(blue / denominator); int alpha = color.getAlpha(); if (alpha != 255) { result.setAlpha( FloatValue .newBuilder() .setValue(((float) alpha) / denominator) .build()); } return resultBuilder.build(); } // ... Example (iOS / Obj-C): // ... static UIColor\* fromProto(Color\* protocolor) { float red = \[protocolor red\]; float green = \[protocolor green\]; float blue = \[protocolor blue\]; FloatValue\* alpha_wrapper = \[protocolor alpha\]; float alpha = 1.0; if (alpha_wrapper != nil) { alpha = \[alpha_wrapper value\]; } return \[UIColor colorWithRed:red green:green blue:blue alpha:alpha\]; } static Color\* toProto(UIColor\* color) { CGFloat red, green, blue, alpha; if (!\[color getRed:&red green:&green blue:&blue alpha:&alpha\]) { return nil; } Color\* result = \[\[Color alloc\] init\]; \[result setRed:red\]; \[result setGreen:green\]; \[result setBlue:blue\]; if (alpha <= 0.9999) { \[result setAlpha:floatWrapperWithValue(alpha)\]; } \[result autorelease\]; return result; } // ... Example (JavaScript): // ... var protoToCssColor = function(rgb_color) { var redFrac = rgb_color.red || 0.0; var greenFrac = rgb_color.green || 0.0; var blueFrac = rgb_color.blue || 0.0; var red = Math.floor(redFrac \* 255); var green = Math.floor(greenFrac \* 255); var blue = Math.floor(blueFrac \* 255); if (!('alpha' in rgb_color)) { return rgbToCssColor(red, green, blue); } var alphaFrac = rgb_color.alpha.value || 0.0; var rgbParams = \[red, green, blue\].join(','); return \['rgba(', rgbParams, ',', alphaFrac, ')'\].join(''); }; var rgbToCssColor = function(red, green, blue) { var rgbNumber = new Number((red << 16) | (green << 8) | blue); var hexString = rgbNumber.toString(16); var missingZeros = 6 - hexString.length; var resultBuilder = \['#'\]; for (var i = 0; i < missingZeros; i++) { resultBuilder.push('0'); } resultBuilder.push(hexString); return resultBuilder.join(''); }; // ...
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `ColorInfo`

- Color information consists of RGB channels, score, and the fraction of the image that the color occupies in the image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `CropHint`

- Single crop hint that is used to generate a new crop when serving an image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `CropHintsAnnotation`

- Set of crop hints that are used to generate new crops when serving images.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `CropHintsParams`

- Parameters for crop hints annotation request.
- Version: v1

### `DetectedBreak`

- Detected start or end of a structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `DetectedLanguage`

- Detected language for a structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `DominantColorsAnnotation`

- Set of dominant colors and their corresponding scores.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EntityAnnotation`

- Set of detected entity features.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `FaceAnnotation`

- A face annotation object contains the results of face detection.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `Feature`

- The type of Google Cloud Vision API detection to perform, and the maximum number of results to return for that type. Multiple `Feature` objects can be specified in the `features` list.
- Version: v1

### `GcsDestination`

- The Google Cloud Storage location where the output will be written to.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GcsSource`

- The Google Cloud Storage location where the input will be read from.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1AnnotateFileRequest`

- A request to annotate one single file, e.g. a PDF, TIFF or GIF file.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1AnnotateFileResponse`

- Response to a single file annotation request. A file may contain one or more images, which individually have their own responses.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1AnnotateImageRequest`

- Request for performing Google Cloud Vision API tasks over a user-provided image, with user-requested features, and with context information.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1AnnotateImageResponse`

- Response to an image annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1AsyncAnnotateFileRequest`

- An offline file annotation request.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1AsyncAnnotateFileResponse`

- The response for a single offline file annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1AsyncBatchAnnotateFilesRequest`

- Multiple async file annotation requests are batched into a single service call.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1AsyncBatchAnnotateFilesResponse`

- Response to an async batch file annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1AsyncBatchAnnotateImagesRequest`

- Request for async image annotation for a list of images.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1BatchAnnotateFilesRequest`

- A list of requests to annotate files using the BatchAnnotateFiles API.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1BatchAnnotateFilesResponse`

- A list of file annotation responses.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1BatchAnnotateImagesRequest`

- Multiple image annotation requests are batched into a single service call.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1BatchAnnotateImagesResponse`

- Response to a batch image annotation request.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1Block`

- Logical element on the page.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1BoundingPoly`

- A bounding polygon for the detected image annotation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1ColorInfo`

- Color information consists of RGB channels, score, and the fraction of the image that the color occupies in the image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1CropHint`

- Single crop hint that is used to generate a new crop when serving an image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1CropHintsAnnotation`

- Set of crop hints that are used to generate new crops when serving images.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1CropHintsParams`

- Parameters for crop hints annotation request.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1DominantColorsAnnotation`

- Set of dominant colors and their corresponding scores.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1EntityAnnotation`

- Set of detected entity features.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1FaceAnnotation`

- A face annotation object contains the results of face detection.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1FaceAnnotationLandmark`

- A face-specific landmark (for example, a face feature). Landmark positions may fall outside the bounds of the image if the face is near one or more edges of the image. Therefore it is NOT guaranteed that `0 <= x < width` or `0 <= y < height`.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1Feature`

- The type of Google Cloud Vision API detection to perform, and the maximum number of results to return for that type. Multiple `Feature` objects can be specified in the `features` list.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1GcsDestination`

- The Google Cloud Storage location where the output will be written to.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1GcsSource`

- The Google Cloud Storage location where the input will be read from.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1Image`

- Client image to perform Google Cloud Vision API tasks over.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1ImageAnnotationContext`

- If an image was produced from a file (e.g. a PDF), this message gives information about the source of that image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1ImageContext`

- Image context and/or feature-specific parameters.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1ImageProperties`

- Stores image properties, such as dominant colors.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1ImageSource`

- External image source (Google Cloud Storage or web URL image location).
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1InputConfig`

- The desired input location and metadata.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1LatLongRect`

- Rectangle determined by min and max `LatLng` pairs.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1LocalizedObjectAnnotation`

- Set of detected objects with bounding boxes.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1LocationInfo`

- Detected entity location information.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1NormalizedVertex`

- A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1OperationMetadata`

- Contains metadata for the BatchAnnotateImages operation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1OutputConfig`

- The desired output location and metadata.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1Page`

- Detected page from OCR.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1Paragraph`

- Structural unit of text representing a number of words in certain order.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1Position`

- A 3D position in the image, used primarily for Face detection landmarks. A valid Position must have both x and y coordinates. The position coordinates are in the same scale as the original image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1Product`

- A Product contains ReferenceImages.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1ProductKeyValue`

- A product label represented as a key-value pair.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1ProductSearchParams`

- Parameters for a product search request.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1ProductSearchResults`

- Results for a product search request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1ProductSearchResultsGroupedResult`

- Information about the products similar to a single product in a query image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1ProductSearchResultsObjectAnnotation`

- Prediction for what the object in the bounding box is.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1ProductSearchResultsResult`

- Information about a product.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1Property`

- A `Property` consists of a user-supplied name/value pair.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1SafeSearchAnnotation`

- Set of features pertaining to the image, computed by computer vision methods over safe-search verticals (for example, adult, spoof, medical, violence).
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1Symbol`

- A single symbol representation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1TextAnnotation`

- TextAnnotation contains a structured representation of OCR extracted text. The hierarchy of an OCR extracted text structure is like this: TextAnnotation -> Page -> Block -> Paragraph -> Word -> Symbol Each structural component, starting from Page, may further have their own properties. Properties describe detected languages, breaks etc.. Please refer to the TextAnnotation.TextProperty message definition below for more detail.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1TextAnnotationDetectedBreak`

- Detected start or end of a structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1TextAnnotationDetectedLanguage`

- Detected language for a structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1TextAnnotationTextProperty`

- Additional information detected on the structural component.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1TextDetectionParams`

- Parameters for text detections. This is used to control TEXT_DETECTION and DOCUMENT_TEXT_DETECTION features.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1Vertex`

- A vertex represents a 2D point in the image. NOTE: the vertex coordinates are in the same scale as the original image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1WebDetection`

- Relevant information for the image from the Internet.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1WebDetectionParams`

- Parameters for web detection request.
- Version: v1p1beta1

### `GoogleCloudVisionV1p1beta1WebDetectionWebEntity`

- Entity deduced from similar images on the Internet.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1WebDetectionWebImage`

- Metadata for online images.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1WebDetectionWebLabel`

- Label to provide extra metadata for the web detection.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1WebDetectionWebPage`

- Metadata for web pages.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p1beta1Word`

- A word representation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1AnnotateFileRequest`

- A request to annotate one single file, e.g. a PDF, TIFF or GIF file.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1AnnotateFileResponse`

- Response to a single file annotation request. A file may contain one or more images, which individually have their own responses.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1AnnotateImageRequest`

- Request for performing Google Cloud Vision API tasks over a user-provided image, with user-requested features, and with context information.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1AnnotateImageResponse`

- Response to an image annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1AsyncAnnotateFileRequest`

- An offline file annotation request.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1AsyncAnnotateFileResponse`

- The response for a single offline file annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1AsyncBatchAnnotateFilesRequest`

- Multiple async file annotation requests are batched into a single service call.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1AsyncBatchAnnotateFilesResponse`

- Response to an async batch file annotation request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1AsyncBatchAnnotateImagesRequest`

- Request for async image annotation for a list of images.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1BatchAnnotateFilesRequest`

- A list of requests to annotate files using the BatchAnnotateFiles API.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1BatchAnnotateFilesResponse`

- A list of file annotation responses.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1BatchAnnotateImagesRequest`

- Multiple image annotation requests are batched into a single service call.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1BatchAnnotateImagesResponse`

- Response to a batch image annotation request.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1Block`

- Logical element on the page.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1BoundingPoly`

- A bounding polygon for the detected image annotation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1ColorInfo`

- Color information consists of RGB channels, score, and the fraction of the image that the color occupies in the image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1CropHint`

- Single crop hint that is used to generate a new crop when serving an image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1CropHintsAnnotation`

- Set of crop hints that are used to generate new crops when serving images.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1CropHintsParams`

- Parameters for crop hints annotation request.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1DominantColorsAnnotation`

- Set of dominant colors and their corresponding scores.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1EntityAnnotation`

- Set of detected entity features.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1FaceAnnotation`

- A face annotation object contains the results of face detection.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1FaceAnnotationLandmark`

- A face-specific landmark (for example, a face feature). Landmark positions may fall outside the bounds of the image if the face is near one or more edges of the image. Therefore it is NOT guaranteed that `0 <= x < width` or `0 <= y < height`.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1Feature`

- The type of Google Cloud Vision API detection to perform, and the maximum number of results to return for that type. Multiple `Feature` objects can be specified in the `features` list.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1GcsDestination`

- The Google Cloud Storage location where the output will be written to.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1GcsSource`

- The Google Cloud Storage location where the input will be read from.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1Image`

- Client image to perform Google Cloud Vision API tasks over.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1ImageAnnotationContext`

- If an image was produced from a file (e.g. a PDF), this message gives information about the source of that image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1ImageContext`

- Image context and/or feature-specific parameters.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1ImageProperties`

- Stores image properties, such as dominant colors.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1ImageSource`

- External image source (Google Cloud Storage or web URL image location).
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1InputConfig`

- The desired input location and metadata.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1LatLongRect`

- Rectangle determined by min and max `LatLng` pairs.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1LocalizedObjectAnnotation`

- Set of detected objects with bounding boxes.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1LocationInfo`

- Detected entity location information.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1NormalizedVertex`

- A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1OperationMetadata`

- Contains metadata for the BatchAnnotateImages operation.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1OutputConfig`

- The desired output location and metadata.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1Page`

- Detected page from OCR.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1Paragraph`

- Structural unit of text representing a number of words in certain order.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1Position`

- A 3D position in the image, used primarily for Face detection landmarks. A valid Position must have both x and y coordinates. The position coordinates are in the same scale as the original image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1Product`

- A Product contains ReferenceImages.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1ProductKeyValue`

- A product label represented as a key-value pair.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1ProductSearchParams`

- Parameters for a product search request.
- Version: v1p2beta1

### `GoogleCloudVisionV1p2beta1ProductSearchResults`

- Results for a product search request.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1ProductSearchResultsGroupedResult`

- Information about the products similar to a single product in a query image.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1ProductSearchResultsObjectAnnotation`

- Prediction for what the object in the bounding box is.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1ProductSearchResultsResult`

- Information about a product.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### `GoogleCloudVisionV1p2beta1Property`

- A `Property` consists of a user-supplied name/value pair.
- Version: v1 (same fields in v1p2beta1, v1p1beta1)

### Shape of `AddProductToProductSetRequest`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "product": "string"
}
```

### Example `AddProductToProductSetRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `PRODUCT`; replace it with your value.

```json
{
  "product": "PRODUCT"
}
```

## Options / Props

### `AddProductToProductSetRequest` fields

| Field | Type | Description |
|---|---|---|
| `product` | string | Required. The resource name for the Product to be added to this ProductSet. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID` |

### `AnnotateFileRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<Feature>` | Required. Requested features. |
| `imageContext` | ImageContext | Additional context that may accompany the image(s) in the file. |
| `inputConfig` | InputConfig | Required. Information about the input file. |
| `pages` | `array<integer (int32)>` | Pages of the file to perform image annotation. Pages starts from 1, we assume the first page of the file is page 1. At most 5 pages are supported per request. Pages can be negative. Page 1 means the first page. Page 2 means the second page. Page -1 means the last page. Page -2 means the second to the last page. If the file is GIF instead of PDF or TIFF, page refers to GIF frames. If this field is empty, by default the service performs image annotation for the first 5 pages of the file. |

### `AnnotateFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | Status | If set, represents the error message for the failed request. The `responses` field will not be set in this case. |
| `inputConfig` | InputConfig | Information about the file for which this response is generated. |
| `responses` | `array<AnnotateImageResponse>` | Individual responses to images found within the file. This field will be empty if the `error` field is set. |
| `totalPages` | integer (int32) | This field gives the total number of pages in the file. |

### `AnnotateImageRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<Feature>` | Requested features. |
| `image` | Image | The image to be processed. |
| `imageContext` | ImageContext | Additional context that may accompany the image. |

### `AnnotateImageResponse` fields

| Field | Type | Description |
|---|---|---|
| `context` | ImageAnnotationContext | If present, contextual information is needed to understand where this image comes from. |
| `cropHintsAnnotation` | CropHintsAnnotation | If present, crop hints have completed successfully. |
| `error` | Status | If set, represents the error message for the operation. Note that filled-in image annotations are guaranteed to be correct, even when `error` is set. |
| `faceAnnotations` | `array<FaceAnnotation>` | If present, face detection has completed successfully. |
| `fullTextAnnotation` | TextAnnotation | If present, text (OCR) detection or document (OCR) text detection has completed successfully. This annotation provides the structural hierarchy for the OCR detected text. |
| `imagePropertiesAnnotation` | ImageProperties | If present, image properties were extracted successfully. |
| `labelAnnotations` | `array<EntityAnnotation>` | If present, label detection has completed successfully. |
| `landmarkAnnotations` | `array<EntityAnnotation>` | If present, landmark detection has completed successfully. |
| `localizedObjectAnnotations` | `array<LocalizedObjectAnnotation>` | If present, localized object detection has completed successfully. This will be sorted descending by confidence score. |
| `logoAnnotations` | `array<EntityAnnotation>` | If present, logo detection has completed successfully. |
| `productSearchResults` | ProductSearchResults | If present, product search has completed successfully. |
| `safeSearchAnnotation` | SafeSearchAnnotation | If present, safe-search annotation has completed successfully. |
| `textAnnotations` | `array<EntityAnnotation>` | If present, text (OCR) detection has completed successfully. |
| `webDetection` | WebDetection | If present, web detection has completed successfully. |

### `AsyncAnnotateFileRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<Feature>` | Required. Requested features. |
| `imageContext` | ImageContext | Additional context that may accompany the image(s) in the file. |
| `inputConfig` | InputConfig | Required. Information about the input file. |
| `outputConfig` | OutputConfig | Required. The desired output location and metadata (e.g. format). |

### `AsyncAnnotateFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | OutputConfig | The output location and metadata from AsyncAnnotateFileRequest. |

### `AsyncBatchAnnotateFilesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<AsyncAnnotateFileRequest>` | Required. Individual async file annotation requests for this batch. |

### `AsyncBatchAnnotateFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<AsyncAnnotateFileResponse>` | The list of file annotation responses, one for each request in AsyncBatchAnnotateFilesRequest. |

### `AsyncBatchAnnotateImagesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `outputConfig` | OutputConfig | Required. The desired output location and metadata (e.g. format). |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<AnnotateImageRequest>` | Required. Individual image annotation requests for this batch. |

### `AsyncBatchAnnotateImagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | OutputConfig | The output location and metadata from AsyncBatchAnnotateImagesRequest. |

### `BatchAnnotateFilesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<AnnotateFileRequest>` | Required. The list of file annotation requests. Right now we support only one AnnotateFileRequest in BatchAnnotateFilesRequest. |

### `BatchAnnotateFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<AnnotateFileResponse>` | The list of file annotation responses, each response corresponding to each AnnotateFileRequest in BatchAnnotateFilesRequest. |

### `BatchAnnotateImagesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<AnnotateImageRequest>` | Required. Individual image annotation requests for this batch. |

### `BatchAnnotateImagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<AnnotateImageResponse>` | Individual responses to image annotation requests within the batch. |

### `BatchOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The time when the batch request is finished and google.longrunning.Operation.done is set to true. |
| `state` | string enum | The current state of the batch operation. Values: `STATE_UNSPECIFIED`, `PROCESSING`, `SUCCESSFUL`, `FAILED`, `CANCELLED`. |
| `submitTime` | string (google-datetime) | The time when the batch request was submitted to the server. |

### `Block` fields

| Field | Type | Description |
|---|---|---|
| `blockType` | string enum | Detected block type (text, image etc) for this block. Values: `UNKNOWN`, `TEXT`, `TABLE`, `PICTURE`, `RULER`, `BARCODE`. |
| `boundingBox` | BoundingPoly | The bounding box for the block. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results on the block. Range \[0, 1\]. |
| `paragraphs` | `array<Paragraph>` | List of paragraphs in this block (if this blocks is of type text). |
| `property` | TextProperty | Additional information detected for the block. |

### `BoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `normalizedVertices` | `array<NormalizedVertex>` | The bounding polygon normalized vertices. |
| `vertices` | `array<Vertex>` | The bounding polygon vertices. |

### `Color` fields

| Field | Type | Description |
|---|---|---|
| `alpha` | number (float) | The fraction of this color that should be applied to the pixel. That is, the final pixel color is defined by the equation: `pixel color = alpha * (this color) + (1.0 - alpha) * (background color)` This means that a value of 1.0 corresponds to a solid color, whereas a value of 0.0 corresponds to a completely transparent color. This uses a wrapper message rather than a simple float scalar so that it is possible to distinguish between a default value and the value being unset. If omitted, this color object is rendered as a solid color (as if the alpha value had been explicitly given a value of 1.0). |
| `blue` | number (float) | The amount of blue in the color as a value in the interval \[0, 1\]. |
| `green` | number (float) | The amount of green in the color as a value in the interval \[0, 1\]. |
| `red` | number (float) | The amount of red in the color as a value in the interval \[0, 1\]. |

### `ColorInfo` fields

| Field | Type | Description |
|---|---|---|
| `color` | Color | RGB components of the color. |
| `pixelFraction` | number (float) | The fraction of pixels the color occupies in the image. Value in range \[0, 1\]. |
| `score` | number (float) | Image-specific score for this color. Value in range \[0, 1\]. |

### `CropHint` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | BoundingPoly | The bounding polygon for the crop region. The coordinates of the bounding box are in the original image's scale. |
| `confidence` | number (float) | Confidence of this being a salient region. Range \[0, 1\]. |
| `importanceFraction` | number (float) | Fraction of importance of this salient region with respect to the original image. |

### `CropHintsAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `cropHints` | `array<CropHint>` | Crop hint results. |

### `CropHintsParams` fields

| Field | Type | Description |
|---|---|---|
| `aspectRatios` | `array<number (float)>` | Aspect ratios in floats, representing the ratio of the width to the height of the image. For example, if the desired aspect ratio is 4/3, the corresponding float value should be 1.33333. If not specified, the best possible crop is returned. The number of provided aspect ratios is limited to a maximum of 16; any aspect ratios provided after the 16th are ignored. |

### `DetectedBreak` fields

| Field | Type | Description |
|---|---|---|
| `isPrefix` | boolean | True if break prepends the element. |
| `type` | string enum | Detected break type. Values: `UNKNOWN`, `SPACE`, `SURE_SPACE`, `EOL_SURE_SPACE`, `HYPHEN`, `LINE_BREAK`. |

### `DetectedLanguage` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence of detected language. Range \[0, 1\]. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |

### `DominantColorsAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `colors` | `array<ColorInfo>` | RGB color values with their score and pixel fraction. |

### `EntityAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | BoundingPoly | Image region to which this entity belongs. Not produced for `LABEL_DETECTION` features. |
| `confidence` | number (float) | \*\*Deprecated. Use `score` instead.\*\* The accuracy of the entity detection in an image. For example, for an image in which the "Eiffel Tower" entity is detected, this field represents the confidence that there is a tower in the query image. Range \[0, 1\]. |
| `description` | string | Entity textual description, expressed in its `locale` language. |
| `locale` | string | The language code for the locale in which the entity textual `description` is expressed. |
| `locations` | `array<LocationInfo>` | The location information for the detected entity. Multiple `LocationInfo` elements can be present because one location may indicate the location of the scene in the image, and another location may indicate the location of the place where the image was taken. Location information is usually present for landmarks. |
| `mid` | string | Opaque entity ID. Some IDs may be available in Google Knowledge Graph Search API (https://developers.google.com/knowledge-graph/). |
| `properties` | `array<Property>` | Some entities may have optional user-supplied `Property` (name/value) fields, such a score or string that qualifies the entity. |
| `score` | number (float) | Overall score of the result. Range \[0, 1\]. |
| `topicality` | number (float) | The relevancy of the ICA (Image Content Annotation) label to the image. For example, the relevancy of "tower" is likely higher to an image containing the detected "Eiffel Tower" than to an image containing a detected distant towering building, even though the confidence that there is a tower in each image may be the same. Range \[0, 1\]. |

### `FaceAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `angerLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `blurredLikelihood` | string enum | Blurred likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `boundingPoly` | BoundingPoly | The bounding polygon around the face. The coordinates of the bounding box are in the original image's scale. The bounding box is computed to "frame" the face in accordance with human expectations. It is based on the landmarker results. Note that one or more x and/or y coordinates may not be generated in the `BoundingPoly` (the polygon will be unbounded) if only a partial face appears in the image to be annotated. |
| `detectionConfidence` | number (float) | Detection confidence. Range \[0, 1\]. |
| `fdBoundingPoly` | BoundingPoly | The `fd_bounding_poly` bounding polygon is tighter than the `boundingPoly`, and encloses only the skin part of the face. Typically, it is used to eliminate the face from any image analysis that detects the "amount of skin" visible in an image. It is not based on the landmarker results, only on the initial face detection, hence the fd (face detection) prefix. |
| `headwearLikelihood` | string enum | Headwear likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `joyLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `landmarkingConfidence` | number (float) | Face landmarking confidence. Range \[0, 1\]. |
| `landmarks` | `array<Landmark>` | Detected face landmarks. |
| `panAngle` | number (float) | Yaw angle, which indicates the leftward/rightward angle that the face is pointing relative to the vertical plane perpendicular to the image. Range \[-180,180\]. |
| `rollAngle` | number (float) | Roll angle, which indicates the amount of clockwise/anti-clockwise rotation of the face relative to the image vertical about the axis perpendicular to the face. Range \[-180,180\]. |
| `sorrowLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `surpriseLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `tiltAngle` | number (float) | Pitch angle, which indicates the upwards/downwards angle that the face is pointing relative to the image's horizontal plane. Range \[-180,180\]. |
| `underExposedLikelihood` | string enum | Under-exposed likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `Feature` fields

| Field | Type | Description |
|---|---|---|
| `maxResults` | integer (int32) | Maximum number of results of this type. Does not apply to `TEXT_DETECTION`, `DOCUMENT_TEXT_DETECTION`, or `CROP_HINTS`. |
| `model` | string | Model to use for the feature. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". `DOCUMENT_TEXT_DETECTION` and `TEXT_DETECTION` also support "builtin/rc" for the latest release candidate. |
| `type` | string enum | The feature type. Values: `TYPE_UNSPECIFIED`, `FACE_DETECTION`, `LANDMARK_DETECTION`, `LOGO_DETECTION`, `LABEL_DETECTION`, `TEXT_DETECTION`, `DOCUMENT_TEXT_DETECTION`, `SAFE_SEARCH_DETECTION`, `IMAGE_PROPERTIES`, `CROP_HINTS`, `WEB_DETECTION`, `PRODUCT_SEARCH`, `OBJECT_LOCALIZATION`. |

### `GcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Google Cloud Storage URI prefix where the results will be stored. Results will be in JSON format and preceded by its corresponding input URI prefix. This field can either represent a gcs file prefix or gcs directory. In either case, the uri should be unique because in order to get all of the output files, you will need to do a wildcard gcs search on the uri prefix you provide. Examples: \* File Prefix: gs://bucket-name/here/filenameprefix The output files will be created in gs://bucket-name/here/ and the names of the output files will begin with "filenameprefix". \* Directory Prefix: gs://bucket-name/some/location/ The output files will be created in gs://bucket-name/some/location/ and the names of the output files could be anything because there was no filename prefix specified. If multiple outputs, each response is still AnnotateFileResponse, each of which contains some subset of the full list of AnnotateImageResponse. Multiple outputs can happen if, for example, the output JSON is too large and overflows into multiple sharded files. |

### `GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Google Cloud Storage URI for the input file. This must only be a Google Cloud Storage object. Wildcards are not currently supported. |

### `GoogleCloudVisionV1p1beta1AnnotateFileRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudVisionV1p1beta1Feature>` | Required. Requested features. |
| `imageContext` | GoogleCloudVisionV1p1beta1ImageContext | Additional context that may accompany the image(s) in the file. |
| `inputConfig` | GoogleCloudVisionV1p1beta1InputConfig | Required. Information about the input file. |
| `pages` | `array<integer (int32)>` | Pages of the file to perform image annotation. Pages starts from 1, we assume the first page of the file is page 1. At most 5 pages are supported per request. Pages can be negative. Page 1 means the first page. Page 2 means the second page. Page -1 means the last page. Page -2 means the second to the last page. If the file is GIF instead of PDF or TIFF, page refers to GIF frames. If this field is empty, by default the service performs image annotation for the first 5 pages of the file. |

### `GoogleCloudVisionV1p1beta1AnnotateFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | Status | If set, represents the error message for the failed request. The `responses` field will not be set in this case. |
| `inputConfig` | GoogleCloudVisionV1p1beta1InputConfig | Information about the file for which this response is generated. |
| `responses` | `array<GoogleCloudVisionV1p1beta1AnnotateImageResponse>` | Individual responses to images found within the file. This field will be empty if the `error` field is set. |
| `totalPages` | integer (int32) | This field gives the total number of pages in the file. |

### `GoogleCloudVisionV1p1beta1AnnotateImageRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudVisionV1p1beta1Feature>` | Requested features. |
| `image` | GoogleCloudVisionV1p1beta1Image | The image to be processed. |
| `imageContext` | GoogleCloudVisionV1p1beta1ImageContext | Additional context that may accompany the image. |

### `GoogleCloudVisionV1p1beta1AnnotateImageResponse` fields

| Field | Type | Description |
|---|---|---|
| `context` | GoogleCloudVisionV1p1beta1ImageAnnotationContext | If present, contextual information is needed to understand where this image comes from. |
| `cropHintsAnnotation` | GoogleCloudVisionV1p1beta1CropHintsAnnotation | If present, crop hints have completed successfully. |
| `error` | Status | If set, represents the error message for the operation. Note that filled-in image annotations are guaranteed to be correct, even when `error` is set. |
| `faceAnnotations` | `array<GoogleCloudVisionV1p1beta1FaceAnnotation>` | If present, face detection has completed successfully. |
| `fullTextAnnotation` | GoogleCloudVisionV1p1beta1TextAnnotation | If present, text (OCR) detection or document (OCR) text detection has completed successfully. This annotation provides the structural hierarchy for the OCR detected text. |
| `imagePropertiesAnnotation` | GoogleCloudVisionV1p1beta1ImageProperties | If present, image properties were extracted successfully. |
| `labelAnnotations` | `array<GoogleCloudVisionV1p1beta1EntityAnnotation>` | If present, label detection has completed successfully. |
| `landmarkAnnotations` | `array<GoogleCloudVisionV1p1beta1EntityAnnotation>` | If present, landmark detection has completed successfully. |
| `localizedObjectAnnotations` | `array<GoogleCloudVisionV1p1beta1LocalizedObjectAnnotation>` | If present, localized object detection has completed successfully. This will be sorted descending by confidence score. |
| `logoAnnotations` | `array<GoogleCloudVisionV1p1beta1EntityAnnotation>` | If present, logo detection has completed successfully. |
| `productSearchResults` | GoogleCloudVisionV1p1beta1ProductSearchResults | If present, product search has completed successfully. |
| `safeSearchAnnotation` | GoogleCloudVisionV1p1beta1SafeSearchAnnotation | If present, safe-search annotation has completed successfully. |
| `textAnnotations` | `array<GoogleCloudVisionV1p1beta1EntityAnnotation>` | If present, text (OCR) detection has completed successfully. |
| `webDetection` | GoogleCloudVisionV1p1beta1WebDetection | If present, web detection has completed successfully. |

### `GoogleCloudVisionV1p1beta1AsyncAnnotateFileRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudVisionV1p1beta1Feature>` | Required. Requested features. |
| `imageContext` | GoogleCloudVisionV1p1beta1ImageContext | Additional context that may accompany the image(s) in the file. |
| `inputConfig` | GoogleCloudVisionV1p1beta1InputConfig | Required. Information about the input file. |
| `outputConfig` | GoogleCloudVisionV1p1beta1OutputConfig | Required. The desired output location and metadata (e.g. format). |

### `GoogleCloudVisionV1p1beta1AsyncAnnotateFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | GoogleCloudVisionV1p1beta1OutputConfig | The output location and metadata from AsyncAnnotateFileRequest. |

### `GoogleCloudVisionV1p1beta1AsyncBatchAnnotateFilesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<GoogleCloudVisionV1p1beta1AsyncAnnotateFileRequest>` | Required. Individual async file annotation requests for this batch. |

### `GoogleCloudVisionV1p1beta1AsyncBatchAnnotateFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<GoogleCloudVisionV1p1beta1AsyncAnnotateFileResponse>` | The list of file annotation responses, one for each request in AsyncBatchAnnotateFilesRequest. |

### `GoogleCloudVisionV1p1beta1AsyncBatchAnnotateImagesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `outputConfig` | GoogleCloudVisionV1p1beta1OutputConfig | Required. The desired output location and metadata (e.g. format). |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<GoogleCloudVisionV1p1beta1AnnotateImageRequest>` | Required. Individual image annotation requests for this batch. |

### `GoogleCloudVisionV1p1beta1BatchAnnotateFilesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<GoogleCloudVisionV1p1beta1AnnotateFileRequest>` | Required. The list of file annotation requests. Right now we support only one AnnotateFileRequest in BatchAnnotateFilesRequest. |

### `GoogleCloudVisionV1p1beta1BatchAnnotateFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<GoogleCloudVisionV1p1beta1AnnotateFileResponse>` | The list of file annotation responses, each response corresponding to each AnnotateFileRequest in BatchAnnotateFilesRequest. |

### `GoogleCloudVisionV1p1beta1BatchAnnotateImagesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<GoogleCloudVisionV1p1beta1AnnotateImageRequest>` | Required. Individual image annotation requests for this batch. |

### `GoogleCloudVisionV1p1beta1BatchAnnotateImagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<GoogleCloudVisionV1p1beta1AnnotateImageResponse>` | Individual responses to image annotation requests within the batch. |

### `GoogleCloudVisionV1p1beta1Block` fields

| Field | Type | Description |
|---|---|---|
| `blockType` | string enum | Detected block type (text, image etc) for this block. Values: `UNKNOWN`, `TEXT`, `TABLE`, `PICTURE`, `RULER`, `BARCODE`. |
| `boundingBox` | GoogleCloudVisionV1p1beta1BoundingPoly | The bounding box for the block. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results on the block. Range \[0, 1\]. |
| `paragraphs` | `array<GoogleCloudVisionV1p1beta1Paragraph>` | List of paragraphs in this block (if this blocks is of type text). |
| `property` | GoogleCloudVisionV1p1beta1TextAnnotationTextProperty | Additional information detected for the block. |

### `GoogleCloudVisionV1p1beta1BoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `normalizedVertices` | `array<GoogleCloudVisionV1p1beta1NormalizedVertex>` | The bounding polygon normalized vertices. |
| `vertices` | `array<GoogleCloudVisionV1p1beta1Vertex>` | The bounding polygon vertices. |

### `GoogleCloudVisionV1p1beta1ColorInfo` fields

| Field | Type | Description |
|---|---|---|
| `color` | Color | RGB components of the color. |
| `pixelFraction` | number (float) | The fraction of pixels the color occupies in the image. Value in range \[0, 1\]. |
| `score` | number (float) | Image-specific score for this color. Value in range \[0, 1\]. |

### `GoogleCloudVisionV1p1beta1CropHint` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p1beta1BoundingPoly | The bounding polygon for the crop region. The coordinates of the bounding box are in the original image's scale. |
| `confidence` | number (float) | Confidence of this being a salient region. Range \[0, 1\]. |
| `importanceFraction` | number (float) | Fraction of importance of this salient region with respect to the original image. |

### `GoogleCloudVisionV1p1beta1CropHintsAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `cropHints` | `array<GoogleCloudVisionV1p1beta1CropHint>` | Crop hint results. |

### `GoogleCloudVisionV1p1beta1CropHintsParams` fields

| Field | Type | Description |
|---|---|---|
| `aspectRatios` | `array<number (float)>` | Aspect ratios in floats, representing the ratio of the width to the height of the image. For example, if the desired aspect ratio is 4/3, the corresponding float value should be 1.33333. If not specified, the best possible crop is returned. The number of provided aspect ratios is limited to a maximum of 16; any aspect ratios provided after the 16th are ignored. |

### `GoogleCloudVisionV1p1beta1DominantColorsAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `colors` | `array<GoogleCloudVisionV1p1beta1ColorInfo>` | RGB color values with their score and pixel fraction. |

### `GoogleCloudVisionV1p1beta1EntityAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p1beta1BoundingPoly | Image region to which this entity belongs. Not produced for `LABEL_DETECTION` features. |
| `confidence` | number (float) | \*\*Deprecated. Use `score` instead.\*\* The accuracy of the entity detection in an image. For example, for an image in which the "Eiffel Tower" entity is detected, this field represents the confidence that there is a tower in the query image. Range \[0, 1\]. |
| `description` | string | Entity textual description, expressed in its `locale` language. |
| `locale` | string | The language code for the locale in which the entity textual `description` is expressed. |
| `locations` | `array<GoogleCloudVisionV1p1beta1LocationInfo>` | The location information for the detected entity. Multiple `LocationInfo` elements can be present because one location may indicate the location of the scene in the image, and another location may indicate the location of the place where the image was taken. Location information is usually present for landmarks. |
| `mid` | string | Opaque entity ID. Some IDs may be available in Google Knowledge Graph Search API (https://developers.google.com/knowledge-graph/). |
| `properties` | `array<GoogleCloudVisionV1p1beta1Property>` | Some entities may have optional user-supplied `Property` (name/value) fields, such a score or string that qualifies the entity. |
| `score` | number (float) | Overall score of the result. Range \[0, 1\]. |
| `topicality` | number (float) | The relevancy of the ICA (Image Content Annotation) label to the image. For example, the relevancy of "tower" is likely higher to an image containing the detected "Eiffel Tower" than to an image containing a detected distant towering building, even though the confidence that there is a tower in each image may be the same. Range \[0, 1\]. |

### `GoogleCloudVisionV1p1beta1FaceAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `angerLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `blurredLikelihood` | string enum | Blurred likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `boundingPoly` | GoogleCloudVisionV1p1beta1BoundingPoly | The bounding polygon around the face. The coordinates of the bounding box are in the original image's scale. The bounding box is computed to "frame" the face in accordance with human expectations. It is based on the landmarker results. Note that one or more x and/or y coordinates may not be generated in the `BoundingPoly` (the polygon will be unbounded) if only a partial face appears in the image to be annotated. |
| `detectionConfidence` | number (float) | Detection confidence. Range \[0, 1\]. |
| `fdBoundingPoly` | GoogleCloudVisionV1p1beta1BoundingPoly | The `fd_bounding_poly` bounding polygon is tighter than the `boundingPoly`, and encloses only the skin part of the face. Typically, it is used to eliminate the face from any image analysis that detects the "amount of skin" visible in an image. It is not based on the landmarker results, only on the initial face detection, hence the fd (face detection) prefix. |
| `headwearLikelihood` | string enum | Headwear likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `joyLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `landmarkingConfidence` | number (float) | Face landmarking confidence. Range \[0, 1\]. |
| `landmarks` | `array<GoogleCloudVisionV1p1beta1FaceAnnotationLandmark>` | Detected face landmarks. |
| `panAngle` | number (float) | Yaw angle, which indicates the leftward/rightward angle that the face is pointing relative to the vertical plane perpendicular to the image. Range \[-180,180\]. |
| `rollAngle` | number (float) | Roll angle, which indicates the amount of clockwise/anti-clockwise rotation of the face relative to the image vertical about the axis perpendicular to the face. Range \[-180,180\]. |
| `sorrowLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `surpriseLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `tiltAngle` | number (float) | Pitch angle, which indicates the upwards/downwards angle that the face is pointing relative to the image's horizontal plane. Range \[-180,180\]. |
| `underExposedLikelihood` | string enum | Under-exposed likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `GoogleCloudVisionV1p1beta1FaceAnnotationLandmark` fields

| Field | Type | Description |
|---|---|---|
| `position` | GoogleCloudVisionV1p1beta1Position | Face landmark position. |
| `type` | string enum | Face landmark type. Values: `UNKNOWN_LANDMARK`, `LEFT_EYE`, `RIGHT_EYE`, `LEFT_OF_LEFT_EYEBROW`, `RIGHT_OF_LEFT_EYEBROW`, `LEFT_OF_RIGHT_EYEBROW`, `RIGHT_OF_RIGHT_EYEBROW`, `MIDPOINT_BETWEEN_EYES`, `NOSE_TIP`, `UPPER_LIP`, `LOWER_LIP`, `MOUTH_LEFT`, `MOUTH_RIGHT`, `MOUTH_CENTER`, `NOSE_BOTTOM_RIGHT`, `NOSE_BOTTOM_LEFT`, `NOSE_BOTTOM_CENTER`, `LEFT_EYE_TOP_BOUNDARY`, `LEFT_EYE_RIGHT_CORNER`, `LEFT_EYE_BOTTOM_BOUNDARY`, `LEFT_EYE_LEFT_CORNER`, `RIGHT_EYE_TOP_BOUNDARY`, `RIGHT_EYE_RIGHT_CORNER`, `RIGHT_EYE_BOTTOM_BOUNDARY`, `RIGHT_EYE_LEFT_CORNER`, `LEFT_EYEBROW_UPPER_MIDPOINT`, `RIGHT_EYEBROW_UPPER_MIDPOINT`, `LEFT_EAR_TRAGION`, `RIGHT_EAR_TRAGION`, `LEFT_EYE_PUPIL`, `RIGHT_EYE_PUPIL`, `FOREHEAD_GLABELLA`, `CHIN_GNATHION`, `CHIN_LEFT_GONION`, `CHIN_RIGHT_GONION`, `LEFT_CHEEK_CENTER`, `RIGHT_CHEEK_CENTER`. |

### `GoogleCloudVisionV1p1beta1Feature` fields

| Field | Type | Description |
|---|---|---|
| `maxResults` | integer (int32) | Maximum number of results of this type. Does not apply to `TEXT_DETECTION`, `DOCUMENT_TEXT_DETECTION`, or `CROP_HINTS`. |
| `model` | string | Model to use for the feature. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". `DOCUMENT_TEXT_DETECTION` and `TEXT_DETECTION` also support "builtin/rc" for the latest release candidate. |
| `type` | string enum | The feature type. Values: `TYPE_UNSPECIFIED`, `FACE_DETECTION`, `LANDMARK_DETECTION`, `LOGO_DETECTION`, `LABEL_DETECTION`, `TEXT_DETECTION`, `DOCUMENT_TEXT_DETECTION`, `SAFE_SEARCH_DETECTION`, `IMAGE_PROPERTIES`, `CROP_HINTS`, `WEB_DETECTION`, `PRODUCT_SEARCH`, `OBJECT_LOCALIZATION`. |

### `GoogleCloudVisionV1p1beta1GcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Google Cloud Storage URI prefix where the results will be stored. Results will be in JSON format and preceded by its corresponding input URI prefix. This field can either represent a gcs file prefix or gcs directory. In either case, the uri should be unique because in order to get all of the output files, you will need to do a wildcard gcs search on the uri prefix you provide. Examples: \* File Prefix: gs://bucket-name/here/filenameprefix The output files will be created in gs://bucket-name/here/ and the names of the output files will begin with "filenameprefix". \* Directory Prefix: gs://bucket-name/some/location/ The output files will be created in gs://bucket-name/some/location/ and the names of the output files could be anything because there was no filename prefix specified. If multiple outputs, each response is still AnnotateFileResponse, each of which contains some subset of the full list of AnnotateImageResponse. Multiple outputs can happen if, for example, the output JSON is too large and overflows into multiple sharded files. |

### `GoogleCloudVisionV1p1beta1GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Google Cloud Storage URI for the input file. This must only be a Google Cloud Storage object. Wildcards are not currently supported. |

### `GoogleCloudVisionV1p1beta1Image` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | Image content, represented as a stream of bytes. Note: As with all `bytes` fields, protobuffers use a pure binary representation, whereas JSON representations use base64. Currently, this field only works for BatchAnnotateImages requests. It does not work for AsyncBatchAnnotateImages requests. |
| `source` | GoogleCloudVisionV1p1beta1ImageSource | Google Cloud Storage image location, or publicly-accessible image URL. If both `content` and `source` are provided for an image, `content` takes precedence and is used to perform the image annotation request. |

### `GoogleCloudVisionV1p1beta1ImageAnnotationContext` fields

| Field | Type | Description |
|---|---|---|
| `pageNumber` | integer (int32) | If the file was a PDF or TIFF, this field gives the page number within the file used to produce the image. |
| `uri` | string | The URI of the file used to produce the image. |

### `GoogleCloudVisionV1p1beta1ImageContext` fields

| Field | Type | Description |
|---|---|---|
| `cropHintsParams` | GoogleCloudVisionV1p1beta1CropHintsParams | Parameters for crop hints annotation request. |
| `languageHints` | `array<string>` | List of languages to use for TEXT_DETECTION. In most cases, an empty value yields the best results since it enables automatic language detection. For languages based on the Latin alphabet, setting `language_hints` is not needed. In rare cases, when the language of the text in the image is known, setting a hint will help get better results (although it will be a significant hindrance if the hint is wrong). Text detection returns an error if one or more of the specified languages is not one of the supported languages (https://cloud.google.com/vision/docs/languages). |
| `latLongRect` | GoogleCloudVisionV1p1beta1LatLongRect | Not used. |
| `productSearchParams` | GoogleCloudVisionV1p1beta1ProductSearchParams | Parameters for product search. |
| `textDetectionParams` | GoogleCloudVisionV1p1beta1TextDetectionParams | Parameters for text detection and document text detection. |
| `webDetectionParams` | GoogleCloudVisionV1p1beta1WebDetectionParams | Parameters for web detection. |

### `GoogleCloudVisionV1p1beta1ImageProperties` fields

| Field | Type | Description |
|---|---|---|
| `dominantColors` | GoogleCloudVisionV1p1beta1DominantColorsAnnotation | If present, dominant colors completed successfully. |

### `GoogleCloudVisionV1p1beta1ImageSource` fields

| Field | Type | Description |
|---|---|---|
| `gcsImageUri` | string | \*\*Use `image_uri` instead.\*\* The Google Cloud Storage URI of the form `gs://bucket_name/object_name`. Object versioning is not supported. See Google Cloud Storage Request URIs (https://cloud.google.com/storage/docs/reference-uris) for more info. |
| `imageUri` | string | The URI of the source image. Can be either: 1. A Google Cloud Storage URI of the form `gs://bucket_name/object_name`. Object versioning is not supported. See Google Cloud Storage Request URIs (https://cloud.google.com/storage/docs/reference-uris) for more info. 2. A publicly-accessible image HTTP/HTTPS URL. When fetching images from HTTP/HTTPS URLs, Google cannot guarantee that the request will be completed. Your request may fail if the specified host denies the request (e.g. due to request throttling or DOS prevention), or if Google throttles requests to the site for abuse prevention. You should not depend on externally-hosted images for production applications. When both `gcs_image_uri` and `image_uri` are specified, `image_uri` takes precedence. |

### `GoogleCloudVisionV1p1beta1InputConfig` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | File content, represented as a stream of bytes. Note: As with all `bytes` fields, protobuffers use a pure binary representation, whereas JSON representations use base64. Currently, this field only works for BatchAnnotateFiles requests. It does not work for AsyncBatchAnnotateFiles requests. |
| `gcsSource` | GoogleCloudVisionV1p1beta1GcsSource | The Google Cloud Storage location to read the input from. |
| `mimeType` | string | The type of the file. Currently only "application/pdf", "image/tiff" and "image/gif" are supported. Wildcards are not supported. |

### `GoogleCloudVisionV1p1beta1LatLongRect` fields

| Field | Type | Description |
|---|---|---|
| `maxLatLng` | LatLng | Max lat/long pair. |
| `minLatLng` | LatLng | Min lat/long pair. |

### `GoogleCloudVisionV1p1beta1LocalizedObjectAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p1beta1BoundingPoly | Image region to which this object belongs. This must be populated. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |
| `mid` | string | Object ID that should align with EntityAnnotation mid. |
| `name` | string | Object name, expressed in its `language_code` language. |
| `score` | number (float) | Score of the result. Range \[0, 1\]. |

### `GoogleCloudVisionV1p1beta1LocationInfo` fields

| Field | Type | Description |
|---|---|---|
| `latLng` | LatLng | lat/long location coordinates. |

### `GoogleCloudVisionV1p1beta1NormalizedVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |

### `GoogleCloudVisionV1p1beta1OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time when the batch request was received. |
| `state` | string enum | Current state of the batch operation. Values: `STATE_UNSPECIFIED`, `CREATED`, `RUNNING`, `DONE`, `CANCELLED`. |
| `updateTime` | string (google-datetime) | The time when the operation result was last updated. |

### `GoogleCloudVisionV1p1beta1OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `batchSize` | integer (int32) | The max number of response protos to put into each output JSON file on Google Cloud Storage. The valid range is \[1, 100\]. If not specified, the default value is 20. For example, for one pdf file with 100 pages, 100 response protos will be generated. If `batch_size` = 20, then 5 json files each containing 20 response protos will be written under the prefix `gcs_destination`.`uri`. Currently, batch_size only applies to GcsDestination, with potential future support for other output configurations. |
| `gcsDestination` | GoogleCloudVisionV1p1beta1GcsDestination | The Google Cloud Storage location to write the output(s) to. |

### `GoogleCloudVisionV1p1beta1Page` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudVisionV1p1beta1Block>` | List of blocks of text, images etc on this page. |
| `confidence` | number (float) | Confidence of the OCR results on the page. Range \[0, 1\]. |
| `height` | integer (int32) | Page height. For PDFs the unit is points. For images (including TIFFs) the unit is pixels. |
| `property` | GoogleCloudVisionV1p1beta1TextAnnotationTextProperty | Additional information detected on the page. |
| `width` | integer (int32) | Page width. For PDFs the unit is points. For images (including TIFFs) the unit is pixels. |

### `GoogleCloudVisionV1p1beta1Paragraph` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p1beta1BoundingPoly | The bounding box for the paragraph. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the paragraph. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p1beta1TextAnnotationTextProperty | Additional information detected for the paragraph. |
| `words` | `array<GoogleCloudVisionV1p1beta1Word>` | List of all words in this paragraph. |

### `GoogleCloudVisionV1p1beta1Position` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |
| `z` | number (float) | Z coordinate (or depth). |

### `GoogleCloudVisionV1p1beta1Product` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | User-provided metadata to be stored with this product. Must be at most 4096 characters long. |
| `displayName` | string | The user-provided name for this Product. Must not be empty. Must be at most 4096 characters long. |
| `name` | string | The resource name of the product. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID`. This field is ignored when creating a product. |
| `productCategory` | string | Immutable. The category for the product identified by the reference image. This should be one of "homegoods-v2", "apparel-v2", "toys-v2", "packagedgoods-v1" or "general-v1". The legacy categories "homegoods", "apparel", and "toys" are still supported, but these should not be used for new products. |
| `productLabels` | `array<GoogleCloudVisionV1p1beta1ProductKeyValue>` | Key-value pairs that can be attached to a product. At query time, constraints can be specified based on the product_labels. Note that integer values can be provided as strings, e.g. "1199". Only strings with integer values can match a range-based restriction which is to be supported soon. Multiple values can be assigned to the same key. One product may have up to 500 product_labels. Notice that the total number of distinct product_labels over all products in one ProductSet cannot exceed 1M, otherwise the product search pipeline will refuse to work for that ProductSet. |

### `GoogleCloudVisionV1p1beta1ProductKeyValue` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | The key of the label attached to the product. Cannot be empty and cannot exceed 128 bytes. |
| `value` | string | The value of the label attached to the product. Cannot be empty and cannot exceed 128 bytes. |

### `GoogleCloudVisionV1p1beta1ProductSearchParams` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p1beta1BoundingPoly | The bounding polygon around the area of interest in the image. If it is not specified, system discretion will be applied. |
| `filter` | string | The filtering expression. This can be used to restrict search results based on Product labels. We currently support an AND of OR of key-value expressions, where each expression within an OR must have the same key. An '=' should be used to connect the key and value. For example, "(color = red OR color = blue) AND brand = Google" is acceptable, but "(color = red OR brand = Google)" is not acceptable. "color: red" is not acceptable because it uses a ':' instead of an '='. |
| `productCategories` | `array<string>` | The list of product categories to search in. Currently, we only consider the first category, and either "homegoods-v2", "apparel-v2", "toys-v2", "packagedgoods-v1", or "general-v1" should be specified. The legacy categories "homegoods", "apparel", and "toys" are still supported but will be deprecated. For new products, please use "homegoods-v2", "apparel-v2", or "toys-v2" for better product search accuracy. It is recommended to migrate existing products to these categories as well. |
| `productSet` | string | The resource name of a ProductSet to be searched for similar images. Format is: `projects/PROJECT_ID/locations/LOC_ID/productSets/PRODUCT_SET_ID`. |

### `GoogleCloudVisionV1p1beta1ProductSearchResults` fields

| Field | Type | Description |
|---|---|---|
| `indexTime` | string (google-datetime) | Timestamp of the index which provided these results. Products added to the product set and products removed from the product set after this time are not reflected in the current results. |
| `productGroupedResults` | `array<GoogleCloudVisionV1p1beta1ProductSearchResultsGroupedResult>` | List of results grouped by products detected in the query image. Each entry corresponds to one bounding polygon in the query image, and contains the matching products specific to that region. There may be duplicate product matches in the union of all the per-product results. |
| `results` | `array<GoogleCloudVisionV1p1beta1ProductSearchResultsResult>` | List of results, one for each product match. |

### `GoogleCloudVisionV1p1beta1ProductSearchResultsGroupedResult` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p1beta1BoundingPoly | The bounding polygon around the product detected in the query image. |
| `objectAnnotations` | `array<GoogleCloudVisionV1p1beta1ProductSearchResultsObjectAnnotation>` | List of generic predictions for the object in the bounding box. |
| `results` | `array<GoogleCloudVisionV1p1beta1ProductSearchResultsResult>` | List of results, one for each product match. |

### `GoogleCloudVisionV1p1beta1ProductSearchResultsObjectAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |
| `mid` | string | Object ID that should align with EntityAnnotation mid. |
| `name` | string | Object name, expressed in its `language_code` language. |
| `score` | number (float) | Score of the result. Range \[0, 1\]. |

### `GoogleCloudVisionV1p1beta1ProductSearchResultsResult` fields

| Field | Type | Description |
|---|---|---|
| `image` | string | The resource name of the image from the product that is the closest match to the query. |
| `product` | GoogleCloudVisionV1p1beta1Product | The Product. |
| `score` | number (float) | A confidence level on the match, ranging from 0 (no confidence) to 1 (full confidence). |

### `GoogleCloudVisionV1p1beta1Property` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the property. |
| `uint64Value` | string (uint64) | Value of numeric properties. |
| `value` | string | Value of the property. |

### `GoogleCloudVisionV1p1beta1SafeSearchAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `adult` | string enum | Represents the adult content likelihood for the image. Adult content may contain elements such as nudity, pornographic images or cartoons, or sexual activities. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `medical` | string enum | Likelihood that this is a medical image. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `racy` | string enum | Likelihood that the request image contains racy content. Racy content may include (but is not limited to) skimpy or sheer clothing, strategically covered nudity, lewd or provocative poses, or close-ups of sensitive body areas. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `spoof` | string enum | Spoof likelihood. The likelihood that an modification was made to the image's canonical version to make it appear funny or offensive. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `violence` | string enum | Likelihood that this image contains violent content. Violent content may include death, serious harm, or injury to individuals or groups of individuals. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `GoogleCloudVisionV1p1beta1Symbol` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p1beta1BoundingPoly | The bounding box for the symbol. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the symbol. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p1beta1TextAnnotationTextProperty | Additional information detected for the symbol. |
| `text` | string | The actual UTF-8 representation of the symbol. |

### `GoogleCloudVisionV1p1beta1TextAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `pages` | `array<GoogleCloudVisionV1p1beta1Page>` | List of pages detected by OCR. |
| `text` | string | UTF-8 text detected on the pages. |

### `GoogleCloudVisionV1p1beta1TextAnnotationDetectedBreak` fields

| Field | Type | Description |
|---|---|---|
| `isPrefix` | boolean | True if break prepends the element. |
| `type` | string enum | Detected break type. Values: `UNKNOWN`, `SPACE`, `SURE_SPACE`, `EOL_SURE_SPACE`, `HYPHEN`, `LINE_BREAK`. |

### `GoogleCloudVisionV1p1beta1TextAnnotationDetectedLanguage` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence of detected language. Range \[0, 1\]. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |

### `GoogleCloudVisionV1p1beta1TextAnnotationTextProperty` fields

| Field | Type | Description |
|---|---|---|
| `detectedBreak` | GoogleCloudVisionV1p1beta1TextAnnotationDetectedBreak | Detected start or end of a text segment. |
| `detectedLanguages` | `array<GoogleCloudVisionV1p1beta1TextAnnotationDetectedLanguage>` | A list of detected languages together with confidence. |

### `GoogleCloudVisionV1p1beta1TextDetectionParams` fields

| Field | Type | Description |
|---|---|---|
| `advancedOcrOptions` | `array<string>` | A list of advanced OCR options to further fine-tune OCR behavior. Current valid values are: - `legacy_layout`: a heuristics layout detection algorithm, which serves as an alternative to the current ML-based layout detection algorithm. Customers can choose the best suitable layout algorithm based on their situation. |
| `enableTextDetectionConfidenceScore` | boolean | By default, Cloud Vision API only includes confidence score for DOCUMENT_TEXT_DETECTION result. Set the flag to true to include confidence score for TEXT_DETECTION as well. |

### `GoogleCloudVisionV1p1beta1Vertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | integer (int32) | X coordinate. |
| `y` | integer (int32) | Y coordinate. |

### `GoogleCloudVisionV1p1beta1WebDetection` fields

| Field | Type | Description |
|---|---|---|
| `bestGuessLabels` | `array<GoogleCloudVisionV1p1beta1WebDetectionWebLabel>` | The service's best guess as to the topic of the request image. Inferred from similar images on the open web. |
| `fullMatchingImages` | `array<GoogleCloudVisionV1p1beta1WebDetectionWebImage>` | Fully matching images from the Internet. Can include resized copies of the query image. |
| `pagesWithMatchingImages` | `array<GoogleCloudVisionV1p1beta1WebDetectionWebPage>` | Web pages containing the matching images from the Internet. |
| `partialMatchingImages` | `array<GoogleCloudVisionV1p1beta1WebDetectionWebImage>` | Partial matching images from the Internet. Those images are similar enough to share some key-point features. For example an original image will likely have partial matching for its crops. |
| `visuallySimilarImages` | `array<GoogleCloudVisionV1p1beta1WebDetectionWebImage>` | The visually similar image results. |
| `webEntities` | `array<GoogleCloudVisionV1p1beta1WebDetectionWebEntity>` | Deduced entities from similar images on the Internet. |

### `GoogleCloudVisionV1p1beta1WebDetectionParams` fields

| Field | Type | Description |
|---|---|---|
| `includeGeoResults` | boolean | This field has no effect on results. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudVisionV1p1beta1WebDetectionWebEntity` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Canonical description of the entity, in English. |
| `entityId` | string | Opaque entity ID. |
| `score` | number (float) | Overall relevancy score for the entity. Not normalized and not comparable across different image queries. |

### `GoogleCloudVisionV1p1beta1WebDetectionWebImage` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | (Deprecated) Overall relevancy score for the image. |
| `url` | string | The result image URL. |

### `GoogleCloudVisionV1p1beta1WebDetectionWebLabel` fields

| Field | Type | Description |
|---|---|---|
| `label` | string | Label for extra metadata. |
| `languageCode` | string | The BCP-47 language code for `label`, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |

### `GoogleCloudVisionV1p1beta1WebDetectionWebPage` fields

| Field | Type | Description |
|---|---|---|
| `fullMatchingImages` | `array<GoogleCloudVisionV1p1beta1WebDetectionWebImage>` | Fully matching images on the page. Can include resized copies of the query image. |
| `pageTitle` | string | Title for the web page, may contain HTML markups. |
| `partialMatchingImages` | `array<GoogleCloudVisionV1p1beta1WebDetectionWebImage>` | Partial matching images on the page. Those images are similar enough to share some key-point features. For example an original image will likely have partial matching for its crops. |
| `score` | number (float) | (Deprecated) Overall relevancy score for the web page. |
| `url` | string | The result web page URL. |

### `GoogleCloudVisionV1p1beta1Word` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p1beta1BoundingPoly | The bounding box for the word. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the word. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p1beta1TextAnnotationTextProperty | Additional information detected for the word. |
| `symbols` | `array<GoogleCloudVisionV1p1beta1Symbol>` | List of symbols in the word. The order of the symbols follows the natural reading order. |

### `GoogleCloudVisionV1p2beta1AnnotateFileRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudVisionV1p2beta1Feature>` | Required. Requested features. |
| `imageContext` | GoogleCloudVisionV1p2beta1ImageContext | Additional context that may accompany the image(s) in the file. |
| `inputConfig` | GoogleCloudVisionV1p2beta1InputConfig | Required. Information about the input file. |
| `pages` | `array<integer (int32)>` | Pages of the file to perform image annotation. Pages starts from 1, we assume the first page of the file is page 1. At most 5 pages are supported per request. Pages can be negative. Page 1 means the first page. Page 2 means the second page. Page -1 means the last page. Page -2 means the second to the last page. If the file is GIF instead of PDF or TIFF, page refers to GIF frames. If this field is empty, by default the service performs image annotation for the first 5 pages of the file. |

### `GoogleCloudVisionV1p2beta1AnnotateFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | Status | If set, represents the error message for the failed request. The `responses` field will not be set in this case. |
| `inputConfig` | GoogleCloudVisionV1p2beta1InputConfig | Information about the file for which this response is generated. |
| `responses` | `array<GoogleCloudVisionV1p2beta1AnnotateImageResponse>` | Individual responses to images found within the file. This field will be empty if the `error` field is set. |
| `totalPages` | integer (int32) | This field gives the total number of pages in the file. |

### `GoogleCloudVisionV1p2beta1AnnotateImageRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudVisionV1p2beta1Feature>` | Requested features. |
| `image` | GoogleCloudVisionV1p2beta1Image | The image to be processed. |
| `imageContext` | GoogleCloudVisionV1p2beta1ImageContext | Additional context that may accompany the image. |

### `GoogleCloudVisionV1p2beta1AnnotateImageResponse` fields

| Field | Type | Description |
|---|---|---|
| `context` | GoogleCloudVisionV1p2beta1ImageAnnotationContext | If present, contextual information is needed to understand where this image comes from. |
| `cropHintsAnnotation` | GoogleCloudVisionV1p2beta1CropHintsAnnotation | If present, crop hints have completed successfully. |
| `error` | Status | If set, represents the error message for the operation. Note that filled-in image annotations are guaranteed to be correct, even when `error` is set. |
| `faceAnnotations` | `array<GoogleCloudVisionV1p2beta1FaceAnnotation>` | If present, face detection has completed successfully. |
| `fullTextAnnotation` | GoogleCloudVisionV1p2beta1TextAnnotation | If present, text (OCR) detection or document (OCR) text detection has completed successfully. This annotation provides the structural hierarchy for the OCR detected text. |
| `imagePropertiesAnnotation` | GoogleCloudVisionV1p2beta1ImageProperties | If present, image properties were extracted successfully. |
| `labelAnnotations` | `array<GoogleCloudVisionV1p2beta1EntityAnnotation>` | If present, label detection has completed successfully. |
| `landmarkAnnotations` | `array<GoogleCloudVisionV1p2beta1EntityAnnotation>` | If present, landmark detection has completed successfully. |
| `localizedObjectAnnotations` | `array<GoogleCloudVisionV1p2beta1LocalizedObjectAnnotation>` | If present, localized object detection has completed successfully. This will be sorted descending by confidence score. |
| `logoAnnotations` | `array<GoogleCloudVisionV1p2beta1EntityAnnotation>` | If present, logo detection has completed successfully. |
| `productSearchResults` | GoogleCloudVisionV1p2beta1ProductSearchResults | If present, product search has completed successfully. |
| `safeSearchAnnotation` | GoogleCloudVisionV1p2beta1SafeSearchAnnotation | If present, safe-search annotation has completed successfully. |
| `textAnnotations` | `array<GoogleCloudVisionV1p2beta1EntityAnnotation>` | If present, text (OCR) detection has completed successfully. |
| `webDetection` | GoogleCloudVisionV1p2beta1WebDetection | If present, web detection has completed successfully. |

### `GoogleCloudVisionV1p2beta1AsyncAnnotateFileRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudVisionV1p2beta1Feature>` | Required. Requested features. |
| `imageContext` | GoogleCloudVisionV1p2beta1ImageContext | Additional context that may accompany the image(s) in the file. |
| `inputConfig` | GoogleCloudVisionV1p2beta1InputConfig | Required. Information about the input file. |
| `outputConfig` | GoogleCloudVisionV1p2beta1OutputConfig | Required. The desired output location and metadata (e.g. format). |

### `GoogleCloudVisionV1p2beta1AsyncAnnotateFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | GoogleCloudVisionV1p2beta1OutputConfig | The output location and metadata from AsyncAnnotateFileRequest. |

### `GoogleCloudVisionV1p2beta1AsyncBatchAnnotateFilesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<GoogleCloudVisionV1p2beta1AsyncAnnotateFileRequest>` | Required. Individual async file annotation requests for this batch. |

### `GoogleCloudVisionV1p2beta1AsyncBatchAnnotateFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<GoogleCloudVisionV1p2beta1AsyncAnnotateFileResponse>` | The list of file annotation responses, one for each request in AsyncBatchAnnotateFilesRequest. |

### `GoogleCloudVisionV1p2beta1AsyncBatchAnnotateImagesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `outputConfig` | GoogleCloudVisionV1p2beta1OutputConfig | Required. The desired output location and metadata (e.g. format). |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<GoogleCloudVisionV1p2beta1AnnotateImageRequest>` | Required. Individual image annotation requests for this batch. |

### `GoogleCloudVisionV1p2beta1BatchAnnotateFilesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<GoogleCloudVisionV1p2beta1AnnotateFileRequest>` | Required. The list of file annotation requests. Right now we support only one AnnotateFileRequest in BatchAnnotateFilesRequest. |

### `GoogleCloudVisionV1p2beta1BatchAnnotateFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<GoogleCloudVisionV1p2beta1AnnotateFileResponse>` | The list of file annotation responses, each response corresponding to each AnnotateFileRequest in BatchAnnotateFilesRequest. |

### `GoogleCloudVisionV1p2beta1BatchAnnotateImagesRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `parent` | string | Optional. Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. |
| `requests` | `array<GoogleCloudVisionV1p2beta1AnnotateImageRequest>` | Required. Individual image annotation requests for this batch. |

### `GoogleCloudVisionV1p2beta1BatchAnnotateImagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<GoogleCloudVisionV1p2beta1AnnotateImageResponse>` | Individual responses to image annotation requests within the batch. |

### `GoogleCloudVisionV1p2beta1Block` fields

| Field | Type | Description |
|---|---|---|
| `blockType` | string enum | Detected block type (text, image etc) for this block. Values: `UNKNOWN`, `TEXT`, `TABLE`, `PICTURE`, `RULER`, `BARCODE`. |
| `boundingBox` | GoogleCloudVisionV1p2beta1BoundingPoly | The bounding box for the block. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results on the block. Range \[0, 1\]. |
| `paragraphs` | `array<GoogleCloudVisionV1p2beta1Paragraph>` | List of paragraphs in this block (if this blocks is of type text). |
| `property` | GoogleCloudVisionV1p2beta1TextAnnotationTextProperty | Additional information detected for the block. |

### `GoogleCloudVisionV1p2beta1BoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `normalizedVertices` | `array<GoogleCloudVisionV1p2beta1NormalizedVertex>` | The bounding polygon normalized vertices. |
| `vertices` | `array<GoogleCloudVisionV1p2beta1Vertex>` | The bounding polygon vertices. |

### `GoogleCloudVisionV1p2beta1ColorInfo` fields

| Field | Type | Description |
|---|---|---|
| `color` | Color | RGB components of the color. |
| `pixelFraction` | number (float) | The fraction of pixels the color occupies in the image. Value in range \[0, 1\]. |
| `score` | number (float) | Image-specific score for this color. Value in range \[0, 1\]. |

### `GoogleCloudVisionV1p2beta1CropHint` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p2beta1BoundingPoly | The bounding polygon for the crop region. The coordinates of the bounding box are in the original image's scale. |
| `confidence` | number (float) | Confidence of this being a salient region. Range \[0, 1\]. |
| `importanceFraction` | number (float) | Fraction of importance of this salient region with respect to the original image. |

### `GoogleCloudVisionV1p2beta1CropHintsAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `cropHints` | `array<GoogleCloudVisionV1p2beta1CropHint>` | Crop hint results. |

### `GoogleCloudVisionV1p2beta1CropHintsParams` fields

| Field | Type | Description |
|---|---|---|
| `aspectRatios` | `array<number (float)>` | Aspect ratios in floats, representing the ratio of the width to the height of the image. For example, if the desired aspect ratio is 4/3, the corresponding float value should be 1.33333. If not specified, the best possible crop is returned. The number of provided aspect ratios is limited to a maximum of 16; any aspect ratios provided after the 16th are ignored. |

### `GoogleCloudVisionV1p2beta1DominantColorsAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `colors` | `array<GoogleCloudVisionV1p2beta1ColorInfo>` | RGB color values with their score and pixel fraction. |

### `GoogleCloudVisionV1p2beta1EntityAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p2beta1BoundingPoly | Image region to which this entity belongs. Not produced for `LABEL_DETECTION` features. |
| `confidence` | number (float) | \*\*Deprecated. Use `score` instead.\*\* The accuracy of the entity detection in an image. For example, for an image in which the "Eiffel Tower" entity is detected, this field represents the confidence that there is a tower in the query image. Range \[0, 1\]. |
| `description` | string | Entity textual description, expressed in its `locale` language. |
| `locale` | string | The language code for the locale in which the entity textual `description` is expressed. |
| `locations` | `array<GoogleCloudVisionV1p2beta1LocationInfo>` | The location information for the detected entity. Multiple `LocationInfo` elements can be present because one location may indicate the location of the scene in the image, and another location may indicate the location of the place where the image was taken. Location information is usually present for landmarks. |
| `mid` | string | Opaque entity ID. Some IDs may be available in Google Knowledge Graph Search API (https://developers.google.com/knowledge-graph/). |
| `properties` | `array<GoogleCloudVisionV1p2beta1Property>` | Some entities may have optional user-supplied `Property` (name/value) fields, such a score or string that qualifies the entity. |
| `score` | number (float) | Overall score of the result. Range \[0, 1\]. |
| `topicality` | number (float) | The relevancy of the ICA (Image Content Annotation) label to the image. For example, the relevancy of "tower" is likely higher to an image containing the detected "Eiffel Tower" than to an image containing a detected distant towering building, even though the confidence that there is a tower in each image may be the same. Range \[0, 1\]. |

### `GoogleCloudVisionV1p2beta1FaceAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `angerLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `blurredLikelihood` | string enum | Blurred likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `boundingPoly` | GoogleCloudVisionV1p2beta1BoundingPoly | The bounding polygon around the face. The coordinates of the bounding box are in the original image's scale. The bounding box is computed to "frame" the face in accordance with human expectations. It is based on the landmarker results. Note that one or more x and/or y coordinates may not be generated in the `BoundingPoly` (the polygon will be unbounded) if only a partial face appears in the image to be annotated. |
| `detectionConfidence` | number (float) | Detection confidence. Range \[0, 1\]. |
| `fdBoundingPoly` | GoogleCloudVisionV1p2beta1BoundingPoly | The `fd_bounding_poly` bounding polygon is tighter than the `boundingPoly`, and encloses only the skin part of the face. Typically, it is used to eliminate the face from any image analysis that detects the "amount of skin" visible in an image. It is not based on the landmarker results, only on the initial face detection, hence the fd (face detection) prefix. |
| `headwearLikelihood` | string enum | Headwear likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `joyLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `landmarkingConfidence` | number (float) | Face landmarking confidence. Range \[0, 1\]. |
| `landmarks` | `array<GoogleCloudVisionV1p2beta1FaceAnnotationLandmark>` | Detected face landmarks. |
| `panAngle` | number (float) | Yaw angle, which indicates the leftward/rightward angle that the face is pointing relative to the vertical plane perpendicular to the image. Range \[-180,180\]. |
| `rollAngle` | number (float) | Roll angle, which indicates the amount of clockwise/anti-clockwise rotation of the face relative to the image vertical about the axis perpendicular to the face. Range \[-180,180\]. |
| `sorrowLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `surpriseLikelihood` | string enum | Deprecated: No longer populated. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `tiltAngle` | number (float) | Pitch angle, which indicates the upwards/downwards angle that the face is pointing relative to the image's horizontal plane. Range \[-180,180\]. |
| `underExposedLikelihood` | string enum | Under-exposed likelihood. Values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `GoogleCloudVisionV1p2beta1FaceAnnotationLandmark` fields

| Field | Type | Description |
|---|---|---|
| `position` | GoogleCloudVisionV1p2beta1Position | Face landmark position. |
| `type` | string enum | Face landmark type. Values: `UNKNOWN_LANDMARK`, `LEFT_EYE`, `RIGHT_EYE`, `LEFT_OF_LEFT_EYEBROW`, `RIGHT_OF_LEFT_EYEBROW`, `LEFT_OF_RIGHT_EYEBROW`, `RIGHT_OF_RIGHT_EYEBROW`, `MIDPOINT_BETWEEN_EYES`, `NOSE_TIP`, `UPPER_LIP`, `LOWER_LIP`, `MOUTH_LEFT`, `MOUTH_RIGHT`, `MOUTH_CENTER`, `NOSE_BOTTOM_RIGHT`, `NOSE_BOTTOM_LEFT`, `NOSE_BOTTOM_CENTER`, `LEFT_EYE_TOP_BOUNDARY`, `LEFT_EYE_RIGHT_CORNER`, `LEFT_EYE_BOTTOM_BOUNDARY`, `LEFT_EYE_LEFT_CORNER`, `RIGHT_EYE_TOP_BOUNDARY`, `RIGHT_EYE_RIGHT_CORNER`, `RIGHT_EYE_BOTTOM_BOUNDARY`, `RIGHT_EYE_LEFT_CORNER`, `LEFT_EYEBROW_UPPER_MIDPOINT`, `RIGHT_EYEBROW_UPPER_MIDPOINT`, `LEFT_EAR_TRAGION`, `RIGHT_EAR_TRAGION`, `LEFT_EYE_PUPIL`, `RIGHT_EYE_PUPIL`, `FOREHEAD_GLABELLA`, `CHIN_GNATHION`, `CHIN_LEFT_GONION`, `CHIN_RIGHT_GONION`, `LEFT_CHEEK_CENTER`, `RIGHT_CHEEK_CENTER`. |

### `GoogleCloudVisionV1p2beta1Feature` fields

| Field | Type | Description |
|---|---|---|
| `maxResults` | integer (int32) | Maximum number of results of this type. Does not apply to `TEXT_DETECTION`, `DOCUMENT_TEXT_DETECTION`, or `CROP_HINTS`. |
| `model` | string | Model to use for the feature. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". `DOCUMENT_TEXT_DETECTION` and `TEXT_DETECTION` also support "builtin/rc" for the latest release candidate. |
| `type` | string enum | The feature type. Values: `TYPE_UNSPECIFIED`, `FACE_DETECTION`, `LANDMARK_DETECTION`, `LOGO_DETECTION`, `LABEL_DETECTION`, `TEXT_DETECTION`, `DOCUMENT_TEXT_DETECTION`, `SAFE_SEARCH_DETECTION`, `IMAGE_PROPERTIES`, `CROP_HINTS`, `WEB_DETECTION`, `PRODUCT_SEARCH`, `OBJECT_LOCALIZATION`. |

### `GoogleCloudVisionV1p2beta1GcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Google Cloud Storage URI prefix where the results will be stored. Results will be in JSON format and preceded by its corresponding input URI prefix. This field can either represent a gcs file prefix or gcs directory. In either case, the uri should be unique because in order to get all of the output files, you will need to do a wildcard gcs search on the uri prefix you provide. Examples: \* File Prefix: gs://bucket-name/here/filenameprefix The output files will be created in gs://bucket-name/here/ and the names of the output files will begin with "filenameprefix". \* Directory Prefix: gs://bucket-name/some/location/ The output files will be created in gs://bucket-name/some/location/ and the names of the output files could be anything because there was no filename prefix specified. If multiple outputs, each response is still AnnotateFileResponse, each of which contains some subset of the full list of AnnotateImageResponse. Multiple outputs can happen if, for example, the output JSON is too large and overflows into multiple sharded files. |

### `GoogleCloudVisionV1p2beta1GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Google Cloud Storage URI for the input file. This must only be a Google Cloud Storage object. Wildcards are not currently supported. |

### `GoogleCloudVisionV1p2beta1Image` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | Image content, represented as a stream of bytes. Note: As with all `bytes` fields, protobuffers use a pure binary representation, whereas JSON representations use base64. Currently, this field only works for BatchAnnotateImages requests. It does not work for AsyncBatchAnnotateImages requests. |
| `source` | GoogleCloudVisionV1p2beta1ImageSource | Google Cloud Storage image location, or publicly-accessible image URL. If both `content` and `source` are provided for an image, `content` takes precedence and is used to perform the image annotation request. |

### `GoogleCloudVisionV1p2beta1ImageAnnotationContext` fields

| Field | Type | Description |
|---|---|---|
| `pageNumber` | integer (int32) | If the file was a PDF or TIFF, this field gives the page number within the file used to produce the image. |
| `uri` | string | The URI of the file used to produce the image. |

### `GoogleCloudVisionV1p2beta1ImageContext` fields

| Field | Type | Description |
|---|---|---|
| `cropHintsParams` | GoogleCloudVisionV1p2beta1CropHintsParams | Parameters for crop hints annotation request. |
| `languageHints` | `array<string>` | List of languages to use for TEXT_DETECTION. In most cases, an empty value yields the best results since it enables automatic language detection. For languages based on the Latin alphabet, setting `language_hints` is not needed. In rare cases, when the language of the text in the image is known, setting a hint will help get better results (although it will be a significant hindrance if the hint is wrong). Text detection returns an error if one or more of the specified languages is not one of the supported languages (https://cloud.google.com/vision/docs/languages). |
| `latLongRect` | GoogleCloudVisionV1p2beta1LatLongRect | Not used. |
| `productSearchParams` | GoogleCloudVisionV1p2beta1ProductSearchParams | Parameters for product search. |
| `textDetectionParams` | GoogleCloudVisionV1p2beta1TextDetectionParams | Parameters for text detection and document text detection. |
| `webDetectionParams` | GoogleCloudVisionV1p2beta1WebDetectionParams | Parameters for web detection. |

### `GoogleCloudVisionV1p2beta1ImageProperties` fields

| Field | Type | Description |
|---|---|---|
| `dominantColors` | GoogleCloudVisionV1p2beta1DominantColorsAnnotation | If present, dominant colors completed successfully. |

### `GoogleCloudVisionV1p2beta1ImageSource` fields

| Field | Type | Description |
|---|---|---|
| `gcsImageUri` | string | \*\*Use `image_uri` instead.\*\* The Google Cloud Storage URI of the form `gs://bucket_name/object_name`. Object versioning is not supported. See Google Cloud Storage Request URIs (https://cloud.google.com/storage/docs/reference-uris) for more info. |
| `imageUri` | string | The URI of the source image. Can be either: 1. A Google Cloud Storage URI of the form `gs://bucket_name/object_name`. Object versioning is not supported. See Google Cloud Storage Request URIs (https://cloud.google.com/storage/docs/reference-uris) for more info. 2. A publicly-accessible image HTTP/HTTPS URL. When fetching images from HTTP/HTTPS URLs, Google cannot guarantee that the request will be completed. Your request may fail if the specified host denies the request (e.g. due to request throttling or DOS prevention), or if Google throttles requests to the site for abuse prevention. You should not depend on externally-hosted images for production applications. When both `gcs_image_uri` and `image_uri` are specified, `image_uri` takes precedence. |

### `GoogleCloudVisionV1p2beta1InputConfig` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | File content, represented as a stream of bytes. Note: As with all `bytes` fields, protobuffers use a pure binary representation, whereas JSON representations use base64. Currently, this field only works for BatchAnnotateFiles requests. It does not work for AsyncBatchAnnotateFiles requests. |
| `gcsSource` | GoogleCloudVisionV1p2beta1GcsSource | The Google Cloud Storage location to read the input from. |
| `mimeType` | string | The type of the file. Currently only "application/pdf", "image/tiff" and "image/gif" are supported. Wildcards are not supported. |

### `GoogleCloudVisionV1p2beta1LatLongRect` fields

| Field | Type | Description |
|---|---|---|
| `maxLatLng` | LatLng | Max lat/long pair. |
| `minLatLng` | LatLng | Min lat/long pair. |

### `GoogleCloudVisionV1p2beta1LocalizedObjectAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p2beta1BoundingPoly | Image region to which this object belongs. This must be populated. |
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |
| `mid` | string | Object ID that should align with EntityAnnotation mid. |
| `name` | string | Object name, expressed in its `language_code` language. |
| `score` | number (float) | Score of the result. Range \[0, 1\]. |

### `GoogleCloudVisionV1p2beta1LocationInfo` fields

| Field | Type | Description |
|---|---|---|
| `latLng` | LatLng | lat/long location coordinates. |

### `GoogleCloudVisionV1p2beta1NormalizedVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |

### `GoogleCloudVisionV1p2beta1OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time when the batch request was received. |
| `state` | string enum | Current state of the batch operation. Values: `STATE_UNSPECIFIED`, `CREATED`, `RUNNING`, `DONE`, `CANCELLED`. |
| `updateTime` | string (google-datetime) | The time when the operation result was last updated. |

### `GoogleCloudVisionV1p2beta1OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `batchSize` | integer (int32) | The max number of response protos to put into each output JSON file on Google Cloud Storage. The valid range is \[1, 100\]. If not specified, the default value is 20. For example, for one pdf file with 100 pages, 100 response protos will be generated. If `batch_size` = 20, then 5 json files each containing 20 response protos will be written under the prefix `gcs_destination`.`uri`. Currently, batch_size only applies to GcsDestination, with potential future support for other output configurations. |
| `gcsDestination` | GoogleCloudVisionV1p2beta1GcsDestination | The Google Cloud Storage location to write the output(s) to. |

### `GoogleCloudVisionV1p2beta1Page` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudVisionV1p2beta1Block>` | List of blocks of text, images etc on this page. |
| `confidence` | number (float) | Confidence of the OCR results on the page. Range \[0, 1\]. |
| `height` | integer (int32) | Page height. For PDFs the unit is points. For images (including TIFFs) the unit is pixels. |
| `property` | GoogleCloudVisionV1p2beta1TextAnnotationTextProperty | Additional information detected on the page. |
| `width` | integer (int32) | Page width. For PDFs the unit is points. For images (including TIFFs) the unit is pixels. |

### `GoogleCloudVisionV1p2beta1Paragraph` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | GoogleCloudVisionV1p2beta1BoundingPoly | The bounding box for the paragraph. The vertices are in the order of top-left, top-right, bottom-right, bottom-left. When a rotation of the bounding box is detected the rotation is represented as around the top-left corner as defined when the text is read in the 'natural' orientation. For example: \* when the text is horizontal it might look like: 0----1 \| \| 3----2 \* when it's rotated 180 degrees around the top-left corner it becomes: 2----3 \| \| 1----0 and the vertex order will still be (0, 1, 2, 3). |
| `confidence` | number (float) | Confidence of the OCR results for the paragraph. Range \[0, 1\]. |
| `property` | GoogleCloudVisionV1p2beta1TextAnnotationTextProperty | Additional information detected for the paragraph. |
| `words` | `array<GoogleCloudVisionV1p2beta1Word>` | List of all words in this paragraph. |

### `GoogleCloudVisionV1p2beta1Position` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |
| `z` | number (float) | Z coordinate (or depth). |

### `GoogleCloudVisionV1p2beta1Product` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | User-provided metadata to be stored with this product. Must be at most 4096 characters long. |
| `displayName` | string | The user-provided name for this Product. Must not be empty. Must be at most 4096 characters long. |
| `name` | string | The resource name of the product. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID`. This field is ignored when creating a product. |
| `productCategory` | string | Immutable. The category for the product identified by the reference image. This should be one of "homegoods-v2", "apparel-v2", "toys-v2", "packagedgoods-v1" or "general-v1". The legacy categories "homegoods", "apparel", and "toys" are still supported, but these should not be used for new products. |
| `productLabels` | `array<GoogleCloudVisionV1p2beta1ProductKeyValue>` | Key-value pairs that can be attached to a product. At query time, constraints can be specified based on the product_labels. Note that integer values can be provided as strings, e.g. "1199". Only strings with integer values can match a range-based restriction which is to be supported soon. Multiple values can be assigned to the same key. One product may have up to 500 product_labels. Notice that the total number of distinct product_labels over all products in one ProductSet cannot exceed 1M, otherwise the product search pipeline will refuse to work for that ProductSet. |

### `GoogleCloudVisionV1p2beta1ProductKeyValue` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | The key of the label attached to the product. Cannot be empty and cannot exceed 128 bytes. |
| `value` | string | The value of the label attached to the product. Cannot be empty and cannot exceed 128 bytes. |

### `GoogleCloudVisionV1p2beta1ProductSearchParams` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p2beta1BoundingPoly | The bounding polygon around the area of interest in the image. If it is not specified, system discretion will be applied. |
| `filter` | string | The filtering expression. This can be used to restrict search results based on Product labels. We currently support an AND of OR of key-value expressions, where each expression within an OR must have the same key. An '=' should be used to connect the key and value. For example, "(color = red OR color = blue) AND brand = Google" is acceptable, but "(color = red OR brand = Google)" is not acceptable. "color: red" is not acceptable because it uses a ':' instead of an '='. |
| `productCategories` | `array<string>` | The list of product categories to search in. Currently, we only consider the first category, and either "homegoods-v2", "apparel-v2", "toys-v2", "packagedgoods-v1", or "general-v1" should be specified. The legacy categories "homegoods", "apparel", and "toys" are still supported but will be deprecated. For new products, please use "homegoods-v2", "apparel-v2", or "toys-v2" for better product search accuracy. It is recommended to migrate existing products to these categories as well. |
| `productSet` | string | The resource name of a ProductSet to be searched for similar images. Format is: `projects/PROJECT_ID/locations/LOC_ID/productSets/PRODUCT_SET_ID`. |

### `GoogleCloudVisionV1p2beta1ProductSearchResults` fields

| Field | Type | Description |
|---|---|---|
| `indexTime` | string (google-datetime) | Timestamp of the index which provided these results. Products added to the product set and products removed from the product set after this time are not reflected in the current results. |
| `productGroupedResults` | `array<GoogleCloudVisionV1p2beta1ProductSearchResultsGroupedResult>` | List of results grouped by products detected in the query image. Each entry corresponds to one bounding polygon in the query image, and contains the matching products specific to that region. There may be duplicate product matches in the union of all the per-product results. |
| `results` | `array<GoogleCloudVisionV1p2beta1ProductSearchResultsResult>` | List of results, one for each product match. |

### `GoogleCloudVisionV1p2beta1ProductSearchResultsGroupedResult` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudVisionV1p2beta1BoundingPoly | The bounding polygon around the product detected in the query image. |
| `objectAnnotations` | `array<GoogleCloudVisionV1p2beta1ProductSearchResultsObjectAnnotation>` | List of generic predictions for the object in the bounding box. |
| `results` | `array<GoogleCloudVisionV1p2beta1ProductSearchResultsResult>` | List of results, one for each product match. |

### `GoogleCloudVisionV1p2beta1ProductSearchResultsObjectAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |
| `mid` | string | Object ID that should align with EntityAnnotation mid. |
| `name` | string | Object name, expressed in its `language_code` language. |
| `score` | number (float) | Score of the result. Range \[0, 1\]. |

### `GoogleCloudVisionV1p2beta1ProductSearchResultsResult` fields

| Field | Type | Description |
|---|---|---|
| `image` | string | The resource name of the image from the product that is the closest match to the query. |
| `product` | GoogleCloudVisionV1p2beta1Product | The Product. |
| `score` | number (float) | A confidence level on the match, ranging from 0 (no confidence) to 1 (full confidence). |

### `GoogleCloudVisionV1p2beta1Property` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the property. |
| `uint64Value` | string (uint64) | Value of numeric properties. |
| `value` | string | Value of the property. |

## Notes

- Generated from the Discovery document(s) v1, v1p2beta1, v1p1beta1 of `vision` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/vision.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1.json, v1p2beta1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1p2beta1.json, v1p1beta1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1p1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `EntityAnnotation.confidence` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use `score` instead.\*\* The accuracy of the entity detection in an image."
- Deprecated: `FaceAnnotation.angerLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `FaceAnnotation.joyLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `FaceAnnotation.sorrowLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `FaceAnnotation.surpriseLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p1beta1EntityAnnotation.confidence` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use `score` instead.\*\* The accuracy of the entity detection in an image."
- Deprecated: `GoogleCloudVisionV1p1beta1FaceAnnotation.angerLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p1beta1FaceAnnotation.joyLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p1beta1FaceAnnotation.sorrowLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p1beta1FaceAnnotation.surpriseLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p1beta1WebDetectionParams.includeGeoResults` (v1p1beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "This field has no effect on results."
- Deprecated: `GoogleCloudVisionV1p1beta1WebDetectionWebImage.score` (v1, v1p2beta1, v1p1beta1) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudVisionV1p1beta1WebDetectionWebPage.score` (v1, v1p2beta1, v1p1beta1) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudVisionV1p2beta1EntityAnnotation.confidence` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use `score` instead.\*\* The accuracy of the entity detection in an image."
- Deprecated: `GoogleCloudVisionV1p2beta1FaceAnnotation.angerLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p2beta1FaceAnnotation.joyLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p2beta1FaceAnnotation.sorrowLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Deprecated: `GoogleCloudVisionV1p2beta1FaceAnnotation.surpriseLikelihood` (v1, v1p2beta1, v1p1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: No longer populated."
- Source: https://vision.googleapis.com/$discovery/rest?version=v1, https://vision.googleapis.com/$discovery/rest?version=v1p2beta1, https://vision.googleapis.com/$discovery/rest?version=v1p1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

---
source:
  - https://language.googleapis.com/$discovery/rest?version=v2
  - https://language.googleapis.com/$discovery/rest?version=v1
  - https://language.googleapis.com/$discovery/rest?version=v1beta2
---

# Cloud Natural Language API message schemas (language) (part 1/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/language/`.

### `AnalyzeEntitiesRequest`

- The entity analysis request message.
- Version: v2 (same fields in v1, v1beta2)

### `AnalyzeEntitiesResponse`

- The entity analysis response message.
- Version: v2

### `AnalyzeEntitiesResponse` (v1)

- The entity analysis response message.
- Version: v1 (same fields in v1beta2)

### `AnalyzeEntitySentimentRequest`

- The entity-level sentiment analysis request message.
- Version: v1 (same fields in v1beta2)

### `AnalyzeEntitySentimentResponse`

- The entity-level sentiment analysis response message.
- Version: v1 (same fields in v1beta2)

### `AnalyzeSentimentRequest`

- The sentiment analysis request message.
- Version: v2 (same fields in v1, v1beta2)

### `AnalyzeSentimentResponse`

- The sentiment analysis response message.
- Version: v2

### `AnalyzeSentimentResponse` (v1)

- The sentiment analysis response message.
- Version: v1 (same fields in v1beta2)

### `AnalyzeSyntaxRequest`

- The syntax analysis request message.
- Version: v1 (same fields in v1beta2)

### `AnalyzeSyntaxResponse`

- The syntax analysis response message.
- Version: v1 (same fields in v1beta2)

### `AnnotateTextRequest`

- The request message for the text annotation API, which can perform multiple analysis types in one call.
- Version: v2 (same fields in v1, v1beta2)

### `AnnotateTextRequestFeatures`

- All available features. Setting each one to true will enable that specific analysis for the input.
- Version: v2

### `AnnotateTextRequestFeatures` (v1)

- All available features for sentiment, syntax, and semantic analysis. Setting each one to true will enable that specific analysis for the input.
- Version: v1 (same fields in v1beta2)

### `AnnotateTextResponse`

- The text annotations response message.
- Version: v2

### `AnnotateTextResponse` (v1)

- The text annotations response message.
- Version: v1 (same fields in v1beta2)

### `ClassificationCategory`

- Represents a category returned from the text classifier.
- Version: v2

### `ClassificationCategory` (v1)

- Represents a category returned from the text classifier.
- Version: v1 (same fields in v1beta2)

### `ClassificationModelOptions`

- Model options available for classification requests.
- Version: v1 (same fields in v1beta2)

### `ClassificationModelOptionsV1Model`

- Options for the V1 model.
- Version: v1 (same fields in v1beta2)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ClassificationModelOptionsV2Model`

- Options for the V2 model.
- Version: v1 (same fields in v1beta2)

### `ClassifyTextRequest`

- The document classification request message.
- Version: v2

### `ClassifyTextRequest` (v1)

- The document classification request message.
- Version: v1 (same fields in v1beta2)

### `ClassifyTextResponse`

- The document classification response message.
- Version: v2

### `ClassifyTextResponse` (v1)

- The document classification response message.
- Version: v1 (same fields in v1beta2)

### `Color`

- Represents a color in the RGBA color space. This representation is designed for simplicity of conversion to and from color representations in various languages over compactness. For example, the fields of this representation can be trivially provided to the constructor of `java.awt.Color` in Java; it can also be trivially provided to UIColor's `+colorWithRed:green:blue:alpha` method in iOS; and, with just a little work, it can be easily formatted into a CSS `rgba()` string in JavaScript. This reference page doesn't have information about the absolute color space that should be used to interpret the RGB value—for example, sRGB, Adobe RGB, DCI-P3, and BT.2020. By default, applications should assume the sRGB color space. When color equality needs to be decided, implementations, unless documented otherwise, treat two colors as equal if all their red, green, blue, and alpha values each differ by at most `1e-5`. Example (Java): import com.google.type.Color; // ... public static java.awt.Color fromProto(Color protocolor) { float alpha = protocolor.hasAlpha() ? protocolor.getAlpha().getValue() : 1.0; return new java.awt.Color( protocolor.getRed(), protocolor.getGreen(), protocolor.getBlue(), alpha); } public static Color toProto(java.awt.Color color) { float red = (float) color.getRed(); float green = (float) color.getGreen(); float blue = (float) color.getBlue(); float denominator = 255.0; Color.Builder resultBuilder = Color .newBuilder() .setRed(red / denominator) .setGreen(green / denominator) .setBlue(blue / denominator); int alpha = color.getAlpha(); if (alpha != 255) { result.setAlpha( FloatValue .newBuilder() .setValue(((float) alpha) / denominator) .build()); } return resultBuilder.build(); } // ... Example (iOS / Obj-C): // ... static UIColor\* fromProto(Color\* protocolor) { float red = \[protocolor red\]; float green = \[protocolor green\]; float blue = \[protocolor blue\]; FloatValue\* alpha_wrapper = \[protocolor alpha\]; float alpha = 1.0; if (alpha_wrapper != nil) { alpha = \[alpha_wrapper value\]; } return \[UIColor colorWithRed:red green:green blue:blue alpha:alpha\]; } static Color\* toProto(UIColor\* color) { CGFloat red, green, blue, alpha; if (!\[color getRed:&red green:&green blue:&blue alpha:&alpha\]) { return nil; } Color\* result = \[\[Color alloc\] init\]; \[result setRed:red\]; \[result setGreen:green\]; \[result setBlue:blue\]; if (alpha <= 0.9999) { \[result setAlpha:floatWrapperWithValue(alpha)\]; } \[result autorelease\]; return result; } // ... Example (JavaScript): // ... var protoToCssColor = function(rgb_color) { var redFrac = rgb_color.red || 0.0; var greenFrac = rgb_color.green || 0.0; var blueFrac = rgb_color.blue || 0.0; var red = Math.floor(redFrac \* 255); var green = Math.floor(greenFrac \* 255); var blue = Math.floor(blueFrac \* 255); if (!('alpha' in rgb_color)) { return rgbToCssColor(red, green, blue); } var alphaFrac = rgb_color.alpha.value || 0.0; var rgbParams = \[red, green, blue\].join(','); return \['rgba(', rgbParams, ',', alphaFrac, ')'\].join(''); }; var rgbToCssColor = function(red, green, blue) { var rgbNumber = new Number((red << 16) | (green << 8) | blue); var hexString = rgbNumber.toString(16); var missingZeros = 6 - hexString.length; var resultBuilder = \['#'\]; for (var i = 0; i < missingZeros; i++) { resultBuilder.push('0'); } resultBuilder.push(hexString); return resultBuilder.join(''); }; // ...
- Version: v2 (same fields in v1, v1beta2)

### `CpuMetric`

- Metric for billing reports.
- Version: v2 (same fields in v1, v1beta2)

### `DependencyEdge`

- Represents dependency parse tree information for a token. (For more information on dependency labels, see http://www.aclweb.org/anthology/P13-2017
- Version: v1 (same fields in v1beta2)

### `DiskMetric`

- Version: v2 (same fields in v1, v1beta2)

### `Document`

- Represents the input to API methods.
- Version: v2

### `Document` (v1)

- Represents the input to API methods.
- Version: v1

### `Document` (v1beta2)

- Represents the input to API methods.
- Version: v1beta2

### `Entity`

- Represents a phrase in the text that is a known entity, such as a person, an organization, or location. The API associates information, such as probability and mentions, with entities.
- Version: v2

### `Entity` (v1)

- Represents a phrase in the text that is a known entity, such as a person, an organization, or location. The API associates information, such as salience and mentions, with entities.
- Version: v1 (same fields in v1beta2)

### `EntityMention`

- Represents a mention for an entity in the text. Currently, proper noun mentions are supported.
- Version: v2

### `EntityMention` (v1)

- Represents a mention for an entity in the text. Currently, proper noun mentions are supported.
- Version: v1 (same fields in v1beta2)

### `GpuMetric`

- Version: v2 (same fields in v1, v1beta2)

### `InfraUsage`

- LINT: LEGACY_NAMES Infra Usage of billing metrics.
- Version: v2 (same fields in v1, v1beta2)

### `ModerateTextRequest`

- The document moderation request message.
- Version: v2

### `ModerateTextRequest` (v1)

- The document moderation request message.
- Version: v1 (same fields in v1beta2)

### `ModerateTextResponse`

- The document moderation response message.
- Version: v2

### `ModerateTextResponse` (v1)

- The document moderation response message.
- Version: v1 (same fields in v1beta2)

### `PartOfSpeech`

- Represents part of speech information for a token. Parts of speech are as defined in http://www.lrec-conf.org/proceedings/lrec2012/pdf/274_Paper.pdf
- Version: v1 (same fields in v1beta2)

### `RamMetric`

- Version: v2 (same fields in v1, v1beta2)

### `Sentence`

- Represents a sentence in the input document.
- Version: v2 (same fields in v1, v1beta2)

### `Sentiment`

- Represents the feeling associated with the entire text or entities in the text.
- Version: v2 (same fields in v1, v1beta2)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v2 (same fields in v1, v1beta2)

### `TextSpan`

- Represents a text span in the input document.
- Version: v2 (same fields in v1, v1beta2)

### `Token`

- Represents the smallest syntactic building block of the text.
- Version: v1 (same fields in v1beta2)

### `TpuMetric`

- Version: v2 (same fields in v1, v1beta2)

### `XPSArrayStats`

- The data statistics of a series of ARRAY values.
- Version: v2 (same fields in v1, v1beta2)

### `XPSBatchPredictResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSBoundingBoxMetricsEntry`

- Bounding box matching model metrics for a single intersection-over-union threshold and multiple label match confidence thresholds.
- Version: v2 (same fields in v1, v1beta2)

### `XPSBoundingBoxMetricsEntryConfidenceMetricsEntry`

- Metrics for a single confidence threshold.
- Version: v2 (same fields in v1, v1beta2)

### `XPSCategoryStats`

- The data statistics of a series of CATEGORY values.
- Version: v2 (same fields in v1, v1beta2)

### `XPSCategoryStatsSingleCategoryStats`

- The statistics of a single CATEGORY value.
- Version: v2 (same fields in v1, v1beta2)

### `XPSClassificationEvaluationMetrics`

- Model evaluation metrics for classification problems. It can be used for image and video classification. Next tag: 9.
- Version: v2 (same fields in v1, v1beta2)

### `XPSColorMap`

- Map from color to display name. Will only be used by Image Segmentation for uCAIP.
- Version: v2 (same fields in v1, v1beta2)

### `XPSColorMapIntColor`

- RGB color and each channel is represented by an integer.
- Version: v2 (same fields in v1, v1beta2)

### `XPSColumnSpec`

- Version: v2 (same fields in v1, v1beta2)

### `XPSColumnSpecCorrelatedColumn`

- Identifies a table's column, and its correlation with the column this ColumnSpec describes.
- Version: v2 (same fields in v1, v1beta2)

### `XPSColumnSpecForecastingMetadata`

- Version: v2 (same fields in v1, v1beta2)

### `XPSCommonStats`

- Common statistics for a column with a specified data type.
- Version: v2 (same fields in v1, v1beta2)

### `XPSConfidenceMetricsEntry`

- ConfidenceMetricsEntry includes generic precision, recall, f1 score etc. Next tag: 16.
- Version: v2 (same fields in v1, v1beta2)

### `XPSConfusionMatrix`

- Confusion matrix of the model running the classification.
- Version: v2 (same fields in v1, v1beta2)

### `XPSConfusionMatrixRow`

- A row in the confusion matrix.
- Version: v2 (same fields in v1, v1beta2)

### `XPSCoreMlFormat`

- A model format used for iOS mobile devices.
- Version: v2 (same fields in v1, v1beta2)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `XPSCorrelationStats`

- A correlation statistics between two series of DataType values. The series may have differing DataType-s, but within a single series the DataType must be the same.
- Version: v2 (same fields in v1, v1beta2)

### `XPSDataErrors`

- Different types of errors and the stats associatesd with each error.
- Version: v2 (same fields in v1, v1beta2)

### `XPSDataStats`

- The data statistics of a series of values that share the same DataType.
- Version: v2 (same fields in v1, v1beta2)

### `XPSDataType`

- Indicated the type of data that can be stored in a structured data entity (e.g. a table).
- Version: v2 (same fields in v1, v1beta2)

### `XPSDockerFormat`

- A model format used for Docker containers. Use the params field to customize the container. The container is verified to work correctly on ubuntu 16.04 operating system.
- Version: v2 (same fields in v1, v1beta2)

### `XPSEdgeTpuTfLiteFormat`

- A model format used for Edge TPU (https://cloud.google.com/edge-tpu/) devices.
- Version: v2 (same fields in v1, v1beta2)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `XPSEvaluationMetrics`

- Contains xPS-specific model evaluation metrics either for a single annotation spec (label), or for the model overall. Next tag: 18.
- Version: v2 (same fields in v1, v1beta2)

### `XPSEvaluationMetricsSet`

- Specifies location of model evaluation metrics.
- Version: v2 (same fields in v1, v1beta2)

### `XPSExampleSet`

- Set of examples or input sources.
- Version: v2 (same fields in v1, v1beta2)

### `XPSExportModelOutputConfig`

- Version: v2 (same fields in v1, v1beta2)

### `XPSFileSpec`

- Spec of input and output files, on external file systems (for example, Colossus Namespace System or Google Cloud Storage).
- Version: v2 (same fields in v1, v1beta2)

### `XPSFloat64Stats`

- The data statistics of a series of FLOAT64 values.
- Version: v2 (same fields in v1, v1beta2)

### `XPSFloat64StatsHistogramBucket`

- A bucket of a histogram.
- Version: v2 (same fields in v1, v1beta2)

### `XPSImageClassificationTrainResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSImageExportModelSpec`

- Information of downloadable models that are pre-generated as part of training flow and will be persisted in AutoMl backend. Upon receiving ExportModel request from user, AutoMl backend can serve the pre-generated models to user if exists (by copying the files from internal path to user provided location), otherwise, AutoMl backend will call xPS ExportModel API to generate the model on the fly with the requesting format.
- Version: v2 (same fields in v1, v1beta2)

### `XPSImageModelArtifactSpec`

- Stores the locations and related metadata of the model artifacts. Populated for uCAIP requests only.
- Version: v2 (same fields in v1, v1beta2)

### `XPSImageModelServingSpec`

- Serving specification for image models.
- Version: v2 (same fields in v1, v1beta2)

### `XPSImageModelServingSpecModelThroughputEstimation`

- Version: v2 (same fields in v1, v1beta2)

### `XPSImageObjectDetectionEvaluationMetrics`

- Model evaluation metrics for image object detection problems. Evaluates prediction quality of labeled bounding boxes.
- Version: v2 (same fields in v1, v1beta2)

### `XPSImageObjectDetectionModelSpec`

- Version: v2 (same fields in v1, v1beta2)

### `XPSImageSegmentationEvaluationMetrics`

- Model evaluation metrics for image segmentation problems. Next tag: 4.
- Version: v2 (same fields in v1, v1beta2)

### `XPSImageSegmentationEvaluationMetricsConfidenceMetricsEntry`

- Metrics for a single confidence threshold.
- Version: v2 (same fields in v1, v1beta2)

### `XPSImageSegmentationTrainResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSIntegratedGradientsAttribution`

- An attribution method that computes the Aumann-Shapley value taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1703.01365
- Version: v2 (same fields in v1, v1beta2)

### `XPSMetricEntry`

- Version: v2 (same fields in v1, v1beta2)

### `XPSMetricEntryLabel`

- Version: v2 (same fields in v1, v1beta2)

### `XPSModelArtifactItem`

- A single model artifact item.
- Version: v2 (same fields in v1, v1beta2)

### `XPSPreprocessResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSRegressionEvaluationMetrics`

- Model evaluation metrics for regression problems. It can be used for Tables.
- Version: v2 (same fields in v1, v1beta2)

### `XPSRegressionMetricsEntry`

- A pair of actual & observed values for the model being evaluated.
- Version: v2 (same fields in v1, v1beta2)

### `XPSReportingMetrics`

- Version: v2 (same fields in v1, v1beta2)

### `XPSResponseExplanationMetadata`

- Version: v2 (same fields in v1, v1beta2)

### `XPSResponseExplanationMetadataInputMetadata`

- Metadata of the input of a feature.
- Version: v2 (same fields in v1, v1beta2)

### `XPSResponseExplanationMetadataOutputMetadata`

- Metadata of the prediction output to be explained.
- Version: v2 (same fields in v1, v1beta2)

### `XPSResponseExplanationParameters`

- Version: v2 (same fields in v1, v1beta2)

### `XPSResponseExplanationSpec`

- Specification of Model explanation. Feature-based XAI in AutoML Vision ICN is deprecated.
- Version: v2 (same fields in v1, v1beta2)

### `XPSRow`

- Version: v2 (same fields in v1, v1beta2)

### `XPSSpeechEvaluationMetrics`

- Version: v2 (same fields in v1, v1beta2)

### `XPSSpeechEvaluationMetricsSubModelEvaluationMetric`

- Version: v2 (same fields in v1, v1beta2)

### `XPSSpeechModelSpec`

- Version: v2 (same fields in v1, v1beta2)

### `XPSSpeechModelSpecSubModelSpec`

- Version: v2 (same fields in v1, v1beta2)

### `XPSSpeechPreprocessResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSSpeechPreprocessStats`

- Version: v2 (same fields in v1, v1beta2)

### `XPSStringStats`

- The data statistics of a series of STRING values.
- Version: v2 (same fields in v1, v1beta2)

### `XPSStringStatsUnigramStats`

- The statistics of a unigram.
- Version: v2 (same fields in v1, v1beta2)

### `XPSStructStats`

- The data statistics of a series of STRUCT values.
- Version: v2 (same fields in v1, v1beta2)

### `XPSStructType`

- `StructType` defines the DataType-s of a STRUCT type.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTableSpec`

- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesClassificationMetrics`

- Metrics for Tables classification problems.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesClassificationMetricsCurveMetrics`

- Metrics curve data point for a single value.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesConfidenceMetricsEntry`

- Metrics for a single confidence threshold.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesDatasetMetadata`

- Metadata for a dataset used for AutoML Tables.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesEvaluationMetrics`

- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesModelColumnInfo`

- An information specific to given column and Tables Model, in context of the Model and the predictions created by it.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesModelStructure`

- A description of Tables model structure.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesModelStructureModelParameters`

- Model hyper-parameters for a model.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesModelStructureModelParametersParameter`

- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesPreprocessResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesRegressionMetrics`

- Metrics for Tables regression problems.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesTrainResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSTablesTrainingOperationMetadata`

- Version: v2 (same fields in v1, v1beta2)

### `XPSTextComponentModel`

- Component model.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTextExtractionEvaluationMetrics`

- Version: v2 (same fields in v1, v1beta2)

### `XPSTextSentimentEvaluationMetrics`

- Model evaluation metrics for text sentiment problems.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTextToSpeechTrainResponse`

- TextToSpeech train response
- Version: v2 (same fields in v1, v1beta2)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `XPSTextTrainResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSTfJsFormat`

- A TensorFlow.js (https://www.tensorflow.org/js) model that can be used in the browser and in Node.js using JavaScript.
- Version: v2 (same fields in v1, v1beta2)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `XPSTfLiteFormat`

- LINT.IfChange A model format used for mobile and IoT devices. See https://www.tensorflow.org/lite.
- Version: v2 (same fields in v1, v1beta2)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `XPSTfSavedModelFormat`

- A tensorflow model format in SavedModel format.
- Version: v2 (same fields in v1, v1beta2)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `XPSTimestampStats`

- The data statistics of a series of TIMESTAMP values.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTimestampStatsGranularStats`

- Stats split by a defined in context granularity.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTrackMetricsEntry`

- Track matching model metrics for a single track match threshold and multiple label match confidence thresholds. Next tag: 6.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTrackMetricsEntryConfidenceMetricsEntry`

- Metrics for a single confidence threshold. Next tag: 6.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTrainResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSTrainingObjectivePoint`

- Version: v2 (same fields in v1, v1beta2)

### `XPSTranslationEvaluationMetrics`

- Evaluation metrics for the dataset.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTranslationPreprocessResponse`

- Translation preprocess response.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTranslationTrainResponse`

- Train response for translation.
- Version: v2 (same fields in v1, v1beta2)

### `XPSTuningTrial`

- Metrics for a tuning job generated, will get forwarded to Stackdriver as model tuning logs. Setting this as a standalone message out of CreateModelMetadata to avoid confusion as we expose this message only to users.
- Version: v2 (same fields in v1, v1beta2)

### `XPSVideoActionMetricsEntry`

- The Evaluation metrics entry given a specific precision_window_length.
- Version: v2 (same fields in v1, v1beta2)

### Shape of `AnalyzeEntitiesRequest`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "document": "Document",
  "encodingType": "string enum"
}
```

### Example `AnalyzeEntitiesRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "document": {},
  "encodingType": "NONE"
}
```

## Options / Props

### `AnalyzeEntitiesRequest` fields

| Field | Type | Description |
|---|---|---|
| `document` | Document (definitions by version: [`Document` (v2)](#document), [`Document` (v1)](#document-v1), [`Document` (v1beta2)](#document-v1beta2)) | Required. Input document. |
| `encodingType` | string enum | The encoding type used by the API to calculate offsets. Values: `NONE`, `UTF8`, `UTF16`, `UTF32`. |

### `AnalyzeEntitiesResponse` fields

| Field | Type | Description |
|---|---|---|
| `entities` | `array<Entity>` (definition for this version: [`Entity` (v2)](#entity)) | The recognized entities in the input document. |
| `languageCode` | string | The language of the text, which will be the same as the language specified in the request or, if not specified, the automatically-detected language. See Document.language_code field for more details. |
| `languageSupported` | boolean | Whether the language is officially supported. The API may still return a response when the language is not supported, but it is on a best effort basis. |

### `AnalyzeEntitiesResponse` (v1) fields

| Field | Type | Description |
|---|---|---|
| `entities` | `array<Entity>` (definition for this version: [`Entity` (v1, v1beta2)](#entity-v1)) | The recognized entities in the input document. |
| `language` | string | The language of the text, which will be the same as the language specified in the request or, if not specified, the automatically-detected language. See Document.language field for more details. |

### `AnalyzeEntitySentimentRequest` fields

| Field | Type | Description |
|---|---|---|
| `document` | Document (definitions by version: [`Document` (v1)](#document-v1), [`Document` (v1beta2)](#document-v1beta2)) | Required. Input document. |
| `encodingType` | string enum | The encoding type used by the API to calculate offsets. Values: `NONE`, `UTF8`, `UTF16`, `UTF32`. |

### `AnalyzeEntitySentimentResponse` fields

| Field | Type | Description |
|---|---|---|
| `entities` | `array<Entity>` (definition for this version: [`Entity` (v1, v1beta2)](#entity-v1)) | The recognized entities in the input document with associated sentiments. |
| `language` | string | The language of the text, which will be the same as the language specified in the request or, if not specified, the automatically-detected language. See Document.language field for more details. |

### `AnalyzeSentimentRequest` fields

| Field | Type | Description |
|---|---|---|
| `document` | Document (definitions by version: [`Document` (v2)](#document), [`Document` (v1)](#document-v1), [`Document` (v1beta2)](#document-v1beta2)) | Required. Input document. |
| `encodingType` | string enum | The encoding type used by the API to calculate sentence offsets. Values: `NONE`, `UTF8`, `UTF16`, `UTF32`. |

### `AnalyzeSentimentResponse` fields

| Field | Type | Description |
|---|---|---|
| `documentSentiment` | Sentiment | The overall sentiment of the input document. |
| `languageCode` | string | The language of the text, which will be the same as the language specified in the request or, if not specified, the automatically-detected language. See Document.language_code field for more details. |
| `languageSupported` | boolean | Whether the language is officially supported. The API may still return a response when the language is not supported, but it is on a best effort basis. |
| `sentences` | `array<Sentence>` | The sentiment for all the sentences in the document. |

### `AnalyzeSentimentResponse` (v1) fields

| Field | Type | Description |
|---|---|---|
| `documentSentiment` | Sentiment | The overall sentiment of the input document. |
| `language` | string | The language of the text, which will be the same as the language specified in the request or, if not specified, the automatically-detected language. See Document.language field for more details. |
| `sentences` | `array<Sentence>` | The sentiment for all the sentences in the document. |

### `AnalyzeSyntaxRequest` fields

| Field | Type | Description |
|---|---|---|
| `document` | Document (definitions by version: [`Document` (v1)](#document-v1), [`Document` (v1beta2)](#document-v1beta2)) | Required. Input document. |
| `encodingType` | string enum | The encoding type used by the API to calculate offsets. Values: `NONE`, `UTF8`, `UTF16`, `UTF32`. |

### `AnalyzeSyntaxResponse` fields

| Field | Type | Description |
|---|---|---|
| `language` | string | The language of the text, which will be the same as the language specified in the request or, if not specified, the automatically-detected language. See Document.language field for more details. |
| `sentences` | `array<Sentence>` | Sentences in the input document. |
| `tokens` | `array<Token>` | Tokens, along with their syntactic information, in the input document. |

### `AnnotateTextRequest` fields

| Field | Type | Description |
|---|---|---|
| `document` | Document (definitions by version: [`Document` (v2)](#document), [`Document` (v1)](#document-v1), [`Document` (v1beta2)](#document-v1beta2)) | Required. Input document. |
| `encodingType` | string enum | The encoding type used by the API to calculate offsets. Values: `NONE`, `UTF8`, `UTF16`, `UTF32`. |
| `features` | AnnotateTextRequestFeatures (definitions by version: [`AnnotateTextRequestFeatures` (v2)](#annotatetextrequestfeatures), [`AnnotateTextRequestFeatures` (v1, v1beta2)](#annotatetextrequestfeatures-v1)) | Required. The enabled features. |

### `AnnotateTextRequestFeatures` fields

| Field | Type | Description |
|---|---|---|
| `classifyText` | boolean | Optional. Classify the full document into categories. |
| `extractDocumentSentiment` | boolean | Optional. Extract document-level sentiment. |
| `extractEntities` | boolean | Optional. Extract entities. |
| `moderateText` | boolean | Optional. Moderate the document for harmful and sensitive categories. |

### `AnnotateTextRequestFeatures` (v1) fields

| Field | Type | Description |
|---|---|---|
| `classificationModelOptions` | ClassificationModelOptions | Optional. The model options to use for classification. Defaults to v1 options if not specified. Only used if `classify_text` is set to true. |
| `classifyText` | boolean | Classify the full document into categories. |
| `extractDocumentSentiment` | boolean | Extract document-level sentiment. |
| `extractEntities` | boolean | Extract entities. |
| `extractEntitySentiment` | boolean | Extract entities and their associated sentiment. |
| `extractSyntax` | boolean | Extract syntax information. |
| `moderateText` | boolean | Moderate the document for harmful and sensitive categories. |

### `AnnotateTextResponse` fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<ClassificationCategory>` (definition for this version: [`ClassificationCategory` (v2)](#classificationcategory)) | Categories identified in the input document. |
| `documentSentiment` | Sentiment | The overall sentiment for the document. Populated if the user enables AnnotateTextRequest.Features.extract_document_sentiment. |
| `entities` | `array<Entity>` (definition for this version: [`Entity` (v2)](#entity)) | Entities, along with their semantic information, in the input document. Populated if the user enables AnnotateTextRequest.Features.extract_entities . |
| `languageCode` | string | The language of the text, which will be the same as the language specified in the request or, if not specified, the automatically-detected language. See Document.language_code field for more details. |
| `languageSupported` | boolean | Whether the language is officially supported by all requested features. The API may still return a response when the language is not supported, but it is on a best effort basis. |
| `moderationCategories` | `array<ClassificationCategory>` (definition for this version: [`ClassificationCategory` (v2)](#classificationcategory)) | Harmful and sensitive categories identified in the input document. |
| `sentences` | `array<Sentence>` | Sentences in the input document. Populated if the user enables AnnotateTextRequest.Features.extract_document_sentiment. |

### `AnnotateTextResponse` (v1) fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<ClassificationCategory>` (definition for this version: [`ClassificationCategory` (v1, v1beta2)](#classificationcategory-v1)) | Categories identified in the input document. |
| `documentSentiment` | Sentiment | The overall sentiment for the document. Populated if the user enables AnnotateTextRequest.Features.extract_document_sentiment. |
| `entities` | `array<Entity>` (definition for this version: [`Entity` (v1, v1beta2)](#entity-v1)) | Entities, along with their semantic information, in the input document. Populated if the user enables AnnotateTextRequest.Features.extract_entities. |
| `language` | string | The language of the text, which will be the same as the language specified in the request or, if not specified, the automatically-detected language. See Document.language field for more details. |
| `moderationCategories` | `array<ClassificationCategory>` (definition for this version: [`ClassificationCategory` (v1, v1beta2)](#classificationcategory-v1)) | Harmful and sensitive categories identified in the input document. |
| `sentences` | `array<Sentence>` | Sentences in the input document. Populated if the user enables AnnotateTextRequest.Features.extract_syntax. |
| `tokens` | `array<Token>` | Tokens, along with their syntactic information, in the input document. Populated if the user enables AnnotateTextRequest.Features.extract_syntax. |

### `ClassificationCategory` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The classifier's confidence of the category. Number represents how certain the classifier is that this category represents the given text. |
| `name` | string | The name of the category representing the document. |
| `severity` | number (float) | Optional. The classifier's severity of the category. This is only present when the ModerateTextRequest.ModelVersion is set to MODEL_VERSION_2, and the corresponding category has a severity score. |

### `ClassificationCategory` (v1) fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The classifier's confidence of the category. Number represents how certain the classifier is that this category represents the given text. |
| `name` | string | The name of the category representing the document. |

### `ClassificationModelOptions` fields

| Field | Type | Description |
|---|---|---|
| `v1Model` | ClassificationModelOptionsV1Model | Setting this field will use the V1 model and V1 content categories version. The V1 model is a legacy model; support for this will be discontinued in the future. |
| `v2Model` | ClassificationModelOptionsV2Model | Setting this field will use the V2 model with the appropriate content categories version. The V2 model is a better performing model. |

### `ClassificationModelOptionsV2Model` fields

| Field | Type | Description |
|---|---|---|
| `contentCategoriesVersion` | string enum | The content categories used for classification. Values: `CONTENT_CATEGORIES_VERSION_UNSPECIFIED`, `V1`, `V2`. `CONTENT_CATEGORIES_VERSION_UNSPECIFIED` defaults to `V1`. |

### `ClassifyTextRequest` fields

| Field | Type | Description |
|---|---|---|
| `document` | Document (definition for this version: [`Document` (v2)](#document)) | Required. Input document. |

### `ClassifyTextRequest` (v1) fields

| Field | Type | Description |
|---|---|---|
| `classificationModelOptions` | ClassificationModelOptions | Optional. Model options to use for classification. Defaults to v1 options if not specified. |
| `document` | Document (definitions by version: [`Document` (v1)](#document-v1), [`Document` (v1beta2)](#document-v1beta2)) | Required. Input document. |

### `ClassifyTextResponse` fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<ClassificationCategory>` (definition for this version: [`ClassificationCategory` (v2)](#classificationcategory)) | Categories representing the input document. |
| `languageCode` | string | The language of the text, which will be the same as the language specified in the request or, if not specified, the automatically-detected language. See Document.language_code field for more details. |
| `languageSupported` | boolean | Whether the language is officially supported. The API may still return a response when the language is not supported, but it is on a best effort basis. |

### `ClassifyTextResponse` (v1) fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<ClassificationCategory>` (definition for this version: [`ClassificationCategory` (v1, v1beta2)](#classificationcategory-v1)) | Categories representing the input document. |

### `Color` fields

| Field | Type | Description |
|---|---|---|
| `alpha` | number (float) | The fraction of this color that should be applied to the pixel. That is, the final pixel color is defined by the equation: `pixel color = alpha * (this color) + (1.0 - alpha) * (background color)` This means that a value of 1.0 corresponds to a solid color, whereas a value of 0.0 corresponds to a completely transparent color. This uses a wrapper message rather than a simple float scalar so that it is possible to distinguish between a default value and the value being unset. If omitted, this color object is rendered as a solid color (as if the alpha value had been explicitly given a value of 1.0). |
| `blue` | number (float) | The amount of blue in the color as a value in the interval \[0, 1\]. |
| `green` | number (float) | The amount of green in the color as a value in the interval \[0, 1\]. |
| `red` | number (float) | The amount of red in the color as a value in the interval \[0, 1\]. |

### `CpuMetric` fields

| Field | Type | Description |
|---|---|---|
| `coreNumber` | string (int64) | Required. Number of CPU cores. |
| `coreSec` | string (int64) | Required. Total seconds of core usage, e.g. 4. |
| `cpuType` | string enum | Required. Type of cpu, e.g. N2. Values: `UNKNOWN_CPU_TYPE`, `A2`, `A3`, `A4`, `A4X`, `C2`, `C2D`, `CUSTOM`, `E2`, `G2`, `G4`, `C3`, `C4`, `C4A`, `C4D`, `N4`, `N4A`, `C3D`, `M2`, `M1`, `N1`, `N2_CUSTOM`, `N2`, `N2D`. |
| `machineSpec` | string enum | Required. Machine spec, e.g. N1_STANDARD_4. Values: `UNKNOWN_MACHINE_SPEC`, `N1_STANDARD_2`, `N1_STANDARD_4`, `N1_STANDARD_8`, `N1_STANDARD_16`, `N1_STANDARD_32`, `N1_STANDARD_64`, `N1_STANDARD_96`, `N1_HIGHMEM_2`, `N1_HIGHMEM_4`, `N1_HIGHMEM_8`, `N1_HIGHMEM_16`, `N1_HIGHMEM_32`, `N1_HIGHMEM_64`, `N1_HIGHMEM_96`, `N1_HIGHCPU_2`, `N1_HIGHCPU_4`, `N1_HIGHCPU_8`, `N1_HIGHCPU_16`, `N1_HIGHCPU_32`, `N1_HIGHCPU_64`, `N1_HIGHCPU_96`, `A2_HIGHGPU_1G`, `A2_HIGHGPU_2G`, `A2_HIGHGPU_4G`, `A2_HIGHGPU_8G`, `A2_MEGAGPU_16G`, `A2_ULTRAGPU_1G`, `A2_ULTRAGPU_2G`, `A2_ULTRAGPU_4G`, `A2_ULTRAGPU_8G`, `A3_HIGHGPU_1G`, `A3_HIGHGPU_2G`, `A3_HIGHGPU_4G`, `A3_HIGHGPU_8G`, `A3_MEGAGPU_8G`, `A3_ULTRAGPU_8G`, `A3_EDGEGPU_8G`, `A4_HIGHGPU_8G`, `A4X_HIGHGPU_4G`, `E2_STANDARD_2`, `E2_STANDARD_4`, `E2_STANDARD_8`, `E2_STANDARD_16`, `E2_STANDARD_32`, `E2_HIGHMEM_2`, `E2_HIGHMEM_4`, `E2_HIGHMEM_8`, `E2_HIGHMEM_16`, `E2_HIGHCPU_2`, `E2_HIGHCPU_4`, `E2_HIGHCPU_8`, `E2_HIGHCPU_16`, `E2_HIGHCPU_32`, `N2_STANDARD_2`, `N2_STANDARD_4`, `N2_STANDARD_8`, `N2_STANDARD_16`, `N2_STANDARD_32`, `N2_STANDARD_48`, `N2_STANDARD_64`, `N2_STANDARD_80`, `N2_STANDARD_96`, `N2_STANDARD_128`, `N2_HIGHMEM_2`, `N2_HIGHMEM_4`, `N2_HIGHMEM_8`, `N2_HIGHMEM_16`, `N2_HIGHMEM_32`, `N2_HIGHMEM_48`, `N2_HIGHMEM_64`, `N2_HIGHMEM_80`, `N2_HIGHMEM_96`, `N2_HIGHMEM_128`, `N2_HIGHCPU_2`, `N2_HIGHCPU_4`, `N2_HIGHCPU_8`, `N2_HIGHCPU_16`, `N2_HIGHCPU_32`, `N2_HIGHCPU_48`, `N2_HIGHCPU_64`, `N2_HIGHCPU_80`, `N2_HIGHCPU_96`, `N2D_STANDARD_2`, `N2D_STANDARD_4`, `N2D_STANDARD_8`, `N2D_STANDARD_16`, `N2D_STANDARD_32`, `N2D_STANDARD_48`, `N2D_STANDARD_64`, `N2D_STANDARD_80`, `N2D_STANDARD_96`, `N2D_STANDARD_128`, `N2D_STANDARD_224`, `N2D_HIGHMEM_2`, `N2D_HIGHMEM_4`, `N2D_HIGHMEM_8`, `N2D_HIGHMEM_16`, `N2D_HIGHMEM_32`, `N2D_HIGHMEM_48`, `N2D_HIGHMEM_64`, `N2D_HIGHMEM_80`, `N2D_HIGHMEM_96`, `N2D_HIGHCPU_2`, `N2D_HIGHCPU_4`, `N2D_HIGHCPU_8`, `N2D_HIGHCPU_16`, `N2D_HIGHCPU_32`, `N2D_HIGHCPU_48`, `N2D_HIGHCPU_64`, `N2D_HIGHCPU_80`, `N2D_HIGHCPU_96`, `N2D_HIGHCPU_128`, `N2D_HIGHCPU_224`, `C2_STANDARD_4`, `C2_STANDARD_8`, `C2_STANDARD_16`, `C2_STANDARD_30`, `C2_STANDARD_60`, `C2D_STANDARD_2`, `C2D_STANDARD_4`, `C2D_STANDARD_8`, `C2D_STANDARD_16`, `C2D_STANDARD_32`, `C2D_STANDARD_56`, `C2D_STANDARD_112`, `C2D_HIGHCPU_2`, `C2D_HIGHCPU_4`, `C2D_HIGHCPU_8`, `C2D_HIGHCPU_16`, `C2D_HIGHCPU_32`, `C2D_HIGHCPU_56`, `C2D_HIGHCPU_112`, `C2D_HIGHMEM_2`, `C2D_HIGHMEM_4`, `C2D_HIGHMEM_8`, `C2D_HIGHMEM_16`, `C2D_HIGHMEM_32`, `C2D_HIGHMEM_56`, `C2D_HIGHMEM_112`, `G2_STANDARD_4`, `G2_STANDARD_8`, `G2_STANDARD_12`, `G2_STANDARD_16`, `G2_STANDARD_24`, `G2_STANDARD_32`, `G2_STANDARD_48`, `G2_STANDARD_96`, `G4_STANDARD_48`, `C3_STANDARD_4`, `C3_STANDARD_8`, `C3_STANDARD_22`, `C3_STANDARD_44`, `C3_STANDARD_88`, `C3_STANDARD_176`, `C3_HIGHCPU_4`, `C3_HIGHCPU_8`, `C3_HIGHCPU_22`, `C3_HIGHCPU_44`, `C3_HIGHCPU_88`, `C3_HIGHCPU_176`, `C3_HIGHMEM_4`, `C3_HIGHMEM_8`, `C3_HIGHMEM_22`, `C3_HIGHMEM_44`, `C3_HIGHMEM_88`, `C3_HIGHMEM_176`, `C4_STANDARD_8`, `C4_STANDARD_16`, `C4_STANDARD_24`, `C4_STANDARD_32`, `C4_STANDARD_48`, `C4_STANDARD_96`, `C4_STANDARD_144`, `C4_STANDARD_192`, `C4_STANDARD_288`, `C4_HIGHCPU_8`, `C4_HIGHCPU_16`, `C4_HIGHCPU_24`, `C4_HIGHCPU_32`, `C4_HIGHCPU_48`, `C4_HIGHCPU_96`, `C4_HIGHCPU_144`, `C4_HIGHCPU_192`, `C4_HIGHCPU_288`, `C4_HIGHMEM_8`, `C4_HIGHMEM_16`, `C4_HIGHMEM_24`, `C4_HIGHMEM_32`, `C4_HIGHMEM_48`, `C4_HIGHMEM_96`, `C4_HIGHMEM_144`, `C4_HIGHMEM_192`, `C4_HIGHMEM_288`, `C4A_STANDARD_8`, `C4A_STANDARD_16`, `C4A_STANDARD_32`, `C4A_STANDARD_48`, `C4A_STANDARD_64`, `C4A_STANDARD_72`, `C4A_HIGHCPU_8`, `C4A_HIGHCPU_16`, `C4A_HIGHCPU_32`, `C4A_HIGHCPU_48`, `C4A_HIGHCPU_64`, `C4A_HIGHCPU_72`, `C4A_HIGHMEM_8`, `C4A_HIGHMEM_16`, `C4A_HIGHMEM_32`, `C4A_HIGHMEM_48`, `C4A_HIGHMEM_64`, `C4A_HIGHMEM_72`, `C4D_STANDARD_2`, `C4D_STANDARD_4`, `C4D_STANDARD_8`, `C4D_STANDARD_16`, `C4D_STANDARD_32`, `C4D_STANDARD_48`, `C4D_STANDARD_64`, `C4D_STANDARD_96`, `C4D_STANDARD_192`, `C4D_STANDARD_384`, `C4D_HIGHCPU_2`, `C4D_HIGHCPU_4`, `C4D_HIGHCPU_8`, `C4D_HIGHCPU_16`, `C4D_HIGHCPU_32`, `C4D_HIGHCPU_48`, `C4D_HIGHCPU_64`, `C4D_HIGHCPU_96`, `C4D_HIGHCPU_192`, `C4D_HIGHCPU_384`, `C4D_HIGHMEM_2`, `C4D_HIGHMEM_4`, `C4D_HIGHMEM_8`, `C4D_HIGHMEM_16`, `C4D_HIGHMEM_32`, `C4D_HIGHMEM_48`, `C4D_HIGHMEM_64`, `C4D_HIGHMEM_96`, `C4D_HIGHMEM_192`, `C4D_HIGHMEM_384`, `N4_STANDARD_2`, `N4_STANDARD_4`, `N4_STANDARD_8`, `N4_STANDARD_16`, `N4_STANDARD_32`, `N4_STANDARD_48`, `N4_STANDARD_64`, `N4_STANDARD_80`, `N4_HIGHCPU_2`, `N4_HIGHCPU_4`, `N4_HIGHCPU_8`, `N4_HIGHCPU_16`, `N4_HIGHCPU_32`, `N4_HIGHCPU_48`, `N4_HIGHCPU_64`, `N4_HIGHCPU_80`, `N4_HIGHMEM_2`, `N4_HIGHMEM_4`, `N4_HIGHMEM_8`, `N4_HIGHMEM_16`, `N4_HIGHMEM_32`, `N4_HIGHMEM_48`, `N4_HIGHMEM_64`, `N4_HIGHMEM_80`, `N4A_STANDARD_2`, `N4A_STANDARD_4`, `N4A_STANDARD_8`, `N4A_STANDARD_16`, `N4A_STANDARD_32`, `N4A_STANDARD_48`, `N4A_STANDARD_64`, `N4A_HIGHCPU_2`, `N4A_HIGHCPU_4`, `N4A_HIGHCPU_8`, `N4A_HIGHCPU_16`, `N4A_HIGHCPU_32`, `N4A_HIGHCPU_48`, `N4A_HIGHCPU_64`, `N4A_HIGHMEM_2`, `N4A_HIGHMEM_4`, `N4A_HIGHMEM_8`, `N4A_HIGHMEM_16`, `N4A_HIGHMEM_32`, `N4A_HIGHMEM_48`, `N4A_HIGHMEM_64`, `C3D_STANDARD_8`, `C3D_STANDARD_16`, `C3D_STANDARD_30`, `C3D_STANDARD_60`, `C3D_STANDARD_90`, `C3D_STANDARD_180`, `C3D_STANDARD_360`, `C3D_HIGHCPU_8`, `C3D_HIGHCPU_16`, `C3D_HIGHCPU_30`, `C3D_HIGHCPU_60`, `C3D_HIGHCPU_90`, `C3D_HIGHCPU_180`, `C3D_HIGHCPU_360`, `C3D_HIGHMEM_8`, `C3D_HIGHMEM_16`, `C3D_HIGHMEM_30`, `C3D_HIGHMEM_60`, `C3D_HIGHMEM_90`, `C3D_HIGHMEM_180`, `C3D_HIGHMEM_360`. |
| `trackingLabels` | `map<string, string>` | Billing tracking labels. They do not contain any user data but only the labels set by Vertex Core Infra itself. Tracking labels' keys are defined with special format: goog-\[\p{Ll}\p{N}\]+ E.g. "key": "goog-k8s-cluster-name","value": "us-east1-b4rk" |

### `DependencyEdge` fields

| Field | Type | Description |
|---|---|---|
| `headTokenIndex` | integer (int32) | Represents the head of this token in the dependency tree. This is the index of the token which has an arc going to this token. The index is the position of the token in the array of tokens returned by the API method. If this token is a root token, then the `head_token_index` is its own index. |
| `label` | string enum | The parse label for the token. Values: `UNKNOWN`, `ABBREV`, `ACOMP`, `ADVCL`, `ADVMOD`, `AMOD`, `APPOS`, `ATTR`, `AUX`, `AUXPASS`, `CC`, `CCOMP`, `CONJ`, `CSUBJ`, `CSUBJPASS`, `DEP`, `DET`, `DISCOURSE`, `DOBJ`, `EXPL`, `GOESWITH`, `IOBJ`, `MARK`, `MWE`, `MWV`, `NEG`, `NN`, `NPADVMOD`, `NSUBJ`, `NSUBJPASS`, `NUM`, `NUMBER`, `P`, `PARATAXIS`, `PARTMOD`, `PCOMP`, `POBJ`, `POSS`, `POSTNEG`, `PRECOMP`, `PRECONJ`, `PREDET`, `PREF`, `PREP`, `PRONL`, `PRT`, `PS`, `QUANTMOD`, `RCMOD`, `RCMODREL`, `RDROP`, `REF`, `REMNANT`, `REPARANDUM`, `ROOT`, `SNUM`, `SUFF`, `TMOD`, `TOPIC`, `VMOD`, `VOCATIVE`, `XCOMP`, `SUFFIX`, `TITLE`, `ADVPHMOD`, `AUXCAUS`, `AUXVV`, `DTMOD`, `FOREIGN`, `KW`, `LIST`, `NOMC`, `NOMCSUBJ`, `NOMCSUBJPASS`, `NUMC`, `COP`, `DISLOCATED`, `ASP`, `GMOD`, `GOBJ`, `INFMOD`, `MES`, `NCOMP`. |

### `DiskMetric` fields

| Field | Type | Description |
|---|---|---|
| `diskType` | string enum | Required. Type of Disk, e.g. REGIONAL_SSD. Values: `UNKNOWN_DISK_TYPE`, `REGIONAL_SSD`, `REGIONAL_STORAGE`, `PD_SSD`, `PD_STANDARD`, `STORAGE_SNAPSHOT`. |
| `gibSec` | string (int64) | Required. Seconds of physical disk usage, e.g. 3600. |

### `Document` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The content of the input in string format. Cloud audit logging exempt since it is based on user data. |
| `gcsContentUri` | string | The Google Cloud Storage URI where the file content is located. This URI must be of the form: gs://bucket_name/object_name. For more details, see https://cloud.google.com/storage/docs/reference-uris. NOTE: Cloud Storage object versioning is not supported. |
| `languageCode` | string | Optional. The language of the document (if not specified, the language is automatically detected). Both ISO and BCP-47 language codes are accepted. Language Support (https://cloud.google.com/natural-language/docs/languages) lists currently supported languages for each API method. If the language (either specified by the caller or automatically detected) is not supported by the called API method, an `INVALID_ARGUMENT` error is returned. |
| `type` | string enum | Required. If the type is not set or is `TYPE_UNSPECIFIED`, returns an `INVALID_ARGUMENT` error. Values: `TYPE_UNSPECIFIED`, `PLAIN_TEXT`, `HTML`. |

### `Document` (v1) fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The content of the input in string format. Cloud audit logging exempt since it is based on user data. |
| `gcsContentUri` | string | The Google Cloud Storage URI where the file content is located. This URI must be of the form: gs://bucket_name/object_name. For more details, see https://cloud.google.com/storage/docs/reference-uris. NOTE: Cloud Storage object versioning is not supported. |
| `language` | string | The language of the document (if not specified, the language is automatically detected). Both ISO and BCP-47 language codes are accepted. Language Support (https://cloud.google.com/natural-language/docs/languages) lists currently supported languages for each API method. If the language (either specified by the caller or automatically detected) is not supported by the called API method, an `INVALID_ARGUMENT` error is returned. |
| `type` | string enum | Required. If the type is not set or is `TYPE_UNSPECIFIED`, returns an `INVALID_ARGUMENT` error. Values: `TYPE_UNSPECIFIED`, `PLAIN_TEXT`, `HTML`. |

### `Document` (v1beta2) fields

| Field | Type | Description |
|---|---|---|
| `boilerplateHandling` | string enum | Indicates how detected boilerplate(e.g. advertisements, copyright declarations, banners) should be handled for this document. If not specified, boilerplate will be treated the same as content. Values: `BOILERPLATE_HANDLING_UNSPECIFIED`, `SKIP_BOILERPLATE`, `KEEP_BOILERPLATE`. |
| `content` | string | The content of the input in string format. Cloud audit logging exempt since it is based on user data. |
| `gcsContentUri` | string | The Google Cloud Storage URI where the file content is located. This URI must be of the form: gs://bucket_name/object_name. For more details, see https://cloud.google.com/storage/docs/reference-uris. NOTE: Cloud Storage object versioning is not supported. |
| `language` | string | The language of the document (if not specified, the language is automatically detected). Both ISO and BCP-47 language codes are accepted. Language Support (https://cloud.google.com/natural-language/docs/languages) lists currently supported languages for each API method. If the language (either specified by the caller or automatically detected) is not supported by the called API method, an `INVALID_ARGUMENT` error is returned. |
| `referenceWebUri` | string | The web URI where the document comes from. This URI is not used for fetching the content, but as a hint for analyzing the document. |
| `type` | string enum | Required. If the type is not set or is `TYPE_UNSPECIFIED`, returns an `INVALID_ARGUMENT` error. Values: `TYPE_UNSPECIFIED`, `PLAIN_TEXT`, `HTML`. |

### `Entity` fields

| Field | Type | Description |
|---|---|---|
| `mentions` | `array<EntityMention>` (definition for this version: [`EntityMention` (v2)](#entitymention)) | The mentions of this entity in the input document. The API currently supports proper noun mentions. |
| `metadata` | `map<string, string>` | Metadata associated with the entity. For the metadata associated with other entity types, see the Type table below. |
| `name` | string | The representative name for the entity. |
| `sentiment` | Sentiment | For calls to AnalyzeEntitySentiment this field will contain the aggregate sentiment expressed for this entity in the provided document. |
| `type` | string enum | The entity type. Values: `UNKNOWN`, `PERSON`, `LOCATION`, `ORGANIZATION`, `EVENT`, `WORK_OF_ART`, `CONSUMER_GOOD`, `OTHER`, `PHONE_NUMBER`, `ADDRESS`, `DATE`, `NUMBER`, `PRICE`. |

### `Entity` (v1) fields

| Field | Type | Description |
|---|---|---|
| `mentions` | `array<EntityMention>` (definition for this version: [`EntityMention` (v1, v1beta2)](#entitymention-v1)) | The mentions of this entity in the input document. The API currently supports proper noun mentions. |
| `metadata` | `map<string, string>` | Metadata associated with the entity. For most entity types, the metadata is a Wikipedia URL (`wikipedia_url`) and Knowledge Graph MID (`mid`), if they are available. For the metadata associated with other entity types, see the Type table below. |
| `name` | string | The representative name for the entity. |
| `salience` | number (float) | The salience score associated with the entity in the \[0, 1.0\] range. The salience score for an entity provides information about the importance or centrality of that entity to the entire document text. Scores closer to 0 are less salient, while scores closer to 1.0 are highly salient. |
| `sentiment` | Sentiment | For calls to AnalyzeEntitySentiment or if AnnotateTextRequest.Features.extract_entity_sentiment is set to true, this field will contain the aggregate sentiment expressed for this entity in the provided document. |
| `type` | string enum | The entity type. Values: `UNKNOWN`, `PERSON`, `LOCATION`, `ORGANIZATION`, `EVENT`, `WORK_OF_ART`, `CONSUMER_GOOD`, `OTHER`, `PHONE_NUMBER`, `ADDRESS`, `DATE`, `NUMBER`, `PRICE`. |

### `EntityMention` fields

| Field | Type | Description |
|---|---|---|
| `probability` | number (float) | Probability score associated with the entity. The score shows the probability of the entity mention being the entity type. The score is in (0, 1\] range. |
| `sentiment` | Sentiment | For calls to AnalyzeEntitySentiment this field will contain the sentiment expressed for this mention of the entity in the provided document. |
| `text` | TextSpan | The mention text. |
| `type` | string enum | The type of the entity mention. Values: `TYPE_UNKNOWN`, `PROPER`, `COMMON`. |

### `EntityMention` (v1) fields

| Field | Type | Description |
|---|---|---|
| `sentiment` | Sentiment | For calls to AnalyzeEntitySentiment or if AnnotateTextRequest.Features.extract_entity_sentiment is set to true, this field will contain the sentiment expressed for this mention of the entity in the provided document. |
| `text` | TextSpan | The mention text. |
| `type` | string enum | The type of the entity mention. Values: `TYPE_UNKNOWN`, `PROPER`, `COMMON`. |

### `GpuMetric` fields

| Field | Type | Description |
|---|---|---|
| `gpuSec` | string (int64) | Required. Seconds of GPU usage, e.g. 3600. |
| `gpuType` | string enum | Required. Type of GPU, e.g. NVIDIA_TESLA_V100. Values: `UNKNOWN_GPU_TYPE`, `NVIDIA_TESLA_A100`, `NVIDIA_A100_80GB`, `NVIDIA_B200`, `NVIDIA_GB200`, `NVIDIA_TESLA_K80`, `NVIDIA_L4`, `NVIDIA_TESLA_P100`, `NVIDIA_TESLA_P4`, `NVIDIA_TESLA_T4`, `NVIDIA_TESLA_V100`, `NVIDIA_H100_80GB`, `NVIDIA_H100_MEGA_80GB`, `NVIDIA_H200_141GB`, `NVIDIA_RTX_PRO_6000`. |
| `machineSpec` | string enum | Required. Machine spec, e.g. N1_STANDARD_4. Values: `UNKNOWN_MACHINE_SPEC`, `N1_STANDARD_2`, `N1_STANDARD_4`, `N1_STANDARD_8`, `N1_STANDARD_16`, `N1_STANDARD_32`, `N1_STANDARD_64`, `N1_STANDARD_96`, `N1_HIGHMEM_2`, `N1_HIGHMEM_4`, `N1_HIGHMEM_8`, `N1_HIGHMEM_16`, `N1_HIGHMEM_32`, `N1_HIGHMEM_64`, `N1_HIGHMEM_96`, `N1_HIGHCPU_2`, `N1_HIGHCPU_4`, `N1_HIGHCPU_8`, `N1_HIGHCPU_16`, `N1_HIGHCPU_32`, `N1_HIGHCPU_64`, `N1_HIGHCPU_96`, `A2_HIGHGPU_1G`, `A2_HIGHGPU_2G`, `A2_HIGHGPU_4G`, `A2_HIGHGPU_8G`, `A2_MEGAGPU_16G`, `A2_ULTRAGPU_1G`, `A2_ULTRAGPU_2G`, `A2_ULTRAGPU_4G`, `A2_ULTRAGPU_8G`, `A3_HIGHGPU_1G`, `A3_HIGHGPU_2G`, `A3_HIGHGPU_4G`, `A3_HIGHGPU_8G`, `A3_MEGAGPU_8G`, `A3_ULTRAGPU_8G`, `A3_EDGEGPU_8G`, `A4_HIGHGPU_8G`, `A4X_HIGHGPU_4G`, `E2_STANDARD_2`, `E2_STANDARD_4`, `E2_STANDARD_8`, `E2_STANDARD_16`, `E2_STANDARD_32`, `E2_HIGHMEM_2`, `E2_HIGHMEM_4`, `E2_HIGHMEM_8`, `E2_HIGHMEM_16`, `E2_HIGHCPU_2`, `E2_HIGHCPU_4`, `E2_HIGHCPU_8`, `E2_HIGHCPU_16`, `E2_HIGHCPU_32`, `N2_STANDARD_2`, `N2_STANDARD_4`, `N2_STANDARD_8`, `N2_STANDARD_16`, `N2_STANDARD_32`, `N2_STANDARD_48`, `N2_STANDARD_64`, `N2_STANDARD_80`, `N2_STANDARD_96`, `N2_STANDARD_128`, `N2_HIGHMEM_2`, `N2_HIGHMEM_4`, `N2_HIGHMEM_8`, `N2_HIGHMEM_16`, `N2_HIGHMEM_32`, `N2_HIGHMEM_48`, `N2_HIGHMEM_64`, `N2_HIGHMEM_80`, `N2_HIGHMEM_96`, `N2_HIGHMEM_128`, `N2_HIGHCPU_2`, `N2_HIGHCPU_4`, `N2_HIGHCPU_8`, `N2_HIGHCPU_16`, `N2_HIGHCPU_32`, `N2_HIGHCPU_48`, `N2_HIGHCPU_64`, `N2_HIGHCPU_80`, `N2_HIGHCPU_96`, `N2D_STANDARD_2`, `N2D_STANDARD_4`, `N2D_STANDARD_8`, `N2D_STANDARD_16`, `N2D_STANDARD_32`, `N2D_STANDARD_48`, `N2D_STANDARD_64`, `N2D_STANDARD_80`, `N2D_STANDARD_96`, `N2D_STANDARD_128`, `N2D_STANDARD_224`, `N2D_HIGHMEM_2`, `N2D_HIGHMEM_4`, `N2D_HIGHMEM_8`, `N2D_HIGHMEM_16`, `N2D_HIGHMEM_32`, `N2D_HIGHMEM_48`, `N2D_HIGHMEM_64`, `N2D_HIGHMEM_80`, `N2D_HIGHMEM_96`, `N2D_HIGHCPU_2`, `N2D_HIGHCPU_4`, `N2D_HIGHCPU_8`, `N2D_HIGHCPU_16`, `N2D_HIGHCPU_32`, `N2D_HIGHCPU_48`, `N2D_HIGHCPU_64`, `N2D_HIGHCPU_80`, `N2D_HIGHCPU_96`, `N2D_HIGHCPU_128`, `N2D_HIGHCPU_224`, `C2_STANDARD_4`, `C2_STANDARD_8`, `C2_STANDARD_16`, `C2_STANDARD_30`, `C2_STANDARD_60`, `C2D_STANDARD_2`, `C2D_STANDARD_4`, `C2D_STANDARD_8`, `C2D_STANDARD_16`, `C2D_STANDARD_32`, `C2D_STANDARD_56`, `C2D_STANDARD_112`, `C2D_HIGHCPU_2`, `C2D_HIGHCPU_4`, `C2D_HIGHCPU_8`, `C2D_HIGHCPU_16`, `C2D_HIGHCPU_32`, `C2D_HIGHCPU_56`, `C2D_HIGHCPU_112`, `C2D_HIGHMEM_2`, `C2D_HIGHMEM_4`, `C2D_HIGHMEM_8`, `C2D_HIGHMEM_16`, `C2D_HIGHMEM_32`, `C2D_HIGHMEM_56`, `C2D_HIGHMEM_112`, `G2_STANDARD_4`, `G2_STANDARD_8`, `G2_STANDARD_12`, `G2_STANDARD_16`, `G2_STANDARD_24`, `G2_STANDARD_32`, `G2_STANDARD_48`, `G2_STANDARD_96`, `G4_STANDARD_48`, `C3_STANDARD_4`, `C3_STANDARD_8`, `C3_STANDARD_22`, `C3_STANDARD_44`, `C3_STANDARD_88`, `C3_STANDARD_176`, `C3_HIGHCPU_4`, `C3_HIGHCPU_8`, `C3_HIGHCPU_22`, `C3_HIGHCPU_44`, `C3_HIGHCPU_88`, `C3_HIGHCPU_176`, `C3_HIGHMEM_4`, `C3_HIGHMEM_8`, `C3_HIGHMEM_22`, `C3_HIGHMEM_44`, `C3_HIGHMEM_88`, `C3_HIGHMEM_176`, `C4_STANDARD_8`, `C4_STANDARD_16`, `C4_STANDARD_24`, `C4_STANDARD_32`, `C4_STANDARD_48`, `C4_STANDARD_96`, `C4_STANDARD_144`, `C4_STANDARD_192`, `C4_STANDARD_288`, `C4_HIGHCPU_8`, `C4_HIGHCPU_16`, `C4_HIGHCPU_24`, `C4_HIGHCPU_32`, `C4_HIGHCPU_48`, `C4_HIGHCPU_96`, `C4_HIGHCPU_144`, `C4_HIGHCPU_192`, `C4_HIGHCPU_288`, `C4_HIGHMEM_8`, `C4_HIGHMEM_16`, `C4_HIGHMEM_24`, `C4_HIGHMEM_32`, `C4_HIGHMEM_48`, `C4_HIGHMEM_96`, `C4_HIGHMEM_144`, `C4_HIGHMEM_192`, `C4_HIGHMEM_288`, `C4A_STANDARD_8`, `C4A_STANDARD_16`, `C4A_STANDARD_32`, `C4A_STANDARD_48`, `C4A_STANDARD_64`, `C4A_STANDARD_72`, `C4A_HIGHCPU_8`, `C4A_HIGHCPU_16`, `C4A_HIGHCPU_32`, `C4A_HIGHCPU_48`, `C4A_HIGHCPU_64`, `C4A_HIGHCPU_72`, `C4A_HIGHMEM_8`, `C4A_HIGHMEM_16`, `C4A_HIGHMEM_32`, `C4A_HIGHMEM_48`, `C4A_HIGHMEM_64`, `C4A_HIGHMEM_72`, `C4D_STANDARD_2`, `C4D_STANDARD_4`, `C4D_STANDARD_8`, `C4D_STANDARD_16`, `C4D_STANDARD_32`, `C4D_STANDARD_48`, `C4D_STANDARD_64`, `C4D_STANDARD_96`, `C4D_STANDARD_192`, `C4D_STANDARD_384`, `C4D_HIGHCPU_2`, `C4D_HIGHCPU_4`, `C4D_HIGHCPU_8`, `C4D_HIGHCPU_16`, `C4D_HIGHCPU_32`, `C4D_HIGHCPU_48`, `C4D_HIGHCPU_64`, `C4D_HIGHCPU_96`, `C4D_HIGHCPU_192`, `C4D_HIGHCPU_384`, `C4D_HIGHMEM_2`, `C4D_HIGHMEM_4`, `C4D_HIGHMEM_8`, `C4D_HIGHMEM_16`, `C4D_HIGHMEM_32`, `C4D_HIGHMEM_48`, `C4D_HIGHMEM_64`, `C4D_HIGHMEM_96`, `C4D_HIGHMEM_192`, `C4D_HIGHMEM_384`, `N4_STANDARD_2`, `N4_STANDARD_4`, `N4_STANDARD_8`, `N4_STANDARD_16`, `N4_STANDARD_32`, `N4_STANDARD_48`, `N4_STANDARD_64`, `N4_STANDARD_80`, `N4_HIGHCPU_2`, `N4_HIGHCPU_4`, `N4_HIGHCPU_8`, `N4_HIGHCPU_16`, `N4_HIGHCPU_32`, `N4_HIGHCPU_48`, `N4_HIGHCPU_64`, `N4_HIGHCPU_80`, `N4_HIGHMEM_2`, `N4_HIGHMEM_4`, `N4_HIGHMEM_8`, `N4_HIGHMEM_16`, `N4_HIGHMEM_32`, `N4_HIGHMEM_48`, `N4_HIGHMEM_64`, `N4_HIGHMEM_80`, `N4A_STANDARD_2`, `N4A_STANDARD_4`, `N4A_STANDARD_8`, `N4A_STANDARD_16`, `N4A_STANDARD_32`, `N4A_STANDARD_48`, `N4A_STANDARD_64`, `N4A_HIGHCPU_2`, `N4A_HIGHCPU_4`, `N4A_HIGHCPU_8`, `N4A_HIGHCPU_16`, `N4A_HIGHCPU_32`, `N4A_HIGHCPU_48`, `N4A_HIGHCPU_64`, `N4A_HIGHMEM_2`, `N4A_HIGHMEM_4`, `N4A_HIGHMEM_8`, `N4A_HIGHMEM_16`, `N4A_HIGHMEM_32`, `N4A_HIGHMEM_48`, `N4A_HIGHMEM_64`, `C3D_STANDARD_8`, `C3D_STANDARD_16`, `C3D_STANDARD_30`, `C3D_STANDARD_60`, `C3D_STANDARD_90`, `C3D_STANDARD_180`, `C3D_STANDARD_360`, `C3D_HIGHCPU_8`, `C3D_HIGHCPU_16`, `C3D_HIGHCPU_30`, `C3D_HIGHCPU_60`, `C3D_HIGHCPU_90`, `C3D_HIGHCPU_180`, `C3D_HIGHCPU_360`, `C3D_HIGHMEM_8`, `C3D_HIGHMEM_16`, `C3D_HIGHMEM_30`, `C3D_HIGHMEM_60`, `C3D_HIGHMEM_90`, `C3D_HIGHMEM_180`, `C3D_HIGHMEM_360`. |
| `trackingLabels` | `map<string, string>` | Billing tracking labels. They do not contain any user data but only the labels set by Vertex Core Infra itself. Tracking labels' keys are defined with special format: goog-\[\p{Ll}\p{N}\]+ E.g. "key": "goog-k8s-cluster-name","value": "us-east1-b4rk" |

### `InfraUsage` fields

| Field | Type | Description |
|---|---|---|
| `cpuMetrics` | `array<CpuMetric>` | Aggregated core metrics since requested start_time. |
| `diskMetrics` | `array<DiskMetric>` | Aggregated persistent disk metrics since requested start_time. |
| `gpuMetrics` | `array<GpuMetric>` | Aggregated gpu metrics since requested start_time. |
| `ramMetrics` | `array<RamMetric>` | Aggregated ram metrics since requested start_time. |
| `tpuMetrics` | `array<TpuMetric>` | Aggregated tpu metrics since requested start_time. |

### `ModerateTextRequest` fields

| Field | Type | Description |
|---|---|---|
| `document` | Document (definition for this version: [`Document` (v2)](#document)) | Required. Input document. |
| `modelVersion` | string enum | Optional. The model version to use for ModerateText. Values: `MODEL_VERSION_UNSPECIFIED`, `MODEL_VERSION_1`, `MODEL_VERSION_2`. |

### `ModerateTextRequest` (v1) fields

| Field | Type | Description |
|---|---|---|
| `document` | Document (definitions by version: [`Document` (v1)](#document-v1), [`Document` (v1beta2)](#document-v1beta2)) | Required. Input document. |

### `ModerateTextResponse` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | The language of the text, which will be the same as the language specified in the request or, if not specified, the automatically-detected language. See Document.language_code field for more details. |
| `languageSupported` | boolean | Whether the language is officially supported. The API may still return a response when the language is not supported, but it is on a best effort basis. |
| `moderationCategories` | `array<ClassificationCategory>` (definition for this version: [`ClassificationCategory` (v2)](#classificationcategory)) | Harmful and sensitive categories representing the input document. |

### `ModerateTextResponse` (v1) fields

| Field | Type | Description |
|---|---|---|
| `moderationCategories` | `array<ClassificationCategory>` (definition for this version: [`ClassificationCategory` (v1, v1beta2)](#classificationcategory-v1)) | Harmful and sensitive categories representing the input document. |

### `PartOfSpeech` fields

| Field | Type | Description |
|---|---|---|
| `aspect` | string enum | The grammatical aspect. Values: `ASPECT_UNKNOWN`, `PERFECTIVE`, `IMPERFECTIVE`, `PROGRESSIVE`. |
| `case` | string enum | The grammatical case. Values: `CASE_UNKNOWN`, `ACCUSATIVE`, `ADVERBIAL`, `COMPLEMENTIVE`, `DATIVE`, `GENITIVE`, `INSTRUMENTAL`, `LOCATIVE`, `NOMINATIVE`, `OBLIQUE`, `PARTITIVE`, `PREPOSITIONAL`, `REFLEXIVE_CASE`, `RELATIVE_CASE`, `VOCATIVE`. |
| `form` | string enum | The grammatical form. Values: `FORM_UNKNOWN`, `ADNOMIAL`, `AUXILIARY`, `COMPLEMENTIZER`, `FINAL_ENDING`, `GERUND`, `REALIS`, `IRREALIS`, `SHORT`, `LONG`, `ORDER`, `SPECIFIC`. |
| `gender` | string enum | The grammatical gender. Values: `GENDER_UNKNOWN`, `FEMININE`, `MASCULINE`, `NEUTER`. |
| `mood` | string enum | The grammatical mood. Values: `MOOD_UNKNOWN`, `CONDITIONAL_MOOD`, `IMPERATIVE`, `INDICATIVE`, `INTERROGATIVE`, `JUSSIVE`, `SUBJUNCTIVE`. |
| `number` | string enum | The grammatical number. Values: `NUMBER_UNKNOWN`, `SINGULAR`, `PLURAL`, `DUAL`. |
| `person` | string enum | The grammatical person. Values: `PERSON_UNKNOWN`, `FIRST`, `SECOND`, `THIRD`, `REFLEXIVE_PERSON`. |
| `proper` | string enum | The grammatical properness. Values: `PROPER_UNKNOWN`, `PROPER`, `NOT_PROPER`. |
| `reciprocity` | string enum | The grammatical reciprocity. Values: `RECIPROCITY_UNKNOWN`, `RECIPROCAL`, `NON_RECIPROCAL`. |
| `tag` | string enum | The part of speech tag. Values: `UNKNOWN`, `ADJ`, `ADP`, `ADV`, `CONJ`, `DET`, `NOUN`, `NUM`, `PRON`, `PRT`, `PUNCT`, `VERB`, `X`, `AFFIX`. |
| `tense` | string enum | The grammatical tense. Values: `TENSE_UNKNOWN`, `CONDITIONAL_TENSE`, `FUTURE`, `PAST`, `PRESENT`, `IMPERFECT`, `PLUPERFECT`. |
| `voice` | string enum | The grammatical voice. Values: `VOICE_UNKNOWN`, `ACTIVE`, `CAUSATIVE`, `PASSIVE`. |

### `RamMetric` fields

| Field | Type | Description |
|---|---|---|
| `gibSec` | string (int64) | Required. VM memory in Gigabyte second, e.g. 3600. Using int64 type to match billing metrics definition. |
| `machineSpec` | string enum | Required. Machine spec, e.g. N1_STANDARD_4. Values: `UNKNOWN_MACHINE_SPEC`, `N1_STANDARD_2`, `N1_STANDARD_4`, `N1_STANDARD_8`, `N1_STANDARD_16`, `N1_STANDARD_32`, `N1_STANDARD_64`, `N1_STANDARD_96`, `N1_HIGHMEM_2`, `N1_HIGHMEM_4`, `N1_HIGHMEM_8`, `N1_HIGHMEM_16`, `N1_HIGHMEM_32`, `N1_HIGHMEM_64`, `N1_HIGHMEM_96`, `N1_HIGHCPU_2`, `N1_HIGHCPU_4`, `N1_HIGHCPU_8`, `N1_HIGHCPU_16`, `N1_HIGHCPU_32`, `N1_HIGHCPU_64`, `N1_HIGHCPU_96`, `A2_HIGHGPU_1G`, `A2_HIGHGPU_2G`, `A2_HIGHGPU_4G`, `A2_HIGHGPU_8G`, `A2_MEGAGPU_16G`, `A2_ULTRAGPU_1G`, `A2_ULTRAGPU_2G`, `A2_ULTRAGPU_4G`, `A2_ULTRAGPU_8G`, `A3_HIGHGPU_1G`, `A3_HIGHGPU_2G`, `A3_HIGHGPU_4G`, `A3_HIGHGPU_8G`, `A3_MEGAGPU_8G`, `A3_ULTRAGPU_8G`, `A3_EDGEGPU_8G`, `A4_HIGHGPU_8G`, `A4X_HIGHGPU_4G`, `E2_STANDARD_2`, `E2_STANDARD_4`, `E2_STANDARD_8`, `E2_STANDARD_16`, `E2_STANDARD_32`, `E2_HIGHMEM_2`, `E2_HIGHMEM_4`, `E2_HIGHMEM_8`, `E2_HIGHMEM_16`, `E2_HIGHCPU_2`, `E2_HIGHCPU_4`, `E2_HIGHCPU_8`, `E2_HIGHCPU_16`, `E2_HIGHCPU_32`, `N2_STANDARD_2`, `N2_STANDARD_4`, `N2_STANDARD_8`, `N2_STANDARD_16`, `N2_STANDARD_32`, `N2_STANDARD_48`, `N2_STANDARD_64`, `N2_STANDARD_80`, `N2_STANDARD_96`, `N2_STANDARD_128`, `N2_HIGHMEM_2`, `N2_HIGHMEM_4`, `N2_HIGHMEM_8`, `N2_HIGHMEM_16`, `N2_HIGHMEM_32`, `N2_HIGHMEM_48`, `N2_HIGHMEM_64`, `N2_HIGHMEM_80`, `N2_HIGHMEM_96`, `N2_HIGHMEM_128`, `N2_HIGHCPU_2`, `N2_HIGHCPU_4`, `N2_HIGHCPU_8`, `N2_HIGHCPU_16`, `N2_HIGHCPU_32`, `N2_HIGHCPU_48`, `N2_HIGHCPU_64`, `N2_HIGHCPU_80`, `N2_HIGHCPU_96`, `N2D_STANDARD_2`, `N2D_STANDARD_4`, `N2D_STANDARD_8`, `N2D_STANDARD_16`, `N2D_STANDARD_32`, `N2D_STANDARD_48`, `N2D_STANDARD_64`, `N2D_STANDARD_80`, `N2D_STANDARD_96`, `N2D_STANDARD_128`, `N2D_STANDARD_224`, `N2D_HIGHMEM_2`, `N2D_HIGHMEM_4`, `N2D_HIGHMEM_8`, `N2D_HIGHMEM_16`, `N2D_HIGHMEM_32`, `N2D_HIGHMEM_48`, `N2D_HIGHMEM_64`, `N2D_HIGHMEM_80`, `N2D_HIGHMEM_96`, `N2D_HIGHCPU_2`, `N2D_HIGHCPU_4`, `N2D_HIGHCPU_8`, `N2D_HIGHCPU_16`, `N2D_HIGHCPU_32`, `N2D_HIGHCPU_48`, `N2D_HIGHCPU_64`, `N2D_HIGHCPU_80`, `N2D_HIGHCPU_96`, `N2D_HIGHCPU_128`, `N2D_HIGHCPU_224`, `C2_STANDARD_4`, `C2_STANDARD_8`, `C2_STANDARD_16`, `C2_STANDARD_30`, `C2_STANDARD_60`, `C2D_STANDARD_2`, `C2D_STANDARD_4`, `C2D_STANDARD_8`, `C2D_STANDARD_16`, `C2D_STANDARD_32`, `C2D_STANDARD_56`, `C2D_STANDARD_112`, `C2D_HIGHCPU_2`, `C2D_HIGHCPU_4`, `C2D_HIGHCPU_8`, `C2D_HIGHCPU_16`, `C2D_HIGHCPU_32`, `C2D_HIGHCPU_56`, `C2D_HIGHCPU_112`, `C2D_HIGHMEM_2`, `C2D_HIGHMEM_4`, `C2D_HIGHMEM_8`, `C2D_HIGHMEM_16`, `C2D_HIGHMEM_32`, `C2D_HIGHMEM_56`, `C2D_HIGHMEM_112`, `G2_STANDARD_4`, `G2_STANDARD_8`, `G2_STANDARD_12`, `G2_STANDARD_16`, `G2_STANDARD_24`, `G2_STANDARD_32`, `G2_STANDARD_48`, `G2_STANDARD_96`, `G4_STANDARD_48`, `C3_STANDARD_4`, `C3_STANDARD_8`, `C3_STANDARD_22`, `C3_STANDARD_44`, `C3_STANDARD_88`, `C3_STANDARD_176`, `C3_HIGHCPU_4`, `C3_HIGHCPU_8`, `C3_HIGHCPU_22`, `C3_HIGHCPU_44`, `C3_HIGHCPU_88`, `C3_HIGHCPU_176`, `C3_HIGHMEM_4`, `C3_HIGHMEM_8`, `C3_HIGHMEM_22`, `C3_HIGHMEM_44`, `C3_HIGHMEM_88`, `C3_HIGHMEM_176`, `C4_STANDARD_8`, `C4_STANDARD_16`, `C4_STANDARD_24`, `C4_STANDARD_32`, `C4_STANDARD_48`, `C4_STANDARD_96`, `C4_STANDARD_144`, `C4_STANDARD_192`, `C4_STANDARD_288`, `C4_HIGHCPU_8`, `C4_HIGHCPU_16`, `C4_HIGHCPU_24`, `C4_HIGHCPU_32`, `C4_HIGHCPU_48`, `C4_HIGHCPU_96`, `C4_HIGHCPU_144`, `C4_HIGHCPU_192`, `C4_HIGHCPU_288`, `C4_HIGHMEM_8`, `C4_HIGHMEM_16`, `C4_HIGHMEM_24`, `C4_HIGHMEM_32`, `C4_HIGHMEM_48`, `C4_HIGHMEM_96`, `C4_HIGHMEM_144`, `C4_HIGHMEM_192`, `C4_HIGHMEM_288`, `C4A_STANDARD_8`, `C4A_STANDARD_16`, `C4A_STANDARD_32`, `C4A_STANDARD_48`, `C4A_STANDARD_64`, `C4A_STANDARD_72`, `C4A_HIGHCPU_8`, `C4A_HIGHCPU_16`, `C4A_HIGHCPU_32`, `C4A_HIGHCPU_48`, `C4A_HIGHCPU_64`, `C4A_HIGHCPU_72`, `C4A_HIGHMEM_8`, `C4A_HIGHMEM_16`, `C4A_HIGHMEM_32`, `C4A_HIGHMEM_48`, `C4A_HIGHMEM_64`, `C4A_HIGHMEM_72`, `C4D_STANDARD_2`, `C4D_STANDARD_4`, `C4D_STANDARD_8`, `C4D_STANDARD_16`, `C4D_STANDARD_32`, `C4D_STANDARD_48`, `C4D_STANDARD_64`, `C4D_STANDARD_96`, `C4D_STANDARD_192`, `C4D_STANDARD_384`, `C4D_HIGHCPU_2`, `C4D_HIGHCPU_4`, `C4D_HIGHCPU_8`, `C4D_HIGHCPU_16`, `C4D_HIGHCPU_32`, `C4D_HIGHCPU_48`, `C4D_HIGHCPU_64`, `C4D_HIGHCPU_96`, `C4D_HIGHCPU_192`, `C4D_HIGHCPU_384`, `C4D_HIGHMEM_2`, `C4D_HIGHMEM_4`, `C4D_HIGHMEM_8`, `C4D_HIGHMEM_16`, `C4D_HIGHMEM_32`, `C4D_HIGHMEM_48`, `C4D_HIGHMEM_64`, `C4D_HIGHMEM_96`, `C4D_HIGHMEM_192`, `C4D_HIGHMEM_384`, `N4_STANDARD_2`, `N4_STANDARD_4`, `N4_STANDARD_8`, `N4_STANDARD_16`, `N4_STANDARD_32`, `N4_STANDARD_48`, `N4_STANDARD_64`, `N4_STANDARD_80`, `N4_HIGHCPU_2`, `N4_HIGHCPU_4`, `N4_HIGHCPU_8`, `N4_HIGHCPU_16`, `N4_HIGHCPU_32`, `N4_HIGHCPU_48`, `N4_HIGHCPU_64`, `N4_HIGHCPU_80`, `N4_HIGHMEM_2`, `N4_HIGHMEM_4`, `N4_HIGHMEM_8`, `N4_HIGHMEM_16`, `N4_HIGHMEM_32`, `N4_HIGHMEM_48`, `N4_HIGHMEM_64`, `N4_HIGHMEM_80`, `N4A_STANDARD_2`, `N4A_STANDARD_4`, `N4A_STANDARD_8`, `N4A_STANDARD_16`, `N4A_STANDARD_32`, `N4A_STANDARD_48`, `N4A_STANDARD_64`, `N4A_HIGHCPU_2`, `N4A_HIGHCPU_4`, `N4A_HIGHCPU_8`, `N4A_HIGHCPU_16`, `N4A_HIGHCPU_32`, `N4A_HIGHCPU_48`, `N4A_HIGHCPU_64`, `N4A_HIGHMEM_2`, `N4A_HIGHMEM_4`, `N4A_HIGHMEM_8`, `N4A_HIGHMEM_16`, `N4A_HIGHMEM_32`, `N4A_HIGHMEM_48`, `N4A_HIGHMEM_64`, `C3D_STANDARD_8`, `C3D_STANDARD_16`, `C3D_STANDARD_30`, `C3D_STANDARD_60`, `C3D_STANDARD_90`, `C3D_STANDARD_180`, `C3D_STANDARD_360`, `C3D_HIGHCPU_8`, `C3D_HIGHCPU_16`, `C3D_HIGHCPU_30`, `C3D_HIGHCPU_60`, `C3D_HIGHCPU_90`, `C3D_HIGHCPU_180`, `C3D_HIGHCPU_360`, `C3D_HIGHMEM_8`, `C3D_HIGHMEM_16`, `C3D_HIGHMEM_30`, `C3D_HIGHMEM_60`, `C3D_HIGHMEM_90`, `C3D_HIGHMEM_180`, `C3D_HIGHMEM_360`. |
| `memories` | number (double) | Required. VM memory in gb. |
| `ramType` | string enum | Required. Type of ram. Values: `UNKNOWN_RAM_TYPE`, `A2`, `A3`, `A4`, `A4X`, `C2`, `C2D`, `CUSTOM`, `E2`, `G2`, `G4`, `C4`, `C4A`, `C4D`, `N4`, `N4A`, `C3D`, `C3`, `M2`, `M1`, `N1`, `N2_CUSTOM`, `N2`, `N2D`. |
| `trackingLabels` | `map<string, string>` | Billing tracking labels. They do not contain any user data but only the labels set by Vertex Core Infra itself. Tracking labels' keys are defined with special format: goog-\[\p{Ll}\p{N}\]+ E.g. "key": "goog-k8s-cluster-name","value": "us-east1-b4rk" |

### `Sentence` fields

| Field | Type | Description |
|---|---|---|
| `sentiment` | Sentiment | For calls to AnalyzeSentiment or if AnnotateTextRequest.Features.extract_document_sentiment is set to true, this field will contain the sentiment for the sentence. |
| `text` | TextSpan | The sentence text. |

### `Sentiment` fields

| Field | Type | Description |
|---|---|---|
| `magnitude` | number (float) | A non-negative number in the \[0, +inf\] range, which represents the absolute magnitude of sentiment regardless of score (positive or negative). |
| `score` | number (float) | Sentiment score between -1.0 (negative sentiment) and 1.0 (positive sentiment). |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `TextSpan` fields

| Field | Type | Description |
|---|---|---|
| `beginOffset` | integer (int32) | The API calculates the beginning offset of the content in the original document according to the EncodingType specified in the API request. |
| `content` | string | The content of the text span, which is a substring of the document. |

### `Token` fields

| Field | Type | Description |
|---|---|---|
| `dependencyEdge` | DependencyEdge | Dependency tree parse for this token. |
| `lemma` | string | Lemma (https://en.wikipedia.org/wiki/Lemma\_%28morphology%29) of the token. |
| `partOfSpeech` | PartOfSpeech | Parts of speech tag for this token. |
| `text` | TextSpan | The token text. |

### `TpuMetric` fields

| Field | Type | Description |
|---|---|---|
| `tpuSec` | string (int64) | Required. Seconds of TPU usage, e.g. 3600. |
| `tpuType` | string enum | Required. Type of TPU, e.g. TPU_V2, TPU_V3_POD. Values: `UNKNOWN_TPU_TYPE`, `TPU_V2_POD`, `TPU_V2`, `TPU_V3_POD`, `TPU_V3`, `TPU_V5_LITEPOD`. |

### `XPSArrayStats` fields

| Field | Type | Description |
|---|---|---|
| `commonStats` | XPSCommonStats | — |
| `memberStats` | XPSDataStats | Stats of all the values of all arrays, as if they were a single long series of data. The type depends on the element type of the array. |

### `XPSBatchPredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `exampleSet` | XPSExampleSet | Examples for batch prediction result. Under full API implementation, results are stored in shared RecordIO of AnnotatedExample protobufs, the annotations field of which is populated by XPS backend. |

### `XPSBoundingBoxMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `confidenceMetricsEntries` | `array<XPSBoundingBoxMetricsEntryConfidenceMetricsEntry>` | Metrics for each label-match confidence_threshold from 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99. |
| `iouThreshold` | number (float) | The intersection-over-union threshold value used to compute this metrics entry. |
| `meanAveragePrecision` | number (float) | The mean average precision. |

### `XPSBoundingBoxMetricsEntryConfidenceMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | The confidence threshold value used to compute the metrics. |
| `f1Score` | number (float) | The harmonic mean of recall and precision. |
| `precision` | number (float) | Precision for the given confidence threshold. |
| `recall` | number (float) | Recall for the given confidence threshold. |

### `XPSCategoryStats` fields

| Field | Type | Description |
|---|---|---|
| `commonStats` | XPSCommonStats | — |
| `topCategoryStats` | `array<XPSCategoryStatsSingleCategoryStats>` | The statistics of the top 20 CATEGORY values, ordered by CategoryStats.SingleCategoryStats.count. |

### `XPSCategoryStatsSingleCategoryStats` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | The number of occurrences of this value in the series. |
| `value` | string | The CATEGORY value. |

### `XPSClassificationEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `auPrc` | number (float) | The Area under precision recall curve metric. |
| `auRoc` | number (float) | The Area Under Receiver Operating Characteristic curve metric. Micro-averaged for the overall evaluation. |
| `baseAuPrc` | number (float) | The Area under precision recall curve metric based on priors. |
| `confidenceMetricsEntries` | `array<XPSConfidenceMetricsEntry>` | Metrics that have confidence thresholds. Precision-recall curve can be derived from it. |
| `confusionMatrix` | XPSConfusionMatrix | Confusion matrix of the evaluation. Only set for MULTICLASS classification problems where number of annotation specs is no more than 10. Only set for model level evaluation, not for evaluation per label. |
| `evaluatedExamplesCount` | integer (int32) | The number of examples used for model evaluation. |
| `logLoss` | number (float) | The Log Loss metric. |

### `XPSColorMap` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecIdToken` | string | Should be used during training. |
| `color` | Color | This type is deprecated in favor of the IntColor below. This is because google.type.Color represent color has a float which semantically does not reflect discrete classes/categories concept. Moreover, to handle it well we need to have some tolerance when converting to a discretized color. As such, the recommendation is to have API surface still use google.type.Color while internally IntColor is used. |
| `displayName` | string | Should be used during preprocessing. |
| `intColor` | XPSColorMapIntColor | — |

### `XPSColorMapIntColor` fields

| Field | Type | Description |
|---|---|---|
| `blue` | integer (int32) | The value should be in range of \[0, 255\]. |
| `green` | integer (int32) | The value should be in range of \[0, 255\]. |
| `red` | integer (int32) | The value should be in range of \[0, 255\]. |

### `XPSColumnSpec` fields

| Field | Type | Description |
|---|---|---|
| `columnId` | integer (int32) | The unique id of the column. When Preprocess, the Tables BE will popuate the order id of the column, which reflects the order of the column inside the table, i.e. 0 means the first column in the table, N-1 means the last column. AutoML BE will persist this order id in Spanner and set the order id here when calling RefreshTablesStats and Train. Note: it's different than the column_spec_id that is generated in AutoML BE. |
| `dataStats` | XPSDataStats | The data stats of the column. It's outputed in RefreshTablesStats and a required input for Train. |
| `dataType` | XPSDataType | The data type of the column. It's outputed in Preprocess rpc and a required input for RefreshTablesStats and Train. |
| `displayName` | string | The display name of the column. It's outputed in Preprocess and a required input for RefreshTablesStats and Train. |
| `forecastingMetadata` | XPSColumnSpecForecastingMetadata | — |
| `topCorrelatedColumns` | `array<XPSColumnSpecCorrelatedColumn>` | It's outputed in RefreshTablesStats, and a required input in Train. |

### `XPSColumnSpecCorrelatedColumn` fields

| Field | Type | Description |
|---|---|---|
| `columnId` | integer (int32) | — |
| `correlationStats` | XPSCorrelationStats | — |

### `XPSColumnSpecForecastingMetadata` fields

| Field | Type | Description |
|---|---|---|
| `columnType` | string enum | The type of the column for FORECASTING model training purposes. Values: `COLUMN_TYPE_UNSPECIFIED`, `KEY`, `KEY_METADATA`, `TIME_SERIES_AVAILABLE_PAST_ONLY`, `TIME_SERIES_AVAILABLE_PAST_AND_FUTURE`. |

### `XPSCommonStats` fields

| Field | Type | Description |
|---|---|---|
| `distinctValueCount` | string (int64) | — |
| `nullValueCount` | string (int64) | — |
| `validValueCount` | string (int64) | — |

### `XPSConfidenceMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | Metrics are computed with an assumption that the model never return predictions with score lower than this value. |
| `f1Score` | number (float) | The harmonic mean of recall and precision. |
| `f1ScoreAt1` | number (float) | The harmonic mean of recall_at1 and precision_at1. |
| `falseNegativeCount` | string (int64) | The number of ground truth labels that are not matched by a model created label. |
| `falsePositiveCount` | string (int64) | The number of model created labels that do not match a ground truth label. |
| `falsePositiveRate` | number (float) | False Positive Rate for the given confidence threshold. |
| `falsePositiveRateAt1` | number (float) | The False Positive Rate when only considering the label that has the highest prediction score and not below the confidence threshold for each example. |
| `positionThreshold` | integer (int32) | Metrics are computed with an assumption that the model always returns at most this many predictions (ordered by their score, descendingly), but they all still need to meet the confidence_threshold. |
| `precision` | number (float) | Precision for the given confidence threshold. |
| `precisionAt1` | number (float) | The precision when only considering the label that has the highest prediction score and not below the confidence threshold for each example. |
| `recall` | number (float) | Recall (true positive rate) for the given confidence threshold. |
| `recallAt1` | number (float) | The recall (true positive rate) when only considering the label that has the highest prediction score and not below the confidence threshold for each example. |
| `trueNegativeCount` | string (int64) | The number of labels that were not created by the model, but if they would, they would not match a ground truth label. |
| `truePositiveCount` | string (int64) | The number of model created labels that match a ground truth label. |

### `XPSConfusionMatrix` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecIdToken` | `array<string>` | For the following three repeated fields, only one is intended to be set. annotation_spec_id_token is preferable to be set. ID tokens of the annotation specs used in the confusion matrix. |
| `category` | `array<integer (int32)>` | Category (mainly for segmentation). Set only for image segmentation models. Note: uCAIP Image Segmentation should use annotation_spec_id_token. |
| `row` | `array<XPSConfusionMatrixRow>` | Rows in the confusion matrix. The number of rows is equal to the size of `annotation_spec_id_token`. `row[i].value[j]` is the number of examples that have ground truth of the `annotation_spec_id_token[i]` and are predicted as `annotation_spec_id_token[j]` by the model being evaluated. |
| `sentimentLabel` | `array<integer (int32)>` | Sentiment labels used in the confusion matrix. Set only for text sentiment models. For AutoML Text Revamp, use `annotation_spec_id_token` instead and leave this field empty. |

### `XPSConfusionMatrixRow` fields

| Field | Type | Description |
|---|---|---|
| `count` | `array<string (int64)>` | Same as above except intended to represent other counts (for e.g. for segmentation this is pixel count). NOTE(params): Only example_count or count is set (oneoff does not support repeated fields unless they are embedded inside another message). |
| `exampleCount` | `array<integer (int32)>` | Value of the specific cell in the confusion matrix. The number of values each row has (i.e. the length of the row) is equal to the length of the annotation_spec_id_token field. |

### `XPSCorrelationStats` fields

| Field | Type | Description |
|---|---|---|
| `cramersV` | number (double) | The correlation value using the Cramer's V measure. |

### `XPSDataErrors` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | Number of records having errors associated with the enum. |
| `errorType` | string enum | Type of the error. Values: `ERROR_TYPE_UNSPECIFIED`, `UNSUPPORTED_AUDIO_FORMAT`, `FILE_EXTENSION_MISMATCH_WITH_AUDIO_FORMAT`, `FILE_TOO_LARGE`, `MISSING_TRANSCRIPTION`. |

### `XPSDataStats` fields

| Field | Type | Description |
|---|---|---|
| `arrayStats` | XPSArrayStats | The statistics for ARRAY DataType. |
| `categoryStats` | XPSCategoryStats | The statistics for CATEGORY DataType. |
| `distinctValueCount` | string (int64) | The number of distinct values. |
| `float64Stats` | XPSFloat64Stats | The statistics for FLOAT64 DataType. |
| `nullValueCount` | string (int64) | The number of values that are null. |
| `stringStats` | XPSStringStats | The statistics for STRING DataType. |
| `structStats` | XPSStructStats | The statistics for STRUCT DataType. |
| `timestampStats` | XPSTimestampStats | The statistics for TIMESTAMP DataType. |
| `validValueCount` | string (int64) | The number of values that are valid. |

### `XPSDataType` fields

| Field | Type | Description |
|---|---|---|
| `compatibleDataTypes` | `array<XPSDataType>` | The highly compatible data types to this data type. |
| `listElementType` | XPSDataType | If type_code == ARRAY, then `list_element_type` is the type of the elements. |
| `nullable` | boolean | If true, this DataType can also be `null`. |
| `structType` | XPSStructType | If type_code == STRUCT, then `struct_type` provides type information for the struct's fields. |
| `timeFormat` | string | If type_code == TIMESTAMP then `time_format` provides the format in which that time field is expressed. The time_format must be written in `strftime` syntax. If time_format is not set, then the default format as described on the field is used. |
| `typeCode` | string enum | Required. The TypeCode for this type. Values: `TYPE_CODE_UNSPECIFIED`, `FLOAT64`, `TIMESTAMP`, `STRING`, `ARRAY`, `STRUCT`, `CATEGORY`. |

### `XPSDockerFormat` fields

| Field | Type | Description |
|---|---|---|
| `cpuArchitecture` | string enum | Optional. Additional cpu information describing the requirements for the to be exported model files. Values: `CPU_ARCHITECTURE_UNSPECIFIED`, `CPU_ARCHITECTURE_X86_64`. |
| `gpuArchitecture` | string enum | Optional. Additional gpu information describing the requirements for the to be exported model files. Values: `GPU_ARCHITECTURE_UNSPECIFIED`, `GPU_ARCHITECTURE_NVIDIA`. |

### `XPSEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecIdToken` | string | The annotation_spec for which this evaluation metrics instance had been created. Empty iff this is an overall model evaluation (like Tables evaluation metrics), i.e. aggregated across all labels. The value comes from the input annotations in AnnotatedExample. For MVP product or for text sentiment models where annotation_spec_id_token is not available, set label instead. |
| `category` | integer (int32) | The integer category label for which this evaluation metric instance had been created. Valid categories are 0 or higher. Overall model evaluation should set this to negative values (rather than implicit zero). Only used for Image Segmentation (prefer to set annotation_spec_id_token instead). Note: uCAIP Image Segmentation should use annotation_spec_id_token. |
| `evaluatedExampleCount` | integer (int32) | The number of examples used to create this evaluation metrics instance. |
| `imageClassificationEvalMetrics` | XPSClassificationEvaluationMetrics | — |
| `imageObjectDetectionEvalMetrics` | XPSImageObjectDetectionEvaluationMetrics | — |
| `imageSegmentationEvalMetrics` | XPSImageSegmentationEvaluationMetrics | — |
| `label` | string | The label for which this evaluation metrics instance had been created. Empty iff this is an overall model evaluation (like Tables evaluation metrics), i.e. aggregated across all labels. The label maps to AnnotationSpec.display_name in Public API protos. Only used by MVP implementation and text sentiment FULL implementation. |
| `regressionEvalMetrics` | XPSRegressionEvaluationMetrics | — |
| `tablesClassificationEvalMetrics` | XPSClassificationEvaluationMetrics | — |
| `tablesEvalMetrics` | XPSTablesEvaluationMetrics | — |
| `textClassificationEvalMetrics` | XPSClassificationEvaluationMetrics | — |
| `textExtractionEvalMetrics` | XPSTextExtractionEvaluationMetrics | — |
| `textSentimentEvalMetrics` | XPSTextSentimentEvaluationMetrics | — |
| `translationEvalMetrics` | XPSTranslationEvaluationMetrics | — |
| `videoActionRecognitionEvalMetrics` | XPSVideoActionRecognitionEvaluationMetrics | — |
| `videoClassificationEvalMetrics` | XPSClassificationEvaluationMetrics | — |
| `videoObjectTrackingEvalMetrics` | XPSVideoObjectTrackingEvaluationMetrics | — |

### `XPSEvaluationMetricsSet` fields

| Field | Type | Description |
|---|---|---|
| `evaluationMetrics` | `array<XPSEvaluationMetrics>` | Inline EvaluationMetrics - should be relatively small. For passing large quantities of exhaustive metrics, use file_spec. |
| `fileSpec` | XPSFileSpec | File spec containing evaluation metrics of a model, must point to RecordIO file(s) of intelligence.cloud.automl.xps.EvaluationMetrics messages. |
| `numEvaluationMetrics` | string (int64) | Number of the evaluation metrics (usually one per label plus overall). |

### `XPSExampleSet` fields

| Field | Type | Description |
|---|---|---|
| `fileSpec` | XPSFileSpec | File spec of the examples or input sources. |
| `fingerprint` | string (int64) | Fingerprint of the example set. |
| `numExamples` | string (int64) | Number of examples. |
| `numInputSources` | string (int64) | Number of input sources. |

### `XPSExportModelOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `coreMlFormat` | XPSCoreMlFormat | — |
| `dockerFormat` | XPSDockerFormat | — |
| `edgeTpuTfLiteFormat` | XPSEdgeTpuTfLiteFormat | — |
| `exportFirebaseAuxiliaryInfo` | boolean | For any model and format: If true, will additionally export FirebaseExportedModelInfo in a firebase.txt file. |
| `outputGcrUri` | string | The Google Contained Registry path the exported files to be pushed to. This location is set if the exported format is DOCKDER. |
| `outputGcsUri` | string | The Google Cloud Storage directory where XPS will output the exported models and related files. Format: gs://bucket/directory |
| `tfJsFormat` | XPSTfJsFormat | — |
| `tfLiteFormat` | XPSTfLiteFormat | — |
| `tfSavedModelFormat` | XPSTfSavedModelFormat | — |

### `XPSFileSpec` fields

| Field | Type | Description |
|---|---|---|
| `directoryPath` | string | Deprecated. Use file_spec. REST JSON field name of the replacement (a separate field with its own type; see its row): `fileSpec` (`file_spec` in the description). |
| `fileFormat` | string enum | — Values: `FILE_FORMAT_UNKNOWN`, `FILE_FORMAT_SSTABLE` (deprecated, see Notes), `FILE_FORMAT_TRANSLATION_RKV`, `FILE_FORMAT_RECORDIO`, `FILE_FORMAT_RAW_CSV`, `FILE_FORMAT_RAW_CAPACITOR`. |
| `fileSpec` | string | Single file path, or file pattern of format "/path/to/file@shard_count". E.g. /cns/cell-d/somewhere/file@2 is expanded to two files: /cns/cell-d/somewhere/file-00000-of-00002 and /cns/cell-d/somewhere/file-00001-of-00002. |
| `singleFilePath` | string | Deprecated. Use file_spec. REST JSON field name of the replacement (a separate field with its own type; see its row): `fileSpec` (`file_spec` in the description). |

### `XPSFloat64Stats` fields

| Field | Type | Description |
|---|---|---|
| `commonStats` | XPSCommonStats | — |
| `histogramBuckets` | `array<XPSFloat64StatsHistogramBucket>` | Histogram buckets of the data series. Sorted by the min value of the bucket, ascendingly, and the number of the buckets is dynamically generated. The buckets are non-overlapping and completely cover whole FLOAT64 range with min of first bucket being `"-Infinity"`, and max of the last one being `"Infinity"`. |
| `mean` | number (double) | The mean of the series. |
| `quantiles` | `array<number (double)>` | Ordered from 0 to k k-quantile values of the data series of n values. The value at index i is, approximately, the i\*n/k-th smallest value in the series; for i = 0 and i = k these are, respectively, the min and max values. |
| `standardDeviation` | number (double) | The standard deviation of the series. |

### `XPSFloat64StatsHistogramBucket` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | The number of data values that are in the bucket, i.e. are between min and max values. |
| `max` | number (double) | The maximum value of the bucket, exclusive unless max = `"Infinity"`, in which case it's inclusive. |
| `min` | number (double) | The minimum value of the bucket, inclusive. |

### `XPSImageClassificationTrainResponse` fields

| Field | Type | Description |
|---|---|---|
| `classCount` | string (int64) | Total number of classes. |
| `exportModelSpec` | XPSImageExportModelSpec | Information of downloadable models that are pre-generated as part of training flow and will be persisted in AutoMl backend. Populated for AutoMl requests. |
| `modelArtifactSpec` | XPSImageModelArtifactSpec | \## The fields below are only populated under uCAIP request scope. |
| `modelServingSpec` | XPSImageModelServingSpec | — |
| `stopReason` | string enum | Stop reason for training job, e.g. 'TRAIN_BUDGET_REACHED', 'MODEL_CONVERGED', 'MODEL_EARLY_STOPPED'. Values: `TRAIN_STOP_REASON_UNSPECIFIED`, `TRAIN_STOP_REASON_BUDGET_REACHED`, `TRAIN_STOP_REASON_MODEL_CONVERGED`, `TRAIN_STOP_REASON_MODEL_EARLY_STOPPED`. |
| `trainCostInNodeTime` | string (google-duration) | The actual cost to create this model. - For edge type model, the cost is expressed in node hour. - For cloud type model,the cost is expressed in compute hour. - Populated for models created before GA. To be deprecated after GA. |
| `trainCostNodeSeconds` | string (int64) | The actual training cost, expressed in node seconds. Populated for models trained in node time. |

### `XPSImageExportModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `exportModelOutputConfig` | `array<XPSExportModelOutputConfig>` | Contains the model format and internal location of the model files to be exported/downloaded. Use the Google Cloud Storage bucket name which is provided via TrainRequest.gcs_bucket_name to store the model files. |

### `XPSImageModelArtifactSpec` fields

| Field | Type | Description |
|---|---|---|
| `checkpointArtifact` | XPSModelArtifactItem | The Tensorflow checkpoint files. e.g. Used for resumable training. |
| `exportArtifact` | `array<XPSModelArtifactItem>` | The model binary files in different formats for model export. |
| `labelGcsUri` | string | Google Cloud Storage URI of decoded labels file for model export 'dict.txt'. |
| `servingArtifact` | XPSModelArtifactItem | The default model binary file used for serving (e.g. online predict, batch predict) via public Cloud AI Platform API. |
| `tfJsBinaryGcsPrefix` | string | Google Cloud Storage URI prefix of Tensorflow JavaScript binary files 'groupX-shardXofX.bin'. Deprecated. |
| `tfLiteMetadataGcsUri` | string | Google Cloud Storage URI of Tensorflow Lite metadata 'tflite_metadata.json'. |

### `XPSImageModelServingSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelThroughputEstimation` | `array<XPSImageModelServingSpecModelThroughputEstimation>` | Populate under uCAIP request scope. |
| `nodeQps` | number (double) | An estimated value of how much traffic a node can serve. Populated for AutoMl request only. |
| `tfRuntimeVersion` | string | \## The fields below are only populated under uCAIP request scope. https://cloud.google.com/ml-engine/docs/runtime-version-list |

### `XPSImageModelServingSpecModelThroughputEstimation` fields

| Field | Type | Description |
|---|---|---|
| `computeEngineAcceleratorType` | string enum | — Values: `UNSPECIFIED`, `NVIDIA_TESLA_K80`, `NVIDIA_TESLA_P100`, `NVIDIA_TESLA_V100`, `NVIDIA_TESLA_P4`, `NVIDIA_TESLA_T4`, `NVIDIA_TESLA_A100`, `NVIDIA_A100_80GB`, `NVIDIA_L4`, `NVIDIA_H100_80GB`, `NVIDIA_H100_MEGA_80GB`, `NVIDIA_H200_141GB`, `NVIDIA_B200`, `NVIDIA_GB200`, `TPU_V2`, `TPU_V3`, `TPU_V4_POD`, `TPU_V5_LITEPOD`. |
| `latencyInMilliseconds` | number (double) | Estimated latency. |
| `nodeQps` | number (double) | The approximate qps a deployed node can serve. |
| `servomaticPartitionType` | string enum | — Values: `PARTITION_TYPE_UNSPECIFIED`, `PARTITION_ZERO`, `PARTITION_REDUCED_HOMING`, `PARTITION_JELLYFISH`, `PARTITION_CPU`, `PARTITION_CUSTOM_STORAGE_CPU`. |

### `XPSImageObjectDetectionEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `boundingBoxMeanAveragePrecision` | number (float) | The single metric for bounding boxes evaluation: the mean_average_precision averaged over all bounding_box_metrics_entries. |
| `boundingBoxMetricsEntries` | `array<XPSBoundingBoxMetricsEntry>` | The bounding boxes match metrics for each Intersection-over-union threshold 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99 and each label confidence threshold 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99 pair. |
| `evaluatedBoundingBoxCount` | integer (int32) | The total number of bounding boxes (i.e. summed over all images) the ground truth used to create this evaluation had. |

### `XPSImageObjectDetectionModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `classCount` | string (int64) | Total number of classes. |
| `exportModelSpec` | XPSImageExportModelSpec | — |
| `maxBoundingBoxCount` | string (int64) | Max number of bounding box. |
| `modelArtifactSpec` | XPSImageModelArtifactSpec | \## The fields below are only populated under uCAIP request scope. |
| `modelServingSpec` | XPSImageModelServingSpec | — |
| `stopReason` | string enum | Stop reason for training job, e.g. 'TRAIN_BUDGET_REACHED', 'MODEL_CONVERGED'. Values: `TRAIN_STOP_REASON_UNSPECIFIED`, `TRAIN_STOP_REASON_BUDGET_REACHED`, `TRAIN_STOP_REASON_MODEL_CONVERGED`, `TRAIN_STOP_REASON_MODEL_EARLY_STOPPED`. |
| `trainCostNodeSeconds` | string (int64) | The actual train cost of creating this model, expressed in node seconds, i.e. 3,600 value in this field means 1 node hour. |

### `XPSImageSegmentationEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceMetricsEntries` | `array<XPSImageSegmentationEvaluationMetricsConfidenceMetricsEntry>` | Metrics that have confidence thresholds. Precision-recall curve can be derived from it. |

### `XPSImageSegmentationEvaluationMetricsConfidenceMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | The confidence threshold value used to compute the metrics. |
| `confusionMatrix` | XPSConfusionMatrix | Confusion matrix of the per confidence_threshold evaluation. Pixel counts are set here. Only set for model level evaluation, not for evaluation per label. |
| `diceScoreCoefficient` | number (float) | DSC or the F1 score: The harmonic mean of recall and precision. |
| `iouScore` | number (float) | IOU score. |
| `precision` | number (float) | Precision for the given confidence threshold. |
| `recall` | number (float) | Recall for the given confidence threshold. |

### `XPSImageSegmentationTrainResponse` fields

| Field | Type | Description |
|---|---|---|
| `colorMaps` | `array<XPSColorMap>` | Color map of the model. |
| `exportModelSpec` | XPSImageExportModelSpec | NOTE: These fields are not used/needed in EAP but will be set later. |
| `modelArtifactSpec` | XPSImageModelArtifactSpec | \## The fields below are only populated under uCAIP request scope. Model artifact spec stores and model gcs pathes and related metadata |
| `modelServingSpec` | XPSImageModelServingSpec | — |
| `stopReason` | string enum | Stop reason for training job, e.g. 'TRAIN_BUDGET_REACHED', 'MODEL_CONVERGED'. Values: `TRAIN_STOP_REASON_UNSPECIFIED`, `TRAIN_STOP_REASON_BUDGET_REACHED`, `TRAIN_STOP_REASON_MODEL_CONVERGED`, `TRAIN_STOP_REASON_MODEL_EARLY_STOPPED`. |
| `trainCostNodeSeconds` | string (int64) | The actual train cost of creating this model, expressed in node seconds, i.e. 3,600 value in this field means 1 node hour. |

### `XPSIntegratedGradientsAttribution` fields

| Field | Type | Description |
|---|---|---|
| `stepCount` | integer (int32) | The number of steps for approximating the path integral. A good value to start is 50 and gradually increase until the sum to diff property is within the desired error range. Valid range of its value is \[1, 100\], inclusively. |

### `XPSMetricEntry` fields

| Field | Type | Description |
|---|---|---|
| `argentumMetricId` | string | For billing metrics that are using legacy sku's, set the legacy billing metric id here. This will be sent to Chemist as the "cloudbilling.googleapis.com/argentum_metric_id" label. Otherwise leave empty. |
| `doubleValue` | number (double) | A double value. |
| `int64Value` | string (int64) | A signed 64-bit integer value. |
| `metricName` | string | The metric name defined in the service configuration. |
| `systemLabels` | `array<XPSMetricEntryLabel>` | Billing system labels for this (metric, value) pair. |

### `XPSMetricEntryLabel` fields

| Field | Type | Description |
|---|---|---|
| `labelName` | string | The name of the label. |
| `labelValue` | string | The value of the label. |

### `XPSModelArtifactItem` fields

| Field | Type | Description |
|---|---|---|
| `artifactFormat` | string enum | The model artifact format. Values: `ARTIFACT_FORMAT_UNSPECIFIED`, `TF_CHECKPOINT`, `TF_SAVED_MODEL`, `TF_LITE`, `EDGE_TPU_TF_LITE`, `TF_JS`, `CORE_ML`. |
| `gcsUri` | string | The Google Cloud Storage URI that stores the model binary files. |

### `XPSPreprocessResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputExampleSet` | XPSExampleSet | Preprocessed examples, that are to be imported into AutoML storage. This should point to RecordIO file(s) of PreprocessedExample messages. The PreprocessedExample.mvp_training_data-s returned here are later verbatim passed to Train() call in TrainExample.mvp_training_data. |
| `speechPreprocessResp` | XPSSpeechPreprocessResponse | — |
| `tablesPreprocessResponse` | XPSTablesPreprocessResponse | — |
| `translationPreprocessResp` | XPSTranslationPreprocessResponse | — |

### `XPSRegressionEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `meanAbsoluteError` | number (float) | Mean Absolute Error (MAE). |
| `meanAbsolutePercentageError` | number (float) | Mean absolute percentage error. Only set if all ground truth values are positive. |
| `rSquared` | number (float) | R squared. |
| `regressionMetricsEntries` | `array<XPSRegressionMetricsEntry>` | A list of actual versus predicted points for the model being evaluated. |
| `rootMeanSquaredError` | number (float) | Root Mean Squared Error (RMSE). |
| `rootMeanSquaredLogError` | number (float) | Root mean squared log error. |

### `XPSRegressionMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `predictedValue` | number (float) | The observed value for a row in the dataset. |
| `trueValue` | number (float) | The actual target value for a row in the dataset. |

### `XPSReportingMetrics` fields

| Field | Type | Description |
|---|---|---|
| `effectiveTrainingDuration` | string (google-duration) | The effective time training used. If set, this is used for quota management and billing. Deprecated. AutoML BE doesn't use this. Don't set. |
| `metricEntries` | `array<XPSMetricEntry>` | One entry per metric name. The values must be aggregated per metric name. |

### `XPSResponseExplanationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `map<string, XPSResponseExplanationMetadataInputMetadata>` | Metadata of the input. |
| `outputs` | `map<string, XPSResponseExplanationMetadataOutputMetadata>` | Metadata of the output. |

### `XPSResponseExplanationMetadataInputMetadata` fields

| Field | Type | Description |
|---|---|---|
| `inputTensorName` | string | Name of the input tensor for this model. Only needed in train response. |
| `modality` | string enum | Modality of the feature. Valid values are: numeric, image. Defaults to numeric. Values: `MODALITY_UNSPECIFIED`, `NUMERIC`, `IMAGE`, `CATEGORICAL`. |
| `visualizationConfig` | XPSVisualization | Visualization configurations for image explanation. |

### `XPSResponseExplanationMetadataOutputMetadata` fields

| Field | Type | Description |
|---|---|---|
| `outputTensorName` | string | Name of the output tensor. Only needed in train response. |

### `XPSResponseExplanationParameters` fields

| Field | Type | Description |
|---|---|---|
| `integratedGradientsAttribution` | XPSIntegratedGradientsAttribution | An attribution method that computes Aumann-Shapley values taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1703.01365 |
| `xraiAttribution` | XPSXraiAttribution | An attribution method that redistributes Integrated Gradients attribution to segmented regions, taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1906.02825 XRAI currently performs better on natural images, like a picture of a house or an animal. If the images are taken in artificial environments, like a lab or manufacturing line, or from diagnostic equipment, like x-rays or quality-control cameras, use Integrated Gradients instead. |

### `XPSResponseExplanationSpec` fields

| Field | Type | Description |
|---|---|---|
| `explanationType` | string | Explanation type. For AutoML Image Classification models, possible values are: \* `image-integrated-gradients` \* `image-xrai` |
| `metadata` | XPSResponseExplanationMetadata | Metadata describing the Model's input and output for explanation. |
| `parameters` | XPSResponseExplanationParameters | Parameters that configure explaining of the Model's predictions. |

### `XPSRow` fields

| Field | Type | Description |
|---|---|---|
| `columnIds` | `array<integer (int32)>` | The ids of the columns. Note: The below `values` field must match order of this field, if this field is set. |
| `values` | `array<any>` | The values of the row cells, given in the same order as the column_ids. If column_ids is not set, then in the same order as the input_feature_column_ids in TablesModelMetadata. |

### `XPSSpeechEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `subModelEvaluationMetrics` | `array<XPSSpeechEvaluationMetricsSubModelEvaluationMetric>` | Evaluation metrics for all submodels contained in this model. |

### `XPSSpeechEvaluationMetricsSubModelEvaluationMetric` fields

| Field | Type | Description |
|---|---|---|
| `biasingModelType` | string enum | Type of the biasing model. Values: `BIASING_MODEL_TYPE_UNSPECIFIED`, `COMMAND_AND_SEARCH`, `PHONE_CALL`, `VIDEO`, `DEFAULT`. |
| `isEnhancedModel` | boolean | If true then it means we have an enhanced version of the biasing models. |
| `numDeletions` | integer (int32) | — |
| `numInsertions` | integer (int32) | — |
| `numSubstitutions` | integer (int32) | — |
| `numUtterances` | integer (int32) | Number of utterances used in the wer computation. |
| `numWords` | integer (int32) | Number of words over which the word error rate was computed. |
| `sentenceAccuracy` | number (double) | Below fields are used for debugging purposes |
| `wer` | number (double) | Word error rate (standard error metric used for speech recognition). |

### `XPSSpeechModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `datasetId` | string (int64) | Required for speech xps backend. Speech xps has to use dataset_id and model_id as the primary key in db so that speech API can query the db directly. |
| `language` | string | — |
| `subModelSpecs` | `array<XPSSpeechModelSpecSubModelSpec>` | Model specs for all submodels contained in this model. |

### `XPSSpeechModelSpecSubModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `biasingModelType` | string enum | Type of the biasing model. Values: `BIASING_MODEL_TYPE_UNSPECIFIED`, `COMMAND_AND_SEARCH`, `PHONE_CALL`, `VIDEO`, `DEFAULT`. |
| `clientId` | string | In S3, Recognition ClientContextId.client_id |
| `contextId` | string | In S3, Recognition ClientContextId.context_id |
| `isEnhancedModel` | boolean | If true then it means we have an enhanced version of the biasing models. |

### `XPSSpeechPreprocessResponse` fields

| Field | Type | Description |
|---|---|---|
| `cnsTestDataPath` | string | Location od shards of sstables (test data) of DataUtterance protos. |
| `cnsTrainDataPath` | string | Location of shards of sstables (training data) of DataUtterance protos. |
| `prebuiltModelEvaluationMetrics` | XPSSpeechEvaluationMetrics | The metrics for prebuilt speech models. They are included here because there is no prebuilt speech models stored in the AutoML. |
| `speechPreprocessStats` | XPSSpeechPreprocessStats | Stats associated with the data. |

### `XPSSpeechPreprocessStats` fields

| Field | Type | Description |
|---|---|---|
| `dataErrors` | `array<XPSDataErrors>` | Different types of data errors and the counts associated with them. |
| `numHumanLabeledExamples` | integer (int32) | The number of rows marked HUMAN_LABELLED |
| `numLogsExamples` | integer (int32) | The number of samples found in the previously recorded logs data. |
| `numMachineTranscribedExamples` | integer (int32) | The number of rows marked as MACHINE_TRANSCRIBED |
| `testExamplesCount` | integer (int32) | The number of examples labelled as TEST by Speech xps server. |
| `testSentencesCount` | integer (int32) | The number of sentences in the test data set. |
| `testWordsCount` | integer (int32) | The number of words in the test data set. |
| `trainExamplesCount` | integer (int32) | The number of examples labeled as TRAIN by Speech xps server. |
| `trainSentencesCount` | integer (int32) | The number of sentences in the training data set. |
| `trainWordsCount` | integer (int32) | The number of words in the training data set. |

### `XPSStringStats` fields

| Field | Type | Description |
|---|---|---|
| `commonStats` | XPSCommonStats | — |
| `topUnigramStats` | `array<XPSStringStatsUnigramStats>` | The statistics of the top 20 unigrams, ordered by StringStats.UnigramStats.count. |

### `XPSStringStatsUnigramStats` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | The number of occurrences of this unigram in the series. |
| `value` | string | The unigram. |

### `XPSStructStats` fields

| Field | Type | Description |
|---|---|---|
| `commonStats` | XPSCommonStats | — |
| `fieldStats` | `map<string, XPSDataStats>` | Map from a field name of the struct to data stats aggregated over series of all data in that field across all the structs. |

### `XPSStructType` fields

| Field | Type | Description |
|---|---|---|
| `fields` | `map<string, XPSDataType>` | Unordered map of struct field names to their data types. |

### `XPSTableSpec` fields

| Field | Type | Description |
|---|---|---|
| `columnSpecs` | `map<string, XPSColumnSpec>` | Mapping from column id to column spec. |
| `importedDataSizeInBytes` | string (int64) | The total size of imported data of the table. |
| `rowCount` | string (int64) | The number of rows in the table. |
| `timeColumnId` | integer (int32) | The id of the time column. |
| `validRowCount` | string (int64) | The number of valid rows. |

### `XPSTablesClassificationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `curveMetrics` | `array<XPSTablesClassificationMetricsCurveMetrics>` | Metrics building a curve. |

### `XPSTablesClassificationMetricsCurveMetrics` fields

| Field | Type | Description |
|---|---|---|
| `aucPr` | number (double) | The area under the precision-recall curve. |
| `aucRoc` | number (double) | The area under receiver operating characteristic curve. |
| `confidenceMetricsEntries` | `array<XPSTablesConfidenceMetricsEntry>` | Metrics that have confidence thresholds. Precision-recall curve and ROC curve can be derived from them. |
| `logLoss` | number (double) | The Log loss metric. |
| `positionThreshold` | integer (int32) | The position threshold value used to compute the metrics. |
| `value` | string | The CATEGORY row value (for ARRAY unnested) the curve metrics are for. |

### `XPSTablesConfidenceMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (double) | The confidence threshold value used to compute the metrics. |
| `f1Score` | number (double) | The harmonic mean of recall and precision. (2 \* precision \* recall) / (precision + recall) |
| `falseNegativeCount` | string (int64) | False negative count. |
| `falsePositiveCount` | string (int64) | False positive count. |
| `falsePositiveRate` | number (double) | FPR = #false positives / (#false positives + #true negatives) |
| `precision` | number (double) | Precision = #true positives / (#true positives + #false positives). |
| `recall` | number (double) | Recall = #true positives / (#true positives + #false negatives). |
| `trueNegativeCount` | string (int64) | True negative count. |
| `truePositiveCount` | string (int64) | True positive count. |
| `truePositiveRate` | number (double) | TPR = #true positives / (#true positives + #false negatvies) |

### `XPSTablesDatasetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `mlUseColumnId` | integer (int32) | Id the column to split the table. |
| `primaryTableSpec` | XPSTableSpec | Primary table. |
| `targetColumnCorrelations` | `map<string, XPSCorrelationStats>` | (the column id : its CorrelationStats with target column). |
| `targetColumnId` | integer (int32) | Id of the primary table column that should be used as the training label. |
| `weightColumnId` | integer (int32) | Id of the primary table column that should be used as the weight column. |

### `XPSTablesEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `classificationMetrics` | XPSTablesClassificationMetrics | Classification metrics. |
| `regressionMetrics` | XPSTablesRegressionMetrics | Regression metrics. |

### `XPSTablesModelColumnInfo` fields

| Field | Type | Description |
|---|---|---|
| `columnId` | integer (int32) | The ID of the column. |
| `featureImportance` | number (float) | When given as part of a Model: Measurement of how much model predictions correctness on the TEST data depend on values in this column. A value between 0 and 1, higher means higher influence. These values are normalized - for all input feature columns of a given model they add to 1. When given back by Predict or Batch Predict: Measurement of how impactful for the prediction returned for the given row the value in this column was. Specifically, the feature importance specifies the marginal contribution that the feature made to the prediction score compared to the baseline score. These values are computed using the Sampled Shapley method. |

### `XPSTablesModelStructure` fields

| Field | Type | Description |
|---|---|---|
| `modelParameters` | `array<XPSTablesModelStructureModelParameters>` | A list of models. |

### `XPSTablesModelStructureModelParameters` fields

| Field | Type | Description |
|---|---|---|
| `hyperparameters` | `array<XPSTablesModelStructureModelParametersParameter>` | — |

### `XPSTablesModelStructureModelParametersParameter` fields

| Field | Type | Description |
|---|---|---|
| `floatValue` | number (double) | Float type parameter value. |
| `intValue` | string (int64) | Integer type parameter value. |
| `name` | string | Parameter name. |
| `stringValue` | string | String type parameter value. |

### `XPSTablesPreprocessResponse` fields

| Field | Type | Description |
|---|---|---|
| `tablesDatasetMetadata` | XPSTablesDatasetMetadata | The table/column id, column_name and the DataTypes of the columns will be populated. |

### `XPSTablesRegressionMetrics` fields

| Field | Type | Description |
|---|---|---|
| `meanAbsoluteError` | number (double) | Mean absolute error. |
| `meanAbsolutePercentageError` | number (double) | Mean absolute percentage error, only set if all of the target column's values are positive. |
| `rSquared` | number (double) | R squared. |
| `regressionMetricsEntries` | `array<XPSRegressionMetricsEntry>` | A list of actual versus predicted points for the model being evaluated. |
| `rootMeanSquaredError` | number (double) | Root mean squared error. |
| `rootMeanSquaredLogError` | number (double) | Root mean squared log error. |

### `XPSTablesTrainResponse` fields

| Field | Type | Description |
|---|---|---|
| `modelStructure` | XPSTablesModelStructure | — |
| `predictionSampleRows` | `array<XPSRow>` | Sample rows from the dataset this model was trained. |
| `tablesModelColumnInfo` | `array<XPSTablesModelColumnInfo>` | Output only. Auxiliary information for each of the input_feature_column_specs, with respect to this particular model. |
| `trainCostMilliNodeHours` | string (int64) | The actual training cost of the model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed the train budget. |

### `XPSTablesTrainingOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createModelStage` | string enum | Current stage of creating model. Values: `CREATE_MODEL_STAGE_UNSPECIFIED`, `DATA_PREPROCESSING`, `TRAINING`, `EVALUATING`, `MODEL_POST_PROCESSING`. |
| `optimizationObjective` | string | The optimization objective for model. |
| `topTrials` | `array<XPSTuningTrial>` | This field is for training. When the operation is terminated successfully, AutoML Backend post this field to operation metadata in spanner. If the metadata has no trials returned, the training operation is supposed to be a failure. |
| `trainBudgetMilliNodeHours` | string (int64) | Creating model budget. |
| `trainingObjectivePoints` | `array<XPSTrainingObjectivePoint>` | This field records the training objective value with respect to time, giving insight into how the model architecture search is performing as training time elapses. |
| `trainingStartTime` | string (google-datetime) | Timestamp when training process starts. |

### `XPSTextComponentModel` fields

| Field | Type | Description |
|---|---|---|
| `batchPredictionModelGcsUri` | string | The Cloud Storage resource path to hold batch prediction model. |
| `onlinePredictionModelGcsUri` | string | The Cloud Storage resource path to hold online prediction model. |
| `partition` | string enum | The partition where the model is deployed. Populated by uCAIP BE as part of online PredictRequest. Values: `PARTITION_TYPE_UNSPECIFIED`, `PARTITION_ZERO`, `PARTITION_REDUCED_HOMING`, `PARTITION_JELLYFISH`, `PARTITION_CPU`, `PARTITION_CUSTOM_STORAGE_CPU`. |
| `servingArtifact` | XPSModelArtifactItem | The default model binary file used for serving (e.g. online predict, batch predict) via public Cloud Ai Platform API. |
| `servoModelName` | string | The name of servo model. Populated by uCAIP BE as part of online PredictRequest. |
| `submodelName` | string | The name of the trained NL submodel. |
| `submodelType` | string enum | The type of trained NL submodel Values: `TEXT_MODEL_TYPE_UNSPECIFIED`, `TEXT_MODEL_TYPE_DEFAULT`, `TEXT_MODEL_TYPE_META_ARCHITECT`, `TEXT_MODEL_TYPE_ATC`, `TEXT_MODEL_TYPE_CLARA2`, `TEXT_MODEL_TYPE_CHATBASE`, `TEXT_MODEL_TYPE_SAFT_SPAN_LABELING`, `TEXT_MODEL_TYPE_TEXT_EXTRACTION`, `TEXT_MODEL_TYPE_RELATIONSHIP_EXTRACTION`, `TEXT_MODEL_TYPE_COMPOSITE`, `TEXT_MODEL_TYPE_ALL_MODELS`, `TEXT_MODEL_TYPE_BERT`, `TEXT_MODEL_TYPE_ENC_PALM`. |
| `tfRuntimeVersion` | string | \## The fields below are only populated under uCAIP request scope. https://cloud.google.com/ml-engine/docs/runtime-version-list |
| `versionNumber` | string (int64) | The servomatic model version number. Populated by uCAIP BE as part of online PredictRequest. |

### `XPSTextExtractionEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `bestF1ConfidenceMetrics` | XPSConfidenceMetricsEntry | Values are at the highest F1 score on the precision-recall curve. Only confidence_threshold, recall, precision, and f1_score will be set. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `confidenceMetricsEntries` | `array<XPSConfidenceMetricsEntry>` | If the enclosing EvaluationMetrics.label is empty, confidence_metrics_entries is an evaluation of the entire model across all labels. If the enclosing EvaluationMetrics.label is set, confidence_metrics_entries applies to that label. |
| `confusionMatrix` | XPSConfusionMatrix | Confusion matrix of the model, at the default confidence threshold (0.0). Only set for whole-model evaluation, not for evaluation per label. |
| `perLabelConfidenceMetrics` | `map<string, XPSConfidenceMetricsEntry>` | Only recall, precision, and f1_score will be set. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `XPSTextSentimentEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confusionMatrix` | XPSConfusionMatrix | Output only. Confusion matrix of the evaluation. Only set for the overall model evaluation, not for evaluation of a single annotation spec. |
| `f1Score` | number (float) | Output only. The harmonic mean of recall and precision. |
| `linearKappa` | number (float) | Output only. Linear weighted kappa. Only set for the overall model evaluation, not for evaluation of a single annotation spec. |
| `meanAbsoluteError` | number (float) | Output only. Mean absolute error. Only set for the overall model evaluation, not for evaluation of a single annotation spec. |
| `meanSquaredError` | number (float) | Output only. Mean squared error. Only set for the overall model evaluation, not for evaluation of a single annotation spec. |
| `precision` | number (float) | Output only. Precision. |
| `quadraticKappa` | number (float) | Output only. Quadratic weighted kappa. Only set for the overall model evaluation, not for evaluation of a single annotation spec. |
| `recall` | number (float) | Output only. Recall. |

### `XPSTextTrainResponse` fields

| Field | Type | Description |
|---|---|---|
| `componentModel` | `array<XPSTextComponentModel>` | Component submodels. |

### `XPSTimestampStats` fields

| Field | Type | Description |
|---|---|---|
| `commonStats` | XPSCommonStats | — |
| `granularStats` | `map<string, XPSTimestampStatsGranularStats>` | The string key is the pre-defined granularity. Currently supported: hour_of_day, day_of_week, month_of_year. Granularities finer that the granularity of timestamp data are not populated (e.g. if timestamps are at day granularity, then hour_of_day is not populated). |
| `medianTimestampNanos` | string (int64) | — |

### `XPSTimestampStatsGranularStats` fields

| Field | Type | Description |
|---|---|---|
| `buckets` | `map<string, string (int64)>` | A map from granularity key to example count for that key. E.g. for hour_of_day `13` means 1pm, or for month_of_year `5` means May). |

### `XPSTrackMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `confidenceMetricsEntries` | `array<XPSTrackMetricsEntryConfidenceMetricsEntry>` | Output only. Metrics for each label-match confidence_threshold from 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99. Precision-recall curve is derived from them. |
| `iouThreshold` | number (float) | Output only. The intersection-over-union threshold value between bounding boxes across frames used to compute this metric entry. |
| `meanBoundingBoxIou` | number (float) | Output only. The mean bounding box iou over all confidence thresholds. |
| `meanMismatchRate` | number (float) | Output only. The mean mismatch rate over all confidence thresholds. |
| `meanTrackingAveragePrecision` | number (float) | Output only. The mean average precision over all confidence thresholds. |

### `XPSTrackMetricsEntryConfidenceMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `boundingBoxIou` | number (float) | Output only. Bounding box intersection-over-union precision. Measures how well the bounding boxes overlap between each other (e.g. complete overlap or just barely above iou_threshold). |
| `confidenceThreshold` | number (float) | Output only. The confidence threshold value used to compute the metrics. |
| `mismatchRate` | number (float) | Output only. Mismatch rate, which measures the tracking consistency, i.e. correctness of instance ID continuity. |
| `trackingPrecision` | number (float) | Output only. Tracking precision. |
| `trackingRecall` | number (float) | Output only. Tracking recall. |

### `XPSTrainResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelSizeBytes` | string (int64) | Estimated model size in bytes once deployed. |
| `errorAnalysisConfigs` | `array<XPSVisionErrorAnalysisConfig>` | Optional vision model error analysis configuration. The field is set when model error analysis is enabled in the training request. The results of error analysis will be binded together with evaluation results (in the format of AnnotatedExample). |
| `evaluatedExampleSet` | XPSExampleSet | Examples used to evaluate the model (usually the test set), with the predicted annotations. The file_spec should point to recordio file(s) of AnnotatedExample. For each returned example, the example_id_token and annotations predicted by the model must be set. The example payload can and is recommended to be omitted. |
| `evaluationMetricsSet` | XPSEvaluationMetricsSet | The trained model evaluation metrics. This can be optionally returned. |
| `explanationConfigs` | `array<XPSResponseExplanationSpec>` | VisionExplanationConfig for XAI on test set. Optional for when XAI is enable in training request. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `imageClassificationTrainResp` | XPSImageClassificationTrainResponse | — |
| `imageObjectDetectionTrainResp` | XPSImageObjectDetectionModelSpec | — |
| `imageSegmentationTrainResp` | XPSImageSegmentationTrainResponse | — |
| `modelToken` | string (byte) | Token that represents the trained model. This is considered immutable and is persisted in AutoML. xPS can put their own proto in the byte string, to e.g. point to the model checkpoints. The token is passed to other xPS APIs to refer to the model. |
| `speechTrainResp` | XPSSpeechModelSpec | — |
| `tablesTrainResp` | XPSTablesTrainResponse | — |
| `textToSpeechTrainResp` | XPSTextToSpeechTrainResponse | — |
| `textTrainResp` | XPSTextTrainResponse | Will only be needed for uCAIP from Beta. |
| `translationTrainResp` | XPSTranslationTrainResponse | — |
| `videoActionRecognitionTrainResp` | XPSVideoActionRecognitionTrainResponse | — |
| `videoClassificationTrainResp` | XPSVideoClassificationTrainResponse | — |
| `videoObjectTrackingTrainResp` | XPSVideoObjectTrackingTrainResponse | — |

### `XPSTrainingObjectivePoint` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time at which this point was recorded. |
| `value` | number (float) | The objective value when this point was recorded. |

### `XPSTranslationEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `baseBleuScore` | number (double) | BLEU score for base model. |
| `bleuScore` | number (double) | BLEU score. |

### `XPSTranslationPreprocessResponse` fields

| Field | Type | Description |
|---|---|---|
| `parsedExampleCount` | string (int64) | Total example count parsed. |
| `validExampleCount` | string (int64) | Total valid example count. |

### `XPSTranslationTrainResponse` fields

| Field | Type | Description |
|---|---|---|
| `modelType` | string enum | Type of the model. Values: `MODEL_TYPE_UNSPECIFIED`, `LEGACY`, `CURRENT`. |

### `XPSTuningTrial` fields

| Field | Type | Description |
|---|---|---|
| `modelStructure` | XPSTablesModelStructure | Model parameters for the trial. |
| `trainingObjectivePoint` | XPSTrainingObjectivePoint | The optimization objective evaluation of the eval split data. |

### `XPSVideoActionMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `confidenceMetricsEntries` | `array<XPSVideoActionMetricsEntryConfidenceMetricsEntry>` | Metrics for each label-match confidence_threshold from 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99. |
| `meanAveragePrecision` | number (float) | The mean average precision. |
| `precisionWindowLength` | string (google-duration) | This VideoActionMetricsEntry is calculated based on this prediction window length. If the predicted action's timestamp is inside the time window whose center is the ground truth action's timestamp with this specific length, the prediction result is treated as a true positive. |

## Notes

- Generated from the Discovery document(s) v2, v1, v1beta2 of `language` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/language.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20260628) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/language.v2.json, v1 (revision 20260628) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/language.v1.json, v1beta2 (revision 20260628) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/language.v1beta2.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `XPSColorMap.color` (v2, v1, v1beta2) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "This type is deprecated in favor of the IntColor below." "As such, the recommendation is to have API surface still use google.type.Color while internally IntColor is used."
- Deprecated: `XPSFileSpec.directoryPath` (v2, v1, v1beta2) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use file_spec." REST JSON field name of the replacement (a separate field with its own type; see its row): `fileSpec` (`file_spec` in the description).
- Deprecated: `XPSFileSpec.singleFilePath` (v2, v1, v1beta2) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use file_spec." REST JSON field name of the replacement (a separate field with its own type; see its row): `fileSpec` (`file_spec` in the description).
- Deprecated: `XPSReportingMetrics.effectiveTrainingDuration` (v2, v1, v1beta2) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "AutoML BE doesn't use this."
- Deprecated: `XPSTextExtractionEvaluationMetrics.bestF1ConfidenceMetrics` (v2, v1, v1beta2) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `XPSTextExtractionEvaluationMetrics.perLabelConfidenceMetrics` (v2, v1, v1beta2) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `XPSTrainResponse.explanationConfigs` (v2, v1, v1beta2) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://language.googleapis.com/$discovery/rest?version=v2, https://language.googleapis.com/$discovery/rest?version=v1, https://language.googleapis.com/$discovery/rest?version=v1beta2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

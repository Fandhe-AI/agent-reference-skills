---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 23/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1beta1SavedQuery`

- A SavedQuery is a view of the dataset. It references a subset of annotations by problem type and filters.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Scalar`

- One point viewable on a scalar metric plot.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Schedule`

- An instance of a Schedule periodically schedules runs to make API calls based on user specified time specification and API request type.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ScheduleConfig`

- Schedule configuration for the FeatureMonitor.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ScheduleRunResponse`

- Status of a scheduled run.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Scheduling`

- All parameters related to queuing and scheduling of custom jobs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Schema`

- Defines the schema of input and output data. This is a subset of the OpenAPI 3.0 Schema Object (https://spec.openapis.org/oas/v3.0.3#schema-object).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaAnnotationSpecColor`

- An entry of mapping between color and AnnotationSpec. The mapping is used in segmentation mask.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaImageBoundingBoxAnnotation`

- Annotation details specific to image object detection.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaImageClassificationAnnotation`

- Annotation details specific to image classification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaImageDataItem`

- Payload of Image DataItem.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaImageDatasetMetadata`

- The metadata of Datasets that contain Image DataItems.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaImageSegmentationAnnotation`

- Annotation details specific to image segmentation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaImageSegmentationAnnotationMaskAnnotation`

- The mask based segmentation annotation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaImageSegmentationAnnotationPolygonAnnotation`

- Represents a polygon in image.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaImageSegmentationAnnotationPolylineAnnotation`

- Represents a polyline in image.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsBoundingBoxMetrics`

- Bounding box matching model metrics for a single intersection-over-union threshold and multiple label match confidence thresholds.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsBoundingBoxMetricsConfidenceMetrics`

- Metrics for a single confidence threshold.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsClassificationEvaluationMetrics`

- Metrics for classification evaluation results.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsClassificationEvaluationMetricsConfidenceMetrics`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsConfusionMatrix`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsConfusionMatrixAnnotationSpecRef`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsForecastingEvaluationMetrics`

- Metrics for forecasting evaluation results.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsForecastingEvaluationMetricsQuantileMetricsEntry`

- Entry for the Quantiles loss type optimization objective.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsGeneralTextGenerationEvaluationMetrics`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsImageObjectDetectionEvaluationMetrics`

- Metrics for image object detection evaluation results.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsImageSegmentationEvaluationMetrics`

- Metrics for image segmentation evaluation results.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsImageSegmentationEvaluationMetricsConfidenceMetricsEntry`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsPairwiseTextGenerationEvaluationMetrics`

- Metrics for general pairwise text generation evaluation results.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsQuestionAnsweringEvaluationMetrics`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsRegressionEvaluationMetrics`

- Metrics for regression evaluation results.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsSummarizationEvaluationMetrics`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTextExtractionEvaluationMetrics`

- Metrics for text extraction evaluation results.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTextExtractionEvaluationMetricsConfidenceMetrics`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTextSentimentEvaluationMetrics`

- Model evaluation metrics for text sentiment problems.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTrackMetrics`

- UNIMPLEMENTED. Track matching model metrics for a single track match threshold and multiple label match confidence thresholds.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTrackMetricsConfidenceMetrics`

- Metrics for a single confidence threshold.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsVideoActionMetrics`

- The Evaluation metrics given a specific precision_window_length.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsVideoActionMetricsConfidenceMetrics`

- Metrics for a single confidence threshold.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsVideoActionRecognitionMetrics`

- Model evaluation metrics for video action recognition.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsVideoObjectTrackingMetrics`

- Model evaluation metrics for video object tracking problems. Evaluates prediction quality of both labeled bounding boxes and labeled tracks (i.e. series of bounding boxes sharing same label and instance ID).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaMultimodalDatasetMetadata`

- The metadata of Multimodal Datasets.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaMultimodalDatasetMetadataBigQuerySource`

- Specifies the BigQuery source.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaMultimodalDatasetMetadataMultimodalDatasetInputConfig`

- Specifies the input source and configuration.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceImageClassificationPredictionInstance`

- Prediction input format for Image Classification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceImageObjectDetectionPredictionInstance`

- Prediction input format for Image Object Detection.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceImageSegmentationPredictionInstance`

- Prediction input format for Image Segmentation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceTextClassificationPredictionInstance`

- Prediction input format for Text Classification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceTextExtractionPredictionInstance`

- Prediction input format for Text Extraction.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceTextSentimentPredictionInstance`

- Prediction input format for Text Sentiment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceVideoActionRecognitionPredictionInstance`

- Prediction input format for Video Action Recognition.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceVideoClassificationPredictionInstance`

- Prediction input format for Video Classification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceVideoObjectTrackingPredictionInstance`

- Prediction input format for Video Object Tracking.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsGroundingConfig`

- The configuration for grounding checking.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsGroundingConfigSourceEntry`

- Single source entry for the grounding checking.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsImageClassificationPredictionParams`

- Prediction model parameters for Image Classification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsImageObjectDetectionPredictionParams`

- Prediction model parameters for Image Object Detection.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsImageSegmentationPredictionParams`

- Prediction model parameters for Image Segmentation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsVideoActionRecognitionPredictionParams`

- Prediction model parameters for Video Action Recognition.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsVideoClassificationPredictionParams`

- Prediction model parameters for Video Classification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsVideoObjectTrackingPredictionParams`

- Prediction model parameters for Video Object Tracking.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionClassificationPredictionResult`

- Prediction output format for Image and Text Classification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionImageObjectDetectionPredictionResult`

- Prediction output format for Image Object Detection.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionImageSegmentationPredictionResult`

- Prediction output format for Image Segmentation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTabularClassificationPredictionResult`

- Prediction output format for Tabular Classification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTabularRegressionPredictionResult`

- Prediction output format for Tabular Regression.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTextExtractionPredictionResult`

- Prediction output format for Text Extraction.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTextSentimentPredictionResult`

- Prediction output format for Text Sentiment
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTftFeatureImportance`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTimeSeriesForecastingPredictionResult`

- Prediction output format for Time Series Forecasting.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionVideoActionRecognitionPredictionResult`

- Prediction output format for Video Action Recognition.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionVideoClassificationPredictionResult`

- Prediction output format for Video Classification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionVideoObjectTrackingPredictionResult`

- Prediction output format for Video Object Tracking.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionVideoObjectTrackingPredictionResultFrame`

- The fields `xMin`, `xMax`, `yMin`, and `yMax` refer to a bounding box, i.e. the rectangle over the video frame pinpointing the found AnnotationSpec. The coordinates are relative to the frame size, and the point 0,0 is in the top left of the frame.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictionResult`

- Represents a line of JSONL in the batch prediction output file.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPredictionResultError`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptApiSchema`

- The A2 schema of a prompt.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptInstancePromptExecution`

- A prompt instance's parameters set that contains a set of variable values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptInstanceVariableValue`

- The value of a variable in prompt.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecAppBuilderData`

- Defines data for an application builder.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecAppBuilderDataLinkedResource`

- A linked resource attached to the application by the user.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecContentMetadata`

- Metadata the model returned alongside the content it generated.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecInteractionData`

- Defines data for an interaction prompt.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecMultimodalPrompt`

- Prompt variation that embeds preambles to prompt string.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecPartList`

- A list of elements and information that make up a portion of prompt.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecPromptMessage`

- The prompt message that aligns with the prompt message in google.cloud.aiplatform.master.GenerateContentRequest.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecPromptMessageOutputConfig`

- Configuration for persisting output assets to external storage.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecReferenceSentencePair`

- A pair of sentences used as reference in source and target languages.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecReferenceSentencePairList`

- A list of reference sentence pairs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecStructuredPrompt`

- Prompt variation that stores preambles in separate fields.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationExample`

- The translation example that contains reference sentences from various sources.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationFileInputSource`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationGcsInputSource`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationOption`

- Optional settings for translation prompt.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationPrompt`

- Prompt variation for Translation use case.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationSentenceFileInput`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTablesDatasetMetadata`

- The metadata of Datasets that contain tables data.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTablesDatasetMetadataBigQuerySource`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTablesDatasetMetadataGcsSource`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTablesDatasetMetadataInputConfig`

- The tables Dataset's data source. The Dataset doesn't store the data directly, but only pointer(s) to its data.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTextClassificationAnnotation`

- Annotation details specific to text classification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTextDataItem`

- Payload of Text DataItem.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTextDatasetMetadata`

- The metadata of Datasets that contain Text DataItems.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTextExtractionAnnotation`

- Annotation details specific to text extraction.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTextPromptDatasetMetadata`

- The metadata of Datasets that contain Text Prompt data.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTextSegment`

- The text segment inside of DataItem.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTextSentimentAnnotation`

- Annotation details specific to text sentiment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTextSentimentSavedQueryMetadata`

- The metadata of SavedQuery contains TextSentiment Annotations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTimeSegment`

- A time period inside of a DataItem that has a time dimension (e.g. video).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTimeSeriesDatasetMetadata`

- The metadata of Datasets that contain time series data.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTimeSeriesDatasetMetadataBigQuerySource`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTimeSeriesDatasetMetadataGcsSource`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTimeSeriesDatasetMetadataInputConfig`

- The time series Dataset's data source. The Dataset doesn't store the data directly, but only pointer(s) to its data.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecasting`

- A TrainingJob that trains and uploads an AutoML Forecasting Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsGranularity`

- A duration of time expressed in time granularity units.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformation`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationAutoTransformation`

- Training pipeline will infer the proper transformation based on the statistic of dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationCategoricalTransformation`

- Training pipeline will perform following transformation functions. \* The categorical string as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index. \* Categories that appear less than 5 times in the training dataset are treated as the "unknown" category. The "unknown" category gets its own special lookup index and resulting embedding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationNumericTransformation`

- Training pipeline will perform following transformation functions. \* The value converted to float32. \* The z_score of the value. \* log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* z_score of log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* A boolean value that indicates whether the value is valid.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationTextTransformation`

- Training pipeline will perform following transformation functions. \* The text as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationTimestampTransformation`

- Training pipeline will perform following transformation functions. \* Apply the transformation functions for Numerical columns. \* Determine the year, month, day,and weekday. Treat each value from the timestamp as a Categorical column. \* Invalid numerical values (for example, values that fall outside of a typical timestamp range, or are extreme values) receive no special treatment and are not removed.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingMetadata`

- Model metadata specific to AutoML Forecasting.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassification`

- A TrainingJob that trains and uploads an AutoML Image Classification Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationMetadata`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetection`

- A TrainingJob that trains and uploads an AutoML Image Object Detection Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionMetadata`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentation`

- A TrainingJob that trains and uploads an AutoML Image Segmentation Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationMetadata`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTables`

- A TrainingJob that trains and uploads an AutoML Tables Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformation`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationAutoTransformation`

- Training pipeline will infer the proper transformation based on the statistic of dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalArrayTransformation`

- Treats the column as categorical array and performs following transformation functions. \* For each element in the array, convert the category name to a dictionary lookup index and generate an embedding for each index. Combine the embedding of all elements into a single embedding using the mean. \* Empty arrays treated as an embedding of zeroes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalTransformation`

- Training pipeline will perform following transformation functions. \* The categorical string as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index. \* Categories that appear less than 5 times in the training dataset are treated as the "unknown" category. The "unknown" category gets its own special lookup index and resulting embedding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericArrayTransformation`

- Treats the column as numerical array and performs following transformation functions. \* All transformations for Numerical types applied to the average of the all elements. \* The average of empty arrays is treated as zero.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericTransformation`

- Training pipeline will perform following transformation functions. \* The value converted to float32. \* The z_score of the value. \* log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* z_score of log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* A boolean value that indicates whether the value is valid.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextArrayTransformation`

- Treats the column as text array and performs following transformation functions. \* Concatenate all text values in the array into a single text value using a space (" ") as a delimiter, and then treat the result as a single text value. Apply the transformations for Text columns. \* Empty arrays treated as an empty text.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextTransformation`

- Training pipeline will perform following transformation functions. \* The text as is--no change to case, punctuation, spelling, tense, and so on. \* Tokenize text to words. Convert each words to a dictionary lookup index and generate an embedding for each index. Combine the embedding of all elements into a single embedding using the mean. \* Tokenization is based on unicode script boundaries. \* Missing values get their own lookup index and resulting embedding. \* Stop-words receive no special treatment and are not removed.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTimestampTransformation`

- Training pipeline will perform following transformation functions. \* Apply the transformation functions for Numerical columns. \* Determine the year, month, day,and weekday. Treat each value from the \* timestamp as a Categorical column. \* Invalid numerical values (for example, values that fall outside of a typical timestamp range, or are extreme values) receive no special treatment and are not removed.
- Version: v1beta1

### Shape of `GoogleCloudAiplatformV1beta1SavedQuery`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "annotationFilter": "string",
  "annotationSpecCount": "integer (int32)",
  "createTime": "string (google-datetime)",
  "displayName": "string",
  "etag": "string",
  "metadata": "any",
  "name": "string",
  "problemType": "string",
  "supportAutomlTraining": "boolean",
  "updateTime": "string (google-datetime)"
}
```

### Example `GoogleCloudAiplatformV1beta1SavedQuery` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects, and for an enum its first value other than `*_UNSPECIFIED`. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "annotationFilter": "",
  "annotationSpecCount": 0,
  "createTime": "2026-01-01T00:00:00Z",
  "displayName": "",
  "etag": "",
  "metadata": null,
  "name": "",
  "problemType": "",
  "supportAutomlTraining": false,
  "updateTime": "2026-01-01T00:00:00Z"
}
```

## Options / Props

### `GoogleCloudAiplatformV1beta1SavedQuery` fields

| Field | Type | Description |
|---|---|---|
| `annotationFilter` | string | Output only. Filters on the Annotations in the dataset. |
| `annotationSpecCount` | integer (int32) | Output only. Number of AnnotationSpecs in the context of the SavedQuery. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this SavedQuery was created. |
| `displayName` | string | Required. The user-defined name of the SavedQuery. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `etag` | string | Used to perform a consistent read-modify-write update. If not set, a blind "overwrite" update happens. |
| `metadata` | any | Some additional information about the SavedQuery. |
| `name` | string | Output only. Resource name of the SavedQuery. |
| `problemType` | string | Required. Problem type of the SavedQuery. Allowed values: \* IMAGE_CLASSIFICATION_SINGLE_LABEL \* IMAGE_CLASSIFICATION_MULTI_LABEL \* IMAGE_BOUNDING_POLY \* IMAGE_BOUNDING_BOX \* TEXT_CLASSIFICATION_SINGLE_LABEL \* TEXT_CLASSIFICATION_MULTI_LABEL \* TEXT_EXTRACTION \* TEXT_SENTIMENT \* VIDEO_CLASSIFICATION \* VIDEO_OBJECT_TRACKING |
| `supportAutomlTraining` | boolean | Output only. If the Annotations belonging to the SavedQuery can be used for AutoML training. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when SavedQuery was last updated. |

### `GoogleCloudAiplatformV1beta1Scalar` fields

| Field | Type | Description |
|---|---|---|
| `value` | number (double) | Value of the point at this step / timestamp. |

### `GoogleCloudAiplatformV1beta1Schedule` fields

| Field | Type | Description |
|---|---|---|
| `allowQueueing` | boolean | Optional. Whether new scheduled runs can be queued when max_concurrent_runs limit is reached. If set to true, new runs will be queued instead of skipped. Default to false. |
| `catchUp` | boolean | Output only. Whether to backfill missed runs when the schedule is resumed from PAUSED state. If set to true, all missed runs will be scheduled. New runs will be scheduled after the backfill is complete. Default to false. |
| `createModelMonitoringJobRequest` | GoogleCloudAiplatformV1beta1CreateModelMonitoringJobRequest | Request for ModelMonitoringService.CreateModelMonitoringJob. |
| `createNotebookExecutionJobRequest` | GoogleCloudAiplatformV1beta1CreateNotebookExecutionJobRequest | Request for NotebookService.CreateNotebookExecutionJob. |
| `createPipelineJobRequest` | GoogleCloudAiplatformV1beta1CreatePipelineJobRequest | Request for PipelineService.CreatePipelineJob. CreatePipelineJobRequest.parent field is required (format: projects/{project}/locations/{location}). |
| `createTime` | string (google-datetime) | Output only. Timestamp when this Schedule was created. |
| `cron` | string | Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs. To explicitly set a timezone to the cron tab, apply a prefix in the cron tab: "CRON_TZ=${IANA_TIME_ZONE}" or "TZ=${IANA_TIME_ZONE}". The ${IANA_TIME_ZONE} may only be a valid string from IANA time zone database. For example, "CRON_TZ=America/New_York 1 \* \* \* \*", or "TZ=America/New_York 1 \* \* \* \*". |
| `displayName` | string | Required. User provided name of the Schedule. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `endTime` | string (google-datetime) | Optional. Timestamp after which no new runs can be scheduled. If specified, The schedule will be completed when either end_time is reached or when scheduled_run_count >= max_run_count. If not specified, new runs will keep getting scheduled until this Schedule is paused or deleted. Already scheduled runs will be allowed to complete. Unset if not specified. |
| `lastPauseTime` | string (google-datetime) | Output only. Timestamp when this Schedule was last paused. Unset if never paused. |
| `lastResumeTime` | string (google-datetime) | Output only. Timestamp when this Schedule was last resumed. Unset if never resumed from pause. |
| `lastScheduledRunResponse` | GoogleCloudAiplatformV1beta1ScheduleRunResponse | Output only. Response of the last scheduled run. This is the response for starting the scheduled requests and not the execution of the operations/jobs created by the requests (if applicable). Unset if no run has been scheduled yet. |
| `maxConcurrentActiveRunCount` | string (int64) | Optional. Specifies the maximum number of active runs that can be executed concurrently for this Schedule. This limits the number of runs that can be in a non-terminal state at the same time. Currently, this field is only supported for requests of type CreatePipelineJobRequest. |
| `maxConcurrentRunCount` | string (int64) | Required. Maximum number of runs that can be started concurrently for this Schedule. This is the limit for starting the scheduled requests and not the execution of the operations/jobs created by the requests (if applicable). |
| `maxRunCount` | string (int64) | Optional. Maximum run count of the schedule. If specified, The schedule will be completed when either started_run_count >= max_run_count or when end_time is reached. If not specified, new runs will keep getting scheduled until this Schedule is paused or deleted. Already scheduled runs will be allowed to complete. Unset if not specified. |
| `name` | string | Immutable. The resource name of the Schedule. |
| `nextRunTime` | string (google-datetime) | Output only. Timestamp when this Schedule should schedule the next run. Having a next_run_time in the past means the runs are being started behind schedule. |
| `startTime` | string (google-datetime) | Optional. Timestamp after which the first run can be scheduled. Default to Schedule create time if not specified. |
| `startedRunCount` | string (int64) | Output only. The number of runs started by this schedule. |
| `state` | string enum | Output only. The state of this Schedule. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `PAUSED`, `COMPLETED`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Schedule was updated. |

### `GoogleCloudAiplatformV1beta1ScheduleConfig` fields

| Field | Type | Description |
|---|---|---|
| `cron` | string | Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs. To explicitly set a timezone to the cron tab, apply a prefix in the cron tab: "CRON_TZ=${IANA_TIME_ZONE}" or "TZ=${IANA_TIME_ZONE}". The ${IANA_TIME_ZONE} may only be a valid string from IANA time zone database. For example, "CRON_TZ=America/New_York 1 \* \* \* \*", or "TZ=America/New_York 1 \* \* \* \*". |

### `GoogleCloudAiplatformV1beta1ScheduleRunResponse` fields

| Field | Type | Description |
|---|---|---|
| `runResponse` | string | The response of the scheduled run. |
| `scheduledRunTime` | string (google-datetime) | The scheduled run time based on the user-specified schedule. |

### `GoogleCloudAiplatformV1beta1Scheduling` fields

| Field | Type | Description |
|---|---|---|
| `disableRetries` | boolean | Optional. Indicates if the job should retry for internal errors after the job starts running. If true, overrides `Scheduling.restart_job_on_worker_restart` to false. |
| `maxWaitDuration` | string (google-duration) | Optional. This is the maximum duration that a job will wait for the requested resources to be provisioned if the scheduling strategy is set to \[Strategy.DWS_FLEX_START\]. If set to 0, the job will wait indefinitely. The default is 24 hours. |
| `restartJobOnWorkerRestart` | boolean | Optional. Restarts the entire CustomJob if a worker gets restarted. This feature can be used by distributed training jobs that are not resilient to workers leaving and joining a job. |
| `strategy` | string enum | Optional. This determines which type of scheduling strategy to use. Values: `STRATEGY_UNSPECIFIED`, `ON_DEMAND`, `LOW_COST`, `STANDARD`, `SPOT`, `FLEX_START`. |
| `timeout` | string (google-duration) | Optional. The maximum job running time. The default is 7 days. |

### `GoogleCloudAiplatformV1beta1Schema` fields

| Field | Type | Description |
|---|---|---|
| `additionalProperties` | any | Optional. If `type` is `OBJECT`, specifies how to handle properties not defined in `properties`. If it is a boolean `false`, no additional properties are allowed. If it is a schema, additional properties are allowed if they conform to the schema. |
| `anyOf` | `array<GoogleCloudAiplatformV1beta1Schema>` | Optional. The instance must be valid against any (one or more) of the subschemas listed in `any_of`. |
| `default` | any | Optional. Default value to use if the field is not specified. |
| `defs` | `map<string, GoogleCloudAiplatformV1beta1Schema>` | Optional. `defs` provides a map of schema definitions that can be reused by `ref` elsewhere in the schema. Only allowed at root level of the schema. |
| `description` | string | Optional. Describes the data. The model uses this field to understand the purpose of the schema and how to use it. It is a best practice to provide a clear and descriptive explanation for the schema and its properties here, rather than in the prompt. |
| `enum` | `array<string>` | Optional. Possible values of the field. This field can be used to restrict a value to a fixed set of values. To mark a field as an enum, set `format` to `enum` and provide the list of possible values in `enum`. For example: 1. To define directions: `{type:STRING, format:enum, enum:["EAST", "NORTH", "SOUTH", "WEST"]}` 2. To define apartment numbers: `{type:INTEGER, format:enum, enum:["101", "201", "301"]}` |
| `example` | any | Optional. Example of an instance of this schema. |
| `format` | string | Optional. The format of the data. For `NUMBER` type, format can be `float` or `double`. For `INTEGER` type, format can be `int32` or `int64`. For `STRING` type, format can be `email`, `byte`, `date`, `date-time`, `password`, and other formats to further refine the data type. |
| `items` | GoogleCloudAiplatformV1beta1Schema | Optional. If type is `ARRAY`, `items` specifies the schema of elements in the array. |
| `maxItems` | string (int64) | Optional. If type is `ARRAY`, `max_items` specifies the maximum number of items in an array. |
| `maxLength` | string (int64) | Optional. If type is `STRING`, `max_length` specifies the maximum length of the string. |
| `maxProperties` | string (int64) | Optional. If type is `OBJECT`, `max_properties` specifies the maximum number of properties that can be provided. |
| `maximum` | number (double) | Optional. If type is `INTEGER` or `NUMBER`, `maximum` specifies the maximum allowed value. |
| `minItems` | string (int64) | Optional. If type is `ARRAY`, `min_items` specifies the minimum number of items in an array. |
| `minLength` | string (int64) | Optional. If type is `STRING`, `min_length` specifies the minimum length of the string. |
| `minProperties` | string (int64) | Optional. If type is `OBJECT`, `min_properties` specifies the minimum number of properties that can be provided. |
| `minimum` | number (double) | Optional. If type is `INTEGER` or `NUMBER`, `minimum` specifies the minimum allowed value. |
| `nullable` | boolean | Optional. Indicates if the value of this field can be null. |
| `pattern` | string | Optional. If type is `STRING`, `pattern` specifies a regular expression that the string must match. |
| `properties` | `map<string, GoogleCloudAiplatformV1beta1Schema>` | Optional. If type is `OBJECT`, `properties` is a map of property names to schema definitions for each property of the object. |
| `propertyOrdering` | `array<string>` | Optional. Order of properties displayed or used where order matters. This is not a standard field in OpenAPI specification, but can be used to control the order of properties. |
| `ref` | string | Optional. Allows referencing another schema definition to use in place of this schema. The value must be a valid reference to a schema in `defs`. For example, the following schema defines a reference to a schema node named "Pet": type: object properties: pet: ref: #/defs/Pet defs: Pet: type: object properties: name: type: string The value of the "pet" property is a reference to the schema node named "Pet". See details in https://json-schema.org/understanding-json-schema/structuring |
| `required` | `array<string>` | Optional. If type is `OBJECT`, `required` lists the names of properties that must be present. |
| `title` | string | Optional. Title for the schema. |
| `type` | string enum | Optional. Data type of the schema field. Values: `TYPE_UNSPECIFIED`, `STRING`, `NUMBER`, `INTEGER`, `BOOLEAN`, `ARRAY`, `OBJECT`, `NULL`. |

### `GoogleCloudAiplatformV1beta1SchemaAnnotationSpecColor` fields

| Field | Type | Description |
|---|---|---|
| `color` | GoogleTypeColor | The color of the AnnotationSpec in a segmentation mask. |
| `displayName` | string | The display name of the AnnotationSpec represented by the color in the segmentation mask. |
| `id` | string | The ID of the AnnotationSpec represented by the color in the segmentation mask. |

### `GoogleCloudAiplatformV1beta1SchemaImageBoundingBoxAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |
| `xMax` | number (double) | The rightmost coordinate of the bounding box. |
| `xMin` | number (double) | The leftmost coordinate of the bounding box. |
| `yMax` | number (double) | The bottommost coordinate of the bounding box. |
| `yMin` | number (double) | The topmost coordinate of the bounding box. |

### `GoogleCloudAiplatformV1beta1SchemaImageClassificationAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |

### `GoogleCloudAiplatformV1beta1SchemaImageDataItem` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | Required. Google Cloud Storage URI points to the original image in user's bucket. The image is up to 30MB in size. |
| `mimeType` | string | Output only. The mime type of the content of the image. Only the images in below listed mime types are supported. - image/jpeg - image/gif - image/png - image/webp - image/bmp - image/tiff - image/vnd.microsoft.icon |

### `GoogleCloudAiplatformV1beta1SchemaImageDatasetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dataItemSchemaUri` | string | Points to a YAML file stored on Google Cloud Storage describing payload of the Image DataItems that belong to this Dataset. |
| `gcsBucket` | string | Google Cloud Storage Bucket name that contains the blob data of this Dataset. |

### `GoogleCloudAiplatformV1beta1SchemaImageSegmentationAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `maskAnnotation` | GoogleCloudAiplatformV1beta1SchemaImageSegmentationAnnotationMaskAnnotation | Mask based segmentation annotation. Only one mask annotation can exist for one image. |
| `polygonAnnotation` | GoogleCloudAiplatformV1beta1SchemaImageSegmentationAnnotationPolygonAnnotation | Polygon annotation. |
| `polylineAnnotation` | GoogleCloudAiplatformV1beta1SchemaImageSegmentationAnnotationPolylineAnnotation | Polyline annotation. |

### `GoogleCloudAiplatformV1beta1SchemaImageSegmentationAnnotationMaskAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecColors` | `array<GoogleCloudAiplatformV1beta1SchemaAnnotationSpecColor>` | The mapping between color and AnnotationSpec for this Annotation. |
| `maskGcsUri` | string | Google Cloud Storage URI that points to the mask image. The image must be in PNG format. It must have the same size as the DataItem's image. Each pixel in the image mask represents the AnnotationSpec which the pixel in the image DataItem belong to. Each color is mapped to one AnnotationSpec based on annotation_spec_colors. |

### `GoogleCloudAiplatformV1beta1SchemaImageSegmentationAnnotationPolygonAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |
| `vertexes` | `array<GoogleCloudAiplatformV1beta1SchemaVertex>` | The vertexes are connected one by one and the last vertex is connected to the first one to represent a polygon. |

### `GoogleCloudAiplatformV1beta1SchemaImageSegmentationAnnotationPolylineAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |
| `vertexes` | `array<GoogleCloudAiplatformV1beta1SchemaVertex>` | The vertexes are connected one by one and the last vertex in not connected to the first one. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsBoundingBoxMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceMetrics` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsBoundingBoxMetricsConfidenceMetrics>` | Metrics for each label-match confidence_threshold from 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99. Precision-recall curve is derived from them. |
| `iouThreshold` | number (float) | The intersection-over-union threshold value used to compute this metrics entry. |
| `meanAveragePrecision` | number (float) | The mean average precision, most often close to `auPrc`. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsBoundingBoxMetricsConfidenceMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | The confidence threshold value used to compute the metrics. |
| `f1Score` | number (float) | The harmonic mean of recall and precision. |
| `precision` | number (float) | Precision under the given confidence threshold. |
| `recall` | number (float) | Recall under the given confidence threshold. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsClassificationEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `auPrc` | number (float) | The Area Under Precision-Recall Curve metric. Micro-averaged for the overall evaluation. |
| `auRoc` | number (float) | The Area Under Receiver Operating Characteristic curve metric. Micro-averaged for the overall evaluation. |
| `confidenceMetrics` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsClassificationEvaluationMetricsConfidenceMetrics>` | Metrics for each `confidenceThreshold` in 0.00,0.05,0.10,...,0.95,0.96,0.97,0.98,0.99 and `positionThreshold` = INT32_MAX_VALUE. ROC and precision-recall curves, and other aggregated metrics are derived from them. The confidence metrics entries may also be supplied for additional values of `positionThreshold`, but from these no aggregated metrics are computed. |
| `confusionMatrix` | GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsConfusionMatrix | Confusion matrix of the evaluation. |
| `logLoss` | number (float) | The Log Loss metric. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsClassificationEvaluationMetricsConfidenceMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | Metrics are computed with an assumption that the Model never returns predictions with score lower than this value. |
| `confusionMatrix` | GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsConfusionMatrix | Confusion matrix of the evaluation for this confidence_threshold. |
| `f1Score` | number (float) | The harmonic mean of recall and precision. For summary metrics, it computes the micro-averaged F1 score. |
| `f1ScoreAt1` | number (float) | The harmonic mean of recallAt1 and precisionAt1. |
| `f1ScoreMacro` | number (float) | Macro-averaged F1 Score. |
| `f1ScoreMicro` | number (float) | Micro-averaged F1 Score. |
| `falseNegativeCount` | string (int64) | The number of ground truth labels that are not matched by a Model created label. |
| `falsePositiveCount` | string (int64) | The number of Model created labels that do not match a ground truth label. |
| `falsePositiveRate` | number (float) | False Positive Rate for the given confidence threshold. |
| `falsePositiveRateAt1` | number (float) | The False Positive Rate when only considering the label that has the highest prediction score and not below the confidence threshold for each DataItem. |
| `maxPredictions` | integer (int32) | Metrics are computed with an assumption that the Model always returns at most this many predictions (ordered by their score, descendingly), but they all still need to meet the `confidenceThreshold`. |
| `precision` | number (float) | Precision for the given confidence threshold. |
| `precisionAt1` | number (float) | The precision when only considering the label that has the highest prediction score and not below the confidence threshold for each DataItem. |
| `recall` | number (float) | Recall (True Positive Rate) for the given confidence threshold. |
| `recallAt1` | number (float) | The Recall (True Positive Rate) when only considering the label that has the highest prediction score and not below the confidence threshold for each DataItem. |
| `trueNegativeCount` | string (int64) | The number of labels that were not created by the Model, but if they would, they would not match a ground truth label. |
| `truePositiveCount` | string (int64) | The number of Model created labels that match a ground truth label. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsConfusionMatrix` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecs` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsConfusionMatrixAnnotationSpecRef>` | AnnotationSpecs used in the confusion matrix. For AutoML Text Extraction, a special negative AnnotationSpec with empty `id` and `displayName` of "NULL" will be added as the last element. |
| `rows` | `array<array<any>>` | Rows in the confusion matrix. The number of rows is equal to the size of `annotationSpecs`. `rowsi` is the number of DataItems that have ground truth of the `annotationSpecs[i]` and are predicted as `annotationSpecs[j]` by the Model being evaluated. For Text Extraction, when `annotationSpecs[i]` is the last element in `annotationSpecs`, i.e. the special negative AnnotationSpec, `rowsi` is the number of predicted entities of `annoatationSpec[j]` that are not labeled as any of the ground truth AnnotationSpec. When annotationSpecs\[j\] is the special negative AnnotationSpec, `rowsi` is the number of entities have ground truth of `annotationSpec[i]` that are not predicted as an entity by the Model. The value of the last cell, i.e. `rowi` where i == j and `annotationSpec[i]` is the special negative AnnotationSpec, is always 0. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsConfusionMatrixAnnotationSpecRef` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Display name of the AnnotationSpec. |
| `id` | string | ID of the AnnotationSpec. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsForecastingEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `meanAbsoluteError` | number (float) | Mean Absolute Error (MAE). |
| `meanAbsolutePercentageError` | number (float) | Mean absolute percentage error. Infinity when there are zeros in the ground truth. |
| `quantileMetrics` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsForecastingEvaluationMetricsQuantileMetricsEntry>` | The quantile metrics entries for each quantile. |
| `rSquared` | number (float) | Coefficient of determination as Pearson correlation coefficient. Undefined when ground truth or predictions are constant or near constant. |
| `rootMeanSquaredError` | number (float) | Root Mean Squared Error (RMSE). |
| `rootMeanSquaredLogError` | number (float) | Root mean squared log error. Undefined when there are negative ground truth values or predictions. |
| `rootMeanSquaredPercentageError` | number (float) | Root Mean Square Percentage Error. Square root of MSPE. Undefined/imaginary when MSPE is negative. |
| `weightedAbsolutePercentageError` | number (float) | Weighted Absolute Percentage Error. Does not use weights, this is just what the metric is called. Undefined if actual values sum to zero. Will be very large if actual values sum to a very small number. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsForecastingEvaluationMetricsQuantileMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `observedQuantile` | number (double) | This is a custom metric that calculates the percentage of true values that were less than the predicted value for that quantile. Only populated when optimization_objective is minimize-quantile-loss and each entry corresponds to an entry in quantiles The percent value can be used to compare with the quantile value, which is the target value. |
| `quantile` | number (double) | The quantile for this entry. |
| `scaledPinballLoss` | number (float) | The scaled pinball loss of this quantile. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsGeneralTextGenerationEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `bleu` | number (float) | BLEU (bilingual evaluation understudy) scores based on sacrebleu implementation. |
| `rougeLSum` | number (float) | ROUGE-L (Longest Common Subsequence) scoring at summary level. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsImageObjectDetectionEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `boundingBoxMeanAveragePrecision` | number (float) | The single metric for bounding boxes evaluation: the `meanAveragePrecision` averaged over all `boundingBoxMetricsEntries`. |
| `boundingBoxMetrics` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsBoundingBoxMetrics>` | The bounding boxes match metrics for each intersection-over-union threshold 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99 and each label confidence threshold 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99 pair. |
| `evaluatedBoundingBoxCount` | integer (int32) | The total number of bounding boxes (i.e. summed over all images) the ground truth used to create this evaluation had. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsImageSegmentationEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceMetricsEntries` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsImageSegmentationEvaluationMetricsConfidenceMetricsEntry>` | Metrics for each confidenceThreshold in 0.00,0.05,0.10,...,0.95,0.96,0.97,0.98,0.99 Precision-recall curve can be derived from it. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsImageSegmentationEvaluationMetricsConfidenceMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | Metrics are computed with an assumption that the model never returns predictions with score lower than this value. |
| `confusionMatrix` | GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsConfusionMatrix | Confusion matrix for the given confidence threshold. |
| `diceScoreCoefficient` | number (float) | DSC or the F1 score, The harmonic mean of recall and precision. |
| `iouScore` | number (float) | The intersection-over-union score. The measure of overlap of the annotation's category mask with ground truth category mask on the DataItem. |
| `precision` | number (float) | Precision for the given confidence threshold. |
| `recall` | number (float) | Recall (True Positive Rate) for the given confidence threshold. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsPairwiseTextGenerationEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `accuracy` | number (float) | Fraction of cases where the autorater agreed with the human raters. |
| `baselineModelWinRate` | number (float) | Percentage of time the autorater decided the baseline model had the better response. |
| `cohensKappa` | number (float) | A measurement of agreement between the autorater and human raters that takes the likelihood of random agreement into account. |
| `f1Score` | number (float) | Harmonic mean of precision and recall. |
| `falseNegativeCount` | string (int64) | Number of examples where the autorater chose the baseline model, but humans preferred the model. |
| `falsePositiveCount` | string (int64) | Number of examples where the autorater chose the model, but humans preferred the baseline model. |
| `humanPreferenceBaselineModelWinRate` | number (float) | Percentage of time humans decided the baseline model had the better response. |
| `humanPreferenceModelWinRate` | number (float) | Percentage of time humans decided the model had the better response. |
| `modelWinRate` | number (float) | Percentage of time the autorater decided the model had the better response. |
| `precision` | number (float) | Fraction of cases where the autorater and humans thought the model had a better response out of all cases where the autorater thought the model had a better response. True positive divided by all positive. |
| `recall` | number (float) | Fraction of cases where the autorater and humans thought the model had a better response out of all cases where the humans thought the model had a better response. |
| `trueNegativeCount` | string (int64) | Number of examples where both the autorater and humans decided that the model had the worse response. |
| `truePositiveCount` | string (int64) | Number of examples where both the autorater and humans decided that the model had the better response. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsQuestionAnsweringEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `exactMatch` | number (float) | The rate at which the input predicted strings exactly match their references. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsRegressionEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `meanAbsoluteError` | number (float) | Mean Absolute Error (MAE). |
| `meanAbsolutePercentageError` | number (float) | Mean absolute percentage error. Infinity when there are zeros in the ground truth. |
| `rSquared` | number (float) | Coefficient of determination as Pearson correlation coefficient. Undefined when ground truth or predictions are constant or near constant. |
| `rootMeanSquaredError` | number (float) | Root Mean Squared Error (RMSE). |
| `rootMeanSquaredLogError` | number (float) | Root mean squared log error. Undefined when there are negative ground truth values or predictions. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsSummarizationEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `rougeLSum` | number (float) | ROUGE-L (Longest Common Subsequence) scoring at summary level. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTextExtractionEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceMetrics` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTextExtractionEvaluationMetricsConfidenceMetrics>` | Metrics that have confidence thresholds. Precision-recall curve can be derived from them. |
| `confusionMatrix` | GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsConfusionMatrix | Confusion matrix of the evaluation. Only set for Models where number of AnnotationSpecs is no more than 10. Only set for ModelEvaluations, not for ModelEvaluationSlices. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTextExtractionEvaluationMetricsConfidenceMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | Metrics are computed with an assumption that the Model never returns predictions with score lower than this value. |
| `f1Score` | number (float) | The harmonic mean of recall and precision. |
| `precision` | number (float) | Precision for the given confidence threshold. |
| `recall` | number (float) | Recall (True Positive Rate) for the given confidence threshold. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTextSentimentEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confusionMatrix` | GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsConfusionMatrix | Confusion matrix of the evaluation. Only set for ModelEvaluations, not for ModelEvaluationSlices. |
| `f1Score` | number (float) | The harmonic mean of recall and precision. |
| `linearKappa` | number (float) | Linear weighted kappa. Only set for ModelEvaluations, not for ModelEvaluationSlices. |
| `meanAbsoluteError` | number (float) | Mean absolute error. Only set for ModelEvaluations, not for ModelEvaluationSlices. |
| `meanSquaredError` | number (float) | Mean squared error. Only set for ModelEvaluations, not for ModelEvaluationSlices. |
| `precision` | number (float) | Precision. |
| `quadraticKappa` | number (float) | Quadratic weighted kappa. Only set for ModelEvaluations, not for ModelEvaluationSlices. |
| `recall` | number (float) | Recall. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTrackMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceMetrics` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTrackMetricsConfidenceMetrics>` | Metrics for each label-match `confidenceThreshold` from 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99. Precision-recall curve is derived from them. |
| `iouThreshold` | number (float) | The intersection-over-union threshold value between bounding boxes across frames used to compute this metric entry. |
| `meanBoundingBoxIou` | number (float) | The mean bounding box iou over all confidence thresholds. |
| `meanMismatchRate` | number (float) | The mean mismatch rate over all confidence thresholds. |
| `meanTrackingAveragePrecision` | number (float) | The mean average precision over all confidence thresholds. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTrackMetricsConfidenceMetrics` fields

| Field | Type | Description |
|---|---|---|
| `boundingBoxIou` | number (float) | Bounding box intersection-over-union precision. Measures how well the bounding boxes overlap between each other (e.g. complete overlap or just barely above iou_threshold). |
| `confidenceThreshold` | number (float) | The confidence threshold value used to compute the metrics. |
| `mismatchRate` | number (float) | Mismatch rate, which measures the tracking consistency, i.e. correctness of instance ID continuity. |
| `trackingPrecision` | number (float) | Tracking precision. |
| `trackingRecall` | number (float) | Tracking recall. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsVideoActionMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceMetrics` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsVideoActionMetricsConfidenceMetrics>` | Metrics for each label-match confidence_threshold from 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99. |
| `meanAveragePrecision` | number (float) | The mean average precision. |
| `precisionWindowLength` | string (google-duration) | This VideoActionMetrics is calculated based on this prediction window length. If the predicted action's timestamp is inside the time window whose center is the ground truth action's timestamp with this specific length, the prediction result is treated as a true positive. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsVideoActionMetricsConfidenceMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | Output only. The confidence threshold value used to compute the metrics. |
| `f1Score` | number (float) | Output only. The harmonic mean of recall and precision. |
| `precision` | number (float) | Output only. Precision for the given confidence threshold. |
| `recall` | number (float) | Output only. Recall for the given confidence threshold. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsVideoActionRecognitionMetrics` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedActionCount` | integer (int32) | The number of ground truth actions used to create this evaluation. |
| `videoActionMetrics` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsVideoActionMetrics>` | The metric entries for precision window lengths: 1s,2s,3s. |

### `GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsVideoObjectTrackingMetrics` fields

| Field | Type | Description |
|---|---|---|
| `boundingBoxMeanAveragePrecision` | number (float) | The single metric for bounding boxes evaluation: the `meanAveragePrecision` averaged over all `boundingBoxMetrics`. |
| `boundingBoxMetrics` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsBoundingBoxMetrics>` | The bounding boxes match metrics for each intersection-over-union threshold 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99 and each label confidence threshold 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99 pair. |
| `evaluatedBoundingBoxCount` | integer (int32) | UNIMPLEMENTED. The total number of bounding boxes (i.e. summed over all frames) the ground truth used to create this evaluation had. |
| `evaluatedFrameCount` | integer (int32) | UNIMPLEMENTED. The number of video frames used to create this evaluation. |
| `evaluatedTrackCount` | integer (int32) | UNIMPLEMENTED. The total number of tracks (i.e. as seen across all frames) the ground truth used to create this evaluation had. |
| `trackMeanAveragePrecision` | number (float) | UNIMPLEMENTED. The single metric for tracks accuracy evaluation: the `meanAveragePrecision` averaged over all `trackMetrics`. |
| `trackMeanBoundingBoxIou` | number (float) | UNIMPLEMENTED. The single metric for tracks bounding box iou evaluation: the `meanBoundingBoxIou` averaged over all `trackMetrics`. |
| `trackMeanMismatchRate` | number (float) | UNIMPLEMENTED. The single metric for tracking consistency evaluation: the `meanMismatchRate` averaged over all `trackMetrics`. |
| `trackMetrics` | `array<GoogleCloudAiplatformV1beta1SchemaModelevaluationMetricsTrackMetrics>` | UNIMPLEMENTED. The tracks match metrics for each intersection-over-union threshold 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99 and each label confidence threshold 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99 pair. |

### `GoogleCloudAiplatformV1beta1SchemaMultimodalDatasetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `geminiRequestReadConfig` | GoogleCloudAiplatformV1beta1GeminiRequestReadConfig | The configuration for how to read Gemini requests from the dataset. |
| `inputConfig` | GoogleCloudAiplatformV1beta1SchemaMultimodalDatasetMetadataMultimodalDatasetInputConfig | Specifies the input source and configuration. |
| `keyColumnName` | string | The name of the column in the BigQuery table that contains the keys of the rows. |

### `GoogleCloudAiplatformV1beta1SchemaMultimodalDatasetMetadataBigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | The URI of a BigQuery table. e.g. bq://project.bqDataset.bqTable |

### `GoogleCloudAiplatformV1beta1SchemaMultimodalDatasetMetadataMultimodalDatasetInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudAiplatformV1beta1SchemaMultimodalDatasetMetadataBigQuerySource | BigQuery source table. |

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceImageClassificationPredictionInstance` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The image bytes or Cloud Storage URI to make the prediction on. |
| `mimeType` | string | The MIME type of the content of the image. Only the images in below listed MIME types are supported. - image/jpeg - image/gif - image/png - image/webp - image/bmp - image/tiff - image/vnd.microsoft.icon |

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceImageObjectDetectionPredictionInstance` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The image bytes or Cloud Storage URI to make the prediction on. |
| `mimeType` | string | The MIME type of the content of the image. Only the images in below listed MIME types are supported. - image/jpeg - image/gif - image/png - image/webp - image/bmp - image/tiff - image/vnd.microsoft.icon |

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceImageSegmentationPredictionInstance` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The image bytes to make the predictions on. |
| `mimeType` | string | The MIME type of the content of the image. Only the images in below listed MIME types are supported. - image/jpeg - image/png |

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceTextClassificationPredictionInstance` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The text snippet to make the predictions on. |
| `mimeType` | string | The MIME type of the text snippet. The supported MIME types are listed below. - text/plain |

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceTextExtractionPredictionInstance` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The text snippet to make the predictions on. |
| `key` | string | This field is only used for batch prediction. If a key is provided, the batch prediction result will by mapped to this key. If omitted, then the batch prediction result will contain the entire input instance. Vertex AI will not check if keys in the request are duplicates, so it is up to the caller to ensure the keys are unique. |
| `mimeType` | string | The MIME type of the text snippet. The supported MIME types are listed below. - text/plain |

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceTextSentimentPredictionInstance` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The text snippet to make the predictions on. |
| `mimeType` | string | The MIME type of the text snippet. The supported MIME types are listed below. - text/plain |

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceVideoActionRecognitionPredictionInstance` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The Google Cloud Storage location of the video on which to perform the prediction. |
| `mimeType` | string | The MIME type of the content of the video. Only the following are supported: video/mp4 video/avi video/quicktime |
| `timeSegmentEnd` | string | The end, exclusive, of the video's time segment on which to perform the prediction. Expressed as a number of seconds as measured from the start of the video, with "s" appended at the end. Fractions are allowed, up to a microsecond precision, and "inf" or "Infinity" is allowed, which means the end of the video. |
| `timeSegmentStart` | string | The beginning, inclusive, of the video's time segment on which to perform the prediction. Expressed as a number of seconds as measured from the start of the video, with "s" appended at the end. Fractions are allowed, up to a microsecond precision. |

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceVideoClassificationPredictionInstance` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The Google Cloud Storage location of the video on which to perform the prediction. |
| `mimeType` | string | The MIME type of the content of the video. Only the following are supported: video/mp4 video/avi video/quicktime |
| `timeSegmentEnd` | string | The end, exclusive, of the video's time segment on which to perform the prediction. Expressed as a number of seconds as measured from the start of the video, with "s" appended at the end. Fractions are allowed, up to a microsecond precision, and "inf" or "Infinity" is allowed, which means the end of the video. |
| `timeSegmentStart` | string | The beginning, inclusive, of the video's time segment on which to perform the prediction. Expressed as a number of seconds as measured from the start of the video, with "s" appended at the end. Fractions are allowed, up to a microsecond precision. |

### `GoogleCloudAiplatformV1beta1SchemaPredictInstanceVideoObjectTrackingPredictionInstance` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The Google Cloud Storage location of the video on which to perform the prediction. |
| `mimeType` | string | The MIME type of the content of the video. Only the following are supported: video/mp4 video/avi video/quicktime |
| `timeSegmentEnd` | string | The end, exclusive, of the video's time segment on which to perform the prediction. Expressed as a number of seconds as measured from the start of the video, with "s" appended at the end. Fractions are allowed, up to a microsecond precision, and "inf" or "Infinity" is allowed, which means the end of the video. |
| `timeSegmentStart` | string | The beginning, inclusive, of the video's time segment on which to perform the prediction. Expressed as a number of seconds as measured from the start of the video, with "s" appended at the end. Fractions are allowed, up to a microsecond precision. |

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsGroundingConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableAttribution` | boolean | If set, skip finding claim attributions (i.e not generate grounding citation). Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `sources` | `array<GoogleCloudAiplatformV1beta1SchemaPredictParamsGroundingConfigSourceEntry>` | The sources for the grounding checking. |

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsGroundingConfigSourceEntry` fields

| Field | Type | Description |
|---|---|---|
| `enterpriseDatastore` | string | The uri of the Vertex AI Search data source. Deprecated. Use vertex_ai_search_datastore instead. REST JSON field name: `vertexAiSearchDatastore` (`vertex_ai_search_datastore` in the description). |
| `inlineContext` | string | The grounding text passed inline with the Predict API. It can support up to 1 million bytes. |
| `type` | string enum | The type of the grounding checking source. Values: `UNSPECIFIED`, `WEB`, `ENTERPRISE`, `VERTEX_AI_SEARCH`, `INLINE`. |
| `vertexAiSearchDatastore` | string | The uri of the Vertex AI Search data source. |

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsImageClassificationPredictionParams` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | The Model only returns predictions with at least this confidence score. Default value is 0.0 |
| `maxPredictions` | integer (int32) | The Model only returns up to that many top, by confidence score, predictions per instance. If this number is very high, the Model may return fewer predictions. Default value is 10. |

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsImageObjectDetectionPredictionParams` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | The Model only returns predictions with at least this confidence score. Default value is 0.0 |
| `maxPredictions` | integer (int32) | The Model only returns up to that many top, by confidence score, predictions per instance. Note that number of returned predictions is also limited by metadata's predictionsLimit. Default value is 10. |

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsImageSegmentationPredictionParams` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | When the model predicts category of pixels of the image, it will only provide predictions for pixels that it is at least this much confident about. All other pixels will be classified as background. Default value is 0.5. |

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsVideoActionRecognitionPredictionParams` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | The Model only returns predictions with at least this confidence score. Default value is 0.0 |
| `maxPredictions` | integer (int32) | The model only returns up to that many top, by confidence score, predictions per frame of the video. If this number is very high, the Model may return fewer predictions per frame. Default value is 50. |

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsVideoClassificationPredictionParams` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | The Model only returns predictions with at least this confidence score. Default value is 0.0 |
| `maxPredictions` | integer (int32) | The Model only returns up to that many top, by confidence score, predictions per instance. If this number is very high, the Model may return fewer predictions. Default value is 10,000. |
| `oneSecIntervalClassification` | boolean | Set to true to request classification for a video at one-second intervals. Vertex AI returns labels and their confidence scores for each second of the entire time segment of the video that user specified in the input WARNING: Model evaluation is not done for this classification type, the quality of it depends on the training data, but there are no metrics provided to describe that quality. Default value is false |
| `segmentClassification` | boolean | Set to true to request segment-level classification. Vertex AI returns labels and their confidence scores for the entire time segment of the video that user specified in the input instance. Default value is true |
| `shotClassification` | boolean | Set to true to request shot-level classification. Vertex AI determines the boundaries for each camera shot in the entire time segment of the video that user specified in the input instance. Vertex AI then returns labels and their confidence scores for each detected shot, along with the start and end time of the shot. WARNING: Model evaluation is not done for this classification type, the quality of it depends on the training data, but there are no metrics provided to describe that quality. Default value is false |

### `GoogleCloudAiplatformV1beta1SchemaPredictParamsVideoObjectTrackingPredictionParams` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | The Model only returns predictions with at least this confidence score. Default value is 0.0 |
| `maxPredictions` | integer (int32) | The model only returns up to that many top, by confidence score, predictions per frame of the video. If this number is very high, the Model may return fewer predictions per frame. Default value is 50. |
| `minBoundingBoxSize` | number (float) | Only bounding boxes with shortest edge at least that long as a relative value of video frame size are returned. Default value is 0.0. |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionClassificationPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `confidences` | `array<number (float)>` | The Model's confidences in correctness of the predicted IDs, higher value means higher confidence. Order matches the Ids. |
| `displayNames` | `array<string>` | The display names of the AnnotationSpecs that had been identified, order matches the IDs. |
| `ids` | `array<string (int64)>` | The resource IDs of the AnnotationSpecs that had been identified. |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionImageObjectDetectionPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `bboxes` | `array<array<any>>` | Bounding boxes, i.e. the rectangles over the image, that pinpoint the found AnnotationSpecs. Given in order that matches the IDs. Each bounding box is an array of 4 numbers `xMin`, `xMax`, `yMin`, and `yMax`, which represent the extremal coordinates of the box. They are relative to the image size, and the point 0,0 is in the top left of the image. |
| `confidences` | `array<number (float)>` | The Model's confidences in correctness of the predicted IDs, higher value means higher confidence. Order matches the Ids. |
| `displayNames` | `array<string>` | The display names of the AnnotationSpecs that had been identified, order matches the IDs. |
| `ids` | `array<string (int64)>` | The resource IDs of the AnnotationSpecs that had been identified, ordered by the confidence score descendingly. |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionImageSegmentationPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `categoryMask` | string | A PNG image where each pixel in the mask represents the category in which the pixel in the original image was predicted to belong to. The size of this image will be the same as the original image. The mapping between the AnntoationSpec and the color can be found in model's metadata. The model will choose the most likely category and if none of the categories reach the confidence threshold, the pixel will be marked as background. |
| `confidenceMask` | string | A one channel image which is encoded as an 8bit lossless PNG. The size of the image will be the same as the original image. For a specific pixel, darker color means less confidence in correctness of the cateogry in the categoryMask for the corresponding pixel. Black means no confidence and white means complete confidence. |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTabularClassificationPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `classes` | `array<string>` | The name of the classes being classified, contains all possible values of the target column. |
| `scores` | `array<number (float)>` | The model's confidence in each class being correct, higher value means higher confidence. The N-th score corresponds to the N-th class in classes. |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTabularRegressionPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `lowerBound` | number (float) | The lower bound of the prediction interval. |
| `quantilePredictions` | `array<number (float)>` | Quantile predictions, in 1-1 correspondence with quantile_values. |
| `quantileValues` | `array<number (float)>` | Quantile values. |
| `upperBound` | number (float) | The upper bound of the prediction interval. |
| `value` | number (float) | The regression value. |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTextExtractionPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `confidences` | `array<number (float)>` | The Model's confidences in correctness of the predicted IDs, higher value means higher confidence. Order matches the Ids. |
| `displayNames` | `array<string>` | The display names of the AnnotationSpecs that had been identified, order matches the IDs. |
| `ids` | `array<string (int64)>` | The resource IDs of the AnnotationSpecs that had been identified, ordered by the confidence score descendingly. |
| `textSegmentEndOffsets` | `array<string (int64)>` | The end offsets, inclusive, of the text segment in which the AnnotationSpec has been identified. Expressed as a zero-based number of characters as measured from the start of the text snippet. |
| `textSegmentStartOffsets` | `array<string (int64)>` | The start offsets, inclusive, of the text segment in which the AnnotationSpec has been identified. Expressed as a zero-based number of characters as measured from the start of the text snippet. |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTextSentimentPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `sentiment` | integer (int32) | The integer sentiment labels between 0 (inclusive) and sentimentMax label (inclusive), while 0 maps to the least positive sentiment and sentimentMax maps to the most positive one. The higher the score is, the more positive the sentiment in the text snippet is. Note: sentimentMax is an integer value between 1 (inclusive) and 10 (inclusive). |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTftFeatureImportance` fields

| Field | Type | Description |
|---|---|---|
| `attributeColumns` | `array<string>` | — |
| `attributeWeights` | `array<number (float)>` | — |
| `contextColumns` | `array<string>` | — |
| `contextWeights` | `array<number (float)>` | TFT feature importance values. Each pair for {context/horizon/attribute} should have the same shape since the weight corresponds to the column names. |
| `horizonColumns` | `array<string>` | — |
| `horizonWeights` | `array<number (float)>` | — |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionTimeSeriesForecastingPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `quantilePredictions` | `array<number (float)>` | Quantile predictions, in 1-1 correspondence with quantile_values. |
| `quantileValues` | `array<number (float)>` | Quantile values. |
| `tftFeatureImportance` | GoogleCloudAiplatformV1beta1SchemaPredictPredictionTftFeatureImportance | Only use these if TFt is enabled. |
| `value` | number (float) | The regression value. |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionVideoActionRecognitionPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The Model's confidence in correction of this prediction, higher value means higher confidence. |
| `displayName` | string | The display name of the AnnotationSpec that had been identified. |
| `id` | string | The resource ID of the AnnotationSpec that had been identified. |
| `timeSegmentEnd` | string (google-duration) | The end, exclusive, of the video's time segment in which the AnnotationSpec has been identified. Expressed as a number of seconds as measured from the start of the video, with fractions up to a microsecond precision, and with "s" appended at the end. |
| `timeSegmentStart` | string (google-duration) | The beginning, inclusive, of the video's time segment in which the AnnotationSpec has been identified. Expressed as a number of seconds as measured from the start of the video, with fractions up to a microsecond precision, and with "s" appended at the end. |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionVideoClassificationPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The Model's confidence in correction of this prediction, higher value means higher confidence. |
| `displayName` | string | The display name of the AnnotationSpec that had been identified. |
| `id` | string | The resource ID of the AnnotationSpec that had been identified. |
| `timeSegmentEnd` | string (google-duration) | The end, exclusive, of the video's time segment in which the AnnotationSpec has been identified. Expressed as a number of seconds as measured from the start of the video, with fractions up to a microsecond precision, and with "s" appended at the end. Note that for 'segment-classification' prediction type, this equals the original 'timeSegmentEnd' from the input instance, for other types it is the end of a shot or a 1 second interval respectively. |
| `timeSegmentStart` | string (google-duration) | The beginning, inclusive, of the video's time segment in which the AnnotationSpec has been identified. Expressed as a number of seconds as measured from the start of the video, with fractions up to a microsecond precision, and with "s" appended at the end. Note that for 'segment-classification' prediction type, this equals the original 'timeSegmentStart' from the input instance, for other types it is the start of a shot or a 1 second interval respectively. |
| `type` | string | The type of the prediction. The requested types can be configured via parameters. This will be one of - segment-classification - shot-classification - one-sec-interval-classification |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionVideoObjectTrackingPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The Model's confidence in correction of this prediction, higher value means higher confidence. |
| `displayName` | string | The display name of the AnnotationSpec that had been identified. |
| `frames` | `array<GoogleCloudAiplatformV1beta1SchemaPredictPredictionVideoObjectTrackingPredictionResultFrame>` | All of the frames of the video in which a single object instance has been detected. The bounding boxes in the frames identify the same object. |
| `id` | string | The resource ID of the AnnotationSpec that had been identified. |
| `timeSegmentEnd` | string (google-duration) | The end, inclusive, of the video's time segment in which the object instance has been detected. Expressed as a number of seconds as measured from the start of the video, with fractions up to a microsecond precision, and with "s" appended at the end. |
| `timeSegmentStart` | string (google-duration) | The beginning, inclusive, of the video's time segment in which the object instance has been detected. Expressed as a number of seconds as measured from the start of the video, with fractions up to a microsecond precision, and with "s" appended at the end. |

### `GoogleCloudAiplatformV1beta1SchemaPredictPredictionVideoObjectTrackingPredictionResultFrame` fields

| Field | Type | Description |
|---|---|---|
| `timeOffset` | string (google-duration) | A time (frame) of a video in which the object has been detected. Expressed as a number of seconds as measured from the start of the video, with fractions up to a microsecond precision, and with "s" appended at the end. |
| `xMax` | number (float) | The rightmost coordinate of the bounding box. |
| `xMin` | number (float) | The leftmost coordinate of the bounding box. |
| `yMax` | number (float) | The bottommost coordinate of the bounding box. |
| `yMin` | number (float) | The topmost coordinate of the bounding box. |

### `GoogleCloudAiplatformV1beta1SchemaPredictionResult` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleCloudAiplatformV1beta1SchemaPredictionResultError | The error result. Do not set prediction if this is set. |
| `instance` | `map<string, any>` | User's input instance. Struct is used here instead of Any so that JsonFormat does not append an extra "@type" field when we convert the proto to JSON. |
| `key` | string | Optional user-provided key from the input instance. |
| `prediction` | any | The prediction result. Value is used here instead of Any so that JsonFormat does not append an extra "@type" field when we convert the proto to JSON and so we can represent array of objects. Do not set error if this is set. |

### `GoogleCloudAiplatformV1beta1SchemaPredictionResultError` fields

| Field | Type | Description |
|---|---|---|
| `message` | string | Error message with additional details. |
| `status` | string enum | Error status. This will be serialized into the enum name e.g. "NOT_FOUND". Values: `OK`, `CANCELLED`, `UNKNOWN`, `INVALID_ARGUMENT`, `DEADLINE_EXCEEDED`, `NOT_FOUND`, `ALREADY_EXISTS`, `PERMISSION_DENIED`, `UNAUTHENTICATED`, `RESOURCE_EXHAUSTED`, `FAILED_PRECONDITION`, `ABORTED`, `OUT_OF_RANGE`, `UNIMPLEMENTED`, `INTERNAL`, `UNAVAILABLE`, `DATA_LOSS`. |

### `GoogleCloudAiplatformV1beta1SchemaPromptApiSchema` fields

| Field | Type | Description |
|---|---|---|
| `apiSchemaVersion` | string | The Schema version that represents changes to the API behavior. |
| `executions` | `array<GoogleCloudAiplatformV1beta1SchemaPromptInstancePromptExecution>` | A list of execution instances for constructing a ready-to-use prompt. |
| `multimodalPrompt` | GoogleCloudAiplatformV1beta1SchemaPromptSpecMultimodalPrompt | Multimodal prompt which embeds preambles to prompt string. |
| `structuredPrompt` | GoogleCloudAiplatformV1beta1SchemaPromptSpecStructuredPrompt | The prompt variation that stores preambles in separate fields. |
| `translationPrompt` | GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationPrompt | The prompt variation for Translation use case. |

### `GoogleCloudAiplatformV1beta1SchemaPromptInstancePromptExecution` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | `map<string, GoogleCloudAiplatformV1beta1SchemaPromptInstanceVariableValue>` | Maps variable names to their value. |

### `GoogleCloudAiplatformV1beta1SchemaPromptInstanceVariableValue` fields

| Field | Type | Description |
|---|---|---|
| `partList` | GoogleCloudAiplatformV1beta1SchemaPromptSpecPartList | The parts of the variable value. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecAppBuilderData` fields

| Field | Type | Description |
|---|---|---|
| `codeRepositoryState` | string | Serialized state of the code repository. This string will typically contain a JSON representation of the UI's CodeRepositoryService state (files, folders, content, and any metadata). The UI is responsible for serialization and deserialization. |
| `deployedRegions` | `array<string>` | Optional. The Cloud Run regions in which the application is currently deployed. Used to rediscover and redeploy the app in the regions it already runs in, which may differ from the prompt's location. |
| `framework` | string enum | Optional. Framework used to build the application. Values: `FRAMEWORK_UNSPECIFIED`, `REACT`, `ANGULAR`. |
| `linkedResources` | `array<GoogleCloudAiplatformV1beta1SchemaPromptSpecAppBuilderDataLinkedResource>` | Linked resources attached to the application by the user. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecAppBuilderDataLinkedResource` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | A user-friendly name for the data source shown in the UI. |
| `name` | string | The unique resource name of the data source. The format is determined by the 'type' field. For type "SAVED_PROMPT": projects/{project}/locations/{location}/datasets/{dataset} For type "AI_AGENT": projects/{project}/locations/{location}/agents/{agent} |
| `type` | string | The type of the linked resource. e.g., "SAVED_PROMPT", "AI_AGENT" This string corresponds to the name of the LinkedResourceType enum member. See: (internal link) |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecContentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `citationMetadata` | GoogleCloudAiplatformV1beta1CitationMetadata | Optional. Citations that apply to the content. |
| `groundingMetadata` | GoogleCloudAiplatformV1beta1GroundingMetadata | Optional. Sources used to ground the content. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecInteractionData` fields

| Field | Type | Description |
|---|---|---|
| `interactionIds` | `array<string>` | Optional. Lists interaction IDs associated with the prompt. This maps 1:1 to PromptMessage.contents. If InteractionData is present, every prompt message has an interaction ID. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecMultimodalPrompt` fields

| Field | Type | Description |
|---|---|---|
| `promptMessage` | GoogleCloudAiplatformV1beta1SchemaPromptSpecPromptMessage | The prompt message. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecPartList` fields

| Field | Type | Description |
|---|---|---|
| `parts` | `array<GoogleCloudAiplatformV1beta1Part>` | A list of elements that can be part of a prompt. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecPromptMessage` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | The content of the current conversation with the model. For single-turn queries, this is a single instance. For multi-turn queries, this is a repeated field that contains conversation history + latest request. |
| `generationConfig` | GoogleCloudAiplatformV1beta1GenerationConfig | Generation config. |
| `model` | string | The model name. |
| `outputConfig` | GoogleCloudAiplatformV1beta1SchemaPromptSpecPromptMessageOutputConfig | Optional. Configuration for persisting output assets to external storage. |
| `safetySettings` | `array<GoogleCloudAiplatformV1beta1SafetySetting>` | Per request settings for blocking unsafe content. Enforced on GenerateContentResponse.candidates. |
| `systemInstruction` | GoogleCloudAiplatformV1beta1Content | The user provided system instructions for the model. Note: only text should be used in parts and content in each part will be in a separate paragraph. |
| `toolConfig` | GoogleCloudAiplatformV1beta1ToolConfig | Tool config. This config is shared for all tools provided in the request. |
| `tools` | `array<GoogleCloudAiplatformV1beta1Tool>` | A list of `Tools` the model may use to generate the next response. A `Tool` is a piece of code that enables the system to interact with external systems to perform an action, or set of actions, outside of knowledge and scope of the model. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecPromptMessageOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `outputUriPrefix` | string | Optional. The Cloud Storage URI prefix or directory where generated media assets should be written (e.g. `gs://my-bucket/prefix/`). |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecReferenceSentencePair` fields

| Field | Type | Description |
|---|---|---|
| `sourceSentence` | string | Source sentence in the sentence pair. |
| `targetSentence` | string | Target sentence in the sentence pair. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecReferenceSentencePairList` fields

| Field | Type | Description |
|---|---|---|
| `referenceSentencePairs` | `array<GoogleCloudAiplatformV1beta1SchemaPromptSpecReferenceSentencePair>` | Reference sentence pairs. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecStructuredPrompt` fields

| Field | Type | Description |
|---|---|---|
| `appBuilderData` | GoogleCloudAiplatformV1beta1SchemaPromptSpecAppBuilderData | Data for app builder use case. |
| `contentMetadata` | `array<GoogleCloudAiplatformV1beta1SchemaPromptSpecContentMetadata>` | Optional. Metadata the model returned with each of `prompt_message.contents`, such as citations and grounding sources. This maps 1:1 to PromptMessage.contents; an entry is empty when its content has no metadata. |
| `context` | GoogleCloudAiplatformV1beta1Content | Preamble: The context of the prompt. |
| `examples` | `array<GoogleCloudAiplatformV1beta1SchemaPromptSpecPartList>` | Preamble: A set of examples for expected model response. |
| `infillPrefix` | string | Preamble: For infill prompt, the prefix before expected model response. |
| `infillSuffix` | string | Preamble: For infill prompt, the suffix after expected model response. |
| `inputPrefixes` | `array<string>` | Preamble: The input prefixes before each example input. |
| `interactionData` | GoogleCloudAiplatformV1beta1SchemaPromptSpecInteractionData | Data for interaction use case. |
| `outputPrefixes` | `array<string>` | Preamble: The output prefixes before each example output. |
| `predictionInputs` | `array<GoogleCloudAiplatformV1beta1SchemaPromptSpecPartList>` | Preamble: The input test data for prediction. Each PartList in this field represents one text-only input set for a single model request. |
| `promptMessage` | GoogleCloudAiplatformV1beta1SchemaPromptSpecPromptMessage | The prompt message. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationExample` fields

| Field | Type | Description |
|---|---|---|
| `referenceSentencePairLists` | `array<GoogleCloudAiplatformV1beta1SchemaPromptSpecReferenceSentencePairList>` | The reference sentences from inline text. |
| `referenceSentencesFileInputs` | `array<GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationSentenceFileInput>` | The reference sentences from file. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationFileInputSource` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The file's contents. |
| `displayName` | string | The file's display name. |
| `mimeType` | string | The file's mime type. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationGcsInputSource` fields

| Field | Type | Description |
|---|---|---|
| `inputUri` | string | Source data URI. For example, `gs://my_bucket/my_object`. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationOption` fields

| Field | Type | Description |
|---|---|---|
| `numberOfShots` | integer (int32) | How many shots to use. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationPrompt` fields

| Field | Type | Description |
|---|---|---|
| `example` | GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationExample | The translation example. |
| `option` | GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationOption | The translation option. |
| `promptMessage` | GoogleCloudAiplatformV1beta1SchemaPromptSpecPromptMessage | The prompt message. |
| `sourceLanguageCode` | string | The source language code. |
| `targetLanguageCode` | string | The target language code. |

### `GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationSentenceFileInput` fields

| Field | Type | Description |
|---|---|---|
| `fileInputSource` | GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationFileInputSource | Inlined file source. |
| `gcsInputSource` | GoogleCloudAiplatformV1beta1SchemaPromptSpecTranslationGcsInputSource | Cloud Storage file source. |

### `GoogleCloudAiplatformV1beta1SchemaTablesDatasetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `inputConfig` | GoogleCloudAiplatformV1beta1SchemaTablesDatasetMetadataInputConfig | — |

### `GoogleCloudAiplatformV1beta1SchemaTablesDatasetMetadataBigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | The URI of a BigQuery table. e.g. bq://projectId.bqDatasetId.bqTableId |

### `GoogleCloudAiplatformV1beta1SchemaTablesDatasetMetadataGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `uri` | `array<string>` | Cloud Storage URI of one or more files. Only CSV files are supported. The first line of the CSV file is used as the header. If there are multiple files, the header is the first line of the lexicographically first file, the other files must either contain the exact same header or omit the header. |

### `GoogleCloudAiplatformV1beta1SchemaTablesDatasetMetadataInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudAiplatformV1beta1SchemaTablesDatasetMetadataBigQuerySource | — |
| `gcsSource` | GoogleCloudAiplatformV1beta1SchemaTablesDatasetMetadataGcsSource | — |

### `GoogleCloudAiplatformV1beta1SchemaTextClassificationAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |

### `GoogleCloudAiplatformV1beta1SchemaTextDataItem` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | Output only. Google Cloud Storage URI points to a copy of the original text in the Vertex-managed bucket in the user's project. The text file is up to 10MB in size. |

### `GoogleCloudAiplatformV1beta1SchemaTextDatasetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dataItemSchemaUri` | string | Points to a YAML file stored on Google Cloud Storage describing payload of the Text DataItems that belong to this Dataset. |
| `gcsBucket` | string | Google Cloud Storage Bucket name that contains the blob data of this Dataset. |

### `GoogleCloudAiplatformV1beta1SchemaTextExtractionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |
| `textSegment` | GoogleCloudAiplatformV1beta1SchemaTextSegment | The segment of the text content. |

### `GoogleCloudAiplatformV1beta1SchemaTextPromptDatasetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `candidateCount` | string (int64) | Number of candidates. |
| `gcsUri` | string | The Google Cloud Storage URI that stores the prompt data. |
| `groundingConfig` | GoogleCloudAiplatformV1beta1SchemaPredictParamsGroundingConfig | Grounding checking configuration. |
| `hasPromptVariable` | boolean | Whether the prompt dataset has prompt variable. |
| `logprobs` | boolean | Whether or not the user has enabled logit probabilities in the model parameters. |
| `maxOutputTokens` | string (int64) | Value of the maximum number of tokens generated set when the dataset was saved. |
| `note` | string | User-created prompt note. Note size limit is 2KB. |
| `promptApiSchema` | GoogleCloudAiplatformV1beta1SchemaPromptApiSchema | The API schema of the prompt to support both UI and SDK usages. |
| `promptType` | string | Type of the prompt dataset. |
| `seedEnabled` | boolean | Seeding enables model to return a deterministic response on a best effort basis. Determinism isn't guaranteed. This field determines whether or not seeding is enabled. |
| `seedValue` | string (int64) | The actual value of the seed. |
| `stopSequences` | `array<string>` | Customized stop sequences. |
| `systemInstruction` | string | The content of the prompt dataset system instruction. |
| `systemInstructionGcsUri` | string | The Google Cloud Storage URI that stores the system instruction, starting with gs://. |
| `temperature` | number (float) | Temperature value used for sampling set when the dataset was saved. This value is used to tune the degree of randomness. |
| `text` | string | The content of the prompt dataset. |
| `topK` | string (int64) | Top K value set when the dataset was saved. This value determines how many candidates with highest probability from the vocab would be selected for each decoding step. |
| `topP` | number (float) | Top P value set when the dataset was saved. Given topK tokens for decoding, top candidates will be selected until the sum of their probabilities is topP. |

### `GoogleCloudAiplatformV1beta1SchemaTextSegment` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The text content in the segment for output only. |
| `endOffset` | string (uint64) | Zero-based character index of the first character past the end of the text segment (counting character from the beginning of the text). The character at the end_offset is NOT included in the text segment. |
| `startOffset` | string (uint64) | Zero-based character index of the first character of the text segment (counting characters from the beginning of the text). |

### `GoogleCloudAiplatformV1beta1SchemaTextSentimentAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |
| `sentiment` | integer (int32) | The sentiment score for text. |
| `sentimentMax` | integer (int32) | The sentiment max score for text. |

### `GoogleCloudAiplatformV1beta1SchemaTextSentimentSavedQueryMetadata` fields

| Field | Type | Description |
|---|---|---|
| `sentimentMax` | integer (int32) | The maximum sentiment of sentiment Anntoation in this SavedQuery. |

### `GoogleCloudAiplatformV1beta1SchemaTimeSegment` fields

| Field | Type | Description |
|---|---|---|
| `endTimeOffset` | string (google-duration) | End of the time segment (exclusive), represented as the duration since the start of the DataItem. |
| `startTimeOffset` | string (google-duration) | Start of the time segment (inclusive), represented as the duration since the start of the DataItem. |

### `GoogleCloudAiplatformV1beta1SchemaTimeSeriesDatasetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `inputConfig` | GoogleCloudAiplatformV1beta1SchemaTimeSeriesDatasetMetadataInputConfig | — |
| `timeColumn` | string | The column name of the time column that identifies time order in the time series. |
| `timeSeriesIdentifierColumn` | string | The column name of the time series identifier column that identifies the time series. |

### `GoogleCloudAiplatformV1beta1SchemaTimeSeriesDatasetMetadataBigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | The URI of a BigQuery table. |

### `GoogleCloudAiplatformV1beta1SchemaTimeSeriesDatasetMetadataGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `uri` | `array<string>` | Cloud Storage URI of one or more files. Only CSV files are supported. The first line of the CSV file is used as the header. If there are multiple files, the header is the first line of the lexicographically first file, the other files must either contain the exact same header or omit the header. |

### `GoogleCloudAiplatformV1beta1SchemaTimeSeriesDatasetMetadataInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudAiplatformV1beta1SchemaTimeSeriesDatasetMetadataBigQuerySource | — |
| `gcsSource` | GoogleCloudAiplatformV1beta1SchemaTimeSeriesDatasetMetadataGcsSource | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecasting` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingMetadata | The metadata information. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputs` fields

| Field | Type | Description |
|---|---|---|
| `additionalExperiments` | `array<string>` | Additional experiment flags for the time series forcasting training. |
| `availableAtForecastColumns` | `array<string>` | Names of columns that are available and provided when a forecast is requested. These columns contain information for the given entity (identified by the time_series_identifier_column column) that is known at forecast. For example, predicted weather for a specific day. |
| `contextWindow` | string (int64) | The amount of time into the past training and prediction data is used for model training and prediction respectively. Expressed in number of units defined by the `data_granularity` field. |
| `dataGranularity` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsGranularity | Expected difference in time granularity between rows in the data. |
| `enableProbabilisticInference` | boolean | If probabilistic inference is enabled, the model will fit a distribution that captures the uncertainty of a prediction. At inference time, the predictive distribution is used to make a point prediction that minimizes the optimization objective. For example, the mean of a predictive distribution is the point prediction that minimizes RMSE loss. If quantiles are specified, then the quantiles of the distribution are also returned. The optimization objective cannot be minimize-quantile-loss. |
| `exportEvaluatedDataItemsConfig` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionExportEvaluatedDataItemsConfig | Configuration for exporting test set predictions to a BigQuery table. If this configuration is absent, then the export is not performed. |
| `forecastHorizon` | string (int64) | The amount of time into the future for which forecasted values for the target are returned. Expressed in number of units defined by the `data_granularity` field. |
| `hierarchyConfig` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHierarchyConfig | Configuration that defines the hierarchical relationship of time series and parameters for hierarchical forecasting strategies. |
| `holidayRegions` | `array<string>` | The geographical region based on which the holiday effect is applied in modeling by adding holiday categorical array feature that include all holidays matching the date. This option only allowed when data_granularity is day. By default, holiday effect modeling is disabled. To turn it on, specify the holiday region using this option. |
| `optimizationObjective` | string | Objective function the model is optimizing towards. The training process creates a model that optimizes the value of the objective function over the validation set. The supported optimization objectives: \* "minimize-rmse" (default) - Minimize root-mean-squared error (RMSE). \* "minimize-mae" - Minimize mean-absolute error (MAE). \* "minimize-rmsle" - Minimize root-mean-squared log error (RMSLE). \* "minimize-rmspe" - Minimize root-mean-squared percentage error (RMSPE). \* "minimize-wape-mae" - Minimize the combination of weighted absolute percentage error (WAPE) and mean-absolute-error (MAE). \* "minimize-quantile-loss" - Minimize the quantile loss at the quantiles defined in `quantiles`. \* "minimize-mape" - Minimize the mean absolute percentage error. |
| `quantiles` | `array<number (double)>` | Quantiles to use for minimize-quantile-loss `optimization_objective`, or for probabilistic inference. Up to 5 quantiles are allowed of values between 0 and 1, exclusive. Required if the value of optimization_objective is minimize-quantile-loss. Represents the percent quantiles to use for that objective. Quantiles must be unique. |
| `targetColumn` | string | The name of the column that the Model is to predict values for. This column must be unavailable at forecast. |
| `timeColumn` | string | The name of the column that identifies time order in the time series. This column must be available at forecast. |
| `timeSeriesAttributeColumns` | `array<string>` | Column names that should be used as attribute columns. The value of these columns does not vary as a function of time. For example, store ID or item color. |
| `timeSeriesIdentifierColumn` | string | The name of the column that identifies the time series. |
| `trainBudgetMilliNodeHours` | string (int64) | Required. The train budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The training cost of the model will not exceed this budget. The final cost will be attempted to be close to the budget, though may end up being (even) noticeably smaller - at the backend's discretion. This especially may happen when further model training ceases to provide any improvements. If the budget is set to a value known to be insufficient to train a model for the given dataset, the training won't be attempted and will error. The train budget must be between 1,000 and 72,000 milli node hours, inclusive. |
| `transformations` | `array<GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformation>` | Each transformation will apply transform function to given input column. And the result will be used for training. When creating transformation for BigQuery Struct column, the column should be flattened using "." as the delimiter. |
| `unavailableAtForecastColumns` | `array<string>` | Names of columns that are unavailable when a forecast is requested. This column contains information for the given entity (identified by the time_series_identifier_column) that is unknown before the forecast For example, actual weather on a given day. |
| `validationOptions` | string | Validation options for the data validation component. The available options are: \* "fail-pipeline" - default, will validate against the validation and fail the pipeline if it fails. \* "ignore-validation" - ignore the results of the validation and continue |
| `weightColumn` | string | Column name that should be used as the weight column. Higher values in this column give more importance to the row during model training. The column must have numeric values between 0 and 10000 inclusively; 0 means the row is ignored for training. If weight column field is not set, then all rows are assumed to have equal weight of 1. |
| `windowConfig` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionWindowConfig | Config containing strategy for generating sliding windows. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsGranularity` fields

| Field | Type | Description |
|---|---|---|
| `quantity` | string (int64) | The number of granularity_units between data points in the training data. If `granularity_unit` is `minute`, can be 1, 5, 10, 15, or 30. For all other values of `granularity_unit`, must be 1. |
| `unit` | string | The time granularity unit of this time period. The supported units are: \* "minute" \* "hour" \* "day" \* "week" \* "month" \* "year" |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformation` fields

| Field | Type | Description |
|---|---|---|
| `auto` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationAutoTransformation | — |
| `categorical` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationCategoricalTransformation | — |
| `numeric` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationNumericTransformation | — |
| `text` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationTextTransformation | — |
| `timestamp` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationTimestampTransformation | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationAutoTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationCategoricalTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationNumericTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationTextTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingInputsTransformationTimestampTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `timeFormat` | string | The format in which that time field is expressed. The time_format must either be one of: \* `unix-seconds` \* `unix-milliseconds` \* `unix-microseconds` \* `unix-nanoseconds` (for respectively number of seconds, milliseconds, microseconds and nanoseconds since start of the Unix epoch); or be written in `strftime` syntax. If time_format is not set, then the default format is RFC 3339 `date-time` format, where `time-offset` = `"Z"` (e.g. 1985-04-12T23:20:50.52Z) |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlForecastingMetadata` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedDataItemsBigqueryUri` | string | BigQuery destination uri for exported evaluated examples. |
| `trainCostMilliNodeHours` | string (int64) | Output only. The actual training cost of the model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed the train budget. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassification` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationMetadata | The metadata information. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationInputs` fields

| Field | Type | Description |
|---|---|---|
| `baseModelId` | string | The ID of the `base` model. If it is specified, the new model will be trained based on the `base` model. Otherwise, the new model will be trained from scratch. The `base` model must be in the same Project and Location as the new Model to train, and have the same modelType. |
| `budgetMilliNodeHours` | string (int64) | The training budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The actual metadata.costMilliNodeHours will be equal or less than this value. If further model training ceases to provide any improvements, it will stop without using the full budget and the metadata.successfulStopReason will be `model-converged`. Note, node_hour = actual_hour \* number_of_nodes_involved. For modelType `cloud`(default), the budget must be between 8,000 and 800,000 milli node hours, inclusive. The default value is 192,000 which represents one day in wall time, considering 8 nodes are used. For model types `mobile-tf-low-latency-1`, `mobile-tf-versatile-1`, `mobile-tf-high-accuracy-1`, the training budget must be between 1,000 and 100,000 milli node hours, inclusive. The default value is 24,000 which represents one day in wall time on a single node that is used. |
| `disableEarlyStopping` | boolean | Use the entire training budget. This disables the early stopping feature. When false the early stopping feature is enabled, which means that AutoML Image Classification might stop training before the entire training budget has been used. |
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD`, `CLOUD_1`, `MOBILE_TF_LOW_LATENCY_1`, `MOBILE_TF_VERSATILE_1`, `MOBILE_TF_HIGH_ACCURACY_1`, `EFFICIENTNET`, `MAXVIT`, `VIT`, `COCA`. |
| `multiLabel` | boolean | If false, a single-label (multi-class) Model will be trained (i.e. assuming that for each image just up to one annotation may be applicable). If true, a multi-label Model will be trained (i.e. assuming that for each image multiple annotations may be applicable). |
| `tunableParameter` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutomlImageTrainingTunableParameter | Trainer type for Vision TrainRequest. |
| `uptrainBaseModelId` | string | The ID of `base` model for upTraining. If it is specified, the new model will be upTrained based on the `base` model for upTraining. Otherwise, the new model will be trained from scratch. The `base` model for upTraining must be in the same Project and Location as the new Model to train, and have the same modelType. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `costMilliNodeHours` | string (int64) | The actual training cost of creating this model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed inputs.budgetMilliNodeHours. |
| `successfulStopReason` | string enum | For successful job completions, this is the reason why the job has finished. Values: `SUCCESSFUL_STOP_REASON_UNSPECIFIED`, `BUDGET_REACHED`, `MODEL_CONVERGED`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetection` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionMetadata | The metadata information |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionInputs` fields

| Field | Type | Description |
|---|---|---|
| `budgetMilliNodeHours` | string (int64) | The training budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The actual metadata.costMilliNodeHours will be equal or less than this value. If further model training ceases to provide any improvements, it will stop without using the full budget and the metadata.successfulStopReason will be `model-converged`. Note, node_hour = actual_hour \* number_of_nodes_involved. For modelType `cloud`(default), the budget must be between 20,000 and 900,000 milli node hours, inclusive. The default value is 216,000 which represents one day in wall time, considering 9 nodes are used. For model types `mobile-tf-low-latency-1`, `mobile-tf-versatile-1`, `mobile-tf-high-accuracy-1` the training budget must be between 1,000 and 100,000 milli node hours, inclusive. The default value is 24,000 which represents one day in wall time on a single node that is used. |
| `disableEarlyStopping` | boolean | Use the entire training budget. This disables the early stopping feature. When false the early stopping feature is enabled, which means that AutoML Image Object Detection might stop training before the entire training budget has been used. |
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD_HIGH_ACCURACY_1`, `CLOUD_LOW_LATENCY_1`, `CLOUD_1`, `MOBILE_TF_LOW_LATENCY_1`, `MOBILE_TF_VERSATILE_1`, `MOBILE_TF_HIGH_ACCURACY_1`, `CLOUD_STREAMING_1`, `SPINENET`, `YOLO`. |
| `tunableParameter` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutomlImageTrainingTunableParameter | Trainer type for Vision TrainRequest. |
| `uptrainBaseModelId` | string | The ID of `base` model for upTraining. If it is specified, the new model will be upTrained based on the `base` model for upTraining. Otherwise, the new model will be trained from scratch. The `base` model for upTraining must be in the same Project and Location as the new Model to train, and have the same modelType. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `costMilliNodeHours` | string (int64) | The actual training cost of creating this model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed inputs.budgetMilliNodeHours. |
| `successfulStopReason` | string enum | For successful job completions, this is the reason why the job has finished. Values: `SUCCESSFUL_STOP_REASON_UNSPECIFIED`, `BUDGET_REACHED`, `MODEL_CONVERGED`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentation` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationMetadata | The metadata information. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationInputs` fields

| Field | Type | Description |
|---|---|---|
| `baseModelId` | string | The ID of the `base` model. If it is specified, the new model will be trained based on the `base` model. Otherwise, the new model will be trained from scratch. The `base` model must be in the same Project and Location as the new Model to train, and have the same modelType. |
| `budgetMilliNodeHours` | string (int64) | The training budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The actual metadata.costMilliNodeHours will be equal or less than this value. If further model training ceases to provide any improvements, it will stop without using the full budget and the metadata.successfulStopReason will be `model-converged`. Note, node_hour = actual_hour \* number_of_nodes_involved. Or actual_wall_clock_hours = train_budget_milli_node_hours / (number_of_nodes_involved \* 1000) For modelType `cloud-high-accuracy-1`(default), the budget must be between 20,000 and 2,000,000 milli node hours, inclusive. The default value is 192,000 which represents one day in wall time (1000 milli \* 24 hours \* 8 nodes). |
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD_HIGH_ACCURACY_1`, `CLOUD_LOW_ACCURACY_1`, `MOBILE_TF_LOW_LATENCY_1`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `costMilliNodeHours` | string (int64) | The actual training cost of creating this model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed inputs.budgetMilliNodeHours. |
| `successfulStopReason` | string enum | For successful job completions, this is the reason why the job has finished. Values: `SUCCESSFUL_STOP_REASON_UNSPECIFIED`, `BUDGET_REACHED`, `MODEL_CONVERGED`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTables` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesMetadata | The metadata information. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputs` fields

| Field | Type | Description |
|---|---|---|
| `additionalExperiments` | `array<string>` | Additional experiment flags for the Tables training pipeline. |
| `disableEarlyStopping` | boolean | Use the entire training budget. This disables the early stopping feature. By default, the early stopping feature is enabled, which means that AutoML Tables might stop training before the entire training budget has been used. |
| `exportEvaluatedDataItemsConfig` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionExportEvaluatedDataItemsConfig | Configuration for exporting test set predictions to a BigQuery table. If this configuration is absent, then the export is not performed. |
| `optimizationObjective` | string | Objective function the model is optimizing towards. The training process creates a model that maximizes/minimizes the value of the objective function over the validation set. The supported optimization objectives depend on the prediction type. If the field is not set, a default objective function is used. classification (binary): "maximize-au-roc" (default) - Maximize the area under the receiver operating characteristic (ROC) curve. "minimize-log-loss" - Minimize log loss. "maximize-au-prc" - Maximize the area under the precision-recall curve. "maximize-precision-at-recall" - Maximize precision for a specified recall value. "maximize-recall-at-precision" - Maximize recall for a specified precision value. classification (multi-class): "minimize-log-loss" (default) - Minimize log loss. regression: "minimize-rmse" (default) - Minimize root-mean-squared error (RMSE). "minimize-mae" - Minimize mean-absolute error (MAE). "minimize-rmsle" - Minimize root-mean-squared log error (RMSLE). |
| `optimizationObjectivePrecisionValue` | number (float) | Required when optimization_objective is "maximize-recall-at-precision". Must be between 0 and 1, inclusive. |
| `optimizationObjectiveRecallValue` | number (float) | Required when optimization_objective is "maximize-precision-at-recall". Must be between 0 and 1, inclusive. |
| `predictionType` | string | The type of prediction the Model is to produce. "classification" - Predict one out of multiple target values is picked for each row. "regression" - Predict a value based on its relation to other values. This type is available only to columns that contain semantically numeric values, i.e. integers or floating point number, even if stored as e.g. strings. |
| `targetColumn` | string | The column name of the target column that the model is to predict. |
| `trainBudgetMilliNodeHours` | string (int64) | Required. The train budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The training cost of the model will not exceed this budget. The final cost will be attempted to be close to the budget, though may end up being (even) noticeably smaller - at the backend's discretion. This especially may happen when further model training ceases to provide any improvements. If the budget is set to a value known to be insufficient to train a model for the given dataset, the training won't be attempted and will error. The train budget must be between 1,000 and 72,000 milli node hours, inclusive. |
| `transformations` | `array<GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformation>` | Each transformation will apply transform function to given input column. And the result will be used for training. When creating transformation for BigQuery Struct column, the column should be flattened using "." as the delimiter. |
| `weightColumnName` | string | Column name that should be used as the weight column. Higher values in this column give more importance to the row during model training. The column must have numeric values between 0 and 10000 inclusively; 0 means the row is ignored for training. If weight column field is not set, then all rows are assumed to have equal weight of 1. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformation` fields

| Field | Type | Description |
|---|---|---|
| `auto` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationAutoTransformation | — |
| `categorical` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalTransformation | — |
| `numeric` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericTransformation | — |
| `repeatedCategorical` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalArrayTransformation | — |
| `repeatedNumeric` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericArrayTransformation | — |
| `repeatedText` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextArrayTransformation | — |
| `text` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextTransformation | — |
| `timestamp` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTimestampTransformation | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationAutoTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalArrayTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericArrayTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `invalidValuesAllowed` | boolean | If invalid values is allowed, the training pipeline will create a boolean feature that indicated whether the value is valid. Otherwise, the training pipeline will discard the input row from trainining data. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `invalidValuesAllowed` | boolean | If invalid values is allowed, the training pipeline will create a boolean feature that indicated whether the value is valid. Otherwise, the training pipeline will discard the input row from trainining data. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextArrayTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTimestampTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `invalidValuesAllowed` | boolean | If invalid values is allowed, the training pipeline will create a boolean feature that indicated whether the value is valid. Otherwise, the training pipeline will discard the input row from trainining data. |
| `timeFormat` | string | The format in which that time field is expressed. The time_format must either be one of: \* `unix-seconds` \* `unix-milliseconds` \* `unix-microseconds` \* `unix-nanoseconds` (for respectively number of seconds, milliseconds, microseconds and nanoseconds since start of the Unix epoch); or be written in `strftime` syntax. If time_format is not set, then the default format is RFC 3339 `date-time` format, where `time-offset` = `"Z"` (e.g. 1985-04-12T23:20:50.52Z) |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (heading suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated: `GoogleCloudAiplatformV1beta1SchemaPredictParamsGroundingConfig.disableAttribution` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1SchemaPredictParamsGroundingConfigSourceEntry.enterpriseDatastore` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use vertex_ai_search_datastore instead." REST JSON field name: `vertexAiSearchDatastore` (`vertex_ai_search_datastore` in the description).
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

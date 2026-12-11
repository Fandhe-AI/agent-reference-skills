---
source: https://datalabeling.googleapis.com/$discovery/rest?version=v1beta1
---

# Data Labeling API message schemas (datalabeling) (part 1/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/datalabeling/`.

### `GoogleCloudDatalabelingV1alpha1CreateInstructionMetadata`

- Metadata of a CreateInstruction operation.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1ExportDataOperationMetadata`

- Metadata of an ExportData operation.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1ExportDataOperationResponse`

- Response used for ExportDataset longrunning operation.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1GcsDestination`

- Export destination of the data.Only gcs path is allowed in output_uri.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1GcsFolderDestination`

- Export folder destination of the data.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig`

- Configuration for how human labeling task should be done.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1ImportDataOperationMetadata`

- Metadata of an ImportData operation.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1ImportDataOperationResponse`

- Response used for ImportData longrunning operation.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelImageBoundingBoxOperationMetadata`

- Details of a LabelImageBoundingBox operation metadata.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelImageBoundingPolyOperationMetadata`

- Details of LabelImageBoundingPoly operation metadata.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelImageClassificationOperationMetadata`

- Metadata of a LabelImageClassification operation.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelImageOrientedBoundingBoxOperationMetadata`

- Details of a LabelImageOrientedBoundingBox operation metadata.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelImagePolylineOperationMetadata`

- Details of LabelImagePolyline operation metadata.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelImageSegmentationOperationMetadata`

- Details of a LabelImageSegmentation operation metadata.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelOperationMetadata`

- Metadata of a labeling operation, such as LabelImage or LabelVideo. Next tag: 23
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelStats`

- Statistics about annotation specs.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelTextClassificationOperationMetadata`

- Details of a LabelTextClassification operation metadata.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelTextEntityExtractionOperationMetadata`

- Details of a LabelTextEntityExtraction operation metadata.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelVideoClassificationOperationMetadata`

- Details of a LabelVideoClassification operation metadata.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelVideoEventOperationMetadata`

- Details of a LabelVideoEvent operation metadata.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelVideoObjectDetectionOperationMetadata`

- Details of a LabelVideoObjectDetection operation metadata.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1LabelVideoObjectTrackingOperationMetadata`

- Details of a LabelVideoObjectTracking operation metadata.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1alpha1OutputConfig`

- The configuration of output data.
- Version: v1beta1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudDatalabelingV1beta1AnnotatedDataset`

- AnnotatedDataset is a set holding annotations for data in a Dataset. Each labeling task will generate an AnnotatedDataset under the Dataset that the task is requested for.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1AnnotatedDatasetMetadata`

- Metadata on AnnotatedDataset.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1Annotation`

- Annotation for Example. Each example may have one or more annotations. For example in image classification problem, each image might have one or more labels. We call labels binded with this image an Annotation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1AnnotationMetadata`

- Additional information associated with the annotation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1AnnotationSpec`

- Container of information related to one possible annotation that can be used in a labeling task. For example, an image classification task where images are labeled as `dog` or `cat` must reference an AnnotationSpec for `dog` and an AnnotationSpec for `cat`.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1AnnotationSpecSet`

- An AnnotationSpecSet is a collection of label definitions. For example, in image classification tasks, you define a set of possible labels for images as an AnnotationSpecSet. An AnnotationSpecSet is immutable upon creation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1AnnotationSpecSetConfig`

- Annotation spec set with the setting of allowing multi labels or not.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1AnnotationValue`

- Annotation value for an example.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1Attempt`

- Records a failed evaluation job run.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1BigQuerySource`

- The BigQuery location for input data. If used in an EvaluationJob, this is where the service saves the prediction input and output sampled from the model version.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1BoundingBoxEvaluationOptions`

- Options regarding evaluation between bounding boxes.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1BoundingPoly`

- A bounding polygon in the image.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1BoundingPolyConfig`

- Config for image bounding poly (and bounding box) human labeling task.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ClassificationMetadata`

- Metadata for classification annotations.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ClassificationMetrics`

- Metrics calculated for a classification model.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ConfidenceMetricsEntry`

- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ConfusionMatrix`

- Confusion matrix of the model running the classification. Only applicable when the metrics entry aggregates multiple labels. Not applicable when the entry is for a single label.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ConfusionMatrixEntry`

- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1CreateAnnotationSpecSetRequest`

- Request message for CreateAnnotationSpecSet.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1CreateDatasetRequest`

- Request message for CreateDataset.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1CreateEvaluationJobRequest`

- Request message for CreateEvaluationJob.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1CreateInstructionMetadata`

- Metadata of a CreateInstruction operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1CreateInstructionRequest`

- Request message for CreateInstruction.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1CsvInstruction`

- Deprecated: this instruction format is not supported any more. Instruction from a CSV file.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1DataItem`

- DataItem is a piece of data, without annotation. For example, an image.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1Dataset`

- Dataset is the resource to hold your data. You can request multiple labeling tasks for a dataset while each one will generate an AnnotatedDataset.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1Evaluation`

- Describes an evaluation between a machine learning model's predictions and ground truth labels. Created when an EvaluationJob runs successfully.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1EvaluationConfig`

- Configuration details used for calculating evaluation metrics and creating an Evaluation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1EvaluationJob`

- Defines an evaluation job that runs periodically to generate Evaluations. Creating an evaluation job is the starting point for using continuous evaluation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1EvaluationJobAlertConfig`

- Provides details for how an evaluation job sends email alerts based on the results of a run.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1EvaluationJobConfig`

- Configures specific details of how a continuous evaluation job works. Provide this configuration when you create an EvaluationJob.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1EvaluationMetrics`

- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1EventConfig`

- Config for video event human labeling task.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1Example`

- An Example is a piece of data and its annotation. For example, an image with label "house".
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ExampleComparison`

- Example comparisons comparing ground truth output and predictions for a specific input.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ExportDataOperationMetadata`

- Metadata of an ExportData operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ExportDataOperationResponse`

- Response used for ExportDataset longrunning operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ExportDataRequest`

- Request message for ExportData API.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1FeedbackMessage`

- A feedback message inside a feedback thread.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1FeedbackThread`

- A feedback thread of a certain labeling task on a certain annotated dataset.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1FeedbackThreadMetadata`

- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1GcsDestination`

- Export destination of the data.Only gcs path is allowed in output_uri.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1GcsFolderDestination`

- Export folder destination of the data.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1GcsSource`

- Source of the Cloud Storage file to be imported.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1HumanAnnotationConfig`

- Configuration for how human labeling task should be done.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ImageBoundingPolyAnnotation`

- Image bounding poly annotation. It represents a polygon including bounding box in the image.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ImageClassificationAnnotation`

- Image classification annotation definition.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ImageClassificationConfig`

- Config for image classification human labeling task.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ImagePayload`

- Container of information about an image.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ImagePolylineAnnotation`

- A polyline for the image annotation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ImageSegmentationAnnotation`

- Image segmentation annotation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ImportDataOperationMetadata`

- Metadata of an ImportData operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ImportDataOperationResponse`

- Response used for ImportData longrunning operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ImportDataRequest`

- Request message for ImportData API.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1InputConfig`

- The configuration of input data, including data type, location, etc.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1Instruction`

- Instruction of how to perform the labeling task for human operators. Currently only PDF instruction is supported.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelImageBoundingBoxOperationMetadata`

- Details of a LabelImageBoundingBox operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelImageBoundingPolyOperationMetadata`

- Details of LabelImageBoundingPoly operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelImageClassificationOperationMetadata`

- Metadata of a LabelImageClassification operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelImageOrientedBoundingBoxOperationMetadata`

- Details of a LabelImageOrientedBoundingBox operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelImagePolylineOperationMetadata`

- Details of LabelImagePolyline operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelImageRequest`

- Request message for starting an image labeling task.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelImageSegmentationOperationMetadata`

- Details of a LabelImageSegmentation operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelOperationMetadata`

- Metadata of a labeling operation, such as LabelImage or LabelVideo. Next tag: 23
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelStats`

- Statistics about annotation specs.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelTextClassificationOperationMetadata`

- Details of a LabelTextClassification operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelTextEntityExtractionOperationMetadata`

- Details of a LabelTextEntityExtraction operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelTextRequest`

- Request message for LabelText.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelVideoClassificationOperationMetadata`

- Details of a LabelVideoClassification operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelVideoEventOperationMetadata`

- Details of a LabelVideoEvent operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelVideoObjectDetectionOperationMetadata`

- Details of a LabelVideoObjectDetection operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelVideoObjectTrackingOperationMetadata`

- Details of a LabelVideoObjectTracking operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1LabelVideoRequest`

- Request message for LabelVideo.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ListAnnotatedDatasetsResponse`

- Results of listing annotated datasets for a dataset.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ListAnnotationSpecSetsResponse`

- Results of listing annotation spec set under a project.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ListDataItemsResponse`

- Results of listing data items in a dataset.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ListDatasetsResponse`

- Results of listing datasets within a project.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ListEvaluationJobsResponse`

- Results for listing evaluation jobs.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ListExamplesResponse`

- Results of listing Examples in and annotated dataset.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ListFeedbackMessagesResponse`

- Results for listing FeedbackMessages.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ListFeedbackThreadsResponse`

- Results for listing FeedbackThreads.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ListInstructionsResponse`

- Results of listing instructions under a project.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1NormalizedBoundingPoly`

- Normalized bounding polygon.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1NormalizedPolyline`

- Normalized polyline.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1NormalizedVertex`

- A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ObjectDetectionConfig`

- Config for video object detection human labeling task. Object detection will be conducted on the images extracted from the video, and those objects will be labeled with bounding boxes. User need to specify the number of images to be extracted per second as the extraction frame rate.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ObjectDetectionMetrics`

- Metrics calculated for an image object detection (bounding box) model.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ObjectTrackingConfig`

- Config for video object tracking human labeling task.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1ObjectTrackingFrame`

- Video frame level annotation for object detection and tracking.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1OperatorFeedbackMetadata`

- Metadata describing the feedback from the operator.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDatalabelingV1beta1OperatorMetadata`

- General information useful for labels coming from contributors.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1OutputConfig`

- The configuration of output data.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1PauseEvaluationJobRequest`

- Request message for PauseEvaluationJob.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDatalabelingV1beta1PdfInstruction`

- Instruction from a PDF file.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1Polyline`

- A line with multiple line segments.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1PolylineConfig`

- Config for image polyline human labeling task.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1PrCurve`

- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1RequesterFeedbackMetadata`

- Metadata describing the feedback from the labeling task requester.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDatalabelingV1beta1ResumeEvaluationJobRequest`

- Request message ResumeEvaluationJob.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDatalabelingV1beta1Row`

- A row in the confusion matrix. Each entry in this row has the same ground truth label.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1SearchEvaluationsResponse`

- Results of searching evaluations.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1SearchExampleComparisonsRequest`

- Request message of SearchExampleComparisons.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1SearchExampleComparisonsResponse`

- Results of searching example comparisons.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1SegmentationConfig`

- Config for image segmentation
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1SentimentConfig`

- Config for setting up sentiments.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1SequentialSegment`

- Start and end position in a sequence (e.g. text segment).
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1TextClassificationAnnotation`

- Text classification annotation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1TextClassificationConfig`

- Config for text classification human labeling task.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1TextEntityExtractionAnnotation`

- Text entity extraction annotation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1TextEntityExtractionConfig`

- Config for text entity extraction human labeling task.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1TextMetadata`

- Metadata for the text.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1TextPayload`

- Container of information about a piece of text.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1TimeSegment`

- A time period inside of an example that has a time dimension (e.g. video).
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1Vertex`

- A vertex represents a 2D point in the image. NOTE: the vertex coordinates are in the same scale as the original image.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1VideoClassificationAnnotation`

- Video classification annotation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1VideoClassificationConfig`

- Config for video classification human labeling task. Currently two types of video classification are supported: 1. Assign labels on the entire video. 2. Split the video into multiple video clips based on camera shot, and assign labels on each video clip.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1VideoEventAnnotation`

- Video event annotation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1VideoObjectTrackingAnnotation`

- Video object tracking annotation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1VideoPayload`

- Container of information of a video.
- Version: v1beta1

### `GoogleCloudDatalabelingV1beta1VideoThumbnail`

- Container of information of a video thumbnail.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1CreateInstructionMetadata`

- Metadata of a CreateInstruction operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1ExportDataOperationMetadata`

- Metadata of an ExportData operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1ExportDataOperationResponse`

- Response used for ExportDataset longrunning operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1GcsDestination`

- Export destination of the data.Only gcs path is allowed in output_uri.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1GcsFolderDestination`

- Export folder destination of the data.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1GenerateAnalysisReportOperationMetadata`

- Metadata of an GenerateAnalysisReport operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig`

- Configuration for how human labeling task should be done.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1ImportDataOperationMetadata`

- Metadata of an ImportData operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1ImportDataOperationResponse`

- Response used for ImportData longrunning operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelImageBoundingBoxOperationMetadata`

- Details of a LabelImageBoundingBox operation metadata.
- Version: v1beta1

### Shape of `GoogleCloudDatalabelingV1alpha1CreateInstructionMetadata`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "createTime": "string (google-datetime)",
  "instruction": "string",
  "partialFailures": "array<GoogleRpcStatus>"
}
```

### Example `GoogleCloudDatalabelingV1alpha1CreateInstructionMetadata` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "createTime": "",
  "instruction": "",
  "partialFailures": []
}
```

## Options / Props

### `GoogleCloudDatalabelingV1alpha1CreateInstructionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Timestamp when create instruction request was created. |
| `instruction` | string | The name of the created Instruction. projects/{project_id}/instructions/{instruction_id} |
| `partialFailures` | `array<GoogleRpcStatus>` | Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1alpha1ExportDataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `createTime` | string (google-datetime) | Output only. Timestamp when export dataset request was created. |
| `dataset` | string | Output only. The name of dataset to be exported. "projects/\*/datasets/\*" |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1alpha1ExportDataOperationResponse` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `dataset` | string | Ouptut only. The name of dataset. "projects/\*/datasets/\*" |
| `exportCount` | integer (int32) | Output only. Number of examples exported successfully. |
| `labelStats` | GoogleCloudDatalabelingV1alpha1LabelStats | Output only. Statistic infos of labels in the exported dataset. |
| `outputConfig` | GoogleCloudDatalabelingV1alpha1OutputConfig | Output only. output_config in the ExportData request. |
| `totalCount` | integer (int32) | Output only. Total number of examples requested to export |

### `GoogleCloudDatalabelingV1alpha1GcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | Required. The format of the gcs destination. Only "text/csv" and "application/json" are supported. |
| `outputUri` | string | Required. The output uri of destination file. |

### `GoogleCloudDatalabelingV1alpha1GcsFolderDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputFolderUri` | string | Required. Cloud Storage directory to export data to. |

### `GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDatasetDescription` | string | Optional. A human-readable description for AnnotatedDataset. The description can be up to 10000 characters long. |
| `annotatedDatasetDisplayName` | string | Required. A human-readable name for AnnotatedDataset defined by users. Maximum of 64 characters . |
| `contributorEmails` | `array<string>` | Optional. If you want your own labeling contributors to manage and work on this labeling request, you can set these contributors here. We will give them access to the question types in crowdcompute. Note that these emails must be registered in crowdcompute worker UI: https://crowd-compute.appspot.com/ |
| `instruction` | string | Required. Instruction resource name. |
| `labelGroup` | string | Optional. A human-readable label used to logically group labeling tasks. This string must match the regular expression `[a-zA-Z\\d_-]{0,128}`. |
| `languageCode` | string | Optional. The Language of this question, as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). Default value is en-US. Only need to set this when task is language related. For example, French text classification. |
| `questionDuration` | string (google-duration) | Optional. Maximum duration for contributors to answer a question. Maximum is 3600 seconds. Default is 3600 seconds. |
| `replicaCount` | integer (int32) | Optional. Replication of questions. Each question will be sent to up to this number of contributors to label. Aggregated answers will be returned. Default is set to 1. For image related labeling, valid values are 1, 3, 5. |
| `userEmailAddress` | string | Email of the user who started the labeling task and should be notified by email. If empty no notification will be sent. |

### `GoogleCloudDatalabelingV1alpha1ImportDataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when import dataset request was created. |
| `dataset` | string | Output only. The name of imported dataset. "projects/\*/datasets/\*" |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1alpha1ImportDataOperationResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Ouptut only. The name of imported dataset. |
| `importCount` | integer (int32) | Output only. Number of examples imported successfully. |
| `totalCount` | integer (int32) | Output only. Total number of examples requested to import |

### `GoogleCloudDatalabelingV1alpha1LabelImageBoundingBoxOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1alpha1LabelImageBoundingPolyOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1alpha1LabelImageClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1alpha1LabelImageOrientedBoundingBoxOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config. |

### `GoogleCloudDatalabelingV1alpha1LabelImagePolylineOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1alpha1LabelImageSegmentationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config. |

### `GoogleCloudDatalabelingV1alpha1LabelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `createTime` | string (google-datetime) | Output only. Timestamp when labeling request was created. |
| `dataset` | string | Output only. The name of dataset to be labeled. "projects/\*/datasets/\*" |
| `imageBoundingBoxDetails` | GoogleCloudDatalabelingV1alpha1LabelImageBoundingBoxOperationMetadata | Details of label image bounding box operation. |
| `imageBoundingPolyDetails` | GoogleCloudDatalabelingV1alpha1LabelImageBoundingPolyOperationMetadata | Details of label image bounding poly operation. |
| `imageClassificationDetails` | GoogleCloudDatalabelingV1alpha1LabelImageClassificationOperationMetadata | Details of label image classification operation. |
| `imageOrientedBoundingBoxDetails` | GoogleCloudDatalabelingV1alpha1LabelImageOrientedBoundingBoxOperationMetadata | Details of label image oriented bounding box operation. |
| `imagePolylineDetails` | GoogleCloudDatalabelingV1alpha1LabelImagePolylineOperationMetadata | Details of label image polyline operation. |
| `imageSegmentationDetails` | GoogleCloudDatalabelingV1alpha1LabelImageSegmentationOperationMetadata | Details of label image segmentation operation. |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |
| `progressPercent` | integer (int32) | Output only. Progress of label operation. Range: \[0, 100\]. |
| `textClassificationDetails` | GoogleCloudDatalabelingV1alpha1LabelTextClassificationOperationMetadata | Details of label text classification operation. |
| `textEntityExtractionDetails` | GoogleCloudDatalabelingV1alpha1LabelTextEntityExtractionOperationMetadata | Details of label text entity extraction operation. |
| `videoClassificationDetails` | GoogleCloudDatalabelingV1alpha1LabelVideoClassificationOperationMetadata | Details of label video classification operation. |
| `videoEventDetails` | GoogleCloudDatalabelingV1alpha1LabelVideoEventOperationMetadata | Details of label video event operation. |
| `videoObjectDetectionDetails` | GoogleCloudDatalabelingV1alpha1LabelVideoObjectDetectionOperationMetadata | Details of label video object detection operation. |
| `videoObjectTrackingDetails` | GoogleCloudDatalabelingV1alpha1LabelVideoObjectTrackingOperationMetadata | Details of label video object tracking operation. |

### `GoogleCloudDatalabelingV1alpha1LabelStats` fields

| Field | Type | Description |
|---|---|---|
| `exampleCount` | `map<string, string (int64)>` | Map of each annotation spec's example count. Key is the annotation spec name and value is the number of examples for that annotation spec. If the annotated dataset does not have annotation spec, the map will return a pair where the key is empty string and value is the total number of annotations. |

### `GoogleCloudDatalabelingV1alpha1LabelTextClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1alpha1LabelTextEntityExtractionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1alpha1LabelVideoClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1alpha1LabelVideoEventOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1alpha1LabelVideoObjectDetectionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1alpha1LabelVideoObjectTrackingOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1alpha1OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudDatalabelingV1alpha1GcsDestination | Output to a file in Cloud Storage. Should be used for labeling output other than image segmentation. |
| `gcsFolderDestination` | GoogleCloudDatalabelingV1alpha1GcsFolderDestination | Output to a folder in Cloud Storage. Should be used for image segmentation or document de-identification labeling outputs. |

### `GoogleCloudDatalabelingV1beta1AnnotatedDataset` fields

| Field | Type | Description |
|---|---|---|
| `annotationSource` | string enum | Output only. Source of the annotation. Values: `ANNOTATION_SOURCE_UNSPECIFIED`, `OPERATOR`. |
| `annotationType` | string enum | Output only. Type of the annotation. It is specified when starting labeling task. Values: `ANNOTATION_TYPE_UNSPECIFIED`, `IMAGE_CLASSIFICATION_ANNOTATION`, `IMAGE_BOUNDING_BOX_ANNOTATION`, `IMAGE_ORIENTED_BOUNDING_BOX_ANNOTATION`, `IMAGE_BOUNDING_POLY_ANNOTATION`, `IMAGE_POLYLINE_ANNOTATION`, `IMAGE_SEGMENTATION_ANNOTATION`, `VIDEO_SHOTS_CLASSIFICATION_ANNOTATION`, `VIDEO_OBJECT_TRACKING_ANNOTATION`, `VIDEO_OBJECT_DETECTION_ANNOTATION`, `VIDEO_EVENT_ANNOTATION`, `TEXT_CLASSIFICATION_ANNOTATION`, `TEXT_ENTITY_EXTRACTION_ANNOTATION`, `GENERAL_CLASSIFICATION_ANNOTATION`. |
| `blockingResources` | `array<string>` | Output only. The names of any related resources that are blocking changes to the annotated dataset. |
| `completedExampleCount` | string (int64) | Output only. Number of examples that have annotation in the annotated dataset. |
| `createTime` | string (google-datetime) | Output only. Time the AnnotatedDataset was created. |
| `description` | string | Output only. The description of the AnnotatedDataset. It is specified in HumanAnnotationConfig when user starts a labeling task. Maximum of 10000 characters. |
| `displayName` | string | Output only. The display name of the AnnotatedDataset. It is specified in HumanAnnotationConfig when user starts a labeling task. Maximum of 64 characters. |
| `exampleCount` | string (int64) | Output only. Number of examples in the annotated dataset. |
| `labelStats` | GoogleCloudDatalabelingV1beta1LabelStats | Output only. Per label statistics. |
| `metadata` | GoogleCloudDatalabelingV1beta1AnnotatedDatasetMetadata | Output only. Additional information about AnnotatedDataset. |
| `name` | string | Output only. AnnotatedDataset resource name in format of: projects/{project_id}/datasets/{dataset_id}/annotatedDatasets/ {annotated_dataset_id} |

### `GoogleCloudDatalabelingV1beta1AnnotatedDatasetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `boundingPolyConfig` | GoogleCloudDatalabelingV1beta1BoundingPolyConfig | Configuration for image bounding box and bounding poly task. |
| `eventConfig` | GoogleCloudDatalabelingV1beta1EventConfig | Configuration for video event labeling task. |
| `humanAnnotationConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | HumanAnnotationConfig used when requesting the human labeling task for this AnnotatedDataset. |
| `imageClassificationConfig` | GoogleCloudDatalabelingV1beta1ImageClassificationConfig | Configuration for image classification task. |
| `objectDetectionConfig` | GoogleCloudDatalabelingV1beta1ObjectDetectionConfig | Configuration for video object detection task. |
| `objectTrackingConfig` | GoogleCloudDatalabelingV1beta1ObjectTrackingConfig | Configuration for video object tracking task. |
| `polylineConfig` | GoogleCloudDatalabelingV1beta1PolylineConfig | Configuration for image polyline task. |
| `segmentationConfig` | GoogleCloudDatalabelingV1beta1SegmentationConfig | Configuration for image segmentation task. |
| `textClassificationConfig` | GoogleCloudDatalabelingV1beta1TextClassificationConfig | Configuration for text classification task. |
| `textEntityExtractionConfig` | GoogleCloudDatalabelingV1beta1TextEntityExtractionConfig | Configuration for text entity extraction task. |
| `videoClassificationConfig` | GoogleCloudDatalabelingV1beta1VideoClassificationConfig | Configuration for video classification task. |

### `GoogleCloudDatalabelingV1beta1Annotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationMetadata` | GoogleCloudDatalabelingV1beta1AnnotationMetadata | Output only. Annotation metadata, including information like votes for labels. |
| `annotationSentiment` | string enum | Output only. Sentiment for this annotation. Values: `ANNOTATION_SENTIMENT_UNSPECIFIED`, `NEGATIVE`, `POSITIVE`. |
| `annotationSource` | string enum | Output only. The source of the annotation. Values: `ANNOTATION_SOURCE_UNSPECIFIED`, `OPERATOR`. |
| `annotationValue` | GoogleCloudDatalabelingV1beta1AnnotationValue | Output only. This is the actual annotation value, e.g classification, bounding box values are stored here. |
| `name` | string | Output only. Unique name of this annotation, format is: projects/{project_id}/datasets/{dataset_id}/annotatedDatasets/{annotated_dataset}/examples/{example_id}/annotations/{annotation_id} |

### `GoogleCloudDatalabelingV1beta1AnnotationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `operatorMetadata` | GoogleCloudDatalabelingV1beta1OperatorMetadata | Metadata related to human labeling. |

### `GoogleCloudDatalabelingV1beta1AnnotationSpec` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. User-provided description of the annotation specification. The description can be up to 10,000 characters long. |
| `displayName` | string | Required. The display name of the AnnotationSpec. Maximum of 64 characters. |
| `index` | integer (int32) | Output only. This is the integer index of the AnnotationSpec. The index for the whole AnnotationSpecSet is sequential starting from 0. For example, an AnnotationSpecSet with classes `dog` and `cat`, might contain one AnnotationSpec with `{ display_name: "dog", index: 0 }` and one AnnotationSpec with `{ display_name: "cat", index: 1 }`. This is especially useful for model training as it encodes the string labels into numeric values. |

### `GoogleCloudDatalabelingV1beta1AnnotationSpecSet` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecs` | `array<GoogleCloudDatalabelingV1beta1AnnotationSpec>` | Required. The array of AnnotationSpecs that you define when you create the AnnotationSpecSet. These are the possible labels for the labeling task. |
| `blockingResources` | `array<string>` | Output only. The names of any related resources that are blocking changes to the annotation spec set. |
| `description` | string | Optional. User-provided description of the annotation specification set. The description can be up to 10,000 characters long. |
| `displayName` | string | Required. The display name for AnnotationSpecSet that you define when you create it. Maximum of 64 characters. |
| `name` | string | Output only. The AnnotationSpecSet resource name in the following format: "projects/{project_id}/annotationSpecSets/{annotation_spec_set_id}" |

### `GoogleCloudDatalabelingV1beta1AnnotationSpecSetConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowMultiLabel` | boolean | Optional. If allow_multi_label is true, contributors are able to choose multiple labels from one annotation spec set. |
| `annotationSpecSet` | string | Required. Annotation spec set resource name. |

### `GoogleCloudDatalabelingV1beta1AnnotationValue` fields

| Field | Type | Description |
|---|---|---|
| `imageBoundingPolyAnnotation` | GoogleCloudDatalabelingV1beta1ImageBoundingPolyAnnotation | Annotation value for image bounding box, oriented bounding box and polygon cases. |
| `imageClassificationAnnotation` | GoogleCloudDatalabelingV1beta1ImageClassificationAnnotation | Annotation value for image classification case. |
| `imagePolylineAnnotation` | GoogleCloudDatalabelingV1beta1ImagePolylineAnnotation | Annotation value for image polyline cases. Polyline here is different from BoundingPoly. It is formed by line segments connected to each other but not closed form(Bounding Poly). The line segments can cross each other. |
| `imageSegmentationAnnotation` | GoogleCloudDatalabelingV1beta1ImageSegmentationAnnotation | Annotation value for image segmentation. |
| `textClassificationAnnotation` | GoogleCloudDatalabelingV1beta1TextClassificationAnnotation | Annotation value for text classification case. |
| `textEntityExtractionAnnotation` | GoogleCloudDatalabelingV1beta1TextEntityExtractionAnnotation | Annotation value for text entity extraction case. |
| `videoClassificationAnnotation` | GoogleCloudDatalabelingV1beta1VideoClassificationAnnotation | Annotation value for video classification case. |
| `videoEventAnnotation` | GoogleCloudDatalabelingV1beta1VideoEventAnnotation | Annotation value for video event case. |
| `videoObjectTrackingAnnotation` | GoogleCloudDatalabelingV1beta1VideoObjectTrackingAnnotation | Annotation value for video object detection and tracking case. |

### `GoogleCloudDatalabelingV1beta1Attempt` fields

| Field | Type | Description |
|---|---|---|
| `attemptTime` | string (google-datetime) | — |
| `partialFailures` | `array<GoogleRpcStatus>` | Details of errors that occurred. |

### `GoogleCloudDatalabelingV1beta1BigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `inputUri` | string | Required. BigQuery URI to a table, up to 2,000 characters long. If you specify the URI of a table that does not exist, Data Labeling Service creates a table at the URI with the correct schema when you create your EvaluationJob. If you specify the URI of a table that already exists, it must have the correct schema. Provide the table URI in the following format: "bq://{your_project_id}/ {your_dataset_name}/{your_table_name}" Learn more. |

### `GoogleCloudDatalabelingV1beta1BoundingBoxEvaluationOptions` fields

| Field | Type | Description |
|---|---|---|
| `iouThreshold` | number (float) | Minimum intersection-over-union (IOU) required for 2 bounding boxes to be considered a match. This must be a number between 0 and 1. |

### `GoogleCloudDatalabelingV1beta1BoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `vertices` | `array<GoogleCloudDatalabelingV1beta1Vertex>` | The bounding polygon vertices. |

### `GoogleCloudDatalabelingV1beta1BoundingPolyConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecSet` | string | Required. Annotation spec set resource name. |
| `instructionMessage` | string | Optional. Instruction message showed on contributors UI. |

### `GoogleCloudDatalabelingV1beta1ClassificationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `isMultiLabel` | boolean | Whether the classification task is multi-label or not. |

### `GoogleCloudDatalabelingV1beta1ClassificationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confusionMatrix` | GoogleCloudDatalabelingV1beta1ConfusionMatrix | Confusion matrix of predicted labels vs. ground truth labels. |
| `prCurve` | GoogleCloudDatalabelingV1beta1PrCurve | Precision-recall curve based on ground truth labels, predicted labels, and scores for the predicted labels. |

### `GoogleCloudDatalabelingV1beta1ConfidenceMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | Threshold used for this entry. For classification tasks, this is a classification threshold: a predicted label is categorized as positive or negative (in the context of this point on the PR curve) based on whether the label's score meets this threshold. For image object detection (bounding box) tasks, this is the intersection-over-union (IOU) threshold for the context of this point on the PR curve. |
| `f1Score` | number (float) | Harmonic mean of recall and precision. |
| `f1ScoreAt1` | number (float) | The harmonic mean of recall_at1 and precision_at1. |
| `f1ScoreAt5` | number (float) | The harmonic mean of recall_at5 and precision_at5. |
| `precision` | number (float) | Precision value. |
| `precisionAt1` | number (float) | Precision value for entries with label that has highest score. |
| `precisionAt5` | number (float) | Precision value for entries with label that has highest 5 scores. |
| `recall` | number (float) | Recall value. |
| `recallAt1` | number (float) | Recall value for entries with label that has highest score. |
| `recallAt5` | number (float) | Recall value for entries with label that has highest 5 scores. |

### `GoogleCloudDatalabelingV1beta1ConfusionMatrix` fields

| Field | Type | Description |
|---|---|---|
| `row` | `array<GoogleCloudDatalabelingV1beta1Row>` | — |

### `GoogleCloudDatalabelingV1beta1ConfusionMatrixEntry` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpec` | GoogleCloudDatalabelingV1beta1AnnotationSpec | The annotation spec of a predicted label. |
| `itemCount` | integer (int32) | Number of items predicted to have this label. (The ground truth label for these items is the `Row.annotationSpec` of this entry's parent.) |

### `GoogleCloudDatalabelingV1beta1CreateAnnotationSpecSetRequest` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecSet` | GoogleCloudDatalabelingV1beta1AnnotationSpecSet | Required. Annotation spec set to create. Annotation specs must be included. Only one annotation spec will be accepted for annotation specs with same display_name. |

### `GoogleCloudDatalabelingV1beta1CreateDatasetRequest` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | GoogleCloudDatalabelingV1beta1Dataset | Required. The dataset to be created. |

### `GoogleCloudDatalabelingV1beta1CreateEvaluationJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `job` | GoogleCloudDatalabelingV1beta1EvaluationJob | Required. The evaluation job to create. |

### `GoogleCloudDatalabelingV1beta1CreateInstructionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Timestamp when create instruction request was created. |
| `instruction` | string | The name of the created Instruction. projects/{project_id}/instructions/{instruction_id} |
| `partialFailures` | `array<GoogleRpcStatus>` | Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1beta1CreateInstructionRequest` fields

| Field | Type | Description |
|---|---|---|
| `instruction` | GoogleCloudDatalabelingV1beta1Instruction | Required. Instruction of how to perform the labeling task. |

### `GoogleCloudDatalabelingV1beta1CsvInstruction` fields

| Field | Type | Description |
|---|---|---|
| `gcsFileUri` | string | CSV file for the instruction. Only gcs path is allowed. |

### `GoogleCloudDatalabelingV1beta1DataItem` fields

| Field | Type | Description |
|---|---|---|
| `imagePayload` | GoogleCloudDatalabelingV1beta1ImagePayload | The image payload, a container of the image bytes/uri. |
| `name` | string | Output only. Name of the data item, in format of: projects/{project_id}/datasets/{dataset_id}/dataItems/{data_item_id} |
| `textPayload` | GoogleCloudDatalabelingV1beta1TextPayload | The text payload, a container of text content. |
| `videoPayload` | GoogleCloudDatalabelingV1beta1VideoPayload | The video payload, a container of the video uri. |

### `GoogleCloudDatalabelingV1beta1Dataset` fields

| Field | Type | Description |
|---|---|---|
| `blockingResources` | `array<string>` | Output only. The names of any related resources that are blocking changes to the dataset. |
| `createTime` | string (google-datetime) | Output only. Time the dataset is created. |
| `dataItemCount` | string (int64) | Output only. The number of data items in the dataset. |
| `description` | string | Optional. User-provided description of the annotation specification set. The description can be up to 10000 characters long. |
| `displayName` | string | Required. The display name of the dataset. Maximum of 64 characters. |
| `inputConfigs` | `array<GoogleCloudDatalabelingV1beta1InputConfig>` | Output only. This is populated with the original input configs where ImportData is called. It is available only after the clients import data to this dataset. |
| `lastMigrateTime` | string (google-datetime) | Last time that the Dataset is migrated to AI Platform V2. If any of the AnnotatedDataset is migrated, the last_migration_time in Dataset is also updated. |
| `name` | string | Output only. Dataset resource name, format is: projects/{project_id}/datasets/{dataset_id} |

### `GoogleCloudDatalabelingV1beta1Evaluation` fields

| Field | Type | Description |
|---|---|---|
| `annotationType` | string enum | Output only. Type of task that the model version being evaluated performs, as defined in the evaluationJobConfig.inputConfig.annotationType field of the evaluation job that created this evaluation. Values: `ANNOTATION_TYPE_UNSPECIFIED`, `IMAGE_CLASSIFICATION_ANNOTATION`, `IMAGE_BOUNDING_BOX_ANNOTATION`, `IMAGE_ORIENTED_BOUNDING_BOX_ANNOTATION`, `IMAGE_BOUNDING_POLY_ANNOTATION`, `IMAGE_POLYLINE_ANNOTATION`, `IMAGE_SEGMENTATION_ANNOTATION`, `VIDEO_SHOTS_CLASSIFICATION_ANNOTATION`, `VIDEO_OBJECT_TRACKING_ANNOTATION`, `VIDEO_OBJECT_DETECTION_ANNOTATION`, `VIDEO_EVENT_ANNOTATION`, `TEXT_CLASSIFICATION_ANNOTATION`, `TEXT_ENTITY_EXTRACTION_ANNOTATION`, `GENERAL_CLASSIFICATION_ANNOTATION`. |
| `config` | GoogleCloudDatalabelingV1beta1EvaluationConfig | Output only. Options used in the evaluation job that created this evaluation. |
| `createTime` | string (google-datetime) | Output only. Timestamp for when this evaluation was created. |
| `evaluatedItemCount` | string (int64) | Output only. The number of items in the ground truth dataset that were used for this evaluation. Only populated when the evaulation is for certain AnnotationTypes. |
| `evaluationJobRunTime` | string (google-datetime) | Output only. Timestamp for when the evaluation job that created this evaluation ran. |
| `evaluationMetrics` | GoogleCloudDatalabelingV1beta1EvaluationMetrics | Output only. Metrics comparing predictions to ground truth labels. |
| `name` | string | Output only. Resource name of an evaluation. The name has the following format: "projects/{project_id}/datasets/{dataset_id}/evaluations/ {evaluation_id}' |

### `GoogleCloudDatalabelingV1beta1EvaluationConfig` fields

| Field | Type | Description |
|---|---|---|
| `boundingBoxEvaluationOptions` | GoogleCloudDatalabelingV1beta1BoundingBoxEvaluationOptions | Only specify this field if the related model performs image object detection (`IMAGE_BOUNDING_BOX_ANNOTATION`). Describes how to evaluate bounding boxes. |

### `GoogleCloudDatalabelingV1beta1EvaluationJob` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecSet` | string | Required. Name of the AnnotationSpecSet describing all the labels that your machine learning model outputs. You must create this resource before you create an evaluation job and provide its name in the following format: "projects/{project_id}/annotationSpecSets/{annotation_spec_set_id}" |
| `attempts` | `array<GoogleCloudDatalabelingV1beta1Attempt>` | Output only. Every time the evaluation job runs and an error occurs, the failed attempt is appended to this array. |
| `createTime` | string (google-datetime) | Output only. Timestamp of when this evaluation job was created. |
| `description` | string | Required. Description of the job. The description can be up to 25,000 characters long. |
| `evaluationJobConfig` | GoogleCloudDatalabelingV1beta1EvaluationJobConfig | Required. Configuration details for the evaluation job. |
| `labelMissingGroundTruth` | boolean | Required. Whether you want Data Labeling Service to provide ground truth labels for prediction input. If you want the service to assign human labelers to annotate your data, set this to `true`. If you want to provide your own ground truth labels in the evaluation job's BigQuery table, set this to `false`. |
| `modelVersion` | string | Required. The AI Platform Prediction model version to be evaluated. Prediction input and output is sampled from this model version. When creating an evaluation job, specify the model version in the following format: "projects/{project_id}/models/{model_name}/versions/{version_name}" There can only be one evaluation job per model version. |
| `name` | string | Output only. After you create a job, Data Labeling Service assigns a name to the job with the following format: "projects/{project_id}/evaluationJobs/ {evaluation_job_id}" |
| `schedule` | string | Required. Describes the interval at which the job runs. This interval must be at least 1 day, and it is rounded to the nearest day. For example, if you specify a 50-hour interval, the job runs every 2 days. You can provide the schedule in crontab format or in an English-like format. Regardless of what you specify, the job will run at 10:00 AM UTC. Only the interval from this schedule is used, not the specific time of day. |
| `state` | string enum | Output only. Describes the current state of the job. Values: `STATE_UNSPECIFIED`, `SCHEDULED`, `RUNNING`, `PAUSED`, `STOPPED`. |

### `GoogleCloudDatalabelingV1beta1EvaluationJobAlertConfig` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Required. An email address to send alerts to. |
| `minAcceptableMeanAveragePrecision` | number (double) | Required. A number between 0 and 1 that describes a minimum mean average precision threshold. When the evaluation job runs, if it calculates that your model version's predictions from the recent interval have meanAveragePrecision below this threshold, then it sends an alert to your specified email. |

### `GoogleCloudDatalabelingV1beta1EvaluationJobConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryImportKeys` | `map<string, string>` | Required. Prediction keys that tell Data Labeling Service where to find the data for evaluation in your BigQuery table. When the service samples prediction input and output from your model version and saves it to BigQuery, the data gets stored as JSON strings in the BigQuery table. These keys tell Data Labeling Service how to parse the JSON. You can provide the following entries in this field: \* `data_json_key`: the data key for prediction input. You must provide either this key or `reference_json_key`. \* `reference_json_key`: the data reference key for prediction input. You must provide either this key or `data_json_key`. \* `label_json_key`: the label key for prediction output. Required. \* `label_score_json_key`: the score key for prediction output. Required. \* `bounding_box_json_key`: the bounding box key for prediction output. Required if your model version perform image object detection. Learn how to configure prediction keys. |
| `boundingPolyConfig` | GoogleCloudDatalabelingV1beta1BoundingPolyConfig | Specify this field if your model version performs image object detection (bounding box detection). `annotationSpecSet` in this configuration must match EvaluationJob.annotationSpecSet. |
| `evaluationConfig` | GoogleCloudDatalabelingV1beta1EvaluationConfig | Required. Details for calculating evaluation metrics and creating Evaulations. If your model version performs image object detection, you must specify the `boundingBoxEvaluationOptions` field within this configuration. Otherwise, provide an empty object for this configuration. |
| `evaluationJobAlertConfig` | GoogleCloudDatalabelingV1beta1EvaluationJobAlertConfig | Optional. Configuration details for evaluation job alerts. Specify this field if you want to receive email alerts if the evaluation job finds that your predictions have low mean average precision during a run. |
| `exampleCount` | integer (int32) | Required. The maximum number of predictions to sample and save to BigQuery during each evaluation interval. This limit overrides `example_sample_percentage`: even if the service has not sampled enough predictions to fulfill `example_sample_perecentage` during an interval, it stops sampling predictions when it meets this limit. |
| `exampleSamplePercentage` | number (double) | Required. Fraction of predictions to sample and save to BigQuery during each evaluation interval. For example, 0.1 means 10% of predictions served by your model version get saved to BigQuery. |
| `humanAnnotationConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Optional. Details for human annotation of your data. If you set labelMissingGroundTruth to `true` for this evaluation job, then you must specify this field. If you plan to provide your own ground truth labels, then omit this field. Note that you must create an Instruction resource before you can specify this field. Provide the name of the instruction resource in the `instruction` field within this configuration. |
| `imageClassificationConfig` | GoogleCloudDatalabelingV1beta1ImageClassificationConfig | Specify this field if your model version performs image classification or general classification. `annotationSpecSet` in this configuration must match EvaluationJob.annotationSpecSet. `allowMultiLabel` in this configuration must match `classificationMetadata.isMultiLabel` in input_config. |
| `inputConfig` | GoogleCloudDatalabelingV1beta1InputConfig | Rquired. Details for the sampled prediction input. Within this configuration, there are requirements for several fields: \* `dataType` must be one of `IMAGE`, `TEXT`, or `GENERAL_DATA`. \* `annotationType` must be one of `IMAGE_CLASSIFICATION_ANNOTATION`, `TEXT_CLASSIFICATION_ANNOTATION`, `GENERAL_CLASSIFICATION_ANNOTATION`, or `IMAGE_BOUNDING_BOX_ANNOTATION` (image object detection). \* If your machine learning model performs classification, you must specify `classificationMetadata.isMultiLabel`. \* You must specify `bigquerySource` (not `gcsSource`). |
| `textClassificationConfig` | GoogleCloudDatalabelingV1beta1TextClassificationConfig | Specify this field if your model version performs text classification. `annotationSpecSet` in this configuration must match EvaluationJob.annotationSpecSet. `allowMultiLabel` in this configuration must match `classificationMetadata.isMultiLabel` in input_config. |

### `GoogleCloudDatalabelingV1beta1EvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `classificationMetrics` | GoogleCloudDatalabelingV1beta1ClassificationMetrics | — |
| `objectDetectionMetrics` | GoogleCloudDatalabelingV1beta1ObjectDetectionMetrics | — |

### `GoogleCloudDatalabelingV1beta1EventConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecSets` | `array<string>` | Required. The list of annotation spec set resource name. Similar to video classification, we support selecting event from multiple AnnotationSpecSet at the same time. |
| `clipLength` | integer (int32) | Videos will be cut to smaller clips to make it easier for labelers to work on. Users can configure is field in seconds, if not set, default value is 60s. |
| `overlapLength` | integer (int32) | The overlap length between different video clips. Users can configure is field in seconds, if not set, default value is 1s. |

### `GoogleCloudDatalabelingV1beta1Example` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `array<GoogleCloudDatalabelingV1beta1Annotation>` | Output only. Annotations for the piece of data in Example. One piece of data can have multiple annotations. |
| `imagePayload` | GoogleCloudDatalabelingV1beta1ImagePayload | The image payload, a container of the image bytes/uri. |
| `name` | string | Output only. Name of the example, in format of: projects/{project_id}/datasets/{dataset_id}/annotatedDatasets/ {annotated_dataset_id}/examples/{example_id} |
| `textPayload` | GoogleCloudDatalabelingV1beta1TextPayload | The text payload, a container of the text content. |
| `videoPayload` | GoogleCloudDatalabelingV1beta1VideoPayload | The video payload, a container of the video uri. |

### `GoogleCloudDatalabelingV1beta1ExampleComparison` fields

| Field | Type | Description |
|---|---|---|
| `groundTruthExample` | GoogleCloudDatalabelingV1beta1Example | The ground truth output for the input. |
| `modelCreatedExamples` | `array<GoogleCloudDatalabelingV1beta1Example>` | Predictions by the model for the input. |

### `GoogleCloudDatalabelingV1beta1ExportDataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `createTime` | string (google-datetime) | Output only. Timestamp when export dataset request was created. |
| `dataset` | string | Output only. The name of dataset to be exported. "projects/\*/datasets/\*" |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1beta1ExportDataOperationResponse` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `dataset` | string | Ouptut only. The name of dataset. "projects/\*/datasets/\*" |
| `exportCount` | integer (int32) | Output only. Number of examples exported successfully. |
| `labelStats` | GoogleCloudDatalabelingV1beta1LabelStats | Output only. Statistic infos of labels in the exported dataset. |
| `outputConfig` | GoogleCloudDatalabelingV1beta1OutputConfig | Output only. output_config in the ExportData request. |
| `totalCount` | integer (int32) | Output only. Total number of examples requested to export |

### `GoogleCloudDatalabelingV1beta1ExportDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Required. Annotated dataset resource name. DataItem in Dataset and their annotations in specified annotated dataset will be exported. It's in format of projects/{project_id}/datasets/{dataset_id}/annotatedDatasets/ {annotated_dataset_id} |
| `filter` | string | Optional. Filter is not supported at this moment. |
| `outputConfig` | GoogleCloudDatalabelingV1beta1OutputConfig | Required. Specify the output destination. |
| `userEmailAddress` | string | Email of the user who started the export task and should be notified by email. If empty no notification will be sent. |

### `GoogleCloudDatalabelingV1beta1FeedbackMessage` fields

| Field | Type | Description |
|---|---|---|
| `body` | string | String content of the feedback. Maximum of 10000 characters. |
| `createTime` | string (google-datetime) | Create time. |
| `image` | string (byte) | The image storing this feedback if the feedback is an image representing operator's comments. |
| `name` | string | Name of the feedback message in a feedback thread. Format: 'project/{project_id}/datasets/{dataset_id}/annotatedDatasets/{annotated_dataset_id}/feedbackThreads/{feedback_thread_id}/feedbackMessage/{feedback_message_id}' |
| `operatorFeedbackMetadata` | GoogleCloudDatalabelingV1beta1OperatorFeedbackMetadata | — |
| `requesterFeedbackMetadata` | GoogleCloudDatalabelingV1beta1RequesterFeedbackMetadata | — |

### `GoogleCloudDatalabelingV1beta1FeedbackThread` fields

| Field | Type | Description |
|---|---|---|
| `feedbackThreadMetadata` | GoogleCloudDatalabelingV1beta1FeedbackThreadMetadata | Metadata regarding the feedback thread. |
| `name` | string | Name of the feedback thread. Format: 'project/{project_id}/datasets/{dataset_id}/annotatedDatasets/{annotated_dataset_id}/feedbackThreads/{feedback_thread_id}' |

### `GoogleCloudDatalabelingV1beta1FeedbackThreadMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | When the thread is created |
| `lastUpdateTime` | string (google-datetime) | When the thread is last updated. |
| `status` | string enum | — Values: `FEEDBACK_THREAD_STATUS_UNSPECIFIED`, `NEW`, `REPLIED`. |
| `thumbnail` | string (byte) | An image thumbnail of this thread. |

### `GoogleCloudDatalabelingV1beta1GcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | Required. The format of the gcs destination. Only "text/csv" and "application/json" are supported. |
| `outputUri` | string | Required. The output uri of destination file. |

### `GoogleCloudDatalabelingV1beta1GcsFolderDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputFolderUri` | string | Required. Cloud Storage directory to export data to. |

### `GoogleCloudDatalabelingV1beta1GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `inputUri` | string | Required. The input URI of source file. This must be a Cloud Storage path (`gs://...`). |
| `mimeType` | string | Required. The format of the source file. Only "text/csv" is supported. |

### `GoogleCloudDatalabelingV1beta1HumanAnnotationConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDatasetDescription` | string | Optional. A human-readable description for AnnotatedDataset. The description can be up to 10000 characters long. |
| `annotatedDatasetDisplayName` | string | Required. A human-readable name for AnnotatedDataset defined by users. Maximum of 64 characters . |
| `contributorEmails` | `array<string>` | Optional. If you want your own labeling contributors to manage and work on this labeling request, you can set these contributors here. We will give them access to the question types in crowdcompute. Note that these emails must be registered in crowdcompute worker UI: https://crowd-compute.appspot.com/ |
| `instruction` | string | Required. Instruction resource name. |
| `labelGroup` | string | Optional. A human-readable label used to logically group labeling tasks. This string must match the regular expression `[a-zA-Z\\d_-]{0,128}`. |
| `languageCode` | string | Optional. The Language of this question, as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). Default value is en-US. Only need to set this when task is language related. For example, French text classification. |
| `questionDuration` | string (google-duration) | Optional. Maximum duration for contributors to answer a question. Maximum is 3600 seconds. Default is 3600 seconds. |
| `replicaCount` | integer (int32) | Optional. Replication of questions. Each question will be sent to up to this number of contributors to label. Aggregated answers will be returned. Default is set to 1. For image related labeling, valid values are 1, 3, 5. |
| `userEmailAddress` | string | Email of the user who started the labeling task and should be notified by email. If empty no notification will be sent. |

### `GoogleCloudDatalabelingV1beta1ImageBoundingPolyAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpec` | GoogleCloudDatalabelingV1beta1AnnotationSpec | Label of object in this bounding polygon. |
| `boundingPoly` | GoogleCloudDatalabelingV1beta1BoundingPoly | — |
| `normalizedBoundingPoly` | GoogleCloudDatalabelingV1beta1NormalizedBoundingPoly | — |

### `GoogleCloudDatalabelingV1beta1ImageClassificationAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpec` | GoogleCloudDatalabelingV1beta1AnnotationSpec | Label of image. |

### `GoogleCloudDatalabelingV1beta1ImageClassificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowMultiLabel` | boolean | Optional. If allow_multi_label is true, contributors are able to choose multiple labels for one image. |
| `annotationSpecSet` | string | Required. Annotation spec set resource name. |
| `answerAggregationType` | string enum | Optional. The type of how to aggregate answers. Values: `STRING_AGGREGATION_TYPE_UNSPECIFIED`, `MAJORITY_VOTE`, `UNANIMOUS_VOTE`, `NO_AGGREGATION`. |

### `GoogleCloudDatalabelingV1beta1ImagePayload` fields

| Field | Type | Description |
|---|---|---|
| `imageThumbnail` | string (byte) | A byte string of a thumbnail image. |
| `imageUri` | string | Image uri from the user bucket. |
| `mimeType` | string | Image format. |
| `signedUri` | string | Signed uri of the image file in the service bucket. |

### `GoogleCloudDatalabelingV1beta1ImagePolylineAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpec` | GoogleCloudDatalabelingV1beta1AnnotationSpec | Label of this polyline. |
| `normalizedPolyline` | GoogleCloudDatalabelingV1beta1NormalizedPolyline | — |
| `polyline` | GoogleCloudDatalabelingV1beta1Polyline | — |

### `GoogleCloudDatalabelingV1beta1ImageSegmentationAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationColors` | `map<string, GoogleCloudDatalabelingV1beta1AnnotationSpec>` | The mapping between rgb color and annotation spec. The key is the rgb color represented in format of rgb(0, 0, 0). The value is the AnnotationSpec. |
| `imageBytes` | string (byte) | A byte string of a full image's color map. |
| `mimeType` | string | Image format. |

### `GoogleCloudDatalabelingV1beta1ImportDataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when import dataset request was created. |
| `dataset` | string | Output only. The name of imported dataset. "projects/\*/datasets/\*" |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1beta1ImportDataOperationResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Ouptut only. The name of imported dataset. |
| `importCount` | integer (int32) | Output only. Number of examples imported successfully. |
| `totalCount` | integer (int32) | Output only. Total number of examples requested to import |

### `GoogleCloudDatalabelingV1beta1ImportDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputConfig` | GoogleCloudDatalabelingV1beta1InputConfig | Required. Specify the input source of the data. |
| `userEmailAddress` | string | Email of the user who started the import task and should be notified by email. If empty no notification will be sent. |

### `GoogleCloudDatalabelingV1beta1InputConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationType` | string enum | Optional. The type of annotation to be performed on this data. You must specify this field if you are using this InputConfig in an EvaluationJob. Values: `ANNOTATION_TYPE_UNSPECIFIED`, `IMAGE_CLASSIFICATION_ANNOTATION`, `IMAGE_BOUNDING_BOX_ANNOTATION`, `IMAGE_ORIENTED_BOUNDING_BOX_ANNOTATION`, `IMAGE_BOUNDING_POLY_ANNOTATION`, `IMAGE_POLYLINE_ANNOTATION`, `IMAGE_SEGMENTATION_ANNOTATION`, `VIDEO_SHOTS_CLASSIFICATION_ANNOTATION`, `VIDEO_OBJECT_TRACKING_ANNOTATION`, `VIDEO_OBJECT_DETECTION_ANNOTATION`, `VIDEO_EVENT_ANNOTATION`, `TEXT_CLASSIFICATION_ANNOTATION`, `TEXT_ENTITY_EXTRACTION_ANNOTATION`, `GENERAL_CLASSIFICATION_ANNOTATION`. |
| `bigquerySource` | GoogleCloudDatalabelingV1beta1BigQuerySource | Source located in BigQuery. You must specify this field if you are using this InputConfig in an EvaluationJob. |
| `classificationMetadata` | GoogleCloudDatalabelingV1beta1ClassificationMetadata | Optional. Metadata about annotations for the input. You must specify this field if you are using this InputConfig in an EvaluationJob for a model version that performs classification. |
| `dataType` | string enum | Required. Data type must be specifed when user tries to import data. Values: `DATA_TYPE_UNSPECIFIED`, `IMAGE`, `VIDEO`, `TEXT`, `GENERAL_DATA`. |
| `gcsSource` | GoogleCloudDatalabelingV1beta1GcsSource | Source located in Cloud Storage. |
| `textMetadata` | GoogleCloudDatalabelingV1beta1TextMetadata | Required for text import, as language code must be specified. |

### `GoogleCloudDatalabelingV1beta1Instruction` fields

| Field | Type | Description |
|---|---|---|
| `blockingResources` | `array<string>` | Output only. The names of any related resources that are blocking changes to the instruction. |
| `createTime` | string (google-datetime) | Output only. Creation time of instruction. |
| `csvInstruction` | GoogleCloudDatalabelingV1beta1CsvInstruction | Deprecated: this instruction format is not supported any more. Instruction from a CSV file, such as for classification task. The CSV file should have exact two columns, in the following format: \* The first column is labeled data, such as an image reference, text. \* The second column is comma separated labels associated with data. |
| `dataType` | string enum | Required. The data type of this instruction. Values: `DATA_TYPE_UNSPECIFIED`, `IMAGE`, `VIDEO`, `TEXT`, `GENERAL_DATA`. |
| `description` | string | Optional. User-provided description of the instruction. The description can be up to 10000 characters long. |
| `displayName` | string | Required. The display name of the instruction. Maximum of 64 characters. |
| `name` | string | Output only. Instruction resource name, format: projects/{project_id}/instructions/{instruction_id} |
| `pdfInstruction` | GoogleCloudDatalabelingV1beta1PdfInstruction | Instruction from a PDF document. The PDF should be in a Cloud Storage bucket. |
| `updateTime` | string (google-datetime) | Output only. Last update time of instruction. |

### `GoogleCloudDatalabelingV1beta1LabelImageBoundingBoxOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1beta1LabelImageBoundingPolyOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1beta1LabelImageClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1beta1LabelImageOrientedBoundingBoxOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config. |

### `GoogleCloudDatalabelingV1beta1LabelImagePolylineOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1beta1LabelImageRequest` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Required. Basic human annotation config. |
| `boundingPolyConfig` | GoogleCloudDatalabelingV1beta1BoundingPolyConfig | Configuration for bounding box and bounding poly task. One of image_classification_config, bounding_poly_config, polyline_config and segmentation_config are required. |
| `feature` | string enum | Required. The type of image labeling task. Values: `FEATURE_UNSPECIFIED`, `CLASSIFICATION`, `BOUNDING_BOX`, `ORIENTED_BOUNDING_BOX`, `BOUNDING_POLY`, `POLYLINE`, `SEGMENTATION`. |
| `imageClassificationConfig` | GoogleCloudDatalabelingV1beta1ImageClassificationConfig | Configuration for image classification task. One of image_classification_config, bounding_poly_config, polyline_config and segmentation_config are required. |
| `polylineConfig` | GoogleCloudDatalabelingV1beta1PolylineConfig | Configuration for polyline task. One of image_classification_config, bounding_poly_config, polyline_config and segmentation_config are required. |
| `segmentationConfig` | GoogleCloudDatalabelingV1beta1SegmentationConfig | Configuration for segmentation task. One of image_classification_config, bounding_poly_config, polyline_config and segmentation_config are required. |

### `GoogleCloudDatalabelingV1beta1LabelImageSegmentationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config. |

### `GoogleCloudDatalabelingV1beta1LabelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `createTime` | string (google-datetime) | Output only. Timestamp when labeling request was created. |
| `dataset` | string | Output only. The name of dataset to be labeled. "projects/\*/datasets/\*" |
| `imageBoundingBoxDetails` | GoogleCloudDatalabelingV1beta1LabelImageBoundingBoxOperationMetadata | Details of label image bounding box operation. |
| `imageBoundingPolyDetails` | GoogleCloudDatalabelingV1beta1LabelImageBoundingPolyOperationMetadata | Details of label image bounding poly operation. |
| `imageClassificationDetails` | GoogleCloudDatalabelingV1beta1LabelImageClassificationOperationMetadata | Details of label image classification operation. |
| `imageOrientedBoundingBoxDetails` | GoogleCloudDatalabelingV1beta1LabelImageOrientedBoundingBoxOperationMetadata | Details of label image oriented bounding box operation. |
| `imagePolylineDetails` | GoogleCloudDatalabelingV1beta1LabelImagePolylineOperationMetadata | Details of label image polyline operation. |
| `imageSegmentationDetails` | GoogleCloudDatalabelingV1beta1LabelImageSegmentationOperationMetadata | Details of label image segmentation operation. |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |
| `progressPercent` | integer (int32) | Output only. Progress of label operation. Range: \[0, 100\]. |
| `textClassificationDetails` | GoogleCloudDatalabelingV1beta1LabelTextClassificationOperationMetadata | Details of label text classification operation. |
| `textEntityExtractionDetails` | GoogleCloudDatalabelingV1beta1LabelTextEntityExtractionOperationMetadata | Details of label text entity extraction operation. |
| `videoClassificationDetails` | GoogleCloudDatalabelingV1beta1LabelVideoClassificationOperationMetadata | Details of label video classification operation. |
| `videoEventDetails` | GoogleCloudDatalabelingV1beta1LabelVideoEventOperationMetadata | Details of label video event operation. |
| `videoObjectDetectionDetails` | GoogleCloudDatalabelingV1beta1LabelVideoObjectDetectionOperationMetadata | Details of label video object detection operation. |
| `videoObjectTrackingDetails` | GoogleCloudDatalabelingV1beta1LabelVideoObjectTrackingOperationMetadata | Details of label video object tracking operation. |

### `GoogleCloudDatalabelingV1beta1LabelStats` fields

| Field | Type | Description |
|---|---|---|
| `exampleCount` | `map<string, string (int64)>` | Map of each annotation spec's example count. Key is the annotation spec name and value is the number of examples for that annotation spec. If the annotated dataset does not have annotation spec, the map will return a pair where the key is empty string and value is the total number of annotations. |

### `GoogleCloudDatalabelingV1beta1LabelTextClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1beta1LabelTextEntityExtractionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1beta1LabelTextRequest` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Required. Basic human annotation config. |
| `feature` | string enum | Required. The type of text labeling task. Values: `FEATURE_UNSPECIFIED`, `TEXT_CLASSIFICATION`, `TEXT_ENTITY_EXTRACTION`. |
| `textClassificationConfig` | GoogleCloudDatalabelingV1beta1TextClassificationConfig | Configuration for text classification task. One of text_classification_config and text_entity_extraction_config is required. |
| `textEntityExtractionConfig` | GoogleCloudDatalabelingV1beta1TextEntityExtractionConfig | Configuration for entity extraction task. One of text_classification_config and text_entity_extraction_config is required. |

### `GoogleCloudDatalabelingV1beta1LabelVideoClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1beta1LabelVideoEventOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1beta1LabelVideoObjectDetectionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1beta1LabelVideoObjectTrackingOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1beta1LabelVideoRequest` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1beta1HumanAnnotationConfig | Required. Basic human annotation config. |
| `eventConfig` | GoogleCloudDatalabelingV1beta1EventConfig | Configuration for video event task. One of video_classification_config, object_detection_config, object_tracking_config and event_config is required. |
| `feature` | string enum | Required. The type of video labeling task. Values: `FEATURE_UNSPECIFIED`, `CLASSIFICATION`, `OBJECT_DETECTION`, `OBJECT_TRACKING`, `EVENT`. |
| `objectDetectionConfig` | GoogleCloudDatalabelingV1beta1ObjectDetectionConfig | Configuration for video object detection task. One of video_classification_config, object_detection_config, object_tracking_config and event_config is required. |
| `objectTrackingConfig` | GoogleCloudDatalabelingV1beta1ObjectTrackingConfig | Configuration for video object tracking task. One of video_classification_config, object_detection_config, object_tracking_config and event_config is required. |
| `videoClassificationConfig` | GoogleCloudDatalabelingV1beta1VideoClassificationConfig | Configuration for video classification task. One of video_classification_config, object_detection_config, object_tracking_config and event_config is required. |

### `GoogleCloudDatalabelingV1beta1ListAnnotatedDatasetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDatasets` | `array<GoogleCloudDatalabelingV1beta1AnnotatedDataset>` | The list of annotated datasets to return. |
| `nextPageToken` | string | A token to retrieve next page of results. |

### `GoogleCloudDatalabelingV1beta1ListAnnotationSpecSetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecSets` | `array<GoogleCloudDatalabelingV1beta1AnnotationSpecSet>` | The list of annotation spec sets. |
| `nextPageToken` | string | A token to retrieve next page of results. |

### `GoogleCloudDatalabelingV1beta1ListDataItemsResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataItems` | `array<GoogleCloudDatalabelingV1beta1DataItem>` | The list of data items to return. |
| `nextPageToken` | string | A token to retrieve next page of results. |

### `GoogleCloudDatalabelingV1beta1ListDatasetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `datasets` | `array<GoogleCloudDatalabelingV1beta1Dataset>` | The list of datasets to return. |
| `nextPageToken` | string | A token to retrieve next page of results. |

### `GoogleCloudDatalabelingV1beta1ListEvaluationJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluationJobs` | `array<GoogleCloudDatalabelingV1beta1EvaluationJob>` | The list of evaluation jobs to return. |
| `nextPageToken` | string | A token to retrieve next page of results. |

### `GoogleCloudDatalabelingV1beta1ListExamplesResponse` fields

| Field | Type | Description |
|---|---|---|
| `examples` | `array<GoogleCloudDatalabelingV1beta1Example>` | The list of examples to return. |
| `nextPageToken` | string | A token to retrieve next page of results. |

### `GoogleCloudDatalabelingV1beta1ListFeedbackMessagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `feedbackMessages` | `array<GoogleCloudDatalabelingV1beta1FeedbackMessage>` | The list of feedback messages to return. |
| `nextPageToken` | string | A token to retrieve next page of results. |

### `GoogleCloudDatalabelingV1beta1ListFeedbackThreadsResponse` fields

| Field | Type | Description |
|---|---|---|
| `feedbackThreads` | `array<GoogleCloudDatalabelingV1beta1FeedbackThread>` | The list of feedback threads to return. |
| `nextPageToken` | string | A token to retrieve next page of results. |

### `GoogleCloudDatalabelingV1beta1ListInstructionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `instructions` | `array<GoogleCloudDatalabelingV1beta1Instruction>` | The list of Instructions to return. |
| `nextPageToken` | string | A token to retrieve next page of results. |

### `GoogleCloudDatalabelingV1beta1NormalizedBoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `normalizedVertices` | `array<GoogleCloudDatalabelingV1beta1NormalizedVertex>` | The bounding polygon normalized vertices. |

### `GoogleCloudDatalabelingV1beta1NormalizedPolyline` fields

| Field | Type | Description |
|---|---|---|
| `normalizedVertices` | `array<GoogleCloudDatalabelingV1beta1NormalizedVertex>` | The normalized polyline vertices. |

### `GoogleCloudDatalabelingV1beta1NormalizedVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |

### `GoogleCloudDatalabelingV1beta1ObjectDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecSet` | string | Required. Annotation spec set resource name. |
| `extractionFrameRate` | number (double) | Required. Number of frames per second to be extracted from the video. |

### `GoogleCloudDatalabelingV1beta1ObjectDetectionMetrics` fields

| Field | Type | Description |
|---|---|---|
| `prCurve` | GoogleCloudDatalabelingV1beta1PrCurve | Precision-recall curve. |

### `GoogleCloudDatalabelingV1beta1ObjectTrackingConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecSet` | string | Required. Annotation spec set resource name. |
| `clipLength` | integer (int32) | Videos will be cut to smaller clips to make it easier for labelers to work on. Users can configure is field in seconds, if not set, default value is 20s. |
| `overlapLength` | integer (int32) | The overlap length between different video clips. Users can configure is field in seconds, if not set, default value is 0.3s. |

### `GoogleCloudDatalabelingV1beta1ObjectTrackingFrame` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudDatalabelingV1beta1BoundingPoly | — |
| `normalizedBoundingPoly` | GoogleCloudDatalabelingV1beta1NormalizedBoundingPoly | — |
| `timeOffset` | string (google-duration) | The time offset of this frame relative to the beginning of the video. |

### `GoogleCloudDatalabelingV1beta1OperatorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `comments` | `array<string>` | Comments from contributors. |
| `labelVotes` | integer (int32) | The total number of contributors that choose this label. |
| `score` | number (float) | Confidence score corresponding to a label. For examle, if 3 contributors have answered the question and 2 of them agree on the final label, the confidence score will be 0.67 (2/3). |
| `totalVotes` | integer (int32) | The total number of contributors that answer this question. |

### `GoogleCloudDatalabelingV1beta1OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudDatalabelingV1beta1GcsDestination | Output to a file in Cloud Storage. Should be used for labeling output other than image segmentation. |
| `gcsFolderDestination` | GoogleCloudDatalabelingV1beta1GcsFolderDestination | Output to a folder in Cloud Storage. Should be used for image segmentation or document de-identification labeling outputs. |

### `GoogleCloudDatalabelingV1beta1PdfInstruction` fields

| Field | Type | Description |
|---|---|---|
| `gcsFileUri` | string | PDF file for the instruction. Only gcs path is allowed. |

### `GoogleCloudDatalabelingV1beta1Polyline` fields

| Field | Type | Description |
|---|---|---|
| `vertices` | `array<GoogleCloudDatalabelingV1beta1Vertex>` | The polyline vertices. |

### `GoogleCloudDatalabelingV1beta1PolylineConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecSet` | string | Required. Annotation spec set resource name. |
| `instructionMessage` | string | Optional. Instruction message showed on contributors UI. |

### `GoogleCloudDatalabelingV1beta1PrCurve` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpec` | GoogleCloudDatalabelingV1beta1AnnotationSpec | The annotation spec of the label for which the precision-recall curve calculated. If this field is empty, that means the precision-recall curve is an aggregate curve for all labels. |
| `areaUnderCurve` | number (float) | Area under the precision-recall curve. Not to be confused with area under a receiver operating characteristic (ROC) curve. |
| `confidenceMetricsEntries` | `array<GoogleCloudDatalabelingV1beta1ConfidenceMetricsEntry>` | Entries that make up the precision-recall graph. Each entry is a "point" on the graph drawn for a different `confidence_threshold`. |
| `meanAveragePrecision` | number (float) | Mean average prcision of this curve. |

### `GoogleCloudDatalabelingV1beta1Row` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpec` | GoogleCloudDatalabelingV1beta1AnnotationSpec | The annotation spec of the ground truth label for this row. |
| `entries` | `array<GoogleCloudDatalabelingV1beta1ConfusionMatrixEntry>` | A list of the confusion matrix entries. One entry for each possible predicted label. |

### `GoogleCloudDatalabelingV1beta1SearchEvaluationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluations` | `array<GoogleCloudDatalabelingV1beta1Evaluation>` | The list of evaluations matching the search. |
| `nextPageToken` | string | A token to retrieve next page of results. |

### `GoogleCloudDatalabelingV1beta1SearchExampleComparisonsRequest` fields

| Field | Type | Description |
|---|---|---|
| `pageSize` | integer (int32) | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | string | Optional. A token identifying a page of results for the server to return. Typically obtained by the nextPageToken of the response to a previous search rquest. If you don't specify this field, the API call requests the first page of the search. |

### `GoogleCloudDatalabelingV1beta1SearchExampleComparisonsResponse` fields

| Field | Type | Description |
|---|---|---|
| `exampleComparisons` | `array<GoogleCloudDatalabelingV1beta1ExampleComparison>` | A list of example comparisons matching the search criteria. |
| `nextPageToken` | string | A token to retrieve next page of results. |

### `GoogleCloudDatalabelingV1beta1SegmentationConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecSet` | string | Required. Annotation spec set resource name. format: projects/{project_id}/annotationSpecSets/{annotation_spec_set_id} |
| `instructionMessage` | string | Instruction message showed on labelers UI. |

### `GoogleCloudDatalabelingV1beta1SentimentConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableLabelSentimentSelection` | boolean | If set to true, contributors will have the option to select sentiment of the label they selected, to mark it as negative or positive label. Default is false. |

### `GoogleCloudDatalabelingV1beta1SequentialSegment` fields

| Field | Type | Description |
|---|---|---|
| `end` | integer (int32) | End position (exclusive). |
| `start` | integer (int32) | Start position (inclusive). |

### `GoogleCloudDatalabelingV1beta1TextClassificationAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpec` | GoogleCloudDatalabelingV1beta1AnnotationSpec | Label of the text. |

### `GoogleCloudDatalabelingV1beta1TextClassificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowMultiLabel` | boolean | Optional. If allow_multi_label is true, contributors are able to choose multiple labels for one text segment. |
| `annotationSpecSet` | string | Required. Annotation spec set resource name. |
| `sentimentConfig` | GoogleCloudDatalabelingV1beta1SentimentConfig | Optional. Configs for sentiment selection. We deprecate sentiment analysis in data labeling side as it is incompatible with uCAIP. |

### `GoogleCloudDatalabelingV1beta1TextEntityExtractionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpec` | GoogleCloudDatalabelingV1beta1AnnotationSpec | Label of the text entities. |
| `sequentialSegment` | GoogleCloudDatalabelingV1beta1SequentialSegment | Position of the entity. |

### `GoogleCloudDatalabelingV1beta1TextEntityExtractionConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecSet` | string | Required. Annotation spec set resource name. |

### `GoogleCloudDatalabelingV1beta1TextMetadata` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | The language of this text, as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). Default value is en-US. |

### `GoogleCloudDatalabelingV1beta1TextPayload` fields

| Field | Type | Description |
|---|---|---|
| `textContent` | string | Text content. |

### `GoogleCloudDatalabelingV1beta1TimeSegment` fields

| Field | Type | Description |
|---|---|---|
| `endTimeOffset` | string (google-duration) | End of the time segment (exclusive), represented as the duration since the example start. |
| `startTimeOffset` | string (google-duration) | Start of the time segment (inclusive), represented as the duration since the example start. |

### `GoogleCloudDatalabelingV1beta1Vertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | integer (int32) | X coordinate. |
| `y` | integer (int32) | Y coordinate. |

### `GoogleCloudDatalabelingV1beta1VideoClassificationAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpec` | GoogleCloudDatalabelingV1beta1AnnotationSpec | Label of the segment specified by time_segment. |
| `timeSegment` | GoogleCloudDatalabelingV1beta1TimeSegment | The time segment of the video to which the annotation applies. |

### `GoogleCloudDatalabelingV1beta1VideoClassificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecSetConfigs` | `array<GoogleCloudDatalabelingV1beta1AnnotationSpecSetConfig>` | Required. The list of annotation spec set configs. Since watching a video clip takes much longer time than an image, we support label with multiple AnnotationSpecSet at the same time. Labels in each AnnotationSpecSet will be shown in a group to contributors. Contributors can select one or more (depending on whether to allow multi label) from each group. |
| `applyShotDetection` | boolean | Optional. Option to apply shot detection on the video. |

### `GoogleCloudDatalabelingV1beta1VideoEventAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpec` | GoogleCloudDatalabelingV1beta1AnnotationSpec | Label of the event in this annotation. |
| `timeSegment` | GoogleCloudDatalabelingV1beta1TimeSegment | The time segment of the video to which the annotation applies. |

### `GoogleCloudDatalabelingV1beta1VideoObjectTrackingAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpec` | GoogleCloudDatalabelingV1beta1AnnotationSpec | Label of the object tracked in this annotation. |
| `objectTrackingFrames` | `array<GoogleCloudDatalabelingV1beta1ObjectTrackingFrame>` | The list of frames where this object track appears. |
| `timeSegment` | GoogleCloudDatalabelingV1beta1TimeSegment | The time segment of the video to which object tracking applies. |

### `GoogleCloudDatalabelingV1beta1VideoPayload` fields

| Field | Type | Description |
|---|---|---|
| `frameRate` | number (float) | FPS of the video. |
| `mimeType` | string | Video format. |
| `signedUri` | string | Signed uri of the video file in the service bucket. |
| `videoThumbnails` | `array<GoogleCloudDatalabelingV1beta1VideoThumbnail>` | The list of video thumbnails. |
| `videoUri` | string | Video uri from the user bucket. |

### `GoogleCloudDatalabelingV1beta1VideoThumbnail` fields

| Field | Type | Description |
|---|---|---|
| `thumbnail` | string (byte) | A byte string of the video frame. |
| `timeOffset` | string (google-duration) | Time offset relative to the beginning of the video, corresponding to the video frame where the thumbnail has been extracted from. |

### `GoogleCloudDatalabelingV1p1alpha1CreateInstructionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Timestamp when create instruction request was created. |
| `instruction` | string | The name of the created Instruction. projects/{project_id}/instructions/{instruction_id} |
| `partialFailures` | `array<GoogleRpcStatus>` | Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1p1alpha1ExportDataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `createTime` | string (google-datetime) | Output only. Timestamp when export dataset request was created. |
| `dataset` | string | Output only. The name of dataset to be exported. "projects/\*/datasets/\*" |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1p1alpha1ExportDataOperationResponse` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `dataset` | string | Ouptut only. The name of dataset. "projects/\*/datasets/\*" |
| `exportCount` | integer (int32) | Output only. Number of examples exported successfully. |
| `labelStats` | GoogleCloudDatalabelingV1p1alpha1LabelStats | Output only. Statistic infos of labels in the exported dataset. |
| `outputConfig` | GoogleCloudDatalabelingV1p1alpha1OutputConfig | Output only. output_config in the ExportData request. |
| `totalCount` | integer (int32) | Output only. Total number of examples requested to export |

### `GoogleCloudDatalabelingV1p1alpha1GcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | Required. The format of the gcs destination. Only "text/csv" and "application/json" are supported. |
| `outputUri` | string | Required. The output uri of destination file. |

### `GoogleCloudDatalabelingV1p1alpha1GcsFolderDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputFolderUri` | string | Required. Cloud Storage directory to export data to. |

### `GoogleCloudDatalabelingV1p1alpha1GenerateAnalysisReportOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Timestamp when generate report request was created. |
| `dataset` | string | The name of the dataset for which the analysis report is generated. Format: "projects/\*/datasets/\*" |

### `GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDatasetDescription` | string | Optional. A human-readable description for AnnotatedDataset. The description can be up to 10000 characters long. |
| `annotatedDatasetDisplayName` | string | Required. A human-readable name for AnnotatedDataset defined by users. Maximum of 64 characters . |
| `contributorEmails` | `array<string>` | Optional. If you want your own labeling contributors to manage and work on this labeling request, you can set these contributors here. We will give them access to the question types in crowdcompute. Note that these emails must be registered in crowdcompute worker UI: https://crowd-compute.appspot.com/ |
| `instruction` | string | Required. Instruction resource name. |
| `labelGroup` | string | Optional. A human-readable label used to logically group labeling tasks. This string must match the regular expression `[a-zA-Z\\d_-]{0,128}`. |
| `languageCode` | string | Optional. The Language of this question, as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). Default value is en-US. Only need to set this when task is language related. For example, French text classification. |
| `questionDuration` | string (google-duration) | Optional. Maximum duration for contributors to answer a question. Maximum is 3600 seconds. Default is 3600 seconds. |
| `replicaCount` | integer (int32) | Optional. Replication of questions. Each question will be sent to up to this number of contributors to label. Aggregated answers will be returned. Default is set to 1. For image related labeling, valid values are 1, 3, 5. |
| `userEmailAddress` | string | Email of the user who started the labeling task and should be notified by email. If empty no notification will be sent. |

### `GoogleCloudDatalabelingV1p1alpha1ImportDataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when import dataset request was created. |
| `dataset` | string | Output only. The name of imported dataset. "projects/\*/datasets/\*" |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1p1alpha1ImportDataOperationResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Ouptut only. The name of imported dataset. |
| `importCount` | integer (int32) | Output only. Number of examples imported successfully. |
| `totalCount` | integer (int32) | Output only. Total number of examples requested to import |

### `GoogleCloudDatalabelingV1p1alpha1LabelImageBoundingBoxOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `datalabeling` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/datalabeling.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1beta1 (revision 20260201) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datalabeling.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDatalabelingV1beta1CsvInstruction` (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDatalabelingV1beta1Instruction.csvInstruction` (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDatalabelingV1beta1TextClassificationConfig.sentimentConfig` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://datalabeling.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

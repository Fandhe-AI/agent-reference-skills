---
source: https://datalabeling.googleapis.com/$discovery/rest?version=v1beta1
---

# Data Labeling API message schemas (datalabeling) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/datalabeling/`.

### `GoogleCloudDatalabelingV1p1alpha1LabelImageBoundingPolyOperationMetadata`

- Details of LabelImageBoundingPoly operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelImageClassificationOperationMetadata`

- Metadata of a LabelImageClassification operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelImageOrientedBoundingBoxOperationMetadata`

- Details of a LabelImageOrientedBoundingBox operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelImagePolylineOperationMetadata`

- Details of LabelImagePolyline operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelImageSegmentationOperationMetadata`

- Details of a LabelImageSegmentation operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelOperationMetadata`

- Metadata of a labeling operation, such as LabelImage or LabelVideo. Next tag: 23
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelStats`

- Statistics about annotation specs.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelTextClassificationOperationMetadata`

- Details of a LabelTextClassification operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelTextEntityExtractionOperationMetadata`

- Details of a LabelTextEntityExtraction operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelVideoClassificationOperationMetadata`

- Details of a LabelVideoClassification operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelVideoEventOperationMetadata`

- Details of a LabelVideoEvent operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelVideoObjectDetectionOperationMetadata`

- Details of a LabelVideoObjectDetection operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1LabelVideoObjectTrackingOperationMetadata`

- Details of a LabelVideoObjectTracking operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p1alpha1OutputConfig`

- The configuration of output data.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1CreateInstructionMetadata`

- Metadata of a CreateInstruction operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1ExportDataOperationMetadata`

- Metadata of an ExportData operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1ExportDataOperationResponse`

- Response used for ExportDataset longrunning operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1GcsDestination`

- Export destination of the data.Only gcs path is allowed in output_uri.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1GcsFolderDestination`

- Export folder destination of the data.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig`

- Configuration for how human labeling task should be done.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1ImportDataOperationMetadata`

- Metadata of an ImportData operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1ImportDataOperationResponse`

- Response used for ImportData longrunning operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelImageBoundingBoxOperationMetadata`

- Details of a LabelImageBoundingBox operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelImageBoundingPolyOperationMetadata`

- Details of LabelImageBoundingPoly operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelImageClassificationOperationMetadata`

- Metadata of a LabelImageClassification operation.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelImageOrientedBoundingBoxOperationMetadata`

- Details of a LabelImageOrientedBoundingBox operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelImagePolylineOperationMetadata`

- Details of LabelImagePolyline operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelImageSegmentationOperationMetadata`

- Details of a LabelImageSegmentation operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelOperationMetadata`

- Metadata of a labeling operation, such as LabelImage or LabelVideo. Next tag: 23
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelStats`

- Statistics about annotation specs.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelTextClassificationOperationMetadata`

- Details of a LabelTextClassification operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelTextEntityExtractionOperationMetadata`

- Details of a LabelTextEntityExtraction operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelVideoClassificationOperationMetadata`

- Details of a LabelVideoClassification operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelVideoEventOperationMetadata`

- Details of a LabelVideoEvent operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelVideoObjectDetectionOperationMetadata`

- Details of a LabelVideoObjectDetection operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1LabelVideoObjectTrackingOperationMetadata`

- Details of a LabelVideoObjectTracking operation metadata.
- Version: v1beta1

### `GoogleCloudDatalabelingV1p2alpha1OutputConfig`

- The configuration of output data.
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

### Shape of `GoogleCloudDatalabelingV1p1alpha1LabelImageBoundingPolyOperationMetadata`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "basicConfig": "GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig"
}
```

### Example `GoogleCloudDatalabelingV1p1alpha1LabelImageBoundingPolyOperationMetadata` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "basicConfig": {}
}
```

## Options / Props

### `GoogleCloudDatalabelingV1p1alpha1LabelImageBoundingPolyOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p1alpha1LabelImageClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p1alpha1LabelImageOrientedBoundingBoxOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config. |

### `GoogleCloudDatalabelingV1p1alpha1LabelImagePolylineOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p1alpha1LabelImageSegmentationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config. |

### `GoogleCloudDatalabelingV1p1alpha1LabelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `createTime` | string (google-datetime) | Output only. Timestamp when labeling request was created. |
| `dataset` | string | Output only. The name of dataset to be labeled. "projects/\*/datasets/\*" |
| `imageBoundingBoxDetails` | GoogleCloudDatalabelingV1p1alpha1LabelImageBoundingBoxOperationMetadata | Details of label image bounding box operation. |
| `imageBoundingPolyDetails` | GoogleCloudDatalabelingV1p1alpha1LabelImageBoundingPolyOperationMetadata | Details of label image bounding poly operation. |
| `imageClassificationDetails` | GoogleCloudDatalabelingV1p1alpha1LabelImageClassificationOperationMetadata | Details of label image classification operation. |
| `imageOrientedBoundingBoxDetails` | GoogleCloudDatalabelingV1p1alpha1LabelImageOrientedBoundingBoxOperationMetadata | Details of label image oriented bounding box operation. |
| `imagePolylineDetails` | GoogleCloudDatalabelingV1p1alpha1LabelImagePolylineOperationMetadata | Details of label image polyline operation. |
| `imageSegmentationDetails` | GoogleCloudDatalabelingV1p1alpha1LabelImageSegmentationOperationMetadata | Details of label image segmentation operation. |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |
| `progressPercent` | integer (int32) | Output only. Progress of label operation. Range: \[0, 100\]. |
| `textClassificationDetails` | GoogleCloudDatalabelingV1p1alpha1LabelTextClassificationOperationMetadata | Details of label text classification operation. |
| `textEntityExtractionDetails` | GoogleCloudDatalabelingV1p1alpha1LabelTextEntityExtractionOperationMetadata | Details of label text entity extraction operation. |
| `videoClassificationDetails` | GoogleCloudDatalabelingV1p1alpha1LabelVideoClassificationOperationMetadata | Details of label video classification operation. |
| `videoEventDetails` | GoogleCloudDatalabelingV1p1alpha1LabelVideoEventOperationMetadata | Details of label video event operation. |
| `videoObjectDetectionDetails` | GoogleCloudDatalabelingV1p1alpha1LabelVideoObjectDetectionOperationMetadata | Details of label video object detection operation. |
| `videoObjectTrackingDetails` | GoogleCloudDatalabelingV1p1alpha1LabelVideoObjectTrackingOperationMetadata | Details of label video object tracking operation. |

### `GoogleCloudDatalabelingV1p1alpha1LabelStats` fields

| Field | Type | Description |
|---|---|---|
| `exampleCount` | `map<string, string (int64)>` | Map of each annotation spec's example count. Key is the annotation spec name and value is the number of examples for that annotation spec. If the annotated dataset does not have annotation spec, the map will return a pair where the key is empty string and value is the total number of annotations. |

### `GoogleCloudDatalabelingV1p1alpha1LabelTextClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p1alpha1LabelTextEntityExtractionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p1alpha1LabelVideoClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p1alpha1LabelVideoEventOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p1alpha1LabelVideoObjectDetectionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p1alpha1LabelVideoObjectTrackingOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p1alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p1alpha1OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudDatalabelingV1p1alpha1GcsDestination | Output to a file in Cloud Storage. Should be used for labeling output other than image segmentation. |
| `gcsFolderDestination` | GoogleCloudDatalabelingV1p1alpha1GcsFolderDestination | Output to a folder in Cloud Storage. Should be used for image segmentation or document de-identification labeling outputs. |

### `GoogleCloudDatalabelingV1p2alpha1CreateInstructionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Timestamp when create instruction request was created. |
| `instruction` | string | The name of the created Instruction. projects/{project_id}/instructions/{instruction_id} |
| `partialFailures` | `array<GoogleRpcStatus>` | Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1p2alpha1ExportDataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `createTime` | string (google-datetime) | Output only. Timestamp when export dataset request was created. |
| `dataset` | string | Output only. The name of dataset to be exported. "projects/\*/datasets/\*" |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1p2alpha1ExportDataOperationResponse` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `dataset` | string | Ouptut only. The name of dataset. "projects/\*/datasets/\*" |
| `exportCount` | integer (int32) | Output only. Number of examples exported successfully. |
| `labelStats` | GoogleCloudDatalabelingV1p2alpha1LabelStats | Output only. Statistic infos of labels in the exported dataset. |
| `outputConfig` | GoogleCloudDatalabelingV1p2alpha1OutputConfig | Output only. output_config in the ExportData request. |
| `totalCount` | integer (int32) | Output only. Total number of examples requested to export |

### `GoogleCloudDatalabelingV1p2alpha1GcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | Required. The format of the gcs destination. Only "text/csv" and "application/json" are supported. |
| `outputUri` | string | Required. The output uri of destination file. |

### `GoogleCloudDatalabelingV1p2alpha1GcsFolderDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputFolderUri` | string | Required. Cloud Storage directory to export data to. |

### `GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig` fields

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

### `GoogleCloudDatalabelingV1p2alpha1ImportDataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when import dataset request was created. |
| `dataset` | string | Output only. The name of imported dataset. "projects/\*/datasets/\*" |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |

### `GoogleCloudDatalabelingV1p2alpha1ImportDataOperationResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Ouptut only. The name of imported dataset. |
| `importCount` | integer (int32) | Output only. Number of examples imported successfully. |
| `totalCount` | integer (int32) | Output only. Total number of examples requested to import |

### `GoogleCloudDatalabelingV1p2alpha1LabelImageBoundingBoxOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p2alpha1LabelImageBoundingPolyOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p2alpha1LabelImageClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p2alpha1LabelImageOrientedBoundingBoxOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config. |

### `GoogleCloudDatalabelingV1p2alpha1LabelImagePolylineOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p2alpha1LabelImageSegmentationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config. |

### `GoogleCloudDatalabelingV1p2alpha1LabelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotatedDataset` | string | Output only. The name of annotated dataset in format "projects/\*/datasets/\*/annotatedDatasets/\*". |
| `createTime` | string (google-datetime) | Output only. Timestamp when labeling request was created. |
| `dataset` | string | Output only. The name of dataset to be labeled. "projects/\*/datasets/\*" |
| `imageBoundingBoxDetails` | GoogleCloudDatalabelingV1p2alpha1LabelImageBoundingBoxOperationMetadata | Details of label image bounding box operation. |
| `imageBoundingPolyDetails` | GoogleCloudDatalabelingV1p2alpha1LabelImageBoundingPolyOperationMetadata | Details of label image bounding poly operation. |
| `imageClassificationDetails` | GoogleCloudDatalabelingV1p2alpha1LabelImageClassificationOperationMetadata | Details of label image classification operation. |
| `imageOrientedBoundingBoxDetails` | GoogleCloudDatalabelingV1p2alpha1LabelImageOrientedBoundingBoxOperationMetadata | Details of label image oriented bounding box operation. |
| `imagePolylineDetails` | GoogleCloudDatalabelingV1p2alpha1LabelImagePolylineOperationMetadata | Details of label image polyline operation. |
| `imageSegmentationDetails` | GoogleCloudDatalabelingV1p2alpha1LabelImageSegmentationOperationMetadata | Details of label image segmentation operation. |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. Status details field will contain standard GCP error details. |
| `progressPercent` | integer (int32) | Output only. Progress of label operation. Range: \[0, 100\]. |
| `textClassificationDetails` | GoogleCloudDatalabelingV1p2alpha1LabelTextClassificationOperationMetadata | Details of label text classification operation. |
| `textEntityExtractionDetails` | GoogleCloudDatalabelingV1p2alpha1LabelTextEntityExtractionOperationMetadata | Details of label text entity extraction operation. |
| `videoClassificationDetails` | GoogleCloudDatalabelingV1p2alpha1LabelVideoClassificationOperationMetadata | Details of label video classification operation. |
| `videoEventDetails` | GoogleCloudDatalabelingV1p2alpha1LabelVideoEventOperationMetadata | Details of label video event operation. |
| `videoObjectDetectionDetails` | GoogleCloudDatalabelingV1p2alpha1LabelVideoObjectDetectionOperationMetadata | Details of label video object detection operation. |
| `videoObjectTrackingDetails` | GoogleCloudDatalabelingV1p2alpha1LabelVideoObjectTrackingOperationMetadata | Details of label video object tracking operation. |

### `GoogleCloudDatalabelingV1p2alpha1LabelStats` fields

| Field | Type | Description |
|---|---|---|
| `exampleCount` | `map<string, string (int64)>` | Map of each annotation spec's example count. Key is the annotation spec name and value is the number of examples for that annotation spec. If the annotated dataset does not have annotation spec, the map will return a pair where the key is empty string and value is the total number of annotations. |

### `GoogleCloudDatalabelingV1p2alpha1LabelTextClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p2alpha1LabelTextEntityExtractionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p2alpha1LabelVideoClassificationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p2alpha1LabelVideoEventOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p2alpha1LabelVideoObjectDetectionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p2alpha1LabelVideoObjectTrackingOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `basicConfig` | GoogleCloudDatalabelingV1p2alpha1HumanAnnotationConfig | Basic human annotation config used in labeling request. |

### `GoogleCloudDatalabelingV1p2alpha1OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudDatalabelingV1p2alpha1GcsDestination | Output to a file in Cloud Storage. Should be used for labeling output other than image segmentation. |
| `gcsFolderDestination` | GoogleCloudDatalabelingV1p2alpha1GcsFolderDestination | Output to a folder in Cloud Storage. Should be used for image segmentation or document de-identification labeling outputs. |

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

- Generated from the Discovery document(s) v1beta1 of `datalabeling` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/datalabeling.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1beta1 (revision 20260201) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datalabeling.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Source: https://datalabeling.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

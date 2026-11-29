---
source:
  - https://language.googleapis.com/$discovery/rest?version=v2
  - https://language.googleapis.com/$discovery/rest?version=v1
  - https://language.googleapis.com/$discovery/rest?version=v1beta2
---

# Cloud Natural Language API message schemas (language) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/language/`.

### `XPSVideoActionMetricsEntryConfidenceMetricsEntry`

- Metrics for a single confidence threshold.
- Version: v2 (same fields in v1, v1beta2)

### `XPSVideoActionRecognitionEvaluationMetrics`

- Model evaluation metrics for video action recognition.
- Version: v2 (same fields in v1, v1beta2)

### `XPSVideoActionRecognitionTrainResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSVideoBatchPredictOperationMetadata`

- Version: v2 (same fields in v1, v1beta2)

### `XPSVideoClassificationTrainResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSVideoExportModelSpec`

- Information of downloadable models that are pre-generated as part of training flow and will be persisted in AutoMl backend. Upon receiving ExportModel request from user, AutoMl backend can serve the pre-generated models to user if exists (by copying the files from internal path to user provided location), otherwise, AutoMl backend will call xPS ExportModel API to generate the model on the fly with the requesting format.
- Version: v2 (same fields in v1, v1beta2)

### `XPSVideoModelArtifactSpec`

- Version: v2 (same fields in v1, v1beta2)

### `XPSVideoObjectTrackingEvaluationMetrics`

- Model evaluation metrics for ObjectTracking problems. Next tag: 10.
- Version: v2 (same fields in v1, v1beta2)

### `XPSVideoObjectTrackingTrainResponse`

- Version: v2 (same fields in v1, v1beta2)

### `XPSVideoTrainingOperationMetadata`

- Version: v2 (same fields in v1, v1beta2)

### `XPSVisionErrorAnalysisConfig`

- The vision model error analysis configuration. Next tag: 3
- Version: v2 (same fields in v1, v1beta2)

### `XPSVisionTrainingOperationMetadata`

- Version: v2 (same fields in v1, v1beta2)

### `XPSVisualization`

- Visualization configurations for image explanation.
- Version: v2 (same fields in v1, v1beta2)

### `XPSXpsOperationMetadata`

- Version: v2 (same fields in v1, v1beta2)

### `XPSXraiAttribution`

- An explanation method that redistributes Integrated Gradients attributions to segmented regions, taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1906.02825 Only supports image Models (modality is IMAGE).
- Version: v2 (same fields in v1, v1beta2)

### Shape of `XPSVideoActionMetricsEntryConfidenceMetricsEntry`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "confidenceThreshold": "number (float)",
  "f1Score": "number (float)",
  "precision": "number (float)",
  "recall": "number (float)"
}
```

### Example `XPSVideoActionMetricsEntryConfidenceMetricsEntry` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "confidenceThreshold": 0,
  "f1Score": 0,
  "precision": 0,
  "recall": 0
}
```

## Options / Props

### `XPSVideoActionMetricsEntryConfidenceMetricsEntry` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | Output only. The confidence threshold value used to compute the metrics. |
| `f1Score` | number (float) | Output only. The harmonic mean of recall and precision. |
| `precision` | number (float) | Output only. Precision for the given confidence threshold. |
| `recall` | number (float) | Output only. Recall for the given confidence threshold. |

### `XPSVideoActionRecognitionEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedActionCount` | integer (int32) | Output only. The number of ground truth actions used to create this evaluation. |
| `videoActionMetricsEntries` | `array<XPSVideoActionMetricsEntry>` | Output only. The metric entries for precision window lengths: 1s,2s,3s,4s, 5s. |

### `XPSVideoActionRecognitionTrainResponse` fields

| Field | Type | Description |
|---|---|---|
| `modelArtifactSpec` | XPSVideoModelArtifactSpec | \## The fields below are only populated under uCAIP request scope. |
| `trainCostNodeSeconds` | string (int64) | The actual train cost of creating this model, expressed in node seconds, i.e. 3,600 value in this field means 1 node hour. |

### `XPSVideoBatchPredictOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `outputExamples` | `array<string>` | All the partial batch prediction results that are completed at the moment. Output examples are sorted by completion time. The order will not be changed. Each output example should be the path of a single RecordIO file of AnnotatedExamples. |

### `XPSVideoClassificationTrainResponse` fields

| Field | Type | Description |
|---|---|---|
| `modelArtifactSpec` | XPSVideoModelArtifactSpec | \## The fields below are only populated under uCAIP request scope. |
| `trainCostNodeSeconds` | string (int64) | The actual train cost of creating this model, expressed in node seconds, i.e. 3,600 value in this field means 1 node hour. |

### `XPSVideoExportModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `exportModelOutputConfig` | `array<XPSExportModelOutputConfig>` | Contains the model format and internal location of the model files to be exported/downloaded. Use the Google Cloud Storage bucket name which is provided via TrainRequest.gcs_bucket_name to store the model files. |

### `XPSVideoModelArtifactSpec` fields

| Field | Type | Description |
|---|---|---|
| `exportArtifact` | `array<XPSModelArtifactItem>` | The model binary files in different formats for model export. |
| `servingArtifact` | XPSModelArtifactItem | The default model binary file used for serving (e.g. batch predict) via public Cloud AI Platform API. |

### `XPSVideoObjectTrackingEvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `boundingBoxMeanAveragePrecision` | number (float) | Output only. The single metric for bounding boxes evaluation: the mean_average_precision averaged over all bounding_box_metrics_entries. |
| `boundingBoxMetricsEntries` | `array<XPSBoundingBoxMetricsEntry>` | Output only. The bounding boxes match metrics for each Intersection-over-union threshold 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99. |
| `evaluatedBoundingboxCount` | integer (int32) | The number of bounding boxes used for model evaluation. |
| `evaluatedFrameCount` | integer (int32) | The number of video frames used for model evaluation. |
| `evaluatedTrackCount` | integer (int32) | The number of tracks used for model evaluation. |
| `trackMeanAveragePrecision` | number (float) | Output only. The single metric for tracks accuracy evaluation: the mean_average_precision averaged over all track_metrics_entries. |
| `trackMeanBoundingBoxIou` | number (float) | Output only. The single metric for tracks bounding box iou evaluation: the mean_bounding_box_iou averaged over all track_metrics_entries. |
| `trackMeanMismatchRate` | number (float) | Output only. The single metric for tracking consistency evaluation: the mean_mismatch_rate averaged over all track_metrics_entries. |
| `trackMetricsEntries` | `array<XPSTrackMetricsEntry>` | Output only. The tracks match metrics for each Intersection-over-union threshold 0.05,0.10,...,0.95,0.96,0.97,0.98,0.99. |

### `XPSVideoObjectTrackingTrainResponse` fields

| Field | Type | Description |
|---|---|---|
| `exportModelSpec` | XPSVideoExportModelSpec | Populated for AutoML request only. |
| `modelArtifactSpec` | XPSVideoModelArtifactSpec | \## The fields below are only populated under uCAIP request scope. |
| `trainCostNodeSeconds` | string (int64) | The actual train cost of creating this model, expressed in node seconds, i.e. 3,600 value in this field means 1 node hour. |

### `XPSVideoTrainingOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `trainCostMilliNodeHour` | string (int64) | This is an estimation of the node hours necessary for training a model, expressed in milli node hours (i.e. 1,000 value in this field means 1 node hour). A node hour represents the time a virtual machine spends running your training job. The cost of one node running for one hour is a node hour. |

### `XPSVisionErrorAnalysisConfig` fields

| Field | Type | Description |
|---|---|---|
| `exampleCount` | integer (int32) | The number of query examples in error analysis. |
| `queryType` | string enum | The query type used in retrieval. The enum values are frozen in the foreseeable future. Values: `QUERY_TYPE_UNSPECIFIED`, `QUERY_TYPE_ALL_SIMILAR`, `QUERY_TYPE_SAME_CLASS_SIMILAR`, `QUERY_TYPE_SAME_CLASS_DISSIMILAR`. |

### `XPSVisionTrainingOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `explanationUsage` | InfraUsage | Aggregated infra usage within certain time period, for billing report purpose if XAI is enable in training request. |

### `XPSVisualization` fields

| Field | Type | Description |
|---|---|---|
| `clipPercentLowerbound` | number (float) | Excludes attributions below the specified percentile, from the highlighted areas. Defaults to 62. |
| `clipPercentUpperbound` | number (float) | Excludes attributions above the specified percentile from the highlighted areas. Using the clip_percent_upperbound and clip_percent_lowerbound together can be useful for filtering out noise and making it easier to see areas of strong attribution. Defaults to 99.9. |
| `colorMap` | string enum | The color scheme used for the highlighted areas. Defaults to PINK_GREEN for Integrated Gradients attribution, which shows positive attributions in green and negative in pink. Defaults to VIRIDIS for XRAI attribution, which highlights the most influential regions in yellow and the least influential in blue. Values: `COLOR_MAP_UNSPECIFIED`, `PINK_GREEN`, `VIRIDIS`, `RED`, `GREEN`, `RED_GREEN`, `PINK_WHITE_GREEN`. |
| `overlayType` | string enum | How the original image is displayed in the visualization. Adjusting the overlay can help increase visual clarity if the original image makes it difficult to view the visualization. Defaults to NONE. Values: `OVERLAY_TYPE_UNSPECIFIED`, `NONE`, `ORIGINAL`, `GRAYSCALE`, `MASK_BLACK`. |
| `polarity` | string enum | Whether to only highlight pixels with positive contributions, negative or both. Defaults to POSITIVE. Values: `POLARITY_UNSPECIFIED`, `POSITIVE`, `NEGATIVE`, `BOTH`. |
| `type` | string enum | Type of the image visualization. Only applicable to Integrated Gradients attribution. OUTLINES shows regions of attribution, while PIXELS shows per-pixel attribution. Defaults to OUTLINES. Values: `TYPE_UNSPECIFIED`, `PIXELS`, `OUTLINES`. |

### `XPSXpsOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `exampleCount` | string (int64) | Optional. XPS server can opt to provide example count of the long running operation (e.g. training, data importing, batch prediction). |
| `reportingMetrics` | XPSReportingMetrics | Metrics for the operation. By the time the operation is terminated (whether succeeded or failed) as returned from XPS, AutoML BE assumes the metrics are finalized. AutoML BE transparently posts the metrics to Chemist if it's not empty, regardless of the response content or error type. If user is supposed to be charged in case of cancellation/error, this field should be set. In the case where the type of LRO doesn't require any billing, this field should be left unset. |
| `tablesTrainingOperationMetadata` | XPSTablesTrainingOperationMetadata | — |
| `videoBatchPredictOperationMetadata` | XPSVideoBatchPredictOperationMetadata | — |
| `videoTrainingOperationMetadata` | XPSVideoTrainingOperationMetadata | — |
| `visionTrainingOperationMetadata` | XPSVisionTrainingOperationMetadata | — |

### `XPSXraiAttribution` fields

| Field | Type | Description |
|---|---|---|
| `stepCount` | integer (int32) | The number of steps for approximating the path integral. A good value to start is 50 and gradually increase until the sum to diff property is met within the desired error range. Valid range of its value is \[1, 100\], inclusively. |

## Notes

- Generated from the Discovery document(s) v2, v1, v1beta2 of `language` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/language.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20260628) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/language.v2.json, v1 (revision 20260628) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/language.v1.json, v1beta2 (revision 20260628) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/language.v1beta2.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Source: https://language.googleapis.com/$discovery/rest?version=v2, https://language.googleapis.com/$discovery/rest?version=v1, https://language.googleapis.com/$discovery/rest?version=v1beta2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

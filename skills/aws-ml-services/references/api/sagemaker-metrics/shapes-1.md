---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-metrics/service/2022-09-30/sagemaker-metrics-2022-09-30.json
---

# Amazon SageMaker Metrics Service data types (sagemaker-metrics)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker-metrics`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-metrics/service/2022-09-30/sagemaker-metrics-2022-09-30.json#L1809-L1825 (shape `XAxisType`, lines 1809-1825 of the model file, verbatim):

```json
    "com.amazonaws.sagemakermetrics#XAxisType": {
      "type": "enum",
      "members": {
        "ITERATION_NUMBER": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "IterationNumber"
          }
        },
        "TIMESTAMP": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Timestamp"
          }
        }
      }
    },
```

## Options / Props

### BatchPutMetricsError

- Kind: structure
- An error that occured when putting the metric data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [PutMetricsErrorCode](shapes-1.md#putmetricserrorcode) | no |  | The error code of an error that occured when attempting to put metrics.<br>- `METRIC_LIMIT_EXCEEDED`: The maximum amount of metrics per resource is exceeded.<br>- `INTERNAL_ERROR`: An internal error occured.<br>- `VALIDATION_ERROR`: The metric data failed validation.<br>- `CONFLICT_ERROR`: Multiple requests attempted to modify the same data simultaneously. |
| `MetricIndex` | integer | no |  | An index that corresponds to the metric in the request. |

### MetricQuery

- Kind: structure
- Specifies a query to retrieve training metrics from SageMaker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | yes | length 1..255; pattern `^.+$` | The name of the metric to retrieve. |
| `ResourceArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-].*/` | The ARN of the SageMaker resource to retrieve metrics for. |
| `MetricStat` | [MetricStatistic](shapes-1.md#metricstatistic) | yes |  | The metrics stat type of metrics to retrieve. |
| `Period` | [Period](shapes-1.md#period) | yes |  | The time period of metrics to retrieve. |
| `XAxisType` | [XAxisType](shapes-1.md#xaxistype) | yes |  | The x-axis type of metrics to retrieve. |
| `Start` | long | no |  | The start time of metrics to retrieve. |
| `End` | long | no |  | The end time of metrics to retrieve. |

### MetricQueryResult

- Kind: structure
- The result of a query to retrieve training metrics from SageMaker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [MetricQueryResultStatus](shapes-1.md#metricqueryresultstatus) | yes |  | The status of the metric query. |
| `Message` | string | no | length 0..2048; pattern `.*` | A message describing the status of the metric query. |
| `XAxisValues` | list<long> | yes |  | The values for the x-axis of the metrics. |
| `MetricValues` | list<double> | yes |  | The metric values retrieved by the query. |

### MetricQueryResultStatus

- Kind: enum

| Value | Description |
|---|---|
| `Complete` |  |
| `Truncated` |  |
| `InternalError` |  |
| `ValidationError` |  |

### MetricStatistic

- Kind: enum

| Value | Description |
|---|---|
| `Min` |  |
| `Max` |  |
| `Avg` |  |
| `Count` |  |
| `StdDev` |  |
| `Last` |  |

### Period

- Kind: enum

| Value | Description |
|---|---|
| `OneMinute` |  |
| `FiveMinute` |  |
| `OneHour` |  |
| `IterationNumber` |  |

### PutMetricsErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `METRIC_LIMIT_EXCEEDED` |  |
| `INTERNAL_ERROR` |  |
| `VALIDATION_ERROR` |  |
| `CONFLICT_ERROR` |  |

### RawMetricData

- Kind: structure
- The raw metric data to associate with the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | yes | length 1..255; pattern `^.+$` | The name of the metric. |
| `Timestamp` | timestamp | yes |  | The time that the metric was recorded. |
| `Step` | integer | no | range 0.. | The metric step (epoch). |
| `Value` | double | yes |  | The metric value. |

### XAxisType

- Kind: enum

| Value | Description |
|---|---|
| `IterationNumber` |  |
| `Timestamp` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-metrics/service/2022-09-30/sagemaker-metrics-2022-09-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

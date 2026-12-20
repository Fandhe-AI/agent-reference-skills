---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-metrics/service/2022-09-30/sagemaker-metrics-2022-09-30.json
---

# Amazon SageMaker Metrics Service operations (sagemaker-metrics)

## Signature / Usage

Operations of `sagemaker-metrics` (sdkId `SageMaker Metrics`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchGetMetrics`, built from the `smithy.api#http` trait; no values or body.

```http
POST /BatchGetMetrics HTTP/1.1
```

## Options / Props

### `BatchGetMetrics`

- Used to retrieve training metrics from SageMaker.
- HTTP: `POST /BatchGetMetrics` (success 200)
- CLI: `aws sagemaker-metrics batch-get-metrics`
- boto3: `batch_get_metrics` (client `sagemaker-metrics`)
- IAM actions: `sagemaker:BatchGetMetrics`

Request (`BatchGetMetricsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MetricQueries` | list<[MetricQuery](shapes-1.md#metricquery)> | body | yes | length 1..100 | Queries made to retrieve training metrics from SageMaker. |

Response (`BatchGetMetricsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MetricQueryResults` | list<[MetricQueryResult](shapes-1.md#metricqueryresult)> | body | length 1..100 | The results of a query to retrieve training metrics from SageMaker. |

### `BatchPutMetrics`

- Used to ingest training metrics into SageMaker. These metrics can be visualized in SageMaker Studio.
- HTTP: `PUT /BatchPutMetrics` (success 200)
- CLI: `aws sagemaker-metrics batch-put-metrics`
- boto3: `batch_put_metrics` (client `sagemaker-metrics`)
- IAM actions: `sagemaker:BatchPutMetrics`

Request (`BatchPutMetricsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TrialComponentName` | string | body | yes | length 1..120; pattern `^[a-z0-9](-*[a-z0-9]){0,119}$` | The name of the Trial Component to associate with the metrics. The Trial Component name must be entirely lowercase. |
| `MetricData` | list<[RawMetricData](shapes-1.md#rawmetricdata)> | body | yes | length 1..10 | A list of raw metric values to put. |

Response (`BatchPutMetricsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Errors` | list<[BatchPutMetricsError](shapes-1.md#batchputmetricserror)> | body | length 1..10 | Lists any errors that occur when inserting metric data. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-metrics/service/2022-09-30/sagemaker-metrics-2022-09-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemaker-metrics/2022-09-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker-metrics/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

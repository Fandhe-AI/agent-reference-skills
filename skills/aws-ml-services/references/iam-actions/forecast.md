---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_forecast.html
---

# Amazon Forecast IAM actions, resources and condition keys (`forecast`)

## Signature / Usage

Use `forecast:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `forecast` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/forecast/latest/dg/security_iam_id-based-policy-examples.html (lines 72-95 of its Markdown twin https://docs.aws.amazon.com/forecast/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "forecast:*"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "iam:PassRole"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "iam:PassedToService": "forecast.amazonaws.com"
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `forecast:CreateAutoPredictor` | Grants permission to create an auto predictor | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreateDataset` | Grants permission to create a dataset | Write | dataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreateDatasetGroup` | Grants permission to create a dataset group | Write | datasetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreateDatasetImportJob` | Grants permission to create a dataset import job | Write | datasetImportJob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreateExplainability` | Grants permission to create an explainability | Write | forecast\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreateExplainabilityExport` | Grants permission to create an explainability export using an explainability resource | Write | explainability\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreateForecast` | Grants permission to create a forecast | Write | predictor\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreateForecastExportJob` | Grants permission to create a forecast export job using a forecast resource | Write | forecast\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreateMonitor` | Grants permission to create an monitor using a Predictor resource | Write | predictor\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreatePredictor` | Grants permission to create a predictor | Write | datasetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreatePredictorBacktestExportJob` | Grants permission to create a predictor backtest export job using a predictor | Write | predictor\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreateWhatIfAnalysis` | Grants permission to create a what-if analysis | Write | forecast\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreateWhatIfForecast` | Grants permission to create a what-if forecast | Write | whatIfAnalysis\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:CreateWhatIfForecastExport` | Grants permission to create a what-if forecast export using what-if forecast resources | Write | whatIfForecast\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:DeleteDataset` | Grants permission to delete a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeleteDatasetGroup` | Grants permission to delete a dataset group | Write | datasetGroup\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeleteDatasetImportJob` | Grants permission to delete a dataset import job | Write | datasetImportJob\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeleteExplainability` | Grants permission to delete an explainability | Write | explainability\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeleteExplainabilityExport` | Grants permission to delete an explainability export | Write | explainabilityExport\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeleteForecast` | Grants permission to delete a forecast | Write | forecast\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeleteForecastExportJob` | Grants permission to delete a forecast export job | Write | forecastExport\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeleteMonitor` | Grants permission to delete a monitor resource | Write | monitor\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeletePredictor` | Grants permission to delete a predictor | Write | predictor\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeletePredictorBacktestExportJob` | Grants permission to delete a predictor backtest export job | Write | predictorBacktestExportJob\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeleteResourceTree` | Grants permission to delete a resource and its child resources | Write | dataset\*, datasetGroup\*, datasetImportJob\*, endpoint\*, explainability\*, explainabilityExport\*, forecast\*, forecastExport\*, monitor\*, predictor\*, predictorBacktestExportJob\*, whatIfAnalysis\*, whatIfForecast\*, whatIfForecastExport\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeleteWhatIfAnalysis` | Grants permission to delete a what-if analysis | Write | whatIfAnalysis\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeleteWhatIfForecast` | Grants permission to delete a what-if forecast | Write | whatIfForecast\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DeleteWhatIfForecastExport` | Grants permission to delete a what-if forecast export | Write | whatIfForecastExport\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeAutoPredictor` | Grants permission to describe an auto predictor | Read | predictor\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeDataset` | Grants permission to describe a dataset | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeDatasetGroup` | Grants permission to describe a dataset group | Read | datasetGroup\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeDatasetImportJob` | Grants permission to describe a dataset import job | Read | datasetImportJob\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeExplainability` | Grants permission to describe an explainability | Read | explainability\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeExplainabilityExport` | Grants permission to describe an explainability export | Read | explainabilityExport\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeForecast` | Grants permission to describe a forecast | Read | forecast\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeForecastExportJob` | Grants permission to describe a forecast export job | Read | forecastExport\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeMonitor` | Grants permission to describe an monitor resource | Read | monitor\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribePredictor` | Grants permission to describe a predictor | Read | predictor\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribePredictorBacktestExportJob` | Grants permission to describe a predictor backtest export job | Read | predictorBacktestExportJob\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeWhatIfAnalysis` | Grants permission to describe a what-if analysis | Read | whatIfAnalysis\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeWhatIfForecast` | Grants permission to describe a what-if forecast | Read | whatIfForecast\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeWhatIfForecastExport` | Grants permission to describe a what-if forecast export | Read | whatIfForecastExport\* | `aws:ResourceTag/${TagKey}` |
| `forecast:GetAccuracyMetrics` | Grants permission to get the Accuracy Metrics for a predictor | Read | predictor\* | `aws:ResourceTag/${TagKey}` |
| `forecast:ListDatasetGroups` | Grants permission to list all the dataset groups | Read | not listed | not listed |
| `forecast:ListDatasetImportJobs` | Grants permission to list all the dataset import jobs | Read | not listed | not listed |
| `forecast:ListDatasets` | Grants permission to list all the datasets | Read | not listed | not listed |
| `forecast:ListExplainabilities` | Grants permission to list all the explainabilities | Read | not listed | not listed |
| `forecast:ListExplainabilityExports` | Grants permission to list all the explainability exports | Read | not listed | not listed |
| `forecast:ListForecastExportJobs` | Grants permission to list all the forecast export jobs | Read | not listed | not listed |
| `forecast:ListForecasts` | Grants permission to list all the forecasts | Read | not listed | not listed |
| `forecast:ListMonitorEvaluations` | Grants permission to list all the monitor evaluation result for a monitor | Read | monitor\* | `aws:ResourceTag/${TagKey}` |
| `forecast:ListMonitors` | Grants permission to list all the monitor resources | Read | not listed | not listed |
| `forecast:ListPredictorBacktestExportJobs` | Grants permission to list all the predictor backtest export jobs | Read | not listed | not listed |
| `forecast:ListPredictors` | Grants permission to list all the predictors | Read | not listed | not listed |
| `forecast:ListTagsForResource` | Grants permission to list the tags for an Amazon Forecast resource | Read | dataset, datasetGroup, datasetImportJob, endpoint, explainability, explainabilityExport, forecast, forecastExport, monitor, predictor, predictorBacktestExportJob, whatIfAnalysis, whatIfForecast, whatIfForecastExport | `aws:ResourceTag/${TagKey}` |
| `forecast:ListWhatIfAnalyses` | Grants permission to list all the what-if analyses | Read | not listed | not listed |
| `forecast:ListWhatIfForecastExports` | Grants permission to list all the what-if forecast exports | Read | not listed | not listed |
| `forecast:ListWhatIfForecasts` | Grants permission to list all the what-if forecasts | Read | not listed | not listed |
| `forecast:QueryForecast` | Grants permission to retrieve a forecast for a single item | Read | forecast\* | `aws:ResourceTag/${TagKey}` |
| `forecast:QueryWhatIfForecast` | Grants permission to retrieve a what-if forecast for a single item | Read | whatIfForecast\* | `aws:ResourceTag/${TagKey}` |
| `forecast:ResumeResource` | Grants permission to resume Amazon Forecast resource jobs | Write | monitor\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:StopResource` | Grants permission to stop Amazon Forecast resource jobs | Write | datasetImportJob\*, endpoint\*, explainability\*, explainabilityExport\*, forecast\*, forecastExport\*, monitor\*, predictor\*, predictorBacktestExportJob\*, whatIfAnalysis\*, whatIfForecast\*, whatIfForecastExport\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:TagResource` | Grants permission to associate the specified tags to a resource | Tagging, Write | dataset, datasetGroup, datasetImportJob, endpoint, explainability, explainabilityExport, forecast, forecastExport, monitor, predictor, predictorBacktestExportJob, whatIfAnalysis, whatIfForecast, whatIfForecastExport | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:UntagResource` | Grants permission to delete the specified tags for a resource | Tagging, Write | dataset, datasetGroup, datasetImportJob, endpoint, explainability, explainabilityExport, forecast, forecastExport, monitor, predictor, predictorBacktestExportJob, whatIfAnalysis, whatIfForecast, whatIfForecastExport | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:UpdateDatasetGroup` | Grants permission to update a dataset group | Write | dataset\*, datasetGroup\* | `aws:ResourceTag/${TagKey}` |
| `forecast:CreateForecastEndpoint` | Grants permission to create an endpoint using a Predictor resource | Write | predictor\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `forecast:DeleteForecastEndpoint` | Grants permission to delete an endpoint resource | Write | endpoint\* | `aws:ResourceTag/${TagKey}` |
| `forecast:DescribeForecastEndpoint` | Grants permission to describe an endpoint resource | Read | endpoint\* | `aws:ResourceTag/${TagKey}` |
| `forecast:GetRecentForecastContext` | Grants permission to get the forecast context of a timeseries for an endpoint | Read | endpoint\* | `aws:ResourceTag/${TagKey}` |
| `forecast:InvokeForecastEndpoint` | Grants permission to invoke the endpoint to get forecast for a timeseries | Read | endpoint\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `algorithm` | `arn:${Partition}:forecast:::algorithm/${ResourceId}` | not listed |
| `dataset` | `arn:${Partition}:forecast:${Region}:${Account}:dataset/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `datasetGroup` | `arn:${Partition}:forecast:${Region}:${Account}:dataset-group/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `datasetImportJob` | `arn:${Partition}:forecast:${Region}:${Account}:dataset-import-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `endpoint` | `arn:${Partition}:forecast:${Region}:${Account}:forecast-endpoint/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `explainability` | `arn:${Partition}:forecast:${Region}:${Account}:explainability/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `explainabilityExport` | `arn:${Partition}:forecast:${Region}:${Account}:explainability-export/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `forecast` | `arn:${Partition}:forecast:${Region}:${Account}:forecast/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `forecastExport` | `arn:${Partition}:forecast:${Region}:${Account}:forecast-export-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `monitor` | `arn:${Partition}:forecast:${Region}:${Account}:monitor/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `predictor` | `arn:${Partition}:forecast:${Region}:${Account}:predictor/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `predictorBacktestExportJob` | `arn:${Partition}:forecast:${Region}:${Account}:predictor-backtest-export-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `whatIfAnalysis` | `arn:${Partition}:forecast:${Region}:${Account}:what-if-analysis/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `whatIfForecast` | `arn:${Partition}:forecast:${Region}:${Account}:what-if-forecast/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `whatIfForecastExport` | `arn:${Partition}:forecast:${Region}:${Account}:what-if-forecast-export/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateAutoPredictor` | `forecast` | `forecast:CreateAutoPredictor`, `forecast:TagResource`, `iam:PassRole` |
| `CreateDataset` | `forecast` | `forecast:CreateDataset`, `forecast:TagResource`, `iam:PassRole` |
| `CreateDatasetGroup` | `forecast` | `forecast:CreateDatasetGroup`, `forecast:TagResource` |
| `CreateDatasetImportJob` | `forecast` | `forecast:CreateDatasetImportJob`, `forecast:TagResource`, `iam:PassRole` |
| `CreateExplainability` | `forecast` | `forecast:CreateExplainability`, `forecast:TagResource` |
| `CreateExplainabilityExport` | `forecast` | `forecast:CreateExplainabilityExport`, `forecast:TagResource`, `iam:PassRole` |
| `CreateForecast` | `forecast` | `forecast:CreateForecast`, `forecast:TagResource` |
| `CreateForecastExportJob` | `forecast` | `forecast:CreateForecastExportJob`, `forecast:TagResource`, `iam:PassRole` |
| `CreateMonitor` | `forecast` | `forecast:CreateMonitor`, `forecast:TagResource` |
| `CreatePredictor` | `forecast` | `forecast:CreatePredictor`, `forecast:TagResource`, `iam:PassRole` |
| `CreatePredictorBacktestExportJob` | `forecast` | `forecast:CreatePredictorBacktestExportJob`, `forecast:TagResource`, `iam:PassRole` |
| `CreateWhatIfAnalysis` | `forecast` | `forecast:CreateWhatIfAnalysis`, `forecast:TagResource` |
| `DeleteDataset` | `forecast` | `forecast:DeleteDataset` |
| `DeleteDatasetGroup` | `forecast` | `forecast:DeleteDatasetGroup` |
| `DeleteDatasetImportJob` | `forecast` | `forecast:DeleteDatasetImportJob` |
| `DeleteExplainability` | `forecast` | `forecast:DeleteExplainability` |
| `DeleteExplainabilityExport` | `forecast` | `forecast:DeleteExplainabilityExport` |
| `DeleteForecast` | `forecast` | `forecast:DeleteForecast` |
| `DeleteForecastExportJob` | `forecast` | `forecast:DeleteForecastExportJob` |
| `DeleteMonitor` | `forecast` | `forecast:DeleteMonitor` |
| `DeletePredictor` | `forecast` | `forecast:DeletePredictor` |
| `DeletePredictorBacktestExportJob` | `forecast` | `forecast:DeletePredictorBacktestExportJob` |
| `DeleteResourceTree` | `forecast` | `forecast:DeleteResourceTree` |
| `DeleteWhatIfAnalysis` | `forecast` | `forecast:DeleteWhatIfAnalysis` |
| `DescribeAutoPredictor` | `forecast` | `forecast:DescribeAutoPredictor` |
| `DescribeDataset` | `forecast` | `forecast:DescribeDataset` |
| `DescribeDatasetGroup` | `forecast` | `forecast:DescribeDatasetGroup` |
| `DescribeDatasetImportJob` | `forecast` | `forecast:DescribeDatasetImportJob` |
| `DescribeExplainability` | `forecast` | `forecast:DescribeExplainability` |
| `DescribeExplainabilityExport` | `forecast` | `forecast:DescribeExplainabilityExport` |
| `DescribeForecast` | `forecast` | `forecast:DescribeForecast` |
| `DescribeForecastExportJob` | `forecast` | `forecast:DescribeForecastExportJob` |
| `DescribeMonitor` | `forecast` | `forecast:DescribeMonitor` |
| `DescribePredictor` | `forecast` | `forecast:DescribePredictor` |
| `DescribePredictorBacktestExportJob` | `forecast` | `forecast:DescribePredictorBacktestExportJob` |
| `DescribeWhatIfAnalysis` | `forecast` | `forecast:DescribeWhatIfAnalysis` |
| `DescribeWhatIfForecast` | `forecast` | `forecast:DescribeWhatIfForecast` |
| `DescribeWhatIfForecastExport` | `forecast` | `forecast:DescribeWhatIfForecastExport` |
| `GetAccuracyMetrics` | `forecast` | `forecast:GetAccuracyMetrics` |
| `ListDatasetGroups` | `forecast` | `forecast:ListDatasetGroups` |
| `ListDatasetImportJobs` | `forecast` | `forecast:ListDatasetImportJobs` |
| `ListDatasets` | `forecast` | `forecast:ListDatasets` |
| `ListExplainabilities` | `forecast` | `forecast:ListExplainabilities` |
| `ListExplainabilityExports` | `forecast` | `forecast:ListExplainabilityExports` |
| `ListForecastExportJobs` | `forecast` | `forecast:ListForecastExportJobs` |
| `ListForecasts` | `forecast` | `forecast:ListForecasts` |
| `ListMonitorEvaluations` | `forecast` | `forecast:ListMonitorEvaluations` |
| `ListMonitors` | `forecast` | `forecast:ListMonitors` |
| `ListPredictorBacktestExportJobs` | `forecast` | `forecast:ListPredictorBacktestExportJobs` |
| `ListPredictors` | `forecast` | `forecast:ListPredictors` |
| `ListTagsForResource` | `forecast` | `forecast:ListTagsForResource` |
| `ListWhatIfAnalyses` | `forecast` | `forecast:ListWhatIfAnalyses` |
| `ListWhatIfForecastExports` | `forecast` | `forecast:ListWhatIfForecastExports` |
| `ListWhatIfForecasts` | `forecast` | `forecast:ListWhatIfForecasts` |
| `ResumeResource` | `forecast` | `forecast:ResumeResource` |
| `StopResource` | `forecast` | `forecast:StopResource` |
| `TagResource` | `forecast` | `forecast:TagResource` |
| `UntagResource` | `forecast` | `forecast:UntagResource` |
| `UpdateDatasetGroup` | `forecast` | `forecast:UpdateDatasetGroup` |
| `QueryForecast` | `forecastquery` | `forecast:QueryForecast` |
| `QueryWhatIfForecast` | `forecastquery` | `forecast:QueryWhatIfForecast` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_forecast.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/forecast/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/forecast/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 61 entries for this prefix (the rows of "API operations and the actions they authorize"). For 4 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)

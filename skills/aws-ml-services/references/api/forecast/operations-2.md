---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/forecast/service/2018-06-26/forecast-2018-06-26.json
---

# Amazon Forecast Service operations (forecast) (part 2/2)

## Signature / Usage

Operations of `forecast` (sdkId `forecast`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListTagsForResource`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonForecast.ListTagsForResource
```

## Options / Props

### `ListTagsForResource`

- Lists the tags for an Amazon Forecast resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListTagsForResource`
- CLI: `aws forecast list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `forecast`)
- IAM actions: `forecast:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The tags for the resource. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListWhatIfAnalyses`

- Returns a list of what-if analyses created using the CreateWhatIfAnalysis operation. For each what-if analysis, this operation returns a summary of its properties, including its Amazon Resource Name (ARN). You can retrieve the complete set of properties by using the what-if analysis ARN with the DescribeWhatIfAnalysis operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListWhatIfAnalyses`
- CLI: `aws forecast list-what-if-analyses`
- boto3: `list_what_if_analyses` (client `forecast`)
- IAM actions: `forecast:ListWhatIfAnalyses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `WhatIfAnalyses`, pageSize `MaxResults`
- Idempotent

Request (`ListWhatIfAnalysesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items to return in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, you provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the what-if analysis jobs that match the statement from the list, respectively. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`. To include the what-if analysis jobs that match the statement, specify `IS`. To exclude matching what-if analysis jobs, specify `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. Valid values are `WhatIfAnalysisArn` and `Status`.<br>- `Value` - The value to match.<br>For example, to list all jobs that export a forecast named electricityWhatIf, specify the following filter:<br>`"Filters": [ { "Condition": "IS", "Key": "WhatIfAnalysisArn", "Value": "arn:aws:forecast:us-west-2:<acct-id>:forecast/electricityWhatIf" } ]` |

Response (`ListWhatIfAnalysesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WhatIfAnalyses` | list<[WhatIfAnalysisSummary](shapes-1.md#whatifanalysissummary)> |  | An array of `WhatIfAnalysisSummary` objects that describe the matched analyses. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | If the response is truncated, Forecast returns this token. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListWhatIfForecastExports`

- Returns a list of what-if forecast exports created using the CreateWhatIfForecastExport operation. For each what-if forecast export, this operation returns a summary of its properties, including its Amazon Resource Name (ARN). You can retrieve the complete set of properties by using the what-if forecast export ARN with the DescribeWhatIfForecastExport operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListWhatIfForecastExports`
- CLI: `aws forecast list-what-if-forecast-exports`
- boto3: `list_what_if_forecast_exports` (client `forecast`)
- IAM actions: `forecast:ListWhatIfForecastExports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `WhatIfForecastExports`, pageSize `MaxResults`
- Idempotent

Request (`ListWhatIfForecastExportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items to return in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, you provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the what-if forecast export jobs that match the statement from the list, respectively. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`. To include the forecast export jobs that match the statement, specify `IS`. To exclude matching forecast export jobs, specify `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. Valid values are `WhatIfForecastExportArn` and `Status`.<br>- `Value` - The value to match.<br>For example, to list all jobs that export a forecast named electricityWIFExport, specify the following filter:<br>`"Filters": [ { "Condition": "IS", "Key": "WhatIfForecastExportArn", "Value": "arn:aws:forecast:us-west-2:<acct-id>:forecast/electricityWIFExport" } ]` |

Response (`ListWhatIfForecastExportsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WhatIfForecastExports` | list<[WhatIfForecastExportSummary](shapes-1.md#whatifforecastexportsummary)> |  | An array of `WhatIfForecastExports` objects that describe the matched forecast exports. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | If the response is truncated, Forecast returns this token. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListWhatIfForecasts`

- Returns a list of what-if forecasts created using the CreateWhatIfForecast operation. For each what-if forecast, this operation returns a summary of its properties, including its Amazon Resource Name (ARN). You can retrieve the complete set of properties by using the what-if forecast ARN with the DescribeWhatIfForecast operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListWhatIfForecasts`
- CLI: `aws forecast list-what-if-forecasts`
- boto3: `list_what_if_forecasts` (client `forecast`)
- IAM actions: `forecast:ListWhatIfForecasts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `WhatIfForecasts`, pageSize `MaxResults`
- Idempotent

Request (`ListWhatIfForecastsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items to return in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, you provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the what-if forecast export jobs that match the statement from the list, respectively. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`. To include the forecast export jobs that match the statement, specify `IS`. To exclude matching forecast export jobs, specify `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. Valid values are `WhatIfForecastArn` and `Status`.<br>- `Value` - The value to match.<br>For example, to list all jobs that export a forecast named electricityWhatIfForecast, specify the following filter:<br>`"Filters": [ { "Condition": "IS", "Key": "WhatIfForecastArn", "Value": "arn:aws:forecast:us-west-2:<acct-id>:forecast/electricityWhatIfForecast" } ]` |

Response (`ListWhatIfForecastsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WhatIfForecasts` | list<[WhatIfForecastSummary](shapes-1.md#whatifforecastsummary)> |  | An array of `WhatIfForecasts` objects that describe the matched forecasts. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ResumeResource`

- Resumes a stopped monitor resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ResumeResource`
- CLI: `aws forecast resume-resource`
- boto3: `resume_resource` (client `forecast`)
- IAM actions: `forecast:ResumeResource`
- Idempotent

Request (`ResumeResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the monitor resource to resume. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StopResource`

- Stops a resource.<br>The resource undergoes the following states: `CREATE_STOPPING` and `CREATE_STOPPED`. You cannot resume a resource once it has been stopped.<br>This operation can be applied to the following resources (and their corresponding child resources):<br>- Dataset Import Job<br>- Predictor Job<br>- Forecast Job<br>- Forecast Export Job<br>- Predictor Backtest Export Job<br>- Explainability Job<br>- Explainability Export Job
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.StopResource`
- CLI: `aws forecast stop-resource`
- boto3: `stop_resource` (client `forecast`)
- IAM actions: `forecast:StopResource`
- Idempotent

Request (`StopResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) that identifies the resource to stop. The supported ARNs are `DatasetImportJobArn`, `PredictorArn`, `PredictorBacktestExportJobArn`, `ForecastArn`, `ForecastExportJobArn`, `ExplainabilityArn`, and `ExplainabilityExportArn`. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Associates the specified tags to a resource with the specified `resourceArn`. If existing tags on a resource are not specified in the request parameters, they are not changed. When a resource is deleted, the tags associated with that resource are also deleted.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.TagResource`
- CLI: `aws forecast tag-resource`
- boto3: `tag_resource` (client `forecast`)
- IAM actions: `forecast:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags to add to the resource. A tag is an array of key-value pairs.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for keys as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, then Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Deletes the specified tags from a resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.UntagResource`
- CLI: `aws forecast untag-resource`
- boto3: `untag_resource` (client `forecast`)
- IAM actions: `forecast:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. |
| `TagKeys` | list<string> | yes | length 0..200 | The keys of the tags to be removed. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateDatasetGroup`

- Replaces the datasets in a dataset group with the specified datasets.<br>Note:<br>The `Status` of the dataset group must be `ACTIVE` before you can use the dataset group to create a predictor. Use the [DescribeDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDatasetGroup.html) operation to get the status.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.UpdateDatasetGroup`
- CLI: `aws forecast update-dataset-group`
- boto3: `update_dataset_group` (client `forecast`)
- IAM actions: `forecast:UpdateDatasetGroup`
- Idempotent

Request (`UpdateDatasetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the dataset group. |
| `DatasetArns` | list<string> | yes |  | An array of the Amazon Resource Names (ARNs) of the datasets to add to the dataset group. |

Response (`UpdateDatasetGroupResponse`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/forecast/service/2018-06-26/forecast-2018-06-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_forecast.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/forecast/2018-06-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/forecast/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

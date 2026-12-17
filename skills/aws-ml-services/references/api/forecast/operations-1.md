---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/forecast/service/2018-06-26/forecast-2018-06-26.json
---

# Amazon Forecast Service operations (forecast) (part 1/2)

## Signature / Usage

Operations of `forecast` (sdkId `forecast`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateAutoPredictor`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonForecast.CreateAutoPredictor
```

## Options / Props

### `CreateAutoPredictor`

- Creates an Amazon Forecast predictor.<br>Amazon Forecast creates predictors with AutoPredictor, which involves applying the optimal combination of algorithms to each time series in your datasets. You can use CreateAutoPredictor to create new predictors or upgrade/retrain existing predictors.<br>Creating new predictors<br>The following parameters are required when creating a new predictor:<br>- `PredictorName` - A unique name for the predictor.<br>- `DatasetGroupArn` - The ARN of the dataset group used to train the predictor.<br>- `ForecastFrequency` - The granularity of your forecasts (hourly, daily, weekly, etc).<br>- `ForecastHorizon` - The number of time-steps that the model predicts. The forecast horizon is also called the prediction length.<br>When creating a new predictor, do not specify a value for `ReferencePredictorArn`.<br>Upgrading and retraining predictors<br>The following parameters are required when retraining or upgrading a predictor:<br>- `PredictorName` - A unique name for the predictor.<br>- `ReferencePredictorArn` - The ARN of the predictor to retrain or upgrade.<br>When upgrading or retraining a predictor, only specify values for the `ReferencePredictorArn` and `PredictorName`.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateAutoPredictor`
- CLI: `aws forecast create-auto-predictor`
- boto3: `create_auto_predictor` (client `forecast`)
- IAM actions: `forecast:CreateAutoPredictor`, `forecast:TagResource`, `iam:PassRole`

Request (`CreateAutoPredictorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | A unique name for the predictor |
| `ForecastHorizon` | integer | no |  | The number of time-steps that the model predicts. The forecast horizon is also called the prediction length.<br>The maximum forecast horizon is the lesser of 500 time-steps or 1/4 of the TARGET_TIME_SERIES dataset length. If you are retraining an existing AutoPredictor, then the maximum forecast horizon is the lesser of 500 time-steps or 1/3 of the TARGET_TIME_SERIES dataset length.<br>If you are upgrading to an AutoPredictor or retraining an existing AutoPredictor, you cannot update the forecast horizon parameter. You can meet this requirement by providing longer time-series in the dataset. |
| `ForecastTypes` | list<string> | no | length 1..20 | The forecast types used to train a predictor. You can specify up to five forecast types. Forecast types can be quantiles from 0.01 to 0.99, by increments of 0.01 or higher. You can also specify the mean forecast with `mean`. |
| `ForecastDimensions` | list<string> | no | length 1..10 | An array of dimension (field) names that specify how to group the generated forecast.<br>For example, if you are generating forecasts for item sales across all your stores, and your dataset contains a `store_id` field, you would specify `store_id` as a dimension to group sales forecasts for each store. |
| `ForecastFrequency` | string | no | length 1..5; pattern `^Y\|M\|W\|D\|H\|30min\|15min\|10min\|5min\|1min$` | The frequency of predictions in a forecast.<br>Valid intervals are an integer followed by Y (Year), M (Month), W (Week), D (Day), H (Hour), and min (Minute). For example, "1D" indicates every day and "15min" indicates every 15 minutes. You cannot specify a value that would overlap with the next larger frequency. That means, for example, you cannot specify a frequency of 60 minutes, because that is equivalent to 1 hour. The valid values for each frequency are the following:<br>- Minute - 1-59<br>- Hour - 1-23<br>- Day - 1-6<br>- Week - 1-4<br>- Month - 1-11<br>- Year - 1<br>Thus, if you want every other week forecasts, specify "2W". Or, if you want quarterly forecasts, you specify "3M".<br>The frequency must be greater than or equal to the TARGET_TIME_SERIES dataset frequency.<br>When a RELATED_TIME_SERIES dataset is provided, the frequency must be equal to the RELATED_TIME_SERIES dataset frequency. |
| `DataConfig` | [DataConfig](shapes-1.md#dataconfig) | no |  | The data configuration for your dataset group and any additional datasets. |
| `EncryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) | no |  |  |
| `ReferencePredictorArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the predictor to retrain or upgrade. This parameter is only used when retraining or upgrading a predictor. When creating a new predictor, do not specify a value for this parameter.<br>When upgrading or retraining a predictor, only specify values for the `ReferencePredictorArn` and `PredictorName`. The value for `PredictorName` must be a unique predictor name. |
| `OptimizationMetric` | [OptimizationMetric](shapes-1.md#optimizationmetric) | no |  | The accuracy metric used to optimize the predictor. |
| `ExplainPredictor` | boolean | no |  | Create an Explainability resource for the predictor. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Optional metadata to help you categorize and organize your predictors. Each tag consists of a key and an optional value, both of which you define. Tag keys and values are case sensitive.<br>The following restrictions apply to tags:<br>- For each resource, each tag key must be unique and each tag key must have one value.<br>- Maximum number of tags per resource: 50.<br>- Maximum key length: 128 Unicode characters in UTF-8.<br>- Maximum value length: 256 Unicode characters in UTF-8.<br>- Accepted characters: all letters and numbers, spaces representable in UTF-8, and + - = . \_ : / @. If your tagging schema is used across other services and resources, the character restrictions of those services also apply.<br>- Key prefixes cannot include any upper or lowercase combination of `aws:` or `AWS:`. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit. You cannot edit or delete tag keys with this prefix. |
| `MonitorConfig` | [MonitorConfig](shapes-1.md#monitorconfig) | no |  | The configuration details for predictor monitoring. Provide a name for the monitor resource to enable predictor monitoring.<br>Predictor monitoring allows you to see how your predictor's performance changes over time. For more information, see [Predictor Monitoring](https://docs.aws.amazon.com/forecast/latest/dg/predictor-monitoring.html). |
| `TimeAlignmentBoundary` | [TimeAlignmentBoundary](shapes-1.md#timealignmentboundary) | no |  | The time boundary Forecast uses to align and aggregate any data that doesn't align with your forecast frequency. Provide the unit of time and the time boundary as a key value pair. For more information on specifying a time boundary, see [Specifying a Time Boundary](https://docs.aws.amazon.com/forecast/latest/dg/data-aggregation.html#specifying-time-boundary). If you don't provide a time boundary, Forecast uses a set of [Default Time Boundaries](https://docs.aws.amazon.com/forecast/latest/dg/data-aggregation.html#default-time-boundaries). |

Response (`CreateAutoPredictorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PredictorArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateDataset`

- Creates an Amazon Forecast dataset. The information about the dataset that you provide helps Forecast understand how to consume the data for model training. This includes the following:<br>- `DataFrequency` - How frequently your historical time-series data is collected.<br>- `Domain` and `DatasetType` - Each dataset has an associated dataset domain and a type within the domain. Amazon Forecast provides a list of predefined domains and types within each domain. For each unique dataset domain and type within the domain, Amazon Forecast requires your data to include a minimum set of predefined fields.<br>- `Schema` - A schema specifies the fields in the dataset, including the field name and data type.<br>After creating a dataset, you import your training data into it and add the dataset to a dataset group. You use the dataset group to create a predictor. For more information, see [Importing datasets](https://docs.aws.amazon.com/forecast/latest/dg/howitworks-datasets-groups.html).<br>To get a list of all your datasets, use the [ListDatasets](https://docs.aws.amazon.com/forecast/latest/dg/API_ListDatasets.html) operation.<br>For example Forecast datasets, see the [Amazon Forecast Sample GitHub repository](https://github.com/aws-samples/amazon-forecast-samples).<br>Note:<br>The `Status` of a dataset must be `ACTIVE` before you can import training data. Use the [DescribeDataset](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDataset.html) operation to get the status.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateDataset`
- CLI: `aws forecast create-dataset`
- boto3: `create_dataset` (client `forecast`)
- IAM actions: `forecast:CreateDataset`, `forecast:TagResource`, `iam:PassRole`

Request (`CreateDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | A name for the dataset. |
| `Domain` | [Domain](shapes-1.md#domain) | yes |  | The domain associated with the dataset. When you add a dataset to a dataset group, this value and the value specified for the `Domain` parameter of the [CreateDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDatasetGroup.html) operation must match.<br>The `Domain` and `DatasetType` that you choose determine the fields that must be present in the training data that you import to the dataset. For example, if you choose the `RETAIL` domain and `TARGET_TIME_SERIES` as the `DatasetType`, Amazon Forecast requires `item_id`, `timestamp`, and `demand` fields to be present in your data. For more information, see [Importing datasets](https://docs.aws.amazon.com/forecast/latest/dg/howitworks-datasets-groups.html). |
| `DatasetType` | [DatasetType](shapes-1.md#datasettype) | yes |  | The dataset type. Valid values depend on the chosen `Domain`. |
| `DataFrequency` | string | no | length 1..5; pattern `^Y\|M\|W\|D\|H\|30min\|15min\|10min\|5min\|1min$` | The frequency of data collection. This parameter is required for RELATED_TIME_SERIES datasets.<br>Valid intervals are an integer followed by Y (Year), M (Month), W (Week), D (Day), H (Hour), and min (Minute). For example, "1D" indicates every day and "15min" indicates every 15 minutes. You cannot specify a value that would overlap with the next larger frequency. That means, for example, you cannot specify a frequency of 60 minutes, because that is equivalent to 1 hour. The valid values for each frequency are the following:<br>- Minute - 1-59<br>- Hour - 1-23<br>- Day - 1-6<br>- Week - 1-4<br>- Month - 1-11<br>- Year - 1<br>Thus, if you want every other week forecasts, specify "2W". Or, if you want quarterly forecasts, you specify "3M". |
| `Schema` | [Schema](shapes-1.md#schema) | yes |  | The schema for the dataset. The schema attributes and their order must match the fields in your data. The dataset `Domain` and `DatasetType` that you choose determine the minimum required fields in your training data. For information about the required fields for a specific dataset domain and type, see [Dataset Domains and Dataset Types](https://docs.aws.amazon.com/forecast/latest/dg/howitworks-domains-ds-types.html). |
| `EncryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) | no |  | An Key Management Service (KMS) key and the Identity and Access Management (IAM) role that Amazon Forecast can assume to access the key. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The optional metadata that you apply to the dataset to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for keys as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, then Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit. |

Response (`CreateDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception)

### `CreateDatasetGroup`

- Creates a dataset group, which holds a collection of related datasets. You can add datasets to the dataset group when you create the dataset group, or later by using the [UpdateDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_UpdateDatasetGroup.html) operation.<br>After creating a dataset group and adding datasets, you use the dataset group when you create a predictor. For more information, see [Dataset groups](https://docs.aws.amazon.com/forecast/latest/dg/howitworks-datasets-groups.html).<br>To get a list of all your datasets groups, use the [ListDatasetGroups](https://docs.aws.amazon.com/forecast/latest/dg/API_ListDatasetGroups.html) operation.<br>Note:<br>The `Status` of a dataset group must be `ACTIVE` before you can use the dataset group to create a predictor. To get the status, use the [DescribeDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDatasetGroup.html) operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateDatasetGroup`
- CLI: `aws forecast create-dataset-group`
- boto3: `create_dataset_group` (client `forecast`)
- IAM actions: `forecast:CreateDatasetGroup`, `forecast:TagResource`

Request (`CreateDatasetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | A name for the dataset group. |
| `Domain` | [Domain](shapes-1.md#domain) | yes |  | The domain associated with the dataset group. When you add a dataset to a dataset group, this value and the value specified for the `Domain` parameter of the [CreateDataset](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDataset.html) operation must match.<br>The `Domain` and `DatasetType` that you choose determine the fields that must be present in training data that you import to a dataset. For example, if you choose the `RETAIL` domain and `TARGET_TIME_SERIES` as the `DatasetType`, Amazon Forecast requires that `item_id`, `timestamp`, and `demand` fields are present in your data. For more information, see [Dataset groups](https://docs.aws.amazon.com/forecast/latest/dg/howitworks-datasets-groups.html). |
| `DatasetArns` | list<string> | no |  | An array of Amazon Resource Names (ARNs) of the datasets that you want to include in the dataset group. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The optional metadata that you apply to the dataset group to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for keys as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, then Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit. |

Response (`CreateDatasetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetGroupArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateDatasetImportJob`

- Imports your training data to an Amazon Forecast dataset. You provide the location of your training data in an Amazon Simple Storage Service (Amazon S3) bucket and the Amazon Resource Name (ARN) of the dataset that you want to import the data to.<br>You must specify a [DataSource](https://docs.aws.amazon.com/forecast/latest/dg/API_DataSource.html) object that includes an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the data, as Amazon Forecast makes a copy of your data and processes it in an internal Amazon Web Services system. For more information, see [Set up permissions](https://docs.aws.amazon.com/forecast/latest/dg/aws-forecast-iam-roles.html).<br>The training data must be in CSV or Parquet format. The delimiter must be a comma (,).<br>You can specify the path to a specific file, the S3 bucket, or to a folder in the S3 bucket. For the latter two cases, Amazon Forecast imports all files up to the limit of 10,000 files.<br>Because dataset imports are not aggregated, your most recent dataset import is the one that is used when training a predictor or generating a forecast. Make sure that your most recent dataset import contains all of the data you want to model off of, and not just the new data collected since the previous import.<br>To get a list of all your dataset import jobs, filtered by specified criteria, use the [ListDatasetImportJobs](https://docs.aws.amazon.com/forecast/latest/dg/API_ListDatasetImportJobs.html) operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateDatasetImportJob`
- CLI: `aws forecast create-dataset-import-job`
- boto3: `create_dataset_import_job` (client `forecast`)
- IAM actions: `forecast:CreateDatasetImportJob`, `forecast:TagResource`, `iam:PassRole`

Request (`CreateDatasetImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetImportJobName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name for the dataset import job. We recommend including the current timestamp in the name, for example, `20190721DatasetImport`. This can help you avoid getting a `ResourceAlreadyExistsException` exception. |
| `DatasetArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Amazon Forecast dataset that you want to import data to. |
| `DataSource` | [DataSource](shapes-1.md#datasource) | yes |  | The location of the training data to import and an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the data. The training data must be stored in an Amazon S3 bucket.<br>If encryption is used, `DataSource` must include an Key Management Service (KMS) key and the IAM role must allow Amazon Forecast permission to access the key. The KMS key and IAM role must match those specified in the `EncryptionConfig` parameter of the [CreateDataset](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDataset.html) operation. |
| `TimestampFormat` | string | no | length 0..256; pattern `^[a-zA-Z0-9\-\:\.\,\'\s]+$` | The format of timestamps in the dataset. The format that you specify depends on the `DataFrequency` specified when the dataset was created. The following formats are supported<br>- "yyyy-MM-dd"<br>For the following data frequencies: Y, M, W, and D<br>- "yyyy-MM-dd HH:mm:ss"<br>For the following data frequencies: H, 30min, 15min, and 1min; and optionally, for: Y, M, W, and D<br>If the format isn't specified, Amazon Forecast expects the format to be "yyyy-MM-dd HH:mm:ss". |
| `TimeZone` | string | no | length 0..256; pattern `^[a-zA-Z0-9\/\+\-\_]+$` | A single time zone for every item in your dataset. This option is ideal for datasets with all timestamps within a single time zone, or if all timestamps are normalized to a single time zone.<br>Refer to the [Joda-Time API](http://joda-time.sourceforge.net/timezones.html) for a complete list of valid time zone names. |
| `UseGeolocationForTimeZone` | boolean | no | model default `false` | Automatically derive time zone information from the geolocation attribute. This option is ideal for datasets that contain timestamps in multiple time zones and those timestamps are expressed in local time. |
| `GeolocationFormat` | string | no | length 0..256; pattern `^[a-zA-Z0-9_]+$` | The format of the geolocation attribute. The geolocation attribute can be formatted in one of two ways:<br>- `LAT_LONG` - the latitude and longitude in decimal format (Example: 47.61\_-122.33).<br>- `CC_POSTALCODE` (US Only) - the country code (US), followed by the 5-digit ZIP code (Example: US_98121). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The optional metadata that you apply to the dataset import job to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for keys as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, then Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit. |
| `Format` | string | no | length 0..7; pattern `^CSV\|PARQUET$` | The format of the imported data, CSV or PARQUET. The default value is CSV. |
| `ImportMode` | [ImportMode](shapes-1.md#importmode) | no |  | Specifies whether the dataset import job is a `FULL` or `INCREMENTAL` import. A `FULL` dataset import replaces all of the existing data with the newly imported data. An `INCREMENTAL` import appends the imported data to the existing data. |

Response (`CreateDatasetImportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetImportJobArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset import job. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateExplainability`

- Note:<br>Explainability is only available for Forecasts and Predictors generated from an AutoPredictor (CreateAutoPredictor)<br>Creates an Amazon Forecast Explainability.<br>Explainability helps you better understand how the attributes in your datasets impact forecast. Amazon Forecast uses a metric called Impact scores to quantify the relative impact of each attribute and determine whether they increase or decrease forecast values.<br>To enable Forecast Explainability, your predictor must include at least one of the following: related time series, item metadata, or additional datasets like Holidays and the Weather Index.<br>CreateExplainability accepts either a Predictor ARN or Forecast ARN. To receive aggregated Impact scores for all time series and time points in your datasets, provide a Predictor ARN. To receive Impact scores for specific time series and time points, provide a Forecast ARN.<br>CreateExplainability with a Predictor ARN<br>Note:<br>You can only have one Explainability resource per predictor. If you already enabled `ExplainPredictor` in CreateAutoPredictor, that predictor already has an Explainability resource.<br>The following parameters are required when providing a Predictor ARN:<br>- `ExplainabilityName` - A unique name for the Explainability.<br>- `ResourceArn` - The Arn of the predictor.<br>- `TimePointGranularity` - Must be set to “ALL”.<br>- `TimeSeriesGranularity` - Must be set to “ALL”.<br>Do not specify a value for the following parameters:<br>- `DataSource` - Only valid when TimeSeriesGranularity is “SPECIFIC”.<br>- `Schema` - Only valid when TimeSeriesGranularity is “SPECIFIC”.<br>- `StartDateTime` - Only valid when TimePointGranularity is “SPECIFIC”.<br>- `EndDateTime` - Only valid when TimePointGranularity is “SPECIFIC”.<br>CreateExplainability with a Forecast ARN<br>Note:<br>You can specify a maximum of 50 time series and 500 time points.<br>The following parameters are required when providing a Predictor ARN:<br>- `ExplainabilityName` - A unique name for the Explainability.<br>- `ResourceArn` - The Arn of the forecast.<br>- `TimePointGranularity` - Either “ALL” or “SPECIFIC”.<br>- `TimeSeriesGranularity` - Either “ALL” or “SPECIFIC”.<br>If you set TimeSeriesGranularity to “SPECIFIC”, you must also provide the following:<br>- `DataSource` - The S3 location of the CSV file specifying your time series.<br>- `Schema` - The Schema defines the attributes and attribute types listed in the Data Source.<br>If you set TimePointGranularity to “SPECIFIC”, you must also provide the following:<br>- `StartDateTime` - The first timestamp in the range of time points.<br>- `EndDateTime` - The last timestamp in the range of time points.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateExplainability`
- CLI: `aws forecast create-explainability`
- boto3: `create_explainability` (client `forecast`)
- IAM actions: `forecast:CreateExplainability`, `forecast:TagResource`

Request (`CreateExplainabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExplainabilityName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | A unique name for the Explainability. |
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Predictor or Forecast used to create the Explainability. |
| `ExplainabilityConfig` | [ExplainabilityConfig](shapes-1.md#explainabilityconfig) | yes |  | The configuration settings that define the granularity of time series and time points for the Explainability. |
| `DataSource` | [DataSource](shapes-1.md#datasource) | no |  |  |
| `Schema` | [Schema](shapes-1.md#schema) | no |  |  |
| `EnableVisualization` | boolean | no |  | Create an Explainability visualization that is viewable within the Amazon Web Services console. |
| `StartDateTime` | string | no | length 0..19; pattern `^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}$` | If `TimePointGranularity` is set to `SPECIFIC`, define the first point for the Explainability.<br>Use the following timestamp format: yyyy-MM-ddTHH:mm:ss (example: 2015-01-01T20:00:00) |
| `EndDateTime` | string | no | length 0..19; pattern `^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}$` | If `TimePointGranularity` is set to `SPECIFIC`, define the last time point for the Explainability.<br>Use the following timestamp format: yyyy-MM-ddTHH:mm:ss (example: 2015-01-01T20:00:00) |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Optional metadata to help you categorize and organize your resources. Each tag consists of a key and an optional value, both of which you define. Tag keys and values are case sensitive.<br>The following restrictions apply to tags:<br>- For each resource, each tag key must be unique and each tag key must have one value.<br>- Maximum number of tags per resource: 50.<br>- Maximum key length: 128 Unicode characters in UTF-8.<br>- Maximum value length: 256 Unicode characters in UTF-8.<br>- Accepted characters: all letters and numbers, spaces representable in UTF-8, and + - = . \_ : / @. If your tagging schema is used across other services and resources, the character restrictions of those services also apply.<br>- Key prefixes cannot include any upper or lowercase combination of `aws:` or `AWS:`. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit. You cannot edit or delete tag keys with this prefix. |

Response (`CreateExplainabilityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExplainabilityArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explainability. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateExplainabilityExport`

- Exports an Explainability resource created by the CreateExplainability operation. Exported files are exported to an Amazon Simple Storage Service (Amazon S3) bucket.<br>You must specify a DataDestination object that includes an Amazon S3 bucket and an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the Amazon S3 bucket. For more information, see aws-forecast-iam-roles.<br>Note:<br>The `Status` of the export job must be `ACTIVE` before you can access the export in your Amazon S3 bucket. To get the status, use the DescribeExplainabilityExport operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateExplainabilityExport`
- CLI: `aws forecast create-explainability-export`
- boto3: `create_explainability_export` (client `forecast`)
- IAM actions: `forecast:CreateExplainabilityExport`, `forecast:TagResource`, `iam:PassRole`

Request (`CreateExplainabilityExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExplainabilityExportName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | A unique name for the Explainability export. |
| `ExplainabilityArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explainability to export. |
| `Destination` | [DataDestination](shapes-1.md#datadestination) | yes |  |  |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Optional metadata to help you categorize and organize your resources. Each tag consists of a key and an optional value, both of which you define. Tag keys and values are case sensitive.<br>The following restrictions apply to tags:<br>- For each resource, each tag key must be unique and each tag key must have one value.<br>- Maximum number of tags per resource: 50.<br>- Maximum key length: 128 Unicode characters in UTF-8.<br>- Maximum value length: 256 Unicode characters in UTF-8.<br>- Accepted characters: all letters and numbers, spaces representable in UTF-8, and + - = . \_ : / @. If your tagging schema is used across other services and resources, the character restrictions of those services also apply.<br>- Key prefixes cannot include any upper or lowercase combination of `aws:` or `AWS:`. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit. You cannot edit or delete tag keys with this prefix. |
| `Format` | string | no | length 0..7; pattern `^CSV\|PARQUET$` | The format of the exported data, CSV or PARQUET. |

Response (`CreateExplainabilityExportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExplainabilityExportArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the export. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateForecast`

- Creates a forecast for each item in the `TARGET_TIME_SERIES` dataset that was used to train the predictor. This is known as inference. To retrieve the forecast for a single item at low latency, use the operation. To export the complete forecast into your Amazon Simple Storage Service (Amazon S3) bucket, use the CreateForecastExportJob operation.<br>The range of the forecast is determined by the `ForecastHorizon` value, which you specify in the CreatePredictor request. When you query a forecast, you can request a specific date range within the forecast.<br>To get a list of all your forecasts, use the ListForecasts operation.<br>Note:<br>The forecasts generated by Amazon Forecast are in the same time zone as the dataset that was used to create the predictor.<br>For more information, see howitworks-forecast.<br>Note:<br>The `Status` of the forecast must be `ACTIVE` before you can query or export the forecast. Use the DescribeForecast operation to get the status.<br>By default, a forecast includes predictions for every item (`item_id`) in the dataset group that was used to train the predictor. However, you can use the `TimeSeriesSelector` object to generate a forecast on a subset of time series. Forecast creation is skipped for any time series that you specify that are not in the input dataset. The forecast export file will not contain these time series or their forecasted values.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateForecast`
- CLI: `aws forecast create-forecast`
- boto3: `create_forecast` (client `forecast`)
- IAM actions: `forecast:CreateForecast`, `forecast:TagResource`

Request (`CreateForecastRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForecastName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | A name for the forecast. |
| `PredictorArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor to use to generate the forecast. |
| `ForecastTypes` | list<string> | no | length 1..20 | The quantiles at which probabilistic forecasts are generated. You can currently specify up to 5 quantiles per forecast. Accepted values include `0.01 to 0.99` (increments of .01 only) and `mean`. The mean forecast is different from the median (0.50) when the distribution is not symmetric (for example, Beta and Negative Binomial).<br>The default quantiles are the quantiles you specified during predictor creation. If you didn't specify quantiles, the default values are `["0.1", "0.5", "0.9"]`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The optional metadata that you apply to the forecast to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for keys as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, then Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit. |
| `TimeSeriesSelector` | [TimeSeriesSelector](shapes-1.md#timeseriesselector) | no |  | Defines the set of time series that are used to create the forecasts in a `TimeSeriesIdentifiers` object.<br>The `TimeSeriesIdentifiers` object needs the following information:<br>- `DataSource`<br>- `Format`<br>- `Schema` |

Response (`CreateForecastResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ForecastArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the forecast. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateForecastExportJob`

- Exports a forecast created by the CreateForecast operation to your Amazon Simple Storage Service (Amazon S3) bucket. The forecast file name will match the following conventions:<br>\<ForecastExportJobName>\_\<ExportTimestamp>\_\<PartNumber><br>where the \<ExportTimestamp> component is in Java SimpleDateFormat (yyyy-MM-ddTHH-mm-ssZ).<br>You must specify a DataDestination object that includes an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the Amazon S3 bucket. For more information, see aws-forecast-iam-roles.<br>For more information, see howitworks-forecast.<br>To get a list of all your forecast export jobs, use the ListForecastExportJobs operation.<br>Note:<br>The `Status` of the forecast export job must be `ACTIVE` before you can access the forecast in your Amazon S3 bucket. To get the status, use the DescribeForecastExportJob operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateForecastExportJob`
- CLI: `aws forecast create-forecast-export-job`
- boto3: `create_forecast_export_job` (client `forecast`)
- IAM actions: `forecast:CreateForecastExportJob`, `forecast:TagResource`, `iam:PassRole`

Request (`CreateForecastExportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForecastExportJobName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name for the forecast export job. |
| `ForecastArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the forecast that you want to export. |
| `Destination` | [DataDestination](shapes-1.md#datadestination) | yes |  | The location where you want to save the forecast and an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the location. The forecast must be exported to an Amazon S3 bucket.<br>If encryption is used, `Destination` must include an Key Management Service (KMS) key. The IAM role must allow Amazon Forecast permission to access the key. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The optional metadata that you apply to the forecast export job to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for keys as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, then Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit. |
| `Format` | string | no | length 0..7; pattern `^CSV\|PARQUET$` | The format of the exported data, CSV or PARQUET. The default value is CSV. |

Response (`CreateForecastExportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ForecastExportJobArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the export job. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateMonitor`

- Creates a predictor monitor resource for an existing auto predictor. Predictor monitoring allows you to see how your predictor's performance changes over time. For more information, see [Predictor Monitoring](https://docs.aws.amazon.com/forecast/latest/dg/predictor-monitoring.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateMonitor`
- CLI: `aws forecast create-monitor`
- boto3: `create_monitor` (client `forecast`)
- IAM actions: `forecast:CreateMonitor`, `forecast:TagResource`

Request (`CreateMonitorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the monitor resource. |
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor to monitor. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/forecast/latest/dg/tagging-forecast-resources.html) to apply to the monitor resource. |

Response (`CreateMonitorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitorArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the monitor resource. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreatePredictor`

- Note:<br>This operation creates a legacy predictor that does not include all the predictor functionalities provided by Amazon Forecast. To create a predictor that is compatible with all aspects of Forecast, use CreateAutoPredictor.<br>Creates an Amazon Forecast predictor.<br>In the request, provide a dataset group and either specify an algorithm or let Amazon Forecast choose an algorithm for you using AutoML. If you specify an algorithm, you also can override algorithm-specific hyperparameters.<br>Amazon Forecast uses the algorithm to train a predictor using the latest version of the datasets in the specified dataset group. You can then generate a forecast using the CreateForecast operation.<br>To see the evaluation metrics, use the GetAccuracyMetrics operation.<br>You can specify a featurization configuration to fill and aggregate the data fields in the `TARGET_TIME_SERIES` dataset to improve model training. For more information, see FeaturizationConfig.<br>For RELATED_TIME_SERIES datasets, `CreatePredictor` verifies that the `DataFrequency` specified when the dataset was created matches the `ForecastFrequency`. TARGET_TIME_SERIES datasets don't have this restriction. Amazon Forecast also verifies the delimiter and timestamp format. For more information, see howitworks-datasets-groups.<br>By default, predictors are trained and evaluated at the 0.1 (P10), 0.5 (P50), and 0.9 (P90) quantiles. You can choose custom forecast types to train and evaluate your predictor by setting the `ForecastTypes`.<br>AutoML<br>If you want Amazon Forecast to evaluate each algorithm and choose the one that minimizes the `objective function`, set `PerformAutoML` to `true`. The `objective function` is defined as the mean of the weighted losses over the forecast types. By default, these are the p10, p50, and p90 quantile losses. For more information, see EvaluationResult.<br>When AutoML is enabled, the following properties are disallowed:<br>- `AlgorithmArn`<br>- `HPOConfig`<br>- `PerformHPO`<br>- `TrainingParameters`<br>To get a list of all of your predictors, use the ListPredictors operation.<br>Note:<br>Before you can use the predictor to create a forecast, the `Status` of the predictor must be `ACTIVE`, signifying that training has completed. To get the status, use the DescribePredictor operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreatePredictor`
- CLI: `aws forecast create-predictor`
- boto3: `create_predictor` (client `forecast`)
- IAM actions: `forecast:CreatePredictor`, `forecast:TagResource`, `iam:PassRole`

Request (`CreatePredictorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | A name for the predictor. |
| `AlgorithmArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the algorithm to use for model training. Required if `PerformAutoML` is not set to `true`.<br>Supported algorithms:<br>- `arn:aws:forecast:::algorithm/ARIMA`<br>- `arn:aws:forecast:::algorithm/CNN-QR`<br>- `arn:aws:forecast:::algorithm/Deep_AR_Plus`<br>- `arn:aws:forecast:::algorithm/ETS`<br>- `arn:aws:forecast:::algorithm/NPTS`<br>- `arn:aws:forecast:::algorithm/Prophet` |
| `ForecastHorizon` | integer | yes |  | Specifies the number of time-steps that the model is trained to predict. The forecast horizon is also called the prediction length.<br>For example, if you configure a dataset for daily data collection (using the `DataFrequency` parameter of the CreateDataset operation) and set the forecast horizon to 10, the model returns predictions for 10 days.<br>The maximum forecast horizon is the lesser of 500 time-steps or 1/3 of the TARGET_TIME_SERIES dataset length. |
| `ForecastTypes` | list<string> | no | length 1..20 | Specifies the forecast types used to train a predictor. You can specify up to five forecast types. Forecast types can be quantiles from 0.01 to 0.99, by increments of 0.01 or higher. You can also specify the mean forecast with `mean`.<br>The default value is `["0.10", "0.50", "0.9"]`. |
| `PerformAutoML` | boolean | no |  | Whether to perform AutoML. When Amazon Forecast performs AutoML, it evaluates the algorithms it provides and chooses the best algorithm and configuration for your training dataset.<br>The default value is `false`. In this case, you are required to specify an algorithm.<br>Set `PerformAutoML` to `true` to have Amazon Forecast perform AutoML. This is a good option if you aren't sure which algorithm is suitable for your training data. In this case, `PerformHPO` must be false. |
| `AutoMLOverrideStrategy` | [AutoMLOverrideStrategy](shapes-1.md#automloverridestrategy) | no |  | Note:<br>The `LatencyOptimized` AutoML override strategy is only available in private beta. Contact Amazon Web Services Support or your account manager to learn more about access privileges.<br>Used to overide the default AutoML strategy, which is to optimize predictor accuracy. To apply an AutoML strategy that minimizes training time, use `LatencyOptimized`.<br>This parameter is only valid for predictors trained using AutoML. |
| `PerformHPO` | boolean | no |  | Whether to perform hyperparameter optimization (HPO). HPO finds optimal hyperparameter values for your training data. The process of performing HPO is known as running a hyperparameter tuning job.<br>The default value is `false`. In this case, Amazon Forecast uses default hyperparameter values from the chosen algorithm.<br>To override the default values, set `PerformHPO` to `true` and, optionally, supply the HyperParameterTuningJobConfig object. The tuning job specifies a metric to optimize, which hyperparameters participate in tuning, and the valid range for each tunable hyperparameter. In this case, you are required to specify an algorithm and `PerformAutoML` must be false.<br>The following algorithms support HPO:<br>- DeepAR+<br>- CNN-QR |
| `TrainingParameters` | map<string, string> | no | length 0..100 | The hyperparameters to override for model training. The hyperparameters that you can override are listed in the individual algorithms. For the list of supported algorithms, see aws-forecast-choosing-recipes. |
| `EvaluationParameters` | [EvaluationParameters](shapes-1.md#evaluationparameters) | no |  | Used to override the default evaluation parameters of the specified algorithm. Amazon Forecast evaluates a predictor by splitting a dataset into training data and testing data. The evaluation parameters define how to perform the split and the number of iterations. |
| `HPOConfig` | [HyperParameterTuningJobConfig](shapes-1.md#hyperparametertuningjobconfig) | no |  | Provides hyperparameter override values for the algorithm. If you don't provide this parameter, Amazon Forecast uses default values. The individual algorithms specify which hyperparameters support hyperparameter optimization (HPO). For more information, see aws-forecast-choosing-recipes.<br>If you included the `HPOConfig` object, you must set `PerformHPO` to true. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  | Describes the dataset group that contains the data to use to train the predictor. |
| `FeaturizationConfig` | [FeaturizationConfig](shapes-1.md#featurizationconfig) | yes |  | The featurization configuration. |
| `EncryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) | no |  | An Key Management Service (KMS) key and the Identity and Access Management (IAM) role that Amazon Forecast can assume to access the key. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The optional metadata that you apply to the predictor to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for keys as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, then Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit. |
| `OptimizationMetric` | [OptimizationMetric](shapes-1.md#optimizationmetric) | no |  | The accuracy metric used to optimize the predictor. |

Response (`CreatePredictorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PredictorArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreatePredictorBacktestExportJob`

- Exports backtest forecasts and accuracy metrics generated by the CreateAutoPredictor or CreatePredictor operations. Two folders containing CSV or Parquet files are exported to your specified S3 bucket.<br>The export file names will match the following conventions:<br>`<ExportJobName>_<ExportTimestamp>_<PartNumber>.csv`<br>The \<ExportTimestamp> component is in Java SimpleDate format (yyyy-MM-ddTHH-mm-ssZ).<br>You must specify a DataDestination object that includes an Amazon S3 bucket and an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the Amazon S3 bucket. For more information, see aws-forecast-iam-roles.<br>Note:<br>The `Status` of the export job must be `ACTIVE` before you can access the export in your Amazon S3 bucket. To get the status, use the DescribePredictorBacktestExportJob operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreatePredictorBacktestExportJob`
- CLI: `aws forecast create-predictor-backtest-export-job`
- boto3: `create_predictor_backtest_export_job` (client `forecast`)
- IAM actions: `forecast:CreatePredictorBacktestExportJob`, `forecast:TagResource`, `iam:PassRole`

Request (`CreatePredictorBacktestExportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorBacktestExportJobName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name for the backtest export job. |
| `PredictorArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor that you want to export. |
| `Destination` | [DataDestination](shapes-1.md#datadestination) | yes |  |  |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Optional metadata to help you categorize and organize your backtests. Each tag consists of a key and an optional value, both of which you define. Tag keys and values are case sensitive.<br>The following restrictions apply to tags:<br>- For each resource, each tag key must be unique and each tag key must have one value.<br>- Maximum number of tags per resource: 50.<br>- Maximum key length: 128 Unicode characters in UTF-8.<br>- Maximum value length: 256 Unicode characters in UTF-8.<br>- Accepted characters: all letters and numbers, spaces representable in UTF-8, and + - = . \_ : / @. If your tagging schema is used across other services and resources, the character restrictions of those services also apply.<br>- Key prefixes cannot include any upper or lowercase combination of `aws:` or `AWS:`. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit. You cannot edit or delete tag keys with this prefix. |
| `Format` | string | no | length 0..7; pattern `^CSV\|PARQUET$` | The format of the exported data, CSV or PARQUET. The default value is CSV. |

Response (`CreatePredictorBacktestExportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PredictorBacktestExportJobArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor backtest export job that you want to export. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateWhatIfAnalysis`

- What-if analysis is a scenario modeling technique where you make a hypothetical change to a time series and compare the forecasts generated by these changes against the baseline, unchanged time series. It is important to remember that the purpose of a what-if analysis is to understand how a forecast can change given different modifications to the baseline time series.<br>For example, imagine you are a clothing retailer who is considering an end of season sale to clear space for new styles. After creating a baseline forecast, you can use a what-if analysis to investigate how different sales tactics might affect your goals.<br>You could create a scenario where everything is given a 25% markdown, and another where everything is given a fixed dollar markdown. You could create a scenario where the sale lasts for one week and another where the sale lasts for one month. With a what-if analysis, you can compare many different scenarios against each other.<br>Note that a what-if analysis is meant to display what the forecasting model has learned and how it will behave in the scenarios that you are evaluating. Do not blindly use the results of the what-if analysis to make business decisions. For instance, forecasts might not be accurate for novel scenarios where there is no reference available to determine whether a forecast is good.<br>The TimeSeriesSelector object defines the items that you want in the what-if analysis.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateWhatIfAnalysis`
- CLI: `aws forecast create-what-if-analysis`
- boto3: `create_what_if_analysis` (client `forecast`)
- IAM actions: `forecast:CreateWhatIfAnalysis`, `forecast:TagResource`

Request (`CreateWhatIfAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfAnalysisName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the what-if analysis. Each name must be unique. |
| `ForecastArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the baseline forecast. |
| `TimeSeriesSelector` | [TimeSeriesSelector](shapes-1.md#timeseriesselector) | no |  | Defines the set of time series that are used in the what-if analysis with a `TimeSeriesIdentifiers` object. What-if analyses are performed only for the time series in this object.<br>The `TimeSeriesIdentifiers` object needs the following information:<br>- `DataSource`<br>- `Format`<br>- `Schema` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/forecast/latest/dg/tagging-forecast-resources.html) to apply to the what if forecast. |

Response (`CreateWhatIfAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WhatIfAnalysisArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if analysis. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateWhatIfForecast`

- A what-if forecast is a forecast that is created from a modified version of the baseline forecast. Each what-if forecast incorporates either a replacement dataset or a set of transformations to the original dataset.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateWhatIfForecast`
- CLI: `aws forecast create-what-if-forecast`
- boto3: `create_what_if_forecast` (client `forecast`)
- IAM actions: `forecast:CreateWhatIfForecast`

Request (`CreateWhatIfForecastRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfForecastName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the what-if forecast. Names must be unique within each what-if analysis. |
| `WhatIfAnalysisArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if analysis. |
| `TimeSeriesTransformations` | list<[TimeSeriesTransformation](shapes-1.md#timeseriestransformation)> | no | length 0..30 | The transformations that are applied to the baseline time series. Each transformation contains an action and a set of conditions. An action is applied only when all conditions are met. If no conditions are provided, the action is applied to all items. |
| `TimeSeriesReplacementsDataSource` | [TimeSeriesReplacementsDataSource](shapes-1.md#timeseriesreplacementsdatasource) | no |  | The replacement time series dataset, which contains the rows that you want to change in the related time series dataset. A replacement time series does not need to contain all rows that are in the baseline related time series. Include only the rows (measure-dimension combinations) that you want to include in the what-if forecast.<br>This dataset is merged with the original time series to create a transformed dataset that is used for the what-if analysis.<br>This dataset should contain the items to modify (such as item_id or workforce_type), any relevant dimensions, the timestamp column, and at least one of the related time series columns. This file should not contain duplicate timestamps for the same time series.<br>Timestamps and item_ids not included in this dataset are not included in the what-if analysis. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/forecast/latest/dg/tagging-forecast-resources.html) to apply to the what if forecast. |

Response (`CreateWhatIfForecastResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WhatIfForecastArn` | string | length 0..300; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if forecast. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateWhatIfForecastExport`

- Exports a forecast created by the CreateWhatIfForecast operation to your Amazon Simple Storage Service (Amazon S3) bucket. The forecast file name will match the following conventions:<br>`≈<ForecastExportJobName>_<ExportTimestamp>_<PartNumber>`<br>The \<ExportTimestamp> component is in Java SimpleDateFormat (yyyy-MM-ddTHH-mm-ssZ).<br>You must specify a DataDestination object that includes an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the Amazon S3 bucket. For more information, see aws-forecast-iam-roles.<br>For more information, see howitworks-forecast.<br>To get a list of all your what-if forecast export jobs, use the ListWhatIfForecastExports operation.<br>Note:<br>The `Status` of the forecast export job must be `ACTIVE` before you can access the forecast in your Amazon S3 bucket. To get the status, use the DescribeWhatIfForecastExport operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.CreateWhatIfForecastExport`
- CLI: `aws forecast create-what-if-forecast-export`
- boto3: `create_what_if_forecast_export` (client `forecast`)
- IAM actions: `forecast:CreateWhatIfForecastExport`

Request (`CreateWhatIfForecastExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfForecastExportName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the what-if forecast to export. |
| `WhatIfForecastArns` | list<string> | yes | length 1..50 | The list of what-if forecast Amazon Resource Names (ARNs) to export. |
| `Destination` | [DataDestination](shapes-1.md#datadestination) | yes |  | The location where you want to save the forecast and an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the location. The forecast must be exported to an Amazon S3 bucket.<br>If encryption is used, `Destination` must include an Key Management Service (KMS) key. The IAM role must allow Amazon Forecast permission to access the key. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/forecast/latest/dg/tagging-forecast-resources.html) to apply to the what if forecast. |
| `Format` | string | no | length 0..7; pattern `^CSV\|PARQUET$` | The format of the exported data, CSV or PARQUET. |

Response (`CreateWhatIfForecastExportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WhatIfForecastExportArn` | string | length 0..300; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if forecast. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteDataset`

- Deletes an Amazon Forecast dataset that was created using the [CreateDataset](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDataset.html) operation. You can only delete datasets that have a status of `ACTIVE` or `CREATE_FAILED`. To get the status use the [DescribeDataset](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDataset.html) operation.<br>Note:<br>Forecast does not automatically update any dataset groups that contain the deleted dataset. In order to update the dataset group, use the [UpdateDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_UpdateDatasetGroup.html) operation, omitting the deleted dataset's ARN.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteDataset`
- CLI: `aws forecast delete-dataset`
- boto3: `delete_dataset` (client `forecast`)
- IAM actions: `forecast:DeleteDataset`
- Idempotent

Request (`DeleteDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteDatasetGroup`

- Deletes a dataset group created using the [CreateDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDatasetGroup.html) operation. You can only delete dataset groups that have a status of `ACTIVE`, `CREATE_FAILED`, or `UPDATE_FAILED`. To get the status, use the [DescribeDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDatasetGroup.html) operation.<br>This operation deletes only the dataset group, not the datasets in the group.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteDatasetGroup`
- CLI: `aws forecast delete-dataset-group`
- boto3: `delete_dataset_group` (client `forecast`)
- IAM actions: `forecast:DeleteDatasetGroup`
- Idempotent

Request (`DeleteDatasetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteDatasetImportJob`

- Deletes a dataset import job created using the [CreateDatasetImportJob](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDatasetImportJob.html) operation. You can delete only dataset import jobs that have a status of `ACTIVE` or `CREATE_FAILED`. To get the status, use the [DescribeDatasetImportJob](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDatasetImportJob.html) operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteDatasetImportJob`
- CLI: `aws forecast delete-dataset-import-job`
- boto3: `delete_dataset_import_job` (client `forecast`)
- IAM actions: `forecast:DeleteDatasetImportJob`
- Idempotent

Request (`DeleteDatasetImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetImportJobArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset import job to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteExplainability`

- Deletes an Explainability resource.<br>You can delete only predictor that have a status of `ACTIVE` or `CREATE_FAILED`. To get the status, use the DescribeExplainability operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteExplainability`
- CLI: `aws forecast delete-explainability`
- boto3: `delete_explainability` (client `forecast`)
- IAM actions: `forecast:DeleteExplainability`
- Idempotent

Request (`DeleteExplainabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExplainabilityArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explainability resource to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteExplainabilityExport`

- Deletes an Explainability export.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteExplainabilityExport`
- CLI: `aws forecast delete-explainability-export`
- boto3: `delete_explainability_export` (client `forecast`)
- IAM actions: `forecast:DeleteExplainabilityExport`
- Idempotent

Request (`DeleteExplainabilityExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExplainabilityExportArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explainability export to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteForecast`

- Deletes a forecast created using the CreateForecast operation. You can delete only forecasts that have a status of `ACTIVE` or `CREATE_FAILED`. To get the status, use the DescribeForecast operation.<br>You can't delete a forecast while it is being exported. After a forecast is deleted, you can no longer query the forecast.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteForecast`
- CLI: `aws forecast delete-forecast`
- boto3: `delete_forecast` (client `forecast`)
- IAM actions: `forecast:DeleteForecast`
- Idempotent

Request (`DeleteForecastRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForecastArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the forecast to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteForecastExportJob`

- Deletes a forecast export job created using the CreateForecastExportJob operation. You can delete only export jobs that have a status of `ACTIVE` or `CREATE_FAILED`. To get the status, use the DescribeForecastExportJob operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteForecastExportJob`
- CLI: `aws forecast delete-forecast-export-job`
- boto3: `delete_forecast_export_job` (client `forecast`)
- IAM actions: `forecast:DeleteForecastExportJob`
- Idempotent

Request (`DeleteForecastExportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForecastExportJobArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the forecast export job to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteMonitor`

- Deletes a monitor resource. You can only delete a monitor resource with a status of `ACTIVE`, `ACTIVE_STOPPED`, `CREATE_FAILED`, or `CREATE_STOPPED`.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteMonitor`
- CLI: `aws forecast delete-monitor`
- boto3: `delete_monitor` (client `forecast`)
- IAM actions: `forecast:DeleteMonitor`
- Idempotent

Request (`DeleteMonitorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the monitor resource to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeletePredictor`

- Deletes a predictor created using the DescribePredictor or CreatePredictor operations. You can delete only predictor that have a status of `ACTIVE` or `CREATE_FAILED`. To get the status, use the DescribePredictor operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeletePredictor`
- CLI: `aws forecast delete-predictor`
- boto3: `delete_predictor` (client `forecast`)
- IAM actions: `forecast:DeletePredictor`
- Idempotent

Request (`DeletePredictorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeletePredictorBacktestExportJob`

- Deletes a predictor backtest export job.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeletePredictorBacktestExportJob`
- CLI: `aws forecast delete-predictor-backtest-export-job`
- boto3: `delete_predictor_backtest_export_job` (client `forecast`)
- IAM actions: `forecast:DeletePredictorBacktestExportJob`
- Idempotent

Request (`DeletePredictorBacktestExportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorBacktestExportJobArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor backtest export job to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteResourceTree`

- Deletes an entire resource tree. This operation will delete the parent resource and its child resources.<br>Child resources are resources that were created from another resource. For example, when a forecast is generated from a predictor, the forecast is the child resource and the predictor is the parent resource.<br>Amazon Forecast resources possess the following parent-child resource hierarchies:<br>- Dataset: dataset import jobs<br>- Dataset Group: predictors, predictor backtest export jobs, forecasts, forecast export jobs<br>- Predictor: predictor backtest export jobs, forecasts, forecast export jobs<br>- Forecast: forecast export jobs<br>Note:<br>`DeleteResourceTree` will only delete Amazon Forecast resources, and will not delete datasets or exported files stored in Amazon S3.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteResourceTree`
- CLI: `aws forecast delete-resource-tree`
- boto3: `delete_resource_tree` (client `forecast`)
- IAM actions: `forecast:DeleteResourceTree`
- Idempotent

Request (`DeleteResourceTreeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the parent resource to delete. All child resources of the parent resource will also be deleted. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteWhatIfAnalysis`

- Deletes a what-if analysis created using the CreateWhatIfAnalysis operation. You can delete only what-if analyses that have a status of `ACTIVE` or `CREATE_FAILED`. To get the status, use the DescribeWhatIfAnalysis operation.<br>You can't delete a what-if analysis while any of its forecasts are being exported.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteWhatIfAnalysis`
- CLI: `aws forecast delete-what-if-analysis`
- boto3: `delete_what_if_analysis` (client `forecast`)
- IAM actions: `forecast:DeleteWhatIfAnalysis`
- Idempotent

Request (`DeleteWhatIfAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfAnalysisArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if analysis that you want to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteWhatIfForecast`

- Deletes a what-if forecast created using the CreateWhatIfForecast operation. You can delete only what-if forecasts that have a status of `ACTIVE` or `CREATE_FAILED`. To get the status, use the DescribeWhatIfForecast operation.<br>You can't delete a what-if forecast while it is being exported. After a what-if forecast is deleted, you can no longer query the what-if analysis.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteWhatIfForecast`
- CLI: `aws forecast delete-what-if-forecast`
- boto3: `delete_what_if_forecast` (client `forecast`)
- IAM actions: `forecast:DeleteWhatIfForecast`
- Idempotent

Request (`DeleteWhatIfForecastRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfForecastArn` | string | yes | length 0..300; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if forecast that you want to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteWhatIfForecastExport`

- Deletes a what-if forecast export created using the CreateWhatIfForecastExport operation. You can delete only what-if forecast exports that have a status of `ACTIVE` or `CREATE_FAILED`. To get the status, use the DescribeWhatIfForecastExport operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DeleteWhatIfForecastExport`
- CLI: `aws forecast delete-what-if-forecast-export`
- boto3: `delete_what_if_forecast_export` (client `forecast`)
- IAM actions: `forecast:DeleteWhatIfForecastExport`
- Idempotent

Request (`DeleteWhatIfForecastExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfForecastExportArn` | string | yes | length 0..300; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if forecast export that you want to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeAutoPredictor`

- Describes a predictor created using the CreateAutoPredictor operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeAutoPredictor`
- CLI: `aws forecast describe-auto-predictor`
- boto3: `describe_auto_predictor` (client `forecast`)
- IAM actions: `forecast:DescribeAutoPredictor`
- Idempotent

Request (`DescribeAutoPredictorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor. |

Response (`DescribeAutoPredictorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PredictorArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor |
| `PredictorName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the predictor. |
| `ForecastHorizon` | integer |  | The number of time-steps that the model predicts. The forecast horizon is also called the prediction length. |
| `ForecastTypes` | list<string> | length 1..20 | The forecast types used during predictor training. Default value is ["0.1","0.5","0.9"]. |
| `ForecastFrequency` | string | length 1..5; pattern `^Y\|M\|W\|D\|H\|30min\|15min\|10min\|5min\|1min$` | The frequency of predictions in a forecast.<br>Valid intervals are Y (Year), M (Month), W (Week), D (Day), H (Hour), 30min (30 minutes), 15min (15 minutes), 10min (10 minutes), 5min (5 minutes), and 1min (1 minute). For example, "Y" indicates every year and "5min" indicates every five minutes. |
| `ForecastDimensions` | list<string> | length 1..10 | An array of dimension (field) names that specify the attributes used to group your time series. |
| `DatasetImportJobArns` | list<string> |  | An array of the ARNs of the dataset import jobs used to import training data for the predictor. |
| `DataConfig` | [DataConfig](shapes-1.md#dataconfig) |  | The data configuration for your dataset group and any additional datasets. |
| `EncryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) |  |  |
| `ReferencePredictorSummary` | [ReferencePredictorSummary](shapes-1.md#referencepredictorsummary) |  | The ARN and state of the reference predictor. This parameter is only valid for retrained or upgraded predictors. |
| `EstimatedTimeRemainingInMinutes` | long |  | The estimated time remaining in minutes for the predictor training job to complete. |
| `Status` | string | length 0..256 | The status of the predictor. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED` |
| `Message` | string |  | In the event of an error, a message detailing the cause of the error. |
| `CreationTime` | timestamp |  | The timestamp of the CreateAutoPredictor request. |
| `LastModificationTime` | timestamp |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |
| `OptimizationMetric` | [OptimizationMetric](shapes-1.md#optimizationmetric) |  | The accuracy metric used to optimize the predictor. |
| `ExplainabilityInfo` | [ExplainabilityInfo](shapes-1.md#explainabilityinfo) |  | Provides the status and ARN of the Predictor Explainability. |
| `MonitorInfo` | [MonitorInfo](shapes-1.md#monitorinfo) |  | A object with the Amazon Resource Name (ARN) and status of the monitor resource. |
| `TimeAlignmentBoundary` | [TimeAlignmentBoundary](shapes-1.md#timealignmentboundary) |  | The time boundary Forecast uses when aggregating data. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDataset`

- Describes an Amazon Forecast dataset created using the [CreateDataset](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDataset.html) operation.<br>In addition to listing the parameters specified in the `CreateDataset` request, this operation includes the following dataset properties:<br>- `CreationTime`<br>- `LastModificationTime`<br>- `Status`
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeDataset`
- CLI: `aws forecast describe-dataset`
- boto3: `describe_dataset` (client `forecast`)
- IAM actions: `forecast:DescribeDataset`
- Idempotent

Request (`DescribeDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset. |

Response (`DescribeDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset. |
| `DatasetName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the dataset. |
| `Domain` | [Domain](shapes-1.md#domain) |  | The domain associated with the dataset. |
| `DatasetType` | [DatasetType](shapes-1.md#datasettype) |  | The dataset type. |
| `DataFrequency` | string | length 1..5; pattern `^Y\|M\|W\|D\|H\|30min\|15min\|10min\|5min\|1min$` | The frequency of data collection.<br>Valid intervals are Y (Year), M (Month), W (Week), D (Day), H (Hour), 30min (30 minutes), 15min (15 minutes), 10min (10 minutes), 5min (5 minutes), and 1min (1 minute). For example, "M" indicates every month and "30min" indicates every 30 minutes. |
| `Schema` | [Schema](shapes-1.md#schema) |  | An array of `SchemaAttribute` objects that specify the dataset fields. Each `SchemaAttribute` specifies the name and data type of a field. |
| `EncryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) |  | The Key Management Service (KMS) key and the Identity and Access Management (IAM) role that Amazon Forecast can assume to access the key. |
| `Status` | string | length 0..256 | The status of the dataset. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>- `UPDATE_PENDING`, `UPDATE_IN_PROGRESS`, `UPDATE_FAILED`<br>The `UPDATE` states apply while data is imported to the dataset from a call to the [CreateDatasetImportJob](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDatasetImportJob.html) operation and reflect the status of the dataset import job. For example, when the import job status is `CREATE_IN_PROGRESS`, the status of the dataset is `UPDATE_IN_PROGRESS`.<br>Note:<br>The `Status` of the dataset must be `ACTIVE` before you can import training data. |
| `CreationTime` | timestamp |  | When the dataset was created. |
| `LastModificationTime` | timestamp |  | When you create a dataset, `LastModificationTime` is the same as `CreationTime`. While data is being imported to the dataset, `LastModificationTime` is the current time of the `DescribeDataset` call. After a [CreateDatasetImportJob](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDatasetImportJob.html) operation has finished, `LastModificationTime` is when the import job completed or failed. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDatasetGroup`

- Describes a dataset group created using the [CreateDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDatasetGroup.html) operation.<br>In addition to listing the parameters provided in the `CreateDatasetGroup` request, this operation includes the following properties:<br>- `DatasetArns` - The datasets belonging to the group.<br>- `CreationTime`<br>- `LastModificationTime`<br>- `Status`
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeDatasetGroup`
- CLI: `aws forecast describe-dataset-group`
- boto3: `describe_dataset_group` (client `forecast`)
- IAM actions: `forecast:DescribeDatasetGroup`
- Idempotent

Request (`DescribeDatasetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group. |

Response (`DescribeDatasetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetGroupName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the dataset group. |
| `DatasetGroupArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the dataset group. |
| `DatasetArns` | list<string> |  | An array of Amazon Resource Names (ARNs) of the datasets contained in the dataset group. |
| `Domain` | [Domain](shapes-1.md#domain) |  | The domain associated with the dataset group. |
| `Status` | string | length 0..256 | The status of the dataset group. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>- `UPDATE_PENDING`, `UPDATE_IN_PROGRESS`, `UPDATE_FAILED`<br>The `UPDATE` states apply when you call the [UpdateDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_UpdateDatasetGroup.html) operation.<br>Note:<br>The `Status` of the dataset group must be `ACTIVE` before you can use the dataset group to create a predictor. |
| `CreationTime` | timestamp |  | When the dataset group was created. |
| `LastModificationTime` | timestamp |  | When the dataset group was created or last updated from a call to the [UpdateDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_UpdateDatasetGroup.html) operation. While the dataset group is being updated, `LastModificationTime` is the current time of the `DescribeDatasetGroup` call. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDatasetImportJob`

- Describes a dataset import job created using the [CreateDatasetImportJob](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDatasetImportJob.html) operation.<br>In addition to listing the parameters provided in the `CreateDatasetImportJob` request, this operation includes the following properties:<br>- `CreationTime`<br>- `LastModificationTime`<br>- `DataSize`<br>- `FieldStatistics`<br>- `Status`<br>- `Message` - If an error occurred, information about the error.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeDatasetImportJob`
- CLI: `aws forecast describe-dataset-import-job`
- boto3: `describe_dataset_import_job` (client `forecast`)
- IAM actions: `forecast:DescribeDatasetImportJob`
- Idempotent

Request (`DescribeDatasetImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetImportJobArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset import job. |

Response (`DescribeDatasetImportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetImportJobName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the dataset import job. |
| `DatasetImportJobArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the dataset import job. |
| `DatasetArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset that the training data was imported to. |
| `TimestampFormat` | string | length 0..256; pattern `^[a-zA-Z0-9\-\:\.\,\'\s]+$` | The format of timestamps in the dataset. The format that you specify depends on the `DataFrequency` specified when the dataset was created. The following formats are supported<br>- "yyyy-MM-dd"<br>For the following data frequencies: Y, M, W, and D<br>- "yyyy-MM-dd HH:mm:ss"<br>For the following data frequencies: H, 30min, 15min, and 1min; and optionally, for: Y, M, W, and D |
| `TimeZone` | string | length 0..256; pattern `^[a-zA-Z0-9\/\+\-\_]+$` | The single time zone applied to every item in the dataset |
| `UseGeolocationForTimeZone` | boolean | model default `false` | Whether `TimeZone` is automatically derived from the geolocation attribute. |
| `GeolocationFormat` | string | length 0..256; pattern `^[a-zA-Z0-9_]+$` | The format of the geolocation attribute. Valid Values:`"LAT_LONG"` and `"CC_POSTALCODE"`. |
| `DataSource` | [DataSource](shapes-1.md#datasource) |  | The location of the training data to import and an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the data.<br>If encryption is used, `DataSource` includes an Key Management Service (KMS) key. |
| `EstimatedTimeRemainingInMinutes` | long |  | The estimated time remaining in minutes for the dataset import job to complete. |
| `FieldStatistics` | map<string, [Statistics](shapes-1.md#statistics)> |  | Statistical information about each field in the input data. |
| `DataSize` | double |  | The size of the dataset in gigabytes (GB) after the import job has finished. |
| `Status` | string | length 0..256 | The status of the dataset import job. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED` |
| `Message` | string |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp |  | When the dataset import job was created. |
| `LastModificationTime` | timestamp |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |
| `Format` | string | length 0..7; pattern `^CSV\|PARQUET$` | The format of the imported data, CSV or PARQUET. |
| `ImportMode` | [ImportMode](shapes-1.md#importmode) |  | The import mode of the dataset import job, FULL or INCREMENTAL. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeExplainability`

- Describes an Explainability resource created using the CreateExplainability operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeExplainability`
- CLI: `aws forecast describe-explainability`
- boto3: `describe_explainability` (client `forecast`)
- IAM actions: `forecast:DescribeExplainability`
- Idempotent

Request (`DescribeExplainabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExplainabilityArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explaianability to describe. |

Response (`DescribeExplainabilityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExplainabilityArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explainability. |
| `ExplainabilityName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the Explainability. |
| `ResourceArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Predictor or Forecast used to create the Explainability resource. |
| `ExplainabilityConfig` | [ExplainabilityConfig](shapes-1.md#explainabilityconfig) |  | The configuration settings that define the granularity of time series and time points for the Explainability. |
| `EnableVisualization` | boolean |  | Whether the visualization was enabled for the Explainability resource. |
| `DataSource` | [DataSource](shapes-1.md#datasource) |  |  |
| `Schema` | [Schema](shapes-1.md#schema) |  |  |
| `StartDateTime` | string | length 0..19; pattern `^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}$` | If `TimePointGranularity` is set to `SPECIFIC`, the first time point in the Explainability. |
| `EndDateTime` | string | length 0..19; pattern `^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}$` | If `TimePointGranularity` is set to `SPECIFIC`, the last time point in the Explainability. |
| `EstimatedTimeRemainingInMinutes` | long |  | The estimated time remaining in minutes for the CreateExplainability job to complete. |
| `Message` | string |  | If an error occurred, a message about the error. |
| `Status` | string | length 0..256 | The status of the Explainability resource. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED` |
| `CreationTime` | timestamp |  | When the Explainability resource was created. |
| `LastModificationTime` | timestamp |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeExplainabilityExport`

- Describes an Explainability export created using the CreateExplainabilityExport operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeExplainabilityExport`
- CLI: `aws forecast describe-explainability-export`
- boto3: `describe_explainability_export` (client `forecast`)
- IAM actions: `forecast:DescribeExplainabilityExport`
- Idempotent

Request (`DescribeExplainabilityExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExplainabilityExportArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explainability export. |

Response (`DescribeExplainabilityExportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExplainabilityExportArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explainability export. |
| `ExplainabilityExportName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the Explainability export. |
| `ExplainabilityArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explainability export. |
| `Destination` | [DataDestination](shapes-1.md#datadestination) |  |  |
| `Message` | string |  | Information about any errors that occurred during the export. |
| `Status` | string | length 0..256 | The status of the Explainability export. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED` |
| `CreationTime` | timestamp |  | When the Explainability export was created. |
| `LastModificationTime` | timestamp |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |
| `Format` | string | length 0..7; pattern `^CSV\|PARQUET$` | The format of the exported data, CSV or PARQUET. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeForecast`

- Describes a forecast created using the CreateForecast operation.<br>In addition to listing the properties provided in the `CreateForecast` request, this operation lists the following properties:<br>- `DatasetGroupArn` - The dataset group that provided the training data.<br>- `CreationTime`<br>- `LastModificationTime`<br>- `Status`<br>- `Message` - If an error occurred, information about the error.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeForecast`
- CLI: `aws forecast describe-forecast`
- boto3: `describe_forecast` (client `forecast`)
- IAM actions: `forecast:DescribeForecast`
- Idempotent

Request (`DescribeForecastRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForecastArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the forecast. |

Response (`DescribeForecastResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ForecastArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The forecast ARN as specified in the request. |
| `ForecastName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the forecast. |
| `ForecastTypes` | list<string> | length 1..20 | The quantiles at which probabilistic forecasts were generated. |
| `PredictorArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the predictor used to generate the forecast. |
| `DatasetGroupArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the dataset group that provided the data used to train the predictor. |
| `EstimatedTimeRemainingInMinutes` | long |  | The estimated time remaining in minutes for the forecast job to complete. |
| `Status` | string | length 0..256; pattern `^[a-zA-Z0-9\_]+$` | The status of the forecast. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>Note:<br>The `Status` of the forecast must be `ACTIVE` before you can query or export the forecast. |
| `Message` | string |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp |  | When the forecast creation task was created. |
| `LastModificationTime` | timestamp |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |
| `TimeSeriesSelector` | [TimeSeriesSelector](shapes-1.md#timeseriesselector) |  | The time series to include in the forecast. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeForecastExportJob`

- Describes a forecast export job created using the CreateForecastExportJob operation.<br>In addition to listing the properties provided by the user in the `CreateForecastExportJob` request, this operation lists the following properties:<br>- `CreationTime`<br>- `LastModificationTime`<br>- `Status`<br>- `Message` - If an error occurred, information about the error.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeForecastExportJob`
- CLI: `aws forecast describe-forecast-export-job`
- boto3: `describe_forecast_export_job` (client `forecast`)
- IAM actions: `forecast:DescribeForecastExportJob`
- Idempotent

Request (`DescribeForecastExportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForecastExportJobArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the forecast export job. |

Response (`DescribeForecastExportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ForecastExportJobArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the forecast export job. |
| `ForecastExportJobName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the forecast export job. |
| `ForecastArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the exported forecast. |
| `Destination` | [DataDestination](shapes-1.md#datadestination) |  | The path to the Amazon Simple Storage Service (Amazon S3) bucket where the forecast is exported. |
| `Message` | string |  | If an error occurred, an informational message about the error. |
| `Status` | string | length 0..256 | The status of the forecast export job. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>Note:<br>The `Status` of the forecast export job must be `ACTIVE` before you can access the forecast in your S3 bucket. |
| `CreationTime` | timestamp |  | When the forecast export job was created. |
| `LastModificationTime` | timestamp |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |
| `Format` | string | length 0..7; pattern `^CSV\|PARQUET$` | The format of the exported data, CSV or PARQUET. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeMonitor`

- Describes a monitor resource. In addition to listing the properties provided in the CreateMonitor request, this operation lists the following properties:<br>- `Baseline`<br>- `CreationTime`<br>- `LastEvaluationTime`<br>- `LastEvaluationState`<br>- `LastModificationTime`<br>- `Message`<br>- `Status`
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeMonitor`
- CLI: `aws forecast describe-monitor`
- boto3: `describe_monitor` (client `forecast`)
- IAM actions: `forecast:DescribeMonitor`
- Idempotent

Request (`DescribeMonitorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the monitor resource to describe. |

Response (`DescribeMonitorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitorName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the monitor. |
| `MonitorArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the monitor resource described. |
| `ResourceArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the auto predictor being monitored. |
| `Status` | string | length 0..256 | The status of the monitor resource. |
| `LastEvaluationTime` | timestamp |  | The timestamp of the latest evaluation completed by the monitor. |
| `LastEvaluationState` | string | length 0..256 | The state of the monitor's latest evaluation. |
| `Baseline` | [Baseline](shapes-1.md#baseline) |  | Metrics you can use as a baseline for comparison purposes. Use these values you interpret monitoring results for an auto predictor. |
| `Message` | string |  | An error message, if any, for the monitor. |
| `CreationTime` | timestamp |  | The timestamp for when the monitor resource was created. |
| `LastModificationTime` | timestamp |  | The timestamp of the latest modification to the monitor. |
| `EstimatedEvaluationTimeRemainingInMinutes` | long |  | The estimated number of minutes remaining before the monitor resource finishes its current evaluation. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribePredictor`

- Note:<br>This operation is only valid for legacy predictors created with CreatePredictor. If you are not using a legacy predictor, use DescribeAutoPredictor.<br>Describes a predictor created using the CreatePredictor operation.<br>In addition to listing the properties provided in the `CreatePredictor` request, this operation lists the following properties:<br>- `DatasetImportJobArns` - The dataset import jobs used to import training data.<br>- `AutoMLAlgorithmArns` - If AutoML is performed, the algorithms that were evaluated.<br>- `CreationTime`<br>- `LastModificationTime`<br>- `Status`<br>- `Message` - If an error occurred, information about the error.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribePredictor`
- CLI: `aws forecast describe-predictor`
- boto3: `describe_predictor` (client `forecast`)
- IAM actions: `forecast:DescribePredictor`
- Idempotent

Request (`DescribePredictorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor that you want information about. |

Response (`DescribePredictorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PredictorArn` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The ARN of the predictor. |
| `PredictorName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the predictor. |
| `AlgorithmArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the algorithm used for model training. |
| `AutoMLAlgorithmArns` | list<string> |  | When `PerformAutoML` is specified, the ARN of the chosen algorithm. |
| `ForecastHorizon` | integer |  | The number of time-steps of the forecast. The forecast horizon is also called the prediction length. |
| `ForecastTypes` | list<string> | length 1..20 | The forecast types used during predictor training. Default value is `["0.1","0.5","0.9"]` |
| `PerformAutoML` | boolean |  | Whether the predictor is set to perform AutoML. |
| `AutoMLOverrideStrategy` | [AutoMLOverrideStrategy](shapes-1.md#automloverridestrategy) |  | Note:<br>The `LatencyOptimized` AutoML override strategy is only available in private beta. Contact Amazon Web Services Support or your account manager to learn more about access privileges.<br>The AutoML strategy used to train the predictor. Unless `LatencyOptimized` is specified, the AutoML strategy optimizes predictor accuracy.<br>This parameter is only valid for predictors trained using AutoML. |
| `PerformHPO` | boolean |  | Whether the predictor is set to perform hyperparameter optimization (HPO). |
| `TrainingParameters` | map<string, string> | length 0..100 | The default training parameters or overrides selected during model training. When running AutoML or choosing HPO with CNN-QR or DeepAR+, the optimized values for the chosen hyperparameters are returned. For more information, see aws-forecast-choosing-recipes. |
| `EvaluationParameters` | [EvaluationParameters](shapes-1.md#evaluationparameters) |  | Used to override the default evaluation parameters of the specified algorithm. Amazon Forecast evaluates a predictor by splitting a dataset into training data and testing data. The evaluation parameters define how to perform the split and the number of iterations. |
| `HPOConfig` | [HyperParameterTuningJobConfig](shapes-1.md#hyperparametertuningjobconfig) |  | The hyperparameter override values for the algorithm. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) |  | Describes the dataset group that contains the data to use to train the predictor. |
| `FeaturizationConfig` | [FeaturizationConfig](shapes-1.md#featurizationconfig) |  | The featurization configuration. |
| `EncryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) |  | An Key Management Service (KMS) key and the Identity and Access Management (IAM) role that Amazon Forecast can assume to access the key. |
| `PredictorExecutionDetails` | [PredictorExecutionDetails](shapes-1.md#predictorexecutiondetails) |  | Details on the the status and results of the backtests performed to evaluate the accuracy of the predictor. You specify the number of backtests to perform when you call the operation. |
| `EstimatedTimeRemainingInMinutes` | long |  | The estimated time remaining in minutes for the predictor training job to complete. |
| `IsAutoPredictor` | boolean |  | Whether the predictor was created with CreateAutoPredictor. |
| `DatasetImportJobArns` | list<string> |  | An array of the ARNs of the dataset import jobs used to import training data for the predictor. |
| `Status` | string | length 0..256 | The status of the predictor. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>Note:<br>The `Status` of the predictor must be `ACTIVE` before you can use the predictor to create a forecast. |
| `Message` | string |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp |  | When the model training task was created. |
| `LastModificationTime` | timestamp |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |
| `OptimizationMetric` | [OptimizationMetric](shapes-1.md#optimizationmetric) |  | The accuracy metric used to optimize the predictor. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribePredictorBacktestExportJob`

- Describes a predictor backtest export job created using the CreatePredictorBacktestExportJob operation.<br>In addition to listing the properties provided by the user in the `CreatePredictorBacktestExportJob` request, this operation lists the following properties:<br>- `CreationTime`<br>- `LastModificationTime`<br>- `Status`<br>- `Message` (if an error occurred)
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribePredictorBacktestExportJob`
- CLI: `aws forecast describe-predictor-backtest-export-job`
- boto3: `describe_predictor_backtest_export_job` (client `forecast`)
- IAM actions: `forecast:DescribePredictorBacktestExportJob`
- Idempotent

Request (`DescribePredictorBacktestExportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorBacktestExportJobArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor backtest export job. |

Response (`DescribePredictorBacktestExportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PredictorBacktestExportJobArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor backtest export job. |
| `PredictorBacktestExportJobName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the predictor backtest export job. |
| `PredictorArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor. |
| `Destination` | [DataDestination](shapes-1.md#datadestination) |  |  |
| `Message` | string |  | Information about any errors that may have occurred during the backtest export. |
| `Status` | string | length 0..256 | The status of the predictor backtest export job. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED` |
| `CreationTime` | timestamp |  | When the predictor backtest export job was created. |
| `LastModificationTime` | timestamp |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |
| `Format` | string | length 0..7; pattern `^CSV\|PARQUET$` | The format of the exported data, CSV or PARQUET. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeWhatIfAnalysis`

- Describes the what-if analysis created using the CreateWhatIfAnalysis operation.<br>In addition to listing the properties provided in the `CreateWhatIfAnalysis` request, this operation lists the following properties:<br>- `CreationTime`<br>- `LastModificationTime`<br>- `Message` - If an error occurred, information about the error.<br>- `Status`
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeWhatIfAnalysis`
- CLI: `aws forecast describe-what-if-analysis`
- boto3: `describe_what_if_analysis` (client `forecast`)
- IAM actions: `forecast:DescribeWhatIfAnalysis`
- Idempotent

Request (`DescribeWhatIfAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfAnalysisArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if analysis that you are interested in. |

Response (`DescribeWhatIfAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WhatIfAnalysisName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the what-if analysis. |
| `WhatIfAnalysisArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if analysis. |
| `ForecastArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if forecast. |
| `EstimatedTimeRemainingInMinutes` | long |  | The approximate time remaining to complete the what-if analysis, in minutes. |
| `Status` | string | length 0..256; pattern `^[a-zA-Z0-9\_]+$` | The status of the what-if analysis. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>Note:<br>The `Status` of the what-if analysis must be `ACTIVE` before you can access the analysis. |
| `Message` | string |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp |  | When the what-if analysis was created. |
| `LastModificationTime` | timestamp |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |
| `TimeSeriesSelector` | [TimeSeriesSelector](shapes-1.md#timeseriesselector) |  |  |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeWhatIfForecast`

- Describes the what-if forecast created using the CreateWhatIfForecast operation.<br>In addition to listing the properties provided in the `CreateWhatIfForecast` request, this operation lists the following properties:<br>- `CreationTime`<br>- `LastModificationTime`<br>- `Message` - If an error occurred, information about the error.<br>- `Status`
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeWhatIfForecast`
- CLI: `aws forecast describe-what-if-forecast`
- boto3: `describe_what_if_forecast` (client `forecast`)
- IAM actions: `forecast:DescribeWhatIfForecast`
- Idempotent

Request (`DescribeWhatIfForecastRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfForecastArn` | string | yes | length 0..300; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if forecast that you are interested in. |

Response (`DescribeWhatIfForecastResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WhatIfForecastName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the what-if forecast. |
| `WhatIfForecastArn` | string | length 0..300; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if forecast. |
| `WhatIfAnalysisArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if analysis that contains this forecast. |
| `EstimatedTimeRemainingInMinutes` | long |  | The approximate time remaining to complete the what-if forecast, in minutes. |
| `Status` | string | length 0..256; pattern `^[a-zA-Z0-9\_]+$` | The status of the what-if forecast. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>Note:<br>The `Status` of the what-if forecast must be `ACTIVE` before you can access the forecast. |
| `Message` | string |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp |  | When the what-if forecast was created. |
| `LastModificationTime` | timestamp |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |
| `TimeSeriesTransformations` | list<[TimeSeriesTransformation](shapes-1.md#timeseriestransformation)> | length 0..30 | An array of `Action` and `TimeSeriesConditions` elements that describe what transformations were applied to which time series. |
| `TimeSeriesReplacementsDataSource` | [TimeSeriesReplacementsDataSource](shapes-1.md#timeseriesreplacementsdatasource) |  | An array of `S3Config`, `Schema`, and `Format` elements that describe the replacement time series. |
| `ForecastTypes` | list<string> | length 1..20 | The quantiles at which probabilistic forecasts are generated. You can specify up to five quantiles per what-if forecast in the CreateWhatIfForecast operation. If you didn't specify quantiles, the default values are `["0.1", "0.5", "0.9"]`. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeWhatIfForecastExport`

- Describes the what-if forecast export created using the CreateWhatIfForecastExport operation.<br>In addition to listing the properties provided in the `CreateWhatIfForecastExport` request, this operation lists the following properties:<br>- `CreationTime`<br>- `LastModificationTime`<br>- `Message` - If an error occurred, information about the error.<br>- `Status`
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.DescribeWhatIfForecastExport`
- CLI: `aws forecast describe-what-if-forecast-export`
- boto3: `describe_what_if_forecast_export` (client `forecast`)
- IAM actions: `forecast:DescribeWhatIfForecastExport`
- Idempotent

Request (`DescribeWhatIfForecastExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfForecastExportArn` | string | yes | length 0..300; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if forecast export that you are interested in. |

Response (`DescribeWhatIfForecastExportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WhatIfForecastExportArn` | string | length 0..300; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if forecast export. |
| `WhatIfForecastExportName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the what-if forecast export. |
| `WhatIfForecastArns` | list<string> |  | An array of Amazon Resource Names (ARNs) that represent all of the what-if forecasts exported in this resource. |
| `Destination` | [DataDestination](shapes-1.md#datadestination) |  |  |
| `Message` | string |  | If an error occurred, an informational message about the error. |
| `Status` | string | length 0..256 | The status of the what-if forecast. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>Note:<br>The `Status` of the what-if forecast export must be `ACTIVE` before you can access the forecast export. |
| `CreationTime` | timestamp |  | When the what-if forecast export was created. |
| `EstimatedTimeRemainingInMinutes` | long |  | The approximate time remaining to complete the what-if forecast export, in minutes. |
| `LastModificationTime` | timestamp |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |
| `Format` | string | length 0..7; pattern `^CSV\|PARQUET$` | The format of the exported data, CSV or PARQUET. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetAccuracyMetrics`

- Provides metrics on the accuracy of the models that were trained by the CreatePredictor operation. Use metrics to see how well the model performed and to decide whether to use the predictor to generate a forecast. For more information, see [Predictor Metrics](https://docs.aws.amazon.com/forecast/latest/dg/metrics.html).<br>This operation generates metrics for each backtest window that was evaluated. The number of backtest windows (`NumberOfBacktestWindows`) is specified using the EvaluationParameters object, which is optionally included in the `CreatePredictor` request. If `NumberOfBacktestWindows` isn't specified, the number defaults to one.<br>The parameters of the `filling` method determine which items contribute to the metrics. If you want all items to contribute, specify `zero`. If you want only those items that have complete data in the range being evaluated to contribute, specify `nan`. For more information, see FeaturizationMethod.<br>Note:<br>Before you can get accuracy metrics, the `Status` of the predictor must be `ACTIVE`, signifying that training has completed. To get the status, use the DescribePredictor operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.GetAccuracyMetrics`
- CLI: `aws forecast get-accuracy-metrics`
- boto3: `get_accuracy_metrics` (client `forecast`)
- IAM actions: `forecast:GetAccuracyMetrics`
- Idempotent

Request (`GetAccuracyMetricsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor to get metrics for. |

Response (`GetAccuracyMetricsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PredictorEvaluationResults` | list<[EvaluationResult](shapes-1.md#evaluationresult)> |  | An array of results from evaluating the predictor. |
| `IsAutoPredictor` | boolean |  | Whether the predictor was created with CreateAutoPredictor. |
| `AutoMLOverrideStrategy` | [AutoMLOverrideStrategy](shapes-1.md#automloverridestrategy) |  | Note:<br>The `LatencyOptimized` AutoML override strategy is only available in private beta. Contact Amazon Web Services Support or your account manager to learn more about access privileges.<br>The AutoML strategy used to train the predictor. Unless `LatencyOptimized` is specified, the AutoML strategy optimizes predictor accuracy.<br>This parameter is only valid for predictors trained using AutoML. |
| `OptimizationMetric` | [OptimizationMetric](shapes-1.md#optimizationmetric) |  | The accuracy metric used to optimize the predictor. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListDatasetGroups`

- Returns a list of dataset groups created using the [CreateDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDatasetGroup.html) operation. For each dataset group, this operation returns a summary of its properties, including its Amazon Resource Name (ARN). You can retrieve the complete set of properties by using the dataset group ARN with the [DescribeDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDatasetGroup.html) operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListDatasetGroups`
- CLI: `aws forecast list-dataset-groups`
- boto3: `list_dataset_groups` (client `forecast`)
- IAM actions: `forecast:ListDatasetGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DatasetGroups`, pageSize `MaxResults`
- Idempotent

Request (`ListDatasetGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items to return in the response. |

Response (`ListDatasetGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetGroups` | list<[DatasetGroupSummary](shapes-1.md#datasetgroupsummary)> |  | An array of objects that summarize each dataset group's properties. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListDatasetImportJobs`

- Returns a list of dataset import jobs created using the [CreateDatasetImportJob](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDatasetImportJob.html) operation. For each import job, this operation returns a summary of its properties, including its Amazon Resource Name (ARN). You can retrieve the complete set of properties by using the ARN with the [DescribeDatasetImportJob](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDatasetImportJob.html) operation. You can filter the list by providing an array of [Filter](https://docs.aws.amazon.com/forecast/latest/dg/API_Filter.html) objects.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListDatasetImportJobs`
- CLI: `aws forecast list-dataset-import-jobs`
- boto3: `list_dataset_import_jobs` (client `forecast`)
- IAM actions: `forecast:ListDatasetImportJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DatasetImportJobs`, pageSize `MaxResults`
- Idempotent

Request (`ListDatasetImportJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items to return in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, you provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the datasets that match the statement from the list, respectively. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`. To include the datasets that match the statement, specify `IS`. To exclude matching datasets, specify `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. Valid values are `DatasetArn` and `Status`.<br>- `Value` - The value to match.<br>For example, to list all dataset import jobs whose status is ACTIVE, you specify the following filter:<br>`"Filters": [ { "Condition": "IS", "Key": "Status", "Value": "ACTIVE" } ]` |

Response (`ListDatasetImportJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetImportJobs` | list<[DatasetImportJobSummary](shapes-1.md#datasetimportjobsummary)> |  | An array of objects that summarize each dataset import job's properties. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListDatasets`

- Returns a list of datasets created using the [CreateDataset](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDataset.html) operation. For each dataset, a summary of its properties, including its Amazon Resource Name (ARN), is returned. To retrieve the complete set of properties, use the ARN with the [DescribeDataset](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDataset.html) operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListDatasets`
- CLI: `aws forecast list-datasets`
- boto3: `list_datasets` (client `forecast`)
- IAM actions: `forecast:ListDatasets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Datasets`, pageSize `MaxResults`
- Idempotent

Request (`ListDatasetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items to return in the response. |

Response (`ListDatasetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Datasets` | list<[DatasetSummary](shapes-1.md#datasetsummary)> |  | An array of objects that summarize each dataset's properties. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListExplainabilities`

- Returns a list of Explainability resources created using the CreateExplainability operation. This operation returns a summary for each Explainability. You can filter the list using an array of Filter objects.<br>To retrieve the complete set of properties for a particular Explainability resource, use the ARN with the DescribeExplainability operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListExplainabilities`
- CLI: `aws forecast list-explainabilities`
- boto3: `list_explainabilities` (client `forecast`)
- IAM actions: `forecast:ListExplainabilities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Explainabilities`, pageSize `MaxResults`
- Idempotent

Request (`ListExplainabilitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a NextToken. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items returned in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the resources that match the statement from the list. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. Valid values are `ResourceArn` and `Status`.<br>- `Value` - The value to match. |

Response (`ListExplainabilitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Explainabilities` | list<[ExplainabilitySummary](shapes-1.md#explainabilitysummary)> |  | An array of objects that summarize the properties of each Explainability resource. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | Returns this token if the response is truncated. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListExplainabilityExports`

- Returns a list of Explainability exports created using the CreateExplainabilityExport operation. This operation returns a summary for each Explainability export. You can filter the list using an array of Filter objects.<br>To retrieve the complete set of properties for a particular Explainability export, use the ARN with the DescribeExplainability operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListExplainabilityExports`
- CLI: `aws forecast list-explainability-exports`
- boto3: `list_explainability_exports` (client `forecast`)
- IAM actions: `forecast:ListExplainabilityExports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ExplainabilityExports`, pageSize `MaxResults`
- Idempotent

Request (`ListExplainabilityExportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a NextToken. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items to return in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude resources that match the statement from the list. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. Valid values are `ResourceArn` and `Status`.<br>- `Value` - The value to match. |

Response (`ListExplainabilityExportsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExplainabilityExports` | list<[ExplainabilityExportSummary](shapes-1.md#explainabilityexportsummary)> |  | An array of objects that summarize the properties of each Explainability export. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | Returns this token if the response is truncated. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListForecastExportJobs`

- Returns a list of forecast export jobs created using the CreateForecastExportJob operation. For each forecast export job, this operation returns a summary of its properties, including its Amazon Resource Name (ARN). To retrieve the complete set of properties, use the ARN with the DescribeForecastExportJob operation. You can filter the list using an array of Filter objects.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListForecastExportJobs`
- CLI: `aws forecast list-forecast-export-jobs`
- boto3: `list_forecast_export_jobs` (client `forecast`)
- IAM actions: `forecast:ListForecastExportJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ForecastExportJobs`, pageSize `MaxResults`
- Idempotent

Request (`ListForecastExportJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items to return in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, you provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the forecast export jobs that match the statement from the list, respectively. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`. To include the forecast export jobs that match the statement, specify `IS`. To exclude matching forecast export jobs, specify `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. Valid values are `ForecastArn` and `Status`.<br>- `Value` - The value to match.<br>For example, to list all jobs that export a forecast named electricityforecast, specify the following filter:<br>`"Filters": [ { "Condition": "IS", "Key": "ForecastArn", "Value": "arn:aws:forecast:us-west-2:<acct-id>:forecast/electricityforecast" } ]` |

Response (`ListForecastExportJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ForecastExportJobs` | list<[ForecastExportJobSummary](shapes-1.md#forecastexportjobsummary)> |  | An array of objects that summarize each export job's properties. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListForecasts`

- Returns a list of forecasts created using the CreateForecast operation. For each forecast, this operation returns a summary of its properties, including its Amazon Resource Name (ARN). To retrieve the complete set of properties, specify the ARN with the DescribeForecast operation. You can filter the list using an array of Filter objects.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListForecasts`
- CLI: `aws forecast list-forecasts`
- boto3: `list_forecasts` (client `forecast`)
- IAM actions: `forecast:ListForecasts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Forecasts`, pageSize `MaxResults`
- Idempotent

Request (`ListForecastsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items to return in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, you provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the forecasts that match the statement from the list, respectively. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`. To include the forecasts that match the statement, specify `IS`. To exclude matching forecasts, specify `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. Valid values are `DatasetGroupArn`, `PredictorArn`, and `Status`.<br>- `Value` - The value to match.<br>For example, to list all forecasts whose status is not ACTIVE, you would specify:<br>`"Filters": [ { "Condition": "IS_NOT", "Key": "Status", "Value": "ACTIVE" } ]` |

Response (`ListForecastsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Forecasts` | list<[ForecastSummary](shapes-1.md#forecastsummary)> |  | An array of objects that summarize each forecast's properties. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListMonitorEvaluations`

- Returns a list of the monitoring evaluation results and predictor events collected by the monitor resource during different windows of time.<br>For information about monitoring see predictor-monitoring. For more information about retrieving monitoring results see [Viewing Monitoring Results](https://docs.aws.amazon.com/forecast/latest/dg/predictor-monitoring-results.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListMonitorEvaluations`
- CLI: `aws forecast list-monitor-evaluations`
- boto3: `list_monitor_evaluations` (client `forecast`)
- IAM actions: `forecast:ListMonitorEvaluations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PredictorMonitorEvaluations`, pageSize `MaxResults`
- Idempotent

Request (`ListMonitorEvaluationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of monitoring results to return. |
| `MonitorArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the monitor resource to get results from. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the resources that match the statement from the list. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. The only valid value is `EvaluationState`.<br>- `Value` - The value to match. Valid values are only `SUCCESS` or `FAILURE`.<br>For example, to list only successful monitor evaluations, you would specify:<br>`"Filters": [ { "Condition": "IS", "Key": "EvaluationState", "Value": "SUCCESS" } ]` |

Response (`ListMonitorEvaluationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..3000; pattern `^.+$` | If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `PredictorMonitorEvaluations` | list<[PredictorMonitorEvaluation](shapes-1.md#predictormonitorevaluation)> |  | The monitoring results and predictor events collected by the monitor resource during different windows of time.<br>For information about monitoring see [Viewing Monitoring Results](https://docs.aws.amazon.com/forecast/latest/dg/predictor-monitoring-results.html). For more information about retrieving monitoring results see [Viewing Monitoring Results](https://docs.aws.amazon.com/forecast/latest/dg/predictor-monitoring-results.html). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListMonitors`

- Returns a list of monitors created with the CreateMonitor operation and CreateAutoPredictor operation. For each monitor resource, this operation returns of a summary of its properties, including its Amazon Resource Name (ARN). You can retrieve a complete set of properties of a monitor resource by specify the monitor's ARN in the DescribeMonitor operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListMonitors`
- CLI: `aws forecast list-monitors`
- boto3: `list_monitors` (client `forecast`)
- IAM actions: `forecast:ListMonitors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Monitors`, pageSize `MaxResults`
- Idempotent

Request (`ListMonitorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of monitors to include in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the resources that match the statement from the list. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. The only valid value is `Status`.<br>- `Value` - The value to match.<br>For example, to list all monitors who's status is ACTIVE, you would specify:<br>`"Filters": [ { "Condition": "IS", "Key": "Status", "Value": "ACTIVE" } ]` |

Response (`ListMonitorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Monitors` | list<[MonitorSummary](shapes-1.md#monitorsummary)> |  | An array of objects that summarize each monitor's properties. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListPredictorBacktestExportJobs`

- Returns a list of predictor backtest export jobs created using the CreatePredictorBacktestExportJob operation. This operation returns a summary for each backtest export job. You can filter the list using an array of Filter objects.<br>To retrieve the complete set of properties for a particular backtest export job, use the ARN with the DescribePredictorBacktestExportJob operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListPredictorBacktestExportJobs`
- CLI: `aws forecast list-predictor-backtest-export-jobs`
- boto3: `list_predictor_backtest_export_jobs` (client `forecast`)
- IAM actions: `forecast:ListPredictorBacktestExportJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PredictorBacktestExportJobs`, pageSize `MaxResults`
- Idempotent

Request (`ListPredictorBacktestExportJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a NextToken. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items to return in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the predictor backtest export jobs that match the statement from the list. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`. To include the predictor backtest export jobs that match the statement, specify `IS`. To exclude matching predictor backtest export jobs, specify `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. Valid values are `PredictorArn` and `Status`.<br>- `Value` - The value to match. |

Response (`ListPredictorBacktestExportJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PredictorBacktestExportJobs` | list<[PredictorBacktestExportJobSummary](shapes-1.md#predictorbacktestexportjobsummary)> |  | An array of objects that summarize the properties of each predictor backtest export job. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | Returns this token if the response is truncated. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListPredictors`

- Returns a list of predictors created using the CreateAutoPredictor or CreatePredictor operations. For each predictor, this operation returns a summary of its properties, including its Amazon Resource Name (ARN).<br>You can retrieve the complete set of properties by using the ARN with the DescribeAutoPredictor and DescribePredictor operations. You can filter the list using an array of Filter objects.
- HTTP: `POST /` with `X-Amz-Target: AmazonForecast.ListPredictors`
- CLI: `aws forecast list-predictors`
- boto3: `list_predictors` (client `forecast`)
- IAM actions: `forecast:ListPredictors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Predictors`, pageSize `MaxResults`
- Idempotent

Request (`ListPredictorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..3000; pattern `^.+$` | If the result of the previous request was truncated, the response includes a `NextToken`. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours. |
| `MaxResults` | integer | no | range 1..100 | The number of items to return in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of filters. For each filter, you provide a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the predictors that match the statement from the list, respectively. The match statement consists of a key and a value.<br>Filter properties<br>- `Condition` - The condition to apply. Valid values are `IS` and `IS_NOT`. To include the predictors that match the statement, specify `IS`. To exclude matching predictors, specify `IS_NOT`.<br>- `Key` - The name of the parameter to filter on. Valid values are `DatasetGroupArn` and `Status`.<br>- `Value` - The value to match.<br>For example, to list all predictors whose status is ACTIVE, you would specify:<br>`"Filters": [ { "Condition": "IS", "Key": "Status", "Value": "ACTIVE" } ]` |

Response (`ListPredictorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Predictors` | list<[PredictorSummary](shapes-1.md#predictorsummary)> |  | An array of objects that summarize each predictor's properties. |
| `NextToken` | string | length 1..3000; pattern `^.+$` | If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/forecast/service/2018-06-26/forecast-2018-06-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_forecast.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateWhatIfForecast`: `forecast:CreateWhatIfForecast` (linked to https://docs.aws.amazon.com/forecast/latest/dg/API_CreateWhatIfForecast.html) | `CreateWhatIfForecastExport`: `forecast:CreateWhatIfForecastExport` (linked to https://docs.aws.amazon.com/forecast/latest/dg/API_CreateWhatIfForecastExport.html) | `DeleteWhatIfForecast`: `forecast:DeleteWhatIfForecast` (linked to https://docs.aws.amazon.com/forecast/latest/dg/API_DeleteWhatIfForecast.html) | `DeleteWhatIfForecastExport`: `forecast:DeleteWhatIfForecastExport` (linked to https://docs.aws.amazon.com/forecast/latest/dg/API_DeleteWhatIfForecastExport.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/forecast/2018-06-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/forecast/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

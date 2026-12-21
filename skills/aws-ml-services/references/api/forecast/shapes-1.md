---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/forecast/service/2018-06-26/forecast-2018-06-26.json
---

# Amazon Forecast Service data types (forecast)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `forecast`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/forecast/service/2018-06-26/forecast-2018-06-26.json#L5666-L5676 (shape `FeaturizationMethodName`, lines 5666-5676 of the model file, verbatim):

```json
    "com.amazonaws.forecast#FeaturizationMethodName": {
      "type": "enum",
      "members": {
        "filling": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "filling"
          }
        }
      }
    },
```

## Options / Props

### Action

- Kind: structure
- Defines the modifications that you are making to an attribute for a what-if forecast. For example, you can use this operation to create a what-if forecast that investigates a 10% off sale on all shoes. To do this, you specify `"AttributeName": "shoes"`, `"Operation": "MULTIPLY"`, and `"Value": "0.90"`. Pair this operation with the TimeSeriesCondition operation within the CreateWhatIfForecastRequest$TimeSeriesTransformations operation to define a subset of attribute items that are modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The related time series that you are modifying. This value is case insensitive. |
| `Operation` | [Operation](shapes-1.md#operation) | yes |  | The operation that is applied to the provided attribute. Operations include:<br>- `ADD` - adds `Value` to all rows of `AttributeName`.<br>- `SUBTRACT` - subtracts `Value` from all rows of `AttributeName`.<br>- `MULTIPLY` - multiplies all rows of `AttributeName` by `Value`.<br>- `DIVIDE` - divides all rows of `AttributeName` by `Value`. |
| `Value` | double | yes |  | The value that is applied for the chosen `Operation`. |

### AdditionalDataset

- Kind: structure
- Describes an additional dataset. This object is part of the DataConfig object. Forecast supports the Weather Index and Holidays additional datasets.<br>Weather Index<br>The Amazon Forecast Weather Index is a built-in dataset that incorporates historical and projected weather information into your model. The Weather Index supplements your datasets with over two years of historical weather data and up to 14 days of projected weather data. For more information, see [Amazon Forecast Weather Index](https://docs.aws.amazon.com/forecast/latest/dg/weather.html).<br>Holidays<br>Holidays is a built-in dataset that incorporates national holiday information into your model. It provides native support for the holiday calendars of 66 countries. To view the holiday calendars, refer to the [Jollyday](http://jollyday.sourceforge.net/data.html) library. For more information, see [Holidays Featurization](https://docs.aws.amazon.com/forecast/latest/dg/holidays.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the additional dataset. Valid names: `"holiday"` and `"weather"`. |
| `Configuration` | map<string, list<string>> | no |  | Weather Index<br>To enable the Weather Index, do not specify a value for `Configuration`.<br>Holidays<br>Holidays<br>To enable Holidays, set `CountryCode` to one of the following two-letter country codes:<br>- "AL" - ALBANIA<br>- "AR" - ARGENTINA<br>- "AT" - AUSTRIA<br>- "AU" - AUSTRALIA<br>- "BA" - BOSNIA HERZEGOVINA<br>- "BE" - BELGIUM<br>- "BG" - BULGARIA<br>- "BO" - BOLIVIA<br>- "BR" - BRAZIL<br>- "BY" - BELARUS<br>- "CA" - CANADA<br>- "CL" - CHILE<br>- "CO" - COLOMBIA<br>- "CR" - COSTA RICA<br>- "HR" - CROATIA<br>- "CZ" - CZECH REPUBLIC<br>- "DK" - DENMARK<br>- "EC" - ECUADOR<br>- "EE" - ESTONIA<br>- "ET" - ETHIOPIA<br>- "FI" - FINLAND<br>- "FR" - FRANCE<br>- "DE" - GERMANY<br>- "GR" - GREECE<br>- "HU" - HUNGARY<br>- "IS" - ICELAND<br>- "IN" - INDIA<br>- "IE" - IRELAND<br>- "IT" - ITALY<br>- "JP" - JAPAN<br>- "KZ" - KAZAKHSTAN<br>- "KR" - KOREA<br>- "LV" - LATVIA<br>- "LI" - LIECHTENSTEIN<br>- "LT" - LITHUANIA<br>- "LU" - LUXEMBOURG<br>- "MK" - MACEDONIA<br>- "MT" - MALTA<br>- "MX" - MEXICO<br>- "MD" - MOLDOVA<br>- "ME" - MONTENEGRO<br>- "NL" - NETHERLANDS<br>- "NZ" - NEW ZEALAND<br>- "NI" - NICARAGUA<br>- "NG" - NIGERIA<br>- "NO" - NORWAY<br>- "PA" - PANAMA<br>- "PY" - PARAGUAY<br>- "PE" - PERU<br>- "PL" - POLAND<br>- "PT" - PORTUGAL<br>- "RO" - ROMANIA<br>- "RU" - RUSSIA<br>- "RS" - SERBIA<br>- "SK" - SLOVAKIA<br>- "SI" - SLOVENIA<br>- "ZA" - SOUTH AFRICA<br>- "ES" - SPAIN<br>- "SE" - SWEDEN<br>- "CH" - SWITZERLAND<br>- "UA" - UKRAINE<br>- "AE" - UNITED ARAB EMIRATES<br>- "US" - UNITED STATES<br>- "UK" - UNITED KINGDOM<br>- "UY" - URUGUAY<br>- "VE" - VENEZUELA |

### AttributeConfig

- Kind: structure
- Provides information about the method used to transform attributes.<br>The following is an example using the RETAIL domain:<br>`{`<br>`"AttributeName": "demand",`<br>`"Transformations": {"aggregation": "sum", "middlefill": "zero", "backfill": "zero"}`<br>`}`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the attribute as specified in the schema. Amazon Forecast supports the target field of the target time series and the related time series datasets. For example, for the RETAIL domain, the target is `demand`. |
| `Transformations` | map<string, string> | yes | length 1..20 | The method parameters (key-value pairs), which are a map of override parameters. Specify these parameters to override the default values. Related Time Series attributes do not accept aggregation parameters.<br>The following list shows the parameters and their valid values for the "filling" featurization method for a Target Time Series dataset. Default values are bolded.<br>- `aggregation`: sum, `avg`, `first`, `min`, `max`<br>- `frontfill`: none<br>- `middlefill`: zero, `nan` (not a number), `value`, `median`, `mean`, `min`, `max`<br>- `backfill`: zero, `nan`, `value`, `median`, `mean`, `min`, `max`<br>The following list shows the parameters and their valid values for a Related Time Series featurization method (there are no defaults):<br>- `middlefill`: `zero`, `value`, `median`, `mean`, `min`, `max`<br>- `backfill`: `zero`, `value`, `median`, `mean`, `min`, `max`<br>- `futurefill`: `zero`, `value`, `median`, `mean`, `min`, `max`<br>To set a filling method to a specific value, set the fill parameter to `value` and define the value in a corresponding `_value` parameter. For example, to set backfilling to a value of 2, include the following: `"backfill": "value"` and `"backfill_value":"2"`. |

### AttributeType

- Kind: enum

| Value | Description |
|---|---|
| `string` |  |
| `integer` |  |
| `float` |  |
| `timestamp` |  |
| `geolocation` |  |

### AutoMLOverrideStrategy

- Kind: enum

| Value | Description |
|---|---|
| `LatencyOptimized` |  |
| `AccuracyOptimized` |  |

### Baseline

- Kind: structure
- Metrics you can use as a baseline for comparison purposes. Use these metrics when you interpret monitoring results for an auto predictor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorBaseline` | [PredictorBaseline](shapes-1.md#predictorbaseline) | no |  | The initial [accuracy metrics](https://docs.aws.amazon.com/forecast/latest/dg/metrics.html) for the predictor you are monitoring. Use these metrics as a baseline for comparison purposes as you use your predictor and the metrics change. |

### BaselineMetric

- Kind: structure
- An individual metric that you can use for comparison as you evaluate your monitoring results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the metric. |
| `Value` | double | no |  | The value for the metric. |

### CategoricalParameterRange

- Kind: structure
- Specifies a categorical hyperparameter and it's range of tunable values. This object is part of the ParameterRanges object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the categorical hyperparameter to tune. |
| `Values` | list<string> | yes | length 1..20 | A list of the tunable categories for the hyperparameter. |

### Condition

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |
| `LESS_THAN` |  |
| `GREATER_THAN` |  |

### ContinuousParameterRange

- Kind: structure
- Specifies a continuous hyperparameter and it's range of tunable values. This object is part of the ParameterRanges object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the hyperparameter to tune. |
| `MaxValue` | double | yes |  | The maximum tunable value of the hyperparameter. |
| `MinValue` | double | yes |  | The minimum tunable value of the hyperparameter. |
| `ScalingType` | [ScalingType](shapes-1.md#scalingtype) | no |  | The scale that hyperparameter tuning uses to search the hyperparameter range. Valid values:<br>Auto<br>Amazon Forecast hyperparameter tuning chooses the best scale for the hyperparameter.<br>Linear<br>Hyperparameter tuning searches the values in the hyperparameter range by using a linear scale.<br>Logarithmic<br>Hyperparameter tuning searches the values in the hyperparameter range by using a logarithmic scale.<br>Logarithmic scaling works only for ranges that have values greater than 0.<br>ReverseLogarithmic<br>hyperparameter tuning searches the values in the hyperparameter range by using a reverse logarithmic scale.<br>Reverse logarithmic scaling works only for ranges that are entirely within the range 0 \<= x \< 1.0.<br>For information about choosing a hyperparameter scale, see [Hyperparameter Scaling](http://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-define-ranges.html#scaling-type). One of the following values: |

### DataConfig

- Kind: structure
- The data configuration for your dataset group and any additional datasets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the dataset group used to train the predictor. |
| `AttributeConfigs` | list<[AttributeConfig](shapes-1.md#attributeconfig)> | no | length 1..50 | Aggregation and filling options for attributes in your dataset group. |
| `AdditionalDatasets` | list<[AdditionalDataset](shapes-1.md#additionaldataset)> | no | length 1..2 | Additional built-in datasets like Holidays and the Weather Index. |

### DataDestination

- Kind: structure
- The destination for an export job. Provide an S3 path, an Identity and Access Management (IAM) role that allows Amazon Forecast to access the location, and an Key Management Service (KMS) key (optional).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Config` | [S3Config](shapes-1.md#s3config) | yes |  | The path to an Amazon Simple Storage Service (Amazon S3) bucket along with the credentials to access the bucket. |

### DataSource

- Kind: structure
- The source of your data, an Identity and Access Management (IAM) role that allows Amazon Forecast to access the data and, optionally, an Key Management Service (KMS) key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Config` | [S3Config](shapes-1.md#s3config) | yes |  | The path to the data stored in an Amazon Simple Storage Service (Amazon S3) bucket along with the credentials to access the data. |

### DatasetGroupSummary

- Kind: structure
- Provides a summary of the dataset group properties used in the [ListDatasetGroups](https://docs.aws.amazon.com/forecast/latest/dg/API_ListDatasetGroups.html) operation. To get the complete set of properties, call the [DescribeDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDatasetGroup.html) operation, and provide the `DatasetGroupArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group. |
| `DatasetGroupName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the dataset group. |
| `CreationTime` | timestamp | no |  | When the dataset group was created. |
| `LastModificationTime` | timestamp | no |  | When the dataset group was created or last updated from a call to the [UpdateDatasetGroup](https://docs.aws.amazon.com/forecast/latest/dg/API_UpdateDatasetGroup.html) operation. While the dataset group is being updated, `LastModificationTime` is the current time of the `ListDatasetGroups` call. |

### DatasetImportJobSummary

- Kind: structure
- Provides a summary of the dataset import job properties used in the [ListDatasetImportJobs](https://docs.aws.amazon.com/forecast/latest/dg/API_ListDatasetImportJobs.html) operation. To get the complete set of properties, call the [DescribeDatasetImportJob](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDatasetImportJob.html) operation, and provide the `DatasetImportJobArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetImportJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset import job. |
| `DatasetImportJobName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the dataset import job. |
| `DataSource` | [DataSource](shapes-1.md#datasource) | no |  | The location of the training data to import and an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the data. The training data must be stored in an Amazon S3 bucket.<br>If encryption is used, `DataSource` includes an Key Management Service (KMS) key. |
| `Status` | string | no | length 0..256 | The status of the dataset import job. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED` |
| `Message` | string | no |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp | no |  | When the dataset import job was created. |
| `LastModificationTime` | timestamp | no |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |
| `ImportMode` | [ImportMode](shapes-1.md#importmode) | no |  | The import mode of the dataset import job, FULL or INCREMENTAL. |

### DatasetSummary

- Kind: structure
- Provides a summary of the dataset properties used in the [ListDatasets](https://docs.aws.amazon.com/forecast/latest/dg/API_ListDatasets.html) operation. To get the complete set of properties, call the [DescribeDataset](https://docs.aws.amazon.com/forecast/latest/dg/API_DescribeDataset.html) operation, and provide the `DatasetArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset. |
| `DatasetName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the dataset. |
| `DatasetType` | [DatasetType](shapes-1.md#datasettype) | no |  | The dataset type. |
| `Domain` | [Domain](shapes-1.md#domain) | no |  | The domain associated with the dataset. |
| `CreationTime` | timestamp | no |  | When the dataset was created. |
| `LastModificationTime` | timestamp | no |  | When you create a dataset, `LastModificationTime` is the same as `CreationTime`. While data is being imported to the dataset, `LastModificationTime` is the current time of the `ListDatasets` call. After a [CreateDatasetImportJob](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDatasetImportJob.html) operation has finished, `LastModificationTime` is when the import job completed or failed. |

### DatasetType

- Kind: enum

| Value | Description |
|---|---|
| `TARGET_TIME_SERIES` |  |
| `RELATED_TIME_SERIES` |  |
| `ITEM_METADATA` |  |

### DayOfWeek

- Kind: enum

| Value | Description |
|---|---|
| `MONDAY` |  |
| `TUESDAY` |  |
| `WEDNESDAY` |  |
| `THURSDAY` |  |
| `FRIDAY` |  |
| `SATURDAY` |  |
| `SUNDAY` |  |

### Domain

- Kind: enum

| Value | Description |
|---|---|
| `RETAIL` |  |
| `CUSTOM` |  |
| `INVENTORY_PLANNING` |  |
| `EC2_CAPACITY` |  |
| `WORK_FORCE` |  |
| `WEB_TRAFFIC` |  |
| `METRICS` |  |

### EncryptionConfig

- Kind: structure
- An Key Management Service (KMS) key and an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the key. You can specify this optional object in the CreateDataset and CreatePredictor requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the IAM role that Amazon Forecast can assume to access the KMS key.<br>Passing a role across Amazon Web Services accounts is not allowed. If you pass a role that isn't in your account, you get an `InvalidInputException` error. |
| `KMSKeyArn` | string | yes | length 0..256; pattern `^arn:aws:kms:.*:key/` | The Amazon Resource Name (ARN) of the KMS key. |

### ErrorMetric

- Kind: structure
- Provides detailed error metrics to evaluate the performance of a predictor. This object is part of the Metrics object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForecastType` | string | no | length 2..4; pattern `^(^0?\.\d\d?$\|^mean$)$` | The Forecast type used to compute WAPE, MAPE, MASE, and RMSE. |
| `WAPE` | double | no |  | The weighted absolute percentage error (WAPE). |
| `RMSE` | double | no |  | The root-mean-square error (RMSE). |
| `MASE` | double | no |  | The Mean Absolute Scaled Error (MASE) |
| `MAPE` | double | no |  | The Mean Absolute Percentage Error (MAPE) |

### EvaluationParameters

- Kind: structure
- Parameters that define how to split a dataset into training data and testing data, and the number of iterations to perform. These parameters are specified in the predefined algorithms but you can override them in the CreatePredictor request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfBacktestWindows` | integer | no |  | The number of times to split the input data. The default is 1. Valid values are 1 through 5. |
| `BackTestWindowOffset` | integer | no |  | The point from the end of the dataset where you want to split the data for model training and testing (evaluation). Specify the value as the number of data points. The default is the value of the forecast horizon. `BackTestWindowOffset` can be used to mimic a past virtual forecast start date. This value must be greater than or equal to the forecast horizon and less than half of the TARGET_TIME_SERIES dataset length.<br>`ForecastHorizon` \<= `BackTestWindowOffset` \< 1/2 \* TARGET_TIME_SERIES dataset length |

### EvaluationResult

- Kind: structure
- The results of evaluating an algorithm. Returned as part of the GetAccuracyMetrics response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlgorithmArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the algorithm that was evaluated. |
| `TestWindows` | list<[WindowSummary](shapes-1.md#windowsummary)> | no |  | The array of test windows used for evaluating the algorithm. The `NumberOfBacktestWindows` from the EvaluationParameters object determines the number of windows in the array. |

### EvaluationType

- Kind: enum

| Value | Description |
|---|---|
| `SUMMARY` |  |
| `COMPUTED` |  |

### ExplainabilityConfig

- Kind: structure
- The ExplainabilityConfig data type defines the number of time series and time points included in CreateExplainability.<br>If you provide a predictor ARN for `ResourceArn`, you must set both `TimePointGranularity` and `TimeSeriesGranularity` to “ALL”. When creating Predictor Explainability, Amazon Forecast considers all time series and time points.<br>If you provide a forecast ARN for `ResourceArn`, you can set `TimePointGranularity` and `TimeSeriesGranularity` to either “ALL” or “Specific”.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeSeriesGranularity` | [TimeSeriesGranularity](shapes-1.md#timeseriesgranularity) | yes |  | To create an Explainability for all time series in your datasets, use `ALL`. To create an Explainability for specific time series in your datasets, use `SPECIFIC`.<br>Specify time series by uploading a CSV or Parquet file to an Amazon S3 bucket and set the location within the DataDestination data type. |
| `TimePointGranularity` | [TimePointGranularity](shapes-1.md#timepointgranularity) | yes |  | To create an Explainability for all time points in your forecast horizon, use `ALL`. To create an Explainability for specific time points in your forecast horizon, use `SPECIFIC`.<br>Specify time points with the `StartDateTime` and `EndDateTime` parameters within the CreateExplainability operation. |

### ExplainabilityExportSummary

- Kind: structure
- Provides a summary of the Explainability export properties used in the ListExplainabilityExports operation. To get a complete set of properties, call the DescribeExplainabilityExport operation, and provide the `ExplainabilityExportArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExplainabilityExportArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explainability export. |
| `ExplainabilityExportName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the Explainability export |
| `Destination` | [DataDestination](shapes-1.md#datadestination) | no |  |  |
| `Status` | string | no | length 0..256 | The status of the Explainability export. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED` |
| `Message` | string | no |  | Information about any errors that may have occurred during the Explainability export. |
| `CreationTime` | timestamp | no |  | When the Explainability was created. |
| `LastModificationTime` | timestamp | no |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |

### ExplainabilityInfo

- Kind: structure
- Provides information about the Explainability resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExplainabilityArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explainability. |
| `Status` | string | no | length 0..256 | The status of the Explainability. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED` |

### ExplainabilitySummary

- Kind: structure
- Provides a summary of the Explainability properties used in the ListExplainabilities operation. To get a complete set of properties, call the DescribeExplainability operation, and provide the listed `ExplainabilityArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExplainabilityArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Explainability. |
| `ExplainabilityName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the Explainability. |
| `ResourceArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Predictor or Forecast used to create the Explainability. |
| `ExplainabilityConfig` | [ExplainabilityConfig](shapes-1.md#explainabilityconfig) | no |  | The configuration settings that define the granularity of time series and time points for the Explainability. |
| `Status` | string | no | length 0..256 | The status of the Explainability. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED` |
| `Message` | string | no |  | Information about any errors that may have occurred during the Explainability creation process. |
| `CreationTime` | timestamp | no |  | When the Explainability was created. |
| `LastModificationTime` | timestamp | no |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |

### Featurization

- Kind: structure
- Note:<br>This object belongs to the CreatePredictor operation. If you created your predictor with CreateAutoPredictor, see AttributeConfig.<br>Provides featurization (transformation) information for a dataset field. This object is part of the FeaturizationConfig object.<br>For example:<br>`{`<br>`"AttributeName": "demand",`<br>`FeaturizationPipeline [ {`<br>`"FeaturizationMethodName": "filling",`<br>`"FeaturizationMethodParameters": {"aggregation": "avg", "backfill": "nan"}`<br>`} ]`<br>`}`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the schema attribute that specifies the data field to be featurized. Amazon Forecast supports the target field of the `TARGET_TIME_SERIES` and the `RELATED_TIME_SERIES` datasets. For example, for the `RETAIL` domain, the target is `demand`, and for the `CUSTOM` domain, the target is `target_value`. For more information, see howitworks-missing-values. |
| `FeaturizationPipeline` | list<[FeaturizationMethod](shapes-1.md#featurizationmethod)> | no | length 1..1 | An array of one `FeaturizationMethod` object that specifies the feature transformation method. |

### FeaturizationConfig

- Kind: structure
- Note:<br>This object belongs to the CreatePredictor operation. If you created your predictor with CreateAutoPredictor, see AttributeConfig.<br>In a CreatePredictor operation, the specified algorithm trains a model using the specified dataset group. You can optionally tell the operation to modify data fields prior to training a model. These modifications are referred to as featurization.<br>You define featurization using the `FeaturizationConfig` object. You specify an array of transformations, one for each field that you want to featurize. You then include the `FeaturizationConfig` object in your `CreatePredictor` request. Amazon Forecast applies the featurization to the `TARGET_TIME_SERIES` and `RELATED_TIME_SERIES` datasets before model training.<br>You can create multiple featurization configurations. For example, you might call the `CreatePredictor` operation twice by specifying different featurization configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForecastFrequency` | string | yes | length 1..5; pattern `^Y\|M\|W\|D\|H\|30min\|15min\|10min\|5min\|1min$` | The frequency of predictions in a forecast.<br>Valid intervals are an integer followed by Y (Year), M (Month), W (Week), D (Day), H (Hour), and min (Minute). For example, "1D" indicates every day and "15min" indicates every 15 minutes. You cannot specify a value that would overlap with the next larger frequency. That means, for example, you cannot specify a frequency of 60 minutes, because that is equivalent to 1 hour. The valid values for each frequency are the following:<br>- Minute - 1-59<br>- Hour - 1-23<br>- Day - 1-6<br>- Week - 1-4<br>- Month - 1-11<br>- Year - 1<br>Thus, if you want every other week forecasts, specify "2W". Or, if you want quarterly forecasts, you specify "3M".<br>The frequency must be greater than or equal to the TARGET_TIME_SERIES dataset frequency.<br>When a RELATED_TIME_SERIES dataset is provided, the frequency must be equal to the TARGET_TIME_SERIES dataset frequency. |
| `ForecastDimensions` | list<string> | no | length 1..10 | An array of dimension (field) names that specify how to group the generated forecast.<br>For example, suppose that you are generating a forecast for item sales across all of your stores, and your dataset contains a `store_id` field. If you want the sales forecast for each item by store, you would specify `store_id` as the dimension.<br>All forecast dimensions specified in the `TARGET_TIME_SERIES` dataset don't need to be specified in the `CreatePredictor` request. All forecast dimensions specified in the `RELATED_TIME_SERIES` dataset must be specified in the `CreatePredictor` request. |
| `Featurizations` | list<[Featurization](shapes-1.md#featurization)> | no | length 1..50 | An array of featurization (transformation) information for the fields of a dataset. |

### FeaturizationMethod

- Kind: structure
- Provides information about the method that featurizes (transforms) a dataset field. The method is part of the `FeaturizationPipeline` of the Featurization object.<br>The following is an example of how you specify a `FeaturizationMethod` object.<br>`{`<br>`"FeaturizationMethodName": "filling",`<br>`"FeaturizationMethodParameters": {"aggregation": "sum", "middlefill": "zero", "backfill": "zero"}`<br>`}`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeaturizationMethodName` | [FeaturizationMethodName](shapes-1.md#featurizationmethodname) | yes |  | The name of the method. The "filling" method is the only supported method. |
| `FeaturizationMethodParameters` | map<string, string> | no | length 1..20 | The method parameters (key-value pairs), which are a map of override parameters. Specify these parameters to override the default values. Related Time Series attributes do not accept aggregation parameters.<br>The following list shows the parameters and their valid values for the "filling" featurization method for a Target Time Series dataset. Bold signifies the default value.<br>- `aggregation`: sum, `avg`, `first`, `min`, `max`<br>- `frontfill`: none<br>- `middlefill`: zero, `nan` (not a number), `value`, `median`, `mean`, `min`, `max`<br>- `backfill`: zero, `nan`, `value`, `median`, `mean`, `min`, `max`<br>The following list shows the parameters and their valid values for a Related Time Series featurization method (there are no defaults):<br>- `middlefill`: `zero`, `value`, `median`, `mean`, `min`, `max`<br>- `backfill`: `zero`, `value`, `median`, `mean`, `min`, `max`<br>- `futurefill`: `zero`, `value`, `median`, `mean`, `min`, `max`<br>To set a filling method to a specific value, set the fill parameter to `value` and define the value in a corresponding `_value` parameter. For example, to set backfilling to a value of 2, include the following: `"backfill": "value"` and `"backfill_value":"2"`. |

### FeaturizationMethodName

- Kind: enum

| Value | Description |
|---|---|
| `filling` |  |

### Filter

- Kind: structure
- Describes a filter for choosing a subset of objects. Each filter consists of a condition and a match statement. The condition is either `IS` or `IS_NOT`, which specifies whether to include or exclude the objects that match the statement, respectively. The match statement consists of a key and a value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 0..256; pattern `^[a-zA-Z0-9\_]+$` | The name of the parameter to filter on. |
| `Value` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The value to match. |
| `Condition` | [FilterConditionString](shapes-1.md#filterconditionstring) | yes |  | The condition to apply. To include the objects that match the statement, specify `IS`. To exclude matching objects, specify `IS_NOT`. |

### FilterConditionString

- Kind: enum

| Value | Description |
|---|---|
| `IS` |  |
| `IS_NOT` |  |

### ForecastExportJobSummary

- Kind: structure
- Provides a summary of the forecast export job properties used in the ListForecastExportJobs operation. To get the complete set of properties, call the DescribeForecastExportJob operation, and provide the listed `ForecastExportJobArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForecastExportJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the forecast export job. |
| `ForecastExportJobName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the forecast export job. |
| `Destination` | [DataDestination](shapes-1.md#datadestination) | no |  | The path to the Amazon Simple Storage Service (Amazon S3) bucket where the forecast is exported. |
| `Status` | string | no | length 0..256 | The status of the forecast export job. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>Note:<br>The `Status` of the forecast export job must be `ACTIVE` before you can access the forecast in your S3 bucket. |
| `Message` | string | no |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp | no |  | When the forecast export job was created. |
| `LastModificationTime` | timestamp | no |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |

### ForecastSummary

- Kind: structure
- Provides a summary of the forecast properties used in the ListForecasts operation. To get the complete set of properties, call the DescribeForecast operation, and provide the `ForecastArn` that is listed in the summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForecastArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the forecast. |
| `ForecastName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the forecast. |
| `PredictorArn` | string | no | length 0..256; pattern `^[a-zA-Z0-9\_]+$` | The ARN of the predictor used to generate the forecast. |
| `CreatedUsingAutoPredictor` | boolean | no |  | Whether the Forecast was created from an AutoPredictor. |
| `DatasetGroupArn` | string | no | length 0..256; pattern `^[a-zA-Z0-9\_]+$` | The Amazon Resource Name (ARN) of the dataset group that provided the data used to train the predictor. |
| `Status` | string | no | length 0..256 | The status of the forecast. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>Note:<br>The `Status` of the forecast must be `ACTIVE` before you can query or export the forecast. |
| `Message` | string | no |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp | no |  | When the forecast creation task was created. |
| `LastModificationTime` | timestamp | no |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |

### HyperParameterTuningJobConfig

- Kind: structure
- Configuration information for a hyperparameter tuning job. You specify this object in the CreatePredictor request.<br>A hyperparameter is a parameter that governs the model training process. You set hyperparameters before training starts, unlike model parameters, which are determined during training. The values of the hyperparameters effect which values are chosen for the model parameters.<br>In a hyperparameter tuning job, Amazon Forecast chooses the set of hyperparameter values that optimize a specified metric. Forecast accomplishes this by running many training jobs over a range of hyperparameter values. The optimum set of values depends on the algorithm, the training data, and the specified metric objective.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterRanges` | [ParameterRanges](shapes-1.md#parameterranges) | no |  | Specifies the ranges of valid values for the hyperparameters. |

### ImportMode

- Kind: enum

| Value | Description |
|---|---|
| `FULL` |  |
| `INCREMENTAL` |  |

### InputDataConfig

- Kind: structure
- Note:<br>This object belongs to the CreatePredictor operation. If you created your predictor with CreateAutoPredictor, see DataConfig.<br>The data used to train a predictor. The data includes a dataset group and any supplementary features. You specify this object in the CreatePredictor request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group. |
| `SupplementaryFeatures` | list<[SupplementaryFeature](shapes-1.md#supplementaryfeature)> | no | length 1..2 | An array of supplementary features. The only supported feature is a holiday calendar. |

### IntegerParameterRange

- Kind: structure
- Specifies an integer hyperparameter and it's range of tunable values. This object is part of the ParameterRanges object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the hyperparameter to tune. |
| `MaxValue` | integer | yes |  | The maximum tunable value of the hyperparameter. |
| `MinValue` | integer | yes |  | The minimum tunable value of the hyperparameter. |
| `ScalingType` | [ScalingType](shapes-1.md#scalingtype) | no |  | The scale that hyperparameter tuning uses to search the hyperparameter range. Valid values:<br>Auto<br>Amazon Forecast hyperparameter tuning chooses the best scale for the hyperparameter.<br>Linear<br>Hyperparameter tuning searches the values in the hyperparameter range by using a linear scale.<br>Logarithmic<br>Hyperparameter tuning searches the values in the hyperparameter range by using a logarithmic scale.<br>Logarithmic scaling works only for ranges that have values greater than 0.<br>ReverseLogarithmic<br>Not supported for `IntegerParameterRange`.<br>Reverse logarithmic scaling works only for ranges that are entirely within the range 0 \<= x \< 1.0.<br>For information about choosing a hyperparameter scale, see [Hyperparameter Scaling](http://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-define-ranges.html#scaling-type). One of the following values: |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- We can't process the request because it includes an invalid value or a value that exceeds the valid range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The token is not valid. Tokens expire after 24 hours.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 409)
- The limit on the number of resources per account has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MetricResult

- Kind: structure
- An individual metric Forecast calculated when monitoring predictor usage. You can compare the value for this metric to the metric's value in the Baseline to see how your predictor's performance is changing.<br>For more information about metrics generated by Forecast see [Evaluating Predictor Accuracy](https://docs.aws.amazon.com/forecast/latest/dg/metrics.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no | length 0..256 | The name of the metric. |
| `MetricValue` | double | no |  | The value for the metric. |

### Metrics

- Kind: structure
- Provides metrics that are used to evaluate the performance of a predictor. This object is part of the WindowSummary object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RMSE` | double | no | deprecated: This property is deprecated, please refer to ErrorMetrics for both RMSE and WAPE | The root-mean-square error (RMSE). |
| `WeightedQuantileLosses` | list<[WeightedQuantileLoss](shapes-1.md#weightedquantileloss)> | no |  | An array of weighted quantile losses. Quantiles divide a probability distribution into regions of equal probability. The distribution in this case is the loss function. |
| `ErrorMetrics` | list<[ErrorMetric](shapes-1.md#errormetric)> | no |  | Provides detailed error metrics for each forecast type. Metrics include root-mean square-error (RMSE), mean absolute percentage error (MAPE), mean absolute scaled error (MASE), and weighted average percentage error (WAPE). |
| `AverageWeightedQuantileLoss` | double | no |  | The average value of all weighted quantile losses. |

### MonitorConfig

- Kind: structure
- The configuration details for the predictor monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the monitor resource. |

### MonitorDataSource

- Kind: structure
- The source of the data the monitor used during the evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetImportJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset import job used to import the data that initiated the monitor evaluation. |
| `ForecastArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the forecast the monitor used during the evaluation. |
| `PredictorArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor resource you are monitoring. |

### MonitorInfo

- Kind: structure
- Provides information about the monitor resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the monitor resource. |
| `Status` | string | no | length 0..256 | The status of the monitor. States include:<br>- `ACTIVE`<br>- `ACTIVE_STOPPING`, `ACTIVE_STOPPED`<br>- `UPDATE_IN_PROGRESS`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED` |

### MonitorSummary

- Kind: structure
- Provides a summary of the monitor properties used in the ListMonitors operation. To get a complete set of properties, call the DescribeMonitor operation, and provide the listed `MonitorArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the monitor resource. |
| `MonitorName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the monitor resource. |
| `ResourceArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor being monitored. |
| `Status` | string | no | length 0..256 | The status of the monitor. States include:<br>- `ACTIVE`<br>- `ACTIVE_STOPPING`, `ACTIVE_STOPPED`<br>- `UPDATE_IN_PROGRESS`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED` |
| `CreationTime` | timestamp | no |  | When the monitor resource was created. |
| `LastModificationTime` | timestamp | no |  | The last time the monitor resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `STOPPED` - When the resource stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the monitor creation finished or failed. |

### Month

- Kind: enum

| Value | Description |
|---|---|
| `JANUARY` |  |
| `FEBRUARY` |  |
| `MARCH` |  |
| `APRIL` |  |
| `MAY` |  |
| `JUNE` |  |
| `JULY` |  |
| `AUGUST` |  |
| `SEPTEMBER` |  |
| `OCTOBER` |  |
| `NOVEMBER` |  |
| `DECEMBER` |  |

### Operation

- Kind: enum

| Value | Description |
|---|---|
| `ADD` |  |
| `SUBTRACT` |  |
| `MULTIPLY` |  |
| `DIVIDE` |  |

### OptimizationMetric

- Kind: enum

| Value | Description |
|---|---|
| `WAPE` |  |
| `RMSE` |  |
| `AverageWeightedQuantileLoss` |  |
| `MASE` |  |
| `MAPE` |  |

### ParameterRanges

- Kind: structure
- Specifies the categorical, continuous, and integer hyperparameters, and their ranges of tunable values. The range of tunable values determines which values that a hyperparameter tuning job can choose for the specified hyperparameter. This object is part of the HyperParameterTuningJobConfig object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoricalParameterRanges` | list<[CategoricalParameterRange](shapes-1.md#categoricalparameterrange)> | no | length 1..20 | Specifies the tunable range for each categorical hyperparameter. |
| `ContinuousParameterRanges` | list<[ContinuousParameterRange](shapes-1.md#continuousparameterrange)> | no | length 1..20 | Specifies the tunable range for each continuous hyperparameter. |
| `IntegerParameterRanges` | list<[IntegerParameterRange](shapes-1.md#integerparameterrange)> | no | length 1..20 | Specifies the tunable range for each integer hyperparameter. |

### PredictorBacktestExportJobSummary

- Kind: structure
- Provides a summary of the predictor backtest export job properties used in the ListPredictorBacktestExportJobs operation. To get a complete set of properties, call the DescribePredictorBacktestExportJob operation, and provide the listed `PredictorBacktestExportJobArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorBacktestExportJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the predictor backtest export job. |
| `PredictorBacktestExportJobName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the predictor backtest export job. |
| `Destination` | [DataDestination](shapes-1.md#datadestination) | no |  |  |
| `Status` | string | no | length 0..256 | The status of the predictor backtest export job. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED` |
| `Message` | string | no |  | Information about any errors that may have occurred during the backtest export. |
| `CreationTime` | timestamp | no |  | When the predictor backtest export job was created. |
| `LastModificationTime` | timestamp | no |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |

### PredictorBaseline

- Kind: structure
- Metrics you can use as a baseline for comparison purposes. Use these metrics when you interpret monitoring results for an auto predictor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineMetrics` | list<[BaselineMetric](shapes-1.md#baselinemetric)> | no |  | The initial [accuracy metrics](https://docs.aws.amazon.com/forecast/latest/dg/metrics.html) for the predictor. Use these metrics as a baseline for comparison purposes as you use your predictor and the metrics change. |

### PredictorEvent

- Kind: structure
- Provides details about a predictor event, such as a retraining.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Detail` | string | no | length 0..256 | The type of event. For example, `Retrain`. A retraining event denotes the timepoint when a predictor was retrained. Any monitor results from before the `Datetime` are from the previous predictor. Any new metrics are for the newly retrained predictor. |
| `Datetime` | timestamp | no |  | The timestamp for when the event occurred. |

### PredictorExecution

- Kind: structure
- The algorithm used to perform a backtest and the status of those tests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlgorithmArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the algorithm used to test the predictor. |
| `TestWindows` | list<[TestWindowSummary](shapes-1.md#testwindowsummary)> | no |  | An array of test windows used to evaluate the algorithm. The `NumberOfBacktestWindows` from the object determines the number of windows in the array. |

### PredictorExecutionDetails

- Kind: structure
- Contains details on the backtests performed to evaluate the accuracy of the predictor. The tests are returned in descending order of accuracy, with the most accurate backtest appearing first. You specify the number of backtests to perform when you call the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorExecutions` | list<[PredictorExecution](shapes-1.md#predictorexecution)> | no | length 1..5 | An array of the backtests performed to evaluate the accuracy of the predictor against a particular algorithm. The `NumberOfBacktestWindows` from the object determines the number of windows in the array. |

### PredictorMonitorEvaluation

- Kind: structure
- Describes the results of a monitor evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the resource to monitor. |
| `MonitorArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the monitor resource. |
| `EvaluationTime` | timestamp | no |  | The timestamp that indicates when the monitor evaluation was started. |
| `EvaluationState` | string | no | length 0..256 | The status of the monitor evaluation. The state can be `SUCCESS` or `FAILURE`. |
| `WindowStartDatetime` | timestamp | no |  | The timestamp that indicates the start of the window that is used for monitor evaluation. |
| `WindowEndDatetime` | timestamp | no |  | The timestamp that indicates the end of the window that is used for monitor evaluation. |
| `PredictorEvent` | [PredictorEvent](shapes-1.md#predictorevent) | no |  | Provides details about a predictor event, such as a retraining. |
| `MonitorDataSource` | [MonitorDataSource](shapes-1.md#monitordatasource) | no |  | The source of the data the monitor resource used during the evaluation. |
| `MetricResults` | list<[MetricResult](shapes-1.md#metricresult)> | no |  | A list of metrics Forecast calculated when monitoring a predictor. You can compare the value for each metric in the list to the metric's value in the Baseline to see how your predictor's performance is changing. |
| `NumItemsEvaluated` | long | no |  | The number of items considered during the evaluation. |
| `Message` | string | no |  | Information about any errors that may have occurred during the monitor evaluation. |

### PredictorSummary

- Kind: structure
- Provides a summary of the predictor properties that are used in the ListPredictors operation. To get the complete set of properties, call the DescribePredictor operation, and provide the listed `PredictorArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredictorArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the predictor. |
| `PredictorName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the predictor. |
| `DatasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group that contains the data used to train the predictor. |
| `IsAutoPredictor` | boolean | no |  | Whether AutoPredictor was used to create the predictor. |
| `ReferencePredictorSummary` | [ReferencePredictorSummary](shapes-1.md#referencepredictorsummary) | no |  | A summary of the reference predictor used if the predictor was retrained or upgraded. |
| `Status` | string | no | length 0..256 | The status of the predictor. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>Note:<br>The `Status` of the predictor must be `ACTIVE` before you can use the predictor to create a forecast. |
| `Message` | string | no |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp | no |  | When the model training task was created. |
| `LastModificationTime` | timestamp | no |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |

### ReferencePredictorSummary

- Kind: structure
- Provides a summary of the reference predictor used when retraining or upgrading a predictor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the reference predictor. |
| `State` | [State](shapes-1.md#state) | no |  | Whether the reference predictor is `Active` or `Deleted`. |

### ResourceAlreadyExistsException

- Kind: structure (error, client, HTTP 403)
- There is already a resource with this name. Try again with a different name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceInUseException

- Kind: structure (error, client, HTTP 409)
- The specified resource is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find a resource with that Amazon Resource Name (ARN). Check the ARN and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### S3Config

- Kind: structure
- The path to the file(s) in an Amazon Simple Storage Service (Amazon S3) bucket, and an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the file(s). Optionally, includes an Key Management Service (KMS) key. This object is part of the DataSource object that is submitted in the CreateDatasetImportJob request, and part of the DataDestination object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | yes | length 7..4096; pattern `^s3://[a-z0-9].+$` | The path to an Amazon Simple Storage Service (Amazon S3) bucket or file(s) in an Amazon S3 bucket. |
| `RoleArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The ARN of the Identity and Access Management (IAM) role that Amazon Forecast can assume to access the Amazon S3 bucket or files. If you provide a value for the `KMSKeyArn` key, the role must allow access to the key.<br>Passing a role across Amazon Web Services accounts is not allowed. If you pass a role that isn't in your account, you get an `InvalidInputException` error. |
| `KMSKeyArn` | string | no | length 0..256; pattern `^arn:aws:kms:.*:key/` | The Amazon Resource Name (ARN) of an Key Management Service (KMS) key. |

### ScalingType

- Kind: enum

| Value | Description |
|---|---|
| `Auto` |  |
| `Linear` |  |
| `Logarithmic` |  |
| `ReverseLogarithmic` |  |

### Schema

- Kind: structure
- Defines the fields of a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | list<[SchemaAttribute](shapes-1.md#schemaattribute)> | no | length 1..100 | An array of attributes specifying the name and type of each field in a dataset. |

### SchemaAttribute

- Kind: structure
- An attribute of a schema, which defines a dataset field. A schema attribute is required for every field in a dataset. The [Schema](https://docs.aws.amazon.com/forecast/latest/dg/API_Schema.html) object contains an array of `SchemaAttribute` objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the dataset field. |
| `AttributeType` | [AttributeType](shapes-1.md#attributetype) | no |  | The data type of the field.<br>For a related time series dataset, other than date, item_id, and forecast dimensions attributes, all attributes should be of numerical type (integer/float). |

### State

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Deleted` |  |

### Statistics

- Kind: structure
- Provides statistics for each data field imported into to an Amazon Forecast dataset with the [CreateDatasetImportJob](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateDatasetImportJob.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no |  | The number of values in the field. If the response value is -1, refer to `CountLong`. |
| `CountDistinct` | integer | no |  | The number of distinct values in the field. If the response value is -1, refer to `CountDistinctLong`. |
| `CountNull` | integer | no |  | The number of null values in the field. If the response value is -1, refer to `CountNullLong`. |
| `CountNan` | integer | no |  | The number of NAN (not a number) values in the field. If the response value is -1, refer to `CountNanLong`. |
| `Min` | string | no | length 0..256; pattern `^[a-zA-Z0-9\_]+$` | For a numeric field, the minimum value in the field. |
| `Max` | string | no | length 0..256; pattern `^[a-zA-Z0-9\_]+$` | For a numeric field, the maximum value in the field. |
| `Avg` | double | no |  | For a numeric field, the average value in the field. |
| `Stddev` | double | no |  | For a numeric field, the standard deviation. |
| `CountLong` | long | no |  | The number of values in the field. `CountLong` is used instead of `Count` if the value is greater than 2,147,483,647. |
| `CountDistinctLong` | long | no |  | The number of distinct values in the field. `CountDistinctLong` is used instead of `CountDistinct` if the value is greater than 2,147,483,647. |
| `CountNullLong` | long | no |  | The number of null values in the field. `CountNullLong` is used instead of `CountNull` if the value is greater than 2,147,483,647. |
| `CountNanLong` | long | no |  | The number of NAN (not a number) values in the field. `CountNanLong` is used instead of `CountNan` if the value is greater than 2,147,483,647. |

### SupplementaryFeature

- Kind: structure
- Note:<br>This object belongs to the CreatePredictor operation. If you created your predictor with CreateAutoPredictor, see AdditionalDataset.<br>Describes a supplementary feature of a dataset group. This object is part of the InputDataConfig object. Forecast supports the Weather Index and Holidays built-in featurizations.<br>Weather Index<br>The Amazon Forecast Weather Index is a built-in featurization that incorporates historical and projected weather information into your model. The Weather Index supplements your datasets with over two years of historical weather data and up to 14 days of projected weather data. For more information, see [Amazon Forecast Weather Index](https://docs.aws.amazon.com/forecast/latest/dg/weather.html).<br>Holidays<br>Holidays is a built-in featurization that incorporates a feature-engineered dataset of national holiday information into your model. It provides native support for the holiday calendars of 66 countries. To view the holiday calendars, refer to the [Jollyday](http://jollyday.sourceforge.net/data.html) library. For more information, see [Holidays Featurization](https://docs.aws.amazon.com/forecast/latest/dg/holidays.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the feature. Valid values: `"holiday"` and `"weather"`. |
| `Value` | string | yes | length 0..256; pattern `^[a-zA-Z0-9\_\-]+$` | Weather Index<br>To enable the Weather Index, set the value to `"true"`<br>Holidays<br>To enable Holidays, specify a country with one of the following two-letter country codes:<br>- "AL" - ALBANIA<br>- "AR" - ARGENTINA<br>- "AT" - AUSTRIA<br>- "AU" - AUSTRALIA<br>- "BA" - BOSNIA HERZEGOVINA<br>- "BE" - BELGIUM<br>- "BG" - BULGARIA<br>- "BO" - BOLIVIA<br>- "BR" - BRAZIL<br>- "BY" - BELARUS<br>- "CA" - CANADA<br>- "CL" - CHILE<br>- "CO" - COLOMBIA<br>- "CR" - COSTA RICA<br>- "HR" - CROATIA<br>- "CZ" - CZECH REPUBLIC<br>- "DK" - DENMARK<br>- "EC" - ECUADOR<br>- "EE" - ESTONIA<br>- "ET" - ETHIOPIA<br>- "FI" - FINLAND<br>- "FR" - FRANCE<br>- "DE" - GERMANY<br>- "GR" - GREECE<br>- "HU" - HUNGARY<br>- "IS" - ICELAND<br>- "IN" - INDIA<br>- "IE" - IRELAND<br>- "IT" - ITALY<br>- "JP" - JAPAN<br>- "KZ" - KAZAKHSTAN<br>- "KR" - KOREA<br>- "LV" - LATVIA<br>- "LI" - LIECHTENSTEIN<br>- "LT" - LITHUANIA<br>- "LU" - LUXEMBOURG<br>- "MK" - MACEDONIA<br>- "MT" - MALTA<br>- "MX" - MEXICO<br>- "MD" - MOLDOVA<br>- "ME" - MONTENEGRO<br>- "NL" - NETHERLANDS<br>- "NZ" - NEW ZEALAND<br>- "NI" - NICARAGUA<br>- "NG" - NIGERIA<br>- "NO" - NORWAY<br>- "PA" - PANAMA<br>- "PY" - PARAGUAY<br>- "PE" - PERU<br>- "PL" - POLAND<br>- "PT" - PORTUGAL<br>- "RO" - ROMANIA<br>- "RU" - RUSSIA<br>- "RS" - SERBIA<br>- "SK" - SLOVAKIA<br>- "SI" - SLOVENIA<br>- "ZA" - SOUTH AFRICA<br>- "ES" - SPAIN<br>- "SE" - SWEDEN<br>- "CH" - SWITZERLAND<br>- "UA" - UKRAINE<br>- "AE" - UNITED ARAB EMIRATES<br>- "US" - UNITED STATES<br>- "UK" - UNITED KINGDOM<br>- "UY" - URUGUAY<br>- "VE" - VENEZUELA |

### Tag

- Kind: structure
- The optional metadata that you apply to a resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for keys as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has `aws` as its prefix but the key does not, then Forecast considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of `aws` do not count against your tags per resource limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$`; sensitive | One part of a key-value pair that makes up a tag. A `key` is a general label that acts like a category for more specific tag values. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$`; sensitive | The optional part of a key-value pair that makes up a tag. A `value` acts as a descriptor within a tag category (key). |

### TestWindowSummary

- Kind: structure
- The status, start time, and end time of a backtest, as well as a failure reason if applicable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TestWindowStart` | timestamp | no |  | The time at which the test began. |
| `TestWindowEnd` | timestamp | no |  | The time at which the test ended. |
| `Status` | string | no | length 0..256 | The status of the test. Possible status values are:<br>- `ACTIVE`<br>- `CREATE_IN_PROGRESS`<br>- `CREATE_FAILED` |
| `Message` | string | no |  | If the test failed, the reason why it failed. |

### TimeAlignmentBoundary

- Kind: structure
- The time boundary Forecast uses to align and aggregate your data to match your forecast frequency. Provide the unit of time and the time boundary as a key value pair. If you don't provide a time boundary, Forecast uses a set of [Default Time Boundaries](https://docs.aws.amazon.com/forecast/latest/dg/data-aggregation.html#default-time-boundaries).<br>For more information about aggregation, see [Data Aggregation for Different Forecast Frequencies](https://docs.aws.amazon.com/forecast/latest/dg/data-aggregation.html). For more information setting a custom time boundary, see [Specifying a Time Boundary](https://docs.aws.amazon.com/forecast/latest/dg/data-aggregation.html#specifying-time-boundary).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Month` | [Month](shapes-1.md#month) | no |  | The month to use for time alignment during aggregation. The month must be in uppercase. |
| `DayOfMonth` | integer | no | range 1..28 | The day of the month to use for time alignment during aggregation. |
| `DayOfWeek` | [DayOfWeek](shapes-1.md#dayofweek) | no |  | The day of week to use for time alignment during aggregation. The day must be in uppercase. |
| `Hour` | integer | no | range 0..23 | The hour of day to use for time alignment during aggregation. |

### TimePointGranularity

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `SPECIFIC` |  |

### TimeSeriesCondition

- Kind: structure
- Creates a subset of items within an attribute that are modified. For example, you can use this operation to create a subset of items that cost $5 or less. To do this, you specify `"AttributeName": "price"`, `"AttributeValue": "5"`, and `"Condition": "LESS_THAN"`. Pair this operation with the Action operation within the CreateWhatIfForecastRequest$TimeSeriesTransformations operation to define how the attribute is modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The item_id, dimension name, IM name, or timestamp that you are modifying. |
| `AttributeValue` | string | yes | length 0..256; pattern `^.+$` | The value that is applied for the chosen `Condition`. |
| `Condition` | [Condition](shapes-1.md#condition) | yes |  | The condition to apply. Valid values are `EQUALS`, `NOT_EQUALS`, `LESS_THAN` and `GREATER_THAN`. |

### TimeSeriesGranularity

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `SPECIFIC` |  |

### TimeSeriesIdentifiers

- Kind: structure
- Details about the import file that contains the time series for which you want to create forecasts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [DataSource](shapes-1.md#datasource) | no |  |  |
| `Schema` | [Schema](shapes-1.md#schema) | no |  |  |
| `Format` | string | no | length 0..7; pattern `^CSV\|PARQUET$` | The format of the data, either CSV or PARQUET. |

### TimeSeriesReplacementsDataSource

- Kind: structure
- A replacement dataset is a modified version of the baseline related time series that contains only the values that you want to include in a what-if forecast. The replacement dataset must contain the forecast dimensions and item identifiers in the baseline related time series as well as at least 1 changed time series. This dataset is merged with the baseline related time series to create a transformed dataset that is used for the what-if forecast.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Config` | [S3Config](shapes-1.md#s3config) | yes |  |  |
| `Schema` | [Schema](shapes-1.md#schema) | yes |  |  |
| `Format` | string | no | length 0..7; pattern `^CSV\|PARQUET$` | The format of the replacement data, CSV or PARQUET. |
| `TimestampFormat` | string | no | length 0..256; pattern `^[a-zA-Z0-9\-\:\.\,\'\s]+$` | The timestamp format of the replacement data. |

### TimeSeriesSelector

- Kind: structure
- Defines the set of time series that are used to create the forecasts in a `TimeSeriesIdentifiers` object.<br>The `TimeSeriesIdentifiers` object needs the following information:<br>- `DataSource`<br>- `Format`<br>- `Schema`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeSeriesIdentifiers` | [TimeSeriesIdentifiers](shapes-1.md#timeseriesidentifiers) | no |  | Details about the import file that contains the time series for which you want to create forecasts. |

### TimeSeriesTransformation

- Kind: structure
- A transformation function is a pair of operations that select and modify the rows in a related time series. You select the rows that you want with a condition operation and you modify the rows with a transformation operation. All conditions are joined with an AND operation, meaning that all conditions must be true for the transformation to be applied. Transformations are applied in the order that they are listed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [Action](shapes-1.md#action) | no |  | An array of actions that define a time series and how it is transformed. These transformations create a new time series that is used for the what-if analysis. |
| `TimeSeriesConditions` | list<[TimeSeriesCondition](shapes-1.md#timeseriescondition)> | no | length 0..10 | An array of conditions that define which members of the related time series are transformed. |

### WeightedQuantileLoss

- Kind: structure
- The weighted loss value for a quantile. This object is part of the Metrics object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantile` | double | no |  | The quantile. Quantiles divide a probability distribution into regions of equal probability. For example, if the distribution was divided into 5 regions of equal probability, the quantiles would be 0.2, 0.4, 0.6, and 0.8. |
| `LossValue` | double | no |  | The difference between the predicted value and the actual value over the quantile, weighted (normalized) by dividing by the sum over all quantiles. |

### WhatIfAnalysisSummary

- Kind: structure
- Provides a summary of the what-if analysis properties used in the ListWhatIfAnalyses operation. To get the complete set of properties, call the DescribeWhatIfAnalysis operation, and provide the `WhatIfAnalysisArn` that is listed in the summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfAnalysisArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if analysis. |
| `WhatIfAnalysisName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the what-if analysis. |
| `ForecastArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the baseline forecast that is being used in this what-if analysis. |
| `Status` | string | no | length 0..256 | The status of the what-if analysis. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>Note:<br>The `Status` of the what-if analysis must be `ACTIVE` before you can access the analysis. |
| `Message` | string | no |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp | no |  | When the what-if analysis was created. |
| `LastModificationTime` | timestamp | no |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |

### WhatIfForecastExportSummary

- Kind: structure
- Provides a summary of the what-if forecast export properties used in the ListWhatIfForecastExports operation. To get the complete set of properties, call the DescribeWhatIfForecastExport operation, and provide the `WhatIfForecastExportArn` that is listed in the summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfForecastExportArn` | string | no | length 0..300; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if forecast export. |
| `WhatIfForecastArns` | list<string> | no | length 1..50 | An array of Amazon Resource Names (ARNs) that define the what-if forecasts included in the export. |
| `WhatIfForecastExportName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The what-if forecast export name. |
| `Destination` | [DataDestination](shapes-1.md#datadestination) | no |  | The path to the Amazon Simple Storage Service (Amazon S3) bucket where the forecast is exported. |
| `Status` | string | no | length 0..256 | The status of the what-if forecast export. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>Note:<br>The `Status` of the what-if analysis must be `ACTIVE` before you can access the analysis. |
| `Message` | string | no |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp | no |  | When the what-if forecast export was created. |
| `LastModificationTime` | timestamp | no |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |

### WhatIfForecastSummary

- Kind: structure
- Provides a summary of the what-if forecast properties used in the ListWhatIfForecasts operation. To get the complete set of properties, call the DescribeWhatIfForecast operation, and provide the `WhatIfForecastArn` that is listed in the summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfForecastArn` | string | no | length 0..300; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if forecast. |
| `WhatIfForecastName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the what-if forecast. |
| `WhatIfAnalysisArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):forecast:.*:.*:.+$` | The Amazon Resource Name (ARN) of the what-if analysis that contains this what-if forecast. |
| `Status` | string | no | length 0..256 | The status of the what-if forecast. States include:<br>- `ACTIVE`<br>- `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `CREATE_FAILED`<br>- `CREATE_STOPPING`, `CREATE_STOPPED`<br>- `DELETE_PENDING`, `DELETE_IN_PROGRESS`, `DELETE_FAILED`<br>Note:<br>The `Status` of the what-if analysis must be `ACTIVE` before you can access the analysis. |
| `Message` | string | no |  | If an error occurred, an informational message about the error. |
| `CreationTime` | timestamp | no |  | When the what-if forecast was created. |
| `LastModificationTime` | timestamp | no |  | The last time the resource was modified. The timestamp depends on the status of the job:<br>- `CREATE_PENDING` - The `CreationTime`.<br>- `CREATE_IN_PROGRESS` - The current timestamp.<br>- `CREATE_STOPPING` - The current timestamp.<br>- `CREATE_STOPPED` - When the job stopped.<br>- `ACTIVE` or `CREATE_FAILED` - When the job finished or failed. |

### WindowSummary

- Kind: structure
- The metrics for a time range within the evaluation portion of a dataset. This object is part of the EvaluationResult object.<br>The `TestWindowStart` and `TestWindowEnd` parameters are determined by the `BackTestWindowOffset` parameter of the EvaluationParameters object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TestWindowStart` | timestamp | no |  | The timestamp that defines the start of the window. |
| `TestWindowEnd` | timestamp | no |  | The timestamp that defines the end of the window. |
| `ItemCount` | integer | no |  | The number of data points within the window. |
| `EvaluationType` | [EvaluationType](shapes-1.md#evaluationtype) | no |  | The type of evaluation.<br>- `SUMMARY` - The average metrics across all windows.<br>- `COMPUTED` - The metrics for the specified window. |
| `Metrics` | [Metrics](shapes-1.md#metrics) | no |  | Provides metrics used to evaluate the performance of a predictor. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/forecast/service/2018-06-26/forecast-2018-06-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `Metrics`: `RMSE` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated, please refer to ErrorMetrics for both RMSE and WAPE").

## Related

- [README](README.md)

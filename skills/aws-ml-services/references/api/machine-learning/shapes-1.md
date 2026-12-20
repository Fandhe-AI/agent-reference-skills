---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/machine-learning/service/2014-12-12/machine-learning-2014-12-12.json
---

# Amazon Machine Learning data types (machine-learning)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `machine-learning`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/machine-learning/service/2014-12-12/machine-learning-2014-12-12.json#L3912-L3922 (shape `InvalidTagException`, lines 3912-3922 of the model file, verbatim):

```json
    "com.amazonaws.machinelearning#InvalidTagException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.machinelearning#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### Algorithm

- Kind: enum
- The function used to train an `MLModel`. Training choices supported by Amazon ML include the following:<br>- `SGD` - Stochastic Gradient Descent.<br>- `RandomForest` - Random forest of decision trees.

| Value | Description |
|---|---|
| `sgd` |  |

### BatchPrediction

- Kind: structure
- Represents the output of a `GetBatchPrediction` operation.<br>The content consists of the detailed metadata, the status, and the data file information of a `Batch Prediction`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchPredictionId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `BatchPrediction` at creation. This value should be identical to the value of the `BatchPredictionID` in the request. |
| `MLModelId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `MLModel` that generated predictions for the `BatchPrediction` request. |
| `BatchPredictionDataSourceId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `DataSource` that points to the group of observations to predict. |
| `InputDataLocationS3` | string | no | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location of the data file or directory in Amazon Simple Storage Service (Amazon S3). |
| `CreatedByIamUser` | string | no | pattern `^arn:aws:iam::[0-9]+:((user/.+)\|(root))$` | The AWS user account that invoked the `BatchPrediction`. The account type can be either an AWS root account or an AWS Identity and Access Management (IAM) user account. |
| `CreatedAt` | timestamp | no |  | The time that the `BatchPrediction` was created. The time is expressed in epoch time. |
| `LastUpdatedAt` | timestamp | no |  | The time of the most recent edit to the `BatchPrediction`. The time is expressed in epoch time. |
| `Name` | string | no | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `BatchPrediction`. |
| `Status` | [EntityStatus](shapes-1.md#entitystatus) | no |  | The status of the `BatchPrediction`. This element can have one of the following values:<br>- `PENDING` - Amazon Machine Learning (Amazon ML) submitted a request to generate predictions for a batch of observations.<br>- `INPROGRESS` - The process is underway.<br>- `FAILED` - The request to perform a batch prediction did not run to completion. It is not usable.<br>- `COMPLETED` - The batch prediction process completed successfully.<br>- `DELETED` - The `BatchPrediction` is marked as deleted. It is not usable. |
| `OutputUri` | string | no | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location of an Amazon S3 bucket or directory to receive the operation results. The following substrings are not allowed in the `s3 key` portion of the `outputURI` field: ':', '//', '/./', '/../'. |
| `Message` | string | no | length 0..10240 | A description of the most recent details about processing the batch prediction request. |
| `ComputeTime` | long | no |  |  |
| `FinishedAt` | timestamp | no |  |  |
| `StartedAt` | timestamp | no |  |  |
| `TotalRecordCount` | long | no |  |  |
| `InvalidRecordCount` | long | no |  |  |

### BatchPredictionFilterVariable

- Kind: enum
- A list of the variables to use in searching or filtering `BatchPrediction`.<br>- `CreatedAt` - Sets the search criteria to `BatchPrediction` creation date.<br>- `Status` - Sets the search criteria to `BatchPrediction` status.<br>- `Name` - Sets the search criteria to the contents of `BatchPrediction` `Name`.<br>- `IAMUser` - Sets the search criteria to the user account that invoked the `BatchPrediction` creation.<br>- `MLModelId` - Sets the search criteria to the `MLModel` used in the `BatchPrediction`.<br>- `DataSourceId` - Sets the search criteria to the `DataSource` used in the `BatchPrediction`.<br>- `DataURI` - Sets the search criteria to the data file(s) used in the `BatchPrediction`. The URL can identify either a file or an Amazon Simple Storage Service (Amazon S3) bucket or directory.

| Value | Description |
|---|---|
| `CreatedAt` |  |
| `LastUpdatedAt` |  |
| `Status` |  |
| `Name` |  |
| `IAMUser` |  |
| `MLModelId` |  |
| `DataSourceId` |  |
| `DataURI` |  |

### DataSource

- Kind: structure
- Represents the output of the `GetDataSource` operation.<br>The content consists of the detailed metadata and data file information and the current status of the `DataSource`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID that is assigned to the `DataSource` during creation. |
| `DataLocationS3` | string | no | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location and name of the data in Amazon Simple Storage Service (Amazon S3) that is used by a `DataSource`. |
| `DataRearrangement` | string | no |  | A JSON string that represents the splitting and rearrangement requirement used when this `DataSource` was created. |
| `CreatedByIamUser` | string | no | pattern `^arn:aws:iam::[0-9]+:((user/.+)\|(root))$` | The AWS user account from which the `DataSource` was created. The account type can be either an AWS root account or an AWS Identity and Access Management (IAM) user account. |
| `CreatedAt` | timestamp | no |  | The time that the `DataSource` was created. The time is expressed in epoch time. |
| `LastUpdatedAt` | timestamp | no |  | The time of the most recent edit to the `BatchPrediction`. The time is expressed in epoch time. |
| `DataSizeInBytes` | long | no |  | The total number of observations contained in the data files that the `DataSource` references. |
| `NumberOfFiles` | long | no |  | The number of data files referenced by the `DataSource`. |
| `Name` | string | no | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `DataSource`. |
| `Status` | [EntityStatus](shapes-1.md#entitystatus) | no |  | The current status of the `DataSource`. This element can have one of the following values:<br>- PENDING - Amazon Machine Learning (Amazon ML) submitted a request to create a `DataSource`.<br>- INPROGRESS - The creation process is underway.<br>- FAILED - The request to create a `DataSource` did not run to completion. It is not usable.<br>- COMPLETED - The creation process completed successfully.<br>- DELETED - The `DataSource` is marked as deleted. It is not usable. |
| `Message` | string | no | length 0..10240 | A description of the most recent details about creating the `DataSource`. |
| `RedshiftMetadata` | [RedshiftMetadata](shapes-1.md#redshiftmetadata) | no |  |  |
| `RDSMetadata` | [RDSMetadata](shapes-1.md#rdsmetadata) | no |  |  |
| `RoleARN` | string | no | length 1..110 |  |
| `ComputeStatistics` | boolean | no | model default `false` | The parameter is `true` if statistics need to be generated from the observation data. |
| `ComputeTime` | long | no |  |  |
| `FinishedAt` | timestamp | no |  |  |
| `StartedAt` | timestamp | no |  |  |

### DataSourceFilterVariable

- Kind: enum
- A list of the variables to use in searching or filtering `DataSource`.<br>- `CreatedAt` - Sets the search criteria to `DataSource` creation date.<br>- `Status` - Sets the search criteria to `DataSource` status.<br>- `Name` - Sets the search criteria to the contents of `DataSource` `Name`.<br>- `DataUri` - Sets the search criteria to the URI of data files used to create the `DataSource`. The URI can identify either a file or an Amazon Simple Storage Service (Amazon S3) bucket or directory.<br>- `IAMUser` - Sets the search criteria to the user account that invoked the `DataSource` creation.<br>Note: The variable names should match the variable names in the `DataSource`.

| Value | Description |
|---|---|
| `CreatedAt` |  |
| `LastUpdatedAt` |  |
| `Status` |  |
| `Name` |  |
| `DataLocationS3` |  |
| `IAMUser` |  |

### DetailsAttributes

- Kind: enum
- Contains the key values of `DetailsMap`:<br>- `PredictiveModelType` - Indicates the type of the `MLModel`.<br>- `Algorithm` - Indicates the algorithm that was used for the `MLModel`.

| Value | Description |
|---|---|
| `PredictiveModelType` |  |
| `Algorithm` |  |

### EntityStatus

- Kind: enum
- Object status with the following possible values:<br>- `PENDING`<br>- `INPROGRESS`<br>- `FAILED`<br>- `COMPLETED`<br>- `DELETED`

| Value | Description |
|---|---|
| `PENDING` |  |
| `INPROGRESS` |  |
| `FAILED` |  |
| `COMPLETED` |  |
| `DELETED` |  |

### Evaluation

- Kind: structure
- Represents the output of `GetEvaluation` operation.<br>The content consists of the detailed metadata and data file information and the current status of the `Evaluation`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID that is assigned to the `Evaluation` at creation. |
| `MLModelId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `MLModel` that is the focus of the evaluation. |
| `EvaluationDataSourceId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `DataSource` that is used to evaluate the `MLModel`. |
| `InputDataLocationS3` | string | no | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location and name of the data in Amazon Simple Storage Server (Amazon S3) that is used in the evaluation. |
| `CreatedByIamUser` | string | no | pattern `^arn:aws:iam::[0-9]+:((user/.+)\|(root))$` | The AWS user account that invoked the evaluation. The account type can be either an AWS root account or an AWS Identity and Access Management (IAM) user account. |
| `CreatedAt` | timestamp | no |  | The time that the `Evaluation` was created. The time is expressed in epoch time. |
| `LastUpdatedAt` | timestamp | no |  | The time of the most recent edit to the `Evaluation`. The time is expressed in epoch time. |
| `Name` | string | no | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `Evaluation`. |
| `Status` | [EntityStatus](shapes-1.md#entitystatus) | no |  | The status of the evaluation. This element can have one of the following values:<br>- `PENDING` - Amazon Machine Learning (Amazon ML) submitted a request to evaluate an `MLModel`.<br>- `INPROGRESS` - The evaluation is underway.<br>- `FAILED` - The request to evaluate an `MLModel` did not run to completion. It is not usable.<br>- `COMPLETED` - The evaluation process completed successfully.<br>- `DELETED` - The `Evaluation` is marked as deleted. It is not usable. |
| `PerformanceMetrics` | [PerformanceMetrics](shapes-1.md#performancemetrics) | no |  | Measurements of how well the `MLModel` performed, using observations referenced by the `DataSource`. One of the following metrics is returned, based on the type of the `MLModel`:<br>- BinaryAUC: A binary `MLModel` uses the Area Under the Curve (AUC) technique to measure performance.<br>- RegressionRMSE: A regression `MLModel` uses the Root Mean Square Error (RMSE) technique to measure performance. RMSE measures the difference between predicted and actual values for a single variable.<br>- MulticlassAvgFScore: A multiclass `MLModel` uses the F1 score technique to measure performance.<br>For more information about performance metrics, please see the [Amazon Machine Learning Developer Guide](https://docs.aws.amazon.com/machine-learning/latest/dg). |
| `Message` | string | no | length 0..10240 | A description of the most recent details about evaluating the `MLModel`. |
| `ComputeTime` | long | no |  |  |
| `FinishedAt` | timestamp | no |  |  |
| `StartedAt` | timestamp | no |  |  |

### EvaluationFilterVariable

- Kind: enum
- A list of the variables to use in searching or filtering `Evaluation`.<br>- `CreatedAt` - Sets the search criteria to `Evaluation` creation date.<br>- `Status` - Sets the search criteria to `Evaluation` status.<br>- `Name` - Sets the search criteria to the contents of `Evaluation` `Name`.<br>- `IAMUser` - Sets the search criteria to the user account that invoked an evaluation.<br>- `MLModelId` - Sets the search criteria to the `Predictor` that was evaluated.<br>- `DataSourceId` - Sets the search criteria to the `DataSource` used in evaluation.<br>- `DataUri` - Sets the search criteria to the data file(s) used in evaluation. The URL can identify either a file or an Amazon Simple Storage Service (Amazon S3) bucket or directory.

| Value | Description |
|---|---|
| `CreatedAt` |  |
| `LastUpdatedAt` |  |
| `Status` |  |
| `Name` |  |
| `IAMUser` |  |
| `MLModelId` |  |
| `DataSourceId` |  |
| `DataURI` |  |

### IdempotentParameterMismatchException

- Kind: structure (error, client, HTTP 400)
- A second request to use or change an object was not allowed. This can result from retrying a request using a parameter that was not present in the original request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048 |  |
| `code` | integer | no | model default `0` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An error on the server occurred when trying to process a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048 |  |
| `code` | integer | no | model default `0` |  |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- An error on the client occurred. Typically, the cause is an invalid input value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048 |  |
| `code` | integer | no | model default `0` |  |

### InvalidTagException

- Kind: structure (error, client)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048 |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 417)
- The subscriber exceeded the maximum number of operations. This exception can occur when listing objects such as `DataSource`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048 |  |
| `code` | integer | no | model default `0` |  |

### MLModel

- Kind: structure
- Represents the output of a `GetMLModel` operation.<br>The content consists of the detailed metadata and the current status of the `MLModel`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MLModelId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `MLModel` at creation. |
| `TrainingDataSourceId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the training `DataSource`. The `CreateMLModel` operation uses the `TrainingDataSourceId`. |
| `CreatedByIamUser` | string | no | pattern `^arn:aws:iam::[0-9]+:((user/.+)\|(root))$` | The AWS user account from which the `MLModel` was created. The account type can be either an AWS root account or an AWS Identity and Access Management (IAM) user account. |
| `CreatedAt` | timestamp | no |  | The time that the `MLModel` was created. The time is expressed in epoch time. |
| `LastUpdatedAt` | timestamp | no |  | The time of the most recent edit to the `MLModel`. The time is expressed in epoch time. |
| `Name` | string | no | length 0..1024 | A user-supplied name or description of the `MLModel`. |
| `Status` | [EntityStatus](shapes-1.md#entitystatus) | no |  | The current status of an `MLModel`. This element can have one of the following values:<br>- `PENDING` - Amazon Machine Learning (Amazon ML) submitted a request to create an `MLModel`.<br>- `INPROGRESS` - The creation process is underway.<br>- `FAILED` - The request to create an `MLModel` didn't run to completion. The model isn't usable.<br>- `COMPLETED` - The creation process completed successfully.<br>- `DELETED` - The `MLModel` is marked as deleted. It isn't usable. |
| `SizeInBytes` | long | no |  |  |
| `EndpointInfo` | [RealtimeEndpointInfo](shapes-1.md#realtimeendpointinfo) | no |  | The current endpoint of the `MLModel`. |
| `TrainingParameters` | map<string, string> | no |  | A list of the training parameters in the `MLModel`. The list is implemented as a map of key-value pairs.<br>The following is the current set of training parameters:<br>- `sgd.maxMLModelSizeInBytes` - The maximum allowed size of the model. Depending on the input data, the size of the model might affect its performance.<br>The value is an integer that ranges from `100000` to `2147483648`. The default value is `33554432`.<br>- `sgd.maxPasses` - The number of times that the training process traverses the observations to build the `MLModel`. The value is an integer that ranges from `1` to `10000`. The default value is `10`.<br>- `sgd.shuffleType` - Whether Amazon ML shuffles the training data. Shuffling the data improves a model's ability to find the optimal solution for a variety of data types. The valid values are `auto` and `none`. The default value is `none`.<br>- `sgd.l1RegularizationAmount` - The coefficient regularization L1 norm, which controls overfitting the data by penalizing large coefficients. This parameter tends to drive coefficients to zero, resulting in sparse feature set. If you use this parameter, start by specifying a small value, such as `1.0E-08`.<br>The value is a double that ranges from `0` to `MAX_DOUBLE`. The default is to not use L1 normalization. This parameter can't be used when `L2` is specified. Use this parameter sparingly.<br>- `sgd.l2RegularizationAmount` - The coefficient regularization L2 norm, which controls overfitting the data by penalizing large coefficients. This tends to drive coefficients to small, nonzero values. If you use this parameter, start by specifying a small value, such as `1.0E-08`.<br>The value is a double that ranges from `0` to `MAX_DOUBLE`. The default is to not use L2 normalization. This parameter can't be used when `L1` is specified. Use this parameter sparingly. |
| `InputDataLocationS3` | string | no | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location of the data file or directory in Amazon Simple Storage Service (Amazon S3). |
| `Algorithm` | [Algorithm](shapes-1.md#algorithm) | no |  | The algorithm used to train the `MLModel`. The following algorithm is supported:<br>- `SGD` -- Stochastic gradient descent. The goal of `SGD` is to minimize the gradient of the loss function. |
| `MLModelType` | [MLModelType](shapes-1.md#mlmodeltype) | no |  | Identifies the `MLModel` category. The following are the available types:<br>- `REGRESSION` - Produces a numeric result. For example, "What price should a house be listed at?"<br>- `BINARY` - Produces one of two possible results. For example, "Is this a child-friendly web site?".<br>- `MULTICLASS` - Produces one of several possible results. For example, "Is this a HIGH-, LOW-, or MEDIUM-risk trade?". |
| `ScoreThreshold` | float | no |  |  |
| `ScoreThresholdLastUpdatedAt` | timestamp | no |  | The time of the most recent edit to the `ScoreThreshold`. The time is expressed in epoch time. |
| `Message` | string | no | length 0..10240 | A description of the most recent details about accessing the `MLModel`. |
| `ComputeTime` | long | no |  |  |
| `FinishedAt` | timestamp | no |  |  |
| `StartedAt` | timestamp | no |  |  |

### MLModelFilterVariable

- Kind: enum

| Value | Description |
|---|---|
| `CreatedAt` |  |
| `LastUpdatedAt` |  |
| `Status` |  |
| `Name` |  |
| `IAMUser` |  |
| `TrainingDataSourceId` |  |
| `RealtimeEndpointStatus` |  |
| `MLModelType` |  |
| `Algorithm` |  |
| `TrainingDataURI` |  |

### MLModelType

- Kind: enum

| Value | Description |
|---|---|
| `REGRESSION` |  |
| `BINARY` |  |
| `MULTICLASS` |  |

### PerformanceMetrics

- Kind: structure
- Measurements of how well the `MLModel` performed on known observations. One of the following metrics is returned, based on the type of the `MLModel`:<br>- BinaryAUC: The binary `MLModel` uses the Area Under the Curve (AUC) technique to measure performance.<br>- RegressionRMSE: The regression `MLModel` uses the Root Mean Square Error (RMSE) technique to measure performance. RMSE measures the difference between predicted and actual values for a single variable.<br>- MulticlassAvgFScore: The multiclass `MLModel` uses the F1 score technique to measure performance.<br>For more information about performance metrics, please see the [Amazon Machine Learning Developer Guide](https://docs.aws.amazon.com/machine-learning/latest/dg).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Properties` | map<string, string> | no |  |  |

### Prediction

- Kind: structure
- The output from a `Predict` operation:<br>- `Details` - Contains the following attributes: `DetailsAttributes.PREDICTIVE_MODEL_TYPE - REGRESSION | BINARY | MULTICLASS` `DetailsAttributes.ALGORITHM - SGD`<br>- `PredictedLabel` - Present for either a `BINARY` or `MULTICLASS` `MLModel` request.<br>- `PredictedScores` - Contains the raw classification score corresponding to each label.<br>- `PredictedValue` - Present for a `REGRESSION` `MLModel` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `predictedLabel` | string | no | length 1.. | The prediction label for either a `BINARY` or `MULTICLASS` `MLModel`. |
| `predictedValue` | float | no |  | The prediction value for `REGRESSION` `MLModel`. |
| `predictedScores` | map<string, float> | no |  |  |
| `details` | map<[DetailsAttributes](shapes-1.md#detailsattributes), string> | no |  |  |

### PredictorNotMountedException

- Kind: structure (error, client, HTTP 400)
- The exception is thrown when a predict request is made to an unmounted `MLModel`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048 |  |

### RDSDataSpec

- Kind: structure
- The data specification of an Amazon Relational Database Service (Amazon RDS) `DataSource`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseInformation` | [RDSDatabase](shapes-1.md#rdsdatabase) | yes |  | Describes the `DatabaseName` and `InstanceIdentifier` of an Amazon RDS database. |
| `SelectSqlQuery` | string | yes | length 1..16777216 | The query that is used to retrieve the observation data for the `DataSource`. |
| `DatabaseCredentials` | [RDSDatabaseCredentials](shapes-1.md#rdsdatabasecredentials) | yes |  | The AWS Identity and Access Management (IAM) credentials that are used connect to the Amazon RDS database. |
| `S3StagingLocation` | string | yes | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The Amazon S3 location for staging Amazon RDS data. The data retrieved from Amazon RDS using `SelectSqlQuery` is stored in this location. |
| `DataRearrangement` | string | no |  | A JSON string that represents the splitting and rearrangement processing to be applied to a `DataSource`. If the `DataRearrangement` parameter is not provided, all of the input data is used to create the `Datasource`.<br>There are multiple parameters that control what data is used to create a datasource:<br>- `percentBegin`<br>Use `percentBegin` to indicate the beginning of the range of the data used to create the Datasource. If you do not include `percentBegin` and `percentEnd`, Amazon ML includes all of the data when creating the datasource.<br>- `percentEnd`<br>Use `percentEnd` to indicate the end of the range of the data used to create the Datasource. If you do not include `percentBegin` and `percentEnd`, Amazon ML includes all of the data when creating the datasource.<br>- `complement`<br>The `complement` parameter instructs Amazon ML to use the data that is not included in the range of `percentBegin` to `percentEnd` to create a datasource. The `complement` parameter is useful if you need to create complementary datasources for training and evaluation. To create a complementary datasource, use the same values for `percentBegin` and `percentEnd`, along with the `complement` parameter.<br>For example, the following two datasources do not share any data, and can be used to train and evaluate a model. The first datasource has 25 percent of the data, and the second one has 75 percent of the data.<br>Datasource for evaluation: `{"splitting":{"percentBegin":0, "percentEnd":25}}`<br>Datasource for training: `{"splitting":{"percentBegin":0, "percentEnd":25, "complement":"true"}}`<br>- `strategy`<br>To change how Amazon ML splits the data for a datasource, use the `strategy` parameter.<br>The default value for the `strategy` parameter is `sequential`, meaning that Amazon ML takes all of the data records between the `percentBegin` and `percentEnd` parameters for the datasource, in the order that the records appear in the input data.<br>The following two `DataRearrangement` lines are examples of sequentially ordered training and evaluation datasources:<br>Datasource for evaluation: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"sequential"}}`<br>Datasource for training: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"sequential", "complement":"true"}}`<br>To randomly split the input data into the proportions indicated by the percentBegin and percentEnd parameters, set the `strategy` parameter to `random` and provide a string that is used as the seed value for the random data splitting (for example, you can use the S3 path to your data as the random seed string). If you choose the random split strategy, Amazon ML assigns each row of data a pseudo-random number between 0 and 100, and then selects the rows that have an assigned number between `percentBegin` and `percentEnd`. Pseudo-random numbers are assigned using both the input seed string value and the byte offset as a seed, so changing the data results in a different split. Any existing ordering is preserved. The random splitting strategy ensures that variables in the training and evaluation data are distributed similarly. It is useful in the cases where the input data may have an implicit sort order, which would otherwise result in training and evaluation datasources containing non-similar data records.<br>The following two `DataRearrangement` lines are examples of non-sequentially ordered training and evaluation datasources:<br>Datasource for evaluation: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"random", "randomSeed"="s3://my_s3_path/bucket/file.csv"}}`<br>Datasource for training: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"random", "randomSeed"="s3://my_s3_path/bucket/file.csv", "complement":"true"}}` |
| `DataSchema` | string | no | length 0..131071 | A JSON string that represents the schema for an Amazon RDS `DataSource`. The `DataSchema` defines the structure of the observation data in the data file(s) referenced in the `DataSource`.<br>A `DataSchema` is not required if you specify a `DataSchemaUri`<br>Define your `DataSchema` as a series of key-value pairs. `attributes` and `excludedVariableNames` have an array of key-value pairs for their value. Use the following format to define your `DataSchema`.<br>{ "version": "1.0",<br>"recordAnnotationFieldName": "F1",<br>"recordWeightFieldName": "F2",<br>"targetFieldName": "F3",<br>"dataFormat": "CSV",<br>"dataFileContainsHeader": true,<br>"attributes": [<br>{ "fieldName": "F1", "fieldType": "TEXT" }, { "fieldName": "F2", "fieldType": "NUMERIC" }, { "fieldName": "F3", "fieldType": "CATEGORICAL" }, { "fieldName": "F4", "fieldType": "NUMERIC" }, { "fieldName": "F5", "fieldType": "CATEGORICAL" }, { "fieldName": "F6", "fieldType": "TEXT" }, { "fieldName": "F7", "fieldType": "WEIGHTED_INT_SEQUENCE" }, { "fieldName": "F8", "fieldType": "WEIGHTED_STRING_SEQUENCE" } ],<br>"excludedVariableNames": [ "F6" ] } |
| `DataSchemaUri` | string | no | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The Amazon S3 location of the `DataSchema`. |
| `ResourceRole` | string | yes | length 1..64 | The role (DataPipelineDefaultResourceRole) assumed by an Amazon Elastic Compute Cloud (Amazon EC2) instance to carry out the copy operation from Amazon RDS to an Amazon S3 task. For more information, see [Role templates](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-iam-roles.html) for data pipelines. |
| `ServiceRole` | string | yes | length 1..64 | The role (DataPipelineDefaultRole) assumed by AWS Data Pipeline service to monitor the progress of the copy task from Amazon RDS to Amazon S3. For more information, see [Role templates](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-iam-roles.html) for data pipelines. |
| `SubnetId` | string | yes | length 1..255 | The subnet ID to be used to access a VPC-based RDS DB instance. This attribute is used by Data Pipeline to carry out the copy task from Amazon RDS to Amazon S3. |
| `SecurityGroupIds` | list<string> | yes |  | The security group IDs to be used to access a VPC-based RDS DB instance. Ensure that there are appropriate ingress rules set up to allow access to the RDS DB instance. This attribute is used by Data Pipeline to carry out the copy operation from Amazon RDS to an Amazon S3 task. |

### RDSDatabase

- Kind: structure
- The database details of an Amazon RDS database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIdentifier` | string | yes | length 1..63; pattern `^[a-z0-9-]+$` | The ID of an RDS DB instance. |
| `DatabaseName` | string | yes | length 1..64 |  |

### RDSDatabaseCredentials

- Kind: structure
- The database credentials to connect to a database on an RDS DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | yes | length 1..128 |  |
| `Password` | string | yes | length 8..128; sensitive |  |

### RDSMetadata

- Kind: structure
- The datasource details that are specific to Amazon RDS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Database` | [RDSDatabase](shapes-1.md#rdsdatabase) | no |  | The database details required to connect to an Amazon RDS. |
| `DatabaseUserName` | string | no | length 1..128 |  |
| `SelectSqlQuery` | string | no | length 1..16777216 | The SQL query that is supplied during CreateDataSourceFromRDS. Returns only if `Verbose` is true in `GetDataSourceInput`. |
| `ResourceRole` | string | no | length 1..64 | The role (DataPipelineDefaultResourceRole) assumed by an Amazon EC2 instance to carry out the copy task from Amazon RDS to Amazon S3. For more information, see [Role templates](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-iam-roles.html) for data pipelines. |
| `ServiceRole` | string | no | length 1..64 | The role (DataPipelineDefaultRole) assumed by the Data Pipeline service to monitor the progress of the copy task from Amazon RDS to Amazon S3. For more information, see [Role templates](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-iam-roles.html) for data pipelines. |
| `DataPipelineId` | string | no | length 1..1024 | The ID of the Data Pipeline instance that is used to carry to copy data from Amazon RDS to Amazon S3. You can use the ID to find details about the instance in the Data Pipeline console. |

### RealtimeEndpointInfo

- Kind: structure
- Describes the real-time endpoint information for an `MLModel`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeakRequestsPerSecond` | integer | no | model default `0` | The maximum processing rate for the real-time endpoint for `MLModel`, measured in incoming requests per second. |
| `CreatedAt` | timestamp | no |  | The time that the request to create the real-time endpoint for the `MLModel` was received. The time is expressed in epoch time. |
| `EndpointUrl` | string | no | length 0..2048; pattern `^https://[a-zA-Z0-9-.]*\.amazon(aws)?\.com[/]?$` | The URI that specifies where to send real-time prediction requests for the `MLModel`.<br>Note: The application must wait until the real-time endpoint is ready before using this URI. |
| `EndpointStatus` | [RealtimeEndpointStatus](shapes-1.md#realtimeendpointstatus) | no |  | The current status of the real-time endpoint for the `MLModel`. This element can have one of the following values:<br>- `NONE` - Endpoint does not exist or was previously deleted.<br>- `READY` - Endpoint is ready to be used for real-time predictions.<br>- `UPDATING` - Updating/creating the endpoint. |

### RealtimeEndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `READY` |  |
| `UPDATING` |  |
| `FAILED` |  |

### RedshiftDataSpec

- Kind: structure
- Describes the data specification of an Amazon Redshift `DataSource`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseInformation` | [RedshiftDatabase](shapes-1.md#redshiftdatabase) | yes |  | Describes the `DatabaseName` and `ClusterIdentifier` for an Amazon Redshift `DataSource`. |
| `SelectSqlQuery` | string | yes | length 1..16777216 | Describes the SQL Query to execute on an Amazon Redshift database for an Amazon Redshift `DataSource`. |
| `DatabaseCredentials` | [RedshiftDatabaseCredentials](shapes-1.md#redshiftdatabasecredentials) | yes |  | Describes AWS Identity and Access Management (IAM) credentials that are used connect to the Amazon Redshift database. |
| `S3StagingLocation` | string | yes | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | Describes an Amazon S3 location to store the result set of the `SelectSqlQuery` query. |
| `DataRearrangement` | string | no |  | A JSON string that represents the splitting and rearrangement processing to be applied to a `DataSource`. If the `DataRearrangement` parameter is not provided, all of the input data is used to create the `Datasource`.<br>There are multiple parameters that control what data is used to create a datasource:<br>- `percentBegin`<br>Use `percentBegin` to indicate the beginning of the range of the data used to create the Datasource. If you do not include `percentBegin` and `percentEnd`, Amazon ML includes all of the data when creating the datasource.<br>- `percentEnd`<br>Use `percentEnd` to indicate the end of the range of the data used to create the Datasource. If you do not include `percentBegin` and `percentEnd`, Amazon ML includes all of the data when creating the datasource.<br>- `complement`<br>The `complement` parameter instructs Amazon ML to use the data that is not included in the range of `percentBegin` to `percentEnd` to create a datasource. The `complement` parameter is useful if you need to create complementary datasources for training and evaluation. To create a complementary datasource, use the same values for `percentBegin` and `percentEnd`, along with the `complement` parameter.<br>For example, the following two datasources do not share any data, and can be used to train and evaluate a model. The first datasource has 25 percent of the data, and the second one has 75 percent of the data.<br>Datasource for evaluation: `{"splitting":{"percentBegin":0, "percentEnd":25}}`<br>Datasource for training: `{"splitting":{"percentBegin":0, "percentEnd":25, "complement":"true"}}`<br>- `strategy`<br>To change how Amazon ML splits the data for a datasource, use the `strategy` parameter.<br>The default value for the `strategy` parameter is `sequential`, meaning that Amazon ML takes all of the data records between the `percentBegin` and `percentEnd` parameters for the datasource, in the order that the records appear in the input data.<br>The following two `DataRearrangement` lines are examples of sequentially ordered training and evaluation datasources:<br>Datasource for evaluation: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"sequential"}}`<br>Datasource for training: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"sequential", "complement":"true"}}`<br>To randomly split the input data into the proportions indicated by the percentBegin and percentEnd parameters, set the `strategy` parameter to `random` and provide a string that is used as the seed value for the random data splitting (for example, you can use the S3 path to your data as the random seed string). If you choose the random split strategy, Amazon ML assigns each row of data a pseudo-random number between 0 and 100, and then selects the rows that have an assigned number between `percentBegin` and `percentEnd`. Pseudo-random numbers are assigned using both the input seed string value and the byte offset as a seed, so changing the data results in a different split. Any existing ordering is preserved. The random splitting strategy ensures that variables in the training and evaluation data are distributed similarly. It is useful in the cases where the input data may have an implicit sort order, which would otherwise result in training and evaluation datasources containing non-similar data records.<br>The following two `DataRearrangement` lines are examples of non-sequentially ordered training and evaluation datasources:<br>Datasource for evaluation: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"random", "randomSeed"="s3://my_s3_path/bucket/file.csv"}}`<br>Datasource for training: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"random", "randomSeed"="s3://my_s3_path/bucket/file.csv", "complement":"true"}}` |
| `DataSchema` | string | no | length 0..131071 | A JSON string that represents the schema for an Amazon Redshift `DataSource`. The `DataSchema` defines the structure of the observation data in the data file(s) referenced in the `DataSource`.<br>A `DataSchema` is not required if you specify a `DataSchemaUri`.<br>Define your `DataSchema` as a series of key-value pairs. `attributes` and `excludedVariableNames` have an array of key-value pairs for their value. Use the following format to define your `DataSchema`.<br>{ "version": "1.0",<br>"recordAnnotationFieldName": "F1",<br>"recordWeightFieldName": "F2",<br>"targetFieldName": "F3",<br>"dataFormat": "CSV",<br>"dataFileContainsHeader": true,<br>"attributes": [<br>{ "fieldName": "F1", "fieldType": "TEXT" }, { "fieldName": "F2", "fieldType": "NUMERIC" }, { "fieldName": "F3", "fieldType": "CATEGORICAL" }, { "fieldName": "F4", "fieldType": "NUMERIC" }, { "fieldName": "F5", "fieldType": "CATEGORICAL" }, { "fieldName": "F6", "fieldType": "TEXT" }, { "fieldName": "F7", "fieldType": "WEIGHTED_INT_SEQUENCE" }, { "fieldName": "F8", "fieldType": "WEIGHTED_STRING_SEQUENCE" } ],<br>"excludedVariableNames": [ "F6" ] } |
| `DataSchemaUri` | string | no | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | Describes the schema location for an Amazon Redshift `DataSource`. |

### RedshiftDatabase

- Kind: structure
- Describes the database details required to connect to an Amazon Redshift database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..64; pattern `^[a-z0-9]+$` |  |
| `ClusterIdentifier` | string | yes | length 1..63; pattern `^[a-z0-9-]+$` |  |

### RedshiftDatabaseCredentials

- Kind: structure
- Describes the database credentials for connecting to a database on an Amazon Redshift cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | yes | length 1..128 |  |
| `Password` | string | yes | length 8..64; sensitive |  |

### RedshiftMetadata

- Kind: structure
- Describes the `DataSource` details specific to Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedshiftDatabase` | [RedshiftDatabase](shapes-1.md#redshiftdatabase) | no |  |  |
| `DatabaseUserName` | string | no | length 1..128 |  |
| `SelectSqlQuery` | string | no | length 1..16777216 | The SQL query that is specified during CreateDataSourceFromRedshift. Returns only if `Verbose` is true in GetDataSourceInput. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- A specified resource cannot be located.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048 |  |
| `code` | integer | no | model default `0` |  |

### S3DataSpec

- Kind: structure
- Describes the data specification of a `DataSource`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataLocationS3` | string | yes | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location of the data file(s) used by a `DataSource`. The URI specifies a data file or an Amazon Simple Storage Service (Amazon S3) directory or bucket containing data files. |
| `DataRearrangement` | string | no |  | A JSON string that represents the splitting and rearrangement processing to be applied to a `DataSource`. If the `DataRearrangement` parameter is not provided, all of the input data is used to create the `Datasource`.<br>There are multiple parameters that control what data is used to create a datasource:<br>- `percentBegin`<br>Use `percentBegin` to indicate the beginning of the range of the data used to create the Datasource. If you do not include `percentBegin` and `percentEnd`, Amazon ML includes all of the data when creating the datasource.<br>- `percentEnd`<br>Use `percentEnd` to indicate the end of the range of the data used to create the Datasource. If you do not include `percentBegin` and `percentEnd`, Amazon ML includes all of the data when creating the datasource.<br>- `complement`<br>The `complement` parameter instructs Amazon ML to use the data that is not included in the range of `percentBegin` to `percentEnd` to create a datasource. The `complement` parameter is useful if you need to create complementary datasources for training and evaluation. To create a complementary datasource, use the same values for `percentBegin` and `percentEnd`, along with the `complement` parameter.<br>For example, the following two datasources do not share any data, and can be used to train and evaluate a model. The first datasource has 25 percent of the data, and the second one has 75 percent of the data.<br>Datasource for evaluation: `{"splitting":{"percentBegin":0, "percentEnd":25}}`<br>Datasource for training: `{"splitting":{"percentBegin":0, "percentEnd":25, "complement":"true"}}`<br>- `strategy`<br>To change how Amazon ML splits the data for a datasource, use the `strategy` parameter.<br>The default value for the `strategy` parameter is `sequential`, meaning that Amazon ML takes all of the data records between the `percentBegin` and `percentEnd` parameters for the datasource, in the order that the records appear in the input data.<br>The following two `DataRearrangement` lines are examples of sequentially ordered training and evaluation datasources:<br>Datasource for evaluation: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"sequential"}}`<br>Datasource for training: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"sequential", "complement":"true"}}`<br>To randomly split the input data into the proportions indicated by the percentBegin and percentEnd parameters, set the `strategy` parameter to `random` and provide a string that is used as the seed value for the random data splitting (for example, you can use the S3 path to your data as the random seed string). If you choose the random split strategy, Amazon ML assigns each row of data a pseudo-random number between 0 and 100, and then selects the rows that have an assigned number between `percentBegin` and `percentEnd`. Pseudo-random numbers are assigned using both the input seed string value and the byte offset as a seed, so changing the data results in a different split. Any existing ordering is preserved. The random splitting strategy ensures that variables in the training and evaluation data are distributed similarly. It is useful in the cases where the input data may have an implicit sort order, which would otherwise result in training and evaluation datasources containing non-similar data records.<br>The following two `DataRearrangement` lines are examples of non-sequentially ordered training and evaluation datasources:<br>Datasource for evaluation: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"random", "randomSeed"="s3://my_s3_path/bucket/file.csv"}}`<br>Datasource for training: `{"splitting":{"percentBegin":70, "percentEnd":100, "strategy":"random", "randomSeed"="s3://my_s3_path/bucket/file.csv", "complement":"true"}}` |
| `DataSchema` | string | no | length 0..131071 | A JSON string that represents the schema for an Amazon S3 `DataSource`. The `DataSchema` defines the structure of the observation data in the data file(s) referenced in the `DataSource`.<br>You must provide either the `DataSchema` or the `DataSchemaLocationS3`.<br>Define your `DataSchema` as a series of key-value pairs. `attributes` and `excludedVariableNames` have an array of key-value pairs for their value. Use the following format to define your `DataSchema`.<br>{ "version": "1.0",<br>"recordAnnotationFieldName": "F1",<br>"recordWeightFieldName": "F2",<br>"targetFieldName": "F3",<br>"dataFormat": "CSV",<br>"dataFileContainsHeader": true,<br>"attributes": [<br>{ "fieldName": "F1", "fieldType": "TEXT" }, { "fieldName": "F2", "fieldType": "NUMERIC" }, { "fieldName": "F3", "fieldType": "CATEGORICAL" }, { "fieldName": "F4", "fieldType": "NUMERIC" }, { "fieldName": "F5", "fieldType": "CATEGORICAL" }, { "fieldName": "F6", "fieldType": "TEXT" }, { "fieldName": "F7", "fieldType": "WEIGHTED_INT_SEQUENCE" }, { "fieldName": "F8", "fieldType": "WEIGHTED_STRING_SEQUENCE" } ],<br>"excludedVariableNames": [ "F6" ] } |
| `DataSchemaLocationS3` | string | no | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | Describes the schema location in Amazon S3. You must provide either the `DataSchema` or the `DataSchemaLocationS3`. |

### SortOrder

- Kind: enum
- The sort order specified in a listing condition. Possible values include the following:<br>- `asc` - Present the information in ascending order (from A-Z).<br>- `dsc` - Present the information in descending order (from Z-A).

| Value | Description |
|---|---|
| `asc` |  |
| `dsc` |  |

### Tag

- Kind: structure
- A custom key-value pair associated with an ML object, such as an ML model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A unique identifier for the tag. Valid characters include Unicode letters, digits, white space, \_, ., /, =, +, -, %, and @. |
| `Value` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | An optional string, typically used to describe or define the tag. Valid characters include Unicode letters, digits, white space, \_, ., /, =, +, -, %, and @. |

### TagLimitExceededException

- Kind: structure (error, client)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048 |  |

### TaggableResourceType

- Kind: enum

| Value | Description |
|---|---|
| `BatchPrediction` |  |
| `DataSource` |  |
| `Evaluation` |  |
| `MLModel` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/machine-learning/service/2014-12-12/machine-learning-2014-12-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

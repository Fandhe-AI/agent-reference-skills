---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/machine-learning/service/2014-12-12/machine-learning-2014-12-12.json
---

# Amazon Machine Learning operations (machine-learning)

## Signature / Usage

Operations of `machine-learning` (sdkId `Machine Learning`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddTags`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonML_20141212.AddTags
```

## Options / Props

### `AddTags`

- Adds one or more tags to an object, up to a limit of 10. Each tag consists of a key and an optional value. If you add a tag using a key that is already associated with the ML object, `AddTags` updates the tag's value.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.AddTags`
- CLI: `aws machinelearning add-tags`
- boto3: `add_tags` (client `machinelearning`)
- IAM actions: `machinelearning:AddTags`

Request (`AddTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..100 | The key-value pairs to use to create tags. If you specify a key without specifying a value, Amazon ML creates a tag with the specified key and a value of null. |
| `ResourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the ML object to tag. For example, `exampleModelId`. |
| `ResourceType` | [TaggableResourceType](shapes-1.md#taggableresourcetype) | yes |  | The type of the ML object to tag. |

Response (`AddTagsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the ML object that was tagged. |
| `ResourceType` | [TaggableResourceType](shapes-1.md#taggableresourcetype) |  | The type of the ML object that was tagged. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagLimitExceededException`](shapes-1.md#taglimitexceededexception)

### `CreateBatchPrediction`

- Generates predictions for a group of observations. The observations to process exist in one or more data files referenced by a `DataSource`. This operation creates a new `BatchPrediction`, and uses an `MLModel` and the data files referenced by the `DataSource` as information sources.<br>`CreateBatchPrediction` is an asynchronous operation. In response to `CreateBatchPrediction`, Amazon Machine Learning (Amazon ML) immediately returns and sets the `BatchPrediction` status to `PENDING`. After the `BatchPrediction` completes, Amazon ML sets the status to `COMPLETED`.<br>You can poll for status updates by using the GetBatchPrediction operation and checking the `Status` parameter of the result. After the `COMPLETED` status appears, the results are available in the location specified by the `OutputUri` parameter.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.CreateBatchPrediction`
- CLI: `aws machinelearning create-batch-prediction`
- boto3: `create_batch_prediction` (client `machinelearning`)
- IAM actions: `machinelearning:CreateBatchPrediction`

Request (`CreateBatchPredictionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchPredictionId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `BatchPrediction`. |
| `BatchPredictionName` | string | no | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `BatchPrediction`. `BatchPredictionName` can only use the UTF-8 character set. |
| `MLModelId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `MLModel` that will generate predictions for the group of observations. |
| `BatchPredictionDataSourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `DataSource` that points to the group of observations to predict. |
| `OutputUri` | string | yes | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location of an Amazon Simple Storage Service (Amazon S3) bucket or directory to store the batch prediction results. The following substrings are not allowed in the `s3 key` portion of the `outputURI` field: ':', '//', '/./', '/../'.<br>Amazon ML needs permissions to store and retrieve the logs on your behalf. For information about how to set permissions, see the [Amazon Machine Learning Developer Guide](https://docs.aws.amazon.com/machine-learning/latest/dg). |

Response (`CreateBatchPredictionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BatchPredictionId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `BatchPrediction`. This value is identical to the value of the `BatchPredictionId` in the request. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `CreateDataSourceFromRDS`

- Creates a `DataSource` object from an [Amazon Relational Database Service](http://aws.amazon.com/rds/) (Amazon RDS). A `DataSource` references data that can be used to perform `CreateMLModel`, `CreateEvaluation`, or `CreateBatchPrediction` operations.<br>`CreateDataSourceFromRDS` is an asynchronous operation. In response to `CreateDataSourceFromRDS`, Amazon Machine Learning (Amazon ML) immediately returns and sets the `DataSource` status to `PENDING`. After the `DataSource` is created and ready for use, Amazon ML sets the `Status` parameter to `COMPLETED`. `DataSource` in the `COMPLETED` or `PENDING` state can be used only to perform `>CreateMLModel`>, `CreateEvaluation`, or `CreateBatchPrediction` operations.<br>If Amazon ML cannot accept the input source, it sets the `Status` parameter to `FAILED` and includes an error message in the `Message` attribute of the `GetDataSource` operation response.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.CreateDataSourceFromRDS`
- CLI: `aws machinelearning create-data-source-from-rds`
- boto3: `create_data_source_from_rds` (client `machinelearning`)
- IAM actions: `machinelearning:CreateDataSourceFromRDS`

Request (`CreateDataSourceFromRDSInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `DataSource`. Typically, an Amazon Resource Number (ARN) becomes the ID for a `DataSource`. |
| `DataSourceName` | string | no | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `DataSource`. |
| `RDSData` | [RDSDataSpec](shapes-1.md#rdsdataspec) | yes |  | The data specification of an Amazon RDS `DataSource`:<br>- DatabaseInformation -<br>- `DatabaseName` - The name of the Amazon RDS database.<br>- `InstanceIdentifier` - A unique identifier for the Amazon RDS database instance.<br>- DatabaseCredentials - AWS Identity and Access Management (IAM) credentials that are used to connect to the Amazon RDS database.<br>- ResourceRole - A role (DataPipelineDefaultResourceRole) assumed by an EC2 instance to carry out the copy task from Amazon RDS to Amazon Simple Storage Service (Amazon S3). For more information, see [Role templates](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-iam-roles.html) for data pipelines.<br>- ServiceRole - A role (DataPipelineDefaultRole) assumed by the AWS Data Pipeline service to monitor the progress of the copy task from Amazon RDS to Amazon S3. For more information, see [Role templates](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-iam-roles.html) for data pipelines.<br>- SecurityInfo - The security information to use to access an RDS DB instance. You need to set up appropriate ingress rules for the security entity IDs provided to allow access to the Amazon RDS instance. Specify a [`SubnetId`, `SecurityGroupIds`] pair for a VPC-based RDS DB instance.<br>- SelectSqlQuery - A query that is used to retrieve the observation data for the `Datasource`.<br>- S3StagingLocation - The Amazon S3 location for staging Amazon RDS data. The data retrieved from Amazon RDS using `SelectSqlQuery` is stored in this location.<br>- DataSchemaUri - The Amazon S3 location of the `DataSchema`.<br>- DataSchema - A JSON string representing the schema. This is not required if `DataSchemaUri` is specified.<br>- DataRearrangement - A JSON string that represents the splitting and rearrangement requirements for the `Datasource`.<br>Sample - `"{\"splitting\":{\"percentBegin\":10,\"percentEnd\":60}}"` |
| `RoleARN` | string | yes | length 1..110 | The role that Amazon ML assumes on behalf of the user to create and activate a data pipeline in the user's account and copy data using the `SelectSqlQuery` query from Amazon RDS to Amazon S3. |
| `ComputeStatistics` | boolean | no | model default `false` | The compute statistics for a `DataSource`. The statistics are generated from the observation data referenced by a `DataSource`. Amazon ML uses the statistics internally during `MLModel` training. This parameter must be set to `true` if the DataSource needs to be used for `MLModel` training. |

Response (`CreateDataSourceFromRDSOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataSourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the datasource. This value should be identical to the value of the `DataSourceID` in the request. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `CreateDataSourceFromRedshift`

- Creates a `DataSource` from a database hosted on an Amazon Redshift cluster. A `DataSource` references data that can be used to perform either `CreateMLModel`, `CreateEvaluation`, or `CreateBatchPrediction` operations.<br>`CreateDataSourceFromRedshift` is an asynchronous operation. In response to `CreateDataSourceFromRedshift`, Amazon Machine Learning (Amazon ML) immediately returns and sets the `DataSource` status to `PENDING`. After the `DataSource` is created and ready for use, Amazon ML sets the `Status` parameter to `COMPLETED`. `DataSource` in `COMPLETED` or `PENDING` states can be used to perform only `CreateMLModel`, `CreateEvaluation`, or `CreateBatchPrediction` operations.<br>If Amazon ML can't accept the input source, it sets the `Status` parameter to `FAILED` and includes an error message in the `Message` attribute of the `GetDataSource` operation response.<br>The observations should be contained in the database hosted on an Amazon Redshift cluster and should be specified by a `SelectSqlQuery` query. Amazon ML executes an `Unload` command in Amazon Redshift to transfer the result set of the `SelectSqlQuery` query to `S3StagingLocation`.<br>After the `DataSource` has been created, it's ready for use in evaluations and batch predictions. If you plan to use the `DataSource` to train an `MLModel`, the `DataSource` also requires a recipe. A recipe describes how each input variable will be used in training an `MLModel`. Will the variable be included or excluded from training? Will the variable be manipulated; for example, will it be combined with another variable or will it be split apart into word combinations? The recipe provides answers to these questions.<br>You can't change an existing datasource, but you can copy and modify the settings from an existing Amazon Redshift datasource to create a new datasource. To do so, call `GetDataSource` for an existing datasource and copy the values to a `CreateDataSource` call. Change the settings that you want to change and make sure that all required fields have the appropriate values.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.CreateDataSourceFromRedshift`
- CLI: `aws machinelearning create-data-source-from-redshift`
- boto3: `create_data_source_from_redshift` (client `machinelearning`)
- IAM actions: `machinelearning:CreateDataSourceFromRedshift`, `iam:PassRole`

Request (`CreateDataSourceFromRedshiftInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `DataSource`. |
| `DataSourceName` | string | no | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `DataSource`. |
| `DataSpec` | [RedshiftDataSpec](shapes-1.md#redshiftdataspec) | yes |  | The data specification of an Amazon Redshift `DataSource`:<br>- DatabaseInformation -<br>- `DatabaseName` - The name of the Amazon Redshift database.<br>- `ClusterIdentifier` - The unique ID for the Amazon Redshift cluster.<br>- DatabaseCredentials - The AWS Identity and Access Management (IAM) credentials that are used to connect to the Amazon Redshift database.<br>- SelectSqlQuery - The query that is used to retrieve the observation data for the `Datasource`.<br>- S3StagingLocation - The Amazon Simple Storage Service (Amazon S3) location for staging Amazon Redshift data. The data retrieved from Amazon Redshift using the `SelectSqlQuery` query is stored in this location.<br>- DataSchemaUri - The Amazon S3 location of the `DataSchema`.<br>- DataSchema - A JSON string representing the schema. This is not required if `DataSchemaUri` is specified.<br>- DataRearrangement - A JSON string that represents the splitting and rearrangement requirements for the `DataSource`.<br>Sample - `"{\"splitting\":{\"percentBegin\":10,\"percentEnd\":60}}"` |
| `RoleARN` | string | yes | length 1..110 | A fully specified role Amazon Resource Name (ARN). Amazon ML assumes the role on behalf of the user to create the following:<br>- A security group to allow Amazon ML to execute the `SelectSqlQuery` query on an Amazon Redshift cluster<br>- An Amazon S3 bucket policy to grant Amazon ML read/write permissions on the `S3StagingLocation` |
| `ComputeStatistics` | boolean | no | model default `false` | The compute statistics for a `DataSource`. The statistics are generated from the observation data referenced by a `DataSource`. Amazon ML uses the statistics internally during `MLModel` training. This parameter must be set to `true` if the `DataSource` needs to be used for `MLModel` training. |

Response (`CreateDataSourceFromRedshiftOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataSourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the datasource. This value should be identical to the value of the `DataSourceID` in the request. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `CreateDataSourceFromS3`

- Creates a `DataSource` object. A `DataSource` references data that can be used to perform `CreateMLModel`, `CreateEvaluation`, or `CreateBatchPrediction` operations.<br>`CreateDataSourceFromS3` is an asynchronous operation. In response to `CreateDataSourceFromS3`, Amazon Machine Learning (Amazon ML) immediately returns and sets the `DataSource` status to `PENDING`. After the `DataSource` has been created and is ready for use, Amazon ML sets the `Status` parameter to `COMPLETED`. `DataSource` in the `COMPLETED` or `PENDING` state can be used to perform only `CreateMLModel`, `CreateEvaluation` or `CreateBatchPrediction` operations.<br>If Amazon ML can't accept the input source, it sets the `Status` parameter to `FAILED` and includes an error message in the `Message` attribute of the `GetDataSource` operation response.<br>The observation data used in a `DataSource` should be ready to use; that is, it should have a consistent structure, and missing data values should be kept to a minimum. The observation data must reside in one or more .csv files in an Amazon Simple Storage Service (Amazon S3) location, along with a schema that describes the data items by name and type. The same schema must be used for all of the data files referenced by the `DataSource`.<br>After the `DataSource` has been created, it's ready to use in evaluations and batch predictions. If you plan to use the `DataSource` to train an `MLModel`, the `DataSource` also needs a recipe. A recipe describes how each input variable will be used in training an `MLModel`. Will the variable be included or excluded from training? Will the variable be manipulated; for example, will it be combined with another variable or will it be split apart into word combinations? The recipe provides answers to these questions.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.CreateDataSourceFromS3`
- CLI: `aws machinelearning create-data-source-from-s3`
- boto3: `create_data_source_from_s3` (client `machinelearning`)
- IAM actions: `machinelearning:CreateDataSourceFromS3`

Request (`CreateDataSourceFromS3Input`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied identifier that uniquely identifies the `DataSource`. |
| `DataSourceName` | string | no | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `DataSource`. |
| `DataSpec` | [S3DataSpec](shapes-1.md#s3dataspec) | yes |  | The data specification of a `DataSource`:<br>- DataLocationS3 - The Amazon S3 location of the observation data.<br>- DataSchemaLocationS3 - The Amazon S3 location of the `DataSchema`.<br>- DataSchema - A JSON string representing the schema. This is not required if `DataSchemaUri` is specified.<br>- DataRearrangement - A JSON string that represents the splitting and rearrangement requirements for the `Datasource`.<br>Sample - `"{\"splitting\":{\"percentBegin\":10,\"percentEnd\":60}}"` |
| `ComputeStatistics` | boolean | no | model default `false` | The compute statistics for a `DataSource`. The statistics are generated from the observation data referenced by a `DataSource`. Amazon ML uses the statistics internally during `MLModel` training. This parameter must be set to `true` if the DataSource needs to be used for `MLModel` training. |

Response (`CreateDataSourceFromS3Output`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataSourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `DataSource`. This value should be identical to the value of the `DataSourceID` in the request. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `CreateEvaluation`

- Creates a new `Evaluation` of an `MLModel`. An `MLModel` is evaluated on a set of observations associated to a `DataSource`. Like a `DataSource` for an `MLModel`, the `DataSource` for an `Evaluation` contains values for the `Target Variable`. The `Evaluation` compares the predicted result for each observation to the actual outcome and provides a summary so that you know how effective the `MLModel` functions on the test data. Evaluation generates a relevant performance metric, such as BinaryAUC, RegressionRMSE or MulticlassAvgFScore based on the corresponding `MLModelType`: `BINARY`, `REGRESSION` or `MULTICLASS`.<br>`CreateEvaluation` is an asynchronous operation. In response to `CreateEvaluation`, Amazon Machine Learning (Amazon ML) immediately returns and sets the evaluation status to `PENDING`. After the `Evaluation` is created and ready for use, Amazon ML sets the status to `COMPLETED`.<br>You can use the `GetEvaluation` operation to check progress of the evaluation during the creation operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.CreateEvaluation`
- CLI: `aws machinelearning create-evaluation`
- boto3: `create_evaluation` (client `machinelearning`)
- IAM actions: `machinelearning:CreateEvaluation`

Request (`CreateEvaluationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `Evaluation`. |
| `EvaluationName` | string | no | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `Evaluation`. |
| `MLModelId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `MLModel` to evaluate.<br>The schema used in creating the `MLModel` must match the schema of the `DataSource` used in the `Evaluation`. |
| `EvaluationDataSourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `DataSource` for the evaluation. The schema of the `DataSource` must match the schema used to create the `MLModel`. |

Response (`CreateEvaluationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EvaluationId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The user-supplied ID that uniquely identifies the `Evaluation`. This value should be identical to the value of the `EvaluationId` in the request. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `CreateMLModel`

- Creates a new `MLModel` using the `DataSource` and the recipe as information sources.<br>An `MLModel` is nearly immutable. Users can update only the `MLModelName` and the `ScoreThreshold` in an `MLModel` without creating a new `MLModel`.<br>`CreateMLModel` is an asynchronous operation. In response to `CreateMLModel`, Amazon Machine Learning (Amazon ML) immediately returns and sets the `MLModel` status to `PENDING`. After the `MLModel` has been created and ready is for use, Amazon ML sets the status to `COMPLETED`.<br>You can use the `GetMLModel` operation to check the progress of the `MLModel` during the creation operation.<br>`CreateMLModel` requires a `DataSource` with computed statistics, which can be created by setting `ComputeStatistics` to `true` in `CreateDataSourceFromRDS`, `CreateDataSourceFromS3`, or `CreateDataSourceFromRedshift` operations.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.CreateMLModel`
- CLI: `aws machinelearning create-ml-model`
- boto3: `create_ml_model` (client `machinelearning`)
- IAM actions: `machinelearning:CreateMLModel`

Request (`CreateMLModelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MLModelId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `MLModel`. |
| `MLModelName` | string | no | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `MLModel`. |
| `MLModelType` | [MLModelType](shapes-1.md#mlmodeltype) | yes |  | The category of supervised learning that this `MLModel` will address. Choose from the following types:<br>- Choose `REGRESSION` if the `MLModel` will be used to predict a numeric value.<br>- Choose `BINARY` if the `MLModel` result has two possible values.<br>- Choose `MULTICLASS` if the `MLModel` result has a limited number of values.<br>For more information, see the [Amazon Machine Learning Developer Guide](https://docs.aws.amazon.com/machine-learning/latest/dg). |
| `Parameters` | map<string, string> | no |  | A list of the training parameters in the `MLModel`. The list is implemented as a map of key-value pairs.<br>The following is the current set of training parameters:<br>- `sgd.maxMLModelSizeInBytes` - The maximum allowed size of the model. Depending on the input data, the size of the model might affect its performance.<br>The value is an integer that ranges from `100000` to `2147483648`. The default value is `33554432`.<br>- `sgd.maxPasses` - The number of times that the training process traverses the observations to build the `MLModel`. The value is an integer that ranges from `1` to `10000`. The default value is `10`.<br>- `sgd.shuffleType` - Whether Amazon ML shuffles the training data. Shuffling the data improves a model's ability to find the optimal solution for a variety of data types. The valid values are `auto` and `none`. The default value is `none`. We strongly recommend that you shuffle your data.<br>- `sgd.l1RegularizationAmount` - The coefficient regularization L1 norm. It controls overfitting the data by penalizing large coefficients. This tends to drive coefficients to zero, resulting in a sparse feature set. If you use this parameter, start by specifying a small value, such as `1.0E-08`.<br>The value is a double that ranges from `0` to `MAX_DOUBLE`. The default is to not use L1 normalization. This parameter can't be used when `L2` is specified. Use this parameter sparingly.<br>- `sgd.l2RegularizationAmount` - The coefficient regularization L2 norm. It controls overfitting the data by penalizing large coefficients. This tends to drive coefficients to small, nonzero values. If you use this parameter, start by specifying a small value, such as `1.0E-08`.<br>The value is a double that ranges from `0` to `MAX_DOUBLE`. The default is to not use L2 normalization. This parameter can't be used when `L1` is specified. Use this parameter sparingly. |
| `TrainingDataSourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The `DataSource` that points to the training data. |
| `Recipe` | string | no | length 0..131071 | The data recipe for creating the `MLModel`. You must specify either the recipe or its URI. If you don't specify a recipe or its URI, Amazon ML creates a default. |
| `RecipeUri` | string | no | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The Amazon Simple Storage Service (Amazon S3) location and file name that contains the `MLModel` recipe. You must specify either the recipe or its URI. If you don't specify a recipe or its URI, Amazon ML creates a default. |

Response (`CreateMLModelOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MLModelId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `MLModel`. This value should be identical to the value of the `MLModelId` in the request. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `CreateRealtimeEndpoint`

- Creates a real-time endpoint for the `MLModel`. The endpoint contains the URI of the `MLModel`; that is, the location to send real-time prediction requests for the specified `MLModel`.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.CreateRealtimeEndpoint`
- CLI: `aws machinelearning create-realtime-endpoint`
- boto3: `create_realtime_endpoint` (client `machinelearning`)
- IAM actions: `machinelearning:CreateRealtimeEndpoint`

Request (`CreateRealtimeEndpointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MLModelId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `MLModel` during creation. |

Response (`CreateRealtimeEndpointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MLModelId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `MLModel`. This value should be identical to the value of the `MLModelId` in the request. |
| `RealtimeEndpointInfo` | [RealtimeEndpointInfo](shapes-1.md#realtimeendpointinfo) |  | The endpoint information of the `MLModel` |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteBatchPrediction`

- Assigns the DELETED status to a `BatchPrediction`, rendering it unusable.<br>After using the `DeleteBatchPrediction` operation, you can use the GetBatchPrediction operation to verify that the status of the `BatchPrediction` changed to DELETED.<br>Caution: The result of the `DeleteBatchPrediction` operation is irreversible.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.DeleteBatchPrediction`
- CLI: `aws machinelearning delete-batch-prediction`
- boto3: `delete_batch_prediction` (client `machinelearning`)
- IAM actions: `machinelearning:DeleteBatchPrediction`

Request (`DeleteBatchPredictionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchPredictionId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `BatchPrediction`. |

Response (`DeleteBatchPredictionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BatchPredictionId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `BatchPrediction`. This value should be identical to the value of the `BatchPredictionID` in the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteDataSource`

- Assigns the DELETED status to a `DataSource`, rendering it unusable.<br>After using the `DeleteDataSource` operation, you can use the GetDataSource operation to verify that the status of the `DataSource` changed to DELETED.<br>Caution: The results of the `DeleteDataSource` operation are irreversible.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.DeleteDataSource`
- CLI: `aws machinelearning delete-data-source`
- boto3: `delete_data_source` (client `machinelearning`)
- IAM actions: `machinelearning:DeleteDataSource`

Request (`DeleteDataSourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `DataSource`. |

Response (`DeleteDataSourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataSourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `DataSource`. This value should be identical to the value of the `DataSourceID` in the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteEvaluation`

- Assigns the `DELETED` status to an `Evaluation`, rendering it unusable.<br>After invoking the `DeleteEvaluation` operation, you can use the `GetEvaluation` operation to verify that the status of the `Evaluation` changed to `DELETED`.<br>Caution: The results of the `DeleteEvaluation` operation are irreversible.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.DeleteEvaluation`
- CLI: `aws machinelearning delete-evaluation`
- boto3: `delete_evaluation` (client `machinelearning`)
- IAM actions: `machinelearning:DeleteEvaluation`

Request (`DeleteEvaluationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `Evaluation` to delete. |

Response (`DeleteEvaluationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EvaluationId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `Evaluation`. This value should be identical to the value of the `EvaluationId` in the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteMLModel`

- Assigns the `DELETED` status to an `MLModel`, rendering it unusable.<br>After using the `DeleteMLModel` operation, you can use the `GetMLModel` operation to verify that the status of the `MLModel` changed to DELETED.<br>Caution: The result of the `DeleteMLModel` operation is irreversible.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.DeleteMLModel`
- CLI: `aws machinelearning delete-ml-model`
- boto3: `delete_ml_model` (client `machinelearning`)
- IAM actions: `machinelearning:DeleteMLModel`

Request (`DeleteMLModelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MLModelId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `MLModel`. |

Response (`DeleteMLModelOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MLModelId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `MLModel`. This value should be identical to the value of the `MLModelID` in the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteRealtimeEndpoint`

- Deletes a real time endpoint of an `MLModel`.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.DeleteRealtimeEndpoint`
- CLI: `aws machinelearning delete-realtime-endpoint`
- boto3: `delete_realtime_endpoint` (client `machinelearning`)
- IAM actions: `machinelearning:DeleteRealtimeEndpoint`

Request (`DeleteRealtimeEndpointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MLModelId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `MLModel` during creation. |

Response (`DeleteRealtimeEndpointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MLModelId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A user-supplied ID that uniquely identifies the `MLModel`. This value should be identical to the value of the `MLModelId` in the request. |
| `RealtimeEndpointInfo` | [RealtimeEndpointInfo](shapes-1.md#realtimeendpointinfo) |  | The endpoint information of the `MLModel` |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteTags`

- Deletes the specified tags associated with an ML object. After this operation is complete, you can't recover deleted tags.<br>If you specify a tag that doesn't exist, Amazon ML ignores it.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.DeleteTags`
- CLI: `aws machinelearning delete-tags`
- boto3: `delete_tags` (client `machinelearning`)
- IAM actions: `machinelearning:DeleteTags`

Request (`DeleteTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKeys` | list<string> | yes | length 0..100 | One or more tags to delete. |
| `ResourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the tagged ML object. For example, `exampleModelId`. |
| `ResourceType` | [TaggableResourceType](shapes-1.md#taggableresourcetype) | yes |  | The type of the tagged ML object. |

Response (`DeleteTagsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the ML object from which tags were deleted. |
| `ResourceType` | [TaggableResourceType](shapes-1.md#taggableresourcetype) |  | The type of the ML object from which tags were deleted. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeBatchPredictions`

- Returns a list of `BatchPrediction` operations that match the search criteria in the request.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.DescribeBatchPredictions`
- CLI: `aws machinelearning describe-batch-predictions`
- boto3: `describe_batch_predictions` (client `machinelearning`)
- IAM actions: `machinelearning:DescribeBatchPredictions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Results`, pageSize `Limit`

Request (`DescribeBatchPredictionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterVariable` | [BatchPredictionFilterVariable](shapes-1.md#batchpredictionfiltervariable) | no |  | Use one of the following variables to filter a list of `BatchPrediction`:<br>- `CreatedAt` - Sets the search criteria to the `BatchPrediction` creation date.<br>- `Status` - Sets the search criteria to the `BatchPrediction` status.<br>- `Name` - Sets the search criteria to the contents of the `BatchPrediction` `Name`.<br>- `IAMUser` - Sets the search criteria to the user account that invoked the `BatchPrediction` creation.<br>- `MLModelId` - Sets the search criteria to the `MLModel` used in the `BatchPrediction`.<br>- `DataSourceId` - Sets the search criteria to the `DataSource` used in the `BatchPrediction`.<br>- `DataURI` - Sets the search criteria to the data file(s) used in the `BatchPrediction`. The URL can identify either a file or an Amazon Simple Storage Solution (Amazon S3) bucket or directory. |
| `EQ` | string | no | length 0..1024; pattern `\S.*\|^$` | The equal to operator. The `BatchPrediction` results will have `FilterVariable` values that exactly match the value specified with `EQ`. |
| `GT` | string | no | length 0..1024; pattern `\S.*\|^$` | The greater than operator. The `BatchPrediction` results will have `FilterVariable` values that are greater than the value specified with `GT`. |
| `LT` | string | no | length 0..1024; pattern `\S.*\|^$` | The less than operator. The `BatchPrediction` results will have `FilterVariable` values that are less than the value specified with `LT`. |
| `GE` | string | no | length 0..1024; pattern `\S.*\|^$` | The greater than or equal to operator. The `BatchPrediction` results will have `FilterVariable` values that are greater than or equal to the value specified with `GE`. |
| `LE` | string | no | length 0..1024; pattern `\S.*\|^$` | The less than or equal to operator. The `BatchPrediction` results will have `FilterVariable` values that are less than or equal to the value specified with `LE`. |
| `NE` | string | no | length 0..1024; pattern `\S.*\|^$` | The not equal to operator. The `BatchPrediction` results will have `FilterVariable` values not equal to the value specified with `NE`. |
| `Prefix` | string | no | length 0..1024; pattern `\S.*\|^$` | A string that is found at the beginning of a variable, such as `Name` or `Id`.<br>For example, a `Batch Prediction` operation could have the `Name` `2014-09-09-HolidayGiftMailer`. To search for this `BatchPrediction`, select `Name` for the `FilterVariable` and any of the following strings for the `Prefix`:<br>- 2014-09<br>- 2014-09-09<br>- 2014-09-09-Holiday |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | A two-value parameter that determines the sequence of the resulting list of `MLModel`s.<br>- `asc` - Arranges the list in ascending order (A-Z, 0-9).<br>- `dsc` - Arranges the list in descending order (Z-A, 9-0).<br>Results are sorted by `FilterVariable`. |
| `NextToken` | string | no |  | An ID of the page in the paginated results. |
| `Limit` | integer | no | range 1..100 | The number of pages of information to include in the result. The range of acceptable values is `1` through `100`. The default value is `100`. |

Response (`DescribeBatchPredictionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[BatchPrediction](shapes-1.md#batchprediction)> |  | A list of `BatchPrediction` objects that meet the search criteria. |
| `NextToken` | string |  | The ID of the next page in the paginated results that indicates at least one more page follows. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `DescribeDataSources`

- Returns a list of `DataSource` that match the search criteria in the request.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.DescribeDataSources`
- CLI: `aws machinelearning describe-data-sources`
- boto3: `describe_data_sources` (client `machinelearning`)
- IAM actions: `machinelearning:DescribeDataSources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Results`, pageSize `Limit`

Request (`DescribeDataSourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterVariable` | [DataSourceFilterVariable](shapes-1.md#datasourcefiltervariable) | no |  | Use one of the following variables to filter a list of `DataSource`:<br>- `CreatedAt` - Sets the search criteria to `DataSource` creation dates.<br>- `Status` - Sets the search criteria to `DataSource` statuses.<br>- `Name` - Sets the search criteria to the contents of `DataSource` `Name`.<br>- `DataUri` - Sets the search criteria to the URI of data files used to create the `DataSource`. The URI can identify either a file or an Amazon Simple Storage Service (Amazon S3) bucket or directory.<br>- `IAMUser` - Sets the search criteria to the user account that invoked the `DataSource` creation. |
| `EQ` | string | no | length 0..1024; pattern `\S.*\|^$` | The equal to operator. The `DataSource` results will have `FilterVariable` values that exactly match the value specified with `EQ`. |
| `GT` | string | no | length 0..1024; pattern `\S.*\|^$` | The greater than operator. The `DataSource` results will have `FilterVariable` values that are greater than the value specified with `GT`. |
| `LT` | string | no | length 0..1024; pattern `\S.*\|^$` | The less than operator. The `DataSource` results will have `FilterVariable` values that are less than the value specified with `LT`. |
| `GE` | string | no | length 0..1024; pattern `\S.*\|^$` | The greater than or equal to operator. The `DataSource` results will have `FilterVariable` values that are greater than or equal to the value specified with `GE`. |
| `LE` | string | no | length 0..1024; pattern `\S.*\|^$` | The less than or equal to operator. The `DataSource` results will have `FilterVariable` values that are less than or equal to the value specified with `LE`. |
| `NE` | string | no | length 0..1024; pattern `\S.*\|^$` | The not equal to operator. The `DataSource` results will have `FilterVariable` values not equal to the value specified with `NE`. |
| `Prefix` | string | no | length 0..1024; pattern `\S.*\|^$` | A string that is found at the beginning of a variable, such as `Name` or `Id`.<br>For example, a `DataSource` could have the `Name` `2014-09-09-HolidayGiftMailer`. To search for this `DataSource`, select `Name` for the `FilterVariable` and any of the following strings for the `Prefix`:<br>- 2014-09<br>- 2014-09-09<br>- 2014-09-09-Holiday |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | A two-value parameter that determines the sequence of the resulting list of `DataSource`.<br>- `asc` - Arranges the list in ascending order (A-Z, 0-9).<br>- `dsc` - Arranges the list in descending order (Z-A, 9-0).<br>Results are sorted by `FilterVariable`. |
| `NextToken` | string | no |  | The ID of the page in the paginated results. |
| `Limit` | integer | no | range 1..100 | The maximum number of `DataSource` to include in the result. |

Response (`DescribeDataSourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[DataSource](shapes-1.md#datasource)> |  | A list of `DataSource` that meet the search criteria. |
| `NextToken` | string |  | An ID of the next page in the paginated results that indicates at least one more page follows. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `DescribeEvaluations`

- Returns a list of `DescribeEvaluations` that match the search criteria in the request.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.DescribeEvaluations`
- CLI: `aws machinelearning describe-evaluations`
- boto3: `describe_evaluations` (client `machinelearning`)
- IAM actions: `machinelearning:DescribeEvaluations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Results`, pageSize `Limit`

Request (`DescribeEvaluationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterVariable` | [EvaluationFilterVariable](shapes-1.md#evaluationfiltervariable) | no |  | Use one of the following variable to filter a list of `Evaluation` objects:<br>- `CreatedAt` - Sets the search criteria to the `Evaluation` creation date.<br>- `Status` - Sets the search criteria to the `Evaluation` status.<br>- `Name` - Sets the search criteria to the contents of `Evaluation` `Name`.<br>- `IAMUser` - Sets the search criteria to the user account that invoked an `Evaluation`.<br>- `MLModelId` - Sets the search criteria to the `MLModel` that was evaluated.<br>- `DataSourceId` - Sets the search criteria to the `DataSource` used in `Evaluation`.<br>- `DataUri` - Sets the search criteria to the data file(s) used in `Evaluation`. The URL can identify either a file or an Amazon Simple Storage Solution (Amazon S3) bucket or directory. |
| `EQ` | string | no | length 0..1024; pattern `\S.*\|^$` | The equal to operator. The `Evaluation` results will have `FilterVariable` values that exactly match the value specified with `EQ`. |
| `GT` | string | no | length 0..1024; pattern `\S.*\|^$` | The greater than operator. The `Evaluation` results will have `FilterVariable` values that are greater than the value specified with `GT`. |
| `LT` | string | no | length 0..1024; pattern `\S.*\|^$` | The less than operator. The `Evaluation` results will have `FilterVariable` values that are less than the value specified with `LT`. |
| `GE` | string | no | length 0..1024; pattern `\S.*\|^$` | The greater than or equal to operator. The `Evaluation` results will have `FilterVariable` values that are greater than or equal to the value specified with `GE`. |
| `LE` | string | no | length 0..1024; pattern `\S.*\|^$` | The less than or equal to operator. The `Evaluation` results will have `FilterVariable` values that are less than or equal to the value specified with `LE`. |
| `NE` | string | no | length 0..1024; pattern `\S.*\|^$` | The not equal to operator. The `Evaluation` results will have `FilterVariable` values not equal to the value specified with `NE`. |
| `Prefix` | string | no | length 0..1024; pattern `\S.*\|^$` | A string that is found at the beginning of a variable, such as `Name` or `Id`.<br>For example, an `Evaluation` could have the `Name` `2014-09-09-HolidayGiftMailer`. To search for this `Evaluation`, select `Name` for the `FilterVariable` and any of the following strings for the `Prefix`:<br>- 2014-09<br>- 2014-09-09<br>- 2014-09-09-Holiday |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | A two-value parameter that determines the sequence of the resulting list of `Evaluation`.<br>- `asc` - Arranges the list in ascending order (A-Z, 0-9).<br>- `dsc` - Arranges the list in descending order (Z-A, 9-0).<br>Results are sorted by `FilterVariable`. |
| `NextToken` | string | no |  | The ID of the page in the paginated results. |
| `Limit` | integer | no | range 1..100 | The maximum number of `Evaluation` to include in the result. |

Response (`DescribeEvaluationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[Evaluation](shapes-1.md#evaluation)> |  | A list of `Evaluation` that meet the search criteria. |
| `NextToken` | string |  | The ID of the next page in the paginated results that indicates at least one more page follows. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `DescribeMLModels`

- Returns a list of `MLModel` that match the search criteria in the request.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.DescribeMLModels`
- CLI: `aws machinelearning describe-ml-models`
- boto3: `describe_ml_models` (client `machinelearning`)
- IAM actions: `machinelearning:DescribeMLModels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Results`, pageSize `Limit`

Request (`DescribeMLModelsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterVariable` | [MLModelFilterVariable](shapes-1.md#mlmodelfiltervariable) | no |  | Use one of the following variables to filter a list of `MLModel`:<br>- `CreatedAt` - Sets the search criteria to `MLModel` creation date.<br>- `Status` - Sets the search criteria to `MLModel` status.<br>- `Name` - Sets the search criteria to the contents of `MLModel` `Name`.<br>- `IAMUser` - Sets the search criteria to the user account that invoked the `MLModel` creation.<br>- `TrainingDataSourceId` - Sets the search criteria to the `DataSource` used to train one or more `MLModel`.<br>- `RealtimeEndpointStatus` - Sets the search criteria to the `MLModel` real-time endpoint status.<br>- `MLModelType` - Sets the search criteria to `MLModel` type: binary, regression, or multi-class.<br>- `Algorithm` - Sets the search criteria to the algorithm that the `MLModel` uses.<br>- `TrainingDataURI` - Sets the search criteria to the data file(s) used in training a `MLModel`. The URL can identify either a file or an Amazon Simple Storage Service (Amazon S3) bucket or directory. |
| `EQ` | string | no | length 0..1024; pattern `\S.*\|^$` | The equal to operator. The `MLModel` results will have `FilterVariable` values that exactly match the value specified with `EQ`. |
| `GT` | string | no | length 0..1024; pattern `\S.*\|^$` | The greater than operator. The `MLModel` results will have `FilterVariable` values that are greater than the value specified with `GT`. |
| `LT` | string | no | length 0..1024; pattern `\S.*\|^$` | The less than operator. The `MLModel` results will have `FilterVariable` values that are less than the value specified with `LT`. |
| `GE` | string | no | length 0..1024; pattern `\S.*\|^$` | The greater than or equal to operator. The `MLModel` results will have `FilterVariable` values that are greater than or equal to the value specified with `GE`. |
| `LE` | string | no | length 0..1024; pattern `\S.*\|^$` | The less than or equal to operator. The `MLModel` results will have `FilterVariable` values that are less than or equal to the value specified with `LE`. |
| `NE` | string | no | length 0..1024; pattern `\S.*\|^$` | The not equal to operator. The `MLModel` results will have `FilterVariable` values not equal to the value specified with `NE`. |
| `Prefix` | string | no | length 0..1024; pattern `\S.*\|^$` | A string that is found at the beginning of a variable, such as `Name` or `Id`.<br>For example, an `MLModel` could have the `Name` `2014-09-09-HolidayGiftMailer`. To search for this `MLModel`, select `Name` for the `FilterVariable` and any of the following strings for the `Prefix`:<br>- 2014-09<br>- 2014-09-09<br>- 2014-09-09-Holiday |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | A two-value parameter that determines the sequence of the resulting list of `MLModel`.<br>- `asc` - Arranges the list in ascending order (A-Z, 0-9).<br>- `dsc` - Arranges the list in descending order (Z-A, 9-0).<br>Results are sorted by `FilterVariable`. |
| `NextToken` | string | no |  | The ID of the page in the paginated results. |
| `Limit` | integer | no | range 1..100 | The number of pages of information to include in the result. The range of acceptable values is `1` through `100`. The default value is `100`. |

Response (`DescribeMLModelsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[MLModel](shapes-1.md#mlmodel)> |  | A list of `MLModel` that meet the search criteria. |
| `NextToken` | string |  | The ID of the next page in the paginated results that indicates at least one more page follows. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `DescribeTags`

- Describes one or more of the tags for your Amazon ML object.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.DescribeTags`
- CLI: `aws machinelearning describe-tags`
- boto3: `describe_tags` (client `machinelearning`)
- IAM actions: `machinelearning:DescribeTags`

Request (`DescribeTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the ML object. For example, `exampleModelId`. |
| `ResourceType` | [TaggableResourceType](shapes-1.md#taggableresourcetype) | yes |  | The type of the ML object. |

Response (`DescribeTagsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the tagged ML object. |
| `ResourceType` | [TaggableResourceType](shapes-1.md#taggableresourcetype) |  | The type of the tagged ML object. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..100 | A list of tags associated with the ML object. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetBatchPrediction`

- Returns a `BatchPrediction` that includes detailed metadata, status, and data file information for a `Batch Prediction` request.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.GetBatchPrediction`
- CLI: `aws machinelearning get-batch-prediction`
- boto3: `get_batch_prediction` (client `machinelearning`)
- IAM actions: `machinelearning:GetBatchPrediction`

Request (`GetBatchPredictionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchPredictionId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | An ID assigned to the `BatchPrediction` at creation. |

Response (`GetBatchPredictionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BatchPredictionId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | An ID assigned to the `BatchPrediction` at creation. This value should be identical to the value of the `BatchPredictionID` in the request. |
| `MLModelId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `MLModel` that generated predictions for the `BatchPrediction` request. |
| `BatchPredictionDataSourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `DataSource` that was used to create the `BatchPrediction`. |
| `InputDataLocationS3` | string | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location of the data file or directory in Amazon Simple Storage Service (Amazon S3). |
| `CreatedByIamUser` | string | pattern `^arn:aws:iam::[0-9]+:((user/.+)\|(root))$` | The AWS user account that invoked the `BatchPrediction`. The account type can be either an AWS root account or an AWS Identity and Access Management (IAM) user account. |
| `CreatedAt` | timestamp |  | The time when the `BatchPrediction` was created. The time is expressed in epoch time. |
| `LastUpdatedAt` | timestamp |  | The time of the most recent edit to `BatchPrediction`. The time is expressed in epoch time. |
| `Name` | string | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `BatchPrediction`. |
| `Status` | [EntityStatus](shapes-1.md#entitystatus) |  | The status of the `BatchPrediction`, which can be one of the following values:<br>- `PENDING` - Amazon Machine Learning (Amazon ML) submitted a request to generate batch predictions.<br>- `INPROGRESS` - The batch predictions are in progress.<br>- `FAILED` - The request to perform a batch prediction did not run to completion. It is not usable.<br>- `COMPLETED` - The batch prediction process completed successfully.<br>- `DELETED` - The `BatchPrediction` is marked as deleted. It is not usable. |
| `OutputUri` | string | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location of an Amazon S3 bucket or directory to receive the operation results. |
| `LogUri` | string |  | A link to the file that contains logs of the `CreateBatchPrediction` operation. |
| `Message` | string | length 0..10240 | A description of the most recent details about processing the batch prediction request. |
| `ComputeTime` | long |  | The approximate CPU time in milliseconds that Amazon Machine Learning spent processing the `BatchPrediction`, normalized and scaled on computation resources. `ComputeTime` is only available if the `BatchPrediction` is in the `COMPLETED` state. |
| `FinishedAt` | timestamp |  | The epoch time when Amazon Machine Learning marked the `BatchPrediction` as `COMPLETED` or `FAILED`. `FinishedAt` is only available when the `BatchPrediction` is in the `COMPLETED` or `FAILED` state. |
| `StartedAt` | timestamp |  | The epoch time when Amazon Machine Learning marked the `BatchPrediction` as `INPROGRESS`. `StartedAt` isn't available if the `BatchPrediction` is in the `PENDING` state. |
| `TotalRecordCount` | long |  | The number of total records that Amazon Machine Learning saw while processing the `BatchPrediction`. |
| `InvalidRecordCount` | long |  | The number of invalid records that Amazon Machine Learning saw while processing the `BatchPrediction`. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetDataSource`

- Returns a `DataSource` that includes metadata and data file information, as well as the current status of the `DataSource`.<br>`GetDataSource` provides results in normal or verbose format. The verbose format adds the schema description and the list of files pointed to by the DataSource to the normal format.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.GetDataSource`
- CLI: `aws machinelearning get-data-source`
- boto3: `get_data_source` (client `machinelearning`)
- IAM actions: `machinelearning:GetDataSource`

Request (`GetDataSourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `DataSource` at creation. |
| `Verbose` | boolean | no | model default `false` | Specifies whether the `GetDataSource` operation should return `DataSourceSchema`.<br>If true, `DataSourceSchema` is returned.<br>If false, `DataSourceSchema` is not returned. |

Response (`GetDataSourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataSourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `DataSource` at creation. This value should be identical to the value of the `DataSourceId` in the request. |
| `DataLocationS3` | string | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location of the data file or directory in Amazon Simple Storage Service (Amazon S3). |
| `DataRearrangement` | string |  | A JSON string that represents the splitting and rearrangement requirement used when this `DataSource` was created. |
| `CreatedByIamUser` | string | pattern `^arn:aws:iam::[0-9]+:((user/.+)\|(root))$` | The AWS user account from which the `DataSource` was created. The account type can be either an AWS root account or an AWS Identity and Access Management (IAM) user account. |
| `CreatedAt` | timestamp |  | The time that the `DataSource` was created. The time is expressed in epoch time. |
| `LastUpdatedAt` | timestamp |  | The time of the most recent edit to the `DataSource`. The time is expressed in epoch time. |
| `DataSizeInBytes` | long |  | The total size of observations in the data files. |
| `NumberOfFiles` | long |  | The number of data files referenced by the `DataSource`. |
| `Name` | string | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `DataSource`. |
| `Status` | [EntityStatus](shapes-1.md#entitystatus) |  | The current status of the `DataSource`. This element can have one of the following values:<br>- `PENDING` - Amazon ML submitted a request to create a `DataSource`.<br>- `INPROGRESS` - The creation process is underway.<br>- `FAILED` - The request to create a `DataSource` did not run to completion. It is not usable.<br>- `COMPLETED` - The creation process completed successfully.<br>- `DELETED` - The `DataSource` is marked as deleted. It is not usable. |
| `LogUri` | string |  | A link to the file containing logs of `CreateDataSourceFrom*` operations. |
| `Message` | string | length 0..10240 | The user-supplied description of the most recent details about creating the `DataSource`. |
| `RedshiftMetadata` | [RedshiftMetadata](shapes-1.md#redshiftmetadata) |  |  |
| `RDSMetadata` | [RDSMetadata](shapes-1.md#rdsmetadata) |  |  |
| `RoleARN` | string | length 1..110 |  |
| `ComputeStatistics` | boolean | model default `false` | The parameter is `true` if statistics need to be generated from the observation data. |
| `ComputeTime` | long |  | The approximate CPU time in milliseconds that Amazon Machine Learning spent processing the `DataSource`, normalized and scaled on computation resources. `ComputeTime` is only available if the `DataSource` is in the `COMPLETED` state and the `ComputeStatistics` is set to true. |
| `FinishedAt` | timestamp |  | The epoch time when Amazon Machine Learning marked the `DataSource` as `COMPLETED` or `FAILED`. `FinishedAt` is only available when the `DataSource` is in the `COMPLETED` or `FAILED` state. |
| `StartedAt` | timestamp |  | The epoch time when Amazon Machine Learning marked the `DataSource` as `INPROGRESS`. `StartedAt` isn't available if the `DataSource` is in the `PENDING` state. |
| `DataSourceSchema` | string | length 0..131071 | The schema used by all of the data files of this `DataSource`.<br>Note: This parameter is provided as part of the verbose format. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetEvaluation`

- Returns an `Evaluation` that includes metadata as well as the current status of the `Evaluation`.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.GetEvaluation`
- CLI: `aws machinelearning get-evaluation`
- boto3: `get_evaluation` (client `machinelearning`)
- IAM actions: `machinelearning:GetEvaluation`

Request (`GetEvaluationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `Evaluation` to retrieve. The evaluation of each `MLModel` is recorded and cataloged. The ID provides the means to access the information. |

Response (`GetEvaluationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EvaluationId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The evaluation ID which is same as the `EvaluationId` in the request. |
| `MLModelId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the `MLModel` that was the focus of the evaluation. |
| `EvaluationDataSourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The `DataSource` used for this evaluation. |
| `InputDataLocationS3` | string | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location of the data file or directory in Amazon Simple Storage Service (Amazon S3). |
| `CreatedByIamUser` | string | pattern `^arn:aws:iam::[0-9]+:((user/.+)\|(root))$` | The AWS user account that invoked the evaluation. The account type can be either an AWS root account or an AWS Identity and Access Management (IAM) user account. |
| `CreatedAt` | timestamp |  | The time that the `Evaluation` was created. The time is expressed in epoch time. |
| `LastUpdatedAt` | timestamp |  | The time of the most recent edit to the `Evaluation`. The time is expressed in epoch time. |
| `Name` | string | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `Evaluation`. |
| `Status` | [EntityStatus](shapes-1.md#entitystatus) |  | The status of the evaluation. This element can have one of the following values:<br>- `PENDING` - Amazon Machine Language (Amazon ML) submitted a request to evaluate an `MLModel`.<br>- `INPROGRESS` - The evaluation is underway.<br>- `FAILED` - The request to evaluate an `MLModel` did not run to completion. It is not usable.<br>- `COMPLETED` - The evaluation process completed successfully.<br>- `DELETED` - The `Evaluation` is marked as deleted. It is not usable. |
| `PerformanceMetrics` | [PerformanceMetrics](shapes-1.md#performancemetrics) |  | Measurements of how well the `MLModel` performed using observations referenced by the `DataSource`. One of the following metric is returned based on the type of the `MLModel`:<br>- BinaryAUC: A binary `MLModel` uses the Area Under the Curve (AUC) technique to measure performance.<br>- RegressionRMSE: A regression `MLModel` uses the Root Mean Square Error (RMSE) technique to measure performance. RMSE measures the difference between predicted and actual values for a single variable.<br>- MulticlassAvgFScore: A multiclass `MLModel` uses the F1 score technique to measure performance.<br>For more information about performance metrics, please see the [Amazon Machine Learning Developer Guide](https://docs.aws.amazon.com/machine-learning/latest/dg). |
| `LogUri` | string |  | A link to the file that contains logs of the `CreateEvaluation` operation. |
| `Message` | string | length 0..10240 | A description of the most recent details about evaluating the `MLModel`. |
| `ComputeTime` | long |  | The approximate CPU time in milliseconds that Amazon Machine Learning spent processing the `Evaluation`, normalized and scaled on computation resources. `ComputeTime` is only available if the `Evaluation` is in the `COMPLETED` state. |
| `FinishedAt` | timestamp |  | The epoch time when Amazon Machine Learning marked the `Evaluation` as `COMPLETED` or `FAILED`. `FinishedAt` is only available when the `Evaluation` is in the `COMPLETED` or `FAILED` state. |
| `StartedAt` | timestamp |  | The epoch time when Amazon Machine Learning marked the `Evaluation` as `INPROGRESS`. `StartedAt` isn't available if the `Evaluation` is in the `PENDING` state. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetMLModel`

- Returns an `MLModel` that includes detailed metadata, data source information, and the current status of the `MLModel`.<br>`GetMLModel` provides results in normal or verbose format.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.GetMLModel`
- CLI: `aws machinelearning get-ml-model`
- boto3: `get_ml_model` (client `machinelearning`)
- IAM actions: `machinelearning:GetMLModel`

Request (`GetMLModelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MLModelId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `MLModel` at creation. |
| `Verbose` | boolean | no | model default `false` | Specifies whether the `GetMLModel` operation should return `Recipe`.<br>If true, `Recipe` is returned.<br>If false, `Recipe` is not returned. |

Response (`GetMLModelOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MLModelId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The MLModel ID, which is same as the `MLModelId` in the request. |
| `TrainingDataSourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the training `DataSource`. |
| `CreatedByIamUser` | string | pattern `^arn:aws:iam::[0-9]+:((user/.+)\|(root))$` | The AWS user account from which the `MLModel` was created. The account type can be either an AWS root account or an AWS Identity and Access Management (IAM) user account. |
| `CreatedAt` | timestamp |  | The time that the `MLModel` was created. The time is expressed in epoch time. |
| `LastUpdatedAt` | timestamp |  | The time of the most recent edit to the `MLModel`. The time is expressed in epoch time. |
| `Name` | string | length 0..1024 | A user-supplied name or description of the `MLModel`. |
| `Status` | [EntityStatus](shapes-1.md#entitystatus) |  | The current status of the `MLModel`. This element can have one of the following values:<br>- `PENDING` - Amazon Machine Learning (Amazon ML) submitted a request to describe a `MLModel`.<br>- `INPROGRESS` - The request is processing.<br>- `FAILED` - The request did not run to completion. The ML model isn't usable.<br>- `COMPLETED` - The request completed successfully.<br>- `DELETED` - The `MLModel` is marked as deleted. It isn't usable. |
| `SizeInBytes` | long |  |  |
| `EndpointInfo` | [RealtimeEndpointInfo](shapes-1.md#realtimeendpointinfo) |  | The current endpoint of the `MLModel` |
| `TrainingParameters` | map<string, string> |  | A list of the training parameters in the `MLModel`. The list is implemented as a map of key-value pairs.<br>The following is the current set of training parameters:<br>- `sgd.maxMLModelSizeInBytes` - The maximum allowed size of the model. Depending on the input data, the size of the model might affect its performance.<br>The value is an integer that ranges from `100000` to `2147483648`. The default value is `33554432`.<br>- `sgd.maxPasses` - The number of times that the training process traverses the observations to build the `MLModel`. The value is an integer that ranges from `1` to `10000`. The default value is `10`.<br>- `sgd.shuffleType` - Whether Amazon ML shuffles the training data. Shuffling data improves a model's ability to find the optimal solution for a variety of data types. The valid values are `auto` and `none`. The default value is `none`. We strongly recommend that you shuffle your data.<br>- `sgd.l1RegularizationAmount` - The coefficient regularization L1 norm. It controls overfitting the data by penalizing large coefficients. This tends to drive coefficients to zero, resulting in a sparse feature set. If you use this parameter, start by specifying a small value, such as `1.0E-08`.<br>The value is a double that ranges from `0` to `MAX_DOUBLE`. The default is to not use L1 normalization. This parameter can't be used when `L2` is specified. Use this parameter sparingly.<br>- `sgd.l2RegularizationAmount` - The coefficient regularization L2 norm. It controls overfitting the data by penalizing large coefficients. This tends to drive coefficients to small, nonzero values. If you use this parameter, start by specifying a small value, such as `1.0E-08`.<br>The value is a double that ranges from `0` to `MAX_DOUBLE`. The default is to not use L2 normalization. This parameter can't be used when `L1` is specified. Use this parameter sparingly. |
| `InputDataLocationS3` | string | length 0..2048; pattern `^s3://([^/]+)(/.*)?$` | The location of the data file or directory in Amazon Simple Storage Service (Amazon S3). |
| `MLModelType` | [MLModelType](shapes-1.md#mlmodeltype) |  | Identifies the `MLModel` category. The following are the available types:<br>- REGRESSION -- Produces a numeric result. For example, "What price should a house be listed at?"<br>- BINARY -- Produces one of two possible results. For example, "Is this an e-commerce website?"<br>- MULTICLASS -- Produces one of several possible results. For example, "Is this a HIGH, LOW or MEDIUM risk trade?" |
| `ScoreThreshold` | float |  | The scoring threshold is used in binary classification `MLModel` models. It marks the boundary between a positive prediction and a negative prediction.<br>Output values greater than or equal to the threshold receive a positive result from the MLModel, such as `true`. Output values less than the threshold receive a negative response from the MLModel, such as `false`. |
| `ScoreThresholdLastUpdatedAt` | timestamp |  | The time of the most recent edit to the `ScoreThreshold`. The time is expressed in epoch time. |
| `LogUri` | string |  | A link to the file that contains logs of the `CreateMLModel` operation. |
| `Message` | string | length 0..10240 | A description of the most recent details about accessing the `MLModel`. |
| `ComputeTime` | long |  | The approximate CPU time in milliseconds that Amazon Machine Learning spent processing the `MLModel`, normalized and scaled on computation resources. `ComputeTime` is only available if the `MLModel` is in the `COMPLETED` state. |
| `FinishedAt` | timestamp |  | The epoch time when Amazon Machine Learning marked the `MLModel` as `COMPLETED` or `FAILED`. `FinishedAt` is only available when the `MLModel` is in the `COMPLETED` or `FAILED` state. |
| `StartedAt` | timestamp |  | The epoch time when Amazon Machine Learning marked the `MLModel` as `INPROGRESS`. `StartedAt` isn't available if the `MLModel` is in the `PENDING` state. |
| `Recipe` | string | length 0..131071 | The recipe to use when training the `MLModel`. The `Recipe` provides detailed information about the observation data to use during training, and manipulations to perform on the observation data during training.<br>Note: This parameter is provided as part of the verbose format. |
| `Schema` | string | length 0..131071 | The schema used by all of the data files referenced by the `DataSource`.<br>Note: This parameter is provided as part of the verbose format. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `Predict`

- Generates a prediction for the observation using the specified `ML Model`.<br>Note: Not all response parameters will be populated. Whether a response parameter is populated depends on the type of model requested.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.Predict`
- CLI: `aws machinelearning predict`
- boto3: `predict` (client `machinelearning`)
- IAM actions: `machinelearning:Predict`

Request (`PredictInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MLModelId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | A unique identifier of the `MLModel`. |
| `Record` | map<string, string> | yes |  |  |
| `PredictEndpoint` | string | yes | length 0..2048; pattern `^https://[a-zA-Z0-9-.]*\.amazon(aws)?\.com[/]?$` |  |

Response (`PredictOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Prediction` | [Prediction](shapes-1.md#prediction) |  |  |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PredictorNotMountedException`](shapes-1.md#predictornotmountedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateBatchPrediction`

- Updates the `BatchPredictionName` of a `BatchPrediction`.<br>You can use the `GetBatchPrediction` operation to view the contents of the updated data element.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.UpdateBatchPrediction`
- CLI: `aws machinelearning update-batch-prediction`
- boto3: `update_batch_prediction` (client `machinelearning`)
- IAM actions: `machinelearning:UpdateBatchPrediction`

Request (`UpdateBatchPredictionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchPredictionId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `BatchPrediction` during creation. |
| `BatchPredictionName` | string | yes | length 0..1024; pattern `\S.*\|^$` | A new user-supplied name or description of the `BatchPrediction`. |

Response (`UpdateBatchPredictionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BatchPredictionId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `BatchPrediction` during creation. This value should be identical to the value of the `BatchPredictionId` in the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateDataSource`

- Updates the `DataSourceName` of a `DataSource`.<br>You can use the `GetDataSource` operation to view the contents of the updated data element.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.UpdateDataSource`
- CLI: `aws machinelearning update-data-source`
- boto3: `update_data_source` (client `machinelearning`)
- IAM actions: `machinelearning:UpdateDataSource`

Request (`UpdateDataSourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `DataSource` during creation. |
| `DataSourceName` | string | yes | length 0..1024; pattern `\S.*\|^$` | A new user-supplied name or description of the `DataSource` that will replace the current description. |

Response (`UpdateDataSourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataSourceId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `DataSource` during creation. This value should be identical to the value of the `DataSourceID` in the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateEvaluation`

- Updates the `EvaluationName` of an `Evaluation`.<br>You can use the `GetEvaluation` operation to view the contents of the updated data element.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.UpdateEvaluation`
- CLI: `aws machinelearning update-evaluation`
- boto3: `update_evaluation` (client `machinelearning`)
- IAM actions: `machinelearning:UpdateEvaluation`

Request (`UpdateEvaluationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `Evaluation` during creation. |
| `EvaluationName` | string | yes | length 0..1024; pattern `\S.*\|^$` | A new user-supplied name or description of the `Evaluation` that will replace the current content. |

Response (`UpdateEvaluationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EvaluationId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `Evaluation` during creation. This value should be identical to the value of the `Evaluation` in the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateMLModel`

- Updates the `MLModelName` and the `ScoreThreshold` of an `MLModel`.<br>You can use the `GetMLModel` operation to view the contents of the updated data element.
- HTTP: `POST /` with `X-Amz-Target: AmazonML_20141212.UpdateMLModel`
- CLI: `aws machinelearning update-ml-model`
- boto3: `update_ml_model` (client `machinelearning`)
- IAM actions: `machinelearning:UpdateMLModel`

Request (`UpdateMLModelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MLModelId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `MLModel` during creation. |
| `MLModelName` | string | no | length 0..1024; pattern `\S.*\|^$` | A user-supplied name or description of the `MLModel`. |
| `ScoreThreshold` | float | no |  | The `ScoreThreshold` used in binary classification `MLModel` that marks the boundary between a positive prediction and a negative prediction.<br>Output values greater than or equal to the `ScoreThreshold` receive a positive result from the `MLModel`, such as `true`. Output values less than the `ScoreThreshold` receive a negative response from the `MLModel`, such as `false`. |

Response (`UpdateMLModelOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MLModelId` | string | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The ID assigned to the `MLModel` during creation. This value should be identical to the value of the `MLModelID` in the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/machine-learning/service/2014-12-12/machine-learning-2014-12-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_machinelearning.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateDataSourceFromRDS`: `machinelearning:CreateDataSourceFromRDS` (linked to https://docs.aws.amazon.com/machine-learning/latest/APIReference/API_CreateDataSourceFromRDS.html) | `DeleteTags`: `machinelearning:DeleteTags` (linked to https://docs.aws.amazon.com/machine-learning/latest/APIReference/API_DeleteTags.html) | `UpdateBatchPrediction`: `machinelearning:UpdateBatchPrediction` (linked to https://docs.aws.amazon.com/machine-learning/latest/APIReference/API_UpdateBatchPrediction.html) | `UpdateDataSource`: `machinelearning:UpdateDataSource` (linked to https://docs.aws.amazon.com/machine-learning/latest/APIReference/API_UpdateDataSource.html) | `UpdateEvaluation`: `machinelearning:UpdateEvaluation` (linked to https://docs.aws.amazon.com/machine-learning/latest/APIReference/API_UpdateEvaluation.html) | `UpdateMLModel`: `machinelearning:UpdateMLModel` (linked to https://docs.aws.amazon.com/machine-learning/latest/APIReference/API_UpdateMLModel.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/machinelearning/2014-12-12/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/machinelearning/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

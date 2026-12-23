---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/neptunedata/service/2023-08-01/neptunedata-2023-08-01.json
---

# Amazon NeptuneData operations (neptunedata)

## Signature / Usage

Operations of `neptunedata` (sdkId `neptunedata`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelGremlinQuery`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /gremlin/status/{queryId} HTTP/1.1
```

## Options / Props

### `CancelGremlinQuery`

- Cancels a Gremlin query. See [Gremlin query cancellation](https://docs.aws.amazon.com/neptune/latest/userguide/gremlin-api-status-cancel.html) for more information.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:CancelQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#cancelquery) IAM action in that cluster.
- HTTP: `DELETE /gremlin/status/{queryId}` (success 200)
- CLI: `aws neptunedata cancel-gremlin-query`
- boto3: `cancel_gremlin_query` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:CancelQuery`
- Idempotent

Request (`CancelGremlinQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `queryId` | string | uri | yes |  | The unique identifier that identifies the query to be canceled. |

Response (`CancelGremlinQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The status of the cancelation |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FailureByQueryException`](shapes-1.md#failurebyqueryexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`ParsingException`](shapes-1.md#parsingexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TimeLimitExceededException`](shapes-1.md#timelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CancelIndexRebuild`

- Cancels an in-progress index rebuild operation.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:CancelIndexRebuild](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#cancelindexrebuild) IAM action in that cluster.
- HTTP: `POST /storage/indexes/rebuilds/{rebuildId}/cancel` (success 200)
- CLI: `aws neptunedata cancel-index-rebuild`
- boto3: `cancel_index_rebuild` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:CancelIndexRebuild`
- Idempotent

Request (`CancelIndexRebuildInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `rebuildId` | string | uri | yes |  | The unique identifier of the index rebuild job to cancel. |

Response (`CancelIndexRebuildOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [RebuildStatus](shapes-1.md#rebuildstatus) | body |  | The status of the cancellation request. |
| `concurrency` | integer | body | range 1.. | The concurrency of the rebuild being cancelled, echoed from the original `StartIndexRebuild` request. |
| `writeBufferSize` | [WriteBufferSize](shapes-1.md#writebuffersize) | body |  | The `WriteBufferSize` of the rebuild being cancelled, echoed from the original `StartIndexRebuild` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`CancelledByMaintenanceException`](shapes-1.md#cancelledbymaintenanceexception), [`CancelledByUserException`](shapes-1.md#cancelledbyuserexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`ServerShutdownException`](shapes-1.md#servershutdownexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelLoaderJob`

- Cancels a specified load job. This is an HTTP `DELETE` request. See [Neptune Loader Get-Status API](https://docs.aws.amazon.com/neptune/latest/userguide/load-api-reference-status.htm) for more information.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:CancelLoaderJob](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#cancelloaderjob) IAM action in that cluster..
- HTTP: `DELETE /loader/{loadId}` (success 200)
- CLI: `aws neptunedata cancel-loader-job`
- boto3: `cancel_loader_job` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:CancelLoaderJob`
- Idempotent

Request (`CancelLoaderJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `loadId` | string | uri | yes |  | The ID of the load job to be deleted. |

Response (`CancelLoaderJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The cancellation status. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`BulkLoadIdNotFoundException`](shapes-1.md#bulkloadidnotfoundexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LoadUrlAccessDeniedException`](shapes-1.md#loadurlaccessdeniedexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CancelMLDataProcessingJob`

- Cancels a Neptune ML data processing job. See [The `dataprocessing` command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-dataprocessing.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:CancelMLDataProcessingJob](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#cancelmldataprocessingjob) IAM action in that cluster.
- HTTP: `DELETE /ml/dataprocessing/{id}` (success 200)
- CLI: `aws neptunedata cancel-ml-data-processing-job`
- boto3: `cancel_ml_data_processing_job` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:CancelMLDataProcessingJob`
- Idempotent

Request (`CancelMLDataProcessingJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier of the data-processing job. |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |
| `clean` | boolean | query `clean` | no |  | If set to `TRUE`, this flag specifies that all Neptune ML S3 artifacts should be deleted when the job is stopped. The default is `FALSE`. |

Response (`CancelMLDataProcessingJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The status of the cancellation request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CancelMLModelTrainingJob`

- Cancels a Neptune ML model training job. See [Model training using the `modeltraining` command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-modeltraining.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:CancelMLModelTrainingJob](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#cancelmlmodeltrainingjob) IAM action in that cluster.
- HTTP: `DELETE /ml/modeltraining/{id}` (success 200)
- CLI: `aws neptunedata cancel-ml-model-training-job`
- boto3: `cancel_ml_model_training_job` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:CancelMLModelTrainingJob`
- Idempotent

Request (`CancelMLModelTrainingJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier of the model-training job to be canceled. |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |
| `clean` | boolean | query `clean` | no |  | If set to `TRUE`, this flag specifies that all Amazon S3 artifacts should be deleted when the job is stopped. The default is `FALSE`. |

Response (`CancelMLModelTrainingJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The status of the cancellation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CancelMLModelTransformJob`

- Cancels a specified model transform job. See [Use a trained model to generate new model artifacts](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-model-transform.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:CancelMLModelTransformJob](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#cancelmlmodeltransformjob) IAM action in that cluster.
- HTTP: `DELETE /ml/modeltransform/{id}` (success 200)
- CLI: `aws neptunedata cancel-ml-model-transform-job`
- boto3: `cancel_ml_model_transform_job` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:CancelMLModelTransformJob`
- Idempotent

Request (`CancelMLModelTransformJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique ID of the model transform job to be canceled. |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |
| `clean` | boolean | query `clean` | no |  | If this flag is set to `TRUE`, all Neptune ML S3 artifacts should be deleted when the job is stopped. The default is `FALSE`. |

Response (`CancelMLModelTransformJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | the status of the cancelation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CancelOpenCypherQuery`

- Cancels a specified openCypher query. See [Neptune openCypher status endpoint](https://docs.aws.amazon.com/neptune/latest/userguide/access-graph-opencypher-status.html) for more information.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:CancelQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#cancelquery) IAM action in that cluster.
- HTTP: `DELETE /opencypher/status/{queryId}` (success 200)
- CLI: `aws neptunedata cancel-open-cypher-query`
- boto3: `cancel_open_cypher_query` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:CancelQuery`
- Idempotent

Request (`CancelOpenCypherQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `queryId` | string | uri | yes |  | The unique ID of the openCypher query to cancel. |
| `silent` | boolean | query `silent` | no |  | If set to `TRUE`, causes the cancelation of the openCypher query to happen silently. |

Response (`CancelOpenCypherQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The cancellation status of the openCypher query. |
| `payload` | boolean | body |  | The cancelation payload for the openCypher query. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FailureByQueryException`](shapes-1.md#failurebyqueryexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNumericDataException`](shapes-1.md#invalidnumericdataexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`ParsingException`](shapes-1.md#parsingexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TimeLimitExceededException`](shapes-1.md#timelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CreateMLEndpoint`

- Creates a new Neptune ML inference endpoint that lets you query one specific model that the model-training process constructed. See [Managing inference endpoints using the endpoints command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-endpoints.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:CreateMLEndpoint](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#createmlendpoint) IAM action in that cluster.
- HTTP: `POST /ml/endpoints` (success 200)
- CLI: `aws neptunedata create-ml-endpoint`
- boto3: `create_ml_endpoint` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:CreateMLEndpoint`

Request (`CreateMLEndpointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | body | no |  | A unique identifier for the new inference endpoint. The default is an autogenerated timestamped name. |
| `mlModelTrainingJobId` | string | body | no |  | The job Id of the completed model-training job that has created the model that the inference endpoint will point to. You must supply either the `mlModelTrainingJobId` or the `mlModelTransformJobId`. |
| `mlModelTransformJobId` | string | body | no |  | The job Id of the completed model-transform job. You must supply either the `mlModelTrainingJobId` or the `mlModelTransformJobId`. |
| `update` | boolean | body | no |  | If set to `true`, `update` indicates that this is an update request. The default is `false`. You must supply either the `mlModelTrainingJobId` or the `mlModelTransformJobId`. |
| `neptuneIamRoleArn` | string | body | no |  | The ARN of an IAM role providing Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will be thrown. |
| `modelName` | string | body | no |  | Model type for training. By default the Neptune ML model is automatically based on the `modelType` used in data processing, but you can specify a different model type here. The default is `rgcn` for heterogeneous graphs and `kge` for knowledge graphs. The only valid value for heterogeneous graphs is `rgcn`. Valid values for knowledge graphs are: `kge`, `transe`, `distmult`, and `rotate`. |
| `instanceType` | string | body | no |  | The type of Neptune ML instance to use for online servicing. The default is `ml.m5.xlarge`. Choosing the ML instance for an inference endpoint depends on the task type, the graph size, and your budget. |
| `instanceCount` | integer | body | no |  | The minimum number of Amazon EC2 instances to deploy to an endpoint for prediction. The default is 1 |
| `volumeEncryptionKMSKey` | string | body | no |  | The Amazon Key Management Service (Amazon KMS) key that SageMaker uses to encrypt data on the storage volume attached to the ML compute instances that run the training job. The default is None. |

Response (`CreateMLEndpointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The unique ID of the new inference endpoint. |
| `arn` | string | body |  | The ARN for the new inference endpoint. |
| `creationTimeInMillis` | long | body |  | The endpoint creation time, in milliseconds. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteMLEndpoint`

- Cancels the creation of a Neptune ML inference endpoint. See [Managing inference endpoints using the endpoints command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-endpoints.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:DeleteMLEndpoint](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#deletemlendpoint) IAM action in that cluster.
- HTTP: `DELETE /ml/endpoints/{id}` (success 200)
- CLI: `aws neptunedata delete-ml-endpoint`
- boto3: `delete_ml_endpoint` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:DeleteMLEndpoint`
- Idempotent

Request (`DeleteMLEndpointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier of the inference endpoint. |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role providing Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will be thrown. |
| `clean` | boolean | query `clean` | no |  | If this flag is set to `TRUE`, all Neptune ML S3 artifacts should be deleted when the job is stopped. The default is `FALSE`. |

Response (`DeleteMLEndpointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The status of the cancellation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeletePropertygraphStatistics`

- Deletes statistics for Gremlin and openCypher (property graph) data.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:DeleteStatistics](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#deletestatistics) IAM action in that cluster.
- HTTP: `DELETE /propertygraph/statistics`
- CLI: `aws neptunedata delete-propertygraph-statistics`
- boto3: `delete_propertygraph_statistics` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:DeleteStatistics`
- Idempotent

Request: none

Response (`DeletePropertygraphStatisticsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | integer | status code |  | The HTTP response code: 200 if the delete was successful, or 204 if there were no statistics to delete. |
| `status` | string | body |  | The cancel status. |
| `payload` | [DeleteStatisticsValueMap](shapes-1.md#deletestatisticsvaluemap) | body |  | The deletion payload. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`StatisticsNotAvailableException`](shapes-1.md#statisticsnotavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteSparqlStatistics`

- Deletes SPARQL statistics<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:DeleteStatistics](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#deletestatistics) IAM action in that cluster.
- HTTP: `DELETE /sparql/statistics`
- CLI: `aws neptunedata delete-sparql-statistics`
- boto3: `delete_sparql_statistics` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:DeleteStatistics`
- Idempotent

Request: none

Response (`DeleteSparqlStatisticsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | integer | status code |  | The HTTP response code: 200 if the delete was successful, or 204 if there were no statistics to delete. |
| `status` | string | body |  | The cancel status. |
| `payload` | [DeleteStatisticsValueMap](shapes-1.md#deletestatisticsvaluemap) | body |  | The deletion payload. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`StatisticsNotAvailableException`](shapes-1.md#statisticsnotavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ExecuteFastReset`

- The fast reset REST API lets you reset a Neptune graph quicky and easily, removing all of its data.<br>Neptune fast reset is a two-step process. First you call `ExecuteFastReset` with `action` set to `initiateDatabaseReset`. This returns a UUID token which you then include when calling `ExecuteFastReset` again with `action` set to `performDatabaseReset`. See [Empty an Amazon Neptune DB cluster using the fast reset API](https://docs.aws.amazon.com/neptune/latest/userguide/manage-console-fast-reset.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ResetDatabase](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#resetdatabase) IAM action in that cluster.
- HTTP: `POST /system` (success 200)
- CLI: `aws neptunedata execute-fast-reset`
- boto3: `execute_fast_reset` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ResetDatabase`
- Idempotent

Request (`ExecuteFastResetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `action` | [Action](shapes-1.md#action) | body | yes |  | The fast reset action. One of the following values:<br>- `initiateDatabaseReset` - This action generates a unique token needed to actually perform the fast reset.<br>- `performDatabaseReset` - This action uses the token generated by the `initiateDatabaseReset` action to actually perform the fast reset. |
| `token` | string | body | no |  | The fast-reset token to initiate the reset. |

Response (`ExecuteFastResetOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The `status` is only returned for the `performDatabaseReset` action, and indicates whether or not the fast reset rquest is accepted. |
| `payload` | [FastResetToken](shapes-1.md#fastresettoken) | body |  | The `payload` is only returned by the `initiateDatabaseReset` action, and contains the unique token to use with the `performDatabaseReset` action to make the reset occur. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`ServerShutdownException`](shapes-1.md#servershutdownexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ExecuteGremlinExplainQuery`

- Executes a Gremlin Explain query.<br>Amazon Neptune has added a Gremlin feature named `explain` that provides is a self-service tool for understanding the execution approach being taken by the Neptune engine for the query. You invoke it by adding an `explain` parameter to an HTTP call that submits a Gremlin query.<br>The explain feature provides information about the logical structure of query execution plans. You can use this information to identify potential evaluation and execution bottlenecks and to tune your query, as explained in [Tuning Gremlin queries](https://docs.aws.amazon.com/neptune/latest/userguide/gremlin-traversal-tuning.html). You can also use query hints to improve query execution plans.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows one of the following IAM actions in that cluster, depending on the query:<br>- [neptune-db:ReadDataViaQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#readdataviaquery)<br>- [neptune-db:WriteDataViaQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#writedataviaquery)<br>- [neptune-db:DeleteDataViaQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#deletedataviaquery)<br>Note that the [neptune-db:QueryLanguage:Gremlin](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys) IAM condition key can be used in the policy document to restrict the use of Gremlin queries (see [Condition keys available in Neptune IAM data-access policy statements](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html)).
- HTTP: `POST /gremlin/explain` (success 200)
- CLI: `aws neptunedata execute-gremlin-explain-query`
- boto3: `execute_gremlin_explain_query` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ReadDataViaQuery`, `neptune-db:WriteDataViaQuery`, `neptune-db:DeleteDataViaQuery`

Request (`ExecuteGremlinExplainQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gremlinQuery` | string | body | yes |  | The Gremlin explain query string. |

Response (`ExecuteGremlinExplainQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `output` | blob | payload |  | A text blob containing the Gremlin explain result, as described in [Tuning Gremlin queries](https://docs.aws.amazon.com/neptune/latest/userguide/gremlin-traversal-tuning.html). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`CancelledByMaintenanceException`](shapes-1.md#cancelledbymaintenanceexception), [`CancelledByUserException`](shapes-1.md#cancelledbyuserexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FailureByQueryException`](shapes-1.md#failurebyqueryexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedQueryException`](shapes-1.md#malformedqueryexception), [`MemoryLimitExceededException`](shapes-1.md#memorylimitexceededexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`ParsingException`](shapes-1.md#parsingexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`QueryLimitExceededException`](shapes-1.md#querylimitexceededexception), [`QueryLimitException`](shapes-1.md#querylimitexception), [`QueryTooLargeException`](shapes-1.md#querytoolargeexception), [`TimeLimitExceededException`](shapes-1.md#timelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ExecuteGremlinProfileQuery`

- Executes a Gremlin Profile query, which runs a specified traversal, collects various metrics about the run, and produces a profile report as output. See [Gremlin profile API in Neptune](https://docs.aws.amazon.com/neptune/latest/userguide/gremlin-profile-api.html) for details.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ReadDataViaQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#readdataviaquery) IAM action in that cluster.<br>Note that the [neptune-db:QueryLanguage:Gremlin](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys) IAM condition key can be used in the policy document to restrict the use of Gremlin queries (see [Condition keys available in Neptune IAM data-access policy statements](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html)).
- HTTP: `POST /gremlin/profile` (success 200)
- CLI: `aws neptunedata execute-gremlin-profile-query`
- boto3: `execute_gremlin_profile_query` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ReadDataViaQuery`

Request (`ExecuteGremlinProfileQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gremlinQuery` | string | body | yes |  | The Gremlin query string to profile. |
| `results` | boolean | body | no |  | If this flag is set to `TRUE`, the query results are gathered and displayed as part of the profile report. If `FALSE`, only the result count is displayed. |
| `chop` | integer | body | no |  | If non-zero, causes the results string to be truncated at that number of characters. If set to zero, the string contains all the results. |
| `serializer` | string | body | no |  | If non-null, the gathered results are returned in a serialized response message in the format specified by this parameter. See [Gremlin profile API in Neptune](https://docs.aws.amazon.com/neptune/latest/userguide/gremlin-profile-api.html) for more information. |
| `indexOps` | boolean | body | no |  | If this flag is set to `TRUE`, the results include a detailed report of all index operations that took place during query execution and serialization. |

Response (`ExecuteGremlinProfileQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `output` | blob | payload |  | A text blob containing the Gremlin Profile result. See [Gremlin profile API in Neptune](https://docs.aws.amazon.com/neptune/latest/userguide/gremlin-profile-api.html) for details. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`CancelledByMaintenanceException`](shapes-1.md#cancelledbymaintenanceexception), [`CancelledByUserException`](shapes-1.md#cancelledbyuserexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FailureByQueryException`](shapes-1.md#failurebyqueryexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedQueryException`](shapes-1.md#malformedqueryexception), [`MemoryLimitExceededException`](shapes-1.md#memorylimitexceededexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`ParsingException`](shapes-1.md#parsingexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`QueryLimitExceededException`](shapes-1.md#querylimitexceededexception), [`QueryLimitException`](shapes-1.md#querylimitexception), [`QueryTooLargeException`](shapes-1.md#querytoolargeexception), [`TimeLimitExceededException`](shapes-1.md#timelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ExecuteGremlinQuery`

- This commands executes a Gremlin query. Amazon Neptune is compatible with Apache TinkerPop3 and Gremlin, so you can use the Gremlin traversal language to query the graph, as described under [The Graph](https://tinkerpop.apache.org/docs/current/reference/#graph) in the Apache TinkerPop3 documentation. More details can also be found in [Accessing a Neptune graph with Gremlin](https://docs.aws.amazon.com/neptune/latest/userguide/access-graph-gremlin.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that enables one of the following IAM actions in that cluster, depending on the query:<br>- [neptune-db:ReadDataViaQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#readdataviaquery)<br>- [neptune-db:WriteDataViaQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#writedataviaquery)<br>- [neptune-db:DeleteDataViaQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#deletedataviaquery)<br>Note that the [neptune-db:QueryLanguage:Gremlin](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys) IAM condition key can be used in the policy document to restrict the use of Gremlin queries (see [Condition keys available in Neptune IAM data-access policy statements](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html)).
- HTTP: `POST /gremlin` (success 200)
- CLI: `aws neptunedata execute-gremlin-query`
- boto3: `execute_gremlin_query` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ReadDataViaQuery`, `neptune-db:WriteDataViaQuery`, `neptune-db:DeleteDataViaQuery`

Request (`ExecuteGremlinQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gremlinQuery` | string | body | yes |  | Using this API, you can run Gremlin queries in string format much as you can using the HTTP endpoint. The interface is compatible with whatever Gremlin version your DB cluster is using (see the [Tinkerpop client section](https://docs.aws.amazon.com/neptune/latest/userguide/access-graph-gremlin-client.html#best-practices-gremlin-java-latest) to determine which Gremlin releases your engine version supports). |
| `serializer` | string | header `accept` | no |  | If non-null, the query results are returned in a serialized response message in the format specified by this parameter. See the [GraphSON](https://tinkerpop.apache.org/docs/current/reference/#\_graphson) section in the TinkerPop documentation for a list of the formats that are currently supported. |

Response (`ExecuteGremlinQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body |  | The unique identifier of the Gremlin query. |
| `status` | [GremlinQueryStatusAttributes](shapes-1.md#gremlinquerystatusattributes) | body |  | The status of the Gremlin query. |
| `result` | document | body |  | The Gremlin query output from the server. |
| `meta` | document | body |  | Metadata about the Gremlin query. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`CancelledByMaintenanceException`](shapes-1.md#cancelledbymaintenanceexception), [`CancelledByUserException`](shapes-1.md#cancelledbyuserexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FailureByQueryException`](shapes-1.md#failurebyqueryexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedQueryException`](shapes-1.md#malformedqueryexception), [`MemoryLimitExceededException`](shapes-1.md#memorylimitexceededexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`ParsingException`](shapes-1.md#parsingexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`QueryLimitExceededException`](shapes-1.md#querylimitexceededexception), [`QueryLimitException`](shapes-1.md#querylimitexception), [`QueryTooLargeException`](shapes-1.md#querytoolargeexception), [`TimeLimitExceededException`](shapes-1.md#timelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ExecuteOpenCypherExplainQuery`

- Executes an openCypher `explain` request. See [The openCypher explain feature](https://docs.aws.amazon.com/neptune/latest/userguide/access-graph-opencypher-explain.html) for more information.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ReadDataViaQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#readdataviaquery) IAM action in that cluster.<br>Note that the [neptune-db:QueryLanguage:OpenCypher](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys) IAM condition key can be used in the policy document to restrict the use of openCypher queries (see [Condition keys available in Neptune IAM data-access policy statements](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html)).
- HTTP: `POST /opencypher/explain` (success 200)
- CLI: `aws neptunedata execute-open-cypher-explain-query`
- boto3: `execute_open_cypher_explain_query` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ReadDataViaQuery`
- Read-only

Request (`ExecuteOpenCypherExplainQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `openCypherQuery` | string | body | yes |  | The openCypher query string. |
| `parameters` | string | body | no |  | The openCypher query parameters. |
| `explainMode` | [OpenCypherExplainMode](shapes-1.md#opencypherexplainmode) | body | yes |  | The openCypher `explain` mode. Can be one of: `static`, `dynamic`, or `details`. |

Response (`ExecuteOpenCypherExplainQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `results` | blob | payload |  | A text blob containing the openCypher `explain` results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`CancelledByMaintenanceException`](shapes-1.md#cancelledbymaintenanceexception), [`CancelledByUserException`](shapes-1.md#cancelledbyuserexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FailureByQueryException`](shapes-1.md#failurebyqueryexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNumericDataException`](shapes-1.md#invalidnumericdataexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedQueryException`](shapes-1.md#malformedqueryexception), [`MemoryLimitExceededException`](shapes-1.md#memorylimitexceededexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`ParsingException`](shapes-1.md#parsingexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`QueryLimitExceededException`](shapes-1.md#querylimitexceededexception), [`QueryLimitException`](shapes-1.md#querylimitexception), [`QueryTooLargeException`](shapes-1.md#querytoolargeexception), [`TimeLimitExceededException`](shapes-1.md#timelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ExecuteOpenCypherQuery`

- Executes an openCypher query. See [Accessing the Neptune Graph with openCypher](https://docs.aws.amazon.com/neptune/latest/userguide/access-graph-opencypher.html) for more information.<br>Neptune supports building graph applications using openCypher, which is currently one of the most popular query languages among developers working with graph databases. Developers, business analysts, and data scientists like openCypher's declarative, SQL-inspired syntax because it provides a familiar structure in which to querying property graphs.<br>The openCypher language was originally developed by Neo4j, then open-sourced in 2015 and contributed to the [openCypher project](https://opencypher.org/) under an Apache 2 open-source license.<br>Note that when invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows one of the following IAM actions in that cluster, depending on the query:<br>- [neptune-db:ReadDataViaQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#readdataviaquery)<br>- [neptune-db:WriteDataViaQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#writedataviaquery)<br>- [neptune-db:DeleteDataViaQuery](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#deletedataviaquery)<br>Note also that the [neptune-db:QueryLanguage:OpenCypher](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys) IAM condition key can be used in the policy document to restrict the use of openCypher queries (see [Condition keys available in Neptune IAM data-access policy statements](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html)).
- HTTP: `POST /opencypher` (success 200)
- CLI: `aws neptunedata execute-open-cypher-query`
- boto3: `execute_open_cypher_query` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ReadDataViaQuery`, `neptune-db:WriteDataViaQuery`, `neptune-db:DeleteDataViaQuery`

Request (`ExecuteOpenCypherQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `openCypherQuery` | string | body | yes |  | The openCypher query string to be executed. |
| `parameters` | string | body | no |  | The openCypher query parameters for query execution. See [Examples of openCypher parameterized queries](https://docs.aws.amazon.com/neptune/latest/userguide/opencypher-parameterized-queries.html) for more information. |

Response (`ExecuteOpenCypherQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `results` | document | body |  | The openCypherquery results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`CancelledByMaintenanceException`](shapes-1.md#cancelledbymaintenanceexception), [`CancelledByUserException`](shapes-1.md#cancelledbyuserexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FailureByQueryException`](shapes-1.md#failurebyqueryexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNumericDataException`](shapes-1.md#invalidnumericdataexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedQueryException`](shapes-1.md#malformedqueryexception), [`MemoryLimitExceededException`](shapes-1.md#memorylimitexceededexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`ParsingException`](shapes-1.md#parsingexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`QueryLimitExceededException`](shapes-1.md#querylimitexceededexception), [`QueryLimitException`](shapes-1.md#querylimitexception), [`QueryTooLargeException`](shapes-1.md#querytoolargeexception), [`TimeLimitExceededException`](shapes-1.md#timelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetEngineStatus`

- Retrieves the status of the graph database on the host.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetEngineStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getenginestatus) IAM action in that cluster.
- HTTP: `GET /status` (success 200)
- CLI: `aws neptunedata get-engine-status`
- boto3: `get_engine_status` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetEngineStatus`
- Read-only

Request: none

Response (`GetEngineStatusOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | Set to `healthy` if the instance is not experiencing problems. If the instance is recovering from a crash or from being rebooted and there are active transactions running from the latest server shutdown, status is set to `recovery`. |
| `startTime` | string | body |  | Set to the UTC time at which the current server process started. |
| `dbEngineVersion` | string | body |  | Set to the Neptune engine version running on your DB cluster. If this engine version has been manually patched since it was released, the version number is prefixed by `Patch-`. |
| `role` | string | body |  | Set to `reader` if the instance is a read-replica, or to `writer` if the instance is the primary instance. |
| `dfeQueryEngine` | string | body |  | Set to `enabled` if the DFE engine is fully enabled, or to `viaQueryHint` (the default) if the DFE engine is only used with queries that have the `useDFE` query hint set to `true`. |
| `gremlin` | [QueryLanguageVersion](shapes-1.md#querylanguageversion) | body |  | Contains information about the Gremlin query language available on your cluster. Specifically, it contains a version field that specifies the current TinkerPop version being used by the engine. |
| `sparql` | [QueryLanguageVersion](shapes-1.md#querylanguageversion) | body |  | Contains information about the SPARQL query language available on your cluster. Specifically, it contains a version field that specifies the current SPARQL version being used by the engine. |
| `opencypher` | [QueryLanguageVersion](shapes-1.md#querylanguageversion) | body |  | Contains information about the openCypher query language available on your cluster. Specifically, it contains a version field that specifies the current operCypher version being used by the engine. |
| `labMode` | map<string, string> | body |  | Contains Lab Mode settings being used by the engine. |
| `rollingBackTrxCount` | integer | body |  | If there are transactions being rolled back, this field is set to the number of such transactions. If there are none, the field doesn't appear at all. |
| `rollingBackTrxEarliestStartTime` | string | body |  | Set to the start time of the earliest transaction being rolled back. If no transactions are being rolled back, the field doesn't appear at all. |
| `features` | map<string, document> | body |  | Contains status information about the features enabled on your DB cluster. |
| `settings` | map<string, string> | body |  | Contains information about the current settings on your DB cluster. For example, contains the current cluster query timeout setting (`clusterQueryTimeoutInMs`). |

Errors: [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetGremlinQueryStatus`

- Gets the status of a specified Gremlin query.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetQueryStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getquerystatus) IAM action in that cluster.<br>Note that the [neptune-db:QueryLanguage:Gremlin](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys) IAM condition key can be used in the policy document to restrict the use of Gremlin queries (see [Condition keys available in Neptune IAM data-access policy statements](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html)).
- HTTP: `GET /gremlin/status/{queryId}` (success 200)
- CLI: `aws neptunedata get-gremlin-query-status`
- boto3: `get_gremlin_query_status` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetQueryStatus`
- Read-only

Request (`GetGremlinQueryStatusInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `queryId` | string | uri | yes |  | The unique identifier that identifies the Gremlin query. |

Response (`GetGremlinQueryStatusOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | body |  | The ID of the query for which status is being returned. |
| `queryString` | string | body |  | The Gremlin query string. |
| `queryEvalStats` | [QueryEvalStats](shapes-1.md#queryevalstats) | body |  | The evaluation status of the Gremlin query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FailureByQueryException`](shapes-1.md#failurebyqueryexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`ParsingException`](shapes-1.md#parsingexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`TimeLimitExceededException`](shapes-1.md#timelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetIndexRebuildStatus`

- Retrieves the status of an index rebuild operation.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetIndexRebuildStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getindexrebuildstatus) IAM action in that cluster.
- HTTP: `GET /storage/indexes/rebuilds/{rebuildId}` (success 200)
- CLI: `aws neptunedata get-index-rebuild-status`
- boto3: `get_index_rebuild_status` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetIndexRebuildStatus`
- Read-only

Request (`GetIndexRebuildStatusInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `rebuildId` | string | uri | yes |  | The unique identifier of the index rebuild job returned by the StartIndexRebuild operation. |

Response (`GetIndexRebuildStatusOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [RebuildStatus](shapes-1.md#rebuildstatus) | body |  | The current status of the rebuild operation. See `RebuildStatus` for possible values: `PREPARING`, `REBUILDING`, `COMPLETED`, `FAILED`, `CANCELLING` or `CANCELLED`. |
| `scope` | [Scope](shapes-1.md#scope) | body |  | The scope of the rebuild operation. See `Scope` for possible values: `ALL`, `QUADS`, or `DICTIONARIES`. |
| `concurrency` | integer | body | range 1.. | The concurrency in effect for this rebuild, as echoed from the original `StartIndexRebuild` request. |
| `writeBufferSize` | [WriteBufferSize](shapes-1.md#writebuffersize) | body |  | The `WriteBufferSize` in effect for this rebuild, as echoed from the original `StartIndexRebuild` request. |
| `startTime` | timestamp | body |  | The ISO-8601 timestamp indicating when the index rebuild operation started. |
| `progressPercentage` | integer | body |  | The percentage of the index rebuild operation that has been completed, expressed as an integer from 0 to 100. |
| `estimatedEndTime` | timestamp | body |  | The estimated ISO-8601 timestamp for when the index rebuild operation will complete. The estimate may change as the operation progresses. |
| `endTime` | timestamp | body |  | The ISO-8601 timestamp indicating when the index rebuild operation completed. This field is only present when the operation has completed (status is `COMPLETED`, `FAILED`, or `CANCELLED`). |
| `failureReason` | string | body |  | The reason for the failure, if the rebuild operation failed. This field is only populated when the status is `FAILED`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetLoaderJobStatus`

- Gets status information about a specified load job. Neptune keeps track of the most recent 1,024 bulk load jobs, and stores the last 10,000 error details per job.<br>See [Neptune Loader Get-Status API](https://docs.aws.amazon.com/neptune/latest/userguide/load-api-reference-status.htm) for more information.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetLoaderJobStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getloaderjobstatus) IAM action in that cluster..
- HTTP: `GET /loader/{loadId}` (success 200)
- CLI: `aws neptunedata get-loader-job-status`
- boto3: `get_loader_job_status` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetLoaderJobStatus`
- Read-only

Request (`GetLoaderJobStatusInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `loadId` | string | uri | yes |  | The load ID of the load job to get the status of. |
| `details` | boolean | query `details` | no |  | Flag indicating whether or not to include details beyond the overall status (`TRUE` or `FALSE`; the default is `FALSE`). |
| `errors` | boolean | query `errors` | no |  | Flag indicating whether or not to include a list of errors encountered (`TRUE` or `FALSE`; the default is `FALSE`).<br>The list of errors is paged. The `page` and `errorsPerPage` parameters allow you to page through all the errors. |
| `page` | integer | query `page` | no | range 1.. | The error page number (a positive integer; the default is `1`). Only valid when the `errors` parameter is set to `TRUE`. |
| `errorsPerPage` | integer | query `errorsPerPage` | no | range 1.. | The number of errors returned in each page (a positive integer; the default is `10`). Only valid when the `errors` parameter set to `TRUE`. |

Response (`GetLoaderJobStatusOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The HTTP response code for the request. |
| `payload` | document | body |  | Status information about the load job, in a layout that could look like this: |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`BulkLoadIdNotFoundException`](shapes-1.md#bulkloadidnotfoundexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LoadUrlAccessDeniedException`](shapes-1.md#loadurlaccessdeniedexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetMLDataProcessingJob`

- Retrieves information about a specified data processing job. See [The `dataprocessing` command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-dataprocessing.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetMLDataProcessingJobStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getmldataprocessingjobstatus) IAM action in that cluster.
- HTTP: `GET /ml/dataprocessing/{id}` (success 200)
- CLI: `aws neptunedata get-ml-data-processing-job`
- boto3: `get_ml_data_processing_job` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetMLDataProcessingJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier of the data-processing job to be retrieved. |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |

Response (`GetMLDataProcessingJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | Status of the data processing job. |
| `id` | string | body |  | The unique identifier of this data-processing job. |
| `processingJob` | [MlResourceDefinition](shapes-1.md#mlresourcedefinition) | body |  | Definition of the data processing job. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetMLEndpoint`

- Retrieves details about an inference endpoint. See [Managing inference endpoints using the endpoints command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-endpoints.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetMLEndpointStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getmlendpointstatus) IAM action in that cluster.
- HTTP: `GET /ml/endpoints/{id}` (success 200)
- CLI: `aws neptunedata get-ml-endpoint`
- boto3: `get_ml_endpoint` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetMLEndpointStatus`
- Read-only

Request (`GetMLEndpointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier of the inference endpoint. |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |

Response (`GetMLEndpointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The status of the inference endpoint. |
| `id` | string | body |  | The unique identifier of the inference endpoint. |
| `endpoint` | [MlResourceDefinition](shapes-1.md#mlresourcedefinition) | body |  | The endpoint definition. |
| `endpointConfig` | [MlConfigDefinition](shapes-1.md#mlconfigdefinition) | body |  | The endpoint configuration |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetMLModelTrainingJob`

- Retrieves information about a Neptune ML model training job. See [Model training using the `modeltraining` command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-modeltraining.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetMLModelTrainingJobStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getmlmodeltrainingjobstatus) IAM action in that cluster.
- HTTP: `GET /ml/modeltraining/{id}` (success 200)
- CLI: `aws neptunedata get-ml-model-training-job`
- boto3: `get_ml_model_training_job` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetMLModelTrainingJobStatus`
- Read-only

Request (`GetMLModelTrainingJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier of the model-training job to retrieve. |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |

Response (`GetMLModelTrainingJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The status of the model training job. |
| `id` | string | body |  | The unique identifier of this model-training job. |
| `processingJob` | [MlResourceDefinition](shapes-1.md#mlresourcedefinition) | body |  | The data processing job. |
| `hpoJob` | [MlResourceDefinition](shapes-1.md#mlresourcedefinition) | body |  | The HPO job. |
| `modelTransformJob` | [MlResourceDefinition](shapes-1.md#mlresourcedefinition) | body |  | The model transform job. |
| `mlModels` | list<[MlConfigDefinition](shapes-1.md#mlconfigdefinition)> | body |  | A list of the configurations of the ML models being used. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetMLModelTransformJob`

- Gets information about a specified model transform job. See [Use a trained model to generate new model artifacts](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-model-transform.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetMLModelTransformJobStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getmlmodeltransformjobstatus) IAM action in that cluster.
- HTTP: `GET /ml/modeltransform/{id}` (success 200)
- CLI: `aws neptunedata get-ml-model-transform-job`
- boto3: `get_ml_model_transform_job` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetMLModelTransformJobStatus`
- Read-only

Request (`GetMLModelTransformJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier of the model-transform job to be reetrieved. |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |

Response (`GetMLModelTransformJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The status of the model-transform job. |
| `id` | string | body |  | The unique identifier of the model-transform job to be retrieved. |
| `baseProcessingJob` | [MlResourceDefinition](shapes-1.md#mlresourcedefinition) | body |  | The base data processing job. |
| `remoteModelTransformJob` | [MlResourceDefinition](shapes-1.md#mlresourcedefinition) | body |  | The remote model transform job. |
| `models` | list<[MlConfigDefinition](shapes-1.md#mlconfigdefinition)> | body |  | A list of the configuration information for the models being used. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetOpenCypherQueryStatus`

- Retrieves the status of a specified openCypher query.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetQueryStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getquerystatus) IAM action in that cluster.<br>Note that the [neptune-db:QueryLanguage:OpenCypher](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys) IAM condition key can be used in the policy document to restrict the use of openCypher queries (see [Condition keys available in Neptune IAM data-access policy statements](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html)).
- HTTP: `GET /opencypher/status/{queryId}` (success 200)
- CLI: `aws neptunedata get-open-cypher-query-status`
- boto3: `get_open_cypher_query_status` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetQueryStatus`
- Read-only

Request (`GetOpenCypherQueryStatusInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `queryId` | string | uri | yes |  | The unique ID of the openCypher query for which to retrieve the query status. |

Response (`GetOpenCypherQueryStatusOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | body |  | The unique ID of the query for which status is being returned. |
| `queryString` | string | body |  | The openCypher query string. |
| `queryEvalStats` | [QueryEvalStats](shapes-1.md#queryevalstats) | body |  | The openCypher query evaluation status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FailureByQueryException`](shapes-1.md#failurebyqueryexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNumericDataException`](shapes-1.md#invalidnumericdataexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`ParsingException`](shapes-1.md#parsingexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`TimeLimitExceededException`](shapes-1.md#timelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetPropertygraphStatistics`

- Gets property graph statistics (Gremlin and openCypher).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetStatisticsStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getstatisticsstatus) IAM action in that cluster.
- HTTP: `GET /propertygraph/statistics` (success 200)
- CLI: `aws neptunedata get-propertygraph-statistics`
- boto3: `get_propertygraph_statistics` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetStatisticsStatus`
- Read-only

Request: none

Response (`GetPropertygraphStatisticsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The HTTP return code of the request. If the request succeeded, the code is 200. See [Common error codes for DFE statistics request](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-dfe-statistics.html#neptune-dfe-statistics-errors) for a list of common errors. |
| `payload` | [Statistics](shapes-1.md#statistics) | body |  | Statistics for property-graph data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`StatisticsNotAvailableException`](shapes-1.md#statisticsnotavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetPropertygraphStream`

- Gets a stream for a property graph.<br>With the Neptune Streams feature, you can generate a complete sequence of change-log entries that record every change made to your graph data as it happens. `GetPropertygraphStream` lets you collect these change-log entries for a property graph.<br>The Neptune streams feature needs to be enabled on your Neptune DBcluster. To enable streams, set the [neptune_streams](https://docs.aws.amazon.com/neptune/latest/userguide/parameters.html#parameters-db-cluster-parameters-neptune_streams) DB cluster parameter to `1`.<br>See [Capturing graph changes in real time using Neptune streams](https://docs.aws.amazon.com/neptune/latest/userguide/streams.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetStreamRecords](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getstreamrecords) IAM action in that cluster.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that enables one of the following IAM actions, depending on the query:<br>Note that you can restrict property-graph queries using the following IAM context keys:<br>- [neptune-db:QueryLanguage:Gremlin](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys)<br>- [neptune-db:QueryLanguage:OpenCypher](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys)<br>See [Condition keys available in Neptune IAM data-access policy statements](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html)).
- HTTP: `GET /propertygraph/stream` (success 200)
- CLI: `aws neptunedata get-propertygraph-stream`
- boto3: `get_propertygraph_stream` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetStreamRecords`
- Read-only

Request (`GetPropertygraphStreamInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `limit` | long | query `limit` | no | range 1..100000 | Specifies the maximum number of records to return. There is also a size limit of 10 MB on the response that can't be modified and that takes precedence over the number of records specified in the `limit` parameter. The response does include a threshold-breaching record if the 10 MB limit was reached.<br>The range for `limit` is 1 to 100,000, with a default of 10. |
| `iteratorType` | [IteratorType](shapes-1.md#iteratortype) | query `iteratorType` | no |  | Can be one of:<br>- `AT_SEQUENCE_NUMBER` - Indicates that reading should start from the event sequence number specified jointly by the `commitNum` and `opNum` parameters.<br>- `AFTER_SEQUENCE_NUMBER` - Indicates that reading should start right after the event sequence number specified jointly by the `commitNum` and `opNum` parameters.<br>- `TRIM_HORIZON` - Indicates that reading should start at the last untrimmed record in the system, which is the oldest unexpired (not yet deleted) record in the change-log stream.<br>- `LATEST` - Indicates that reading should start at the most recent record in the system, which is the latest unexpired (not yet deleted) record in the change-log stream. |
| `commitNum` | long | query `commitNum` | no |  | The commit number of the starting record to read from the change-log stream. This parameter is required when `iteratorType` is`AT_SEQUENCE_NUMBER` or `AFTER_SEQUENCE_NUMBER`, and ignored when `iteratorType` is `TRIM_HORIZON` or `LATEST`. |
| `opNum` | long | query `opNum` | no |  | The operation sequence number within the specified commit to start reading from in the change-log stream data. The default is `1`. |
| `encoding` | [Encoding](shapes-1.md#encoding) | header `Accept-Encoding` | no |  | If set to TRUE, Neptune compresses the response using gzip encoding. |

Response (`GetPropertygraphStreamOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lastEventId` | map<string, string> | body |  | Sequence identifier of the last change in the stream response.<br>An event ID is composed of two fields: a `commitNum`, which identifies a transaction that changed the graph, and an `opNum`, which identifies a specific operation within that transaction: |
| `lastTrxTimestampInMillis` | long | body |  | The time at which the commit for the transaction was requested, in milliseconds from the Unix epoch. |
| `format` | string | body |  | Serialization format for the change records being returned. Currently, the only supported value is `PG_JSON`. |
| `records` | list<[PropertygraphRecord](shapes-1.md#propertygraphrecord)> | body |  | An array of serialized change-log stream records included in the response. |
| `totalRecords` | integer | body |  | The total number of records in the response. |

Errors: [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`ExpiredStreamException`](shapes-1.md#expiredstreamexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MemoryLimitExceededException`](shapes-1.md#memorylimitexceededexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`StreamRecordsNotFoundException`](shapes-1.md#streamrecordsnotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetPropertygraphSummary`

- Gets a graph summary for a property graph.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetGraphSummary](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getgraphsummary) IAM action in that cluster.
- HTTP: `GET /propertygraph/statistics/summary` (success 200)
- CLI: `aws neptunedata get-propertygraph-summary`
- boto3: `get_propertygraph_summary` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetGraphSummary`
- Read-only

Request (`GetPropertygraphSummaryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `mode` | [GraphSummaryType](shapes-1.md#graphsummarytype) | query `mode` | no | model default `"basic"` | Mode can take one of two values: `BASIC` (the default), and `DETAILED`. |

Response (`GetPropertygraphSummaryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | integer | status code |  | The HTTP return code of the request. If the request succeeded, the code is 200. |
| `payload` | [PropertygraphSummaryValueMap](shapes-1.md#propertygraphsummaryvaluemap) | body |  | Payload containing the property graph summary response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`StatisticsNotAvailableException`](shapes-1.md#statisticsnotavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetRDFGraphSummary`

- Gets a graph summary for an RDF graph.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetGraphSummary](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getgraphsummary) IAM action in that cluster.
- HTTP: `GET /rdf/statistics/summary` (success 200)
- CLI: `aws neptunedata get-rdf-graph-summary`
- boto3: `get_rdf_graph_summary` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetGraphSummary`
- Read-only

Request (`GetRDFGraphSummaryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `mode` | [GraphSummaryType](shapes-1.md#graphsummarytype) | query `mode` | no | model default `"basic"` | Mode can take one of two values: `BASIC` (the default), and `DETAILED`. |

Response (`GetRDFGraphSummaryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | integer | status code |  | The HTTP return code of the request. If the request succeeded, the code is 200. |
| `payload` | [RDFGraphSummaryValueMap](shapes-1.md#rdfgraphsummaryvaluemap) | body |  | Payload for an RDF graph summary response |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`StatisticsNotAvailableException`](shapes-1.md#statisticsnotavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetSparqlStatistics`

- Gets RDF statistics (SPARQL).
- HTTP: `GET /sparql/statistics` (success 200)
- CLI: `aws neptunedata get-sparql-statistics`
- boto3: `get_sparql_statistics` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request: none

Response (`GetSparqlStatisticsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The HTTP return code of the request. If the request succeeded, the code is 200. See [Common error codes for DFE statistics request](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-dfe-statistics.html#neptune-dfe-statistics-errors) for a list of common errors.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetStatisticsStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getstatisticsstatus) IAM action in that cluster. |
| `payload` | [Statistics](shapes-1.md#statistics) | body |  | Statistics for RDF data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`StatisticsNotAvailableException`](shapes-1.md#statisticsnotavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetSparqlStream`

- Gets a stream for an RDF graph.<br>With the Neptune Streams feature, you can generate a complete sequence of change-log entries that record every change made to your graph data as it happens. `GetSparqlStream` lets you collect these change-log entries for an RDF graph.<br>The Neptune streams feature needs to be enabled on your Neptune DBcluster. To enable streams, set the [neptune_streams](https://docs.aws.amazon.com/neptune/latest/userguide/parameters.html#parameters-db-cluster-parameters-neptune_streams) DB cluster parameter to `1`.<br>See [Capturing graph changes in real time using Neptune streams](https://docs.aws.amazon.com/neptune/latest/userguide/streams.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetStreamRecords](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getstreamrecords) IAM action in that cluster.<br>Note that the [neptune-db:QueryLanguage:Sparql](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys) IAM condition key can be used in the policy document to restrict the use of SPARQL queries (see [Condition keys available in Neptune IAM data-access policy statements](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html)).
- HTTP: `GET /sparql/stream` (success 200)
- CLI: `aws neptunedata get-sparql-stream`
- boto3: `get_sparql_stream` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetStreamRecords`
- Read-only

Request (`GetSparqlStreamInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `limit` | long | query `limit` | no | range 1..100000 | Specifies the maximum number of records to return. There is also a size limit of 10 MB on the response that can't be modified and that takes precedence over the number of records specified in the `limit` parameter. The response does include a threshold-breaching record if the 10 MB limit was reached.<br>The range for `limit` is 1 to 100,000, with a default of 10. |
| `iteratorType` | [IteratorType](shapes-1.md#iteratortype) | query `iteratorType` | no |  | Can be one of:<br>- `AT_SEQUENCE_NUMBER` - Indicates that reading should start from the event sequence number specified jointly by the `commitNum` and `opNum` parameters.<br>- `AFTER_SEQUENCE_NUMBER` - Indicates that reading should start right after the event sequence number specified jointly by the `commitNum` and `opNum` parameters.<br>- `TRIM_HORIZON` - Indicates that reading should start at the last untrimmed record in the system, which is the oldest unexpired (not yet deleted) record in the change-log stream.<br>- `LATEST` - Indicates that reading should start at the most recent record in the system, which is the latest unexpired (not yet deleted) record in the change-log stream. |
| `commitNum` | long | query `commitNum` | no |  | The commit number of the starting record to read from the change-log stream. This parameter is required when `iteratorType` is`AT_SEQUENCE_NUMBER` or `AFTER_SEQUENCE_NUMBER`, and ignored when `iteratorType` is `TRIM_HORIZON` or `LATEST`. |
| `opNum` | long | query `opNum` | no |  | The operation sequence number within the specified commit to start reading from in the change-log stream data. The default is `1`. |
| `encoding` | [Encoding](shapes-1.md#encoding) | header `Accept-Encoding` | no |  | If set to TRUE, Neptune compresses the response using gzip encoding. |

Response (`GetSparqlStreamOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lastEventId` | map<string, string> | body |  | Sequence identifier of the last change in the stream response.<br>An event ID is composed of two fields: a `commitNum`, which identifies a transaction that changed the graph, and an `opNum`, which identifies a specific operation within that transaction: |
| `lastTrxTimestampInMillis` | long | body |  | The time at which the commit for the transaction was requested, in milliseconds from the Unix epoch. |
| `format` | string | body |  | Serialization format for the change records being returned. Currently, the only supported value is `NQUADS`. |
| `records` | list<[SparqlRecord](shapes-1.md#sparqlrecord)> | body |  | An array of serialized change-log stream records included in the response. |
| `totalRecords` | integer | body |  | The total number of records in the response. |

Errors: [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`ExpiredStreamException`](shapes-1.md#expiredstreamexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MemoryLimitExceededException`](shapes-1.md#memorylimitexceededexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`StreamRecordsNotFoundException`](shapes-1.md#streamrecordsnotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetStorageInfo`

- Retrieves storage information for the Neptune database instance, including approximate total storage used and per-category size and entry counts. Storage categories include:<br>- Quad indexes - the indexes that store graph data, for both RDF (SPARQL) and Property Graph (Gremlin/openCypher) models.<br>- Dictionaries - the term dictionaries, including total dictionary storage and the portion used by blob (large value) entries.<br>- Undo logs - the undo logs, reported as a total size and the number of entries in the undo log list.<br>- Streams - the change-log streams.<br>- Schema - the schema.<br>- DFE statistics - the DFE engine statistics.<br>- System metadata - internal system metadata.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetStorageInfo](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getstorageinfo) IAM action in that cluster.
- HTTP: `GET /storage/info` (success 200)
- CLI: `aws neptunedata get-storage-info`
- boto3: `get_storage_info` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetStorageInfo`
- Read-only

Request: none

Response (`GetStorageOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `totalStorageBytesUsed` | long | body |  | The approximate total amount of storage used by the Neptune database instance, in bytes. |
| `quads` | [QuadsIndexesInfo](shapes-1.md#quadsindexesinfo) | body |  | Contains information about the quad indexes, including counts and sizes for both RDF (SPARQL) and Property Graph (Gremlin/openCypher) data. |
| `dictionaries` | [DictionariesInfo](shapes-1.md#dictionariesinfo) | body |  | Contains information about the dictionaries, including total dictionary storage and the portion used by blob entries. For additional details on the storage of the Neptune dictionary, see [Neptune Storage Billing](https://docs.aws.amazon.com/neptune/latest/userguide/feature-overview-storage.html#feature-overview-storage-billing). |
| `undoLogs` | [UndoLogsMetrics](shapes-1.md#undologsmetrics) | body |  | Contains information about the undo logs. The `sizeInBytes` field represents the total size of the undo logs in bytes, and the `listSize` field represents the number of entries in the undo log list. |
| `streams` | [StorageMetrics](shapes-1.md#storagemetrics) | body |  | Contains storage metrics for the Neptune change-log streams, including size in bytes and entry count. |
| `dfeStatistics` | [StorageMetrics](shapes-1.md#storagemetrics) | body |  | Contains storage metrics for the Neptune DFE engine statistics, including size in bytes and entry count. |
| `schema` | [StorageMetrics](shapes-1.md#storagemetrics) | body |  | Contains storage metrics for the Neptune schema, including size in bytes and entry count. |
| `internals` | [StorageMetrics](shapes-1.md#storagemetrics) | body |  | Contains storage metrics for Neptune system metadata, including size in bytes and entry count. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ServerShutdownException`](shapes-1.md#servershutdownexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListGremlinQueries`

- Lists active Gremlin queries. See [Gremlin query status API](https://docs.aws.amazon.com/neptune/latest/userguide/gremlin-api-status.html) for details about the output.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetQueryStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getquerystatus) IAM action in that cluster.<br>Note that the [neptune-db:QueryLanguage:Gremlin](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys) IAM condition key can be used in the policy document to restrict the use of Gremlin queries (see [Condition keys available in Neptune IAM data-access policy statements](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html)).
- HTTP: `GET /gremlin/status` (success 200)
- CLI: `aws neptunedata list-gremlin-queries`
- boto3: `list_gremlin_queries` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetQueryStatus`
- Read-only

Request (`ListGremlinQueriesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `includeWaiting` | boolean | query `includeWaiting` | no |  | If set to `TRUE`, the list returned includes waiting queries. The default is `FALSE`; |

Response (`ListGremlinQueriesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `acceptedQueryCount` | integer | body |  | The number of queries that have been accepted but not yet completed, including queries in the queue. |
| `runningQueryCount` | integer | body |  | The number of Gremlin queries currently running. |
| `queries` | list<[GremlinQueryStatus](shapes-1.md#gremlinquerystatus)> | body |  | A list of the current queries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FailureByQueryException`](shapes-1.md#failurebyqueryexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`ParsingException`](shapes-1.md#parsingexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`TimeLimitExceededException`](shapes-1.md#timelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListIndexRebuilds`

- Retrieves a list of all index rebuild operation identifiers.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ListIndexRebuilds](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#listindexrebuilds) IAM action in that cluster.
- HTTP: `GET /storage/indexes/rebuilds` (success 200)
- CLI: `aws neptunedata list-index-rebuilds`
- boto3: `list_index_rebuilds` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ListIndexRebuilds`
- Read-only

Request: none

Response (`ListIndexRebuildsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `rebuildIds` | list<string> | body |  | A list of unique identifiers for index rebuild operations. Use each ID with the GetIndexRebuildStatus operation to retrieve detailed status information. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListLoaderJobs`

- Retrieves a list of the `loadIds` for all active loader jobs.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ListLoaderJobs](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#listloaderjobs) IAM action in that cluster..
- HTTP: `GET /loader` (success 200)
- CLI: `aws neptunedata list-loader-jobs`
- boto3: `list_loader_jobs` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ListLoaderJobs`
- Read-only

Request (`ListLoaderJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `limit` | integer | query `limit` | no | range 1..100 | The number of load IDs to list. Must be a positive integer greater than zero and not more than `100` (which is the default). |
| `includeQueuedLoads` | boolean | query `includeQueuedLoads` | no |  | An optional parameter that can be used to exclude the load IDs of queued load requests when requesting a list of load IDs by setting the parameter to `FALSE`. The default value is `TRUE`. |

Response (`ListLoaderJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | Returns the status of the job list request. |
| `payload` | [LoaderIdResult](shapes-1.md#loaderidresult) | body |  | The requested list of job IDs. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`BulkLoadIdNotFoundException`](shapes-1.md#bulkloadidnotfoundexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LoadUrlAccessDeniedException`](shapes-1.md#loadurlaccessdeniedexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListMLDataProcessingJobs`

- Returns a list of Neptune ML data processing jobs. See [Listing active data-processing jobs using the Neptune ML dataprocessing command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-dataprocessing.html#machine-learning-api-dataprocessing-list-jobs).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ListMLDataProcessingJobs](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#listmldataprocessingjobs) IAM action in that cluster.
- HTTP: `GET /ml/dataprocessing` (success 200)
- CLI: `aws neptunedata list-ml-data-processing-jobs`
- boto3: `list_ml_data_processing_jobs` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ListMLDataProcessingJobs`
- Read-only

Request (`ListMLDataProcessingJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxItems` | integer | query `maxItems` | no | range 1..1024 | The maximum number of items to return (from 1 to 1024; the default is 10). |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |

Response (`ListMLDataProcessingJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | body |  | A page listing data processing job IDs. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListMLEndpoints`

- Lists existing inference endpoints. See [Managing inference endpoints using the endpoints command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-endpoints.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ListMLEndpoints](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#listmlendpoints) IAM action in that cluster.
- HTTP: `GET /ml/endpoints` (success 200)
- CLI: `aws neptunedata list-ml-endpoints`
- boto3: `list_ml_endpoints` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ListMLEndpoints`
- Read-only

Request (`ListMLEndpointsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxItems` | integer | query `maxItems` | no | range 1..1024 | The maximum number of items to return (from 1 to 1024; the default is 10. |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |

Response (`ListMLEndpointsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | body |  | A page from the list of inference endpoint IDs. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListMLModelTrainingJobs`

- Lists Neptune ML model-training jobs. See [Model training using the `modeltraining` command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-modeltraining.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ListMLModelTrainingJobs](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#listmlmodeltrainingjobs) IAM action in that cluster.
- HTTP: `GET /ml/modeltraining` (success 200)
- CLI: `aws neptunedata list-ml-model-training-jobs`
- boto3: `list_ml_model_training_jobs` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`ListMLModelTrainingJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxItems` | integer | query `maxItems` | no | range 1..1024 | The maximum number of items to return (from 1 to 1024; the default is 10). |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |

Response (`ListMLModelTrainingJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | body |  | A page of the list of model training job IDs. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListMLModelTransformJobs`

- Returns a list of model transform job IDs. See [Use a trained model to generate new model artifacts](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-model-transform.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ListMLModelTransformJobs](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#listmlmodeltransformjobs) IAM action in that cluster.
- HTTP: `GET /ml/modeltransform` (success 200)
- CLI: `aws neptunedata list-ml-model-transform-jobs`
- boto3: `list_ml_model_transform_jobs` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ListMLModelTransformJobs`
- Read-only

Request (`ListMLModelTransformJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxItems` | integer | query `maxItems` | no | range 1..1024 | The maximum number of items to return (from 1 to 1024; the default is 10). |
| `neptuneIamRoleArn` | string | query `neptuneIamRoleArn` | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |

Response (`ListMLModelTransformJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | body |  | A page from the list of model transform IDs. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListOpenCypherQueries`

- Lists active openCypher queries. See [Neptune openCypher status endpoint](https://docs.aws.amazon.com/neptune/latest/userguide/access-graph-opencypher-status.html) for more information.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetQueryStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getquerystatus) IAM action in that cluster.<br>Note that the [neptune-db:QueryLanguage:OpenCypher](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html#iam-neptune-condition-keys) IAM condition key can be used in the policy document to restrict the use of openCypher queries (see [Condition keys available in Neptune IAM data-access policy statements](https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-condition-keys.html)).
- HTTP: `GET /opencypher/status` (success 200)
- CLI: `aws neptunedata list-open-cypher-queries`
- boto3: `list_open_cypher_queries` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:GetQueryStatus`
- Read-only

Request (`ListOpenCypherQueriesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `includeWaiting` | boolean | query `includeWaiting` | no |  | When set to `TRUE` and other parameters are not present, causes status information to be returned for waiting queries as well as for running queries. |

Response (`ListOpenCypherQueriesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `acceptedQueryCount` | integer | body |  | The number of queries that have been accepted but not yet completed, including queries in the queue. |
| `runningQueryCount` | integer | body |  | The number of currently running openCypher queries. |
| `queries` | list<[GremlinQueryStatus](shapes-1.md#gremlinquerystatus)> | body |  | A list of current openCypher queries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FailureByQueryException`](shapes-1.md#failurebyqueryexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNumericDataException`](shapes-1.md#invalidnumericdataexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`ParsingException`](shapes-1.md#parsingexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`TimeLimitExceededException`](shapes-1.md#timelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ManagePropertygraphStatistics`

- Manages the generation and use of property graph statistics.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ManageStatistics](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#managestatistics) IAM action in that cluster.
- HTTP: `POST /propertygraph/statistics` (success 200)
- CLI: `aws neptunedata manage-propertygraph-statistics`
- boto3: `manage_propertygraph_statistics` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ManageStatistics`
- Idempotent

Request (`ManagePropertygraphStatisticsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `mode` | [StatisticsAutoGenerationMode](shapes-1.md#statisticsautogenerationmode) | body | no |  | The statistics generation mode. One of: `DISABLE_AUTOCOMPUTE`, `ENABLE_AUTOCOMPUTE`, or `REFRESH`, the last of which manually triggers DFE statistics generation. |

Response (`ManagePropertygraphStatisticsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The HTTP return code of the request. If the request succeeded, the code is 200. |
| `payload` | [RefreshStatisticsIdMap](shapes-1.md#refreshstatisticsidmap) | body |  | This is only returned for refresh mode. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`StatisticsNotAvailableException`](shapes-1.md#statisticsnotavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ManageSparqlStatistics`

- Manages the generation and use of RDF graph statistics.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ManageStatistics](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#managestatistics) IAM action in that cluster.
- HTTP: `POST /sparql/statistics` (success 200)
- CLI: `aws neptunedata manage-sparql-statistics`
- boto3: `manage_sparql_statistics` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:ManageStatistics`
- Idempotent

Request (`ManageSparqlStatisticsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `mode` | [StatisticsAutoGenerationMode](shapes-1.md#statisticsautogenerationmode) | body | no |  | The statistics generation mode. One of: `DISABLE_AUTOCOMPUTE`, `ENABLE_AUTOCOMPUTE`, or `REFRESH`, the last of which manually triggers DFE statistics generation. |

Response (`ManageSparqlStatisticsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The HTTP return code of the request. If the request succeeded, the code is 200. |
| `payload` | [RefreshStatisticsIdMap](shapes-1.md#refreshstatisticsidmap) | body |  | This is only returned for refresh mode. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`StatisticsNotAvailableException`](shapes-1.md#statisticsnotavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StartIndexRebuild`

- Initiates an index rebuild operation to optimize storage and improve query performance. The rebuild operation reorganizes index to reclaim space and improve efficiency.<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:StartIndexRebuild](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#startindexrebuild) IAM action in that cluster.
- HTTP: `POST /storage/indexes/rebuilds` (success 200)
- CLI: `aws neptunedata start-index-rebuild`
- boto3: `start_index_rebuild` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:StartIndexRebuild`
- Idempotent

Request (`StartIndexRebuildInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scope` | [Scope](shapes-1.md#scope) | query `scope` | no |  | Specifies the scope of the rebuild operation. Possible values are:<br>- `ALL` - Rebuild all (quads and dictionaries). This is the default if not specified.<br>- `QUADS` - Rebuild only the quad indexes.<br>- `DICTIONARIES` - Rebuild only the dictionaries. |
| `concurrency` | integer | query `concurrency` | no | range 1.. | The number of concurrent indexes to rebuild in parallel. If not specified, defaults to `1`.<br>Valid values are between `1` and the number of vCPUs available on the writer instance. If the value exceeds the available vCPUs, it is capped at the maximum instead of returning an `InvalidParameterException`. The effective (capped) value is returned in the response.<br>Higher concurrency can shorten the overall rebuild, but also increases CPU and I/O load during the operation. |
| `writeBufferSize` | [WriteBufferSize](shapes-1.md#writebuffersize) | query `writeBufferSize` | no |  | Controls the buffer size used for tracking concurrent write operations during the index rebuild. If your database has high write traffic during the rebuild, a larger buffer prevents the operation from failing due to buffer overflow. Possible values are:<br>- `LOW` - Suitable for databases with light to moderate write activity. This is the default.<br>- `MEDIUM` - Recommended for databases with sustained write traffic or bulk loading.<br>- `HIGH` - Use when rebuilding indexes during heavy write workloads or continuous bulk data ingestion.<br>If your rebuild fails and you are actively writing data to the database, retry with a higher `writeBufferSize` value. For bulk load operations, consider using `HIGH`. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you don't specify a client token, the SDK automatically generates one. |

Response (`StartIndexRebuildOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [RebuildStatus](shapes-1.md#rebuildstatus) | body |  | The current status of the rebuild operation. See `RebuildStatus` for possible values. |
| `rebuildId` | string | body |  | The unique identifier for the index rebuild job. Use this ID with the GetIndexRebuildStatus operation to check the progress of the rebuild. |
| `scope` | [Scope](shapes-1.md#scope) | body |  | The scope of the rebuild operation that was requested. See `Scope` for possible values: `ALL`, `QUADS`, or `DICTIONARIES`. |
| `concurrency` | integer | body | range 1.. | The effective concurrency used for this rebuild. This is the value supplied in the request, capped at the number of vCPUs on the writer instance. |
| `writeBufferSize` | [WriteBufferSize](shapes-1.md#writebuffersize) | body |  | The `WriteBufferSize` applied to this rebuild. See the `WriteBufferSize` enum for possible values. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MemoryLimitExceededException`](shapes-1.md#memorylimitexceededexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`ReadOnlyViolationException`](shapes-1.md#readonlyviolationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerShutdownException`](shapes-1.md#servershutdownexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StartLoaderJob`

- Starts a Neptune bulk loader job to load data from an Amazon S3 bucket into a Neptune DB instance. See [Using the Amazon Neptune Bulk Loader to Ingest Data](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:StartLoaderJob](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#startloaderjob) IAM action in that cluster.
- HTTP: `POST /loader` (success 200)
- CLI: `aws neptunedata start-loader-job`
- boto3: `start_loader_job` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:StartLoaderJob`
- Idempotent

Request (`StartLoaderJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `source` | string | body | yes |  | The `source` parameter accepts an S3 URI that identifies a single file, multiple files, a folder, or multiple folders. Neptune loads every data file in any folder that is specified.<br>The URI can be in any of the following formats.<br>- `s3://(bucket_name)/(object-key-name)`<br>- `https://s3.amazonaws.com/(bucket_name)/(object-key-name)`<br>- `https://s3.us-east-1.amazonaws.com/(bucket_name)/(object-key-name)`<br>The `object-key-name` element of the URI is equivalent to the [prefix](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjects.html#API_ListObjects_RequestParameters) parameter in an S3 [ListObjects](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjects.html) API call. It identifies all the objects in the specified S3 bucket whose names begin with that prefix. That can be a single file or folder, or multiple files and/or folders.<br>The specified folder or folders can contain multiple vertex files and multiple edge files. |
| `format` | [Format](shapes-1.md#format) | body | yes |  | The format of the data. For more information about data formats for the Neptune `Loader` command, see [Load Data Formats](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format.html).<br>Allowed values<br>- `csv` for the [Gremlin CSV data format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-gremlin.html).<br>- `opencypher` for the [openCypher CSV data format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-opencypher.html).<br>- `ntriples` for the [N-Triples RDF data format](https://www.w3.org/TR/n-triples/).<br>- `nquads` for the [N-Quads RDF data format](https://www.w3.org/TR/n-quads/).<br>- `rdfxml` for the [RDF\XML RDF data format](https://www.w3.org/TR/rdf-syntax-grammar/).<br>- `turtle` for the [Turtle RDF data format](https://www.w3.org/TR/turtle/). |
| `s3BucketRegion` | [S3BucketRegion](shapes-1.md#s3bucketregion) | body | yes |  | The Amazon region of the S3 bucket. This must match the Amazon Region of the DB cluster. |
| `iamRoleArn` | string | body | yes |  | The Amazon Resource Name (ARN) for an IAM role to be assumed by the Neptune DB instance for access to the S3 bucket. The IAM role ARN provided here should be attached to the DB cluster (see [Adding the IAM Role to an Amazon Neptune Cluster](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-IAM-add-role-cluster.html). |
| `mode` | [Mode](shapes-1.md#mode) | body | no |  | The load job mode.<br>Allowed values: `RESUME`, `NEW`, `AUTO`.<br>Default value: `AUTO`.<br>- `RESUME` - In RESUME mode, the loader looks for a previous load from this source, and if it finds one, resumes that load job. If no previous load job is found, the loader stops.<br>The loader avoids reloading files that were successfully loaded in a previous job. It only tries to process failed files. If you dropped previously loaded data from your Neptune cluster, that data is not reloaded in this mode. If a previous load job loaded all files from the same source successfully, nothing is reloaded, and the loader returns success.<br>- `NEW` - In NEW mode, the creates a new load request regardless of any previous loads. You can use this mode to reload all the data from a source after dropping previously loaded data from your Neptune cluster, or to load new data available at the same source.<br>- `AUTO` - In AUTO mode, the loader looks for a previous load job from the same source, and if it finds one, resumes that job, just as in `RESUME` mode.<br>If the loader doesn't find a previous load job from the same source, it loads all data from the source, just as in `NEW` mode. |
| `failOnError` | boolean | body | no |  | `failOnError` - A flag to toggle a complete stop on an error.<br>Allowed values: `"TRUE"`, `"FALSE"`.<br>Default value: `"TRUE"`.<br>When this parameter is set to `"FALSE"`, the loader tries to load all the data in the location specified, skipping any entries with errors.<br>When this parameter is set to `"TRUE"`, the loader stops as soon as it encounters an error. Data loaded up to that point persists. |
| `parallelism` | [Parallelism](shapes-1.md#parallelism) | body | no |  | The optional `parallelism` parameter can be set to reduce the number of threads used by the bulk load process.<br>Allowed values:<br>- `LOW` – The number of threads used is the number of available vCPUs divided by 8.<br>- `MEDIUM` – The number of threads used is the number of available vCPUs divided by 2.<br>- `HIGH` – The number of threads used is the same as the number of available vCPUs.<br>- `OVERSUBSCRIBE` – The number of threads used is the number of available vCPUs multiplied by 2. If this value is used, the bulk loader takes up all available resources.<br>This does not mean, however, that the `OVERSUBSCRIBE` setting results in 100% CPU utilization. Because the load operation is I/O bound, the highest CPU utilization to expect is in the 60% to 70% range.<br>Default value: `HIGH`<br>The `parallelism` setting can sometimes result in a deadlock between threads when loading openCypher data. When this happens, Neptune returns the `LOAD_DATA_DEADLOCK` error. You can generally fix the issue by setting `parallelism` to a lower setting and retrying the load command. |
| `parserConfiguration` | map<string, string> | body | no |  | `parserConfiguration` – An optional object with additional parser configuration values. Each of the child parameters is also optional:<br>- `namedGraphUri` - The default graph for all RDF formats when no graph is specified (for non-quads formats and NQUAD entries with no graph).<br>The default is `https://aws.amazon.com/neptune/vocab/v01/DefaultNamedGraph`.<br>- `baseUri` - The base URI for RDF/XML and Turtle formats.<br>The default is `https://aws.amazon.com/neptune/default`.<br>- `allowEmptyStrings` - Gremlin users need to be able to pass empty string values("") as node and edge properties when loading CSV data. If `allowEmptyStrings` is set to `false` (the default), such empty strings are treated as nulls and are not loaded.<br>If `allowEmptyStrings` is set to `true`, the loader treats empty strings as valid property values and loads them accordingly. |
| `updateSingleCardinalityProperties` | boolean | body | no |  | `updateSingleCardinalityProperties` is an optional parameter that controls how the bulk loader treats a new value for single-cardinality vertex or edge properties. This is not supported for loading openCypher data.<br>Allowed values: `"TRUE"`, `"FALSE"`.<br>Default value: `"FALSE"`.<br>By default, or when `updateSingleCardinalityProperties` is explicitly set to `"FALSE"`, the loader treats a new value as an error, because it violates single cardinality.<br>When `updateSingleCardinalityProperties` is set to `"TRUE"`, on the other hand, the bulk loader replaces the existing value with the new one. If multiple edge or single-cardinality vertex property values are provided in the source file(s) being loaded, the final value at the end of the bulk load could be any one of those new values. The loader only guarantees that the existing value has been replaced by one of the new ones. |
| `queueRequest` | boolean | body | no |  | This is an optional flag parameter that indicates whether the load request can be queued up or not.<br>You don't have to wait for one load job to complete before issuing the next one, because Neptune can queue up as many as 64 jobs at a time, provided that their `queueRequest` parameters are all set to `"TRUE"`. The queue order of the jobs will be first-in-first-out (FIFO).<br>If the `queueRequest` parameter is omitted or set to `"FALSE"`, the load request will fail if another load job is already running.<br>Allowed values: `"TRUE"`, `"FALSE"`.<br>Default value: `"FALSE"`. |
| `dependencies` | list<string> | body | no |  | This is an optional parameter that can make a queued load request contingent on the successful completion of one or more previous jobs in the queue.<br>Neptune can queue up as many as 64 load requests at a time, if their `queueRequest` parameters are set to `"TRUE"`. The `dependencies` parameter lets you make execution of such a queued request dependent on the successful completion of one or more specified previous requests in the queue.<br>For example, if load `Job-A` and `Job-B` are independent of each other, but load `Job-C` needs `Job-A` and `Job-B` to be finished before it begins, proceed as follows:<br>- Submit `load-job-A` and `load-job-B` one after another in any order, and save their load-ids.<br>- Submit `load-job-C` with the load-ids of the two jobs in its `dependencies` field:<br>Because of the `dependencies` parameter, the bulk loader will not start `Job-C` until `Job-A` and `Job-B` have completed successfully. If either one of them fails, Job-C will not be executed, and its status will be set to `LOAD_FAILED_BECAUSE_DEPENDENCY_NOT_SATISFIED`.<br>You can set up multiple levels of dependency in this way, so that the failure of one job will cause all requests that are directly or indirectly dependent on it to be cancelled. |
| `userProvidedEdgeIds` | boolean | body | no |  | This parameter is required only when loading openCypher data that contains relationship IDs. It must be included and set to `True` when openCypher relationship IDs are explicitly provided in the load data (recommended).<br>When `userProvidedEdgeIds` is absent or set to `True`, an `:ID` column must be present in every relationship file in the load.<br>When `userProvidedEdgeIds` is present and set to `False`, relationship files in the load must not contain an `:ID` column. Instead, the Neptune loader automatically generates an ID for each relationship.<br>It's useful to provide relationship IDs explicitly so that the loader can resume loading after error in the CSV data have been fixed, without having to reload any relationships that have already been loaded. If relationship IDs have not been explicitly assigned, the loader cannot resume a failed load if any relationship file has had to be corrected, and must instead reload all the relationships. |
| `edgeOnlyLoad` | boolean | body | no |  | `edgeOnlyLoad` - A flag that controls file processing order during bulk loading.<br>Allowed values: `"TRUE"`, `"FALSE"`.<br>Default value: `"FALSE"`.<br>When this parameter is set to "FALSE", the loader automatically loads vertex files first, then edge files afterwards. It does this by first scanning all files to determine their contents (vertices or edges). When this parameter is set to "TRUE", the loader skips the initial scanning phase and immediately loads all files in the order they appear. |

Response (`StartLoaderJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The HTTP return code indicating the status of the load job. |
| `payload` | map<string, string> | body |  | Contains a `loadId` name-value pair that provides an identifier for the load operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`BulkLoadIdNotFoundException`](shapes-1.md#bulkloadidnotfoundexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LoadUrlAccessDeniedException`](shapes-1.md#loadurlaccessdeniedexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`S3Exception`](shapes-1.md#s3exception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StartMLDataProcessingJob`

- Creates a new Neptune ML data processing job for processing the graph data exported from Neptune for training. See [The `dataprocessing` command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-dataprocessing.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:StartMLModelDataProcessingJob](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#startmlmodeldataprocessingjob) IAM action in that cluster.
- HTTP: `POST /ml/dataprocessing` (success 200)
- CLI: `aws neptunedata start-ml-data-processing-job`
- boto3: `start_ml_data_processing_job` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference

Request (`StartMLDataProcessingJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | body | no |  | A unique identifier for the new job. The default is an autogenerated UUID. |
| `previousDataProcessingJobId` | string | body | no |  | The job ID of a completed data processing job run on an earlier version of the data. |
| `inputDataS3Location` | string | body | yes |  | The URI of the Amazon S3 location where you want SageMaker to download the data needed to run the data processing job. |
| `processedDataS3Location` | string | body | yes |  | The URI of the Amazon S3 location where you want SageMaker to save the results of a data processing job. |
| `sagemakerIamRoleArn` | string | body | no |  | The ARN of an IAM role for SageMaker execution. This must be listed in your DB cluster parameter group or an error will occur. |
| `neptuneIamRoleArn` | string | body | no |  | The Amazon Resource Name (ARN) of an IAM role that SageMaker can assume to perform tasks on your behalf. This must be listed in your DB cluster parameter group or an error will occur. |
| `processingInstanceType` | string | body | no |  | The type of ML instance used during data processing. Its memory should be large enough to hold the processed dataset. The default is the smallest ml.r5 type whose memory is ten times larger than the size of the exported graph data on disk. |
| `processingInstanceVolumeSizeInGB` | integer | body | no |  | The disk volume size of the processing instance. Both input data and processed data are stored on disk, so the volume size must be large enough to hold both data sets. The default is 0. If not specified or 0, Neptune ML chooses the volume size automatically based on the data size. |
| `processingTimeOutInSeconds` | integer | body | no |  | Timeout in seconds for the data processing job. The default is 86,400 (1 day). |
| `modelType` | string | body | no |  | One of the two model types that Neptune ML currently supports: heterogeneous graph models (`heterogeneous`), and knowledge graph (`kge`). The default is none. If not specified, Neptune ML chooses the model type automatically based on the data. |
| `configFileName` | string | body | no |  | A data specification file that describes how to load the exported graph data for training. The file is automatically generated by the Neptune export toolkit. The default is `training-data-configuration.json`. |
| `subnets` | list<string> | body | no |  | The IDs of the subnets in the Neptune VPC. The default is None. |
| `securityGroupIds` | list<string> | body | no |  | The VPC security group IDs. The default is None. |
| `volumeEncryptionKMSKey` | string | body | no |  | The Amazon Key Management Service (Amazon KMS) key that SageMaker uses to encrypt data on the storage volume attached to the ML compute instances that run the training job. The default is None. |
| `s3OutputEncryptionKMSKey` | string | body | no |  | The Amazon Key Management Service (Amazon KMS) key that SageMaker uses to encrypt the output of the processing job. The default is none. |

Response (`StartMLDataProcessingJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The unique ID of the new data processing job. |
| `arn` | string | body |  | The ARN of the data processing job. |
| `creationTimeInMillis` | long | body |  | The time it took to create the new processing job, in milliseconds. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StartMLModelTrainingJob`

- Creates a new Neptune ML model training job. See [Model training using the `modeltraining` command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-modeltraining.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:StartMLModelTrainingJob](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#startmlmodeltrainingjob) IAM action in that cluster.
- HTTP: `POST /ml/modeltraining` (success 200)
- CLI: `aws neptunedata start-ml-model-training-job`
- boto3: `start_ml_model_training_job` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:StartMLModelTrainingJob`

Request (`StartMLModelTrainingJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | body | no |  | A unique identifier for the new job. The default is An autogenerated UUID. |
| `previousModelTrainingJobId` | string | body | no |  | The job ID of a completed model-training job that you want to update incrementally based on updated data. |
| `dataProcessingJobId` | string | body | yes |  | The job ID of the completed data-processing job that has created the data that the training will work with. |
| `trainModelS3Location` | string | body | yes |  | The location in Amazon S3 where the model artifacts are to be stored. |
| `sagemakerIamRoleArn` | string | body | no |  | The ARN of an IAM role for SageMaker execution.This must be listed in your DB cluster parameter group or an error will occur. |
| `neptuneIamRoleArn` | string | body | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |
| `baseProcessingInstanceType` | string | body | no |  | The type of ML instance used in preparing and managing training of ML models. This is a CPU instance chosen based on memory requirements for processing the training data and model. |
| `trainingInstanceType` | string | body | no |  | The type of ML instance used for model training. All Neptune ML models support CPU, GPU, and multiGPU training. The default is `ml.p3.2xlarge`. Choosing the right instance type for training depends on the task type, graph size, and your budget. |
| `trainingInstanceVolumeSizeInGB` | integer | body | no |  | The disk volume size of the training instance. Both input data and the output model are stored on disk, so the volume size must be large enough to hold both data sets. The default is 0. If not specified or 0, Neptune ML selects a disk volume size based on the recommendation generated in the data processing step. |
| `trainingTimeOutInSeconds` | integer | body | no |  | Timeout in seconds for the training job. The default is 86,400 (1 day). |
| `maxHPONumberOfTrainingJobs` | integer | body | no |  | Maximum total number of training jobs to start for the hyperparameter tuning job. The default is 2. Neptune ML automatically tunes the hyperparameters of the machine learning model. To obtain a model that performs well, use at least 10 jobs (in other words, set `maxHPONumberOfTrainingJobs` to 10). In general, the more tuning runs, the better the results. |
| `maxHPOParallelTrainingJobs` | integer | body | no |  | Maximum number of parallel training jobs to start for the hyperparameter tuning job. The default is 2. The number of parallel jobs you can run is limited by the available resources on your training instance. |
| `subnets` | list<string> | body | no |  | The IDs of the subnets in the Neptune VPC. The default is None. |
| `securityGroupIds` | list<string> | body | no |  | The VPC security group IDs. The default is None. |
| `volumeEncryptionKMSKey` | string | body | no |  | The Amazon Key Management Service (KMS) key that SageMaker uses to encrypt data on the storage volume attached to the ML compute instances that run the training job. The default is None. |
| `s3OutputEncryptionKMSKey` | string | body | no |  | The Amazon Key Management Service (KMS) key that SageMaker uses to encrypt the output of the processing job. The default is none. |
| `enableManagedSpotTraining` | boolean | body | no |  | Optimizes the cost of training machine-learning models by using Amazon Elastic Compute Cloud spot instances. The default is `False`. |
| `customModelTrainingParameters` | [CustomModelTrainingParameters](shapes-1.md#custommodeltrainingparameters) | body | no |  | The configuration for custom model training. This is a JSON object. |

Response (`StartMLModelTrainingJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The unique ID of the new model training job. |
| `arn` | string | body |  | The ARN of the new model training job. |
| `creationTimeInMillis` | long | body |  | The model training job creation time, in milliseconds. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StartMLModelTransformJob`

- Creates a new model transform job. See [Use a trained model to generate new model artifacts](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-model-transform.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:StartMLModelTransformJob](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#startmlmodeltransformjob) IAM action in that cluster.
- HTTP: `POST /ml/modeltransform` (success 200)
- CLI: `aws neptunedata start-ml-model-transform-job`
- boto3: `start_ml_model_transform_job` (client `neptunedata`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-db:StartMLModelTransformJob`

Request (`StartMLModelTransformJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | body | no |  | A unique identifier for the new job. The default is an autogenerated UUID. |
| `dataProcessingJobId` | string | body | no |  | The job ID of a completed data-processing job. You must include either `dataProcessingJobId` and a `mlModelTrainingJobId`, or a `trainingJobName`. |
| `mlModelTrainingJobId` | string | body | no |  | The job ID of a completed model-training job. You must include either `dataProcessingJobId` and a `mlModelTrainingJobId`, or a `trainingJobName`. |
| `trainingJobName` | string | body | no |  | The name of a completed SageMaker training job. You must include either `dataProcessingJobId` and a `mlModelTrainingJobId`, or a `trainingJobName`. |
| `modelTransformOutputS3Location` | string | body | yes |  | The location in Amazon S3 where the model artifacts are to be stored. |
| `sagemakerIamRoleArn` | string | body | no |  | The ARN of an IAM role for SageMaker execution. This must be listed in your DB cluster parameter group or an error will occur. |
| `neptuneIamRoleArn` | string | body | no |  | The ARN of an IAM role that provides Neptune access to SageMaker and Amazon S3 resources. This must be listed in your DB cluster parameter group or an error will occur. |
| `customModelTransformParameters` | [CustomModelTransformParameters](shapes-1.md#custommodeltransformparameters) | body | no |  | Configuration information for a model transform using a custom model. The `customModelTransformParameters` object contains the following fields, which must have values compatible with the saved model parameters from the training job: |
| `baseProcessingInstanceType` | string | body | no |  | The type of ML instance used in preparing and managing training of ML models. This is an ML compute instance chosen based on memory requirements for processing the training data and model. |
| `baseProcessingInstanceVolumeSizeInGB` | integer | body | no |  | The disk volume size of the training instance in gigabytes. The default is 0. Both input data and the output model are stored on disk, so the volume size must be large enough to hold both data sets. If not specified or 0, Neptune ML selects a disk volume size based on the recommendation generated in the data processing step. |
| `subnets` | list<string> | body | no |  | The IDs of the subnets in the Neptune VPC. The default is None. |
| `securityGroupIds` | list<string> | body | no |  | The VPC security group IDs. The default is None. |
| `volumeEncryptionKMSKey` | string | body | no |  | The Amazon Key Management Service (KMS) key that SageMaker uses to encrypt data on the storage volume attached to the ML compute instances that run the training job. The default is None. |
| `s3OutputEncryptionKMSKey` | string | body | no |  | The Amazon Key Management Service (KMS) key that SageMaker uses to encrypt the output of the processing job. The default is none. |

Response (`StartMLModelTransformJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The unique ID of the new model transform job. |
| `arn` | string | body |  | The ARN of the model transform job. |
| `creationTimeInMillis` | long | body |  | The creation time of the model transform job, in milliseconds. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClientTimeoutException`](shapes-1.md#clienttimeoutexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingParameterException`](shapes-1.md#missingparameterexception), [`MLResourceNotFoundException`](shapes-1.md#mlresourcenotfoundexception), [`PreconditionsFailedException`](shapes-1.md#preconditionsfailedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/neptunedata/service/2023-08-01/neptunedata-2023-08-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/neptunedata/2023-08-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `GetMLDataProcessingJob` says "neptune-db:neptune-db:GetMLDataProcessingJobStatus"; the IAM action is `neptune-db:GetMLDataProcessingJobStatus` with a single `neptune-db:` prefix: the user guide page lists it under that name, says that Neptune data-access actions have the prefix `neptune-db:`, and the Service Authorization Reference (Amazon Neptune, service prefix `neptune-db`) lists `GetMLDataProcessingJobStatus` as an action of that service; the model text repeats the prefix. The Amazon Neptune User Guide (IAM actions for data access in Amazon Neptune) (https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html, retrieved 2026-12-19) states "`GetMLDataProcessingJobStatus` allows a user to check the status of a Neptune ML data processing job.". The page shows the corrected text "Retrieves information about a specified data processing job. See [The `dataprocessing` command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-dataprocessing.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:GetMLDataProcessingJobStatus](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#getmldataprocessingjobstatus) IAM action in that cluster." instead of the model text.
- Corrected from the official docs: the model documentation of `ListMLModelTrainingJobs` says "neptune-db:neptune-db:ListMLModelTrainingJobs"; the IAM action is `neptune-db:ListMLModelTrainingJobs` with a single `neptune-db:` prefix: the user guide page lists it under that name, says that Neptune data-access actions have the prefix `neptune-db:`, and the Service Authorization Reference (Amazon Neptune, service prefix `neptune-db`) lists `ListMLModelTrainingJobs` as an action of that service; the model text repeats the prefix; the link anchor is also `#listmlmodeltrainingjobs` (the page's own anchor for that action), not `#neptune-db:listmlmodeltrainingjobs`. The Amazon Neptune User Guide (IAM actions for data access in Amazon Neptune) (https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html, retrieved 2026-12-19) states "`ListMLModelTrainingJobs` allows a user to list all the Neptune ML model training jobs.". The page shows the corrected text "Lists Neptune ML model-training jobs. See [Model training using the `modeltraining` command](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-api-modeltraining.html).<br>When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the [neptune-db:ListMLModelTrainingJobs](https://docs.aws.amazon.com/neptune/latest/userguide/iam-dp-actions.html#listmlmodeltrainingjobs) IAM action in that cluster." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptunedata/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

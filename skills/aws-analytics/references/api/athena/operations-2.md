---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/athena/service/2017-05-18/athena-2017-05-18.json
---

# Amazon Athena operations (athena) (part 2/2)

## Signature / Usage

Operations of `athena` (sdkId `Athena`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `StartCalculationExecution`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonAthena.StartCalculationExecution
```

## Options / Props

### `StartCalculationExecution`

- Submits calculations for execution within a session. You can supply the code to run as an inline code block within the request.<br>Note:<br>The request syntax requires the StartCalculationExecutionRequest$CodeBlock parameter or the CalculationConfiguration$CodeBlock parameter, but not both. Because CalculationConfiguration$CodeBlock is deprecated, use the StartCalculationExecutionRequest$CodeBlock parameter instead.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.StartCalculationExecution`
- CLI: `aws athena start-calculation-execution`
- boto3: `start_calculation_execution` (client `athena`)
- IAM actions: `athena:StartCalculationExecution`

Request (`StartCalculationExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | yes | length 1..256 | The session ID. |
| `Description` | string | no | length 1..1024 | A description of the calculation. |
| `CalculationConfiguration` | [CalculationConfiguration](shapes-1.md#calculationconfiguration) | no | deprecated: Structure is deprecated. | Contains configuration information for the calculation. |
| `CodeBlock` | string | no | length 0..68000 | A string that contains the code of the calculation. Use this parameter instead of CalculationConfiguration$CodeBlock, which is deprecated. |
| `ClientRequestToken` | string | no | length 32..128 | A unique case-sensitive string used to ensure the request to create the calculation is idempotent (executes only once). If another `StartCalculationExecutionRequest` is received, the same response is returned and another calculation is not created. If a parameter has changed, an error is returned.<br>Important:<br>This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services SDK for Java) auto-generate the token for users. If you are not using the Amazon Web Services SDK or the Amazon Web Services CLI, you must provide this token or the action will fail. |

Response (`StartCalculationExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CalculationExecutionId` | string | length 1..36 | The calculation execution UUID. |
| `State` | [CalculationExecutionState](shapes-1.md#calculationexecutionstate) |  | `CREATING` - The calculation is in the process of being created.<br>`CREATED` - The calculation has been created and is ready to run.<br>`QUEUED` - The calculation has been queued for processing.<br>`RUNNING` - The calculation is running.<br>`CANCELING` - A request to cancel the calculation has been received and the system is working to stop it.<br>`CANCELED` - The calculation is no longer running as the result of a cancel request.<br>`COMPLETED` - The calculation has completed without error.<br>`FAILED` - The calculation failed and is no longer running. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartQueryExecution`

- Runs the SQL query statements contained in the `Query`. Requires you to have access to the workgroup in which the query ran. Running queries against an external catalog requires GetDataCatalog permission to the catalog. For code samples using the Amazon Web Services SDK for Java, see [Examples and Code Samples](http://docs.aws.amazon.com/athena/latest/ug/code-samples.html) in the Amazon Athena User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.StartQueryExecution`
- CLI: `aws athena start-query-execution`
- boto3: `start_query_execution` (client `athena`)
- IAM actions: `athena:StartQueryExecution`
- Idempotent

Request (`StartQueryExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryString` | string | yes | length 1..262144 | The SQL query statements to be executed. |
| `ClientRequestToken` | string | no | length 32..128 | A unique case-sensitive string used to ensure the request to create the query is idempotent (executes only once). If another `StartQueryExecution` request is received, the same response is returned and another query is not created. An error is returned if a parameter, such as `QueryString`, has changed. A call to `StartQueryExecution` that uses a previous client request token returns the same `QueryExecutionId` even if the requester doesn't have permission on the tables specified in `QueryString`.<br>Important:<br>This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services SDK for Java) auto-generate the token for users. If you are not using the Amazon Web Services SDK or the Amazon Web Services CLI, you must provide this token or the action will fail. |
| `QueryExecutionContext` | [QueryExecutionContext](shapes-1.md#queryexecutioncontext) | no |  | The database within which the query executes. |
| `ResultConfiguration` | [ResultConfiguration](shapes-1.md#resultconfiguration) | no |  | Specifies information about where and how to save the results of the query execution. If the query runs in a workgroup, then workgroup's settings may override query settings. This affects the query results location. The workgroup settings override is specified in EnforceWorkGroupConfiguration (true/false) in the WorkGroupConfiguration. See WorkGroupConfiguration$EnforceWorkGroupConfiguration. |
| `WorkGroup` | string | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup in which the query is being started. |
| `ExecutionParameters` | list<string> | no | length 1.. | A list of values for the parameters in a query. The values are applied sequentially to the parameters in the query in the order in which the parameters occur. |
| `ResultReuseConfiguration` | [ResultReuseConfiguration](shapes-1.md#resultreuseconfiguration) | no |  | Specifies the query result reuse behavior for the query. |
| `EngineConfiguration` | [EngineConfiguration](shapes-1.md#engineconfiguration) | no |  | The engine configuration for the workgroup, which includes the minimum/maximum number of Data Processing Units (DPU) that queries should use when running in provisioned capacity. If not specified, Athena uses default values (Default value for min is 4 and for max is Minimum of 124 and allocated DPUs).<br>To specify minimum and maximum DPU values for Capacity Reservations queries, the workgroup containing `EngineConfiguration` should have the following values: The name of the `Classifications` should be `athena-query-engine-properties`, with the only allowed properties as `max-dpu-count` and `min-dpu-count`.<br>Note: When using StartQueryExecution, only the Classifications field applies. Do not specify the other fields (AdditionalConfigs, CoordinatorDpuSize, DefaultExecutorDpuSize, MaxConcurrentDpus, and SparkProperties), as these are used only with StartSession to configure Apache Spark-based sessions. |

Response (`StartQueryExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueryExecutionId` | string | length 1..128; pattern `^\S+$` | The unique ID of the query that ran as a result of this request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `StartSession`

- Creates a session for running calculations within a workgroup. The session is ready when it reaches an `IDLE` state.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.StartSession`
- CLI: `aws athena start-session`
- boto3: `start_session` (client `athena`)
- IAM actions: `athena:ListTagsForResource`, `athena:StartSession`, `athena:TagResource`, `iam:PassRole`

Request (`StartSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 1..1024 | The session description. |
| `WorkGroup` | string | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The workgroup to which the session belongs. |
| `EngineConfiguration` | [EngineConfiguration](shapes-1.md#engineconfiguration) | yes |  | Contains engine data processing unit (DPU) configuration settings and parameter mappings. |
| `ExecutionRole` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the execution role used to access user resources for Spark sessions and Identity Center enabled workgroups. This property applies only to Spark enabled workgroups and Identity Center enabled workgroups. |
| `MonitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | no |  | Contains the configuration settings for managed log persistence, delivering logs to Amazon S3 buckets, Amazon CloudWatch log groups etc. |
| `NotebookVersion` | string | no | length 1..128 | The notebook version. This value is supplied automatically for notebook sessions in the Athena console and is not required for programmatic session access. The only valid notebook version is `Athena notebook version 1`. If you specify a value for `NotebookVersion`, you must also specify a value for `NotebookId`. See EngineConfiguration$AdditionalConfigs. |
| `SessionIdleTimeoutInMinutes` | integer | no | range 1..480 | The idle timeout in minutes for the session. |
| `ClientRequestToken` | string | no | length 32..128 | A unique case-sensitive string used to ensure the request to create the session is idempotent (executes only once). If another `StartSessionRequest` is received, the same response is returned and another session is not created. If a parameter has changed, an error is returned.<br>Important:<br>This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services SDK for Java) auto-generate the token for users. If you are not using the Amazon Web Services SDK or the Amazon Web Services CLI, you must provide this token or the action will fail. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of comma separated tags to add to the session that is created. |
| `CopyWorkGroupTags` | boolean | no |  | Copies the tags from the Workgroup to the Session when. |

Response (`StartSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SessionId` | string | length 1..256 | The session ID. |
| `State` | [SessionState](shapes-1.md#sessionstate) |  | The state of the session. A description of each state follows.<br>`CREATING` - The session is being started, including acquiring resources.<br>`CREATED` - The session has been started.<br>`IDLE` - The session is able to accept a calculation.<br>`BUSY` - The session is processing another task and is unable to accept a calculation.<br>`TERMINATING` - The session is in the process of shutting down.<br>`TERMINATED` - The session and its resources are no longer running.<br>`DEGRADED` - The session has no healthy coordinators.<br>`FAILED` - Due to a failure, the session and its resources are no longer running. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`SessionAlreadyExistsException`](shapes-1.md#sessionalreadyexistsexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `StopCalculationExecution`

- Requests the cancellation of a calculation. A `StopCalculationExecution` call on a calculation that is already in a terminal state (for example, `STOPPED`, `FAILED`, or `COMPLETED`) succeeds but has no effect.<br>Note:<br>Cancelling a calculation is done on a best effort basis. If a calculation cannot be cancelled, you can be charged for its completion. If you are concerned about being charged for a calculation that cannot be cancelled, consider terminating the session in which the calculation is running.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.StopCalculationExecution`
- CLI: `aws athena stop-calculation-execution`
- boto3: `stop_calculation_execution` (client `athena`)
- IAM actions: `athena:StopCalculationExecution`

Request (`StopCalculationExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CalculationExecutionId` | string | yes | length 1..36 | The calculation execution UUID. |

Response (`StopCalculationExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `State` | [CalculationExecutionState](shapes-1.md#calculationexecutionstate) |  | `CREATING` - The calculation is in the process of being created.<br>`CREATED` - The calculation has been created and is ready to run.<br>`QUEUED` - The calculation has been queued for processing.<br>`RUNNING` - The calculation is running.<br>`CANCELING` - A request to cancel the calculation has been received and the system is working to stop it.<br>`CANCELED` - The calculation is no longer running as the result of a cancel request.<br>`COMPLETED` - The calculation has completed without error.<br>`FAILED` - The calculation failed and is no longer running. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StopQueryExecution`

- Stops a query execution. Requires you to have access to the workgroup in which the query ran.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.StopQueryExecution`
- CLI: `aws athena stop-query-execution`
- boto3: `stop_query_execution` (client `athena`)
- IAM actions: `athena:StopQueryExecution`
- Idempotent

Request (`StopQueryExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryExecutionId` | string | yes | length 1..128; pattern `^\S+$` | The unique ID of the query execution to stop. |

Response (`StopQueryExecutionOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `TagResource`

- Adds one or more tags to an Athena resource. A tag is a label that you assign to a resource. Each tag consists of a key and an optional value, both of which you define. For example, you can use tags to categorize Athena workgroups, data catalogs, or capacity reservations by purpose, owner, or environment. Use a consistent set of tag keys to make it easier to search and filter the resources in your account. For best practices, see [Tagging Best Practices](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html). Tag keys can be from 1 to 128 UTF-8 Unicode characters, and tag values can be from 0 to 256 UTF-8 Unicode characters. Tags can use letters and numbers representable in UTF-8, and the following characters: + - = . \_ : / @. Tag keys and values are case-sensitive. Tag keys must be unique per resource. If you specify more than one tag, separate them by commas.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.TagResource`
- CLI: `aws athena tag-resource`
- boto3: `tag_resource` (client `athena`)
- IAM actions: `athena:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | Specifies the ARN of the Athena resource to which tags are to be added. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | A collection of one or more tags, separated by commas, to be added to an Athena resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TerminateSession`

- Terminates an active session. A `TerminateSession` call on a session that is already inactive (for example, in a `FAILED`, `TERMINATED` or `TERMINATING` state) succeeds but has no effect. Calculations running in the session when `TerminateSession` is called are forcefully stopped, but may display as `FAILED` instead of `STOPPED`.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.TerminateSession`
- CLI: `aws athena terminate-session`
- boto3: `terminate_session` (client `athena`)
- IAM actions: `athena:TerminateSession`

Request (`TerminateSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | yes | length 1..256 | The session ID. |

Response (`TerminateSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `State` | [SessionState](shapes-1.md#sessionstate) |  | The state of the session. A description of each state follows.<br>`CREATING` - The session is being started, including acquiring resources.<br>`CREATED` - The session has been started.<br>`IDLE` - The session is able to accept a calculation.<br>`BUSY` - The session is processing another task and is unable to accept a calculation.<br>`TERMINATING` - The session is in the process of shutting down.<br>`TERMINATED` - The session and its resources are no longer running.<br>`DEGRADED` - The session has no healthy coordinators.<br>`FAILED` - Due to a failure, the session and its resources are no longer running. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Removes one or more tags from an Athena resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.UntagResource`
- CLI: `aws athena untag-resource`
- boto3: `untag_resource` (client `athena`)
- IAM actions: `athena:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | Specifies the ARN of the resource from which tags are to be removed. |
| `TagKeys` | list<string> | yes |  | A comma-separated list of one or more tag keys whose tags are to be removed from the specified resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateCapacityReservation`

- Updates the number of requested data processing units for the capacity reservation with the specified name.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.UpdateCapacityReservation`
- CLI: `aws athena update-capacity-reservation`
- boto3: `update_capacity_reservation` (client `athena`)
- IAM actions: `athena:UpdateCapacityReservation`

Request (`UpdateCapacityReservationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetDpus` | integer | yes | range 4.. | The new number of requested data processing units. |
| `Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9._-]+$` | The name of the capacity reservation. |

Response (`UpdateCapacityReservationOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateDataCatalog`

- Updates the data catalog that has the specified name.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.UpdateDataCatalog`
- CLI: `aws athena update-data-catalog`
- boto3: `update_data_catalog` (client `athena`)
- IAM actions: `athena:UpdateDataCatalog`

Request (`UpdateDataCatalogInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data catalog to update. The catalog name must be unique for the Amazon Web Services account and can use a maximum of 127 alphanumeric, underscore, at sign, or hyphen characters. The remainder of the length constraint of 256 is reserved for use by Athena. |
| `Type` | [DataCatalogType](shapes-1.md#datacatalogtype) | yes |  | Specifies the type of data catalog to update. Specify `LAMBDA` for a federated catalog, `HIVE` for an external hive metastore, or `GLUE` for an Glue Data Catalog. |
| `Description` | string | no | length 1..1024 | New or modified text that describes the data catalog. |
| `Parameters` | map<string, string> | no |  | Specifies the Lambda function or functions to use for updating the data catalog. This is a mapping whose values depend on the catalog type.<br>- For the `HIVE` data catalog type, use the following syntax. The `metadata-function` parameter is required. `The sdk-version` parameter is optional and defaults to the currently supported version.<br>`metadata-function=lambda_arn, sdk-version=version_number`<br>- For the `LAMBDA` data catalog type, use one of the following sets of required parameters, but not both.<br>- If you have one Lambda function that processes metadata and another for reading the actual data, use the following syntax. Both parameters are required.<br>`metadata-function=lambda_arn, record-function=lambda_arn`<br>- If you have a composite Lambda function that processes both metadata and data, use the following syntax to specify your Lambda function.<br>`function=lambda_arn` |

Response (`UpdateDataCatalogOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateNamedQuery`

- Updates a NamedQuery object. The database or workgroup cannot be updated.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.UpdateNamedQuery`
- CLI: `aws athena update-named-query`
- boto3: `update_named_query` (client `athena`)
- IAM actions: `athena:UpdateNamedQuery`
- Idempotent

Request (`UpdateNamedQueryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamedQueryId` | string | yes | length 1..128; pattern `^\S+$` | The unique identifier (UUID) of the query. |
| `Name` | string | yes | length 1..128 | The name of the query. |
| `Description` | string | no | length 0..1024 | The query description. |
| `QueryString` | string | yes | length 1..262144 | The contents of the query with all query statements. |

Response (`UpdateNamedQueryOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateNotebook`

- Updates the contents of a Spark notebook.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.UpdateNotebook`
- CLI: `aws athena update-notebook`
- boto3: `update_notebook` (client `athena`)
- IAM actions: `athena:UpdateNotebook`

Request (`UpdateNotebookInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookId` | string | yes | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the notebook to update. |
| `Payload` | string | yes | length 1..10485760 | The updated content for the notebook. |
| `Type` | [NotebookType](shapes-1.md#notebooktype) | yes |  | The notebook content type. Currently, the only valid type is `IPYNB`. |
| `SessionId` | string | no | length 1..256 | The active notebook session ID. Required if the notebook has an active session. |
| `ClientRequestToken` | string | no | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique case-sensitive string used to ensure the request to create the notebook is idempotent (executes only once).<br>Important:<br>This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services SDK for Java) auto-generate the token for you. If you are not using the Amazon Web Services SDK or the Amazon Web Services CLI, you must provide this token or the action will fail. |

Response (`UpdateNotebookOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateNotebookMetadata`

- Updates the metadata for a notebook.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.UpdateNotebookMetadata`
- CLI: `aws athena update-notebook-metadata`
- boto3: `update_notebook_metadata` (client `athena`)
- IAM actions: `athena:UpdateNotebookMetadata`

Request (`UpdateNotebookMetadataInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookId` | string | yes | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the notebook to update the metadata for. |
| `ClientRequestToken` | string | no | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique case-sensitive string used to ensure the request to create the notebook is idempotent (executes only once).<br>Important:<br>This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services SDK for Java) auto-generate the token for you. If you are not using the Amazon Web Services SDK or the Amazon Web Services CLI, you must provide this token or the action will fail. |
| `Name` | string | yes | length 1..255; pattern `^(?!.*[/:\\])[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]+$` | The name to update the notebook to. |

Response (`UpdateNotebookMetadataOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdatePreparedStatement`

- Updates a prepared statement.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.UpdatePreparedStatement`
- CLI: `aws athena update-prepared-statement`
- boto3: `update_prepared_statement` (client `athena`)
- IAM actions: `athena:UpdatePreparedStatement`

Request (`UpdatePreparedStatementInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatementName` | string | yes | length 1..256; pattern `^[a-zA-Z_][a-zA-Z0-9_@:]{1,256}$` | The name of the prepared statement. |
| `WorkGroup` | string | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The workgroup for the prepared statement. |
| `QueryStatement` | string | yes | length 1..262144 | The query string for the prepared statement. |
| `Description` | string | no | length 1..1024 | The description of the prepared statement. |

Response (`UpdatePreparedStatementOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateSystemTableConfiguration`

- Updates the account-level system tables configuration. If no configuration exists, use CreateSystemTableConfiguration to create one. Fields that you omit retain their current values.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.UpdateSystemTableConfiguration`
- CLI: `aws athena update-system-table-configuration`
- boto3: `update_system_table_configuration` (client `athena`)
- IAM actions: `athena:UpdateSystemTableConfiguration`
- Idempotent

Request (`UpdateSystemTableConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | [SystemTableName](shapes-1.md#systemtablename) | yes |  | The system table configuration to update. The only accepted value is `ALL`. |
| `KmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:kms:[a-z0-9\-]+:\d{12}:(key/(mrk-)?[0-9a-f\-]+\|alias/[a-zA-Z0-9/_\-]+)$` | The Amazon Resource Name (ARN) of the AWS Key Management Service (AWS KMS) key to use for encrypting the system table data. The encryption key is immutable while the system table exists, so a change takes effect only after the table has been deleted. |

Response (`UpdateSystemTableConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableName` | [SystemTableName](shapes-1.md#systemtablename) |  | The system table configuration. Always `ALL`. |
| `KmsKeyArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:kms:[a-z0-9\-]+:\d{12}:(key/(mrk-)?[0-9a-f\-]+\|alias/[a-zA-Z0-9/_\-]+)$` | The Amazon Resource Name (ARN) of the AWS Key Management Service (AWS KMS) key used for encrypting the system table data. |
| `CreatedAt` | timestamp |  | The date and time the system table configuration was created. |
| `LastModifiedAt` | timestamp |  | The date and time the system table configuration was last modified. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateWorkGroup`

- Updates the workgroup with the specified name. The workgroup's name cannot be changed. Only `ConfigurationUpdates` can be specified.
- HTTP: `POST /` with `X-Amz-Target: AmazonAthena.UpdateWorkGroup`
- CLI: `aws athena update-work-group`
- boto3: `update_work_group` (client `athena`)
- IAM actions: `athena:UpdateWorkGroup`, `iam:PassRole`

Request (`UpdateWorkGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkGroup` | string | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The specified workgroup that will be updated. |
| `Description` | string | no | length 0..1024 | The workgroup description. |
| `ConfigurationUpdates` | [WorkGroupConfigurationUpdates](shapes-1.md#workgroupconfigurationupdates) | no |  | Contains configuration updates for an Athena SQL workgroup. |
| `State` | [WorkGroupState](shapes-1.md#workgroupstate) | no |  | The workgroup state that will be updated for the given workgroup. |

Response (`UpdateWorkGroupOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/athena/service/2017-05-18/athena-2017-05-18.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: the model description of the operation `StartCalculationExecution` says "The request syntax requires the StartCalculationExecutionRequest$CodeBlock parameter or the CalculationConfiguration$CodeBlock parameter, but not both. Because CalculationConfiguration$CodeBlock is deprecated, use the StartCalculationExecutionRequest$CodeBlock parameter instead." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: input members of the operation `StartCalculationExecution`: `CalculationConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Structure is deprecated.").
- Mentions deprecation: input members of the operation `StartCalculationExecution`: the model description of `CodeBlock` says "A string that contains the code of the calculation. Use this parameter instead of CalculationConfiguration$CodeBlock, which is deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_athena.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/athena/2017-05-18/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/athena/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

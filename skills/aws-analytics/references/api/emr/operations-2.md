---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr/service/2009-03-31/emr-2009-03-31.json
---

# Amazon EMR operations (emr) (part 2/2)

## Signature / Usage

Operations of `emr` (sdkId `EMR`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `StartNotebookExecution`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: ElasticMapReduce.StartNotebookExecution
```

## Options / Props

### `StartNotebookExecution`

- Starts a notebook execution.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.StartNotebookExecution`
- CLI: `aws emr start-notebook-execution`
- boto3: `start_notebook_execution` (client `emr`)
- IAM actions: `elasticmapreduce:AddTags`, `elasticmapreduce:StartNotebookExecution`, `iam:PassRole`

Request (`StartNotebookExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EditorId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the Amazon EMR Notebook to use for notebook execution. |
| `RelativePath` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The path and file name of the notebook file for this execution, relative to the path specified for the Amazon EMR Notebook. For example, if you specify a path of `s3://MyBucket/MyNotebooks` when you create an Amazon EMR Notebook for a notebook with an ID of `e-ABCDEFGHIJK1234567890ABCD` (the `EditorID` of this request), and you specify a `RelativePath` of `my_notebook_executions/notebook_execution.ipynb`, the location of the file for the notebook execution is `s3://MyBucket/MyNotebooks/e-ABCDEFGHIJK1234567890ABCD/my_notebook_executions/notebook_execution.ipynb`. |
| `NotebookExecutionName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An optional name for the notebook execution. |
| `NotebookParams` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Input parameters in JSON format passed to the Amazon EMR Notebook at runtime for execution. |
| `ExecutionEngine` | [ExecutionEngineConfig](shapes-1.md#executionengineconfig) | yes |  | Specifies the execution engine (cluster) that runs the notebook execution. |
| `ServiceRole` | string | yes | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name or ARN of the IAM role that is used as the service role for Amazon EMR (the Amazon EMR role) for the notebook execution. |
| `NotebookInstanceSecurityGroupId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the Amazon EC2 security group to associate with the Amazon EMR Notebook for this notebook execution. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags associated with a notebook execution. Tags are user-defined key-value pairs that consist of a required key string with a maximum of 128 characters and an optional value string with a maximum of 256 characters. |
| `NotebookS3Location` | [NotebookS3LocationFromInput](shapes-1.md#notebooks3locationfrominput) | no |  | The Amazon S3 location for the notebook execution input. |
| `OutputNotebookS3Location` | [OutputNotebookS3LocationFromInput](shapes-1.md#outputnotebooks3locationfrominput) | no |  | The Amazon S3 location for the notebook execution output. |
| `OutputNotebookFormat` | [OutputNotebookFormat](shapes-1.md#outputnotebookformat) | no |  | The output format for the notebook execution. |
| `EnvironmentVariables` | map<string, string> | no |  | The environment variables associated with the notebook execution. |

Response (`StartNotebookExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NotebookExecutionId` | string | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the notebook execution. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `StartSession`

- Creates and starts a new Spark Connect session on the specified cluster. The cluster must be in the `RUNNING` or `WAITING` state and have sessions enabled. This operation is supported in Amazon EMR Spark 8.0.0 and later.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.StartSession`
- CLI: `aws emr start-session`
- boto3: `start_session` (client `emr`)
- IAM actions: `elasticmapreduce:AddTags`, `elasticmapreduce:StartSession`, `iam:PassRole`

Request (`StartSessionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An optional name for the session. |
| `ClusterId` | string | yes | length 0..256 | The ID of the cluster on which to start the session. |
| `ExecutionRoleArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::(\d{12})?:(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The execution role ARN for the session. Amazon EMR uses this role to access Amazon Web Services resources on your behalf during session execution. |
| `EngineConfigurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | The configuration overrides for the session. Only runtime configuration overrides are supported. |
| `MonitoringConfiguration` | [SessionMonitoringConfiguration](shapes-1.md#sessionmonitoringconfiguration) | no |  | The monitoring configuration that controls where session logs are published, such as Amazon S3, CloudWatch, or managed logging. |
| `SessionIdleTimeoutInMinutes` | long | no |  | The idle timeout, in minutes. If the session is idle for this duration, Amazon EMR EC2 automatically terminates it. |
| `ClientRequestToken` | string | no | length 1..36 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client request token, the service returns the original response without performing the operation again. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tags to assign to the session. |

Response (`StartSessionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 0..256 | The output contains the ID of the session. |
| `ClusterId` | string | length 0..256 | The ID of the cluster that the session was started on. |
| `Arn` | string | length 20..2048 | The output contains the ARN of the session. |
| `AccountId` | string | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Web Services account ID that owns the session. |
| `State` | [SessionState](shapes-1.md#sessionstate) |  | The state of the session at the time the request returned. When a session is first created, it enters the `SUBMITTED` state. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `StopNotebookExecution`

- Stops a notebook execution.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.StopNotebookExecution`
- CLI: `aws emr stop-notebook-execution`
- boto3: `stop_notebook_execution` (client `emr`)
- IAM actions: `elasticmapreduce:StopNotebookExecution`

Request (`StopNotebookExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookExecutionId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the notebook execution. |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `TerminateJobFlows`

- TerminateJobFlows shuts a list of clusters (job flows) down. When a job flow is shut down, any step not yet completed is canceled and the Amazon EC2 instances on which the cluster is running are stopped. Any log files not already saved are uploaded to Amazon S3 if a LogUri was specified when the cluster was created.<br>The maximum number of clusters allowed is 10. The call to `TerminateJobFlows` is asynchronous. Depending on the configuration of the cluster, it may take up to 1-5 minutes for the cluster to completely terminate and release allocated resources, such as Amazon EC2 instances.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.TerminateJobFlows`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `terminate_job_flows` (client `emr`)
- IAM actions: `elasticmapreduce:TerminateJobFlows`

Request (`TerminateJobFlowsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobFlowIds` | list<string> | yes |  | A list of job flows to be shut down. |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `TerminateSession`

- Terminates an active session. After you call this operation, the session enters the `TERMINATING` state and then transitions to `TERMINATED`.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.TerminateSession`
- CLI: `aws emr terminate-session`
- boto3: `terminate_session` (client `emr`)
- IAM actions: `elasticmapreduce:TerminateSession`

Request (`TerminateSessionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The ID of the cluster that the session belongs to. |
| `SessionId` | string | yes | length 0..256 | The ID of the session to terminate. |

Response (`TerminateSessionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterId` | string | length 0..256 | The ID of the cluster that the session belonged to. |
| `SessionId` | string | length 0..256 | The ID of the terminated session. |
| `State` | [SessionState](shapes-1.md#sessionstate) |  | The state of the session after the terminate request has been accepted. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateStudio`

- Updates an Amazon EMR Studio configuration, including attributes such as name, description, and subnets.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.UpdateStudio`
- CLI: `aws emr update-studio`
- boto3: `update_studio` (client `emr`)
- IAM actions: `elasticmapreduce:UpdateStudio`, `iam:PassRole`

Request (`UpdateStudioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio to update. |
| `Name` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A descriptive name for the Amazon EMR Studio. |
| `Description` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A detailed description to assign to the Amazon EMR Studio. |
| `SubnetIds` | list<string> | no |  | A list of subnet IDs to associate with the Amazon EMR Studio. The list can include new subnet IDs, but must also include all of the subnet IDs previously associated with the Studio. The list order does not matter. A Studio can have a maximum of 5 subnets. The subnets must belong to the same VPC as the Studio. |
| `DefaultS3Location` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 location to back up Workspaces and notebook files for the Amazon EMR Studio. |
| `EncryptionKeyArn` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The KMS key identifier (ARN) used to encrypt Amazon EMR Studio workspace and notebook files when backed up to Amazon S3. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateStudioSessionMapping`

- Updates the session policy attached to the user or group for the specified Amazon EMR Studio.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.UpdateStudioSessionMapping`
- CLI: `aws emr update-studio-session-mapping`
- boto3: `update_studio_session_mapping` (client `emr`)
- IAM actions: `elasticmapreduce:UpdateStudioSessionMapping`

Request (`UpdateStudioSessionMappingInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio. |
| `IdentityId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The globally unique identifier (GUID) of the user or group. For more information, see [UserId](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_User.html#singlesignon-Type-User-UserId) and [GroupId](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Group.html#singlesignon-Type-Group-GroupId) in the IAM Identity Center Identity Store API Reference. Either `IdentityName` or `IdentityId` must be specified. |
| `IdentityName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the user or group to update. For more information, see [UserName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_User.html#singlesignon-Type-User-UserName) and [DisplayName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Group.html#singlesignon-Type-Group-DisplayName) in the IAM Identity Center Identity Store API Reference. Either `IdentityName` or `IdentityId` must be specified. |
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | yes |  | Specifies whether the identity to update is a user or a group. |
| `SessionPolicyArn` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the session policy to associate with the specified user or group. |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr/service/2009-03-31/emr-2009-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/emr/2009-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 2 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

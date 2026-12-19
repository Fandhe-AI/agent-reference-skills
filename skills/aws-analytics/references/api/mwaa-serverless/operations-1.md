---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mwaa-serverless/service/2024-07-26/mwaa-serverless-2024-07-26.json
---

# AmazonMWAAServerless operations (mwaa-serverless)

## Signature / Usage

Operations of `mwaa-serverless` (sdkId `MWAA Serverless`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateAirflowUiUrl`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonMWAAServerless.CreateAirflowUiUrl
```

## Options / Props

### `CreateAirflowUiUrl`

- Creates a launch URL that opens the Apache Airflow UI for your workflows in Amazon Managed Workflows for Apache Airflow Serverless. The UI shows the workflows in your account in the current AWS Region. To start a UI session, open the URL in a browser before it expires.<br>The UI runs with the permissions of the IAM identity that you use to call this operation. You see only the workflows, workflow runs, and logs that the identity can read, and you can start a workflow run only if the identity has permission to start one.<br>The UI session uses the caller's permissions. The session works only from the network address that opened the URL. It ends at `SessionExpiresAt` or when you sign out from the UI.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.CreateAirflowUiUrl`
- CLI: `aws mwaa-serverless create-airflow-ui-url`
- boto3: `create_airflow_ui_url` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:CreateAirflowUiUrl`

Request (`CreateAirflowUiUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExpiresInSeconds` | integer | no | range 5..300 | Specifies the number of seconds that the launch URL stays valid. This value limits only the time to open the URL, not the length of the UI session. The default is 300. |
| `SessionDurationInSeconds` | integer | no | range 1..43200 | Specifies the number of seconds that the UI session lasts, starting from when you call this operation. The default is 43200 (12 hours). |

Response (`CreateAirflowUiUrlResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthorizedUrl` | string | length 1..2048; sensitive | The launch URL that opens the Airflow UI. Open it in a browser before `UrlExpiresAt`. The UI session uses the permissions of the identity that called this operation. |
| `SessionId` | string | length 32..32; pattern `^[a-z0-9]{32}$`; sensitive | The URL starts a UI session that has this identifier. |
| `UrlExpiresAt` | timestamp |  | The launch URL stops being valid at this time. The value is in ISO 8601 date-time format. |
| `SessionExpiresAt` | timestamp |  | The UI session ends at this time. The value is in ISO 8601 date-time format. After this time, create a new URL to open the UI again. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateWorkflow`

- Creates a new workflow in Amazon Managed Workflows for Apache Airflow Serverless. This operation initializes a workflow with the specified configuration including the workflow definition, execution role, and optional settings for encryption, logging, and networking. You must provide the workflow definition as a YAML file stored in Amazon S3 that defines the DAG structure using supported Amazon Web Services operators. Amazon Managed Workflows for Apache Airflow Serverless automatically creates the first version of the workflow and sets up the necessary execution environment with multi-tenant isolation and security controls.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.CreateWorkflow`
- CLI: `aws mwaa-serverless create-workflow`
- boto3: `create_workflow` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:CreateWorkflow`, `airflow-serverless:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateWorkflowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The name of the workflow. You must use unique workflow names within your Amazon Web Services account. The service generates a unique identifier that is appended to ensure temporal uniqueness across the account lifecycle. |
| `ClientToken` | string | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token prevents duplicate workflow creation requests. |
| `DefinitionS3Location` | [DefinitionS3Location](shapes-1.md#definitions3location) | yes |  | The Amazon S3 location where the workflow definition file is stored. This must point to a valid YAML file that defines the workflow structure using supported Amazon Web Services operators and tasks. Amazon Managed Workflows for Apache Airflow Serverless takes a snapshot of the definition at creation time, so subsequent changes to the Amazon S3 object will not affect the workflow unless you create a new version. In your YAML definition, include task dependencies, scheduling information, and operator configurations that are compatible with the Amazon Managed Workflows for Apache Airflow Serverless execution environment. |
| `Code` | [Code](shapes-1.md#code) | no |  | The location of code artifacts in Amazon S3 for the workflow. The service copies the code from this location at the time of the request. |
| `RoleArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:iam::[0-9]{12}:role(/[a-zA-Z0-9+=,.@_\-]{1,512})*?/[a-zA-Z0-9+=,.@_\-]{1,64}$` | The Amazon Resource Name (ARN) of the IAM role that Amazon Managed Workflows for Apache Airflow Serverless assumes when executing the workflow. This role must have the necessary permissions to access the required Amazon Web Services services and resources that your workflow tasks will interact with. The role is used for task execution in the isolated, multi-tenant environment and should follow the principle of least privilege. Amazon Managed Workflows for Apache Airflow Serverless validates role access during workflow creation but runtime permission checks are performed by the target services. |
| `Description` | string | no | length 1..1024; pattern `^.+$` | An optional description of the workflow that you can use to provide additional context about the workflow's purpose and functionality. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The configuration for encrypting workflow data at rest and in transit. Specifies the encryption type and optional KMS key for customer-managed encryption. |
| `LoggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | no |  | The configuration for workflow logging. Specifies the CloudWatch log group where workflow execution logs are stored. Amazon Managed Workflows for Apache Airflow Serverless automatically exports worker logs and task-level information to the specified log group in your account using remote logging functionality. This provides comprehensive observability for debugging and monitoring workflow execution across the distributed, serverless environment. |
| `EngineVersion` | [EngineVersion](shapes-1.md#engineversion) | no |  | The version of the Amazon Managed Workflows for Apache Airflow Serverless engine that you want to use for this workflow. This determines the feature set, supported operators, and execution environment capabilities available to your workflow. Amazon Managed Workflows for Apache Airflow Serverless maintains backward compatibility across versions while introducing new features and improvements. Currently supports version 1 with plans for additional versions as the service evolves. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | Network configuration for the workflow execution environment, including VPC security groups and subnets for secure network access. When specified, Amazon Managed Workflows for Apache Airflow Serverless deploys ECS worker tasks in your customer VPC to provide secure connectivity to your resources. If not specified, tasks run in the service's default worker VPC with network isolation from other customers. This configuration enables secure access to VPC-only resources like RDS databases or private endpoints. |
| `Environment` | [Environment](shapes-1.md#environment) | no |  | The environment variables to set for tasks in the workflow. If you don't specify this parameter, the workflow has no environment variables. |
| `Tags` | map<string, string> | no | length 0..50 | A map of tags to assign to the workflow resource. Tags are key-value pairs that are used for resource organization and cost allocation. |
| `TriggerMode` | string | no | length 1..255; pattern `^.*$` | The trigger mode for the workflow execution. |
| `OnBehalfOf` | [OnBehalfOfIdentity](shapes-1.md#onbehalfofidentity) | no |  | Specifies whether scheduled runs of the workflow carry your identity context in addition to the execution role. Identity context is information about your user identity that Amazon Web Services propagates with your credentials, for example when you sign in through IAM Identity Center. Specify one of the following values:<br>- `EXECUTION_ROLE` – If you specify this value, scheduled runs use only the execution role that you specify in `RoleArn`. This is the default value.<br>- `ORIGIN_IDENTITY` – If you specify this value, scheduled runs use the execution role that you specify in `RoleArn`, with your identity context attached. To use this value, the workflow definition must include a schedule. The credentials that you sign the request with must also include identity context.<br>If you don't specify this parameter, scheduled runs use `EXECUTION_ROLE`. |

Response (`CreateWorkflowResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkflowArn` | string | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the newly created workflow. This ARN uniquely identifies the workflow resource. |
| `CreatedAt` | timestamp |  | The timestamp when the workflow was created, in ISO 8601 date-time format. |
| `RevisionId` | string |  | A unique identifier for this revision of the workflow configuration. This ID changes when the workflow is updated and you can use it for optimistic concurrency control in update operations. The revision ID helps prevent conflicting updates and ensures that updates are applied to the expected version of the workflow configuration. |
| `WorkflowStatus` | [WorkflowStatus](shapes-1.md#workflowstatus) |  | The current status of the workflow. Possible values are `READY` (workflow is ready to run) and `DELETING` (workflow is being deleted). |
| `WorkflowVersion` | string | length 32..32; pattern `^[a-z0-9]{32}$` | The version identifier of the workflow. This is a service-generated alphanumeric string that uniquely identifies this version of the workflow. Amazon Managed Workflows for Apache Airflow Serverless uses a version-first approach where each workflow can have multiple immutable versions, which allows you to maintain different configurations and roll back to previous versions as needed. The version identifier is used in ARNs and API operations to reference specific workflow versions. |
| `IsLatestVersion` | boolean |  | A Boolean flag that indicates whether this workflow version is the latest version of the workflow. |
| `Warnings` | list<string> |  | Warning messages generated during workflow creation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWorkflow`

- Deletes a workflow. By default, this operation deletes the workflow and all of its versions. To delete only a specific version, provide the `WorkflowVersion` parameter. This operation is permanent and can't be undone.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.DeleteWorkflow`
- CLI: `aws mwaa-serverless delete-workflow`
- boto3: `delete_workflow` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:DeleteWorkflow`
- Idempotent

Request (`DeleteWorkflowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow you want to delete. |
| `WorkflowVersion` | string | no | length 32..32; pattern `^[a-z0-9]{32}$` | Optional. The specific version of the workflow to delete. If not specified, all versions of the workflow are deleted. |

Response (`DeleteWorkflowResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkflowArn` | string | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the deleted workflow. |
| `WorkflowVersion` | string | length 32..32; pattern `^[a-z0-9]{32}$` | The version of the workflow that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTaskInstance`

- Retrieves detailed information about a specific task instance within a workflow run. Task instances represent individual tasks that are executed as part of a workflow in the Amazon Managed Workflows for Apache Airflow Serverless environment. Each task instance runs in an isolated ECS container with dedicated resources and security boundaries. The service tracks task execution state, retry attempts, and provides detailed timing and error information for troubleshooting and monitoring purposes.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.GetTaskInstance`
- CLI: `aws mwaa-serverless get-task-instance`
- boto3: `get_task_instance` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:GetTaskInstance`
- Read-only

Request (`GetTaskInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow that contains the task instance. |
| `TaskInstanceId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of the task instance to retrieve. |
| `RunId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of the workflow run that contains the task instance. |

Response (`GetTaskInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkflowArn` | string | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow that contains this task instance. |
| `RunId` | string | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of the workflow run that contains this task instance. |
| `TaskInstanceId` | string | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of this task instance. |
| `WorkflowVersion` | string | length 1..2048; pattern `^.+$` | The version of the workflow that contains this task instance. |
| `Status` | [TaskInstanceStatus](shapes-1.md#taskinstancestatus) |  | The current status of the task instance. |
| `DurationInSeconds` | integer |  | The duration of the task instance execution in seconds. This value is null if the task is not complete. |
| `OperatorName` | string | length 1..255; pattern `^.*$` | The name of the Apache Airflow operator used for this task instance. |
| `ModifiedAt` | timestamp |  | The timestamp when the task instance was last modified, in ISO 8601 date-time format. |
| `EndedAt` | timestamp |  | The timestamp when the task instance completed execution, in ISO 8601 date-time format. This value is null if the task is not complete. |
| `StartedAt` | timestamp |  | The timestamp when the task instance started execution, in ISO 8601 date-time format. This value is null if the task has not started. |
| `AttemptNumber` | integer |  | The attempt number for this task instance. |
| `ErrorMessage` | string | length 1..255; pattern `^.*$` | The error message if the task instance failed. This value is null if the task completed successfully. |
| `TaskId` | string | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of the task definition within the workflow. |
| `LogStream` | string | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The CloudWatch log stream name for this task instance execution. |
| `Xcom` | map<string, string> |  | Cross-communication data exchanged between tasks in the workflow execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetWorkflow`

- Retrieves detailed information about a workflow, including its configuration, status, and metadata.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.GetWorkflow`
- CLI: `aws mwaa-serverless get-workflow`
- boto3: `get_workflow` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:GetWorkflow`
- Read-only

Request (`GetWorkflowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow you want to retrieve. |
| `WorkflowVersion` | string | no | length 32..32; pattern `^[a-z0-9]{32}$` | Optional. The specific version of the workflow to retrieve. If not specified, the latest version is returned. |

Response (`GetWorkflowResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkflowArn` | string | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow. |
| `WorkflowVersion` | string | length 32..32; pattern `^[a-z0-9]{32}$` | The version identifier of the workflow. |
| `Name` | string | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The name of the workflow. |
| `Description` | string | length 1..1024; pattern `^.+$` | The description of the workflow. |
| `CreatedAt` | timestamp |  | The timestamp when the workflow was created, in ISO 8601 date-time format. |
| `ModifiedAt` | timestamp |  | The timestamp when the workflow was last modified, in ISO 8601 date-time format. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  | The encryption configuration for the workflow. |
| `LoggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) |  | The logging configuration for the workflow. |
| `EngineVersion` | [EngineVersion](shapes-1.md#engineversion) |  | The version of the Amazon Managed Workflows for Apache Airflow Serverless engine that this workflow uses. |
| `WorkflowStatus` | [WorkflowStatus](shapes-1.md#workflowstatus) |  | The current status of the workflow. |
| `DefinitionS3Location` | [DefinitionS3Location](shapes-1.md#definitions3location) |  | The Amazon S3 location of the workflow definition file. |
| `Code` | [Code](shapes-1.md#code) |  | The Amazon S3 location of the code artifacts provided during workflow creation or update. |
| `CodeSnapshottedAt` | timestamp |  | The time at which the code artifacts were copied for this workflow, in ISO 8601 date-time format. |
| `ScheduleConfiguration` | [ScheduleConfiguration](shapes-1.md#scheduleconfiguration) |  | The schedule configuration for the workflow. Only one version of a workflow can have an active schedule at any given time. |
| `RoleArn` | string | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:iam::[0-9]{12}:role(/[a-zA-Z0-9+=,.@_\-]{1,512})*?/[a-zA-Z0-9+=,.@_\-]{1,64}$` | The Amazon Resource Name (ARN) of the IAM role used for workflow execution. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) |  | The network configuration for the workflow execution environment. |
| `Environment` | [Environment](shapes-1.md#environment) |  | The environment variables that tasks in the workflow use during execution. |
| `TriggerMode` | string | length 1..255; pattern `^.*$` | The trigger mode for the workflow execution. |
| `WorkflowDefinition` | string | length 1..255; pattern `^.*$` | The workflow definition content. |
| `OnBehalfOf` | [OnBehalfOfDetails](shapes-1.md#onbehalfofdetails) |  | Details about the identity context that scheduled runs of the workflow carry in addition to the execution role. Amazon Managed Workflows for Apache Airflow Serverless returns this field only when the workflow has `OnBehalfOf` set to `ORIGIN_IDENTITY`. |
| `IdentityContextStatus` | [IdentityContextStatus](shapes-1.md#identitycontextstatus) |  | The status of the identity context that scheduled runs of the workflow carry. Amazon Managed Workflows for Apache Airflow Serverless returns this field only when the workflow has `OnBehalfOf` set to `ORIGIN_IDENTITY`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetWorkflowRun`

- Retrieves detailed information about a specific workflow run, including its status, execution details, and task instances.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.GetWorkflowRun`
- CLI: `aws mwaa-serverless get-workflow-run`
- boto3: `get_workflow_run` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:GetWorkflowRun`
- Read-only

Request (`GetWorkflowRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow that contains the run. |
| `RunId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of the workflow run to retrieve. |

Response (`GetWorkflowRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkflowArn` | string | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow that contains this run. |
| `WorkflowVersion` | string | length 1..2048; pattern `^.+$` | The version of the workflow that is used for this run. |
| `RunId` | string | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of this workflow run. |
| `RunType` | [RunType](shapes-1.md#runtype) |  | The type of workflow run. Values are `ON_DEMAND` (manually triggered) or `SCHEDULED` (automatically triggered by schedule). |
| `OverrideParameters` | map<string, document> | sensitive | Parameters that were overridden for this specific workflow run. |
| `RunDetail` | [WorkflowRunDetail](shapes-1.md#workflowrundetail) |  | Detailed information about the workflow run execution, including timing, status, and task instances. |
| `OnBehalfOf` | [OnBehalfOfDetails](shapes-1.md#onbehalfofdetails) |  | Details about the identity context that the workflow run carries in addition to the execution role. Amazon Managed Workflows for Apache Airflow Serverless returns this field only for runs that execute with identity context, such as scheduled runs of a workflow that has `OnBehalfOf` set to `ORIGIN_IDENTITY`. A run that you start with credentials that include identity context can also return this field, whatever the `OnBehalfOf` value of the workflow is. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists all tags that are associated with a specified Amazon Managed Workflows for Apache Airflow Serverless resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.ListTagsForResource`
- CLI: `aws mwaa-serverless list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the resource for which to list tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | map<string, string> | length 0..50 | A map of tags that are associated with the resource, where each tag consists of a key-value pair. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTaskInstances`

- Lists all task instances for a specific workflow run, with optional pagination support.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.ListTaskInstances`
- CLI: `aws mwaa-serverless list-task-instances`
- boto3: `list_task_instances` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:ListTaskInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `TaskInstances`
- Read-only

Request (`ListTaskInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow that contains the run. |
| `RunId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of the workflow run for which you want a list of task instances. |
| `MaxResults` | integer | no | range 1..100; model default `20` | The maximum number of task instances to return in a single response. |
| `NextToken` | string | no |  | The pagination token you need to use to retrieve the next set of results. This value is returned from a previous call to `ListTaskInstances`. |

Response (`ListTaskInstancesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskInstances` | list<[TaskInstanceSummary](shapes-1.md#taskinstancesummary)> |  | A list of task instance summaries for the specified workflow run. |
| `NextToken` | string |  | The pagination token you need to use to retrieve the next set of results. This value is null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWorkflowRuns`

- Lists all runs for a specified workflow, with optional pagination and filtering support.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.ListWorkflowRuns`
- CLI: `aws mwaa-serverless list-workflow-runs`
- boto3: `list_workflow_runs` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:ListWorkflowRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `WorkflowRuns`
- Read-only

Request (`ListWorkflowRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100; model default `20` | The maximum number of workflow runs to return in a single response. |
| `NextToken` | string | no |  | The pagination token you need to use to retrieve the next set of results. This value is returned from a previous call to `ListWorkflowRuns`. |
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow for which you want a list of runs. |
| `WorkflowVersion` | string | no | length 1..2048; pattern `^.+$` | Optional. The specific version of the workflow for which you want a list of runs. If not specified, runs for all versions are returned. |

Response (`ListWorkflowRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkflowRuns` | list<[WorkflowRunSummary](shapes-1.md#workflowrunsummary)> |  | A list of workflow run summaries for the specified workflow. |
| `NextToken` | string |  | The pagination token you need to use to retrieve the next set of results. This value is null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWorkflowVersions`

- Lists all versions of a specified workflow, with optional pagination support.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.ListWorkflowVersions`
- CLI: `aws mwaa-serverless list-workflow-versions`
- boto3: `list_workflow_versions` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:ListWorkflowVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `WorkflowVersions`
- Read-only

Request (`ListWorkflowVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100; model default `20` | The maximum number of workflow versions to return in a single response. |
| `NextToken` | string | no |  | The pagination token you need to use to retrieve the next set of results. This value is returned from a previous call to `ListWorkflowVersions`. |
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow for which you want to list versions. |

Response (`ListWorkflowVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkflowVersions` | list<[WorkflowVersionSummary](shapes-1.md#workflowversionsummary)> |  | A list of workflow version summaries for the specified workflow. |
| `NextToken` | string |  | The pagination token you need to use to retrieve the next set of results. This value is null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWorkflows`

- Lists all workflows in your account, with optional pagination support. This operation returns summary information for workflows, showing only the most recently created version of each workflow. Amazon Managed Workflows for Apache Airflow Serverless maintains workflow metadata in a highly available, distributed storage system that enables efficient querying and filtering. The service implements proper access controls to ensure you can only view workflows that you have permissions to access, supporting both individual and team-based workflow management scenarios.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.ListWorkflows`
- CLI: `aws mwaa-serverless list-workflows`
- boto3: `list_workflows` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:ListWorkflows`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Workflows`
- Read-only

Request (`ListWorkflowsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100; model default `20` | The maximum number of workflows you want to return in a single response. |
| `NextToken` | string | no |  | The pagination token you need to use to retrieve the next set of results. This value is returned from a previous call to `ListWorkflows`. |

Response (`ListWorkflowsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Workflows` | list<[WorkflowSummary](shapes-1.md#workflowsummary)> |  | A list of workflow summaries for all workflows in your account. |
| `NextToken` | string |  | The pagination token you need to use to retrieve the next set of results. This value is null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartWorkflowRun`

- Starts a new execution of a workflow. This operation creates a workflow run that executes the tasks that are defined in the workflow. Amazon Managed Workflows for Apache Airflow Serverless schedules the workflow execution across its managed Airflow environment, automatically scaling ECS worker tasks based on the workload. The service handles task isolation, dependency resolution, and provides comprehensive monitoring and logging throughout the execution lifecycle.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.StartWorkflowRun`
- CLI: `aws mwaa-serverless start-workflow-run`
- boto3: `start_workflow_run` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:StartWorkflowRun`
- Idempotent

Request (`StartWorkflowRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow you want to run. |
| `ClientToken` | string | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token prevents duplicate workflow run requests. |
| `OverrideParameters` | map<string, document> | no | sensitive | Optional parameters to override default workflow parameters for this specific run. These parameters are passed to the workflow during execution and can be used to customize behavior without modifying the workflow definition. Parameters are made available as environment variables to tasks and you can reference them within the YAML workflow definition using standard parameter substitution syntax. |
| `WorkflowVersion` | string | no | length 1..2048; pattern `^.+$` | Optional. The specific version of the workflow to execute. If you don't specify a version, we use the latest version. |

Response (`StartWorkflowRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RunId` | string | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of the newly started workflow run. |
| `Status` | [WorkflowRunStatus](shapes-1.md#workflowrunstatus) |  | The initial status of the workflow run. This is typically `STARTING` when you first create the run. |
| `StartedAt` | timestamp |  | The timestamp when the workflow run was started, in ISO 8601 date-time format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopWorkflowRun`

- Stops a running workflow execution. This operation terminates all running tasks and prevents new tasks from starting. Amazon Managed Workflows for Apache Airflow Serverless gracefully shuts down the workflow execution by stopping task scheduling and terminating active ECS worker containers. The operation transitions the workflow run to a `STOPPING` state and then to `STOPPED` once all cleanup is complete. In-flight tasks may complete or be terminated depending on their current execution state.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.StopWorkflowRun`
- CLI: `aws mwaa-serverless stop-workflow-run`
- boto3: `stop_workflow_run` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:StopWorkflowRun`
- Idempotent

Request (`StopWorkflowRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow that contains the run you want to stop. |
| `RunId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of the workflow run to stop. |

Response (`StopWorkflowRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkflowArn` | string | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow that contains the stopped run. |
| `WorkflowVersion` | string | length 1..2048; pattern `^.+$` | The version of the workflow that was stopped. |
| `RunId` | string | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of the stopped workflow run. |
| `Status` | [WorkflowRunStatus](shapes-1.md#workflowrunstatus) |  | The status of the workflow run after the stop operation. This is typically `STOPPING` or `STOPPED`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds tags to an Amazon Managed Workflows for Apache Airflow Serverless resource. Tags are key-value pairs that help you organize and categorize your resources.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.TagResource`
- CLI: `aws mwaa-serverless tag-resource`
- boto3: `tag_resource` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the resource to which to add tags. |
| `Tags` | map<string, string> | yes | length 0..50 | A map of tags to add to the resource. Each tag consists of a key-value pair. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from an Amazon Managed Workflows for Apache Airflow Serverless resource. This operation removes the specified tags from the resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.UntagResource`
- CLI: `aws mwaa-serverless untag-resource`
- boto3: `untag_resource` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the resource from which to remove tags. |
| `TagKeys` | list<string> | yes | length 1..50 | A list of tag keys to remove from the resource. Only the keys are required; the values are ignored. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateWorkflow`

- Updates an existing workflow with new configuration settings. This operation allows you to modify the workflow definition, role, and other settings. When you update a workflow, Amazon Managed Workflows for Apache Airflow Serverless automatically creates a new version with the updated configuration and disables scheduling on all previous versions to ensure only one version is actively scheduled at a time. The update operation maintains workflow history while providing a clean transition to the new configuration.
- HTTP: `POST /` with `X-Amz-Target: AmazonMWAAServerless.UpdateWorkflow`
- CLI: `aws mwaa-serverless update-workflow`
- boto3: `update_workflow` (client `mwaa-serverless`)
- IAM actions: `airflow-serverless:UpdateWorkflow`, `iam:PassRole`

Request (`UpdateWorkflowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow you want to update. |
| `DefinitionS3Location` | [DefinitionS3Location](shapes-1.md#definitions3location) | yes |  | The Amazon S3 location where the updated workflow definition file is stored. |
| `Code` | [Code](shapes-1.md#code) | no |  | The location of code artifacts in Amazon S3 for the updated workflow. The service copies the code from this location at the time of the request. |
| `RoleArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:iam::[0-9]{12}:role(/[a-zA-Z0-9+=,.@_\-]{1,512})*?/[a-zA-Z0-9+=,.@_\-]{1,64}$` | The Amazon Resource Name (ARN) of the IAM role that Amazon Managed Workflows for Apache Airflow Serverless assumes when it executes the updated workflow. |
| `Description` | string | no | length 1..1024; pattern `^.+$` | An updated description for the workflow. |
| `LoggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | no |  | Updated logging configuration for the workflow. |
| `EngineVersion` | [EngineVersion](shapes-1.md#engineversion) | no |  | The version of the Amazon Managed Workflows for Apache Airflow Serverless engine that you want to use for the updated workflow. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | Updated network configuration for the workflow execution environment. |
| `Environment` | [Environment](shapes-1.md#environment) | no |  | The environment variables to set for tasks in the workflow.<br>Important:<br>The variables that you specify replace all existing environment variables for the workflow. If you don't specify this parameter, the workflow has no environment variables. To keep existing environment variables, include them in the request. |
| `TriggerMode` | string | no | length 1..255; pattern `^.*$` | The trigger mode for the workflow execution. |
| `OnBehalfOf` | [OnBehalfOfIdentity](shapes-1.md#onbehalfofidentity) | no |  | Specifies whether scheduled runs of the new workflow version carry your identity context in addition to the execution role. Identity context is information about your user identity that Amazon Web Services propagates with your credentials, for example when you sign in through IAM Identity Center. Specify one of the following values:<br>- `EXECUTION_ROLE` – If you specify this value, scheduled runs use only the execution role that you specify in `RoleArn`.<br>- `ORIGIN_IDENTITY` – If you specify this value, scheduled runs use the execution role that you specify in `RoleArn`, with your identity context attached. To use this value, the workflow definition must include a schedule. The credentials that you sign the request with must also include identity context.<br>Important:<br>If you don't specify this parameter, the new workflow version uses `EXECUTION_ROLE`, and its scheduled runs no longer carry your identity context. To keep your identity context attached to scheduled runs, specify `ORIGIN_IDENTITY` again. Scheduled runs of the new version then carry the identity context from your update request. |

Response (`UpdateWorkflowResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkflowArn` | string | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the updated workflow. |
| `ModifiedAt` | timestamp |  | The timestamp when the workflow was last modified, in ISO 8601 date-time format. |
| `WorkflowVersion` | string | length 32..32; pattern `^[a-z0-9]{32}$` | The version identifier of the updated workflow. |
| `Warnings` | list<string> |  | Warning messages generated during workflow update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mwaa-serverless/service/2024-07-26/mwaa-serverless-2024-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mwaa-serverless.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/mwaa-serverless/2024-07-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/mwaa-serverless/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

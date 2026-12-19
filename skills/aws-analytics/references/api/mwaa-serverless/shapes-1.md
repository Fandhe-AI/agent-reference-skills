---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mwaa-serverless/service/2024-07-26/mwaa-serverless-2024-07-26.json
---

# AmazonMWAAServerless data types (mwaa-serverless)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `mwaa-serverless`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mwaa-serverless/service/2024-07-26/mwaa-serverless-2024-07-26.json#L914-L925 (shape `EngineVersion`, lines 914-925 of the model file, verbatim):

```json
    "com.amazonaws.mwaaserverless#EngineVersion": {
      "type": "intEnum",
      "members": {
        "ONE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#documentation": "<p>Engine version 1 of Amazon Managed Workflows for Apache Airflow Serverless</p>",
            "smithy.api#enumValue": 1
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient permission to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..2048; pattern `^.*$` |  |

### Code

- Kind: union
- Specifies the Amazon S3 location of code artifacts that workflows use during execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Location` | [S3Location](shapes-1.md#s3location) | no |  | The Amazon S3 location of the code artifacts that your workflow tasks use during execution. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- You cannot create a resource that already exists, or the resource is in a state that prevents the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..2048; pattern `^.*$` |  |
| `ResourceId` | string | yes |  | The unique identifier of the resource. |
| `ResourceType` | string | yes |  | The type of the resource. |

### DefinitionS3Location

- Kind: structure
- Specifies the Amazon S3 location of a workflow definition file. This structure contains the bucket name, object key, and optional version ID for the workflow definition. Amazon Managed Workflows for Apache Airflow Serverless takes a snapshot of the definition file at the time of workflow creation or update, ensuring that the workflow behavior remains consistent even if the source file is modified. The definition must be a valid YAML file that uses supported Amazon Web Services operators and Amazon Managed Workflows for Apache Airflow Serverless syntax.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes |  | The name of the Amazon S3 bucket that contains the workflow definition file. |
| `ObjectKey` | string | yes |  | The key (name) of the workflow definition file within the S3 bucket. |
| `VersionId` | string | no |  | Optional. The version ID of the workflow definition file in Amazon S3. If you don't specify a version, we use the latest version. |

### EncryptionConfiguration

- Kind: structure
- Configuration for encrypting workflow data at rest and in transit. Amazon Managed Workflows for Apache Airflow Serverless provides comprehensive encryption capabilities to protect sensitive workflow data, parameters, and execution logs. When using customer-managed keys, the service integrates with Amazon Web Services KMS to provide fine-grained access control and audit capabilities. Encryption is applied consistently across the distributed execution environment including task containers, metadata storage, and log streams.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [EncryptionType](shapes-1.md#encryptiontype) | yes |  | The type of encryption to use. Values are `AWS_MANAGED_KEY` (Amazon Web Services manages the encryption key) or `CUSTOMER_MANAGED_KEY` (you provide a KMS key). |
| `KmsKeyId` | string | no |  | The ID or ARN of the Amazon Web Services KMS key to use for encryption. Required when `Type` is `CUSTOMER_MANAGED_KEY`. |

### EncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_MANAGED_KEY` |  |
| `CUSTOMER_MANAGED_KEY` |  |

### EngineVersion

- Kind: intEnum

| Value | Description |
|---|---|
| `1` | Engine version 1 of Amazon Managed Workflows for Apache Airflow Serverless |

### Environment

- Kind: structure
- Contains the environment variables that tasks in a workflow use during execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Variables` | map<string, string> | no | length 0..50 | A map of environment variable names to values. Your workflow tasks use these variables while they run. You can specify up to 50 environment variables. Each name must be between 1 and 128 characters, start with a letter, and contain only letters, numbers, and underscores. Each value can be up to 255 characters.<br>Names that start with `AWS_` or `AIRFLOW__` are reserved. You can use the following Apache Airflow secrets backend settings, which are exceptions:<br>- `AIRFLOW__WORKERS__SECRETS_BACKEND` – The secrets backend class that workers use.<br>- `AIRFLOW__WORKERS__SECRETS_BACKEND_KWARGS` – The keyword arguments for the secrets backend, as a JSON string.<br>- `AIRFLOW__WORKERS__SECRETS_BACKEND_KWARG__*` – Names with this prefix, for additional secrets backend configuration.<br>If you set `EncryptionConfiguration` to use a customer managed AWS KMS key, we encrypt the environment variables with that key. Otherwise, we store them with default encryption at rest. |

### IdentityContextStatus

- Kind: structure
- Describes whether scheduled runs of a workflow version can still carry the identity context from the request that created that version. Amazon Managed Workflows for Apache Airflow Serverless returns this information only for workflows that have `OnBehalfOf` set to `ORIGIN_IDENTITY`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [IdentityContextStatusValue](shapes-1.md#identitycontextstatusvalue) | no |  | The identity context has one of the following statuses:<br>- `ACTIVE` – Scheduled runs can carry the identity context.<br>- `EXPIRED` – Scheduled runs can't carry the identity context, and they fail until you update the workflow with `OnBehalfOf` set to `ORIGIN_IDENTITY` again. Sign the update request with credentials that include the identity context that you want scheduled runs to carry. |
| `Reason` | string | no |  | This message explains why `Status` is `EXPIRED`, for example because the identity context reached its maximum lifetime or was revoked. Amazon Managed Workflows for Apache Airflow Serverless returns this field only when `Status` is `EXPIRED`. |
| `ExpiresAt` | timestamp | no |  | This value is the latest time that scheduled runs can carry the identity context, in ISO 8601 date-time format. Amazon Managed Workflows for Apache Airflow Serverless can't renew the identity context past this time. For IAM Identity Center users, the background session duration that you configure sets this limit. To extend it, update the workflow with `OnBehalfOf` set to `ORIGIN_IDENTITY` again. |

### IdentityContextStatusValue

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `EXPIRED` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected server-side error occurred during request processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..2048; pattern `^.*$` |  |
| `RetryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the operation. |

### LoggingConfiguration

- Kind: structure
- Configuration for workflow logging that specifies where you should store your workflow execution logs. Amazon Managed Workflows for Apache Airflow Serverless provides comprehensive logging capabilities that capture workflow execution details, task-level information, and system events. Logs are automatically exported to your specified CloudWatch log group using remote logging functionality, providing centralized observability across the distributed, multi-tenant execution environment. This enables effective debugging, monitoring, and compliance auditing of workflow executions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroupName` | string | yes |  | The name of the CloudWatch log group where workflow execution logs are stored. |

### NetworkConfiguration

- Kind: structure
- Network configuration for workflow execution. Specifies VPC security groups and subnets for secure network access. When provided, Amazon Managed Workflows for Apache Airflow Serverless deploys ECS worker tasks in your specified VPC configuration, enabling secure access to VPC-only resources. The service uses a proxy API container architecture where one container handles external communication while the worker container connects to your VPC for task execution. This design provides both security isolation and connectivity flexibility.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | no |  | A list of VPC security group IDs to associate with the workflow execution environment. |
| `SubnetIds` | list<string> | no |  | A list of VPC subnet IDs where the workflow execution environment is deployed. |

### OnBehalfOfDetails

- Kind: structure
- Describes the identity context that a workflow or workflow run carries in addition to the execution role. For a workflow, Amazon Managed Workflows for Apache Airflow Serverless returns this information only when the workflow has `OnBehalfOf` set to `ORIGIN_IDENTITY`. For a workflow run, Amazon Managed Workflows for Apache Airflow Serverless returns this information only when the run executes with identity context, whatever the `OnBehalfOf` value of the workflow is.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subject` | string | no | length 1..2048; sensitive | The display identifier from the identity context that the workflow or workflow run carries, such as an email address or user ID. |

### OnBehalfOfIdentity

- Kind: enum
- Specifies whether scheduled runs of a workflow carry identity context in addition to the execution role.

| Value | Description |
|---|---|
| `EXECUTION_ROLE` | Specifies that scheduled runs use only the execution role of the workflow. This is the default value. |
| `ORIGIN_IDENTITY` | Specifies that scheduled runs use the execution role of the workflow, with the identity context from the request that created the workflow version attached. Identity context is information about your user identity that Amazon Web Services propagates with your credentials, for example when you sign in through IAM Identity Center. To set this value, sign the request with credentials that include identity context. |

### OperationTimeoutException

- Kind: structure (error, server, HTTP 504)
- The operation timed out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.*$` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found. You can only access or modify a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..2048; pattern `^.*$` |  |
| `ResourceId` | string | yes |  | The unique identifier of the resource. |
| `ResourceType` | string | yes |  | The type of the resource. |

### RunDetailSummary

- Kind: structure
- Summary information about a workflow run's execution details, including status and timing information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [WorkflowRunStatus](shapes-1.md#workflowrunstatus) | no |  | The current status of the workflow run. |
| `CreatedOn` | timestamp | no |  | The timestamp when the workflow run was created, in ISO 8601 date-time format. |
| `StartedAt` | timestamp | no |  | The timestamp when the workflow run started execution, in ISO 8601 date-time format. |
| `EndedAt` | timestamp | no |  | The timestamp when the workflow run completed execution, in ISO 8601 date-time format. This value is null if the run is not complete. |

### RunType

- Kind: enum

| Value | Description |
|---|---|
| `ON_DEMAND` |  |
| `SCHEDULED` |  |

### S3Location

- Kind: structure
- Specifies the Amazon S3 location of code artifacts that workflows use during execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..63 | The name of the Amazon S3 bucket. |
| `ObjectKey` | string | yes | length 1..1024 | The key of the code artifact within the Amazon S3 bucket. |
| `VersionId` | string | no | length 1..1024 | Specifies the version ID of the object in Amazon S3. If you don't specify a version, we use the latest version. |

### ScheduleConfiguration

- Kind: structure
- Contains the configuration used to schedule automated workflow execution. Only one version of a workflow can have an active schedule at any time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CronExpression` | string | no |  | The schedule expression that determines when the workflow runs, as specified in the `schedule` parameter of the workflow's YAML definition. You can specify one of the following types of schedule expressions:<br>- Apache Airflow cron expression – Five fields, such as `0 12 1 * *`.<br>- Apache Airflow schedule preset – `@hourly`, `@daily`, `@weekly`, `@monthly`, `@yearly`, or `@annually`.<br>- EventBridge Scheduler rate expression – For example, `rate(5 minutes)`. Supported units are minutes, hours, and days.<br>- EventBridge Scheduler cron expression – Six fields, such as `cron(0 12 * * ? *)`.<br>In a cron expression, specify either a day-of-month or a day-of-week, not both. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request exceeds the service quota for Amazon Managed Workflows for Apache Airflow Serverless resources. This can occur when you attempt to create more workflows than allowed, exceed concurrent workflow run limits, or surpass task execution limits. Amazon Managed Workflows for Apache Airflow Serverless implements admission control using DynamoDB-based counters to manage resource utilization across the multi-tenant environment. Contact Amazon Web Services Support to request quota increases if you need higher limits for your use case.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..2048; pattern `^.*$` |  |
| `ResourceId` | string | yes |  | The unique identifier of the resource. |
| `ResourceType` | string | yes |  | The type of resource affected. |
| `ServiceCode` | string | yes |  | The code for the service. |
| `QuotaCode` | string | yes |  | The code of the quota. |

### TaskInstanceStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `FAILED` |  |
| `SCHEDULED` |  |
| `RUNNING` |  |
| `SUCCESS` |  |
| `UP_FOR_RESCHEDULE` |  |
| `UP_FOR_RETRY` |  |
| `UPSTREAM_FAILED` |  |
| `REMOVED` |  |
| `RESTARTING` |  |
| `DEFERRED` |  |
| `NONE` |  |
| `CANCELLED` |  |
| `TIMEOUT` |  |

### TaskInstanceSummary

- Kind: structure
- Summary information about a task instance within a workflow run, including its status and execution details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowArn` | string | no | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow that contains this task instance. |
| `WorkflowVersion` | string | no | length 1..2048; pattern `^.+$` | The version of the workflow that contains this task instance. |
| `RunId` | string | no | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of the workflow run that contains this task instance. |
| `TaskInstanceId` | string | no | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of this task instance. |
| `Status` | [TaskInstanceStatus](shapes-1.md#taskinstancestatus) | no |  | The current status of the task instance. |
| `DurationInSeconds` | integer | no |  | The duration of the task instance execution in seconds. This value is null if the task is not complete. |
| `OperatorName` | string | no | length 1..255; pattern `^.*$` | The name of the Apache Airflow operator used for this task instance. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..2048; pattern `^.*$` |  |
| `ServiceCode` | string | yes |  | The code for the service. |
| `QuotaCode` | string | yes |  | The code of the quota. |
| `RetryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the operation. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..2048; pattern `^.*$` |  |
| `Reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason the request failed validation. |
| `FieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The fields that failed validation. |

### ValidationExceptionField

- Kind: structure
- Contains information about a field that failed validation, including the field name and a descriptive error message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the field that failed validation. |
| `Message` | string | yes | length 1..2048; pattern `^.*$` | A message that describes why the field failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `unknownOperation` |  |
| `cannotParse` |  |
| `fieldValidationFailed` |  |
| `other` |  |

### WorkflowRunDetail

- Kind: structure
- Detailed information about a workflow run execution, including timing, status, error information, and associated task instances. This structure provides comprehensive visibility into the workflow execution lifecycle within the Amazon Managed Workflows for Apache Airflow Serverless serverless environment. The service tracks execution across distributed ECS worker tasks and provides detailed timing information, error diagnostics, and task instance relationships to support effective monitoring and troubleshooting of complex workflow executions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowArn` | string | no | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow that contains this run. |
| `WorkflowVersion` | string | no | length 1..2048; pattern `^.+$` | The version of the workflow used for this run. |
| `RunId` | string | no | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of this workflow run. |
| `RunType` | [RunType](shapes-1.md#runtype) | no |  | The type of workflow run. |
| `StartedOn` | timestamp | no |  | The timestamp when the workflow run started execution, in ISO 8601 date-time format. |
| `CreatedAt` | timestamp | no |  | The timestamp when the workflow run was created, in ISO 8601 date-time format. |
| `CompletedOn` | timestamp | no |  | The timestamp when the workflow run completed execution, in ISO 8601 date-time format. This value is null if the run is not complete. |
| `ModifiedAt` | timestamp | no |  | The timestamp when the workflow run was last modified, in ISO 8601 date-time format. |
| `Duration` | integer | no |  | The total duration of the workflow run execution in seconds. This value is null if the run is not complete. |
| `ErrorMessage` | string | no | length 1..255; pattern `^.*$` | The error message if the workflow run failed. This value is null if the run completed successfully. |
| `TaskInstances` | list<string> | no |  | A list of task instance IDs that are part of this workflow run. |
| `RunState` | [WorkflowRunStatus](shapes-1.md#workflowrunstatus) | no |  | The current execution state of the workflow run. |

### WorkflowRunStatus

- Kind: enum

| Value | Description |
|---|---|
| `STARTING` |  |
| `QUEUED` |  |
| `RUNNING` |  |
| `SUCCESS` |  |
| `FAILED` |  |
| `TIMEOUT` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### WorkflowRunSummary

- Kind: structure
- Summary information about a workflow run, including basic identification and status information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunId` | string | no | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The unique identifier of the workflow run. |
| `WorkflowArn` | string | no | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow that contains this run. |
| `WorkflowVersion` | string | no | length 1..2048; pattern `^.+$` | The version of the workflow used for this run. |
| `RunType` | [RunType](shapes-1.md#runtype) | no |  | The type of workflow run. |
| `RunDetailSummary` | [RunDetailSummary](shapes-1.md#rundetailsummary) | no |  | Summary details about the workflow run execution. |

### WorkflowStatus

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `DELETING` |  |

### WorkflowSummary

- Kind: structure
- Summary information about a workflow, including basic identification and metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow. |
| `WorkflowVersion` | string | no | length 32..32; pattern `^[a-z0-9]{32}$` | The version identifier of the workflow. |
| `Name` | string | no | length 1..255; pattern `^[a-zA-Z0-9]+[a-zA-Z0-9\.\-_]*$` | The name of the workflow. |
| `Description` | string | no | length 1..1024; pattern `^.+$` | The description of the workflow. |
| `CreatedAt` | timestamp | no |  | The timestamp when the workflow was created, in ISO 8601 date-time format. |
| `ModifiedAt` | timestamp | no |  | The timestamp when the workflow was last modified, in ISO 8601 date-time format. |
| `WorkflowStatus` | [WorkflowStatus](shapes-1.md#workflowstatus) | no |  | The current status of the workflow. |
| `TriggerMode` | string | no | length 1..255; pattern `^.*$` | The trigger mode for the workflow execution. |

### WorkflowVersionSummary

- Kind: structure
- Summary information about a workflow version, including identification and configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowVersion` | string | yes | length 32..32; pattern `^[a-z0-9]{32}$` | The version identifier of the workflow version. |
| `WorkflowArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-(?:cn\|us-gov\|iso\|iso-b\|iso-e\|iso-f))?:airflow-serverless:([a-z]{2}-(?:[a-z]+-)+[0-9]{1}):([0-9]{12}):workflow/([a-zA-Z0-9][a-zA-Z0-9\.\-_]{0,254}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the workflow that contains this version. |
| `IsLatestVersion` | boolean | no |  | Boolean flag that indicates whether this is the latest version of the workflow. |
| `CreatedAt` | timestamp | no |  | The timestamp when the workflow version was created, in ISO 8601 date-time format. |
| `ModifiedAt` | timestamp | no |  | The timestamp when the workflow version was last modified, in ISO 8601 date-time format. |
| `DefinitionS3Location` | [DefinitionS3Location](shapes-1.md#definitions3location) | no |  | The Amazon S3 location of the workflow definition file for this version. |
| `ScheduleConfiguration` | [ScheduleConfiguration](shapes-1.md#scheduleconfiguration) | no |  | The schedule configuration for this workflow version. |
| `TriggerMode` | string | no | length 1..255; pattern `^.*$` | The trigger mode for the workflow execution. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mwaa-serverless/service/2024-07-26/mwaa-serverless-2024-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

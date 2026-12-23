---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json
---

# AWS Lambda data types (lambda) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lambda`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json#L27253-L27262 (shape `StepStartedDetails`, lines 27253-27262 of the model file, verbatim):

```json
    "com.amazonaws.lambda#StepStartedDetails": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Details about a step that has started.</p>",
        "smithy.api#tags": [
          "feature:public"
        ]
      }
    },
```

## Options / Props

### DurableExecutionJob

- Kind: structure
- A summary of a job, including its ID, status, type, start and end times, function version, and whether it's a dry run. To get the job's details, call `GetDurableExecutionJob`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The ID of the job. |
| `JobStatus` | [DurableExecutionJobStatus](shapes-2.md#durableexecutionjobstatus) | yes |  | The job has one of the following statuses:<br>- `IN_PROGRESS` – The job is running. A job is active while its status is `IN_PROGRESS` or `CANCELLING`.<br>- `CANCELLING` – A `CancelDurableExecutionJob` request is cancelling the job. The job then changes to `CANCELLED`, or to `COMPLETED`, `FAILED`, or `TIMED_OUT` if it finishes before Lambda processes the cancellation.<br>- `CANCELLED` – A `CancelDurableExecutionJob` request cancelled the job.<br>- `COMPLETED` – The job processed every matching execution that it found.<br>- `FAILED` – The job failed. For details, see `FailureReason` in the `GetDurableExecutionJob` response.<br>- `TIMED_OUT` – The job didn't finish within 12 hours. |
| `JobType` | [DurableExecutionJobType](shapes-2.md#durableexecutionjobtype) | yes |  | The type of job. |
| `StartTimestamp` | timestamp | yes |  | The date and time when the job started, in Unix timestamp format. |
| `EndTimestamp` | timestamp | no |  | The date and time when the job finished, in Unix timestamp format. This field isn't present until the job reaches a final status. |
| `Qualifier` | string | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | The function version that you started the job for. This field isn't present for a job that covers all versions. |
| `DryRun` | boolean | no | model default `false` | Specifies whether the job is a dry run, which counts the matching executions without stopping them. |

### DurableExecutionJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `CANCELLING` |  |
| `CANCELLED` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `TIMED_OUT` |  |

### DurableExecutionJobType

- Kind: enum
- The type of job.

| Value | Description |
|---|---|
| `StopDurableExecutionsByFunction` |  |

### InvocationType

- Kind: enum

| Value | Description |
|---|---|
| `Event` |  |
| `RequestResponse` |  |
| `DryRun` |  |

### InvokeMode

- Kind: enum

| Value | Description |
|---|---|
| `BUFFERED` |  |
| `RESPONSE_STREAM` |  |

### InvokeResponseStreamUpdate

- Kind: structure
- A chunk of the streamed response payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Payload` | blob | no | sensitive | Data returned by your Lambda function. |

### InvokeWithResponseStreamCompleteEvent

- Kind: structure
- A response confirming that the event stream is complete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | An error code. |
| `ErrorDetails` | string | no |  | The details of any returned error. |
| `LogResult` | string | no |  | The last 4 KB of the execution log, which is base64-encoded. |

### InvokeWithResponseStreamResponseEvent

- Kind: union
- An object that includes a chunk of the response payload. When the stream has ended, Lambda includes a `InvokeComplete` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PayloadChunk` | [InvokeResponseStreamUpdate](shapes-2.md#invokeresponsestreamupdate) | no |  | A chunk of the streamed response payload. |
| `InvokeComplete` | [InvokeWithResponseStreamCompleteEvent](shapes-2.md#invokewithresponsestreamcompleteevent) | no |  | An object that's returned when the stream has ended and all the payload chunks have been returned. |

### KMSAccessDeniedException

- Kind: structure (error, server, HTTP 502)
- Lambda couldn't decrypt the environment variables because KMS access was denied. Check the Lambda function's KMS permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### KMSDisabledException

- Kind: structure (error, server, HTTP 502)
- Lambda couldn't decrypt the environment variables because the KMS key used is disabled. Check the Lambda function's KMS key settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### KMSInvalidStateException

- Kind: structure (error, server, HTTP 502)
- Lambda couldn't decrypt the environment variables because the state of the KMS key used is not valid for Decrypt. Check the function's KMS key settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### KMSNotFoundException

- Kind: structure (error, server, HTTP 502)
- Lambda couldn't decrypt the environment variables because the KMS key was not found. Check the function's KMS key settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### KafkaEventSourceMappingConsumptionMode

- Kind: enum

| Value | Description |
|---|---|
| `Stream` |  |
| `Queue` |  |

### KafkaSchemaRegistryAccessConfig

- Kind: structure
- Specific access configuration settings that tell Lambda how to authenticate with your schema registry.<br>If you're working with an Glue schema registry, don't provide authentication details in this object. Instead, ensure that your execution role has the required permissions for Lambda to access your cluster.<br>If you're working with a Confluent schema registry, choose the authentication method in the `Type` field, and provide the Secrets Manager secret ARN in the `URI` field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [KafkaSchemaRegistryAuthType](shapes-2.md#kafkaschemaregistryauthtype) | no |  | The type of authentication Lambda uses to access your schema registry.<br>- `BASIC_AUTH` – The Secrets Manager ARN of your secret key used for basic authentication with your Confluent schema registry.<br>- `CLIENT_CERTIFICATE_TLS_AUTH` – The Secrets Manager ARN of your secret key containing the certificate chain (X.509 PEM), private key (PKCS#8 PEM), and private key password (optional) used for mutual TLS authentication with your Confluent schema registry.<br>- `SERVER_ROOT_CA_CERTIFICATE` – The Secrets Manager ARN of your secret key containing the root CA certificate (X.509 PEM) used for TLS encryption with your Confluent schema registry.<br>- `OAUTHBEARER_AUTH` – The Secrets Manager ARN of your secret key containing the OAuth 2.0 credentials that Lambda uses to acquire an access token for your Confluent schema registry. For the contents of the secret, see [Configuring the OAuth secret](https://docs.aws.amazon.com/lambda/latest/dg/kafka-cluster-auth.html#smaa-auth-oauth-secret). |
| `URI` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The URI of the secret (Secrets Manager secret ARN) to authenticate with your schema registry. |

### KafkaSchemaRegistryAuthType

- Kind: enum

| Value | Description |
|---|---|
| `BASIC_AUTH` |  |
| `CLIENT_CERTIFICATE_TLS_AUTH` |  |
| `SERVER_ROOT_CA_CERTIFICATE` |  |
| `OAUTHBEARER_AUTH` |  |

### KafkaSchemaRegistryConfig

- Kind: structure
- Specific configuration settings for a Kafka schema registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaRegistryURI` | string | no | length 1..10000; pattern `^[a-zA-Z0-9-\/*:_+=.@-]*$` | The URI for your schema registry. The correct URI format depends on the type of schema registry you're using.<br>- For Glue schema registries, use the ARN of the registry.<br>- For Confluent schema registries, use the URL of the registry. |
| `EventRecordFormat` | [SchemaRegistryEventRecordFormat](shapes-2.md#schemaregistryeventrecordformat) | no |  | The record format that Lambda delivers to your function after schema validation.<br>- Choose `JSON` to have Lambda deliver the record to your function as a standard JSON object.<br>- Choose `SOURCE` to have Lambda deliver the record to your function in its original source format. Lambda removes all schema metadata, such as the schema ID, before sending the record to your function. |
| `AccessConfigs` | list<[KafkaSchemaRegistryAccessConfig](shapes-2.md#kafkaschemaregistryaccessconfig)> | no |  | An array of access configuration objects that tell Lambda how to authenticate with your schema registry. |
| `SchemaValidationConfigs` | list<[KafkaSchemaValidationConfig](shapes-2.md#kafkaschemavalidationconfig)> | no |  | An array of schema validation configuration objects, which tell Lambda the message attributes you want to validate and filter using your schema registry. |

### KafkaSchemaValidationAttribute

- Kind: enum

| Value | Description |
|---|---|
| `KEY` |  |
| `VALUE` |  |

### KafkaSchemaValidationConfig

- Kind: structure
- Specific schema validation configuration settings that tell Lambda the message attributes you want to validate and filter using your schema registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [KafkaSchemaValidationAttribute](shapes-2.md#kafkaschemavalidationattribute) | no |  | The attributes you want your schema registry to validate and filter for. If you selected `JSON` as the `EventRecordFormat`, Lambda also deserializes the selected message attributes. |

### LambdaManagedInstancesCapacityProviderConfig

- Kind: structure
- Configuration for Lambda-managed instances used by the capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityProviderArn` | string | yes | length 1..140; pattern `^arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:capacity-provider:[a-zA-Z0-9-_]+$` | The Amazon Resource Name (ARN) of the capacity provider. |
| `PerExecutionEnvironmentMaxConcurrency` | integer | no | range 1..1600 | The maximum number of concurrent execution environments that can run on each compute instance. |
| `ExecutionEnvironmentMemoryGiBPerVCpu` | double | no | range 2..8 | The amount of memory in GiB allocated per vCPU for execution environments. |

### LastUpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `Successful` |  |
| `Failed` |  |
| `InProgress` |  |

### LastUpdateStatusReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `EniLimitExceeded` |  |
| `InsufficientRolePermissions` |  |
| `InvalidConfiguration` |  |
| `InternalError` |  |
| `SubnetOutOfIPAddresses` |  |
| `InvalidSubnet` |  |
| `InvalidSecurityGroup` |  |
| `ImageDeleted` |  |
| `ImageAccessDenied` |  |
| `InvalidImage` |  |
| `KMSKeyAccessDenied` |  |
| `KMSKeyNotFound` |  |
| `InvalidStateKMSKey` |  |
| `DisabledKMSKey` |  |
| `EFSIOError` |  |
| `EFSMountConnectivityError` |  |
| `EFSMountFailure` |  |
| `EFSMountTimeout` |  |
| `InvalidRuntime` |  |
| `InvalidZipFileException` |  |
| `FunctionError` |  |
| `ServiceQuotaExceededException` |  |
| `VcpuLimitExceeded` |  |
| `CapacityProviderScalingLimitExceeded` |  |
| `InsufficientCapacity` |  |
| `EC2RequestLimitExceeded` |  |
| `FunctionError.InitTimeout` |  |
| `FunctionError.RuntimeInitError` |  |
| `FunctionError.ExtensionInitError` |  |
| `FunctionError.InvalidEntryPoint` |  |
| `FunctionError.InvalidWorkingDirectory` |  |
| `FunctionError.PermissionDenied` |  |
| `FunctionError.TooManyExtensions` |  |
| `FunctionError.InitResourceExhausted` |  |
| `DisallowedByVpcEncryptionControl` |  |
| `IncompatibleAcceleratorInstanceTypes` |  |
| `DependencyError` |  |

### Layer

- Kind: structure
- An [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..2048; pattern `^((arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+:[0-9]+)\|(arn:[a-zA-Z0-9-]+:lambda:::awslayer:[a-zA-Z0-9-_]+))$` | The Amazon Resource Name (ARN) of the function layer. |
| `CodeSize` | long | no | model default `0` | The size of the layer archive in bytes. |
| `SigningProfileVersionArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) for a signing profile version. |
| `SigningJobArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) of a signing job. |

### LayerLastUpdateStatusReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `InternalError` |  |

### LayerState

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Deleting` |  |
| `Failed` |  |
| `Pending` |  |

### LayerStateFilter

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Active` |  |
| `Deleting` |  |
| `Failed` |  |
| `Pending` |  |

### LayerStateReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `InternalError` |  |

### LayerVersionContentInput

- Kind: structure
- A ZIP archive that contains the contents of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). You can specify either an Amazon S3 location, or upload a layer archive directly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | no | length 3..63; pattern `^[0-9A-Za-z\.\-_]*(?<!\.)$` | The Amazon S3 bucket of the layer archive. |
| `S3Key` | string | no | length 1..1024; pattern `^.*$` | The Amazon S3 key of the layer archive. |
| `S3ObjectVersion` | string | no | length 1..1024; pattern `^.*$` | For versioned objects, the version of the layer archive object to use. |
| `S3ObjectStorageMode` | [S3ObjectStorageMode](shapes-2.md#s3objectstoragemode) | no |  | Specifies how the layer archive is stored. Valid values:<br>- `COPY` (default) – Uploads a copy of your layer archive to Lambda.<br>- `REFERENCE` – Lambda references the layer archive from the specified Amazon S3 bucket. |
| `ZipFile` | blob | no | sensitive | The base64-encoded contents of the layer archive. Amazon Web Services SDK and Amazon Web Services CLI clients handle the encoding for you. |

### LayerVersionContentOutput

- Kind: structure
- Details about a version of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Location` | string | no | length 0..10000 | A link to the layer archive in Amazon S3 that is valid for 10 minutes. |
| `CodeSha256` | string | no |  | The SHA-256 hash of the layer archive. |
| `CodeSize` | long | no | model default `0` | The size of the layer archive in bytes. |
| `SigningProfileVersionArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) for a signing profile version. |
| `SigningJobArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) of a signing job. |
| `ResolvedS3Object` | [ResolvedS3Object](shapes-2.md#resolveds3object) | no |  | The resolved Amazon S3 object that contains the layer archive. |

### LayerVersionsListItem

- Kind: structure
- Details about a version of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LayerVersionArn` | string | no | length 1..2048; pattern `^((arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+:[0-9]+)\|(arn:[a-zA-Z0-9-]+:lambda:::awslayer:[a-zA-Z0-9-_]+))$` | The ARN of the layer version. |
| `Version` | long | no | model default `0` | The version number. |
| `Description` | string | no | length 0..256 | The description of the version. |
| `CreatedDate` | string | no | length 0..100; pattern `^.*$` | The date that the version was created, in ISO 8601 format. For example, `2018-11-27T15:10:45.123+0000`. |
| `CompatibleArchitectures` | list<[Architecture](shapes-1.md#architecture)> | no | length 0..2 | A list of compatible [instruction set architectures](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html). |
| `CompatibleRuntimes` | list<[Runtime](shapes-2.md#runtime)> | no | length 0..15 | The layer's compatible runtimes.<br>The following list includes deprecated runtimes. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `LicenseInfo` | string | no | length 0..512; pattern `^.*$` | The layer's open-source license. |

### LayersListItem

- Kind: structure
- Details about an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LayerName` | string | no | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+)\|[a-zA-Z0-9-_]+$` | The name of the layer. |
| `LayerArn` | string | no | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+$` | The Amazon Resource Name (ARN) of the function layer. |
| `Description` | string | no | length 0..256 | The description of the layer. Not returned for layer versions that have no parent layer. |
| `State` | [LayerState](shapes-2.md#layerstate) | no |  | The current state of the layer. Possible values are `Pending`, `Active`, `Failed`, and `Deleting`. Not returned for layer versions that have no parent layer. |
| `LatestMatchingVersion` | [LayerVersionsListItem](shapes-2.md#layerversionslistitem) | no |  | The newest version of the layer. Not returned when the layer has no versions or is in the `Deleting` state. |

### LogFormat

- Kind: enum

| Value | Description |
|---|---|
| `JSON` |  |
| `Text` |  |

### LogType

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Tail` |  |

### LoggingConfig

- Kind: structure
- The function's Amazon CloudWatch Logs configuration settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogFormat` | [LogFormat](shapes-2.md#logformat) | no |  | The format in which Lambda sends your function's application and system logs to CloudWatch. Select between plain text and structured JSON. |
| `ApplicationLogLevel` | [ApplicationLogLevel](shapes-1.md#applicationloglevel) | no |  | Set this property to filter the application logs for your function that Lambda sends to CloudWatch. Lambda only sends application logs at the selected level of detail and lower, where `TRACE` is the highest level and `FATAL` is the lowest. |
| `SystemLogLevel` | [SystemLogLevel](shapes-2.md#systemloglevel) | no |  | Set this property to filter the system logs for your function that Lambda sends to CloudWatch. Lambda only sends system logs at the selected level of detail and lower, where `DEBUG` is the highest level and `WARN` is the lowest. |
| `LogGroup` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the Amazon CloudWatch log group the function sends logs to. By default, Lambda functions send logs to a default log group named `/aws/lambda/<function name>`. To use a different log group, enter an existing log group or enter a new log group name. |

### ModeNotSupportedException

- Kind: structure (error, client, HTTP 400)
- The Lambda function doesn't support the invocation mode requested. For example, calling `Invoke` with `InvocationType=RequestResponse` on a function configured for asynchronous-only invocation, or vice versa. For more information about invocation types, see [Invoking Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/invocation-options.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The exception message. |

### NoPublishedVersionException

- Kind: structure (error, client, HTTP 400)
- The function has no published versions available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  |  |

### OnFailure

- Kind: structure
- A destination for events that failed processing. For more information, see [Adding a destination](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html#invocation-async-destinations).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destination` | string | no | length 0..350; pattern `^$\|kafka://([^.]([a-zA-Z0-9\-_.]{0,248}))\|arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) of the destination resource.<br>To retain records of failed invocations from [Kinesis](https://docs.aws.amazon.com/lambda/latest/dg/with-kinesis.html), [DynamoDB](https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html), [self-managed Apache Kafka](https://docs.aws.amazon.com/lambda/latest/dg/kafka-on-failure.html), or [Amazon MSK](https://docs.aws.amazon.com/lambda/latest/dg/kafka-on-failure.html), you can configure an Amazon SNS topic, Amazon SQS queue, Amazon S3 bucket, or Kafka topic as the destination.<br>Note:<br>Amazon SNS destinations have a message size limit of 256 KB. If the combined size of the function request and response payload exceeds the limit, Lambda will drop the payload when sending `OnFailure` event to the destination. For details on this behavior, refer to [Retaining records of asynchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html).<br>To retain records of failed invocations from [Kinesis](https://docs.aws.amazon.com/lambda/latest/dg/with-kinesis.html), [DynamoDB](https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html), [self-managed Kafka](https://docs.aws.amazon.com/lambda/latest/dg/with-kafka.html#services-smaa-onfailure-destination) or [Amazon MSK](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html#services-msk-onfailure-destination), you can configure an Amazon SNS topic, Amazon SQS queue, or Amazon S3 bucket as the destination. |

### OnSuccess

- Kind: structure
- A destination for events that were processed successfully.<br>To retain records of successful [asynchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html#invocation-async-destinations), you can configure an Amazon SNS topic, Amazon SQS queue, Lambda function, or Amazon EventBridge event bus as the destination.<br>Note:<br>`OnSuccess` is not supported in `CreateEventSourceMapping` or `UpdateEventSourceMapping` requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destination` | string | no | length 0..350; pattern `^$\|kafka://([^.]([a-zA-Z0-9\-_.]{0,248}))\|arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) of the destination resource.<br>Note:<br>Amazon SNS destinations have a message size limit of 256 KB. If the combined size of the function request and response payload exceeds the limit, Lambda will drop the payload when sending `OnFailure` event to the destination. For details on this behavior, refer to [Retaining records of asynchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html). |

### Operation

- Kind: structure
- Information about an operation within a durable execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The unique identifier for this operation. |
| `ParentId` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The unique identifier of the parent operation, if this operation is running within a child context. |
| `Name` | string | no | length 1..256; pattern `^[\x20-\x7E]+$` | The customer-provided name for this operation. |
| `Type` | [OperationType](shapes-2.md#operationtype) | yes |  | The type of operation. |
| `SubType` | string | no | length 1..32; pattern `^[a-zA-Z0-9-_]+$` | The subtype of the operation, providing additional categorization. |
| `StartTimestamp` | timestamp | yes |  | The date and time when the operation started, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `EndTimestamp` | timestamp | no |  | The date and time when the operation ended, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `Status` | [OperationStatus](shapes-2.md#operationstatus) | yes |  | The current status of the operation. |
| `ExecutionDetails` | [ExecutionDetails](shapes-1.md#executiondetails) | no |  | Details about the execution, if this operation represents an execution. |
| `ContextDetails` | [ContextDetails](shapes-1.md#contextdetails) | no |  | Details about the context, if this operation represents a context. |
| `StepDetails` | [StepDetails](shapes-2.md#stepdetails) | no |  | Details about the step, if this operation represents a step. |
| `WaitDetails` | [WaitDetails](shapes-2.md#waitdetails) | no |  | Details about the wait operation, if this operation represents a wait. |
| `CallbackDetails` | [CallbackDetails](shapes-1.md#callbackdetails) | no |  |  |
| `ChainedInvokeDetails` | [ChainedInvokeDetails](shapes-1.md#chainedinvokedetails) | no |  |  |

### OperationAction

- Kind: enum

| Value | Description |
|---|---|
| `START` |  |
| `SUCCEED` |  |
| `FAIL` |  |
| `RETRY` |  |
| `CANCEL` |  |

### OperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `STARTED` |  |
| `PENDING` |  |
| `READY` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `CANCELLED` |  |
| `TIMED_OUT` |  |
| `STOPPED` |  |

### OperationType

- Kind: enum

| Value | Description |
|---|---|
| `EXECUTION` |  |
| `CONTEXT` |  |
| `STEP` |  |
| `WAIT` |  |
| `CALLBACK` |  |
| `CHAINED_INVOKE` |  |

### OperationUpdate

- Kind: structure
- An update to be applied to an operation during checkpointing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The unique identifier for this operation. |
| `ParentId` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The unique identifier of the parent operation, if this operation is running within a child context. |
| `Name` | string | no | length 1..256; pattern `^[\x20-\x7E]+$` | The customer-provided name for this operation. |
| `Type` | [OperationType](shapes-2.md#operationtype) | yes |  | The type of operation to update. |
| `SubType` | string | no | length 1..32; pattern `^[a-zA-Z0-9-_]+$` | The subtype of the operation, providing additional categorization. |
| `Action` | [OperationAction](shapes-2.md#operationaction) | yes |  | The action to take on the operation. |
| `Payload` | string | no | length 0..6291456; sensitive | The payload for successful operations. The maximum payload size is 6 MB for synchronous `EXECUTION` operations (RequestResponse invocationType), and 1 MB for asynchronous `EXECUTION` (Event invocationType), `CHAINED_INVOKE`, `CONTEXT`, `STEP`, `WAIT`, and `CALLBACK` operations. |
| `Error` | [ErrorObject](shapes-1.md#errorobject) | no |  | The error information for failed operations. The combined size of all error fields is limited to 1 MB. |
| `ContextOptions` | [ContextOptions](shapes-1.md#contextoptions) | no |  | Options for context operations. |
| `StepOptions` | [StepOptions](shapes-2.md#stepoptions) | no |  | Options for step operations. |
| `WaitOptions` | [WaitOptions](shapes-2.md#waitoptions) | no |  | Options for wait operations. |
| `CallbackOptions` | [CallbackOptions](shapes-1.md#callbackoptions) | no |  |  |
| `ChainedInvokeOptions` | [ChainedInvokeOptions](shapes-1.md#chainedinvokeoptions) | no |  |  |

### PackageType

- Kind: enum

| Value | Description |
|---|---|
| `Zip` |  |
| `Image` |  |

### PauseDetails

- Kind: structure
- Details about a [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) that is pausing or paused.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PauseRequestTimestamp` | timestamp | yes |  | The date and time when you requested the pause, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `Reason` | string | no | length 0..1024; sensitive | The reason that you provided when you paused the execution. This field is only present if you set `IncludeExecutionData` to `true` in the request. |
| `ExecutionTimeoutPaused` | boolean | yes |  | Specifies whether the pause also pauses the execution timeout. |

### PolicyLengthExceededException

- Kind: structure (error, client, HTTP 400)
- The permissions policy for the resource is too large. For more information, see [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `message` | string | no |  |  |

### PreconditionFailedException

- Kind: structure (error, client, HTTP 412)
- The RevisionId provided does not match the latest RevisionId for the Lambda function or alias.<br>- For AddPermission and RemovePermission API operations: Call `GetPolicy` to retrieve the latest RevisionId for your resource.<br>- For all other API operations: Call `GetFunction` or `GetAlias` to retrieve the latest RevisionId for your resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The exception message. |

### PropagateTags

- Kind: structure
- Configuration for tag propagation to managed resources launched by the capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [PropagateTagsMode](shapes-2.md#propagatetagsmode) | no |  | The tag propagation mode. Set to `Explicit` to propagate the tags specified in `ExplicitTags` to managed resources. Set to `None` to disable tag propagation. |
| `ExplicitTags` | map<string, string> | no | length 0..40 | A list of tags to apply to managed resources when `Mode` is set to `Explicit`. You can specify up to 40 tags. |

### PropagateTagsMode

- Kind: enum

| Value | Description |
|---|---|
| `None` | Tag propagation is disabled. No tags are applied to managed resources. |
| `Explicit` | Tags specified in `ExplicitTags` are applied to managed resources at launch. |

### ProvisionedConcurrencyConfigListItem

- Kind: structure
- Details about the provisioned concurrency configuration for a function alias or version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the alias or version. |
| `RequestedProvisionedConcurrentExecutions` | integer | no | range 1.. | The amount of provisioned concurrency requested. |
| `AvailableProvisionedConcurrentExecutions` | integer | no | range 0.. | The amount of provisioned concurrency available. |
| `AllocatedProvisionedConcurrentExecutions` | integer | no | range 0.. | The amount of provisioned concurrency allocated. When a weighted alias is used during linear and canary deployments, this value fluctuates depending on the amount of concurrency that is provisioned for the function versions. |
| `Status` | [ProvisionedConcurrencyStatusEnum](shapes-2.md#provisionedconcurrencystatusenum) | no |  | The status of the allocation process. |
| `StatusReason` | string | no |  | For failed allocations, the reason that provisioned concurrency could not be allocated. |
| `LastModified` | string | no | length 0..100; pattern `^.*$` | The date and time that a user last updated the configuration, in [ISO 8601 format](https://www.iso.org/iso-8601-date-and-time-format.html). |

### ProvisionedConcurrencyConfigNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified configuration does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `message` | string | no |  |  |

### ProvisionedConcurrencyStatusEnum

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `READY` |  |
| `FAILED` |  |

### ProvisionedPollerConfig

- Kind: structure
- The [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-provisioned-mode) configuration for the event source. Use Provisioned Mode to customize the minimum and maximum number of event pollers for your event source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumPollers` | integer | no | range 1..200 | The minimum number of event pollers this event source can scale down to. For Amazon SQS events source mappings, default is 2, and minimum 2 required. For Amazon MSK and self-managed Apache Kafka event source mappings, default is 1. |
| `MaximumPollers` | integer | no | range 1..10000 | The maximum number of event pollers this event source can scale up to. For Amazon SQS event source mappings, the accepted range is between 2 and 10,000, with a default of 200. For Amazon MSK and self-managed Apache Kafka event source mappings, the accepted range is between 1 and 2,000, with a default of 200. |
| `PollerGroupName` | string | no | length 0..128; pattern `^[a-zA-Z0-9-_]*$` | (Amazon MSK and self-managed Apache Kafka) The name of the provisioned poller group. Use this option to group multiple ESMs within the event source's VPC to share Event Poller Unit (EPU) capacity. You can use this option to optimize Provisioned mode costs for your ESMs. You can group up to 100 ESMs per poller group and aggregate maximum pollers across all ESMs in a group cannot exceed 2000. |

### PublicPolicyException

- Kind: structure (error, client, HTTP 400)
- The resource-based policy you tried to add to the Lambda resource would grant public access to it, which isn't allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  | The exception message. |

### RecursiveInvocationException

- Kind: structure (error, client, HTTP 400)
- Lambda has detected your function being invoked in a recursive loop with other Amazon Web Services resources and stopped your function's invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  | The exception message. |

### RecursiveLoop

- Kind: enum

| Value | Description |
|---|---|
| `Allow` |  |
| `Terminate` |  |

### RequestTooLargeException

- Kind: structure (error, client, HTTP 413)
- The request payload exceeded the `Invoke` request body JSON input quota. For more information, see [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `message` | string | no |  |  |

### ResolvedS3Object

- Kind: structure
- Details about the resolved Amazon S3 object that contains a function's deployment package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | no | length 3..63; pattern `^[0-9A-Za-z\.\-_]*(?<!\.)$` | The Amazon S3 bucket that contains the deployment package. |
| `S3Key` | string | no | length 1..1024; pattern `^.*$` | The Amazon S3 key of the deployment package. |
| `S3ObjectVersion` | string | no | length 1..1024; pattern `^.*$` | The version of the deployment package object. |

### ResourceConflictException

- Kind: structure (error, client, HTTP 409)
- The resource already exists, or another operation is in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The exception message. |

### ResourceInUseException

- Kind: structure (error, client, HTTP 400)
- The operation conflicts with the resource's availability. For example, you tried to update an event source mapping in the CREATING state, or you tried to delete an event source mapping currently UPDATING.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource specified in the request does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### ResourceNotReadyException

- Kind: structure (error, server, HTTP 502)
- The function is inactive and its VPC connection is no longer available. Wait for the VPC connection to reestablish and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The exception message. |

### ResponseStreamingInvocationType

- Kind: enum

| Value | Description |
|---|---|
| `RequestResponse` |  |
| `DryRun` |  |

### RetryDetails

- Kind: structure
- Information about retry attempts for an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentAttempt` | integer | no | range 0..; model default `0` | The current attempt number for this operation. |
| `NextAttemptDelaySeconds` | integer | no | range 0.. | The delay before the next retry attempt, in seconds. |

### Runtime

- Kind: enum

| Value | Description |
|---|---|
| `nodejs` |  |
| `nodejs4.3` |  |
| `nodejs6.10` |  |
| `nodejs8.10` |  |
| `nodejs10.x` |  |
| `nodejs12.x` |  |
| `nodejs14.x` |  |
| `nodejs16.x` |  |
| `nodejs18.x` |  |
| `nodejs20.x` |  |
| `nodejs22.x` |  |
| `nodejs24.x` |  |
| `java8` |  |
| `java8.al2` |  |
| `java11` |  |
| `java17` |  |
| `java21` |  |
| `java25` |  |
| `python2.7` |  |
| `python3.6` |  |
| `python3.7` |  |
| `python3.8` |  |
| `python3.9` |  |
| `python3.10` |  |
| `python3.11` |  |
| `python3.12` |  |
| `python3.13` |  |
| `python3.14` |  |
| `dotnetcore1.0` |  |
| `dotnetcore2.0` |  |
| `dotnetcore2.1` |  |
| `dotnetcore3.1` |  |
| `dotnet6` |  |
| `dotnet8` |  |
| `dotnet10` |  |
| `nodejs4.3-edge` |  |
| `go1.x` |  |
| `ruby2.5` |  |
| `ruby2.7` |  |
| `ruby3.2` |  |
| `ruby3.3` |  |
| `ruby3.4` |  |
| `ruby4.0` |  |
| `provided` |  |
| `provided.al2` |  |
| `provided.al2023` |  |
| `nodejs26.x` |  |
| `python3.15` |  |
| `java8.al2023` |  |
| `java11.al2023` |  |
| `java17.al2023` |  |
| `custom` |  |

### RuntimeAliasDeletedException

- Kind: structure (error, client, HTTP 409)
- The runtime alias for your function is no longer available. Update your function to use an available runtime alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | Indicates the exception type for a deleted runtime alias. |
| `message` | string | no |  |  |

### RuntimeVersionConfig

- Kind: structure
- The ARN of the runtime and any errors that occured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuntimeVersionArn` | string | no | length 26..2048; pattern `^((arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}::runtime:.+)\|(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[A-Za-z0-9_.-]{1,128}/version/[A-Za-z0-9_.-]{1,128}))$` | The ARN of the runtime version you want the function to use. |
| `Error` | [RuntimeVersionError](shapes-2.md#runtimeversionerror) | no |  | Error response when Lambda is unable to retrieve the runtime version for a function. |

### RuntimeVersionDeletedException

- Kind: structure (error, client, HTTP 409)
- The runtime version used by your function is no longer available. Update your function to use an available runtime version or runtime alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | Indicates the exception type for a deleted runtime version. |
| `message` | string | no |  |  |

### RuntimeVersionError

- Kind: structure
- Any error returned when the runtime version information for the function could not be retrieved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | The error code. |
| `Message` | string | no | sensitive | The error message. |

### S3FilesConfig

- Kind: structure
- Setting controls how your function accesses data from an Amazon S3 file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectS3Read` | [DirectS3Read](shapes-1.md#directs3read) | no |  | Specifies if a function reads from the file system for the lowest latency, or through Amazon S3 Files feature "direct Amazon S3 bucket reads" for the highest throughput. Valid values:<br>- `AUTO` (default) – Direct reads are active for functions you configure with 512 MB or more of memory.<br>- `ENABLED` – Enforces all reads are directly from the Amazon S3 bucket, regardless of available memory (less than 512 MB).<br>- `DISABLED` – Routes all reads through the file system, regardless of memory configuration.<br>To use direct reads, you must grant the execution role the `s3:GetObject` and `s3:GetObjectVersion` permissions. If a direct read fails, Lambda automatically falls back to reading through the file system. |

### S3FilesMountConnectivityException

- Kind: structure (error, client, HTTP 408)
- The Lambda function couldn't make a network connection to the configured S3 Files access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  | The exception message. |

### S3FilesMountFailureException

- Kind: structure (error, client, HTTP 403)
- The Lambda function couldn't mount the configured S3 Files access point due to a permission or configuration issue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  | The exception message. |

### S3FilesMountTimeoutException

- Kind: structure (error, client, HTTP 408)
- The Lambda function made a network connection to the configured S3 Files access point, but the mount operation timed out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  | The exception message. |

### S3ObjectStorageMode

- Kind: enum
- The method Lambda uses to store a function's deployment package — either by copying the package into Lambda-managed storage (`COPY`) or by referencing it directly from the source Amazon S3 bucket (`REFERENCE`).

| Value | Description |
|---|---|
| `COPY` | The default storage mode. Uploads a copy of your deployment package to Lambda. |
| `REFERENCE` | The reference storage mode. Lambda references the deployment package from the specified Amazon S3 bucket without uploading a copy. |

### ScalingConfig

- Kind: structure
- (Amazon SQS only) The scaling configuration for the event source. To remove the configuration, pass an empty value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumConcurrency` | integer | no | range 2..1000 | Limits the number of concurrent instances that the Amazon SQS event source can invoke. |

### SchemaRegistryEventRecordFormat

- Kind: enum

| Value | Description |
|---|---|
| `JSON` |  |
| `SOURCE` |  |

### SelfManagedEventSource

- Kind: structure
- The self-managed Apache Kafka cluster for your event source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoints` | map<[EndPointType](shapes-1.md#endpointtype), list<string>> | no | length 1..2 | The list of bootstrap servers for your Kafka brokers in the following format: `"KAFKA_BOOTSTRAP_SERVERS": ["abc.xyz.com:xxxx","abc2.xyz.com:xxxx"]`. |

### SelfManagedKafkaEventSourceConfig

- Kind: structure
- Specific configuration settings for a self-managed Apache Kafka event source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsumerGroupId` | string | no | length 1..200; pattern `^[ a-zA-Z0-9-\/*:_+=.@-]*$` | The identifier for the Kafka consumer group to join. The consumer group ID must be unique among all your Kafka event sources. After creating a Kafka event source mapping with the consumer group ID specified, you cannot update this value. For more information, see [Customizable consumer group ID](https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-process.html#services-smaa-topic-add). |
| `SchemaRegistryConfig` | [KafkaSchemaRegistryConfig](shapes-2.md#kafkaschemaregistryconfig) | no |  | Specific configuration settings for a Kafka schema registry. |
| `ConsumptionMode` | [KafkaEventSourceMappingConsumptionMode](shapes-2.md#kafkaeventsourcemappingconsumptionmode) | no |  | The mode that Lambda uses to consume records from your self-managed Apache Kafka topic. Valid values are the following:<br>- `Stream` (default) – Lambda consumes records using a Kafka consumer group and preserves the order of records within each partition.<br>- `Queue` – Lambda consumes records using a Kafka share group. Multiple consumers can process records from the same partition concurrently, so Lambda doesn't preserve per-partition order. To use Queue mode, your cluster must run Apache Kafka version 4.2 or later with share groups enabled.<br>If you omit this parameter, Lambda uses `Stream`.<br>You cannot change `ConsumptionMode` after you create the event source mapping. To use a different consumption mode, create a new event source mapping.<br>When `ConsumptionMode` is `Queue`, the `StartingPosition`, `StartingPositionTimestamp`, and `MaximumBatchingWindowInSeconds` parameters are not supported. |

### SerializedRequestEntityTooLargeException

- Kind: structure (error, client, HTTP 413)
- The request payload exceeded the maximum allowed size for serialized request entities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The error type. |
| `message` | string | no |  |  |

### ServiceException

- Kind: structure (error, server, HTTP 500)
- The Lambda service encountered an internal error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota. For more information about Lambda service quotas, see [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html). To request a quota increase, see [Requesting a quota increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html) in the Service Quotas User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  | The exception message. |

### SnapStart

- Kind: structure
- The function's [Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html) setting. Set `ApplyOn` to `PublishedVersions` to create a snapshot of the initialized execution environment when you publish a function version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplyOn` | [SnapStartApplyOn](shapes-2.md#snapstartapplyon) | no |  | Set to `PublishedVersions` to create a snapshot of the initialized execution environment when you publish a function version. |

### SnapStartApplyOn

- Kind: enum

| Value | Description |
|---|---|
| `PublishedVersions` |  |
| `None` |  |

### SnapStartException

- Kind: structure (error, client, HTTP 400)
- The `afterRestore()` [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html) encountered an error. For more information, check the Amazon CloudWatch logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### SnapStartNotReadyException

- Kind: structure (error, client, HTTP 409)
- Lambda is initializing your function. You can invoke the function when the [function state](https://docs.aws.amazon.com/lambda/latest/dg/functions-states.html) becomes `Active`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### SnapStartOptimizationStatus

- Kind: enum

| Value | Description |
|---|---|
| `On` |  |
| `Off` |  |

### SnapStartRegenerationFailureException

- Kind: structure (error, client, HTTP 409)
- Lambda couldn't regenerate the SnapStart snapshot for the function. SnapStart-enabled functions periodically regenerate snapshots when their underlying runtime or dependencies change; this regeneration failed. Wait for Lambda to retry, or update the function's configuration to trigger a new snapshot. For more information, see [Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  | The exception message. |

### SnapStartResponse

- Kind: structure
- The function's [SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html) setting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplyOn` | [SnapStartApplyOn](shapes-2.md#snapstartapplyon) | no |  | When set to `PublishedVersions`, Lambda creates a snapshot of the execution environment when you publish a function version. |
| `OptimizationStatus` | [SnapStartOptimizationStatus](shapes-2.md#snapstartoptimizationstatus) | no |  | When you provide a [qualified Amazon Resource Name (ARN)](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html#versioning-versions-using), this response element indicates whether SnapStart is activated for the specified function version. |

### SnapStartTimeoutException

- Kind: structure (error, client, HTTP 408)
- Lambda couldn't restore the snapshot within the timeout limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### SourceAccessConfiguration

- Kind: structure
- To secure and define access to your event source, you can specify the authentication protocol, VPC components, or virtual host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [SourceAccessType](shapes-2.md#sourceaccesstype) | no |  | The type of authentication protocol, VPC components, or virtual host for your event source. For example: `"Type":"SASL_SCRAM_512_AUTH"`.<br>- `BASIC_AUTH` – (Amazon MQ) The Secrets Manager secret that stores your broker credentials.<br>- `BASIC_AUTH` – (Self-managed Apache Kafka) The Secrets Manager ARN of your secret key used for SASL/PLAIN authentication of your Apache Kafka brokers.<br>- `VPC_SUBNET` – (Self-managed Apache Kafka) The subnets associated with your VPC. Lambda connects to these subnets to fetch data from your self-managed Apache Kafka cluster.<br>- `VPC_SECURITY_GROUP` – (Self-managed Apache Kafka) The VPC security group used to manage access to your self-managed Apache Kafka brokers.<br>- `SASL_SCRAM_256_AUTH` – (Self-managed Apache Kafka) The Secrets Manager ARN of your secret key used for SASL SCRAM-256 authentication of your self-managed Apache Kafka brokers.<br>- `SASL_SCRAM_512_AUTH` – (Amazon MSK, Self-managed Apache Kafka) The Secrets Manager ARN of your secret key used for SASL SCRAM-512 authentication of your self-managed Apache Kafka brokers.<br>- `VIRTUAL_HOST` –- (RabbitMQ) The name of the virtual host in your RabbitMQ broker. Lambda uses this RabbitMQ host as the event source. This property cannot be specified in an UpdateEventSourceMapping API call.<br>- `CLIENT_CERTIFICATE_TLS_AUTH` – (Amazon MSK, self-managed Apache Kafka) The Secrets Manager ARN of your secret key containing the certificate chain (X.509 PEM), private key (PKCS#8 PEM), and private key password (optional) used for mutual TLS authentication of your MSK/Apache Kafka brokers.<br>- `SERVER_ROOT_CA_CERTIFICATE` – (Self-managed Apache Kafka) The Secrets Manager ARN of your secret key containing the root CA certificate (X.509 PEM) used for TLS encryption of your Apache Kafka brokers.<br>- `OAUTHBEARER_AUTH` – (Self-managed Apache Kafka) The Secrets Manager ARN of your secret key containing the OAuth 2.0 credentials that Lambda uses for SASL/OAUTHBEARER authentication with your Apache Kafka brokers. For the contents of the secret, see [Configuring the OAuth secret](https://docs.aws.amazon.com/lambda/latest/dg/kafka-cluster-auth.html#smaa-auth-oauth-secret).<br>- `OAUTHBEARER_SCOPE` – (Self-managed Apache Kafka) The OAuth 2.0 scope that Lambda requests when it acquires an access token. The `URI` field holds the scope value, not a secret ARN. This type requires `OAUTHBEARER_AUTH`.<br>- `OAUTHBEARER_AUDIENCE` – (Self-managed Apache Kafka) The OAuth 2.0 audience that Lambda requests when it acquires an access token. The `URI` field holds the audience value, not a secret ARN. This type requires either `OAUTHBEARER_AUTH` or `IAM_OAUTHBEARER_AUTH`.<br>- `OAUTHBEARER_LOGICAL_CLUSTER` – (Self-managed Apache Kafka) The logical cluster identifier that Lambda sends to a Confluent Cloud broker. The `URI` field holds the identifier, not a secret ARN. This type requires `OAUTHBEARER_AUTH`.<br>- `OAUTHBEARER_IDENTITY_POOL` – (Self-managed Apache Kafka) The identity pool identifier that Lambda sends to a Confluent Cloud broker. The `URI` field holds the identifier, not a secret ARN. This type requires `OAUTHBEARER_AUTH`.<br>- `IAM_AUTH` – (Self-managed Apache Kafka) Authenticate with Identity and Access Management (IAM). Your function's execution role signs each connection, so there is no secret to provide. Omit the `URI` field for this type.<br>- `IAM_OAUTHBEARER_AUTH` – (Self-managed Apache Kafka) Authenticate with an Amazon Web Services web identity token over SASL/OAUTHBEARER. Lambda requests the token for your function's execution role, so there is no secret to provide. Omit the `URI` field for this type. This type requires `OAUTHBEARER_AUDIENCE` and does not support the other `OAUTHBEARER` types. |
| `URI` | string | no | length 1..200; pattern `^[ a-zA-Z0-9-\/*:_+=.@-]*$` | The value for your chosen configuration in `Type`. For example: `"URI": "arn:aws:secretsmanager:us-east-1:01234567890:secret:MyBrokerSecretName"`. |

### SourceAccessType

- Kind: enum

| Value | Description |
|---|---|
| `BASIC_AUTH` |  |
| `VPC_SUBNET` |  |
| `VPC_SECURITY_GROUP` |  |
| `SASL_SCRAM_512_AUTH` |  |
| `SASL_SCRAM_256_AUTH` |  |
| `VIRTUAL_HOST` |  |
| `CLIENT_CERTIFICATE_TLS_AUTH` |  |
| `SERVER_ROOT_CA_CERTIFICATE` |  |
| `OAUTHBEARER_AUTH` |  |
| `OAUTHBEARER_SCOPE` |  |
| `OAUTHBEARER_AUDIENCE` |  |
| `OAUTHBEARER_LOGICAL_CLUSTER` |  |
| `OAUTHBEARER_IDENTITY_POOL` |  |
| `IAM_AUTH` |  |
| `IAM_OAUTHBEARER_AUTH` |  |

### State

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Active` |  |
| `Inactive` |  |
| `Failed` |  |
| `Deactivating` |  |
| `Deactivated` |  |
| `ActiveNonInvocable` |  |
| `Deleting` |  |

### StateReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `Idle` |  |
| `Creating` |  |
| `Restoring` |  |
| `EniLimitExceeded` |  |
| `InsufficientRolePermissions` |  |
| `InvalidConfiguration` |  |
| `InternalError` |  |
| `SubnetOutOfIPAddresses` |  |
| `InvalidSubnet` |  |
| `InvalidSecurityGroup` |  |
| `ImageDeleted` |  |
| `ImageAccessDenied` |  |
| `InvalidImage` |  |
| `KMSKeyAccessDenied` |  |
| `KMSKeyNotFound` |  |
| `InvalidStateKMSKey` |  |
| `DisabledKMSKey` |  |
| `EFSIOError` |  |
| `EFSMountConnectivityError` |  |
| `EFSMountFailure` |  |
| `EFSMountTimeout` |  |
| `InvalidRuntime` |  |
| `InvalidZipFileException` |  |
| `FunctionError` |  |
| `ServiceQuotaExceededException` |  |
| `VcpuLimitExceeded` |  |
| `CapacityProviderScalingLimitExceeded` |  |
| `InsufficientCapacity` |  |
| `EC2RequestLimitExceeded` |  |
| `FunctionError.InitTimeout` |  |
| `FunctionError.RuntimeInitError` |  |
| `FunctionError.ExtensionInitError` |  |
| `FunctionError.InvalidEntryPoint` |  |
| `FunctionError.InvalidWorkingDirectory` |  |
| `FunctionError.PermissionDenied` |  |
| `FunctionError.TooManyExtensions` |  |
| `FunctionError.InitResourceExhausted` |  |
| `DisallowedByVpcEncryptionControl` |  |
| `DrainingDurableExecutions` |  |
| `IncompatibleAcceleratorInstanceTypes` |  |
| `DependencyError` |  |

### StepDetails

- Kind: structure
- Details about a step operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attempt` | integer | no | range 0..; model default `0` | The current attempt number for this step. |
| `NextAttemptTimestamp` | timestamp | no |  | The date and time when the next attempt is scheduled, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). Only populated when the step is in a pending state. |
| `Result` | string | no | length 0..6291456; sensitive | The JSON response payload from the step operation. |
| `Error` | [ErrorObject](shapes-1.md#errorobject) | no |  | Details about the step failure. |

### StepFailedDetails

- Kind: structure
- Details about a step that failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [EventError](shapes-1.md#eventerror) | yes |  | Details about the step failure. |
| `RetryDetails` | [RetryDetails](shapes-2.md#retrydetails) | yes |  | Information about retry attempts for this step operation. |

### StepOptions

- Kind: structure
- Configuration options for a step operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextAttemptDelaySeconds` | integer | no | range 1..31622400 | The delay in seconds before the next retry attempt. |

### StepStartedDetails

- Kind: structure
- Details about a step that has started.

(no members)

### StepSucceededDetails

- Kind: structure
- Details about a step that succeeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Result` | [EventResult](shapes-1.md#eventresult) | yes |  | The response payload from the successful operation. |
| `RetryDetails` | [RetryDetails](shapes-2.md#retrydetails) | yes |  | Information about retry attempts for this step operation. |

### StopDurableExecutionsByFunctionDetails

- Kind: structure
- The filters and progress of a job that `StopDurableExecutionsByFunction` started. For more information, see [Stop job progress](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html#durable-execution-jobs-stop-progress).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Qualifier` | string | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | The function version whose executions the job stops. This field isn't present for a job that covers all versions. |
| `ExecutionStatuses` | list<[StopDurableExecutionsByFunctionStatusFilter](shapes-2.md#stopdurableexecutionsbyfunctionstatusfilter)> | no | length 1..2 | The statuses of the executions that the job stops. |
| `StartedBefore` | timestamp | no |  | The job stops only executions that started before this time. If you didn't specify `StartedBefore` in the request, this is the time when Lambda received the request. |
| `DryRun` | boolean | no | model default `false` | Specifies whether the job is a dry run, which counts the matching executions without stopping them. |
| `ApproximateExecutionsToStopCount` | long | no | model default `0` | The approximate number of executions that matched the filters when the job counted them, before it started stopping executions. While the job is counting, this value increases. Because executions can start, finish, or change status while the job runs, the number of executions that the job stops can differ from this count. |
| `StoppedExecutionCount` | long | no | model default `0` | The number of executions that the job has stopped. This count also includes executions that had already finished when the job reached them, so it can be higher than the number of executions that the job changed to `STOPPED`. For a dry run, this value is 0. |
| `StopReason` | string | no | length 0..1024 | The reason that you specified when you started the job. |

### StopDurableExecutionsByFunctionStatusFilter

- Kind: enum
- An execution status that `StopDurableExecutionsByFunction` can stop.

| Value | Description |
|---|---|
| `RUNNING` |  |
| `PAUSED` |  |

### SubnetIPAddressLimitReachedException

- Kind: structure (error, server, HTTP 502)
- Lambda couldn't set up VPC access for the Lambda function because one or more configured subnets has no available IP addresses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### SystemLogLevel

- Kind: enum

| Value | Description |
|---|---|
| `DEBUG` |  |
| `INFO` |  |
| `WARN` |  |

### TagsError

- Kind: structure
- An object that contains details about an error related to retrieving tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 10..21; pattern `^[A-Za-z]+Exception$` | The error code. |
| `Message` | string | yes | length 84..1000; pattern `^.*$` | The error message. |

### TargetTrackingScalingPolicy

- Kind: structure
- A scaling policy for the capacity provider that automatically adjusts capacity to maintain a target value for a specific metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedMetricType` | [CapacityProviderPredefinedMetricType](shapes-1.md#capacityproviderpredefinedmetrictype) | yes |  | The predefined metric type to track for scaling decisions. Use `LambdaCapacityProviderAverageCPUUtilization` to scale on the average CPU utilization of compute instances, or `LambdaCapacityProviderAverageGPUUtilization` to scale on the average GPU utilization of GPU instances. |
| `TargetValue` | double | yes | range 0..100 | The target value for the metric that the scaling policy attempts to maintain through scaling actions. |

### TenancyConfig

- Kind: structure
- Specifies the tenant isolation mode configuration for a Lambda function. This allows you to configure specific tenant isolation strategies for your function invocations. Tenant isolation configuration cannot be modified after function creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantIsolationMode` | [TenantIsolationMode](shapes-2.md#tenantisolationmode) | yes |  | Tenant isolation mode allows for invocation to be sent to a corresponding execution environment dedicated to a specific tenant ID. |

### TenantIsolationMode

- Kind: enum

| Value | Description |
|---|---|
| `PER_TENANT` |  |

### ThrottleReason

- Kind: enum

| Value | Description |
|---|---|
| `ConcurrentInvocationLimitExceeded` |  |
| `FunctionInvocationRateLimitExceeded` |  |
| `ReservedFunctionConcurrentInvocationLimitExceeded` |  |
| `ReservedFunctionInvocationRateLimitExceeded` |  |
| `CallerRateLimitExceeded` |  |
| `ConcurrentSnapshotCreateLimitExceeded` |  |
| `ConcurrentJobLimitExceeded` |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The request throughput limit was exceeded. For more information, see [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#api-requests).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retryAfterSeconds` | string | no |  | The number of seconds the caller should wait before retrying. |
| `Type` | string | no |  |  |
| `message` | string | no |  |  |
| `Reason` | [ThrottleReason](shapes-2.md#throttlereason) | no |  |  |

### TraceHeader

- Kind: structure
- Contains trace headers for the Lambda durable execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `XAmznTraceId` | string | no | length 0..8192 | The X-Ray trace header associated with the durable execution. |

### TracingConfig

- Kind: structure
- The function's [X-Ray](https://docs.aws.amazon.com/lambda/latest/dg/services-xray.html) tracing configuration. To sample and record incoming requests, set `Mode` to `Active`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [TracingMode](shapes-2.md#tracingmode) | no |  | The tracing mode. |

### TracingConfigResponse

- Kind: structure
- The function's X-Ray tracing configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [TracingMode](shapes-2.md#tracingmode) | no |  | The tracing mode. |

### TracingMode

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `PassThrough` |  |

### UnsupportedMediaTypeException

- Kind: structure (error, client, HTTP 415)
- The content type of the `Invoke` request body is not JSON.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `message` | string | no |  |  |

### UpdateRuntimeOn

- Kind: enum

| Value | Description |
|---|---|
| `Auto` |  |
| `Manual` |  |
| `FunctionUpdate` |  |

### VpcConfig

- Kind: structure
- The VPC security groups and subnets that are attached to a Lambda function. For more information, see [Configuring a Lambda function to access resources in a VPC](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no | length 0..16 | A list of VPC subnet IDs. |
| `SecurityGroupIds` | list<string> | no | length 0..5 | A list of VPC security group IDs. |
| `Ipv6AllowedForDualStack` | boolean | no |  | Allows outbound IPv6 traffic on VPC functions that are connected to dual-stack subnets. |

### VpcConfigResponse

- Kind: structure
- The VPC security groups and subnets that are attached to a Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no | length 0..16 | A list of VPC subnet IDs. |
| `SecurityGroupIds` | list<string> | no | length 0..5 | A list of VPC security group IDs. |
| `VpcId` | string | no |  | The ID of the VPC. |
| `Ipv6AllowedForDualStack` | boolean | no |  | Allows outbound IPv6 traffic on VPC functions that are connected to dual-stack subnets. |

### WaitCancelledDetails

- Kind: structure
- Details about a wait operation that was cancelled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [EventError](shapes-1.md#eventerror) | no |  | Details about why the wait operation was cancelled. |

### WaitDetails

- Kind: structure
- Details about a wait operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledEndTimestamp` | timestamp | no |  | The date and time when the wait operation is scheduled to complete, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |

### WaitOptions

- Kind: structure
- Specifies how long the durable execution waits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WaitSeconds` | integer | no | range 1..31622400 | The duration to wait, in seconds. |

### WaitStartedDetails

- Kind: structure
- Details about a wait operation that has started.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Duration` | integer | yes | range 0.. | The duration to wait, in seconds. |
| `ScheduledEndTimestamp` | timestamp | yes |  | The date and time when the wait operation is scheduled to complete, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |

### WaitSucceededDetails

- Kind: structure
- Details about a wait operation that succeeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Duration` | integer | no | range 0.. | The wait duration, in seconds. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: members of the data type `LayerVersionsListItem`: the model description of `CompatibleRuntimes` says "The following list includes deprecated runtimes. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)

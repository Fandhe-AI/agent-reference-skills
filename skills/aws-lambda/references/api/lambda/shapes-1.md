---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json
---

# AWS Lambda data types (lambda) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lambda`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json#L4594-L4603 (shape `ContextStartedDetails`, lines 4594-4603 of the model file, verbatim):

```json
    "com.amazonaws.lambda#ContextStartedDetails": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Details about a context that has started.</p>",
        "smithy.api#tags": [
          "feature:public"
        ]
      }
    },
```

## Options / Props

### AcceleratorConfig

- Kind: structure
- The accelerator resource settings for a Lambda execution environment, including the amount of accelerator memory to allocate. To use an accelerator, the function must also have a capacity provider configuration (`CapacityProviderConfig`) for Lambda Managed Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorMemorySize` | [AcceleratorMemoryGB](shapes-1.md#acceleratormemorygb) | yes |  | The minimum amount of memory (in GB) of each accelerator device exposed to the execution environment. Lambda might allocate more, depending on the accelerator instance types available. Valid values: 3, 6, 12, 16, 24, 48. |

### AcceleratorMemoryGB

- Kind: intEnum

| Value | Description |
|---|---|
| `3` | Allocates at least 3 GB of accelerator memory to each execution environment. |
| `6` | Allocates at least 6 GB of accelerator memory to each execution environment. |
| `12` | Allocates at least 12 GB of accelerator memory to each execution environment. |
| `16` | Allocates at least 16 GB of accelerator memory to each execution environment. |
| `24` | Allocates at least 24 GB of accelerator memory to each execution environment. |
| `48` | Allocates at least 48 GB of accelerator memory to each execution environment. |

### AccountLimit

- Kind: structure
- Limits that are related to concurrency and storage. All file and storage sizes are in bytes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalCodeSize` | long | no | model default `0` | The amount of storage space that you can use for all deployment packages and layer archives. |
| `CodeSizeUnzipped` | long | no | model default `0` | The maximum size of a function's deployment package and layers when they're extracted. |
| `CodeSizeZipped` | long | no | model default `0` | The maximum size of a deployment package when it's uploaded directly to Lambda. Use Amazon S3 for larger files. |
| `ConcurrentExecutions` | integer | no | model default `0` | The maximum number of simultaneous function executions. |
| `UnreservedConcurrentExecutions` | integer | no | range 0.. | The maximum number of simultaneous function executions, minus the capacity that's reserved for individual functions with PutFunctionConcurrency. |

### AccountUsage

- Kind: structure
- The number of functions and amount of storage in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalCodeSize` | long | no | model default `0` | The amount of storage space, in bytes, that's being used by deployment packages and layer archives. |
| `FunctionCount` | long | no | model default `0` | The number of Lambda functions. |

### AliasConfiguration

- Kind: structure
- Provides configuration information about a Lambda function [alias](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the alias. |
| `Name` | string | no | length 1..128; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_]+)$` | The name of the alias. |
| `FunctionVersion` | string | no | length 1..1024; pattern `^(\$LATEST\|[0-9]+)$` | The function version that the alias invokes. |
| `Description` | string | no | length 0..256 | A description of the alias. |
| `RoutingConfig` | [AliasRoutingConfiguration](shapes-1.md#aliasroutingconfiguration) | no |  | The [routing configuration](https://docs.aws.amazon.com/lambda/latest/dg/lambda-traffic-shifting-using-aliases.html) of the alias. |
| `RevisionId` | string | no |  | A unique identifier that changes when you update the alias. |

### AliasLimitExceededException

- Kind: structure (error, client, HTTP 400)
- Lambda couldn't create the alias because your Amazon Web Services account has exceeded the maximum number of aliases allowed per Lambda function. For more information, see [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The exception message. |

### AliasRoutingConfiguration

- Kind: structure
- The [traffic-shifting](https://docs.aws.amazon.com/lambda/latest/dg/lambda-traffic-shifting-using-aliases.html) configuration of a Lambda function alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdditionalVersionWeights` | map<string, double> | no |  | The second version, and the percentage of traffic that's routed to it. |

### AllowedPublishers

- Kind: structure
- List of signing profiles that can sign a code package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SigningProfileVersionArns` | list<string> | yes | length 1..20 | The Amazon Resource Name (ARN) for each of the signing profiles. A signing profile defines a trusted user who can sign a code package. |

### AmazonManagedKafkaEventSourceConfig

- Kind: structure
- Specific configuration settings for an Amazon Managed Streaming for Apache Kafka (Amazon MSK) event source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsumerGroupId` | string | no | length 1..200; pattern `^[ a-zA-Z0-9-\/*:_+=.@-]*$` | The identifier for the Kafka consumer group to join. The consumer group ID must be unique among all your Kafka event sources. After creating a Kafka event source mapping with the consumer group ID specified, you cannot update this value. For more information, see [Customizable consumer group ID](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html#services-msk-consumer-group-id). |
| `SchemaRegistryConfig` | [KafkaSchemaRegistryConfig](shapes-2.md#kafkaschemaregistryconfig) | no |  | Specific configuration settings for a Kafka schema registry. |

### ApplicationLogLevel

- Kind: enum

| Value | Description |
|---|---|
| `TRACE` |  |
| `DEBUG` |  |
| `INFO` |  |
| `WARN` |  |
| `ERROR` |  |
| `FATAL` |  |

### Architecture

- Kind: enum

| Value | Description |
|---|---|
| `x86_64` |  |
| `arm64` |  |

### CallbackDetails

- Kind: structure
- Contains details about a callback operation in a durable execution, including the callback token and timeout configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallbackId` | string | no | length 1..1024; pattern `^[A-Za-z0-9+/]+={0,2}$` | The callback ID. Callback IDs are generated by the `DurableContext` when a durable function calls `ctx.waitForCallback`. |
| `Result` | string | no | length 0..6291456; sensitive | The response payload from the callback operation as a string. |
| `Error` | [ErrorObject](shapes-1.md#errorobject) | no |  | An error object that contains details about the failure. |

### CallbackFailedDetails

- Kind: structure
- Contains details about a failed callback operation, including error information and the reason for failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [EventError](shapes-1.md#eventerror) | yes |  | An error object that contains details about the failure. |

### CallbackOptions

- Kind: structure
- Configuration options for callback operations in durable executions, including timeout settings and retry behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeoutSeconds` | integer | no | range 0..99999999; model default `0` | The timeout for the callback operation in seconds. If not specified or set to 0, the callback has no timeout. |
| `HeartbeatTimeoutSeconds` | integer | no | range 0..99999999; model default `0` | The heartbeat timeout for the callback operation, in seconds. If not specified or set to 0, heartbeat timeout is disabled. |

### CallbackStartedDetails

- Kind: structure
- Contains details about a callback operation that has started, including timing information and callback metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallbackId` | string | yes | length 1..1024; pattern `^[A-Za-z0-9+/]+={0,2}$` | The callback ID. Callback IDs are generated by the `DurableContext` when a durable function calls `ctx.waitForCallback`. |
| `HeartbeatTimeout` | integer | no | range 0.. | The heartbeat timeout value, in seconds. |
| `Timeout` | integer | no | range 0.. | The timeout value, in seconds. |

### CallbackSucceededDetails

- Kind: structure
- Contains details about a successfully completed callback operation, including the result data and completion timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Result` | [EventResult](shapes-1.md#eventresult) | yes |  | The response payload from the successful operation. |

### CallbackTimedOutDetails

- Kind: structure
- Contains details about a callback operation that timed out, including timeout duration and any partial results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [EventError](shapes-1.md#eventerror) | yes |  | Details about the callback timeout. |

### CallbackTimeoutException

- Kind: structure (error, client, HTTP 400)
- The callback ID token has either expired or the callback associated with the token has already been closed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  |  |

### CapacityProvider

- Kind: structure
- A capacity provider manages compute resources for Lambda functions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityProviderArn` | string | yes | length 1..140; pattern `^arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:capacity-provider:[a-zA-Z0-9-_]+$` | The Amazon Resource Name (ARN) of the capacity provider. |
| `State` | [CapacityProviderState](shapes-1.md#capacityproviderstate) | yes |  | The current state of the capacity provider. |
| `VpcConfig` | [CapacityProviderVpcConfig](shapes-1.md#capacityprovidervpcconfig) | yes |  | The VPC configuration for the capacity provider. |
| `PermissionsConfig` | [CapacityProviderPermissionsConfig](shapes-1.md#capacityproviderpermissionsconfig) | yes |  | The permissions configuration for the capacity provider. |
| `InstanceRequirements` | [InstanceRequirements](shapes-1.md#instancerequirements) | no |  | The instance requirements for compute resources managed by the capacity provider. |
| `CapacityProviderScalingConfig` | [CapacityProviderScalingConfig](shapes-1.md#capacityproviderscalingconfig) | no |  | The scaling configuration for the capacity provider. |
| `KmsKeyArn` | string | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the KMS key used to encrypt the capacity provider's resources. |
| `LastModified` | string | no | length 0..100; pattern `^.*$` | The date and time when the capacity provider was last modified. |
| `PropagateTags` | [PropagateTags](shapes-2.md#propagatetags) | no |  |  |
| `TelemetryConfig` | [CapacityProviderTelemetryConfig](shapes-1.md#capacityprovidertelemetryconfig) | no |  | The telemetry configuration for the capacity provider, including logging settings. |

### CapacityProviderConfig

- Kind: structure
- Configuration for the capacity provider that manages compute resources for Lambda functions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LambdaManagedInstancesCapacityProviderConfig` | [LambdaManagedInstancesCapacityProviderConfig](shapes-2.md#lambdamanagedinstancescapacityproviderconfig) | yes |  | Configuration for Lambda-managed instances used by the capacity provider. |

### CapacityProviderLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The maximum number of capacity providers for your account has been exceeded. For more information, see [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  |  |

### CapacityProviderLoggingConfig

- Kind: structure
- The capacity provider's Amazon CloudWatch Logs configuration settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SystemLogLevel` | [SystemLogLevel](shapes-2.md#systemloglevel) | no |  | Set this property to filter the system logs for your capacity provider that Lambda sends to CloudWatch. Lambda only sends system logs at the selected level of detail and lower, where `DEBUG` is the highest level and `WARN` is the lowest. |
| `LogGroup` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the Amazon CloudWatch log group the capacity provider sends logs to. By default, Lambda capacity providers send logs to a default log group named `/aws/lambda/capacity-provider/<capacity provider name>`. To use a different log group, enter an existing log group or enter a new log group name. |

### CapacityProviderPermissionsConfig

- Kind: structure
- Configuration that specifies the permissions required for the capacity provider to manage compute resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityProviderOperatorRoleArn` | string | yes | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that the capacity provider uses to manage compute instances and other Amazon Web Services resources. |

### CapacityProviderPredefinedMetricType

- Kind: enum

| Value | Description |
|---|---|
| `LambdaCapacityProviderAverageCPUUtilization` |  |
| `LambdaCapacityProviderAverageGPUUtilization` |  |

### CapacityProviderScalingConfig

- Kind: structure
- Configuration that defines how the capacity provider scales compute instances based on demand and policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxVCpuCount` | integer | no | range 2..15000 | The maximum number of vCPUs that the capacity provider can provision across all compute instances. |
| `ScalingMode` | [CapacityProviderScalingMode](shapes-1.md#capacityproviderscalingmode) | no |  | The scaling mode that determines how the capacity provider responds to changes in demand. |
| `ScalingPolicies` | list<[TargetTrackingScalingPolicy](shapes-2.md#targettrackingscalingpolicy)> | no | length 1..10 | A list of scaling policies that define how the capacity provider scales compute instances based on metrics and thresholds. |

### CapacityProviderScalingMode

- Kind: enum

| Value | Description |
|---|---|
| `Auto` |  |
| `Manual` |  |

### CapacityProviderState

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Active` |  |
| `Failed` |  |
| `Deleting` |  |

### CapacityProviderTelemetryConfig

- Kind: structure
- Configuration that specifies the telemetry collection for the capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoggingConfig` | [CapacityProviderLoggingConfig](shapes-1.md#capacityproviderloggingconfig) | no |  | The capacity provider's Amazon CloudWatch Logs configuration settings. |

### CapacityProviderVpcConfig

- Kind: structure
- VPC configuration that specifies the network settings for compute instances managed by the capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | yes | length 1..16 | A list of subnet IDs where the capacity provider launches compute instances. |
| `SecurityGroupIds` | list<string> | yes | length 0..5 | A list of security group IDs that control network access for compute instances managed by the capacity provider. |

### ChainedInvokeDetails

- Kind: structure
- Contains details about a chained function invocation in a durable execution, including the target function and invocation parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Result` | string | no | length 0..6291456; sensitive | The response payload from the chained invocation. |
| `Error` | [ErrorObject](shapes-1.md#errorobject) | no |  | Details about the chained invocation failure. |

### ChainedInvokeFailedDetails

- Kind: structure
- Contains details about a failed chained function invocation, including error information and failure reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [EventError](shapes-1.md#eventerror) | yes |  | Details about the chained invocation failure. |

### ChainedInvokeOptions

- Kind: structure
- Configuration options for chained function invocations in durable executions, including retry settings and timeout configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionName` | string | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function to invoke. |
| `TenantId` | string | no | length 1..256; pattern `^[a-zA-Z0-9\._:\/=+\-@ ]+$` | The tenant identifier for the chained invocation. |
| `ClientContext` | string | no | length 0..3583 | Up to 3,583 bytes of base64-encoded data about the invoking durable function to pass to the invoked function in the context object. |
| `XAmznTraceId` | string | no | length 0..8192 | The X-Ray trace header to use when starting the chained invocation. This parameter is optional. If you omit this value, the child invocation inherits the parent durable execution's trace header.<br>Specify this value on the `START` update for the chained invocation operation. For more information about the header format, see [Tracing header](https://docs.aws.amazon.com/xray/latest/devguide/xray-concepts.html#xray-concepts-tracingheader) in the X-Ray Developer Guide. |

### ChainedInvokeStartedDetails

- Kind: structure
- Contains details about a chained function invocation that has started execution, including start time and execution context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionName` | string | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function being invoked. |
| `TenantId` | string | no | length 1..256; pattern `^[a-zA-Z0-9\._:\/=+\-@ ]+$` | The tenant identifier for the chained invocation. |
| `Input` | [EventInput](shapes-1.md#eventinput) | no |  | The JSON input payload provided to the chained invocation. |
| `ExecutedVersion` | string | no | length 1..1024; pattern `^(\$LATEST(\.PUBLISHED)?\|[0-9]+)$` | The version of the function that was executed. |
| `DurableExecutionArn` | string | no | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) that identifies the durable execution. |

### ChainedInvokeStoppedDetails

- Kind: structure
- Details about a chained invocation that was stopped.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [EventError](shapes-1.md#eventerror) | yes |  | Details about why the chained invocation stopped. |

### ChainedInvokeSucceededDetails

- Kind: structure
- Details about a chained invocation that succeeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Result` | [EventResult](shapes-1.md#eventresult) | yes |  | The response payload from the successful operation. |

### ChainedInvokeTimedOutDetails

- Kind: structure
- Details about a chained invocation that timed out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [EventError](shapes-1.md#eventerror) | yes |  | Details about the chained invocation timeout. |

### CheckpointUpdatedExecutionState

- Kind: structure
- Contains operations that have been updated since the last checkpoint, such as completed asynchronous work like timers or callbacks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operations` | list<[Operation](shapes-2.md#operation)> | no |  | A list of operations that have been updated since the last checkpoint. |
| `NextMarker` | string | no |  | Indicates that more results are available. Use this value in a subsequent call to retrieve the next page of results. |

### CodeArtifactUserDeletedException

- Kind: structure (error, client, HTTP 409)
- The Lambda function couldn't be invoked because its code artifact user has been deleted. Wait for Lambda to provision a new code artifact user, or update the function's code package to recreate it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The exception message. |

### CodeArtifactUserFailedException

- Kind: structure (error, client, HTTP 409)
- The Lambda function couldn't be invoked because provisioning of its code artifact user failed. Update the function's code package or check the Lambda function's `State` and `StateReasonCode` for additional context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The exception message. |

### CodeArtifactUserPendingException

- Kind: structure (error, client, HTTP 409)
- The Lambda function couldn't be invoked because its code artifact user is still being provisioned. Wait for the function's `State` to become `Active` and try the request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The exception message. |

### CodeSigningConfig

- Kind: structure
- Details about a [Code signing configuration](https://docs.aws.amazon.com/lambda/latest/dg/configuration-codesigning.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeSigningConfigId` | string | yes | pattern `^csc-[a-zA-Z0-9-_\.]{17}$` | Unique identifer for the Code signing configuration. |
| `CodeSigningConfigArn` | string | yes | length 0..200; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:code-signing-config:csc-[a-z0-9]{17}$` | The Amazon Resource Name (ARN) of the Code signing configuration. |
| `Description` | string | no | length 0..256 | Code signing configuration description. |
| `AllowedPublishers` | [AllowedPublishers](shapes-1.md#allowedpublishers) | yes |  | List of allowed publishers. |
| `CodeSigningPolicies` | [CodeSigningPolicies](shapes-1.md#codesigningpolicies) | yes |  | The code signing policy controls the validation failure action for signature mismatch or expiry. |
| `LastModified` | string | yes | length 0..100; pattern `^.*$` | The date and time that the Code signing configuration was last modified, in ISO-8601 format (YYYY-MM-DDThh:mm:ss.sTZD). |

### CodeSigningConfigNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified code signing configuration does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### CodeSigningPolicies

- Kind: structure
- Code signing configuration [policies](https://docs.aws.amazon.com/lambda/latest/dg/configuration-codesigning.html#config-codesigning-policies) specify the validation failure action for signature mismatch or expiry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UntrustedArtifactOnDeployment` | [CodeSigningPolicy](shapes-1.md#codesigningpolicy) | no |  | Code signing configuration policy for deployment validation failure. If you set the policy to `Enforce`, Lambda blocks the deployment request if signature validation checks fail. If you set the policy to `Warn`, Lambda allows the deployment and issues a new Amazon CloudWatch metric (`SignatureValidationErrors`) and also stores the warning in the CloudTrail log.<br>Default value: `Warn` |

### CodeSigningPolicy

- Kind: enum

| Value | Description |
|---|---|
| `Warn` |  |
| `Enforce` |  |

### CodeStorageExceededException

- Kind: structure (error, client, HTTP 400)
- Your Amazon Web Services account has exceeded its maximum total code size. For more information, see [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  |  |

### CodeVerificationFailedException

- Kind: structure (error, client, HTTP 400)
- The code signature failed one or more of the validation checks for signature mismatch or expiry, and the code signing policy is set to ENFORCE. Lambda blocks the deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### Concurrency

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedConcurrentExecutions` | integer | no | range 0.. | The number of concurrent executions that are reserved for this function. For more information, see [Managing Lambda reserved concurrency](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html). |

### ContextDetails

- Kind: structure
- Details about a durable execution context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplayChildren` | boolean | no |  | Whether the state data of child operations of this completed context should be included in the invoke payload and `GetDurableExecutionState` response. |
| `Result` | string | no | length 0..6291456; sensitive | The response payload from the context. |
| `Error` | [ErrorObject](shapes-1.md#errorobject) | no |  | Details about the context failure. |

### ContextFailedDetails

- Kind: structure
- Details about a context that failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [EventError](shapes-1.md#eventerror) | yes |  | Details about the context failure. |

### ContextOptions

- Kind: structure
- Configuration options for a durable execution context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplayChildren` | boolean | no |  | Whether the state data of children of the completed context should be included in the invoke payload and `GetDurableExecutionState` response. |

### ContextStartedDetails

- Kind: structure
- Details about a context that has started.

(no members)

### ContextSucceededDetails

- Kind: structure
- Details about a context that succeeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Result` | [EventResult](shapes-1.md#eventresult) | yes |  | The JSON response payload from the successful context. |

### Cors

- Kind: structure
- The [cross-origin resource sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) settings for your Lambda function URL. Use CORS to grant access to your function URL from any origin. You can also use CORS to control access for specific HTTP headers and methods in requests to your function URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowCredentials` | boolean | no |  | Whether to allow cookies or other credentials in requests to your function URL. The default is `false`. |
| `AllowHeaders` | list<string> | no | length 0..100 | The HTTP headers that origins can include in requests to your function URL. For example: `Date`, `Keep-Alive`, `X-Custom-Header`. |
| `AllowMethods` | list<string> | no | length 0..6 | The HTTP methods that are allowed when calling your function URL. For example: `GET`, `POST`, `DELETE`, or the wildcard character (`*`). |
| `AllowOrigins` | list<string> | no | length 0..100 | The origins that can access your function URL. You can list any number of specific origins, separated by a comma. For example: `https://www.example.com`, `http://localhost:60905`.<br>Alternatively, you can grant access to all origins using the wildcard character (`*`). |
| `ExposeHeaders` | list<string> | no | length 0..100 | The HTTP headers in your function response that you want to expose to origins that call your function URL. For example: `Date`, `Keep-Alive`, `X-Custom-Header`. |
| `MaxAge` | integer | no | range 0..86400 | The maximum amount of time, in seconds, that web browsers can cache results of a preflight request. By default, this is set to `0`, which means that the browser doesn't cache results. |

### DeadLetterConfig

- Kind: structure
- The [dead-letter queue](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html#invocation-dlq) for failed asynchronous invocations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetArn` | string | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The Amazon Resource Name (ARN) of an Amazon SQS queue or Amazon SNS topic. |

### DestinationConfig

- Kind: structure
- A configuration object that specifies the destination of an event after Lambda processes it. For more information, see [Adding a destination](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html#invocation-async-destinations).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OnSuccess` | [OnSuccess](shapes-2.md#onsuccess) | no |  | The destination configuration for successful invocations. Not supported in `CreateEventSourceMapping` or `UpdateEventSourceMapping`. |
| `OnFailure` | [OnFailure](shapes-2.md#onfailure) | no |  | The destination configuration for failed invocations. |

### DirectS3Read

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `AUTO` |  |

### DocumentDBEventSourceConfig

- Kind: structure
- Specific configuration settings for a DocumentDB event source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | no | length 1..63; pattern `^[^ /\.$\x22]*$` | The name of the database to consume within the DocumentDB cluster. |
| `CollectionName` | string | no | length 1..57; pattern `^(^(?!(system\x2e)))(^[_a-zA-Z0-9])([^$]*)$` | The name of the collection to consume within the database. If you do not specify a collection, Lambda consumes all collections. |
| `FullDocument` | [FullDocument](shapes-1.md#fulldocument) | no |  | Determines what DocumentDB sends to your event stream during document update operations. If set to UpdateLookup, DocumentDB sends a delta describing the changes, along with a copy of the entire document. Otherwise, DocumentDB sends only a partial document that contains the changes. |

### DurableConfig

- Kind: structure
- Configuration settings for [durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html), including execution timeout, retention period for execution history, and an optional ARN of the Key Management Service (KMS) customer managed key that is used to encrypt your durable execution's payload data, including input, output, and error payloads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KMSKeyArn` | string | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that is used to encrypt your durable execution's payload data, including input, output, and error payloads. |
| `RetentionPeriodInDays` | integer | no | range 1..90 | The number of days to retain execution history after a durable execution completes. After this period, execution history is no longer available through the GetDurableExecutionHistory API. |
| `ExecutionTimeout` | integer | no | range 1..31622400 | The maximum time (in seconds) that a durable execution can run before timing out. This timeout applies to the entire durable execution, not individual function invocations. |

### DurableExecutionAlreadyStartedException

- Kind: structure (error, client, HTTP 409)
- The durable execution with the specified name has already been started. Each durable execution name must be unique within the function. Use a different name or check the status of the existing execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  |  |

### EC2AccessDeniedException

- Kind: structure (error, server, HTTP 502)
- Need additional permissions to configure VPC settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### EC2ThrottledException

- Kind: structure (error, server, HTTP 502)
- Amazon EC2 throttled Lambda during Lambda function initialization using the execution role provided for the function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### EC2UnexpectedException

- Kind: structure (error, server, HTTP 502)
- Lambda received an unexpected Amazon EC2 client exception while setting up for the Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |
| `EC2ErrorCode` | string | no |  |  |

### EFSIOException

- Kind: structure (error, client, HTTP 410)
- An error occurred when reading from or writing to a connected file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### EFSMountConnectivityException

- Kind: structure (error, client, HTTP 408)
- The Lambda function couldn't make a network connection to the configured file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### EFSMountFailureException

- Kind: structure (error, client, HTTP 403)
- The Lambda function couldn't mount the configured file system due to a permission or configuration issue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### EFSMountTimeoutException

- Kind: structure (error, client, HTTP 408)
- The Lambda function made a network connection to the configured file system, but the mount operation timed out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### ENILimitReachedException

- Kind: structure (error, server, HTTP 502)
- Lambda couldn't create an elastic network interface in the VPC, specified as part of Lambda function configuration, because the limit for network interfaces has been reached. For more information, see [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### ENINotReadyException

- Kind: structure (error, server, HTTP 502)
- Lambda couldn't invoke the Lambda function because the elastic network interface (ENI) configured for its VPC connection isn't ready yet. Wait a few moments and try the request again. For more information about VPC configuration, see [Configuring a Lambda function to access resources in a VPC](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  | The exception message. |

### EndPointType

- Kind: enum

| Value | Description |
|---|---|
| `KAFKA_BOOTSTRAP_SERVERS` |  |

### Environment

- Kind: structure
- A function's environment variable settings. You can use environment variables to adjust your function's behavior without updating code. An environment variable is a pair of strings that are stored in a function's version-specific configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Variables` | map<string, string> | no | sensitive | Environment variable key-value pairs. For more information, see [Using Lambda environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html). |

### EnvironmentError

- Kind: structure
- Error messages for environment variables that couldn't be applied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | The error code. |
| `Message` | string | no | sensitive | The error message. |

### EnvironmentResponse

- Kind: structure
- The results of an operation to update or read environment variables. If the operation succeeds, the response contains the environment variables. If it fails, the response contains details about the error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Variables` | map<string, string> | no | sensitive | Environment variable key-value pairs. Omitted from CloudTrail logs. |
| `Error` | [EnvironmentError](shapes-1.md#environmenterror) | no |  | Error messages for environment variables that couldn't be applied. |

### EphemeralStorage

- Kind: structure
- The size of the function's `/tmp` directory in MB. The default value is 512, but can be any whole number between 512 and 10,240 MB. For functions that use `AcceleratorConfig`, the maximum is 32,768 MB. For more information, see [Configuring ephemeral storage (console)](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html#configuration-ephemeral-storage).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Size` | integer | yes | range 512..32768 | The size of the function's `/tmp` directory. |

### ErrorObject

- Kind: structure
- An object that contains error information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorMessage` | string | no | sensitive | A human-readable error message. |
| `ErrorType` | string | no | sensitive | The error type. |
| `ErrorData` | string | no | sensitive | Machine-readable error data. |
| `StackTrace` | list<string> | no |  | Stack trace information for the error. |

### Event

- Kind: structure
- An event that occurred during the execution of a durable function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventType` | [EventType](shapes-1.md#eventtype) | no |  | The type of event that occurred. |
| `SubType` | string | no | length 1..32; pattern `^[a-zA-Z0-9-_]+$` | The subtype of the event, providing additional categorization. |
| `EventId` | integer | no | range 1..; model default `1` | The unique identifier for this event. Event IDs increment sequentially. |
| `Id` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The unique identifier for this operation. |
| `Name` | string | no | length 1..256; pattern `^[\x20-\x7E]+$` | The customer-provided name for this operation. |
| `EventTimestamp` | timestamp | no |  | The date and time when this event occurred, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `ParentId` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The unique identifier of the parent operation, if this operation is running within a child context. |
| `ExecutionStartedDetails` | [ExecutionStartedDetails](shapes-1.md#executionstarteddetails) | no |  | Details about an execution that started. |
| `ExecutionSucceededDetails` | [ExecutionSucceededDetails](shapes-1.md#executionsucceededdetails) | no |  | Details about an execution that succeeded. |
| `ExecutionFailedDetails` | [ExecutionFailedDetails](shapes-1.md#executionfaileddetails) | no |  | Details about an execution that failed. |
| `ExecutionTimedOutDetails` | [ExecutionTimedOutDetails](shapes-1.md#executiontimedoutdetails) | no |  | Details about an execution that timed out. |
| `ExecutionStoppedDetails` | [ExecutionStoppedDetails](shapes-1.md#executionstoppeddetails) | no |  | Details about an execution that was stopped. |
| `ContextStartedDetails` | [ContextStartedDetails](shapes-1.md#contextstarteddetails) | no |  | Details about a context that started. |
| `ContextSucceededDetails` | [ContextSucceededDetails](shapes-1.md#contextsucceededdetails) | no |  | Details about a context that succeeded. |
| `ContextFailedDetails` | [ContextFailedDetails](shapes-1.md#contextfaileddetails) | no |  | Details about a context that failed. |
| `WaitStartedDetails` | [WaitStartedDetails](shapes-2.md#waitstarteddetails) | no |  | Details about a wait operation that started. |
| `WaitSucceededDetails` | [WaitSucceededDetails](shapes-2.md#waitsucceededdetails) | no |  | Details about a wait operation that succeeded. |
| `WaitCancelledDetails` | [WaitCancelledDetails](shapes-2.md#waitcancelleddetails) | no |  | Details about a wait operation that was cancelled. |
| `StepStartedDetails` | [StepStartedDetails](shapes-2.md#stepstarteddetails) | no |  | Details about a step that started. |
| `StepSucceededDetails` | [StepSucceededDetails](shapes-2.md#stepsucceededdetails) | no |  | Details about a step that succeeded. |
| `StepFailedDetails` | [StepFailedDetails](shapes-2.md#stepfaileddetails) | no |  | Details about a step that failed. |
| `ChainedInvokeStartedDetails` | [ChainedInvokeStartedDetails](shapes-1.md#chainedinvokestarteddetails) | no |  |  |
| `ChainedInvokeSucceededDetails` | [ChainedInvokeSucceededDetails](shapes-1.md#chainedinvokesucceededdetails) | no |  | Details about a chained invocation that succeeded. |
| `ChainedInvokeFailedDetails` | [ChainedInvokeFailedDetails](shapes-1.md#chainedinvokefaileddetails) | no |  |  |
| `ChainedInvokeTimedOutDetails` | [ChainedInvokeTimedOutDetails](shapes-1.md#chainedinvoketimedoutdetails) | no |  | Details about a chained invocation that timed out. |
| `ChainedInvokeStoppedDetails` | [ChainedInvokeStoppedDetails](shapes-1.md#chainedinvokestoppeddetails) | no |  | Details about a chained invocation that was stopped. |
| `CallbackStartedDetails` | [CallbackStartedDetails](shapes-1.md#callbackstarteddetails) | no |  |  |
| `CallbackSucceededDetails` | [CallbackSucceededDetails](shapes-1.md#callbacksucceededdetails) | no |  |  |
| `CallbackFailedDetails` | [CallbackFailedDetails](shapes-1.md#callbackfaileddetails) | no |  |  |
| `CallbackTimedOutDetails` | [CallbackTimedOutDetails](shapes-1.md#callbacktimedoutdetails) | no |  |  |
| `InvocationCompletedDetails` | [InvocationCompletedDetails](shapes-1.md#invocationcompleteddetails) | no |  | Details about a function invocation that completed. |
| `ExecutionPausedDetails` | [ExecutionPausedDetails](shapes-1.md#executionpauseddetails) | no |  | The details of an `ExecutionPaused` event. |
| `ExecutionResumedDetails` | [ExecutionResumedDetails](shapes-1.md#executionresumeddetails) | no |  | The details of an `ExecutionResumed` event. |

### EventError

- Kind: structure
- Error information for an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Payload` | [ErrorObject](shapes-1.md#errorobject) | no |  | The error payload. |
| `Truncated` | boolean | no |  | Indicates if the error payload was truncated due to size limits. |

### EventInput

- Kind: structure
- Input information for an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Payload` | string | no | length 0..6291456; sensitive | The input payload. |
| `Truncated` | boolean | no |  | Indicates if the error payload was truncated due to size limits. |

### EventPauseReason

- Kind: structure
- The reason for pausing a durable execution, as recorded in the execution history.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Payload` | string | no | length 0..1024; sensitive | The reason that you provided when you paused the execution. This field is only present if you set `IncludeExecutionData` to `true` in the request. |
| `Truncated` | boolean | no |  | Specifies whether Lambda omitted the reason from the response because `IncludeExecutionData` is `false`. |

### EventResult

- Kind: structure
- Result information for an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Payload` | string | no | length 0..6291456; sensitive | The result payload. |
| `Truncated` | boolean | no |  | Indicates if the error payload was truncated due to size limits. |

### EventResumeReason

- Kind: structure
- The reason for resuming a durable execution, as recorded in the execution history.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Payload` | string | no | length 0..1024; sensitive | The reason that you provided when you resumed the execution. This field is only present if you set `IncludeExecutionData` to `true` in the request. |
| `Truncated` | boolean | no |  | Specifies whether Lambda omitted the reason from the response because `IncludeExecutionData` is `false`. |

### EventSourceMappingConfiguration

- Kind: structure
- A mapping between an Amazon Web Services resource and a Lambda function. For details, see CreateEventSourceMapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UUID` | string | no | length 36..36 | The identifier of the event source mapping. |
| `StartingPosition` | [EventSourcePosition](shapes-1.md#eventsourceposition) | no |  | The position in a stream from which to start reading. Required for Amazon Kinesis and Amazon DynamoDB Stream event sources. `AT_TIMESTAMP` is supported only for Amazon Kinesis streams, Amazon DocumentDB, Amazon MSK, and self-managed Apache Kafka. |
| `StartingPositionTimestamp` | timestamp | no |  | With `StartingPosition` set to `AT_TIMESTAMP`, the time from which to start reading. `StartingPositionTimestamp` cannot be in the future. |
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records in each batch that Lambda pulls from your stream or queue and sends to your function. Lambda passes all of the records in the batch to the function in a single call, up to the payload limit for synchronous invocation (6 MB).<br>Default value: Varies by service. For Amazon SQS, the default is 10. For all other services, the default is 100.<br>Related setting: When you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum amount of time, in seconds, that Lambda spends gathering records before invoking the function. You can configure `MaximumBatchingWindowInSeconds` to any value from 0 seconds to 300 seconds in increments of seconds.<br>For streams and Amazon SQS event sources, the default batching window is 0 seconds. For Amazon MSK, Self-managed Apache Kafka, Amazon MQ, and DocumentDB event sources, the default batching window is 500 ms. Note that because you can only change `MaximumBatchingWindowInSeconds` in increments of seconds, you cannot revert back to the 500 ms default batching window after you have changed it. To restore the default batching window, you must create a new event source mapping.<br>Related setting: For streams and Amazon SQS event sources, when you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1.<br>For Amazon SQS FIFO queues, you can set a batching window greater than 0 seconds only if the event source mapping uses provisioned mode. |
| `ParallelizationFactor` | integer | no | range 1..10 | (Kinesis and DynamoDB Streams only) The number of batches to process concurrently from each shard. The default value is 1. |
| `EventSourceArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) of the event source. |
| `FilterCriteria` | [FilterCriteria](shapes-1.md#filtercriteria) | no |  | An object that defines the filter criteria that determine whether Lambda should process an event. For more information, see [Lambda event filtering](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html).<br>If filter criteria is encrypted, this field shows up as `null` in the response of ListEventSourceMapping API calls. You can view this field in plaintext in the response of GetEventSourceMapping and DeleteEventSourceMapping calls if you have `kms:Decrypt` permissions for the correct KMS key. |
| `FilterCriteriaError` | [FilterCriteriaError](shapes-1.md#filtercriteriaerror) | no |  | An object that contains details about an error related to filter criteria encryption. |
| `KMSKeyArn` | string | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that Lambda uses to encrypt your function's [filter criteria](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filtering-basics). |
| `MetricsConfig` | [EventSourceMappingMetricsConfig](shapes-1.md#eventsourcemappingmetricsconfig) | no |  | The metrics configuration for your event source. For more information, see [Event source mapping metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html#event-source-mapping-metrics). |
| `LoggingConfig` | [EventSourceMappingLoggingConfig](shapes-1.md#eventsourcemappingloggingconfig) | no |  | (Amazon MSK, and self-managed Apache Kafka only) The logging configuration for your event source. For more information, see [Event source mapping logging](https://docs.aws.amazon.com/lambda/latest/dg/esm-logging.html). |
| `ScalingConfig` | [ScalingConfig](shapes-2.md#scalingconfig) | no |  | (Amazon SQS only) The scaling configuration for the event source. For more information, see [Configuring maximum concurrency for Amazon SQS event sources](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#events-sqs-max-concurrency). |
| `FunctionArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The ARN of the Lambda function. |
| `LastModified` | timestamp | no |  | The date that the event source mapping was last updated or that its state changed. |
| `LastProcessingResult` | string | no |  | The result of the event source mapping's last processing attempt. |
| `State` | string | no |  | The state of the event source mapping. It can be one of the following: `Creating`, `Enabling`, `Enabled`, `Disabling`, `Disabled`, `Updating`, or `Deleting`. |
| `StateTransitionReason` | string | no |  | Indicates whether a user or Lambda made the last change to the event source mapping. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | no |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) A configuration object that specifies the destination of an event after Lambda processes it. |
| `Topics` | list<string> | no | length 1..1 | The name of the Kafka topic. |
| `Queues` | list<string> | no | length 1..1 | (Amazon MQ) The name of the Amazon MQ broker destination queue to consume. |
| `SourceAccessConfigurations` | list<[SourceAccessConfiguration](shapes-2.md#sourceaccessconfiguration)> | no | length 0..23 | An array of the authentication protocol, VPC components, or virtual host to secure and define your event source. |
| `SelfManagedEventSource` | [SelfManagedEventSource](shapes-2.md#selfmanagedeventsource) | no |  | The self-managed Apache Kafka cluster for your event source. |
| `MaximumRecordAgeInSeconds` | integer | no | range -1..604800 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records older than the specified age. The default value is -1, which sets the maximum age to infinite. When the value is set to infinite, Lambda never discards old records.<br>Note:<br>The minimum valid value for maximum record age is 60s. Although values less than 60 and greater than -1 fall within the parameter's absolute range, they are not allowed |
| `BisectBatchOnFunctionError` | boolean | no |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) If the function returns an error, split the batch in two and retry. The default value is false. |
| `MaximumRetryAttempts` | integer | no | range -1..10000 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records after the specified number of retries. The default value is -1, which sets the maximum number of retries to infinite. When MaximumRetryAttempts is infinite, Lambda retries failed records until the record expires in the event source. |
| `TumblingWindowInSeconds` | integer | no | range 0..900 | (Kinesis and DynamoDB Streams only) The duration in seconds of a processing window for DynamoDB and Kinesis Streams event sources. A value of 0 seconds indicates no tumbling window. |
| `FunctionResponseTypes` | list<[FunctionResponseType](shapes-1.md#functionresponsetype)> | no | length 0..1 | (Kinesis, DynamoDB Streams, Amazon MSK, self-managed Apache Kafka, and Amazon SQS) A list of current response type enums applied to the event source mapping. |
| `AmazonManagedKafkaEventSourceConfig` | [AmazonManagedKafkaEventSourceConfig](shapes-1.md#amazonmanagedkafkaeventsourceconfig) | no |  | Specific configuration settings for an Amazon Managed Streaming for Apache Kafka (Amazon MSK) event source. |
| `SelfManagedKafkaEventSourceConfig` | [SelfManagedKafkaEventSourceConfig](shapes-2.md#selfmanagedkafkaeventsourceconfig) | no |  | Specific configuration settings for a self-managed Apache Kafka event source. |
| `DocumentDBEventSourceConfig` | [DocumentDBEventSourceConfig](shapes-1.md#documentdbeventsourceconfig) | no |  | Specific configuration settings for a DocumentDB event source. |
| `EventSourceMappingArn` | string | no | length 85..120; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The Amazon Resource Name (ARN) of the event source mapping. |
| `ProvisionedPollerConfig` | [ProvisionedPollerConfig](shapes-2.md#provisionedpollerconfig) | no |  | (Amazon SQS, Amazon MSK, and self-managed Apache Kafka only) The provisioned mode configuration for the event source. For more information, see [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-provisioned-mode). |

### EventSourceMappingLoggingConfig

- Kind: structure
- (Amazon MSK, and self-managed Apache Kafka only) The logging configuration for your event source. Use this configuration object to define the level of logs for your event source mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SystemLogLevel` | [EventSourceMappingSystemLogLevel](shapes-1.md#eventsourcemappingsystemloglevel) | no |  | The log level you want your event source mapping to use. Lambda event poller only sends system logs at the selected level of detail and lower, where `DEBUG` is the highest level and `WARN` is the lowest. For more information about these metrics, see [Event source mapping logging](https://docs.aws.amazon.com/lambda/latest/dg/esm-logging.html). |

### EventSourceMappingMetric

- Kind: enum

| Value | Description |
|---|---|
| `EventCount` |  |
| `ErrorCount` |  |
| `KafkaMetrics` |  |

### EventSourceMappingMetricsConfig

- Kind: structure
- The metrics configuration for your event source. Use this configuration object to define which metrics you want your event source mapping to produce.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metrics` | list<[EventSourceMappingMetric](shapes-1.md#eventsourcemappingmetric)> | no | length 0..3 | The metrics you want your event source mapping to produce, including `EventCount`, `ErrorCount`, `KafkaMetrics`.<br>- `EventCount` to receive metrics related to the number of events processed by your event source mapping.<br>- `ErrorCount` (Amazon MSK and self-managed Apache Kafka) to receive metrics related to the number of errors in your event source mapping processing.<br>- `KafkaMetrics` (Amazon MSK and self-managed Apache Kafka) to receive metrics related to the Kafka consumers from your event source mapping.<br>For more information about these metrics, see [Event source mapping metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html#event-source-mapping-metrics). |

### EventSourceMappingSystemLogLevel

- Kind: enum

| Value | Description |
|---|---|
| `DEBUG` |  |
| `INFO` |  |
| `WARN` |  |

### EventSourcePosition

- Kind: enum

| Value | Description |
|---|---|
| `TRIM_HORIZON` |  |
| `LATEST` |  |
| `AT_TIMESTAMP` |  |

### EventType

- Kind: enum

| Value | Description |
|---|---|
| `ExecutionStarted` |  |
| `ExecutionSucceeded` |  |
| `ExecutionFailed` |  |
| `ExecutionTimedOut` |  |
| `ExecutionStopped` |  |
| `ContextStarted` |  |
| `ContextSucceeded` |  |
| `ContextFailed` |  |
| `WaitStarted` |  |
| `WaitSucceeded` |  |
| `WaitCancelled` |  |
| `StepStarted` |  |
| `StepSucceeded` |  |
| `StepFailed` |  |
| `ChainedInvokeStarted` |  |
| `ChainedInvokeSucceeded` |  |
| `ChainedInvokeFailed` |  |
| `ChainedInvokeTimedOut` |  |
| `ChainedInvokeStopped` |  |
| `CallbackStarted` |  |
| `CallbackSucceeded` |  |
| `CallbackFailed` |  |
| `CallbackTimedOut` |  |
| `InvocationCompleted` |  |
| `ExecutionPaused` |  |
| `ExecutionResumed` |  |

### Execution

- Kind: structure
- Information about a [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurableExecutionArn` | string | yes | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the durable execution, if this execution is a durable execution. |
| `DurableExecutionName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The unique name of the durable execution, if one was provided when the execution was started. |
| `FunctionArn` | string | yes | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the Lambda function. |
| `Status` | [ExecutionStatus](shapes-1.md#executionstatus) | yes |  | The current status of the durable execution. |
| `StartTimestamp` | timestamp | yes |  | The date and time when the durable execution started, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `EndTimestamp` | timestamp | no |  | The date and time when the durable execution ended, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `KMSKeyArn` | string | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that is used to encrypt your durable execution's payload data, including input, output, and error payloads. |

### ExecutionDetails

- Kind: structure
- Details about a [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputPayload` | string | no | length 0..6291456; sensitive | The original input payload provided for the durable execution. |

### ExecutionFailedDetails

- Kind: structure
- Details about a failed [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [EventError](shapes-1.md#eventerror) | yes |  | Details about the execution failure. |

### ExecutionPausedDetails

- Kind: structure
- Details about a [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) that paused. The event timestamp is when the execution paused.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PauseRequestTimestamp` | timestamp | yes |  | The date and time when you requested the pause, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `Reason` | [EventPauseReason](shapes-1.md#eventpausereason) | no |  | The reason that you provided when you paused the execution. |
| `ExecutionTimeoutPaused` | boolean | yes |  | Specifies whether the pause also paused the execution timeout. |

### ExecutionResumedDetails

- Kind: structure
- Details about a [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) that resumed. The event timestamp is when the execution resumed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResumeRequestTimestamp` | timestamp | yes |  | The date and time when you requested the resume, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `Reason` | [EventResumeReason](shapes-1.md#eventresumereason) | no |  | The reason that you provided when you resumed the execution. |

### ExecutionStartedDetails

- Kind: structure
- Details about a durable execution that started.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Input` | [EventInput](shapes-1.md#eventinput) | yes |  | The input payload provided for the durable execution. |
| `ExecutionTimeout` | integer | yes | range 0.. | The maximum amount of time that the durable execution is allowed to run, in seconds. |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `TIMED_OUT` |  |
| `STOPPED` |  |
| `DELETING` |  |
| `PAUSING` |  |
| `PAUSED` |  |

### ExecutionStoppedDetails

- Kind: structure
- Details about a [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) that stopped.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [EventError](shapes-1.md#eventerror) | yes |  | Details about why the execution stopped. |

### ExecutionSucceededDetails

- Kind: structure
- Details about a [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) that succeeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Result` | [EventResult](shapes-1.md#eventresult) | yes |  | The response payload from the successful operation. |

### ExecutionTimedOutDetails

- Kind: structure
- Details about a [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) that timed out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [EventError](shapes-1.md#eventerror) | no |  | Details about the execution timeout. |

### FileSystemConfig

- Kind: structure
- Details about the connection between a Lambda function and an [Amazon EFS file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html) or an [Amazon S3 file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 0..256; pattern `^arn:aws[a-zA-Z-]*:elasticfilesystem:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:access-point/fsap-[a-f0-9]{17}$\|^arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}$` | The Amazon Resource Name (ARN) of the Amazon EFS or Amazon S3 Files access point that provides access to the file system. |
| `LocalMountPath` | string | yes | length 0..160; pattern `^/mnt/[a-zA-Z0-9-_.]+$` | The path where the function can access the file system, starting with `/mnt/`. |
| `S3FilesConfig` | [S3FilesConfig](shapes-2.md#s3filesconfig) | no |  | The configuration for how your function accesses data on an Amazon S3 file system. Valid only when the file system access point ARN is an Amazon S3 Files access point. If you specify a different access point type (for example, Amazon Elastic File System), the operation returns an `InvalidParameterException`. |

### Filter

- Kind: structure
- A structure within a `FilterCriteria` object that defines an event filtering pattern.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Pattern` | string | no | length 0..4096; pattern `^[\s\S]*$` | A filter pattern. For more information on the syntax of a filter pattern, see [Filter rule syntax](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filtering-syntax). |

### FilterCriteria

- Kind: structure
- An object that contains the filters for an event source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | A list of filters. |

### FilterCriteriaError

- Kind: structure
- An object that contains details about an error related to filter criteria encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 10..50; pattern `^[A-Za-z]+Exception$` | The KMS exception that resulted from filter criteria encryption or decryption. |
| `Message` | string | no | length 10..2048; pattern `.*` | The error message. |

### FullDocument

- Kind: enum

| Value | Description |
|---|---|
| `UpdateLookup` |  |
| `Default` |  |

### FunctionCode

- Kind: structure
- The code for the Lambda function. You can either specify an object in Amazon S3, upload a .zip file archive deployment package directly, or specify the URI of a container image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ZipFile` | blob | no | sensitive | The base64-encoded contents of the deployment package. Amazon Web Services SDK and CLI clients handle the encoding for you. |
| `S3Bucket` | string | no | length 3..63; pattern `^[0-9A-Za-z\.\-_]*(?<!\.)$` | An Amazon S3 bucket in the same Amazon Web Services Region as your function. The bucket can be in a different Amazon Web Services account. |
| `S3Key` | string | no | length 1..1024; pattern `^.*$` | The Amazon S3 key of the deployment package. |
| `S3ObjectVersion` | string | no | length 1..1024; pattern `^.*$` | For versioned objects, the version of the deployment package object to use. |
| `S3ObjectStorageMode` | [S3ObjectStorageMode](shapes-2.md#s3objectstoragemode) | no |  | Specifies how the deployment package is stored. Valid values:<br>- `COPY` (default) – Uploads a copy of your deployment package to Lambda.<br>- `REFERENCE` – Lambda references the deployment package from the specified Amazon S3 bucket. |
| `ImageUri` | string | no |  | URI of a [container image](https://docs.aws.amazon.com/lambda/latest/dg/lambda-images.html) in the Amazon ECR registry. |
| `SourceKMSKeyArn` | string | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that's used to encrypt your function's .zip deployment package. If you don't provide a customer managed key, Lambda uses an [Amazon Web Services owned key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-cmk). |

### FunctionCodeLocation

- Kind: structure
- Details about a function's deployment package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryType` | string | no |  | The service that's hosting the file. |
| `Location` | string | no | length 0..10000 | A presigned URL that you can use to download the deployment package. |
| `ImageUri` | string | no |  | URI of a container image in the Amazon ECR registry. |
| `ResolvedImageUri` | string | no |  | The resolved URI for the image. |
| `ResolvedS3Object` | [ResolvedS3Object](shapes-2.md#resolveds3object) | no |  | The resolved Amazon S3 object that contains the deployment package. |
| `SourceKMSKeyArn` | string | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that's used to encrypt your function's .zip deployment package. If you don't provide a customer managed key, Lambda uses an [Amazon Web Services owned key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-cmk). |
| `Error` | [FunctionCodeLocationError](shapes-1.md#functioncodelocationerror) | no |  | An object that contains details about an error related to function deployment package retrieval. |

### FunctionCodeLocationError

- Kind: structure
- Contains details about an error that occurred when Lambda attempted to retrieve a function's deployment package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | The error code that identifies why Lambda failed to retrieve the deployment package. |
| `Message` | string | no | sensitive | The human-readable message that describes why Lambda failed to retrieve the deployment package. |

### FunctionConfiguration

- Kind: structure
- Details about a function's configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionName` | string | no | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name of the function. |
| `FunctionArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The function's Amazon Resource Name (ARN). |
| `Runtime` | [Runtime](shapes-2.md#runtime) | no |  | The identifier of the function's [runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html). Runtime is required if the deployment package is a .zip file archive. Specifying a runtime results in an error if you're deploying a function using a container image.<br>The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `Role` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The function's execution role. |
| `Handler` | string | no | length 0..128; pattern `^[^\s]+$` | The function that Lambda calls to begin running your function. |
| `CodeSize` | long | no | model default `0` | The size of the function's deployment package, in bytes. |
| `Description` | string | no | length 0..256 | The function's description. |
| `Timeout` | integer | no | range 1..5400 | The amount of time in seconds that Lambda allows a function to run before stopping it. |
| `MemorySize` | integer | no | range 128..32768 | The amount of memory available to the function at runtime. |
| `LastModified` | string | no | length 0..100; pattern `^.*$` | The date and time that the function was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `CodeSha256` | string | no |  | The SHA256 hash of the function's deployment package. |
| `Version` | string | no | length 1..1024; pattern `^(\$LATEST\|[0-9]+)$` | The version of the Lambda function. |
| `VpcConfig` | [VpcConfigResponse](shapes-2.md#vpcconfigresponse) | no |  | The function's networking configuration. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | no |  | The function's dead letter queue. |
| `Environment` | [EnvironmentResponse](shapes-1.md#environmentresponse) | no |  | The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html). Omitted from CloudTrail logs. |
| `KMSKeyArn` | string | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that's used to encrypt the following resources:<br>- The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#configuration-envvars-encryption).<br>- The function's [Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-security.html) snapshots.<br>- When used with `SourceKMSKeyArn`, the unzipped version of the .zip deployment package that's used for function invocations. For more information, see [Specifying a customer managed key for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/encrypt-zip-package.html#enable-zip-custom-encryption).<br>- The optimized version of the container image that's used for function invocations. Note that this is not the same key that's used to protect your container image in the Amazon Elastic Container Registry (Amazon ECR). For more information, see [Function lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html#images-lifecycle).<br>If you don't provide a customer managed key, Lambda uses an [Amazon Web Services owned key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-cmk) or an [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk). |
| `TracingConfig` | [TracingConfigResponse](shapes-2.md#tracingconfigresponse) | no |  | The function's X-Ray tracing configuration. |
| `MasterArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | For Lambda@Edge functions, the ARN of the main function. |
| `RevisionId` | string | no |  | The latest updated revision of the function or alias. |
| `Layers` | list<[Layer](shapes-2.md#layer)> | no |  | The function's [layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). |
| `State` | [State](shapes-2.md#state) | no |  | The current state of the function. When the state is `Inactive`, you can reactivate the function by invoking it. |
| `StateReason` | string | no |  | The reason for the function's current state. |
| `StateReasonCode` | [StateReasonCode](shapes-2.md#statereasoncode) | no |  | The reason code for the function's current state. When the code is `Creating`, you can't invoke or modify the function. |
| `LastUpdateStatus` | [LastUpdateStatus](shapes-2.md#lastupdatestatus) | no |  | The status of the last update that was performed on the function. This is first set to `Successful` after function creation completes. |
| `LastUpdateStatusReason` | string | no |  | The reason for the last update that was performed on the function. |
| `LastUpdateStatusReasonCode` | [LastUpdateStatusReasonCode](shapes-2.md#lastupdatestatusreasoncode) | no |  | The reason code for the last update that was performed on the function. |
| `FileSystemConfigs` | list<[FileSystemConfig](shapes-1.md#filesystemconfig)> | no | length 0..1 | Connection settings for an [Amazon EFS file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html) or an [Amazon S3 file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html). |
| `SigningProfileVersionArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The ARN of the signing profile version. |
| `SigningJobArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The ARN of the signing job. |
| `PackageType` | [PackageType](shapes-2.md#packagetype) | no |  | The type of deployment package. Set to `Image` for container image and set `Zip` for .zip file archive. |
| `ImageConfigResponse` | [ImageConfigResponse](shapes-1.md#imageconfigresponse) | no |  | The function's image configuration values. |
| `Architectures` | list<[Architecture](shapes-1.md#architecture)> | no | length 1..1 | The instruction set architecture that the function supports. Architecture is a string array with one of the valid values. The default architecture value is `x86_64`. |
| `EphemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | no |  | The size of the function's `/tmp` directory in MB. The default value is 512, but can be any whole number between 512 and 10,240 MB. For functions that use `AcceleratorConfig`, the maximum is 32,768 MB. For more information, see [Configuring ephemeral storage (console)](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html#configuration-ephemeral-storage). |
| `SnapStart` | [SnapStartResponse](shapes-2.md#snapstartresponse) | no |  | Set `ApplyOn` to `PublishedVersions` to create a snapshot of the initialized execution environment when you publish a function version. For more information, see [Improving startup performance with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html). |
| `RuntimeVersionConfig` | [RuntimeVersionConfig](shapes-2.md#runtimeversionconfig) | no |  | The ARN of the runtime and any errors that occured. |
| `LoggingConfig` | [LoggingConfig](shapes-2.md#loggingconfig) | no |  | The function's Amazon CloudWatch Logs configuration settings. |
| `TenancyConfig` | [TenancyConfig](shapes-2.md#tenancyconfig) | no |  | The function's tenant isolation configuration settings. Determines whether the Lambda function runs on a shared or dedicated infrastructure per unique tenant. |
| `CapacityProviderConfig` | [CapacityProviderConfig](shapes-1.md#capacityproviderconfig) | no |  | Configuration for the capacity provider that manages compute resources for Lambda functions. |
| `ConfigSha256` | string | no |  | The SHA256 hash of the function configuration. |
| `DurableConfig` | [DurableConfig](shapes-1.md#durableconfig) | no |  | The function's durable execution configuration settings, if the function is configured for durability. |
| `RuntimeConfig` | [FunctionRuntimeConfig](shapes-1.md#functionruntimeconfig) | no |  | The customer-managed runtime configuration for your function. Specifies the customer-managed runtime and the runtime alias that your function uses. |
| `AcceleratorConfig` | [AcceleratorConfig](shapes-1.md#acceleratorconfig) | no |  | The accelerator resource settings for a Lambda execution environment, including the amount of accelerator memory to allocate. To use an accelerator, the function must also have a capacity provider configuration (`CapacityProviderConfig`) for Lambda Managed Instances. |

### FunctionEventInvokeConfig

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastModified` | timestamp | no |  | The date and time that the configuration was last updated. |
| `FunctionArn` | string | no | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the function. |
| `MaximumRetryAttempts` | integer | no | range 0..2 | The maximum number of times to retry when the function returns an error. |
| `MaximumEventAgeInSeconds` | integer | no | range 60..21600 | The maximum age of a request that Lambda sends to a function for processing. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | no |  | A destination for events after they have been sent to a function for processing.<br>Destinations<br>- Function - The Amazon Resource Name (ARN) of a Lambda function.<br>- Queue - The ARN of a standard SQS queue.<br>- Bucket - The ARN of an Amazon S3 bucket.<br>- Topic - The ARN of a standard SNS topic.<br>- Event Bus - The ARN of an Amazon EventBridge event bus.<br>Note:<br>S3 buckets are supported only for on-failure destinations. To retain records of successful invocations, use another destination type. |

### FunctionResponseType

- Kind: enum

| Value | Description |
|---|---|
| `ReportBatchItemFailures` |  |

### FunctionRuntimeConfig

- Kind: structure
- The customer-managed runtime configuration for your function. Specifies the customer-managed runtime and the runtime alias that your function uses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuntimeArn` | string | yes | length 48..2048; pattern `^arn:[a-z-]+:lambda:[a-z0-9-]+:\d{12}:runtime/.+$` | The Amazon Resource Name (ARN) of the customer-managed runtime that your function uses. |
| `RuntimeAlias` | string | yes | length 1..128 | The name of the customer-managed runtime alias that your function uses. A runtime alias is a name that points to a runtime version. |

### FunctionScalingConfig

- Kind: structure
- Configuration that defines the scaling behavior for a Lambda Managed Instances function, including the minimum and maximum number of execution environments that can be provisioned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinExecutionEnvironments` | integer | no | range 0..15000 | The minimum number of execution environments to maintain for the function. |
| `MaxExecutionEnvironments` | integer | no | range 0..15000 | The maximum number of execution environments that can be provisioned for the function. |

### FunctionUrlAuthType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `AWS_IAM` |  |

### FunctionUrlConfig

- Kind: structure
- Details about a Lambda function URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionUrl` | string | yes | length 40..100 | The HTTP URL endpoint for your function. |
| `FunctionArn` | string | yes | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of your function. |
| `CreationTime` | string | yes | length 0..100; pattern `^.*$` | When the function URL was created, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `LastModifiedTime` | string | yes | length 0..100; pattern `^.*$` | When the function URL configuration was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `Cors` | [Cors](shapes-1.md#cors) | no |  | The [cross-origin resource sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) settings for your function URL. |
| `AuthType` | [FunctionUrlAuthType](shapes-1.md#functionurlauthtype) | yes |  | The type of authentication that your function URL uses. Set to `AWS_IAM` if you want to restrict access to authenticated users only. Set to `NONE` if you want to bypass IAM authentication to create a public endpoint. For more information, see [Security and auth model for Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html). |
| `InvokeMode` | [InvokeMode](shapes-2.md#invokemode) | no |  | Use one of the following options:<br>- `BUFFERED` – This is the default option. Lambda invokes your function using the `Invoke` API operation. Invocation results are available when the payload is complete. The maximum payload size is 6 MB.<br>- `RESPONSE_STREAM` – Your function streams payload results as they become available. Lambda invokes your function using the `InvokeWithResponseStream` API operation. The maximum response payload size is 200 MB. |

### FunctionVersion

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |

### FunctionVersionLatestPublished

- Kind: enum

| Value | Description |
|---|---|
| `LATEST_PUBLISHED` |  |

### FunctionVersionsByCapacityProviderListItem

- Kind: structure
- Information about a function version that uses a specific capacity provider, including its ARN and current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionArn` | string | yes | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the function version. |
| `State` | [State](shapes-2.md#state) | yes |  | The current state of the function version. |

### FunctionVersionsPerCapacityProviderLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The maximum number of function versions that can be associated with a single capacity provider has been exceeded. For more information, see [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  |  |

### ImageConfig

- Kind: structure
- Configuration values that override the container image Dockerfile settings. For more information, see [Container image settings](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html#images-parms).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntryPoint` | list<string> | no | length 0..1500 | Specifies the entry point to their application, which is typically the location of the runtime executable. |
| `Command` | list<string> | no | length 0..1500 | Specifies parameters that you want to pass in with ENTRYPOINT. |
| `WorkingDirectory` | string | no | length 0..1000 | Specifies the working directory. |

### ImageConfigError

- Kind: structure
- Error response to `GetFunctionConfiguration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | Error code. |
| `Message` | string | no | sensitive | Error message. |

### ImageConfigResponse

- Kind: structure
- Response to a `GetFunctionConfiguration` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageConfig` | [ImageConfig](shapes-1.md#imageconfig) | no |  | Configuration values that override the container image Dockerfile. |
| `Error` | [ImageConfigError](shapes-1.md#imageconfigerror) | no |  | Error response to `GetFunctionConfiguration`. |

### InstanceRequirements

- Kind: structure
- Specifications that define the characteristics and constraints for compute instances used by the capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Architectures` | list<[Architecture](shapes-1.md#architecture)> | no | length 1..1 | A list of supported CPU architectures for compute instances. Valid values include `x86_64` and `arm64`. |
| `AllowedInstanceTypes` | list<string> | no | length 0..400 | A list of EC2 instance types that the capacity provider is allowed to use. You can use wildcards to specify an instance family, for example `g6.*`. If not specified, all compatible instance types are allowed. |
| `ExcludedInstanceTypes` | list<string> | no | length 0..400 | A list of EC2 instance types that the capacity provider should not use, even if they meet other requirements. You can use wildcards to specify an instance family, for example `g6.*`. |

### InvalidCodeSignatureException

- Kind: structure (error, client, HTTP 400)
- The code signature failed the integrity check. If the integrity check fails, then Lambda blocks deployment, even if the code signing policy is set to WARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- One of the parameters in the request is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The exception message. |

### InvalidRequestContentException

- Kind: structure (error, client, HTTP 400)
- The request body could not be parsed as JSON, or a request header is invalid. For example, the 'x-amzn-RequestId' header is not a valid UUID string.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The exception message. |

### InvalidRuntimeException

- Kind: structure (error, server, HTTP 502)
- The runtime or runtime version specified is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### InvalidSecurityGroupIDException

- Kind: structure (error, server, HTTP 502)
- The security group ID provided in the Lambda function VPC configuration is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### InvalidSubnetIDException

- Kind: structure (error, server, HTTP 502)
- The subnet ID provided in the Lambda function VPC configuration is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### InvalidZipFileException

- Kind: structure (error, server, HTTP 502)
- Lambda could not unzip the deployment package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### InvocationCompletedDetails

- Kind: structure
- Details about a function invocation that completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTimestamp` | timestamp | yes |  | The date and time when the invocation started, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `EndTimestamp` | timestamp | yes |  | The date and time when the invocation ended, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `RequestId` | string | yes |  | The request ID for the invocation. |
| `Error` | [EventError](shapes-1.md#eventerror) | no |  | Details about the invocation failure. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: members of the data type `FunctionConfiguration`: the model description of `Runtime` says "The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Corrected from the official docs: the model documentation of `EventSourceMappingConfiguration.FilterCriteria` says "response of ListEventSourceMapping API calls"; the operation is `ListEventSourceMappings`; the model has no operation `ListEventSourceMapping`. The AWS Lambda API Reference (ListEventSourceMappings) (https://docs.aws.amazon.com/lambda/latest/dg/API_ListEventSourceMappings.html, retrieved 2026-12-02) states "Lists event source mappings.". The table keeps the model text.

## Related

- [README](README.md)

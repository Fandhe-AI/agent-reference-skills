---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json
---

# AWS Lambda operations (lambda) (part 2/4)

## Signature / Usage

Operations of `lambda` (sdkId `Lambda`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetFunctionConfiguration`

- Returns the version-specific settings of a Lambda Event Function or version. The output includes only options that can vary between versions of a function. To modify these settings, use UpdateFunctionConfiguration.<br>To get all of a function's details, including function-level settings, use GetFunction.
- HTTP: `GET /2015-03-31/functions/{FunctionName}/configuration` (success 200)
- CLI: `aws lambda get-function-configuration`
- boto3: `get_function_configuration` (client `lambda`)
- IAM actions: `lambda:GetFunctionConfiguration`
- Read-only

Request (`GetFunctionConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function, version, or alias.<br>Name formats<br>- Function name – `my-function` (name-only), `my-function:v1` (with alias).<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | Specify a version or alias to get details about a published version of the function. |

Response (`FunctionConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionName` | string | body | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name of the function. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The function's Amazon Resource Name (ARN). |
| `Runtime` | [Runtime](shapes-2.md#runtime) | body |  | The identifier of the function's [runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html). Runtime is required if the deployment package is a .zip file archive. Specifying a runtime results in an error if you're deploying a function using a container image.<br>The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `Role` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The function's execution role. |
| `Handler` | string | body | length 0..128; pattern `^[^\s]+$` | The function that Lambda calls to begin running your function. |
| `CodeSize` | long | body | model default `0` | The size of the function's deployment package, in bytes. |
| `Description` | string | body | length 0..256 | The function's description. |
| `Timeout` | integer | body | range 1..5400 | The amount of time in seconds that Lambda allows a function to run before stopping it. |
| `MemorySize` | integer | body | range 128..32768 | The amount of memory available to the function at runtime. |
| `LastModified` | string | body | length 0..100; pattern `^.*$` | The date and time that the function was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `CodeSha256` | string | body |  | The SHA256 hash of the function's deployment package. |
| `Version` | string | body | length 1..1024; pattern `^(\$LATEST\|[0-9]+)$` | The version of the Lambda function. |
| `VpcConfig` | [VpcConfigResponse](shapes-2.md#vpcconfigresponse) | body |  | The function's networking configuration. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | body |  | The function's dead letter queue. |
| `Environment` | [EnvironmentResponse](shapes-1.md#environmentresponse) | body |  | The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html). Omitted from CloudTrail logs. |
| `KMSKeyArn` | string | body | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that's used to encrypt the following resources:<br>- The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#configuration-envvars-encryption).<br>- The function's [Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-security.html) snapshots.<br>- When used with `SourceKMSKeyArn`, the unzipped version of the .zip deployment package that's used for function invocations. For more information, see [Specifying a customer managed key for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/encrypt-zip-package.html#enable-zip-custom-encryption).<br>- The optimized version of the container image that's used for function invocations. Note that this is not the same key that's used to protect your container image in the Amazon Elastic Container Registry (Amazon ECR). For more information, see [Function lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html#images-lifecycle).<br>If you don't provide a customer managed key, Lambda uses an [Amazon Web Services owned key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-cmk) or an [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk). |
| `TracingConfig` | [TracingConfigResponse](shapes-2.md#tracingconfigresponse) | body |  | The function's X-Ray tracing configuration. |
| `MasterArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | For Lambda@Edge functions, the ARN of the main function. |
| `RevisionId` | string | body |  | The latest updated revision of the function or alias. |
| `Layers` | list<[Layer](shapes-2.md#layer)> | body |  | The function's [layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). |
| `State` | [State](shapes-2.md#state) | body |  | The current state of the function. When the state is `Inactive`, you can reactivate the function by invoking it. |
| `StateReason` | string | body |  | The reason for the function's current state. |
| `StateReasonCode` | [StateReasonCode](shapes-2.md#statereasoncode) | body |  | The reason code for the function's current state. When the code is `Creating`, you can't invoke or modify the function. |
| `LastUpdateStatus` | [LastUpdateStatus](shapes-2.md#lastupdatestatus) | body |  | The status of the last update that was performed on the function. This is first set to `Successful` after function creation completes. |
| `LastUpdateStatusReason` | string | body |  | The reason for the last update that was performed on the function. |
| `LastUpdateStatusReasonCode` | [LastUpdateStatusReasonCode](shapes-2.md#lastupdatestatusreasoncode) | body |  | The reason code for the last update that was performed on the function. |
| `FileSystemConfigs` | list<[FileSystemConfig](shapes-1.md#filesystemconfig)> | body | length 0..1 | Connection settings for an [Amazon EFS file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html) or an [Amazon S3 file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html). |
| `SigningProfileVersionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The ARN of the signing profile version. |
| `SigningJobArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The ARN of the signing job. |
| `PackageType` | [PackageType](shapes-2.md#packagetype) | body |  | The type of deployment package. Set to `Image` for container image and set `Zip` for .zip file archive. |
| `ImageConfigResponse` | [ImageConfigResponse](shapes-1.md#imageconfigresponse) | body |  | The function's image configuration values. |
| `Architectures` | list<[Architecture](shapes-1.md#architecture)> | body | length 1..1 | The instruction set architecture that the function supports. Architecture is a string array with one of the valid values. The default architecture value is `x86_64`. |
| `EphemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | body |  | The size of the function's `/tmp` directory in MB. The default value is 512, but can be any whole number between 512 and 10,240 MB. For functions that use `AcceleratorConfig`, the maximum is 32,768 MB. For more information, see [Configuring ephemeral storage (console)](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html#configuration-ephemeral-storage). |
| `SnapStart` | [SnapStartResponse](shapes-2.md#snapstartresponse) | body |  | Set `ApplyOn` to `PublishedVersions` to create a snapshot of the initialized execution environment when you publish a function version. For more information, see [Improving startup performance with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html). |
| `RuntimeVersionConfig` | [RuntimeVersionConfig](shapes-2.md#runtimeversionconfig) | body |  | The ARN of the runtime and any errors that occured. |
| `LoggingConfig` | [LoggingConfig](shapes-2.md#loggingconfig) | body |  | The function's Amazon CloudWatch Logs configuration settings. |
| `TenancyConfig` | [TenancyConfig](shapes-2.md#tenancyconfig) | body |  | The function's tenant isolation configuration settings. Determines whether the Lambda function runs on a shared or dedicated infrastructure per unique tenant. |
| `CapacityProviderConfig` | [CapacityProviderConfig](shapes-1.md#capacityproviderconfig) | body |  | Configuration for the capacity provider that manages compute resources for Lambda functions. |
| `ConfigSha256` | string | body |  | The SHA256 hash of the function configuration. |
| `DurableConfig` | [DurableConfig](shapes-1.md#durableconfig) | body |  | The function's durable execution configuration settings, if the function is configured for durability. |
| `RuntimeConfig` | [FunctionRuntimeConfig](shapes-1.md#functionruntimeconfig) | body |  | The customer-managed runtime configuration for your function. Specifies the customer-managed runtime and the runtime alias that your function uses. |
| `AcceleratorConfig` | [AcceleratorConfig](shapes-1.md#acceleratorconfig) | body |  | The accelerator resource settings for a Lambda execution environment, including the amount of accelerator memory to allocate. To use an accelerator, the function must also have a capacity provider configuration (`CapacityProviderConfig`) for Lambda Managed Instances. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetFunctionConfiguration`, lines 13497-13535 of the model file, verbatim): To get a Lambda function's event source mapping

```json
          {
            "documentation": "The following example returns and configuration details for version 1 of a function named my-function.",
            "input": {
              "FunctionName": "my-function",
              "Qualifier": "1"
            },
            "output": {
              "CodeSha256": "YFgDgEKG3ugvF1+pX64gV6tu9qNuIYNUdgJm8nCxsm4=",
              "CodeSize": 5797206,
              "Description": "Process image objects from Amazon S3.",
              "DurableConfig": {
                "ExecutionTimeout": 31622400,
                "RetentionPeriodInDays": 30
              },
              "Environment": {
                "Variables": {
                  "BUCKET": "my-bucket-1xpuxmplzrlbh",
                  "PREFIX": "inbound"
                }
              },
              "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
              "FunctionName": "my-function",
              "Handler": "index.handler",
              "KMSKeyArn": "arn:aws:kms:us-west-2:123456789012:key/b0844d6c-xmpl-4463-97a4-d49f50839966",
              "LastModified": "2020-04-10T19:06:32.563+0000",
              "LastUpdateStatus": "Successful",
              "MemorySize": 256,
              "RevisionId": "b75dcd81-xmpl-48a8-a75a-93ba8b5b9727",
              "Role": "arn:aws:iam::123456789012:role/lambda-role",
              "Runtime": "nodejs12.x",
              "State": "Active",
              "Timeout": 15,
              "TracingConfig": {
                "Mode": "Active"
              },
              "Version": "$LATEST"
            },
            "title": "To get a Lambda function's event source mapping"
          }
```

### `GetFunctionEventInvokeConfig`

- Retrieves the configuration for asynchronous invocation for a function, version, or alias.<br>To configure options for asynchronous invocation, use PutFunctionEventInvokeConfig.
- HTTP: `GET /2019-09-25/functions/{FunctionName}/event-invoke-config` (success 200)
- CLI: `aws lambda get-function-event-invoke-config`
- boto3: `get_function_event_invoke_config` (client `lambda`)
- IAM actions: `lambda:GetFunctionEventInvokeConfig`
- Read-only

Request (`GetFunctionEventInvokeConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function, version, or alias.<br>Name formats<br>- Function name - `my-function` (name-only), `my-function:v1` (with alias).<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN - `123456789012:function:my-function`.<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | A version number or alias name. |

Response (`FunctionEventInvokeConfig`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LastModified` | timestamp | body |  | The date and time that the configuration was last updated. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the function. |
| `MaximumRetryAttempts` | integer | body | range 0..2 | The maximum number of times to retry when the function returns an error. |
| `MaximumEventAgeInSeconds` | integer | body | range 60..21600 | The maximum age of a request that Lambda sends to a function for processing. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | body |  | A destination for events after they have been sent to a function for processing.<br>Destinations<br>- Function - The Amazon Resource Name (ARN) of a Lambda function.<br>- Queue - The ARN of a standard SQS queue.<br>- Bucket - The ARN of an Amazon S3 bucket.<br>- Topic - The ARN of a standard SNS topic.<br>- Event Bus - The ARN of an Amazon EventBridge event bus.<br>Note:<br>S3 buckets are supported only for on-failure destinations. To retain records of successful invocations, use another destination type. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetFunctionEventInvokeConfig`, lines 13727-13746 of the model file, verbatim): To get an asynchronous invocation configuration

```json
          {
            "documentation": "The following example returns the asynchronous invocation configuration for the BLUE alias of a function named my-function.",
            "input": {
              "FunctionName": "my-function",
              "Qualifier": "BLUE"
            },
            "output": {
              "DestinationConfig": {
                "OnFailure": {
                  "Destination": "arn:aws:sqs:us-east-2:123456789012:failed-invocations"
                },
                "OnSuccess": {}
              },
              "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function:BLUE",
              "LastModified": "2016-11-21T19:49:20.006Z",
              "MaximumEventAgeInSeconds": 3600,
              "MaximumRetryAttempts": 0
            },
            "title": "To get an asynchronous invocation configuration"
          }
```

### `GetFunctionRecursionConfig`

- Returns your function's [recursive loop detection](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html) configuration.
- HTTP: `GET /2024-08-31/functions/{FunctionName}/recursion-config` (success 200)
- CLI: `aws lambda get-function-recursion-config`
- boto3: `get_function_recursion_config` (client `lambda`)
- IAM actions: `lambda:GetFunctionRecursionConfig`
- Read-only

Request (`GetFunctionRecursionConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)$` | The name of the function. |

Response (`GetFunctionRecursionConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RecursiveLoop` | [RecursiveLoop](shapes-2.md#recursiveloop) | body |  | If your function's recursive loop detection configuration is `Allow`, Lambda doesn't take any action when it detects your function being invoked as part of a recursive loop.<br>If your function's recursive loop detection configuration is `Terminate`, Lambda stops your function being invoked and notifies you when it detects your function being invoked as part of a recursive loop.<br>By default, Lambda sets your function's configuration to `Terminate`. You can update this configuration using the PutFunctionRecursionConfig action. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetFunctionScalingConfig`

- Retrieves the scaling configuration for a Lambda Managed Instances function.
- HTTP: `GET /2025-11-30/functions/{FunctionName}/function-scaling-config` (success 200)
- CLI: `aws lambda get-function-scaling-config`
- boto3: `get_function_scaling_config` (client `lambda`)
- IAM actions: `lambda:GetFunctionScalingConfig`
- Read-only

Request (`GetFunctionScalingConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)$` | The name or ARN of the Lambda function. |
| `Qualifier` | string | query `Qualifier` | yes | length 1..128; pattern `^(\$LATEST\.PUBLISHED\|[0-9]+)$` | Specify a version or alias to get the scaling configuration for a published version of the function. |

Response (`GetFunctionScalingConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the function. |
| `AppliedFunctionScalingConfig` | [FunctionScalingConfig](shapes-1.md#functionscalingconfig) | body |  | The scaling configuration that is currently applied to the function. This represents the actual scaling settings in effect. |
| `RequestedFunctionScalingConfig` | [FunctionScalingConfig](shapes-1.md#functionscalingconfig) | body |  | The scaling configuration that was requested for the function. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetFunctionUrlConfig`

- Returns details about a Lambda function URL.
- HTTP: `GET /2021-10-31/functions/{FunctionName}/url` (success 200)
- CLI: `aws lambda get-function-url-config`
- boto3: `get_function_url_config` (client `lambda`)
- IAM actions: `lambda:GetFunctionUrlConfig`
- Read-only

Request (`GetFunctionUrlConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]{1,64})(:((?!\d+$)[0-9a-zA-Z-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^((?!^\d+$)^[0-9a-zA-Z-_]+$)$` | The alias name. |

Response (`GetFunctionUrlConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionUrl` | string | body | length 40..100 | The HTTP URL endpoint for your function. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of your function. |
| `AuthType` | [FunctionUrlAuthType](shapes-1.md#functionurlauthtype) | body |  | The type of authentication that your function URL uses. Set to `AWS_IAM` if you want to restrict access to authenticated users only. Set to `NONE` if you want to bypass IAM authentication to create a public endpoint. For more information, see [Control access to Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html). |
| `Cors` | [Cors](shapes-1.md#cors) | body |  | The [cross-origin resource sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) settings for your function URL. |
| `CreationTime` | string | body | length 0..100; pattern `^.*$` | When the function URL was created, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `LastModifiedTime` | string | body | length 0..100; pattern `^.*$` | When the function URL configuration was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `InvokeMode` | [InvokeMode](shapes-2.md#invokemode) | body |  | Use one of the following options:<br>- `BUFFERED` – This is the default option. Lambda invokes your function using the `Invoke` API operation. Invocation results are available when the payload is complete. The maximum payload size is 6 MB.<br>- `RESPONSE_STREAM` – Your function streams payload results as they become available. Lambda invokes your function using the `InvokeWithResponseStream` API operation. The maximum response payload size is 200 MB. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetLayerVersion`

- Returns information about a version of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html), with a link to download the layer archive that's valid for 10 minutes.
- HTTP: `GET /2018-10-31/layers/{LayerName}/versions/{VersionNumber}` (success 200)
- CLI: `aws lambda get-layer-version`
- boto3: `get_layer_version` (client `lambda`)
- IAM actions: `lambda:GetLayerVersion`
- Read-only

Request (`GetLayerVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LayerName` | string | uri | yes | length 1..2048; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})$` | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length. |
| `VersionNumber` | long | uri | yes |  | The version number. |

Response (`GetLayerVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Content` | [LayerVersionContentOutput](shapes-2.md#layerversioncontentoutput) | body |  | Details about the layer version. |
| `LayerArn` | string | body | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+$` | The ARN of the layer. |
| `LayerVersionArn` | string | body | length 1..2048; pattern `^((arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+:[0-9]+)\|(arn:[a-zA-Z0-9-]+:lambda:::awslayer:[a-zA-Z0-9-_]+))$` | The ARN of the layer version. |
| `Description` | string | body | length 0..256 | The description of the version. |
| `CreatedDate` | string | body | length 0..100; pattern `^.*$` | The date that the layer version was created, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `Version` | long | body | model default `0` | The version number. |
| `CompatibleArchitectures` | list<[Architecture](shapes-1.md#architecture)> | body | length 0..2 | A list of compatible [instruction set architectures](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html). |
| `CompatibleRuntimes` | list<[Runtime](shapes-2.md#runtime)> | body | length 0..15 | The layer's compatible runtimes.<br>The following list includes deprecated runtimes. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `LicenseInfo` | string | body | length 0..512; pattern `^.*$` | The layer's software license. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetLayerVersion`, lines 14516-14540 of the model file, verbatim): To get information about a Lambda layer version

```json
          {
            "documentation": "The following example returns information for version 1 of a layer named my-layer.",
            "input": {
              "LayerName": "my-layer",
              "VersionNumber": 1
            },
            "output": {
              "CompatibleRuntimes": [
                "python3.6",
                "python3.7"
              ],
              "Content": {
                "CodeSha256": "tv9jJO+rPbXUUXuRKi7CwHzKtLDkDRJLB3cC3Z/ouXo=",
                "CodeSize": 169,
                "Location": "https://awslambda-us-east-2-layers.s3.us-east-2.amazonaws.com/snapshots/123456789012/my-layer-4aaa2fbb-ff77-4b0a-ad92-5b78a716a96a?versionId=27iWyA73cCAYqyH..."
              },
              "CreatedDate": "2018-11-14T23:03:52.894+0000",
              "Description": "My Python layer",
              "LayerArn": "arn:aws:lambda:us-east-2:123456789012:layer:my-layer",
              "LayerVersionArn": "arn:aws:lambda:us-east-2:123456789012:layer:my-layer:1",
              "LicenseInfo": "MIT",
              "Version": 1
            },
            "title": "To get information about a Lambda layer version"
          }
```

### `GetLayerVersionByArn`

- Returns information about a version of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html), with a link to download the layer archive that's valid for 10 minutes.
- HTTP: `GET /2018-10-31/layers?find=LayerVersion` (success 200)
- CLI: `aws lambda get-layer-version-by-arn`
- boto3: `get_layer_version_by_arn` (client `lambda`)
- IAM actions: `lambda:GetLayerVersion`
- Read-only

Request (`GetLayerVersionByArnRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | query `Arn` | yes | length 1..2048; pattern `^((arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+:[0-9]+)\|(arn:[a-zA-Z0-9-]+:lambda:::awslayer:[a-zA-Z0-9-_]+))$` | The ARN of the layer version. |

Response (`GetLayerVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Content` | [LayerVersionContentOutput](shapes-2.md#layerversioncontentoutput) | body |  | Details about the layer version. |
| `LayerArn` | string | body | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+$` | The ARN of the layer. |
| `LayerVersionArn` | string | body | length 1..2048; pattern `^((arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+:[0-9]+)\|(arn:[a-zA-Z0-9-]+:lambda:::awslayer:[a-zA-Z0-9-_]+))$` | The ARN of the layer version. |
| `Description` | string | body | length 0..256 | The description of the version. |
| `CreatedDate` | string | body | length 0..100; pattern `^.*$` | The date that the layer version was created, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `Version` | long | body | model default `0` | The version number. |
| `CompatibleArchitectures` | list<[Architecture](shapes-1.md#architecture)> | body | length 0..2 | A list of compatible [instruction set architectures](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html). |
| `CompatibleRuntimes` | list<[Runtime](shapes-2.md#runtime)> | body | length 0..15 | The layer's compatible runtimes.<br>The following list includes deprecated runtimes. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `LicenseInfo` | string | body | length 0..512; pattern `^.*$` | The layer's software license. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetLayerVersionByArn`, lines 14588-14609 of the model file, verbatim): To get information about a Lambda layer version

```json
          {
            "documentation": "The following example returns information about the layer version with the specified Amazon Resource Name (ARN).",
            "input": {
              "Arn": "arn:aws:lambda:ca-central-1:123456789012:layer:blank-python-lib:3"
            },
            "output": {
              "CompatibleRuntimes": [
                "python3.8"
              ],
              "Content": {
                "CodeSha256": "6x+xmpl/M3BnQUk7gS9sGmfeFsR/npojXoA3fZUv4eU=",
                "CodeSize": 9529009,
                "Location": "https://awslambda-us-east-2-layers.s3.us-east-2.amazonaws.com/snapshots/123456789012/blank-python-lib-e5212378-xmpl-44ee-8398-9d8ec5113949?versionId=WbZnvf..."
              },
              "CreatedDate": "2020-03-31T00:35:18.949+0000",
              "Description": "Dependencies for the blank-python sample app.",
              "LayerArn": "arn:aws:lambda:us-east-2:123456789012:layer:blank-python-lib",
              "LayerVersionArn": "arn:aws:lambda:us-east-2:123456789012:layer:blank-python-lib:3",
              "Version": 3
            },
            "title": "To get information about a Lambda layer version"
          }
```

### `GetLayerVersionPolicy`

- Returns the permission policy for a version of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). For more information, see AddLayerVersionPermission.
- HTTP: `GET /2018-10-31/layers/{LayerName}/versions/{VersionNumber}/policy` (success 200)
- CLI: `aws lambda get-layer-version-policy`
- boto3: `get_layer_version_policy` (client `lambda`)
- IAM actions: `lambda:GetLayerVersionPolicy`
- Read-only

Request (`GetLayerVersionPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LayerName` | string | uri | yes | length 1..2048; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})$` | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length. |
| `VersionNumber` | long | uri | yes |  | The version number. |

Response (`GetLayerVersionPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body |  | The policy document. |
| `RevisionId` | string | body |  | A unique identifier for the current revision of the policy. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetPolicy`

- Returns the [resource-based IAM policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) for a function, version, or alias.
- HTTP: `GET /2015-03-31/functions/{FunctionName}/policy` (success 200)
- CLI: `aws lambda get-policy`
- boto3: `get_policy` (client `lambda`)
- IAM actions: `lambda:GetPolicy`
- Read-only

Request (`GetPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function, version, or alias.<br>Name formats<br>- Function name – `my-function` (name-only), `my-function:v1` (with alias).<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | Specify a version or alias to get the policy for that resource. |

Response (`GetPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body |  | The resource-based policy. |
| `RevisionId` | string | body |  | A unique identifier for the current revision of the policy. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetPolicy`, lines 14911-14922 of the model file, verbatim): To retrieve a Lambda function policy

```json
          {
            "documentation": "The following example returns the resource-based policy for version 1 of a Lambda function named my-function.",
            "input": {
              "FunctionName": "my-function",
              "Qualifier": "1"
            },
            "output": {
              "Policy": "{\"Version\":\"2012-10-17\",\"Id\":\"default\",\"Statement\":[{\"Sid\":\"xaccount\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:root\"},\"Action\":\"lambda:InvokeFunction\",\"Resource\":\"arn:aws:lambda:us-east-2:123456789012:function:my-function:1\"}]}",
              "RevisionId": "4843f2f6-7c59-4fda-b484-afd0bc0e22b8"
            },
            "title": "To retrieve a Lambda function policy"
          }
```

### `GetProvisionedConcurrencyConfig`

- Retrieves the provisioned concurrency configuration for a function's alias or version.
- HTTP: `GET /2019-09-30/functions/{FunctionName}/provisioned-concurrency` (success 200)
- CLI: `aws lambda get-provisioned-concurrency-config`
- boto3: `get_provisioned_concurrency_config` (client `lambda`)
- IAM actions: `lambda:GetProvisionedConcurrencyConfig`
- Read-only

Request (`GetProvisionedConcurrencyConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | yes | length 1..128; pattern `^(\|[a-zA-Z0-9$_-]+)$` | The version number or alias name. |

Response (`GetProvisionedConcurrencyConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestedProvisionedConcurrentExecutions` | integer | body | range 1.. | The amount of provisioned concurrency requested. |
| `AvailableProvisionedConcurrentExecutions` | integer | body | range 0.. | The amount of provisioned concurrency available. |
| `AllocatedProvisionedConcurrentExecutions` | integer | body | range 0.. | The amount of provisioned concurrency allocated. When a weighted alias is used during linear and canary deployments, this value fluctuates depending on the amount of concurrency that is provisioned for the function versions. |
| `Status` | [ProvisionedConcurrencyStatusEnum](shapes-2.md#provisionedconcurrencystatusenum) | body |  | The status of the allocation process. |
| `StatusReason` | string | body |  | For failed allocations, the reason that provisioned concurrency could not be allocated. |
| `LastModified` | string | body | length 0..100; pattern `^.*$` | The date and time that a user last updated the configuration, in [ISO 8601 format](https://www.iso.org/iso-8601-date-and-time-format.html). |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ProvisionedConcurrencyConfigNotFoundException`](shapes-2.md#provisionedconcurrencyconfignotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetProvisionedConcurrencyConfig`, lines 15034-15048 of the model file, verbatim): To view a provisioned concurrency configuration

```json
          {
            "documentation": "The following example displays details for the provisioned concurrency configuration for the BLUE alias of the specified function.",
            "input": {
              "FunctionName": "my-function",
              "Qualifier": "BLUE"
            },
            "output": {
              "AllocatedProvisionedConcurrentExecutions": 100,
              "AvailableProvisionedConcurrentExecutions": 100,
              "LastModified": "2019-12-31T20:28:49+0000",
              "RequestedProvisionedConcurrentExecutions": 100,
              "Status": "READY"
            },
            "title": "To view a provisioned concurrency configuration"
          },
```

Example from the model (`smithy.api#examples` of `GetProvisionedConcurrencyConfig`, lines 15049-15063 of the model file, verbatim): To get a provisioned concurrency configuration

```json
          {
            "documentation": "The following example returns details for the provisioned concurrency configuration for the BLUE alias of the specified function.",
            "input": {
              "FunctionName": "my-function",
              "Qualifier": "BLUE"
            },
            "output": {
              "AllocatedProvisionedConcurrentExecutions": 100,
              "AvailableProvisionedConcurrentExecutions": 100,
              "LastModified": "2019-12-31T20:28:49+0000",
              "RequestedProvisionedConcurrentExecutions": 100,
              "Status": "READY"
            },
            "title": "To get a provisioned concurrency configuration"
          }
```

### `GetResourcePolicy`

- Retrieves the [resource-based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) attached to a Lambda resource.
- HTTP: `GET /2026-07-09/resource-policy/{ResourceArn}` (success 200)
- CLI: `aws lambda get-resource-policy`
- boto3: `get_resource_policy` (client `lambda`)
- IAM actions: `lambda:GetPolicy`, `lambda:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..512; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:(function:[a-zA-Z0-9-_]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_])+)?\|runtime/[a-zA-Z0-9-_./]+)$` | The Amazon Resource Name (ARN) of the Lambda resource you want to retrieve the policy for. You can use a qualified or an unqualified ARN. The value must be a complete ARN, and the operation does not accept wildcard characters. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body | length 1..20480; pattern `^[\s\S]+$` | The resource-based policy attached to the Lambda resource you specified. |
| `RevisionId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The revision ID of the policy. Pass this value as the `RevisionId` in a PutResourcePolicy or DeleteResourcePolicy request. Doing so ensures the operation acts on the expected version of the policy. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetRuntimeManagementConfig`

- Retrieves the runtime management configuration for a function's version. If the runtime update mode is Manual, this includes the ARN of the runtime version and the runtime update mode. If the runtime update mode is Auto or Function update, this includes the runtime update mode and `null` is returned for the ARN. For more information, see [Runtime updates](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html).
- HTTP: `GET /2021-07-20/functions/{FunctionName}/runtime-management-config` (success 200)
- CLI: `aws lambda get-runtime-management-config`
- boto3: `get_runtime_management_config` (client `lambda`)
- IAM actions: `lambda:GetRuntimeManagementConfig`
- Read-only

Request (`GetRuntimeManagementConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | Specify a version of the function. This can be `$LATEST` or a published version number. If no value is specified, the configuration for the `$LATEST` version is returned. |

Response (`GetRuntimeManagementConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UpdateRuntimeOn` | [UpdateRuntimeOn](shapes-2.md#updateruntimeon) | body |  | The current runtime update mode of the function. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of your function. |
| `RuntimeVersionArn` | string | body | length 26..2048; pattern `^((arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}::runtime:.+)\|(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[A-Za-z0-9_.-]{1,128}/version/[A-Za-z0-9_.-]{1,128}))$` | The ARN of the runtime the function is configured to use. If the runtime update mode is Manual, the ARN is returned, otherwise `null` is returned. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `Invoke`

- Invokes a Lambda Event Function. You can invoke a function synchronously (and wait for the response), or asynchronously. By default, Lambda invokes your function synchronously (i.e. the`InvocationType` is `RequestResponse`). To invoke a function asynchronously, set `InvocationType` to `Event`. Lambda passes the `ClientContext` object to your function for synchronous invocations only.<br>For synchronous invocations, the maximum payload size is 6 MB. For asynchronous invocations, the maximum payload size is 1 MB.<br>For [synchronous invocation](https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html), details about the function response, including errors, are included in the response body and headers. For either invocation type, you can find more information in the [execution log](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-functions.html) and [trace](https://docs.aws.amazon.com/lambda/latest/dg/lambda-x-ray.html).<br>When an error occurs, your function may be invoked multiple times. Retry behavior varies by error type, client, event source, and invocation type. For example, if you invoke a function asynchronously and it returns an error, Lambda executes the function up to two more times. For more information, see [Error handling and automatic retries in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/invocation-retries.html).<br>For [asynchronous invocation](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html), Lambda adds events to a queue before sending them to your function. If your function does not have enough capacity to keep up with the queue, events may be lost. Occasionally, your function may receive the same event multiple times, even if no error occurs. To retain events that were not processed, configure your function with a [dead-letter queue](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html#invocation-dlq).<br>The status code in the API response doesn't reflect function errors. Error codes are reserved for errors that prevent your function from executing, such as permissions errors, [quota](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) errors, or issues with your function's code and configuration. For example, Lambda returns `TooManyRequestsException` if running the function would cause you to exceed a concurrency limit at either the account level (`ConcurrentInvocationLimitExceeded`) or function level (`ReservedFunctionConcurrentInvocationLimitExceeded`).<br>For functions with a long timeout, your client might disconnect during synchronous invocation while it waits for a response. Configure your HTTP client, SDK, firewall, proxy, or operating system to allow for long connections with timeout or keep-alive settings. Synchronous invocations can run for up to 30 minutes. Set the read timeout of your client higher than the function timeout, and turn on TCP keep-alive.<br>This operation requires permission for the [lambda:InvokeFunction](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_awslambda.html) action. For details on how to set up permissions for cross-account invocations, see [Granting function access to other accounts](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html#permissions-resource-xaccountinvoke).
- HTTP: `POST /2015-03-31/functions/{FunctionName}/invocations` (success 200)
- CLI: `aws lambda invoke`
- boto3: `invoke` (client `lambda`)
- IAM actions: `lambda:InvokeFunction`

Request (`InvocationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function, version, or alias.<br>Name formats<br>- Function name – `my-function` (name-only), `my-function:v1` (with alias).<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `InvocationType` | [InvocationType](shapes-2.md#invocationtype) | header `X-Amz-Invocation-Type` | no |  | Choose from the following options.<br>- `RequestResponse` (default) – Invoke the function synchronously. Keep the connection open until the function returns a response or times out. The API response includes the function response and additional data.<br>- `Event` – Invoke the function asynchronously. Send events that fail multiple times to the function's dead-letter queue (if one is configured). The API response only includes a status code.<br>- `DryRun` – Validate parameter values and verify that the user or role has permission to invoke the function. |
| `LogType` | [LogType](shapes-2.md#logtype) | header `X-Amz-Log-Type` | no |  | Set to `Tail` to include the execution log in the response. Applies to synchronously invoked functions only. |
| `ClientContext` | string | header `X-Amz-Client-Context` | no |  | Up to 3,583 bytes of base64-encoded data about the invoking client to pass to the function in the context object. Lambda passes the `ClientContext` object to your function for synchronous invocations only.<br>`ClientContext` is logged to CloudTrail if you turn on data events. |
| `DurableExecutionName` | string | header `X-Amz-Durable-Execution-Name` | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | A unique name for the durable execution. If you invoke a durable function using a name that already exists with the same payload, Lambda returns the existing execution instead of creating a duplicate. If the payload differs, Lambda returns a `DurableExecutionAlreadyStartedException` error.<br>If not specified, Lambda generates a unique identifier automatically. For more information, see [Execution names](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-idempotency.html#durable-idempotency-execution-names). |
| `Payload` | blob | payload | no | sensitive | The JSON that you want to provide to your Lambda function as input. The maximum payload size is 6 MB for synchronous invocations and 1 MB for asynchronous invocations.<br>You can enter the JSON directly. For example, `--payload '{ "key": "value" }'`. You can also specify a file path. For example, `--payload file://payload.json`. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | Specify a version or alias to invoke a published version of the function. |
| `TenantId` | string | header `X-Amz-Tenant-Id` | no | length 1..256; pattern `^[a-zA-Z0-9\._:\/=+\-@ ]+$` | The identifier of the tenant in a multi-tenant Lambda function. |

Response (`InvocationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StatusCode` | integer | status code | model default `0` | The HTTP status code is in the 200 range for a successful request. For the `RequestResponse` invocation type, this status code is 200. For the `Event` invocation type, this status code is 202. For the `DryRun` invocation type, the status code is 204. |
| `FunctionError` | string | header `X-Amz-Function-Error` |  | If present, indicates that an error occurred during function execution. Details about the error are included in the response payload. |
| `LogResult` | string | header `X-Amz-Log-Result` |  | The last 4 KB of the execution log, which is base64-encoded. |
| `Payload` | blob | payload | sensitive | The response from the function, or an error object. |
| `ExecutedVersion` | string | header `X-Amz-Executed-Version` | length 1..1024; pattern `^(\$LATEST\|[0-9]+)$` | The version of the function that executed. When you invoke a function with an alias, this indicates which version the alias resolved to. |
| `DurableExecutionArn` | string | header `X-Amz-Durable-Execution-Arn` | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The ARN of the durable execution that was started. This is returned when invoking a durable function and provides a unique identifier for tracking the execution. |

Errors: [`CodeArtifactUserDeletedException`](shapes-1.md#codeartifactuserdeletedexception), [`CodeArtifactUserFailedException`](shapes-1.md#codeartifactuserfailedexception), [`CodeArtifactUserPendingException`](shapes-1.md#codeartifactuserpendingexception), [`DurableExecutionAlreadyStartedException`](shapes-1.md#durableexecutionalreadystartedexception), [`EC2AccessDeniedException`](shapes-1.md#ec2accessdeniedexception), [`EC2ThrottledException`](shapes-1.md#ec2throttledexception), [`EC2UnexpectedException`](shapes-1.md#ec2unexpectedexception), [`EFSIOException`](shapes-1.md#efsioexception), [`EFSMountConnectivityException`](shapes-1.md#efsmountconnectivityexception), [`EFSMountFailureException`](shapes-1.md#efsmountfailureexception), [`EFSMountTimeoutException`](shapes-1.md#efsmounttimeoutexception), [`ENILimitReachedException`](shapes-1.md#enilimitreachedexception), [`ENINotReadyException`](shapes-1.md#eninotreadyexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestContentException`](shapes-1.md#invalidrequestcontentexception), [`InvalidRuntimeException`](shapes-1.md#invalidruntimeexception), [`InvalidSecurityGroupIDException`](shapes-1.md#invalidsecuritygroupidexception), [`InvalidSubnetIDException`](shapes-1.md#invalidsubnetidexception), [`InvalidZipFileException`](shapes-1.md#invalidzipfileexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`ModeNotSupportedException`](shapes-2.md#modenotsupportedexception), [`NoPublishedVersionException`](shapes-2.md#nopublishedversionexception), [`RecursiveInvocationException`](shapes-2.md#recursiveinvocationexception), [`RequestTooLargeException`](shapes-2.md#requesttoolargeexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ResourceNotReadyException`](shapes-2.md#resourcenotreadyexception), [`RuntimeAliasDeletedException`](shapes-2.md#runtimealiasdeletedexception), [`RuntimeVersionDeletedException`](shapes-2.md#runtimeversiondeletedexception), [`S3FilesMountConnectivityException`](shapes-2.md#s3filesmountconnectivityexception), [`S3FilesMountFailureException`](shapes-2.md#s3filesmountfailureexception), [`S3FilesMountTimeoutException`](shapes-2.md#s3filesmounttimeoutexception), [`SerializedRequestEntityTooLargeException`](shapes-2.md#serializedrequestentitytoolargeexception), [`ServiceException`](shapes-2.md#serviceexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`SnapStartException`](shapes-2.md#snapstartexception), [`SnapStartNotReadyException`](shapes-2.md#snapstartnotreadyexception), [`SnapStartRegenerationFailureException`](shapes-2.md#snapstartregenerationfailureexception), [`SnapStartTimeoutException`](shapes-2.md#snapstarttimeoutexception), [`SubnetIPAddressLimitReachedException`](shapes-2.md#subnetipaddresslimitreachedexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnsupportedMediaTypeException`](shapes-2.md#unsupportedmediatypeexception)

Example from the model (`smithy.api#examples` of `Invoke`, lines 16258-16272 of the model file, verbatim): To invoke a Lambda function

```json
          {
            "documentation": "The following example invokes version 1 of a function named my-function with an empty event payload.",
            "input": {
              "DurableExecutionName": "myExecution",
              "FunctionName": "my-function",
              "InvocationType": "Event",
              "Payload": "{}",
              "Qualifier": "1"
            },
            "output": {
              "Payload": "200 SUCCESS",
              "StatusCode": 200
            },
            "title": "To invoke a Lambda function"
          },
```

Example from the model (`smithy.api#examples` of `Invoke`, lines 16273-16286 of the model file, verbatim): To invoke a Lambda function asynchronously

```json
          {
            "documentation": "The following example invokes version 1 of a function named my-function asynchronously.",
            "input": {
              "FunctionName": "my-function",
              "InvocationType": "Event",
              "Payload": "{}",
              "Qualifier": "1"
            },
            "output": {
              "Payload": "",
              "StatusCode": 202
            },
            "title": "To invoke a Lambda function asynchronously"
          }
```

### `InvokeAsync`

- Deprecated
- Note:<br>For asynchronous function invocation, use Invoke.<br>Invokes a function asynchronously.<br>Note:<br>The payload limit is 256KB. For larger payloads, for up to 1MB, use Invoke.<br>Note:<br>If you do use the InvokeAsync action, note that it doesn't support the use of X-Ray active tracing. Trace ID is not propagated to the function, even if X-Ray active tracing is turned on.
- HTTP: `POST /2014-11-13/functions/{FunctionName}/invoke-async` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `invoke_async` (client `lambda`)
- IAM actions: `lambda:InvokeAsync`

Request (`InvokeAsyncRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `InvokeArgs` | blob | payload | yes |  | The JSON that you want to provide to your Lambda function as input. |

Response (`InvokeAsyncResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The status code. |

Errors: [`EC2AccessDeniedException`](shapes-1.md#ec2accessdeniedexception), [`EC2ThrottledException`](shapes-1.md#ec2throttledexception), [`EC2UnexpectedException`](shapes-1.md#ec2unexpectedexception), [`EFSIOException`](shapes-1.md#efsioexception), [`EFSMountConnectivityException`](shapes-1.md#efsmountconnectivityexception), [`EFSMountFailureException`](shapes-1.md#efsmountfailureexception), [`EFSMountTimeoutException`](shapes-1.md#efsmounttimeoutexception), [`ENILimitReachedException`](shapes-1.md#enilimitreachedexception), [`InvalidRequestContentException`](shapes-1.md#invalidrequestcontentexception), [`InvalidRuntimeException`](shapes-1.md#invalidruntimeexception), [`InvalidSecurityGroupIDException`](shapes-1.md#invalidsecuritygroupidexception), [`InvalidSubnetIDException`](shapes-1.md#invalidsubnetidexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`ModeNotSupportedException`](shapes-2.md#modenotsupportedexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`S3FilesMountConnectivityException`](shapes-2.md#s3filesmountconnectivityexception), [`S3FilesMountFailureException`](shapes-2.md#s3filesmountfailureexception), [`S3FilesMountTimeoutException`](shapes-2.md#s3filesmounttimeoutexception), [`ServiceException`](shapes-2.md#serviceexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`SnapStartException`](shapes-2.md#snapstartexception), [`SnapStartNotReadyException`](shapes-2.md#snapstartnotreadyexception), [`SnapStartRegenerationFailureException`](shapes-2.md#snapstartregenerationfailureexception), [`SnapStartTimeoutException`](shapes-2.md#snapstarttimeoutexception), [`SubnetIPAddressLimitReachedException`](shapes-2.md#subnetipaddresslimitreachedexception)

Example from the model (`smithy.api#examples` of `InvokeAsync`, lines 16423-16433 of the model file, verbatim): To invoke a Lambda function asynchronously

```json
          {
            "documentation": "The following example invokes a Lambda function asynchronously",
            "input": {
              "FunctionName": "my-function",
              "InvokeArgs": "{}"
            },
            "output": {
              "Status": 202
            },
            "title": "To invoke a Lambda function asynchronously"
          }
```

### `InvokeWithResponseStream`

- Configure your Lambda Event Functions to stream response payloads back to clients. For more information, see [Configuring a Lambda function to stream responses](https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html).<br>This operation requires permission for the [lambda:InvokeFunction](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_awslambda.html) action. For details on how to set up permissions for cross-account invocations, see [Granting function access to other accounts](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html#permissions-resource-xaccountinvoke).
- HTTP: `POST /2021-11-15/functions/{FunctionName}/response-streaming-invocations` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `invoke_with_response_stream` (client `lambda`)
- IAM actions: `lambda:InvokeFunction`

Request (`InvokeWithResponseStreamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `LogType` | [LogType](shapes-2.md#logtype) | header `X-Amz-Log-Type` | no |  | Set to `Tail` to include the execution log in the response. Applies to synchronously invoked functions only. |
| `ClientContext` | string | header `X-Amz-Client-Context` | no |  | Up to 3,583 bytes of base64-encoded data about the invoking client to pass to the function in the context object.<br>`ClientContext` is logged to CloudTrail if you turn on data events. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | The alias name. |
| `Payload` | blob | payload | no | sensitive | The JSON that you want to provide to your Lambda function as input.<br>You can enter the JSON directly. For example, `--payload '{ "key": "value" }'`. You can also specify a file path. For example, `--payload file://payload.json`. |
| `TenantId` | string | header `X-Amz-Tenant-Id` | no | length 1..256; pattern `^[a-zA-Z0-9\._:\/=+\-@ ]+$` | The identifier of the tenant in a multi-tenant Lambda function. |
| `InvocationType` | [ResponseStreamingInvocationType](shapes-2.md#responsestreaminginvocationtype) | header `X-Amz-Invocation-Type` | no |  | Use one of the following options:<br>- `RequestResponse` (default) – Invoke the function synchronously. Keep the connection open until the function returns a response or times out. The API operation response includes the function response and additional data.<br>- `DryRun` – Validate parameter values and verify that the IAM user or role has permission to invoke the function. |

Response (`InvokeWithResponseStreamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StatusCode` | integer | status code | model default `0` | For a successful request, the HTTP status code is in the 200 range. For the `RequestResponse` invocation type, this status code is 200. For the `DryRun` invocation type, this status code is 204. |
| `ExecutedVersion` | string | header `X-Amz-Executed-Version` | length 1..1024; pattern `^(\$LATEST\|[0-9]+)$` | The version of the function that executed. When you invoke a function with an alias, this indicates which version the alias resolved to. |
| `EventStream` | [InvokeWithResponseStreamResponseEvent](shapes-2.md#invokewithresponsestreamresponseevent) | payload |  | The stream of response payloads. |
| `ResponseStreamContentType` | string | header `Content-Type` |  | The type of data the stream is returning. |

Errors: [`CodeArtifactUserDeletedException`](shapes-1.md#codeartifactuserdeletedexception), [`CodeArtifactUserFailedException`](shapes-1.md#codeartifactuserfailedexception), [`CodeArtifactUserPendingException`](shapes-1.md#codeartifactuserpendingexception), [`EC2AccessDeniedException`](shapes-1.md#ec2accessdeniedexception), [`EC2ThrottledException`](shapes-1.md#ec2throttledexception), [`EC2UnexpectedException`](shapes-1.md#ec2unexpectedexception), [`EFSIOException`](shapes-1.md#efsioexception), [`EFSMountConnectivityException`](shapes-1.md#efsmountconnectivityexception), [`EFSMountFailureException`](shapes-1.md#efsmountfailureexception), [`EFSMountTimeoutException`](shapes-1.md#efsmounttimeoutexception), [`ENILimitReachedException`](shapes-1.md#enilimitreachedexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestContentException`](shapes-1.md#invalidrequestcontentexception), [`InvalidRuntimeException`](shapes-1.md#invalidruntimeexception), [`InvalidSecurityGroupIDException`](shapes-1.md#invalidsecuritygroupidexception), [`InvalidSubnetIDException`](shapes-1.md#invalidsubnetidexception), [`InvalidZipFileException`](shapes-1.md#invalidzipfileexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`NoPublishedVersionException`](shapes-2.md#nopublishedversionexception), [`RecursiveInvocationException`](shapes-2.md#recursiveinvocationexception), [`RequestTooLargeException`](shapes-2.md#requesttoolargeexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ResourceNotReadyException`](shapes-2.md#resourcenotreadyexception), [`RuntimeAliasDeletedException`](shapes-2.md#runtimealiasdeletedexception), [`RuntimeVersionDeletedException`](shapes-2.md#runtimeversiondeletedexception), [`S3FilesMountConnectivityException`](shapes-2.md#s3filesmountconnectivityexception), [`S3FilesMountFailureException`](shapes-2.md#s3filesmountfailureexception), [`S3FilesMountTimeoutException`](shapes-2.md#s3filesmounttimeoutexception), [`SerializedRequestEntityTooLargeException`](shapes-2.md#serializedrequestentitytoolargeexception), [`ServiceException`](shapes-2.md#serviceexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`SnapStartException`](shapes-2.md#snapstartexception), [`SnapStartNotReadyException`](shapes-2.md#snapstartnotreadyexception), [`SnapStartRegenerationFailureException`](shapes-2.md#snapstartregenerationfailureexception), [`SnapStartTimeoutException`](shapes-2.md#snapstarttimeoutexception), [`SubnetIPAddressLimitReachedException`](shapes-2.md#subnetipaddresslimitreachedexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnsupportedMediaTypeException`](shapes-2.md#unsupportedmediatypeexception)

### `ListAliases`

- Returns a list of [aliases](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html) for a Lambda Event Function.
- HTTP: `GET /2015-03-31/functions/{FunctionName}/aliases` (success 200)
- CLI: `aws lambda list-aliases`
- boto3: `list_aliases` (client `lambda`)
- IAM actions: `lambda:ListAliases`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `Aliases`
- Read-only

Request (`ListAliasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `FunctionVersion` | string | query `FunctionVersion` | no | length 1..1024; pattern `^(\$LATEST(\.PUBLISHED)?\|[0-9]+)$` | Specify a function version to only list aliases that invoke that version. |
| `Marker` | string | query `Marker` | no |  | Specify the pagination token that's returned by a previous request to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..10000 | Limit the number of aliases returned. |

Response (`ListAliasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | The pagination token that's included if more results are available. |
| `Aliases` | list<[AliasConfiguration](shapes-1.md#aliasconfiguration)> | body |  | A list of aliases. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListAliases`, lines 18531-18560 of the model file, verbatim): To list a function's aliases

```json
          {
            "documentation": "The following example returns a list of aliases for a function named my-function.",
            "input": {
              "FunctionName": "my-function"
            },
            "output": {
              "Aliases": [
                {
                  "AliasArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function:BETA",
                  "Description": "Production environment BLUE.",
                  "FunctionVersion": "2",
                  "Name": "BLUE",
                  "RevisionId": "a410117f-xmpl-494e-8035-7e204bb7933b",
                  "RoutingConfig": {
                    "AdditionalVersionWeights": {
                      "1": 0.7
                    }
                  }
                },
                {
                  "AliasArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function:LIVE",
                  "Description": "Production environment GREEN.",
                  "FunctionVersion": "1",
                  "Name": "GREEN",
                  "RevisionId": "21d40116-xmpl-40ba-9360-3ea284da1bb5"
                }
              ]
            },
            "title": "To list a function's aliases"
          }
```

### `ListCapacityProviders`

- Returns a list of capacity providers in your account.
- HTTP: `GET /2025-11-30/capacity-providers` (success 200)
- CLI: `aws lambda list-capacity-providers`
- boto3: `list_capacity_providers` (client `lambda`)
- IAM actions: `lambda:ListCapacityProviders`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `CapacityProviders`
- Read-only

Request (`ListCapacityProvidersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `State` | [CapacityProviderState](shapes-1.md#capacityproviderstate) | query `State` | no |  | Filter capacity providers by their current state. |
| `Marker` | string | query `Marker` | no |  | Specify the pagination token that's returned by a previous request to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..50 | The maximum number of capacity providers to return. |

Response (`ListCapacityProvidersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CapacityProviders` | list<[CapacityProvider](shapes-1.md#capacityprovider)> | body | length 0..50 | A list of capacity providers in your account. |
| `NextMarker` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListCodeSigningConfigs`

- Returns a list of [code signing configurations](https://docs.aws.amazon.com/lambda/latest/dg/configuring-codesigning.html). A request returns up to 10,000 configurations per call. You can use the `MaxItems` parameter to return fewer configurations per call.
- HTTP: `GET /2020-04-22/code-signing-configs` (success 200)
- CLI: `aws lambda list-code-signing-configs`
- boto3: `list_code_signing_configs` (client `lambda`)
- IAM actions: `lambda:ListCodeSigningConfigs`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `CodeSigningConfigs`
- Read-only

Request (`ListCodeSigningConfigsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Specify the pagination token that's returned by a previous request to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..10000 | Maximum number of items to return. |

Response (`ListCodeSigningConfigsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | The pagination token that's included if more results are available. |
| `CodeSigningConfigs` | list<[CodeSigningConfig](shapes-1.md#codesigningconfig)> | body |  | The code signing configurations |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceException`](shapes-2.md#serviceexception)

### `ListDurableExecutionsByFunction`

- Returns a list of [durable executions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) for a specified Lambda function. You can filter the results by execution name, status, and start time range. This API supports pagination for large result sets.
- HTTP: `GET /2025-12-01/functions/{FunctionName}/durable-executions` (success 200)
- CLI: `aws lambda list-durable-executions-by-function`
- boto3: `list_durable_executions_by_function` (client `lambda`)
- IAM actions: `lambda:ListDurableExecutionsByFunction`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `DurableExecutions`
- Read-only

Request (`ListDurableExecutionsByFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function. You can specify a function name, a partial ARN, or a full ARN. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | The function version to filter executions by. If you don't specify a qualifier, this operation returns executions across all versions of the Lambda function. |
| `DurableExecutionName` | string | query `DurableExecutionName` | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Filter executions by name. Only executions with names that matches this string are returned. |
| `Statuses` | list<[ExecutionStatus](shapes-1.md#executionstatus)> | query `Statuses` | no | length 1..10 | Filters the executions by status. Specify one of the following values:<br>- `RUNNING` – The execution is running or waiting for pending operations to complete.<br>- `PAUSING` – The execution is waiting for an in-progress invocation to reach its next checkpoint before it pauses.<br>- `PAUSED` – The execution is paused, and Lambda doesn't invoke your function.<br>- `SUCCEEDED` – The execution completed successfully.<br>- `FAILED` – The execution completed with an error.<br>- `TIMED_OUT` – The execution exceeded its execution timeout.<br>- `STOPPED` – A `StopDurableExecution` request stopped the execution.<br>- `DELETING` – A `DeleteDurableExecution` request is deleting the execution and its data. |
| `StartedAfter` | timestamp | query `StartedAfter` | no |  | Filter executions that started after this timestamp (ISO 8601 format). |
| `StartedBefore` | timestamp | query `StartedBefore` | no |  | Filter executions that started before this timestamp (ISO 8601 format). |
| `ReverseOrder` | boolean | query `ReverseOrder` | no |  | Set to true to return results in chronological order (oldest first). Default is false. |
| `Marker` | string | query `Marker` | no |  | Pagination token from a previous request to continue retrieving results. |
| `MaxItems` | integer | query `MaxItems` | no | range 0..1000; model default `0` | Maximum number of executions to return (1-1000). Default is 100. |

Response (`ListDurableExecutionsByFunctionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DurableExecutions` | list<[Execution](shapes-1.md#execution)> | body |  | List of durable execution summaries matching the filter criteria. |
| `NextMarker` | string | body |  | Pagination token for retrieving additional results. Present only if there are more results available. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListEventSourceMappings`

- Lists event source mappings. Specify an `EventSourceArn` to show only event source mappings for a single event source.
- HTTP: `GET /2015-03-31/event-source-mappings` (success 200)
- CLI: `aws lambda list-event-source-mappings`
- boto3: `list_event_source_mappings` (client `lambda`)
- IAM actions: `lambda:ListEventSourceMappings`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `EventSourceMappings`
- Read-only

Request (`ListEventSourceMappingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EventSourceArn` | string | query `EventSourceArn` | no | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) of the event source.<br>- Amazon Kinesis – The ARN of the data stream or a stream consumer.<br>- Amazon DynamoDB Streams – The ARN of the stream.<br>- Amazon Simple Queue Service – The ARN of the queue.<br>- Amazon Managed Streaming for Apache Kafka – The ARN of the cluster or the ARN of the VPC connection (for [cross-account event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html#msk-multi-vpc)).<br>- Amazon MQ – The ARN of the broker.<br>- Amazon DocumentDB – The ARN of the DocumentDB change stream. |
| `FunctionName` | string | query `FunctionName` | no | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `MyFunction`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Version or Alias ARN – `arn:aws:lambda:us-west-2:123456789012:function:MyFunction:PROD`.<br>- Partial ARN – `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it's limited to 64 characters in length. |
| `Marker` | string | query `Marker` | no |  | A pagination token returned by a previous call. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..10000 | The maximum number of event source mappings to return. Note that ListEventSourceMappings returns a maximum of 100 items in each response, even if you set the number higher. |

Response (`ListEventSourceMappingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | A pagination token that's returned when the response doesn't contain all event source mappings. |
| `EventSourceMappings` | list<[EventSourceMappingConfiguration](shapes-1.md#eventsourcemappingconfiguration)> | body |  | A list of event source mappings. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListEventSourceMappings`, lines 19242-19261 of the model file, verbatim): To list the event source mappings for a function

```json
          {
            "documentation": "The following example returns a list of the event source mappings for a function named my-function.",
            "input": {
              "FunctionName": "my-function"
            },
            "output": {
              "EventSourceMappings": [
                {
                  "BatchSize": 5,
                  "EventSourceArn": "arn:aws:sqs:us-west-2:123456789012:mySQSqueue",
                  "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
                  "LastModified": 1569284520.333,
                  "State": "Enabled",
                  "StateTransitionReason": "USER_INITIATED",
                  "UUID": "a1b2c3d4-5678-90ab-cdef-11111EXAMPLE"
                }
              ]
            },
            "title": "To list the event source mappings for a function"
          }
```

### `ListFunctionEventInvokeConfigs`

- Retrieves a list of configurations for asynchronous invocation for a Lambda Event Function. To retrieve more configurations, use the `Marker` parameter.<br>To configure options for asynchronous invocation, use PutFunctionEventInvokeConfig.
- HTTP: `GET /2019-09-25/functions/{FunctionName}/event-invoke-config/list` (success 200)
- CLI: `aws lambda list-function-event-invoke-configs`
- boto3: `list_function_event_invoke_configs` (client `lambda`)
- IAM actions: `lambda:ListFunctionEventInvokeConfigs`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `FunctionEventInvokeConfigs`
- Read-only

Request (`ListFunctionEventInvokeConfigsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `my-function`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN - `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Marker` | string | query `Marker` | no |  | Specify the pagination token that's returned by a previous request to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..50 | The maximum number of configurations to return. |

Response (`ListFunctionEventInvokeConfigsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionEventInvokeConfigs` | list<[FunctionEventInvokeConfig](shapes-1.md#functioneventinvokeconfig)> | body |  | A list of configurations. |
| `NextMarker` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListFunctionEventInvokeConfigs`, lines 19391-19413 of the model file, verbatim): To view a list of asynchronous invocation configurations

```json
          {
            "documentation": "The following example returns a list of asynchronous invocation configurations for a function named my-function.",
            "input": {
              "FunctionName": "my-function"
            },
            "output": {
              "FunctionEventInvokeConfigs": [
                {
                  "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function:GREEN",
                  "LastModified": 1577824406.719,
                  "MaximumEventAgeInSeconds": 1800,
                  "MaximumRetryAttempts": 2
                },
                {
                  "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function:BLUE",
                  "LastModified": 1577824396.653,
                  "MaximumEventAgeInSeconds": 3600,
                  "MaximumRetryAttempts": 0
                }
              ]
            },
            "title": "To view a list of asynchronous invocation configurations"
          }
```

### `ListFunctionUrlConfigs`

- Returns a list of Lambda function URLs for the specified function.
- HTTP: `GET /2021-10-31/functions/{FunctionName}/urls` (success 200)
- CLI: `aws lambda list-function-url-configs`
- boto3: `list_function_url_configs` (client `lambda`)
- IAM actions: `lambda:ListFunctionUrlConfigs`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `FunctionUrlConfigs`
- Read-only

Request (`ListFunctionUrlConfigsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]{1,64})(:((?!\d+$)[0-9a-zA-Z-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Marker` | string | query `Marker` | no |  | Specify the pagination token that's returned by a previous request to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..50 | The maximum number of function URLs to return in the response. Note that `ListFunctionUrlConfigs` returns a maximum of 50 items in each response, even if you set the number higher. |

Response (`ListFunctionUrlConfigsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionUrlConfigs` | list<[FunctionUrlConfig](shapes-1.md#functionurlconfig)> | body |  | A list of function URL configurations. |
| `NextMarker` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListFunctionVersionsByCapacityProvider`

- Returns a list of function versions that are configured to use a specific capacity provider.
- HTTP: `GET /2025-11-30/capacity-providers/{CapacityProviderName}/function-versions` (success 200)
- CLI: `aws lambda list-function-versions-by-capacity-provider`
- boto3: `list_function_versions_by_capacity_provider` (client `lambda`)
- IAM actions: `lambda:ListFunctionVersionsByCapacityProvider`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `FunctionVersions`
- Read-only

Request (`ListFunctionVersionsByCapacityProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CapacityProviderName` | string | uri | yes | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:capacity-provider:[a-zA-Z0-9-_]+)\|[a-zA-Z0-9-_]+$` | The name of the capacity provider to list function versions for. |
| `Marker` | string | query `Marker` | no |  | Specify the pagination token that's returned by a previous request to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..50 | The maximum number of function versions to return in the response. |

Response (`ListFunctionVersionsByCapacityProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CapacityProviderArn` | string | body | length 1..140; pattern `^arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:capacity-provider:[a-zA-Z0-9-_]+$` | The Amazon Resource Name (ARN) of the capacity provider. |
| `FunctionVersions` | list<[FunctionVersionsByCapacityProviderListItem](shapes-1.md#functionversionsbycapacityproviderlistitem)> | body | length 0..50 | A list of function versions that use the specified capacity provider. |
| `NextMarker` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListFunctions`

- Returns a list of Lambda Event Functions, with the version-specific configuration of each. Lambda returns up to 50 functions per call.<br>Set `FunctionVersion` to `ALL` to include all published versions of each function in addition to the unpublished version.<br>Note:<br>The `ListFunctions` operation returns a subset of the FunctionConfiguration fields. To get the additional fields (State, StateReasonCode, StateReason, LastUpdateStatus, LastUpdateStatusReason, LastUpdateStatusReasonCode, RuntimeVersionConfig) for a function or version, use GetFunction.
- HTTP: `GET /2015-03-31/functions` (success 200)
- CLI: `aws lambda list-functions`
- boto3: `list_functions` (client `lambda`)
- IAM actions: `lambda:ListFunctions`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `Functions`
- Read-only

Request (`ListFunctionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MasterRegion` | string | query `MasterRegion` | no | length 1..50; pattern `^ALL\|(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}$` | For Lambda@Edge functions, the Amazon Web Services Region of the master function. For example, `us-east-1` filters the list of functions to include only Lambda@Edge functions replicated from a master function in US East (N. Virginia). If specified, you must set `FunctionVersion` to `ALL`. |
| `FunctionVersion` | [FunctionVersion](shapes-1.md#functionversion) | query `FunctionVersion` | no |  | Set to `ALL` to include entries for all published versions of each function. |
| `Marker` | string | query `Marker` | no |  | Specify the pagination token that's returned by a previous request to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..10000 | The maximum number of functions to return in the response. Note that `ListFunctions` returns a maximum of 50 items in each response, even if you set the number higher. |

Response (`ListFunctionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | The pagination token that's included if more results are available. |
| `Functions` | list<[FunctionConfiguration](shapes-1.md#functionconfiguration)> | body |  | A list of Lambda functions. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListFunctions`, lines 19780-19833 of the model file, verbatim): To get a list of Lambda functions

```json
          {
            "documentation": "This operation returns a list of Lambda functions.",
            "output": {
              "Functions": [
                {
                  "CodeSha256": "dBG9m8SGdmlEjw/JYXlhhvCrAv5TxvXsbL/RMr0fT/I=",
                  "CodeSize": 294,
                  "Description": "",
                  "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:helloworld",
                  "FunctionName": "helloworld",
                  "Handler": "helloworld.handler",
                  "LastModified": "2019-09-23T18:32:33.857+0000",
                  "MemorySize": 128,
                  "RevisionId": "1718e831-badf-4253-9518-d0644210af7b",
                  "Role": "arn:aws:iam::123456789012:role/service-role/MyTestFunction-role-zgur6bf4",
                  "Runtime": "nodejs10.x",
                  "Timeout": 3,
                  "TracingConfig": {
                    "Mode": "PassThrough"
                  },
                  "Version": "$LATEST"
                },
                {
                  "CodeSha256": "sU0cJ2/hOZevwV/lTxCuQqK3gDZP3i8gUoqUUVRmY6E=",
                  "CodeSize": 266,
                  "Description": "",
                  "DurableConfig": {
                    "ExecutionTimeout": 31622400,
                    "RetentionPeriodInDays": 30
                  },
                  "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
                  "FunctionName": "my-function",
                  "Handler": "index.handler",
                  "LastModified": "2019-10-01T16:47:28.490+0000",
                  "MemorySize": 256,
                  "RevisionId": "93017fc9-59cb-41dc-901b-4845ce4bf668",
                  "Role": "arn:aws:iam::123456789012:role/service-role/helloWorldPython-role-uy3l9qyq",
                  "Runtime": "nodejs10.x",
                  "Timeout": 3,
                  "TracingConfig": {
                    "Mode": "PassThrough"
                  },
                  "Version": "$LATEST",
                  "VpcConfig": {
                    "SecurityGroupIds": [],
                    "SubnetIds": [],
                    "VpcId": ""
                  }
                }
              ],
              "NextMarker": ""
            },
            "title": "To get a list of Lambda functions"
          }
```

### `ListFunctionsByCodeSigningConfig`

- List the functions that use the specified code signing configuration. You can use this method prior to deleting a code signing configuration, to verify that no functions are using it.
- HTTP: `GET /2020-04-22/code-signing-configs/{CodeSigningConfigArn}/functions` (success 200)
- CLI: `aws lambda list-functions-by-code-signing-config`
- boto3: `list_functions_by_code_signing_config` (client `lambda`)
- IAM actions: `lambda:ListFunctionsByCodeSigningConfig`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `FunctionArns`
- Read-only

Request (`ListFunctionsByCodeSigningConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CodeSigningConfigArn` | string | uri | yes | length 0..200; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:code-signing-config:csc-[a-z0-9]{17}$` | The The Amazon Resource Name (ARN) of the code signing configuration. |
| `Marker` | string | query `Marker` | no |  | Specify the pagination token that's returned by a previous request to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..10000 | Maximum number of items to return. |

Response (`ListFunctionsByCodeSigningConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | The pagination token that's included if more results are available. |
| `FunctionArns` | list<string> | body |  | The function ARNs. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception)

### `ListLayerVersions`

- Lists the versions of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). Versions that have been deleted aren't listed. Specify a [runtime identifier](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html) to list only versions that indicate that they're compatible with that runtime. Specify a compatible architecture to include only layer versions that are compatible with that architecture.
- HTTP: `GET /2018-10-31/layers/{LayerName}/versions` (success 200)
- CLI: `aws lambda list-layer-versions`
- boto3: `list_layer_versions` (client `lambda`)
- IAM actions: `lambda:ListLayerVersions`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `LayerVersions`
- Read-only

Request (`ListLayerVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CompatibleArchitecture` | [Architecture](shapes-1.md#architecture) | query `CompatibleArchitecture` | no |  | The compatible [instruction set architecture](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html). |
| `CompatibleRuntime` | [Runtime](shapes-2.md#runtime) | query `CompatibleRuntime` | no |  | A runtime identifier.<br>The following list includes deprecated runtimes. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `LayerName` | string | uri | yes | length 1..2048; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})$` | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length. |
| `Marker` | string | query `Marker` | no |  | A pagination token returned by a previous call. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..50 | The maximum number of versions to return. |

Response (`ListLayerVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | A pagination token returned when the response doesn't contain all versions. |
| `LayerVersions` | list<[LayerVersionsListItem](shapes-2.md#layerversionslistitem)> | body |  | A list of versions. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListLayerVersions`, lines 20090-20118 of the model file, verbatim): To list versions of a layer

```json
          {
            "documentation": "The following example displays information about the versions for the layer named blank-java-lib",
            "input": {
              "LayerName": "blank-java-lib"
            },
            "output": {
              "LayerVersions": [
                {
                  "CompatibleRuntimes": [
                    "java8"
                  ],
                  "CreatedDate": "2020-03-18T23:38:42.284+0000",
                  "Description": "Dependencies for the blank-java sample app.",
                  "LayerVersionArn": "arn:aws:lambda:us-east-2:123456789012:layer:blank-java-lib:7",
                  "Version": 7
                },
                {
                  "CompatibleRuntimes": [
                    "java8"
                  ],
                  "CreatedDate": "2020-03-17T07:24:21.960+0000",
                  "Description": "Dependencies for the blank-java sample app.",
                  "LayerVersionArn": "arn:aws:lambda:us-east-2:123456789012:layer:blank-java-lib:6",
                  "Version": 6
                }
              ]
            },
            "title": "To list versions of a layer"
          }
```

### `ListLayers`

- Lists [Lambda layers](https://docs.aws.amazon.com/lambda/latest/dg/invocation-layers.html) and shows information about the latest version of each. Specify a [runtime identifier](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html) to list only layers that indicate that they're compatible with that runtime. Specify a compatible architecture to include only layers that are compatible with that [instruction set architecture](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html).
- HTTP: `GET /2018-10-31/layers` (success 200)
- CLI: `aws lambda list-layers`
- boto3: `list_layers` (client `lambda`)
- IAM actions: `lambda:ListLayers`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `Layers`
- Read-only

Request (`ListLayersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CompatibleArchitecture` | [Architecture](shapes-1.md#architecture) | query `CompatibleArchitecture` | no |  | The compatible [instruction set architecture](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html). |
| `CompatibleRuntime` | [Runtime](shapes-2.md#runtime) | query `CompatibleRuntime` | no |  | A runtime identifier.<br>The following list includes deprecated runtimes. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `Marker` | string | query `Marker` | no |  | A pagination token returned by a previous call. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..50 | The maximum number of layers to return. |
| `States` | list<[LayerStateFilter](shapes-2.md#layerstatefilter)> | query `States` | no | length 1..5 | Filters the list by layer state. Use `None` to list only layers that have versions but no layer resource. If you don't specify a state, the list includes every layer, including layers that have versions but no layer resource. |

Response (`ListLayersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | A pagination token returned when the response doesn't contain all layers. |
| `Layers` | list<[LayersListItem](shapes-2.md#layerslistitem)> | body |  | A list of function layers. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListLayers`, lines 20251-20275 of the model file, verbatim): To list the layers that are compatible with your function's runtime

```json
          {
            "documentation": "The following example returns information about layers that are compatible with the Python 3.7 runtime.",
            "input": {
              "CompatibleRuntime": "python3.7"
            },
            "output": {
              "Layers": [
                {
                  "LatestMatchingVersion": {
                    "CompatibleRuntimes": [
                      "python3.6",
                      "python3.7"
                    ],
                    "CreatedDate": "2018-11-15T00:37:46.592+0000",
                    "Description": "My layer",
                    "LayerVersionArn": "arn:aws:lambda:us-east-2:123456789012:layer:my-layer:2",
                    "Version": 2
                  },
                  "LayerArn": "arn:aws:lambda:us-east-2:123456789012:layer:my-layer",
                  "LayerName": "my-layer"
                }
              ]
            },
            "title": "To list the layers that are compatible with your function's runtime"
          }
```

### `ListProvisionedConcurrencyConfigs`

- Retrieves a list of provisioned concurrency configurations for a function.
- HTTP: `GET /2019-09-30/functions/{FunctionName}/provisioned-concurrency?List=ALL` (success 200)
- CLI: `aws lambda list-provisioned-concurrency-configs`
- boto3: `list_provisioned_concurrency_configs` (client `lambda`)
- IAM actions: `lambda:ListProvisionedConcurrencyConfigs`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `ProvisionedConcurrencyConfigs`
- Read-only

Request (`ListProvisionedConcurrencyConfigsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Marker` | string | query `Marker` | no |  | Specify the pagination token that's returned by a previous request to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..50 | Specify a number to limit the number of configurations returned. |

Response (`ListProvisionedConcurrencyConfigsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProvisionedConcurrencyConfigs` | list<[ProvisionedConcurrencyConfigListItem](shapes-2.md#provisionedconcurrencyconfiglistitem)> | body |  | A list of provisioned concurrency configurations. |
| `NextMarker` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListProvisionedConcurrencyConfigs`, lines 20415-20441 of the model file, verbatim): To get a list of provisioned concurrency configurations

```json
          {
            "documentation": "The following example returns a list of provisioned concurrency configurations for a function named my-function.",
            "input": {
              "FunctionName": "my-function"
            },
            "output": {
              "ProvisionedConcurrencyConfigs": [
                {
                  "AllocatedProvisionedConcurrentExecutions": 100,
                  "AvailableProvisionedConcurrentExecutions": 100,
                  "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function:GREEN",
                  "LastModified": "2019-12-31T20:29:00+0000",
                  "RequestedProvisionedConcurrentExecutions": 100,
                  "Status": "READY"
                },
                {
                  "AllocatedProvisionedConcurrentExecutions": 100,
                  "AvailableProvisionedConcurrentExecutions": 100,
                  "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function:BLUE",
                  "LastModified": "2019-12-31T20:28:49+0000",
                  "RequestedProvisionedConcurrentExecutions": 100,
                  "Status": "READY"
                }
              ]
            },
            "title": "To get a list of provisioned concurrency configurations"
          }
```

### `ListTags`

- Returns the [tags](https://docs.aws.amazon.com/lambda/latest/dg/tagging.html) of a function, event source mapping, code signing configuration, capacity provider, network connector, customer-managed runtime, or layer. You can also view function tags with GetFunction.
- HTTP: `GET /2017-03-31/tags/{Resource}` (success 200)
- CLI: `aws lambda list-tags`
- boto3: `list_tags` (client `lambda`)
- IAM actions: `lambda:ListTags`
- Read-only

Request (`ListTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | string | uri | yes | length 1..10000; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:(function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?\|layer:([a-zA-Z0-9-_]+)\|code-signing-config:csc-[a-z0-9]{17}\|event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|(capacity-provider\|network-connector):[a-zA-Z0-9-_]{1,64})$` | The resource's Amazon Resource Name (ARN). Note: Lambda does not support tags on versions or aliases, for example function versions or function aliases. |

Response (`ListTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The resource's tags. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListTags`, lines 20567-20579 of the model file, verbatim): To retrieve the list of tags for a Lambda function

```json
          {
            "documentation": "The following example displays the tags attached to the my-function Lambda function.",
            "input": {
              "Resource": "arn:aws:lambda:us-west-2:123456789012:function:my-function"
            },
            "output": {
              "Tags": {
                "Category": "Web Tools",
                "Department": "Sales"
              }
            },
            "title": "To retrieve the list of tags for a Lambda function"
          }
```

### `ListVersionsByFunction`

- Returns a list of [versions](https://docs.aws.amazon.com/lambda/latest/dg/versioning-aliases.html) of a Lambda Event Function, with the version-specific configuration of each. Lambda returns up to 50 versions per call.
- HTTP: `GET /2015-03-31/functions/{FunctionName}/versions` (success 200)
- CLI: `aws lambda list-versions-by-function`
- boto3: `list_versions_by_function` (client `lambda`)
- IAM actions: `lambda:ListVersionsByFunction`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `Versions`
- Read-only

Request (`ListVersionsByFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Marker` | string | query `Marker` | no |  | Specify the pagination token that's returned by a previous request to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..10000 | The maximum number of versions to return. Note that `ListVersionsByFunction` returns a maximum of 50 items in each response, even if you set the number higher. |

Response (`ListVersionsByFunctionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | The pagination token that's included if more results are available. |
| `Versions` | list<[FunctionConfiguration](shapes-1.md#functionconfiguration)> | body |  | A list of Lambda function versions. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListVersionsByFunction`, lines 20668-20736 of the model file, verbatim): To list versions of a function

```json
          {
            "documentation": "The following example returns a list of versions of a function named my-function",
            "input": {
              "FunctionName": "my-function"
            },
            "output": {
              "Versions": [
                {
                  "CodeSha256": "YFgDgEKG3ugvF1+pX64gV6tu9qNuIYNUdgJm8nCxsm4=",
                  "CodeSize": 5797206,
                  "Description": "Process image objects from Amazon S3.",
                  "DurableConfig": {
                    "ExecutionTimeout": 31622400,
                    "RetentionPeriodInDays": 30
                  },
                  "Environment": {
                    "Variables": {
                      "BUCKET": "my-bucket-1xpuxmplzrlbh",
                      "PREFIX": "inbound"
                    }
                  },
                  "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
                  "FunctionName": "my-function",
                  "Handler": "index.handler",
                  "KMSKeyArn": "arn:aws:kms:us-west-2:123456789012:key/b0844d6c-xmpl-4463-97a4-d49f50839966",
                  "LastModified": "2020-04-10T19:06:32.563+0000",
                  "MemorySize": 256,
                  "RevisionId": "850ca006-2d98-4ff4-86db-8766e9d32fe9",
                  "Role": "arn:aws:iam::123456789012:role/lambda-role",
                  "Runtime": "nodejs12.x",
                  "Timeout": 15,
                  "TracingConfig": {
                    "Mode": "Active"
                  },
                  "Version": "$LATEST"
                },
                {
                  "CodeSha256": "YFgDgEKG3ugvF1+pX64gV6tu9qNuIYNUdgJm8nCxsm4=",
                  "CodeSize": 5797206,
                  "Description": "Process image objects from Amazon S3.",
                  "DurableConfig": {
                    "ExecutionTimeout": 31622400,
                    "RetentionPeriodInDays": 30
                  },
                  "Environment": {
                    "Variables": {
                      "BUCKET": "my-bucket-1xpuxmplzrlbh",
                      "PREFIX": "inbound"
                    }
                  },
                  "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
                  "FunctionName": "my-function",
                  "Handler": "index.handler",
                  "KMSKeyArn": "arn:aws:kms:us-west-2:123456789012:key/b0844d6c-xmpl-4463-97a4-d49f50839966",
                  "LastModified": "2020-04-10T19:06:32.563+0000",
                  "MemorySize": 256,
                  "RevisionId": "b75dcd81-xmpl-48a8-a75a-93ba8b5b9727",
                  "Role": "arn:aws:iam::123456789012:role/lambda-role",
                  "Runtime": "nodejs12.x",
                  "Timeout": 5,
                  "TracingConfig": {
                    "Mode": "Active"
                  },
                  "Version": "1"
                }
              ]
            },
            "title": "To list versions of a function"
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `InvokeAsync` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Mentions deprecation: output members of the operation `GetFunctionConfiguration`: the model description of `Runtime` says "The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `GetLayerVersion`: the model description of `CompatibleRuntimes` says "The following list includes deprecated runtimes. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `GetLayerVersionByArn`: the model description of `CompatibleRuntimes` says "The following list includes deprecated runtimes. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: input members of the operation `ListLayerVersions`: the model description of `CompatibleRuntime` says "The following list includes deprecated runtimes. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: input members of the operation `ListLayers`: the model description of `CompatibleRuntime` says "The following list includes deprecated runtimes. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/lambda/2015-03-31/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

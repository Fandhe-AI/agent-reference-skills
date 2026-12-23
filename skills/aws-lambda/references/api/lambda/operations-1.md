---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json
---

# AWS Lambda operations (lambda) (part 1/4)

## Signature / Usage

Operations of `lambda` (sdkId `Lambda`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AddLayerVersionPermission`

- Adds permissions to the resource-based policy of a version of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). Use this action to grant layer usage permission to other accounts. You can grant permission to a single account, all accounts in an organization, or all Amazon Web Services accounts.<br>To revoke permission, call RemoveLayerVersionPermission with the statement ID that you specified when you added it.
- HTTP: `POST /2018-10-31/layers/{LayerName}/versions/{VersionNumber}/policy` (success 201)
- CLI: `aws lambda add-layer-version-permission`
- boto3: `add_layer_version_permission` (client `lambda`)
- IAM actions: `lambda:AddLayerVersionPermission`

Request (`AddLayerVersionPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LayerName` | string | uri | yes | length 1..2048; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})$` | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length. |
| `VersionNumber` | long | uri | yes |  | The version number. |
| `StatementId` | string | body | yes | length 1..100; pattern `^([a-zA-Z0-9-_]+)$` | An identifier that distinguishes the policy from others on the same layer version. |
| `Action` | string | body | yes | length 0..22; pattern `^lambda:GetLayerVersion$` | The API action that grants access to the layer. For example, `lambda:GetLayerVersion`. |
| `Principal` | string | body | yes | length 0..10000; pattern `^\d{12}\|\*\|arn:(aws[a-zA-Z-]*):iam::\d{12}:root$` | An account ID, or `*` to grant layer usage permission to all accounts in an organization, or all Amazon Web Services accounts (if `organizationId` is not specified). For the last case, make sure that you really do want all Amazon Web Services accounts to have usage permission to this layer. |
| `OrganizationId` | string | body | no | length 0..34; pattern `^o-[a-z0-9]{10,32}$` | With the principal set to `*`, grant permission to all accounts in the specified organization. |
| `RevisionId` | string | query `RevisionId` | no |  | Only update the policy if the revision ID matches the ID specified. Use this option to avoid modifying a policy that has changed since you last read it. |

Response (`AddLayerVersionPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Statement` | string | body |  | The permission statement. |
| `RevisionId` | string | body |  | A unique identifier for the current revision of the policy. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`PolicyLengthExceededException`](shapes-2.md#policylengthexceededexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `AddLayerVersionPermission`, lines 1875-1889 of the model file, verbatim): To add permissions to a layer version

```json
          {
            "documentation": "The following example grants permission for the account 223456789012 to use version 1 of a layer named my-layer.",
            "input": {
              "Action": "lambda:GetLayerVersion",
              "LayerName": "my-layer",
              "Principal": "223456789012",
              "StatementId": "xaccount",
              "VersionNumber": 1
            },
            "output": {
              "RevisionId": "35d87451-f796-4a3f-a618-95a3671b0a0c",
              "Statement": "{\"Sid\":\"xaccount\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::223456789012:root\"},\"Action\":\"lambda:GetLayerVersion\",\"Resource\":\"arn:aws:lambda:us-east-2:123456789012:layer:my-layer:1\"}"
            },
            "title": "To add permissions to a layer version"
          }
```

### `AddPermission`

- Grants a [principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#Principal_specifying) permission to use a function. You can apply the policy at the function level, or specify a qualifier to restrict access to a single version or alias. If you use a qualifier, the invoker must use the full Amazon Resource Name (ARN) of that version or alias to invoke the function. Note: Lambda does not support adding policies to version $LATEST.<br>To grant permission to another account, specify the account ID as the `Principal`. To grant permission to an organization defined in Organizations, specify the organization ID as the `PrincipalOrgID`. For Amazon Web Services services, the principal is a domain-style identifier that the service defines, such as `s3.amazonaws.com` or `sns.amazonaws.com`. For Amazon Web Services services, you can also specify the ARN of the associated resource as the `SourceArn`. If you grant permission to a service principal without specifying the source, other accounts could potentially configure resources in their account to invoke your Lambda function.<br>This operation adds a statement to a resource-based permissions policy for the function. For more information about function policies, see [Using resource-based policies for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html).
- HTTP: `POST /2015-03-31/functions/{FunctionName}/policy` (success 201)
- CLI: `aws lambda add-permission`
- boto3: `add_permission` (client `lambda`)
- IAM actions: `lambda:AddPermission`

Request (`AddPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function, version, or alias.<br>Name formats<br>- Function name – `my-function` (name-only), `my-function:v1` (with alias).<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `StatementId` | string | body | yes | length 1..100; pattern `^([a-zA-Z0-9-_]+)$` | A statement identifier that differentiates the statement from others in the same policy. |
| `Action` | string | body | yes | length 0..10000; pattern `^(lambda:[*]\|lambda:[a-zA-Z]+\|[*])$` | The action that the principal can use on the function. For example, `lambda:InvokeFunction` or `lambda:GetFunction`. |
| `Principal` | string | body | yes | length 0..2048; pattern `^[^\s]+$` | The Amazon Web Services service, Amazon Web Services account, IAM user, or IAM role that invokes the function. If you specify a service, use `SourceArn` or `SourceAccount` to limit who can invoke the function through that service. |
| `SourceArn` | string | body | no | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | For Amazon Web Services services, the ARN of the Amazon Web Services resource that invokes the function. For example, an Amazon S3 bucket or Amazon SNS topic.<br>Note that Lambda configures the comparison using the `StringLike` operator. |
| `FunctionUrlAuthType` | [FunctionUrlAuthType](shapes-1.md#functionurlauthtype) | body | no |  | The type of authentication that your function URL uses. Set to `AWS_IAM` if you want to restrict access to authenticated users only. Set to `NONE` if you want to bypass IAM authentication to create a public endpoint. For more information, see [Control access to Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html). |
| `InvokedViaFunctionUrl` | boolean | body | no |  | Indicates whether the permission applies when the function is invoked through a function URL. |
| `SourceAccount` | string | body | no | length 0..12; pattern `^\d{12}$` | For Amazon Web Services service, the ID of the Amazon Web Services account that owns the resource. Use this together with `SourceArn` to ensure that the specified account owns the resource. It is possible for an Amazon S3 bucket to be deleted by its owner and recreated by another account. |
| `EventSourceToken` | string | body | no | length 0..256; pattern `^[a-zA-Z0-9._\-]+$` | For Alexa Smart Home functions, a token that the invoker must supply. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | Specify a version or alias to add permissions to a published version of the function. |
| `RevisionId` | string | body | no |  | Update the policy only if the revision ID matches the ID that's specified. Use this option to avoid modifying a policy that has changed since you last read it. |
| `PrincipalOrgID` | string | body | no | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | The identifier for your organization in Organizations. Use this to grant permissions to all the Amazon Web Services accounts under this organization. |

Response (`AddPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Statement` | string | body |  | The permission statement that's added to the function policy. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`PolicyLengthExceededException`](shapes-2.md#policylengthexceededexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`PublicPolicyException`](shapes-2.md#publicpolicyexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `AddPermission`, lines 2064-2078 of the model file, verbatim): To grant Amazon S3 permission to invoke a function

```json
          {
            "documentation": "The following example adds permission for Amazon S3 to invoke a Lambda function named my-function for notifications from a bucket named my-bucket-1xpuxmplzrlbh in account 123456789012.",
            "input": {
              "Action": "lambda:InvokeFunction",
              "FunctionName": "my-function",
              "Principal": "s3.amazonaws.com",
              "SourceAccount": "123456789012",
              "SourceArn": "arn:aws:s3:::my-bucket-1xpuxmplzrlbh/*",
              "StatementId": "s3"
            },
            "output": {
              "Statement": "{\"Sid\":\"s3\",\"Effect\":\"Allow\",\"Principal\":{\"Service\":\"s3.amazonaws.com\"},\"Action\":\"lambda:InvokeFunction\",\"Resource\":\"arn:aws:lambda:us-east-2:123456789012:function:my-function\",\"Condition\":{\"StringEquals\":{\"AWS:SourceAccount\":\"123456789012\"},\"ArnLike\":{\"AWS:SourceArn\":\"arn:aws:s3:::my-bucket-1xpuxmplzrlbh\"}}}"
            },
            "title": "To grant Amazon S3 permission to invoke a function"
          },
```

Example from the model (`smithy.api#examples` of `AddPermission`, lines 2079-2091 of the model file, verbatim): To grant another account permission to invoke a function

```json
          {
            "documentation": "The following example adds permission for account 223456789012 invoke a Lambda function named my-function.",
            "input": {
              "Action": "lambda:InvokeFunction",
              "FunctionName": "my-function",
              "Principal": "223456789012",
              "StatementId": "xaccount"
            },
            "output": {
              "Statement": "{\"Sid\":\"xaccount\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::223456789012:root\"},\"Action\":\"lambda:InvokeFunction\",\"Resource\":\"arn:aws:lambda:us-east-2:123456789012:function:my-function\"}"
            },
            "title": "To grant another account permission to invoke a function"
          }
```

### `CheckpointDurableExecution`

- Saves the progress of a [durable function](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) execution during runtime. This API is used by the Lambda durable functions SDK to checkpoint completed steps and schedule asynchronous operations. You typically don't need to call this API directly as the SDK handles checkpointing automatically.<br>Each checkpoint operation consumes the current checkpoint token and returns a new one for the next checkpoint. This ensures that checkpoints are applied in the correct order and prevents duplicate or out-of-order state updates.
- HTTP: `POST /2025-12-01/durable-executions/{DurableExecutionArn}/checkpoint` (success 200)
- CLI: `aws lambda checkpoint-durable-execution`
- boto3: `checkpoint_durable_execution` (client `lambda`)
- IAM actions: `lambda:CheckpointDurableExecution`
- Idempotent

Request (`CheckpointDurableExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DurableExecutionArn` | string | uri | yes | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the durable execution. |
| `CheckpointToken` | string | body | yes | length 1..2048; pattern `^[A-Za-z0-9+/]+={0,2}$` | A unique token that identifies the current checkpoint state. This token is provided by the Lambda runtime and must be used to ensure checkpoints are applied in the correct order. Each checkpoint operation consumes this token and returns a new one. |
| `Updates` | list<[OperationUpdate](shapes-2.md#operationupdate)> | body | no |  | An array of state updates to apply during this checkpoint. Each update represents a change to the execution state, such as completing a step, starting a callback, or scheduling a timer. Updates are applied atomically as part of the checkpoint operation. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | An optional idempotency token to ensure that duplicate checkpoint requests are handled correctly. If provided, Lambda uses this token to detect and handle duplicate requests within a 15-minute window. |

Response (`CheckpointDurableExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CheckpointToken` | string | body | length 1..2048; pattern `^[A-Za-z0-9+/]+={0,2}$` | A new checkpoint token to use for the next checkpoint operation. This token replaces the one provided in the request and must be used for subsequent checkpoints to maintain proper ordering. |
| `NewExecutionState` | [CheckpointUpdatedExecutionState](shapes-1.md#checkpointupdatedexecutionstate) | body |  | Updated execution state information that includes any changes that occurred since the last checkpoint, such as completed callbacks or expired timers. This allows the SDK to update its internal state during replay. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateAlias`

- Creates an [alias](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html) for a Lambda Event Function version. Use aliases to provide clients with a function identifier that you can update to invoke a different version.<br>You can also map an alias to split invocation requests between two versions. Use the `RoutingConfig` parameter to specify a second version and the percentage of invocation requests that it receives.
- HTTP: `POST /2015-03-31/functions/{FunctionName}/aliases` (success 201)
- CLI: `aws lambda create-alias`
- boto3: `create_alias` (client `lambda`)
- IAM actions: `lambda:CreateAlias`
- Idempotent

Request (`CreateAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Name` | string | body | yes | length 1..128; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_]+)$` | The name of the alias. |
| `FunctionVersion` | string | body | yes | length 1..1024; pattern `^(\$LATEST(\.PUBLISHED)?\|[0-9]+)$` | The function version that the alias invokes. |
| `Description` | string | body | no | length 0..256 | A description of the alias. |
| `RoutingConfig` | [AliasRoutingConfiguration](shapes-1.md#aliasroutingconfiguration) | body | no |  | The [routing configuration](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html#configuring-alias-routing) of the alias. |

Response (`AliasConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AliasArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the alias. |
| `Name` | string | body | length 1..128; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_]+)$` | The name of the alias. |
| `FunctionVersion` | string | body | length 1..1024; pattern `^(\$LATEST\|[0-9]+)$` | The function version that the alias invokes. |
| `Description` | string | body | length 0..256 | A description of the alias. |
| `RoutingConfig` | [AliasRoutingConfiguration](shapes-1.md#aliasroutingconfiguration) | body |  | The [routing configuration](https://docs.aws.amazon.com/lambda/latest/dg/lambda-traffic-shifting-using-aliases.html) of the alias. |
| `RevisionId` | string | body |  | A unique identifier that changes when you update the alias. |

Errors: [`AliasLimitExceededException`](shapes-1.md#aliaslimitexceededexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CreateAlias`, lines 4730-4746 of the model file, verbatim): To create an alias for a Lambda function

```json
          {
            "documentation": "The following example creates an alias named LIVE that points to version 1 of the my-function Lambda function.",
            "input": {
              "Description": "alias for live version of function",
              "FunctionName": "my-function",
              "FunctionVersion": "1",
              "Name": "LIVE"
            },
            "output": {
              "AliasArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function:LIVE",
              "Description": "alias for live version of function",
              "FunctionVersion": "1",
              "Name": "LIVE",
              "RevisionId": "873282ed-xmpl-4dc8-a069-d0c647e470c6"
            },
            "title": "To create an alias for a Lambda function"
          }
```

### `CreateCapacityProvider`

- Creates a capacity provider that manages compute resources for Lambda Event Functions
- HTTP: `POST /2025-11-30/capacity-providers` (success 202)
- CLI: `aws lambda create-capacity-provider`
- boto3: `create_capacity_provider` (client `lambda`)
- IAM actions: `lambda:CreateCapacityProvider`, `lambda:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateCapacityProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CapacityProviderName` | string | body | yes | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:capacity-provider:[a-zA-Z0-9-_]+)\|[a-zA-Z0-9-_]+$` | The name of the capacity provider. |
| `VpcConfig` | [CapacityProviderVpcConfig](shapes-1.md#capacityprovidervpcconfig) | body | yes |  | The VPC configuration for the capacity provider, including subnet IDs and security group IDs where compute instances will be launched. |
| `PermissionsConfig` | [CapacityProviderPermissionsConfig](shapes-1.md#capacityproviderpermissionsconfig) | body | yes |  | The permissions configuration that specifies the IAM role ARN used by the capacity provider to manage compute resources. |
| `InstanceRequirements` | [InstanceRequirements](shapes-1.md#instancerequirements) | body | no |  | The instance requirements that specify the compute instance characteristics, including architectures and allowed or excluded instance types. |
| `CapacityProviderScalingConfig` | [CapacityProviderScalingConfig](shapes-1.md#capacityproviderscalingconfig) | body | no |  | The scaling configuration that defines how the capacity provider scales compute instances, including maximum vCPU count and scaling policies. |
| `KmsKeyArn` | string | body | no | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*$` | The ARN of the KMS key used to encrypt data associated with the capacity provider. |
| `Tags` | map<string, string> | body | no |  | A list of tags to associate with the capacity provider. |
| `PropagateTags` | [PropagateTags](shapes-2.md#propagatetags) | body | no |  | The tag propagation configuration for the capacity provider. Specifies tags to apply to managed resources at launch. |
| `TelemetryConfig` | [CapacityProviderTelemetryConfig](shapes-1.md#capacityprovidertelemetryconfig) | body | no |  | The telemetry configuration for the capacity provider. Specifies logging settings for managed resources. |

Response (`CreateCapacityProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CapacityProvider` | [CapacityProvider](shapes-1.md#capacityprovider) | body |  | Information about the capacity provider that was created. |

Errors: [`CapacityProviderLimitExceededException`](shapes-1.md#capacityproviderlimitexceededexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateCodeSigningConfig`

- Creates a code signing configuration. A [code signing configuration](https://docs.aws.amazon.com/lambda/latest/dg/configuration-codesigning.html) defines a list of allowed signing profiles and defines the code-signing validation policy (action to be taken if deployment validation checks fail).
- HTTP: `POST /2020-04-22/code-signing-configs` (success 201)
- CLI: `aws lambda create-code-signing-config`
- boto3: `create_code_signing_config` (client `lambda`)
- IAM actions: `lambda:CreateCodeSigningConfig`, `lambda:TagResource`

Request (`CreateCodeSigningConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..256 | Descriptive name for this code signing configuration. |
| `AllowedPublishers` | [AllowedPublishers](shapes-1.md#allowedpublishers) | body | yes |  | Signing profiles for this code signing configuration. |
| `CodeSigningPolicies` | [CodeSigningPolicies](shapes-1.md#codesigningpolicies) | body | no |  | The code signing policies define the actions to take if the validation checks fail. |
| `Tags` | map<string, string> | body | no |  | A list of tags to add to the code signing configuration. |

Response (`CreateCodeSigningConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CodeSigningConfig` | [CodeSigningConfig](shapes-1.md#codesigningconfig) | body |  | The code signing configuration. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceException`](shapes-2.md#serviceexception)

### `CreateEventSourceMapping`

- Creates a mapping between an event source and an Lambda Event Function. Lambda reads items from the event source and invokes the function.<br>For details about how to configure different event sources, see the following topics.<br>- [Amazon DynamoDB Streams](https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html#services-dynamodb-eventsourcemapping)<br>- [Amazon Kinesis](https://docs.aws.amazon.com/lambda/latest/dg/with-kinesis.html#services-kinesis-eventsourcemapping)<br>- [Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#events-sqs-eventsource)<br>- [Amazon MQ and RabbitMQ](https://docs.aws.amazon.com/lambda/latest/dg/with-mq.html#services-mq-eventsourcemapping)<br>- [Amazon MSK](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html)<br>- [Apache Kafka](https://docs.aws.amazon.com/lambda/latest/dg/kafka-smaa.html)<br>- [Amazon DocumentDB](https://docs.aws.amazon.com/lambda/latest/dg/with-documentdb.html)<br>The following error handling options are available for stream sources (DynamoDB, Kinesis, Amazon MSK, and self-managed Apache Kafka):<br>- `BisectBatchOnFunctionError` – If the function returns an error, split the batch in two and retry.<br>- `MaximumRecordAgeInSeconds` – Discard records older than the specified age. The default value is infinite (-1). When set to infinite (-1), failed records are retried until the record expires<br>- `MaximumRetryAttempts` – Discard records after the specified number of retries. The default value is infinite (-1). When set to infinite (-1), failed records are retried until the record expires.<br>- `OnFailure` – Send discarded records to an Amazon SQS queue, Amazon SNS topic, Kafka topic, or Amazon S3 bucket. For more information, see [Adding a destination](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html#invocation-async-destinations).<br>The following option is available only for DynamoDB and Kinesis event sources:<br>- `ParallelizationFactor` – Process multiple batches from each shard concurrently.<br>For information about which configuration parameters apply to each event source, see the following topics.<br>- [Amazon DynamoDB Streams](https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html#services-ddb-params)<br>- [Amazon Kinesis](https://docs.aws.amazon.com/lambda/latest/dg/with-kinesis.html#services-kinesis-params)<br>- [Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#services-sqs-params)<br>- [Amazon MQ and RabbitMQ](https://docs.aws.amazon.com/lambda/latest/dg/with-mq.html#services-mq-params)<br>- [Amazon MSK](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html#services-msk-parms)<br>- [Apache Kafka](https://docs.aws.amazon.com/lambda/latest/dg/with-kafka.html#services-kafka-parms)<br>- [Amazon DocumentDB](https://docs.aws.amazon.com/lambda/latest/dg/with-documentdb.html#docdb-configuration)
- HTTP: `POST /2015-03-31/event-source-mappings` (success 202)
- CLI: `aws lambda create-event-source-mapping`
- boto3: `create_event_source_mapping` (client `lambda`)
- IAM actions: `lambda:CreateEventSourceMapping`, `lambda:TagResource`

Request (`CreateEventSourceMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EventSourceArn` | string | body | no | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) of the event source.<br>- Amazon Kinesis – The ARN of the data stream or a stream consumer.<br>- Amazon DynamoDB Streams – The ARN of the stream.<br>- Amazon Simple Queue Service – The ARN of the queue.<br>- Amazon Managed Streaming for Apache Kafka – The ARN of the cluster or the ARN of the VPC connection (for [cross-account event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html#msk-multi-vpc)).<br>- Amazon MQ – The ARN of the broker.<br>- Amazon DocumentDB – The ARN of the DocumentDB change stream. |
| `FunctionName` | string | body | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `MyFunction`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Version or Alias ARN – `arn:aws:lambda:us-west-2:123456789012:function:MyFunction:PROD`.<br>- Partial ARN – `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it's limited to 64 characters in length. |
| `Enabled` | boolean | body | no |  | When true, the event source mapping is active. When false, Lambda pauses polling and invocation.<br>Default: True |
| `BatchSize` | integer | body | no | range 1..10000 | The maximum number of records in each batch that Lambda pulls from your stream or queue and sends to your function. Lambda passes all of the records in the batch to the function in a single call, up to the payload limit for synchronous invocation (6 MB).<br>- Amazon Kinesis – Default 100. Max 10,000.<br>- Amazon DynamoDB Streams – Default 100. Max 10,000.<br>- Amazon Simple Queue Service – Default 10. For standard queues the max is 10,000. For FIFO queues, the max is 10,000 if the event source mapping uses provisioned mode. Otherwise, the max is 10.<br>- Amazon Managed Streaming for Apache Kafka – Default 100. Max 10,000.<br>- Self-managed Apache Kafka – Default 100. Max 10,000.<br>- Amazon MQ (ActiveMQ and RabbitMQ) – Default 100. Max 10,000.<br>- DocumentDB – Default 100. Max 10,000. |
| `FilterCriteria` | [FilterCriteria](shapes-1.md#filtercriteria) | body | no |  | An object that defines the filter criteria that determine whether Lambda should process an event. For more information, see [Lambda event filtering](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html). |
| `KMSKeyArn` | string | body | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that Lambda uses to encrypt your function's [filter criteria](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filtering-basics). By default, Lambda does not encrypt your filter criteria object. Specify this property to encrypt data using your own customer managed key. |
| `MetricsConfig` | [EventSourceMappingMetricsConfig](shapes-1.md#eventsourcemappingmetricsconfig) | body | no |  | The metrics configuration for your event source. For more information, see [Event source mapping metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html#event-source-mapping-metrics). |
| `LoggingConfig` | [EventSourceMappingLoggingConfig](shapes-1.md#eventsourcemappingloggingconfig) | body | no |  | (Amazon MSK, and self-managed Apache Kafka only) The logging configuration for your event source. For more information, see [Event source mapping logging](https://docs.aws.amazon.com/lambda/latest/dg/esm-logging.html). |
| `ScalingConfig` | [ScalingConfig](shapes-2.md#scalingconfig) | body | no |  | (Amazon SQS only) The scaling configuration for the event source. For more information, see [Configuring maximum concurrency for Amazon SQS event sources](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#events-sqs-max-concurrency). |
| `MaximumBatchingWindowInSeconds` | integer | body | no | range 0..300 | The maximum amount of time, in seconds, that Lambda spends gathering records before invoking the function. You can configure `MaximumBatchingWindowInSeconds` to any value from 0 seconds to 300 seconds in increments of seconds.<br>For Kinesis, DynamoDB, and Amazon SQS event sources, the default batching window is 0 seconds. For Amazon MSK, Self-managed Apache Kafka, Amazon MQ, and DocumentDB event sources, the default batching window is 500 ms. Note that because you can only change `MaximumBatchingWindowInSeconds` in increments of seconds, you cannot revert back to the 500 ms default batching window after you have changed it. To restore the default batching window, you must create a new event source mapping.<br>Related setting: For Kinesis, DynamoDB, and Amazon SQS event sources, when you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1.<br>For Amazon SQS FIFO queues, you can set a batching window greater than 0 seconds only if the event source mapping uses provisioned mode.<br>Not supported for Kafka event source mappings when `ConsumptionMode` is `Queue`. |
| `ParallelizationFactor` | integer | body | no | range 1..10 | (Kinesis and DynamoDB Streams only) The number of batches to process from each shard concurrently. |
| `StartingPosition` | [EventSourcePosition](shapes-1.md#eventsourceposition) | body | no |  | The position in a stream from which to start reading. Required for Amazon Kinesis and Amazon DynamoDB Stream event sources. `AT_TIMESTAMP` is supported only for Amazon Kinesis streams, Amazon DocumentDB, Amazon MSK, and self-managed Apache Kafka.<br>Not supported for Kafka event source mappings when `ConsumptionMode` is `Queue`. |
| `StartingPositionTimestamp` | timestamp | body | no |  | With `StartingPosition` set to `AT_TIMESTAMP`, the time from which to start reading. `StartingPositionTimestamp` cannot be in the future.<br>Not supported for Kafka event source mappings when `ConsumptionMode` is `Queue`. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | body | no |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) A configuration object that specifies the destination of an event after Lambda processes it. |
| `MaximumRecordAgeInSeconds` | integer | body | no | range -1..604800 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records older than the specified age. The default value is infinite (-1). |
| `BisectBatchOnFunctionError` | boolean | body | no |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) If the function returns an error, split the batch in two and retry. |
| `MaximumRetryAttempts` | integer | body | no | range -1..10000 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records after the specified number of retries. The default value is infinite (-1). When set to infinite (-1), failed records are retried until the record expires.<br>For Kafka event source mappings with `ConsumptionMode` set to `Queue`, the value -1 (infinite retries) is not supported and the default is 0 (no retries). Lambda releases failed records back to the broker, which redelivers them up to the share group's `group.share.delivery.count.limit`. |
| `Tags` | map<string, string> | body | no |  | A list of tags to apply to the event source mapping. |
| `TumblingWindowInSeconds` | integer | body | no | range 0..900 | (Kinesis and DynamoDB Streams only) The duration in seconds of a processing window for DynamoDB and Kinesis Streams event sources. A value of 0 seconds indicates no tumbling window. |
| `Topics` | list<string> | body | no | length 1..1 | The name of the Kafka topic. |
| `Queues` | list<string> | body | no | length 1..1 | (MQ) The name of the Amazon MQ broker destination queue to consume. |
| `SourceAccessConfigurations` | list<[SourceAccessConfiguration](shapes-2.md#sourceaccessconfiguration)> | body | no | length 0..23 | An array of authentication protocols or VPC components required to secure your event source. |
| `SelfManagedEventSource` | [SelfManagedEventSource](shapes-2.md#selfmanagedeventsource) | body | no |  | The self-managed Apache Kafka cluster to receive records from. |
| `FunctionResponseTypes` | list<[FunctionResponseType](shapes-1.md#functionresponsetype)> | body | no | length 0..1 | (Kinesis, DynamoDB Streams, Amazon MSK, self-managed Apache Kafka, and Amazon SQS) A list of current response type enums applied to the event source mapping. |
| `AmazonManagedKafkaEventSourceConfig` | [AmazonManagedKafkaEventSourceConfig](shapes-1.md#amazonmanagedkafkaeventsourceconfig) | body | no |  | Specific configuration settings for an Amazon Managed Streaming for Apache Kafka (Amazon MSK) event source. |
| `SelfManagedKafkaEventSourceConfig` | [SelfManagedKafkaEventSourceConfig](shapes-2.md#selfmanagedkafkaeventsourceconfig) | body | no |  | Specific configuration settings for a self-managed Apache Kafka event source. |
| `DocumentDBEventSourceConfig` | [DocumentDBEventSourceConfig](shapes-1.md#documentdbeventsourceconfig) | body | no |  | Specific configuration settings for a DocumentDB event source. |
| `ProvisionedPollerConfig` | [ProvisionedPollerConfig](shapes-2.md#provisionedpollerconfig) | body | no |  | (Amazon SQS, Amazon MSK, and self-managed Apache Kafka only) The provisioned mode configuration for the event source. For more information, see [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-provisioned-mode). |

Response (`EventSourceMappingConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UUID` | string | body | length 36..36 | The identifier of the event source mapping. |
| `StartingPosition` | [EventSourcePosition](shapes-1.md#eventsourceposition) | body |  | The position in a stream from which to start reading. Required for Amazon Kinesis and Amazon DynamoDB Stream event sources. `AT_TIMESTAMP` is supported only for Amazon Kinesis streams, Amazon DocumentDB, Amazon MSK, and self-managed Apache Kafka. |
| `StartingPositionTimestamp` | timestamp | body |  | With `StartingPosition` set to `AT_TIMESTAMP`, the time from which to start reading. `StartingPositionTimestamp` cannot be in the future. |
| `BatchSize` | integer | body | range 1..10000 | The maximum number of records in each batch that Lambda pulls from your stream or queue and sends to your function. Lambda passes all of the records in the batch to the function in a single call, up to the payload limit for synchronous invocation (6 MB).<br>Default value: Varies by service. For Amazon SQS, the default is 10. For all other services, the default is 100.<br>Related setting: When you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1. |
| `MaximumBatchingWindowInSeconds` | integer | body | range 0..300 | The maximum amount of time, in seconds, that Lambda spends gathering records before invoking the function. You can configure `MaximumBatchingWindowInSeconds` to any value from 0 seconds to 300 seconds in increments of seconds.<br>For streams and Amazon SQS event sources, the default batching window is 0 seconds. For Amazon MSK, Self-managed Apache Kafka, Amazon MQ, and DocumentDB event sources, the default batching window is 500 ms. Note that because you can only change `MaximumBatchingWindowInSeconds` in increments of seconds, you cannot revert back to the 500 ms default batching window after you have changed it. To restore the default batching window, you must create a new event source mapping.<br>Related setting: For streams and Amazon SQS event sources, when you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1.<br>For Amazon SQS FIFO queues, you can set a batching window greater than 0 seconds only if the event source mapping uses provisioned mode. |
| `ParallelizationFactor` | integer | body | range 1..10 | (Kinesis and DynamoDB Streams only) The number of batches to process concurrently from each shard. The default value is 1. |
| `EventSourceArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) of the event source. |
| `FilterCriteria` | [FilterCriteria](shapes-1.md#filtercriteria) | body |  | An object that defines the filter criteria that determine whether Lambda should process an event. For more information, see [Lambda event filtering](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html).<br>If filter criteria is encrypted, this field shows up as `null` in the response of ListEventSourceMapping API calls. You can view this field in plaintext in the response of GetEventSourceMapping and DeleteEventSourceMapping calls if you have `kms:Decrypt` permissions for the correct KMS key. |
| `FilterCriteriaError` | [FilterCriteriaError](shapes-1.md#filtercriteriaerror) | body |  | An object that contains details about an error related to filter criteria encryption. |
| `KMSKeyArn` | string | body | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that Lambda uses to encrypt your function's [filter criteria](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filtering-basics). |
| `MetricsConfig` | [EventSourceMappingMetricsConfig](shapes-1.md#eventsourcemappingmetricsconfig) | body |  | The metrics configuration for your event source. For more information, see [Event source mapping metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html#event-source-mapping-metrics). |
| `LoggingConfig` | [EventSourceMappingLoggingConfig](shapes-1.md#eventsourcemappingloggingconfig) | body |  | (Amazon MSK, and self-managed Apache Kafka only) The logging configuration for your event source. For more information, see [Event source mapping logging](https://docs.aws.amazon.com/lambda/latest/dg/esm-logging.html). |
| `ScalingConfig` | [ScalingConfig](shapes-2.md#scalingconfig) | body |  | (Amazon SQS only) The scaling configuration for the event source. For more information, see [Configuring maximum concurrency for Amazon SQS event sources](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#events-sqs-max-concurrency). |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The ARN of the Lambda function. |
| `LastModified` | timestamp | body |  | The date that the event source mapping was last updated or that its state changed. |
| `LastProcessingResult` | string | body |  | The result of the event source mapping's last processing attempt. |
| `State` | string | body |  | The state of the event source mapping. It can be one of the following: `Creating`, `Enabling`, `Enabled`, `Disabling`, `Disabled`, `Updating`, or `Deleting`. |
| `StateTransitionReason` | string | body |  | Indicates whether a user or Lambda made the last change to the event source mapping. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | body |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) A configuration object that specifies the destination of an event after Lambda processes it. |
| `Topics` | list<string> | body | length 1..1 | The name of the Kafka topic. |
| `Queues` | list<string> | body | length 1..1 | (Amazon MQ) The name of the Amazon MQ broker destination queue to consume. |
| `SourceAccessConfigurations` | list<[SourceAccessConfiguration](shapes-2.md#sourceaccessconfiguration)> | body | length 0..23 | An array of the authentication protocol, VPC components, or virtual host to secure and define your event source. |
| `SelfManagedEventSource` | [SelfManagedEventSource](shapes-2.md#selfmanagedeventsource) | body |  | The self-managed Apache Kafka cluster for your event source. |
| `MaximumRecordAgeInSeconds` | integer | body | range -1..604800 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records older than the specified age. The default value is -1, which sets the maximum age to infinite. When the value is set to infinite, Lambda never discards old records.<br>Note:<br>The minimum valid value for maximum record age is 60s. Although values less than 60 and greater than -1 fall within the parameter's absolute range, they are not allowed |
| `BisectBatchOnFunctionError` | boolean | body |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) If the function returns an error, split the batch in two and retry. The default value is false. |
| `MaximumRetryAttempts` | integer | body | range -1..10000 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records after the specified number of retries. The default value is -1, which sets the maximum number of retries to infinite. When MaximumRetryAttempts is infinite, Lambda retries failed records until the record expires in the event source. |
| `TumblingWindowInSeconds` | integer | body | range 0..900 | (Kinesis and DynamoDB Streams only) The duration in seconds of a processing window for DynamoDB and Kinesis Streams event sources. A value of 0 seconds indicates no tumbling window. |
| `FunctionResponseTypes` | list<[FunctionResponseType](shapes-1.md#functionresponsetype)> | body | length 0..1 | (Kinesis, DynamoDB Streams, Amazon MSK, self-managed Apache Kafka, and Amazon SQS) A list of current response type enums applied to the event source mapping. |
| `AmazonManagedKafkaEventSourceConfig` | [AmazonManagedKafkaEventSourceConfig](shapes-1.md#amazonmanagedkafkaeventsourceconfig) | body |  | Specific configuration settings for an Amazon Managed Streaming for Apache Kafka (Amazon MSK) event source. |
| `SelfManagedKafkaEventSourceConfig` | [SelfManagedKafkaEventSourceConfig](shapes-2.md#selfmanagedkafkaeventsourceconfig) | body |  | Specific configuration settings for a self-managed Apache Kafka event source. |
| `DocumentDBEventSourceConfig` | [DocumentDBEventSourceConfig](shapes-1.md#documentdbeventsourceconfig) | body |  | Specific configuration settings for a DocumentDB event source. |
| `EventSourceMappingArn` | string | body | length 85..120; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The Amazon Resource Name (ARN) of the event source mapping. |
| `ProvisionedPollerConfig` | [ProvisionedPollerConfig](shapes-2.md#provisionedpollerconfig) | body |  | (Amazon SQS, Amazon MSK, and self-managed Apache Kafka only) The provisioned mode configuration for the event source. For more information, see [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-provisioned-mode). |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CreateEventSourceMapping`, lines 5145-5162 of the model file, verbatim): To create a mapping between an event source and an AWS Lambda function

```json
          {
            "documentation": "The following example creates a mapping between an SQS queue and the my-function Lambda function.",
            "input": {
              "BatchSize": 5,
              "EventSourceArn": "arn:aws:sqs:us-west-2:123456789012:my-queue",
              "FunctionName": "my-function"
            },
            "output": {
              "BatchSize": 5,
              "EventSourceArn": "arn:aws:sqs:us-west-2:123456789012:my-queue",
              "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
              "LastModified": 1569284520.333,
              "State": "Creating",
              "StateTransitionReason": "USER_INITIATED",
              "UUID": "a1b2c3d4-5678-90ab-cdef-11111EXAMPLE"
            },
            "title": "To create a mapping between an event source and an AWS Lambda function"
          }
```

### `CreateFunction`

- Creates a Lambda Event Function. To create a function, you need a [deployment package](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-package.html) and an [execution role](https://docs.aws.amazon.com/lambda/latest/dg/intro-permission-model.html#lambda-intro-execution-role). The deployment package is a .zip file archive or container image that contains your function code. The execution role grants the function permission to use Amazon Web Services services, such as Amazon CloudWatch Logs for log streaming and X-Ray for request tracing.<br>If the deployment package is a [container image](https://docs.aws.amazon.com/lambda/latest/dg/lambda-images.html), then you set the package type to `Image`. For a container image, the code property must include the URI of a container image in the Amazon ECR registry. You do not need to specify the handler and runtime properties.<br>If the deployment package is a [.zip file archive](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-package.html#gettingstarted-package-zip), then you set the package type to `Zip`. For a .zip file archive, the code property specifies the location of the .zip file. You must also specify the handler and runtime properties. The code in the deployment package must be compatible with the target instruction set architecture of the function (`x86-64` or `arm64`). If you do not specify the architecture, then the default value is `x86-64`.<br>When you create a function, Lambda provisions an instance of the function and its supporting resources. If your function connects to a VPC, this process can take a minute or so. During this time, you can't invoke or modify the function. The `State`, `StateReason`, and `StateReasonCode` fields in the response from GetFunctionConfiguration indicate when the function is ready to invoke. For more information, see [Lambda function states](https://docs.aws.amazon.com/lambda/latest/dg/functions-states.html).<br>A function has an unpublished version, and can have published versions and aliases. The unpublished version changes when you update your function's code and configuration. A published version is a snapshot of your function code and configuration that can't be changed. An alias is a named resource that maps to a version, and can be changed to map to a different version. Use the `Publish` parameter to create version `1` of your function from its initial configuration.<br>The other parameters let you configure version-specific and function-level settings. You can modify version-specific settings later with UpdateFunctionConfiguration. Function-level settings apply to both the unpublished and published versions of the function, and include tags (TagResource) and per-function concurrency limits (PutFunctionConcurrency).<br>You can use code signing if your deployment package is a .zip file archive. To enable code signing for this function, specify the ARN of a code-signing configuration. When a user attempts to deploy a code package with UpdateFunctionCode, Lambda checks that the code package has a valid signature from a trusted publisher. The code-signing configuration includes set of signing profiles, which define the trusted publishers for this function.<br>If another Amazon Web Services account or an Amazon Web Services service invokes your function, use AddPermission to grant permission by creating a resource-based Identity and Access Management (IAM) policy. You can grant permissions at the function level, on a version, or on an alias.<br>To invoke your function directly, use Invoke. To invoke your function in response to events in other Amazon Web Services services, create an event source mapping (CreateEventSourceMapping), or configure a function trigger in the other service. For more information, see [Invoking Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-invocation.html).
- HTTP: `POST /2015-03-31/functions` (success 201)
- CLI: `aws lambda create-function`
- boto3: `create_function` (client `lambda`)
- IAM actions: `lambda:AssociateRuntimeAlias`, `lambda:AssociateRuntimeVersion`, `lambda:CreateFunction`, `lambda:GetLayerVersion`, `lambda:PassCapacityProvider`, `lambda:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | body | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Runtime` | [Runtime](shapes-2.md#runtime) | body | no |  | The identifier of the function's [runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html). Runtime is required if the deployment package is a .zip file archive. Specifying a runtime results in an error if you're deploying a function using a container image.<br>The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `Role` | string | body | yes | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the function's execution role. |
| `Handler` | string | body | no | length 0..128; pattern `^[^\s]+$` | The name of the method within your code that Lambda calls to run your function. Handler is required if the deployment package is a .zip file archive. The format includes the file name. It can also include namespaces and other qualifiers, depending on the runtime. For more information, see [Lambda programming model](https://docs.aws.amazon.com/lambda/latest/dg/foundation-progmodel.html). |
| `Code` | [FunctionCode](shapes-1.md#functioncode) | body | yes |  | The code for the function. |
| `Description` | string | body | no | length 0..256 | A description of the function. |
| `Timeout` | integer | body | no | range 1..5400 | The amount of time (in seconds) that Lambda allows a function to run before stopping it. The default is 3 seconds, and the maximum allowed value is 1,800 seconds. For functions using Lambda Managed Instances, asynchronous invocations and event source mapping invocations (except Amazon MQ and Amazon DocumentDB) support a maximum allowed value of 5,400 seconds (90 minutes). For more information, see [Lambda execution environment](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-context.html). |
| `MemorySize` | integer | body | no | range 128..32768 | The amount of [memory available to the function](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html#configuration-memory-console) at runtime. Increasing the function memory also increases its CPU allocation. The default value is 128 MB. The value can be any multiple of 1 MB. |
| `Publish` | boolean | body | no | model default `false` | Set to true to publish the first version of the function during creation. |
| `PublishTo` | [FunctionVersionLatestPublished](shapes-1.md#functionversionlatestpublished) | body | no |  | Specifies where to publish the function version or configuration. |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | body | no |  | For network connectivity to Amazon Web Services resources in a VPC, specify a list of security groups and subnets in the VPC. When you connect a function to a VPC, it can access resources and the internet only through that VPC. For more information, see [Configuring a Lambda function to access resources in a VPC](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html). |
| `PackageType` | [PackageType](shapes-2.md#packagetype) | body | no |  | The type of deployment package. Set to `Image` for container image and set to `Zip` for .zip file archive. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | body | no |  | A dead-letter queue configuration that specifies the queue or topic where Lambda sends asynchronous events when they fail processing. For more information, see [Dead-letter queues](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html#invocation-dlq). |
| `Environment` | [Environment](shapes-1.md#environment) | body | no |  | Environment variables that are accessible from function code during execution. |
| `KMSKeyArn` | string | body | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that's used to encrypt the following resources:<br>- The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#configuration-envvars-encryption).<br>- The function's [Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-security.html) snapshots.<br>- When used with `SourceKMSKeyArn`, the unzipped version of the .zip deployment package that's used for function invocations. For more information, see [Specifying a customer managed key for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/encrypt-zip-package.html#enable-zip-custom-encryption).<br>- The optimized version of the container image that's used for function invocations. Note that this is not the same key that's used to protect your container image in the Amazon Elastic Container Registry (Amazon ECR). For more information, see [Function lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html#images-lifecycle).<br>If you don't provide a customer managed key, Lambda uses an [Amazon Web Services owned key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-cmk) or an [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk). |
| `TracingConfig` | [TracingConfig](shapes-2.md#tracingconfig) | body | no |  | Set `Mode` to `Active` to sample and trace a subset of incoming requests with [X-Ray](https://docs.aws.amazon.com/lambda/latest/dg/services-xray.html). |
| `Tags` | map<string, string> | body | no |  | A list of [tags](https://docs.aws.amazon.com/lambda/latest/dg/tagging.html) to apply to the function. |
| `Layers` | list<string> | body | no |  | A list of [function layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) to add to the function's execution environment. Specify each layer by its ARN, including the version. |
| `FileSystemConfigs` | list<[FileSystemConfig](shapes-1.md#filesystemconfig)> | body | no | length 0..1 | Connection settings for an Amazon EFS file system or an Amazon S3 Files file system. |
| `CodeSigningConfigArn` | string | body | no | length 0..200; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:code-signing-config:csc-[a-z0-9]{17}$` | To enable code signing for this function, specify the ARN of a code-signing configuration. A code-signing configuration includes a set of signing profiles, which define the trusted publishers for this function. |
| `ImageConfig` | [ImageConfig](shapes-1.md#imageconfig) | body | no |  | Container image [configuration values](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html#images-parms) that override the values in the container image Dockerfile. |
| `Architectures` | list<[Architecture](shapes-1.md#architecture)> | body | no | length 1..1 | The instruction set architecture that the function supports. Enter a string array with one of the valid values (arm64 or x86_64). The default value is `x86_64`. |
| `EphemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | body | no |  | The size of the function's `/tmp` directory in MB. The default value is 512, but can be any whole number between 512 and 10,240 MB. For functions that use `AcceleratorConfig`, the maximum is 32,768 MB. For more information, see [Configuring ephemeral storage (console)](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html#configuration-ephemeral-storage). |
| `SnapStart` | [SnapStart](shapes-2.md#snapstart) | body | no |  | The function's [SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html) setting. |
| `LoggingConfig` | [LoggingConfig](shapes-2.md#loggingconfig) | body | no |  | The function's Amazon CloudWatch Logs configuration settings. |
| `TenancyConfig` | [TenancyConfig](shapes-2.md#tenancyconfig) | body | no |  | Configuration for multi-tenant applications that use Lambda functions. Defines tenant isolation settings and resource allocations. Required for functions supporting multiple tenants. |
| `CapacityProviderConfig` | [CapacityProviderConfig](shapes-1.md#capacityproviderconfig) | body | no |  | Configuration for the capacity provider that manages compute resources for Lambda functions. |
| `DurableConfig` | [DurableConfig](shapes-1.md#durableconfig) | body | no |  | Configuration settings for durable functions. Enables creating functions with durability that can remember their state and continue execution even after interruptions. |
| `RuntimeConfig` | [FunctionRuntimeConfig](shapes-1.md#functionruntimeconfig) | body | no |  | The customer-managed runtime configuration for your function. Specifies the customer-managed runtime and the runtime alias that your function uses. |
| `AcceleratorConfig` | [AcceleratorConfig](shapes-1.md#acceleratorconfig) | body | no |  | The accelerator resource settings for a Lambda execution environment, including the amount of accelerator memory to allocate. To use an accelerator, the function must also have a capacity provider configuration (`CapacityProviderConfig`) for Lambda Managed Instances. |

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

Errors: [`CodeSigningConfigNotFoundException`](shapes-1.md#codesigningconfignotfoundexception), [`CodeStorageExceededException`](shapes-1.md#codestorageexceededexception), [`CodeVerificationFailedException`](shapes-1.md#codeverificationfailedexception), [`FunctionVersionsPerCapacityProviderLimitExceededException`](shapes-1.md#functionversionspercapacityproviderlimitexceededexception), [`InvalidCodeSignatureException`](shapes-1.md#invalidcodesignatureexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CreateFunction`, lines 5507-5572 of the model file, verbatim): To create a function

```json
          {
            "documentation": "The following example creates a function with a deployment package in Amazon S3 and enables X-Ray tracing and environment variable encryption.",
            "input": {
              "Code": {
                "S3Bucket": "my-bucket-1xpuxmplzrlbh",
                "S3Key": "function.zip"
              },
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
              "FunctionName": "my-function",
              "Handler": "index.handler",
              "KMSKeyArn": "arn:aws:kms:us-west-2:123456789012:key/b0844d6c-xmpl-4463-97a4-d49f50839966",
              "MemorySize": 256,
              "Publish": true,
              "Role": "arn:aws:iam::123456789012:role/lambda-role",
              "Runtime": "nodejs12.x",
              "Tags": {
                "DEPARTMENT": "Assets"
              },
              "Timeout": 15,
              "TracingConfig": {
                "Mode": "Active"
              }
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
              "Version": "1"
            },
            "title": "To create a function"
          }
```

### `CreateFunctionUrlConfig`

- Creates a Lambda function URL with the specified configuration parameters. A function URL is a dedicated HTTP(S) endpoint that you can use to invoke your function.
- HTTP: `POST /2021-10-31/functions/{FunctionName}/url` (success 201)
- CLI: `aws lambda create-function-url-config`
- boto3: `create_function_url_config` (client `lambda`)
- IAM actions: `lambda:CreateFunctionUrlConfig`

Request (`CreateFunctionUrlConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]{1,64})(:((?!\d+$)[0-9a-zA-Z-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^((?!^\d+$)^[0-9a-zA-Z-_]+$)$` | The alias name. |
| `AuthType` | [FunctionUrlAuthType](shapes-1.md#functionurlauthtype) | body | yes |  | The type of authentication that your function URL uses. Set to `AWS_IAM` if you want to restrict access to authenticated users only. Set to `NONE` if you want to bypass IAM authentication to create a public endpoint. For more information, see [Control access to Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html). |
| `Cors` | [Cors](shapes-1.md#cors) | body | no |  | The [cross-origin resource sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) settings for your function URL. |
| `InvokeMode` | [InvokeMode](shapes-2.md#invokemode) | body | no |  | Use one of the following options:<br>- `BUFFERED` – This is the default option. Lambda invokes your function using the `Invoke` API operation. Invocation results are available when the payload is complete. The maximum payload size is 6 MB.<br>- `RESPONSE_STREAM` – Your function streams payload results as they become available. Lambda invokes your function using the `InvokeWithResponseStream` API operation. The maximum response payload size is 200 MB. |

Response (`CreateFunctionUrlConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionUrl` | string | body | length 40..100 | The HTTP URL endpoint for your function. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of your function. |
| `AuthType` | [FunctionUrlAuthType](shapes-1.md#functionurlauthtype) | body |  | The type of authentication that your function URL uses. Set to `AWS_IAM` if you want to restrict access to authenticated users only. Set to `NONE` if you want to bypass IAM authentication to create a public endpoint. For more information, see [Control access to Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html). |
| `Cors` | [Cors](shapes-1.md#cors) | body |  | The [cross-origin resource sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) settings for your function URL. |
| `CreationTime` | string | body | length 0..100; pattern `^.*$` | When the function URL was created, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `InvokeMode` | [InvokeMode](shapes-2.md#invokemode) | body |  | Use one of the following options:<br>- `BUFFERED` – This is the default option. Lambda invokes your function using the `Invoke` API operation. Invocation results are available when the payload is complete. The maximum payload size is 6 MB.<br>- `RESPONSE_STREAM` – Your function streams payload results as they become available. Lambda invokes your function using the `InvokeWithResponseStream` API operation. The maximum response payload size is 200 MB. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteAlias`

- Deletes a Lambda Event Function [alias](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html).
- HTTP: `DELETE /2015-03-31/functions/{FunctionName}/aliases/{Name}` (success 204)
- CLI: `aws lambda delete-alias`
- boto3: `delete_alias` (client `lambda`)
- IAM actions: `lambda:DeleteAlias`
- Idempotent

Request (`DeleteAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Name` | string | uri | yes | length 1..128; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_]+)$` | The name of the alias. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteAlias`, lines 6321-6328 of the model file, verbatim): To delete a Lambda function alias

```json
          {
            "documentation": "The following example deletes an alias named BLUE from a function named my-function",
            "input": {
              "FunctionName": "my-function",
              "Name": "BLUE"
            },
            "title": "To delete a Lambda function alias"
          }
```

### `DeleteCapacityProvider`

- Deletes a capacity provider. You cannot delete a capacity provider that is currently being used by Lambda functions.
- HTTP: `DELETE /2025-11-30/capacity-providers/{CapacityProviderName}` (success 202)
- CLI: `aws lambda delete-capacity-provider`
- boto3: `delete_capacity_provider` (client `lambda`)
- IAM actions: `lambda:DeleteCapacityProvider`
- Idempotent

Request (`DeleteCapacityProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CapacityProviderName` | string | uri | yes | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:capacity-provider:[a-zA-Z0-9-_]+)\|[a-zA-Z0-9-_]+$` | The name of the capacity provider to delete. |

Response (`DeleteCapacityProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CapacityProvider` | [CapacityProvider](shapes-1.md#capacityprovider) | body |  | Information about the deleted capacity provider. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteCodeSigningConfig`

- Deletes the code signing configuration. You can delete the code signing configuration only if no function is using it.
- HTTP: `DELETE /2020-04-22/code-signing-configs/{CodeSigningConfigArn}` (success 204)
- CLI: `aws lambda delete-code-signing-config`
- boto3: `delete_code_signing_config` (client `lambda`)
- IAM actions: `lambda:DeleteCodeSigningConfig`
- Idempotent

Request (`DeleteCodeSigningConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CodeSigningConfigArn` | string | uri | yes | length 0..200; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:code-signing-config:csc-[a-z0-9]{17}$` | The The Amazon Resource Name (ARN) of the code signing configuration. |

Response (`DeleteCodeSigningConfigResponse`):

(no members)

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception)

### `DeleteDurableExecution`

- Deletes a completed Lambda [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) and its data. The execution must be in a terminal state (`SUCCEEDED`, `FAILED`, `STOPPED`, or `TIMED_OUT`). Otherwise, this operation returns a `ResourceConflictException`.<br>The execution has `DELETING` status until the deletion finishes. For more information, see [Deleting durable executions](https://docs.aws.amazon.com/lambda/latest/dg/durable-delete.html).
- HTTP: `DELETE /2025-12-01/durable-executions/{DurableExecutionArn}` (success 202)
- CLI: `aws lambda delete-durable-execution`
- boto3: `delete_durable_execution` (client `lambda`)
- IAM actions: `lambda:DeleteDurableExecution`
- Idempotent

Request (`DeleteDurableExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DurableExecutionArn` | string | uri | yes | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the durable execution. |

Response (`DeleteDurableExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeletionRequestTimestamp` | timestamp | body |  | The timestamp when Lambda accepted the deletion request (ISO 8601 format). |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteEventSourceMapping`

- Deletes an [event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/intro-invocation-modes.html). You can get the identifier of a mapping from the output of ListEventSourceMappings.<br>When you delete an event source mapping, it enters a `Deleting` state and might not be completely deleted for several seconds.
- HTTP: `DELETE /2015-03-31/event-source-mappings/{UUID}` (success 202)
- CLI: `aws lambda delete-event-source-mapping`
- boto3: `delete_event_source_mapping` (client `lambda`)
- IAM actions: `lambda:DeleteEventSourceMapping`
- Idempotent

Request (`DeleteEventSourceMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UUID` | string | uri | yes | length 36..36 | The identifier of the event source mapping. |

Response (`EventSourceMappingConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UUID` | string | body | length 36..36 | The identifier of the event source mapping. |
| `StartingPosition` | [EventSourcePosition](shapes-1.md#eventsourceposition) | body |  | The position in a stream from which to start reading. Required for Amazon Kinesis and Amazon DynamoDB Stream event sources. `AT_TIMESTAMP` is supported only for Amazon Kinesis streams, Amazon DocumentDB, Amazon MSK, and self-managed Apache Kafka. |
| `StartingPositionTimestamp` | timestamp | body |  | With `StartingPosition` set to `AT_TIMESTAMP`, the time from which to start reading. `StartingPositionTimestamp` cannot be in the future. |
| `BatchSize` | integer | body | range 1..10000 | The maximum number of records in each batch that Lambda pulls from your stream or queue and sends to your function. Lambda passes all of the records in the batch to the function in a single call, up to the payload limit for synchronous invocation (6 MB).<br>Default value: Varies by service. For Amazon SQS, the default is 10. For all other services, the default is 100.<br>Related setting: When you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1. |
| `MaximumBatchingWindowInSeconds` | integer | body | range 0..300 | The maximum amount of time, in seconds, that Lambda spends gathering records before invoking the function. You can configure `MaximumBatchingWindowInSeconds` to any value from 0 seconds to 300 seconds in increments of seconds.<br>For streams and Amazon SQS event sources, the default batching window is 0 seconds. For Amazon MSK, Self-managed Apache Kafka, Amazon MQ, and DocumentDB event sources, the default batching window is 500 ms. Note that because you can only change `MaximumBatchingWindowInSeconds` in increments of seconds, you cannot revert back to the 500 ms default batching window after you have changed it. To restore the default batching window, you must create a new event source mapping.<br>Related setting: For streams and Amazon SQS event sources, when you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1.<br>For Amazon SQS FIFO queues, you can set a batching window greater than 0 seconds only if the event source mapping uses provisioned mode. |
| `ParallelizationFactor` | integer | body | range 1..10 | (Kinesis and DynamoDB Streams only) The number of batches to process concurrently from each shard. The default value is 1. |
| `EventSourceArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) of the event source. |
| `FilterCriteria` | [FilterCriteria](shapes-1.md#filtercriteria) | body |  | An object that defines the filter criteria that determine whether Lambda should process an event. For more information, see [Lambda event filtering](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html).<br>If filter criteria is encrypted, this field shows up as `null` in the response of ListEventSourceMapping API calls. You can view this field in plaintext in the response of GetEventSourceMapping and DeleteEventSourceMapping calls if you have `kms:Decrypt` permissions for the correct KMS key. |
| `FilterCriteriaError` | [FilterCriteriaError](shapes-1.md#filtercriteriaerror) | body |  | An object that contains details about an error related to filter criteria encryption. |
| `KMSKeyArn` | string | body | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that Lambda uses to encrypt your function's [filter criteria](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filtering-basics). |
| `MetricsConfig` | [EventSourceMappingMetricsConfig](shapes-1.md#eventsourcemappingmetricsconfig) | body |  | The metrics configuration for your event source. For more information, see [Event source mapping metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html#event-source-mapping-metrics). |
| `LoggingConfig` | [EventSourceMappingLoggingConfig](shapes-1.md#eventsourcemappingloggingconfig) | body |  | (Amazon MSK, and self-managed Apache Kafka only) The logging configuration for your event source. For more information, see [Event source mapping logging](https://docs.aws.amazon.com/lambda/latest/dg/esm-logging.html). |
| `ScalingConfig` | [ScalingConfig](shapes-2.md#scalingconfig) | body |  | (Amazon SQS only) The scaling configuration for the event source. For more information, see [Configuring maximum concurrency for Amazon SQS event sources](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#events-sqs-max-concurrency). |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The ARN of the Lambda function. |
| `LastModified` | timestamp | body |  | The date that the event source mapping was last updated or that its state changed. |
| `LastProcessingResult` | string | body |  | The result of the event source mapping's last processing attempt. |
| `State` | string | body |  | The state of the event source mapping. It can be one of the following: `Creating`, `Enabling`, `Enabled`, `Disabling`, `Disabled`, `Updating`, or `Deleting`. |
| `StateTransitionReason` | string | body |  | Indicates whether a user or Lambda made the last change to the event source mapping. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | body |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) A configuration object that specifies the destination of an event after Lambda processes it. |
| `Topics` | list<string> | body | length 1..1 | The name of the Kafka topic. |
| `Queues` | list<string> | body | length 1..1 | (Amazon MQ) The name of the Amazon MQ broker destination queue to consume. |
| `SourceAccessConfigurations` | list<[SourceAccessConfiguration](shapes-2.md#sourceaccessconfiguration)> | body | length 0..23 | An array of the authentication protocol, VPC components, or virtual host to secure and define your event source. |
| `SelfManagedEventSource` | [SelfManagedEventSource](shapes-2.md#selfmanagedeventsource) | body |  | The self-managed Apache Kafka cluster for your event source. |
| `MaximumRecordAgeInSeconds` | integer | body | range -1..604800 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records older than the specified age. The default value is -1, which sets the maximum age to infinite. When the value is set to infinite, Lambda never discards old records.<br>Note:<br>The minimum valid value for maximum record age is 60s. Although values less than 60 and greater than -1 fall within the parameter's absolute range, they are not allowed |
| `BisectBatchOnFunctionError` | boolean | body |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) If the function returns an error, split the batch in two and retry. The default value is false. |
| `MaximumRetryAttempts` | integer | body | range -1..10000 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records after the specified number of retries. The default value is -1, which sets the maximum number of retries to infinite. When MaximumRetryAttempts is infinite, Lambda retries failed records until the record expires in the event source. |
| `TumblingWindowInSeconds` | integer | body | range 0..900 | (Kinesis and DynamoDB Streams only) The duration in seconds of a processing window for DynamoDB and Kinesis Streams event sources. A value of 0 seconds indicates no tumbling window. |
| `FunctionResponseTypes` | list<[FunctionResponseType](shapes-1.md#functionresponsetype)> | body | length 0..1 | (Kinesis, DynamoDB Streams, Amazon MSK, self-managed Apache Kafka, and Amazon SQS) A list of current response type enums applied to the event source mapping. |
| `AmazonManagedKafkaEventSourceConfig` | [AmazonManagedKafkaEventSourceConfig](shapes-1.md#amazonmanagedkafkaeventsourceconfig) | body |  | Specific configuration settings for an Amazon Managed Streaming for Apache Kafka (Amazon MSK) event source. |
| `SelfManagedKafkaEventSourceConfig` | [SelfManagedKafkaEventSourceConfig](shapes-2.md#selfmanagedkafkaeventsourceconfig) | body |  | Specific configuration settings for a self-managed Apache Kafka event source. |
| `DocumentDBEventSourceConfig` | [DocumentDBEventSourceConfig](shapes-1.md#documentdbeventsourceconfig) | body |  | Specific configuration settings for a DocumentDB event source. |
| `EventSourceMappingArn` | string | body | length 85..120; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The Amazon Resource Name (ARN) of the event source mapping. |
| `ProvisionedPollerConfig` | [ProvisionedPollerConfig](shapes-2.md#provisionedpollerconfig) | body |  | (Amazon SQS, Amazon MSK, and self-managed Apache Kafka only) The provisioned mode configuration for the event source. For more information, see [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-provisioned-mode). |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteEventSourceMapping`, lines 6674-6689 of the model file, verbatim): To delete a Lambda function event source mapping

```json
          {
            "documentation": "The following example deletes an event source mapping. To get a mapping's UUID, use ListEventSourceMappings.",
            "input": {
              "UUID": "14e0db71-xmpl-4eb5-b481-8945cf9d10c2"
            },
            "output": {
              "BatchSize": 5,
              "EventSourceArn": "arn:aws:sqs:us-west-2:123456789012:my-queue",
              "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function",
              "LastModified": "2016-11-21T19:49:20.006Z",
              "State": "Enabled",
              "StateTransitionReason": "USER_INITIATED",
              "UUID": "14e0db71-xmpl-4eb5-b481-8945cf9d10c2"
            },
            "title": "To delete a Lambda function event source mapping"
          }
```

### `DeleteFunction`

- Deletes a Lambda Event Function. To delete a specific function version, use the `Qualifier` parameter. Otherwise, all versions and aliases are deleted. This doesn't require the user to have explicit permissions for DeleteAlias.<br>Note:<br>A deleted Lambda function cannot be recovered. Ensure that you specify the correct function name and version before deleting.<br>To delete Lambda event source mappings that invoke a function, use DeleteEventSourceMapping. For Amazon Web Services services and resources that invoke your function directly, delete the trigger in the service where you originally configured it.
- HTTP: `DELETE /2015-03-31/functions/{FunctionName}`
- CLI: `aws lambda delete-function`
- boto3: `delete_function` (client `lambda`)
- IAM actions: `lambda:DeleteFunction`
- Idempotent

Request (`DeleteFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function or version.<br>Name formats<br>- Function name – `my-function` (name-only), `my-function:1` (with version).<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | Specify a version to delete. You can't delete a version that an alias references. |

Response (`DeleteFunctionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StatusCode` | integer | status code | model default `0` | The HTTP status code returned by the operation. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteFunction`, lines 6761-6768 of the model file, verbatim): To delete a version of a Lambda function

```json
          {
            "documentation": "The following example deletes version 1 of a Lambda function named my-function.",
            "input": {
              "FunctionName": "my-function",
              "Qualifier": "1"
            },
            "title": "To delete a version of a Lambda function"
          }
```

### `DeleteFunctionCodeSigningConfig`

- Removes the code signing configuration from the function.
- HTTP: `DELETE /2020-06-30/functions/{FunctionName}/code-signing-config` (success 204)
- CLI: `aws lambda delete-function-code-signing-config`
- boto3: `delete_function_code_signing_config` (client `lambda`)
- IAM actions: `lambda:DeleteFunctionCodeSigningConfig`

Request (`DeleteFunctionCodeSigningConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |

Response: none

Errors: [`CodeSigningConfigNotFoundException`](shapes-1.md#codesigningconfignotfoundexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteFunctionConcurrency`

- Removes a concurrent execution limit from a Lambda Event Function.
- HTTP: `DELETE /2017-10-31/functions/{FunctionName}/concurrency` (success 204)
- CLI: `aws lambda delete-function-concurrency`
- boto3: `delete_function_concurrency` (client `lambda`)
- IAM actions: `lambda:DeleteFunctionConcurrency`

Request (`DeleteFunctionConcurrencyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteFunctionConcurrency`, lines 6888-6894 of the model file, verbatim): To remove the reserved concurrent execution limit from a function

```json
          {
            "documentation": "The following example deletes the reserved concurrent execution limit from a function named my-function.",
            "input": {
              "FunctionName": "my-function"
            },
            "title": "To remove the reserved concurrent execution limit from a function"
          }
```

### `DeleteFunctionEventInvokeConfig`

- Deletes the configuration for asynchronous invocation for a function, version, or alias.<br>To configure options for asynchronous invocation, use PutFunctionEventInvokeConfig.
- HTTP: `DELETE /2019-09-25/functions/{FunctionName}/event-invoke-config` (success 204)
- CLI: `aws lambda delete-function-event-invoke-config`
- boto3: `delete_function_event_invoke_config` (client `lambda`)
- IAM actions: `lambda:DeleteFunctionEventInvokeConfig`

Request (`DeleteFunctionEventInvokeConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function, version, or alias.<br>Name formats<br>- Function name - `my-function` (name-only), `my-function:v1` (with alias).<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN - `123456789012:function:my-function`.<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | A version number or alias name. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteFunctionEventInvokeConfig`, lines 6965-6972 of the model file, verbatim): To delete an asynchronous invocation configuration

```json
          {
            "documentation": "The following example deletes the asynchronous invocation configuration for the GREEN alias of a function named my-function.",
            "input": {
              "FunctionName": "my-function",
              "Qualifier": "GREEN"
            },
            "title": "To delete an asynchronous invocation configuration"
          }
```

### `DeleteFunctionUrlConfig`

- Deletes a Lambda function URL. When you delete a function URL, you can't recover it. Creating a new function URL results in a different URL address.
- HTTP: `DELETE /2021-10-31/functions/{FunctionName}/url` (success 204)
- CLI: `aws lambda delete-function-url-config`
- boto3: `delete_function_url_config` (client `lambda`)
- IAM actions: `lambda:DeleteFunctionUrlConfig`

Request (`DeleteFunctionUrlConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]{1,64})(:((?!\d+$)[0-9a-zA-Z-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^((?!^\d+$)^[0-9a-zA-Z-_]+$)$` | The alias name. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteLayerVersion`

- Deletes a version of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). Deleted versions can no longer be viewed or added to functions. To avoid breaking functions, a copy of the version remains in Lambda until no functions refer to it.
- HTTP: `DELETE /2018-10-31/layers/{LayerName}/versions/{VersionNumber}` (success 204)
- CLI: `aws lambda delete-layer-version`
- boto3: `delete_layer_version` (client `lambda`)
- IAM actions: `lambda:DeleteLayerVersion`
- Idempotent

Request (`DeleteLayerVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LayerName` | string | uri | yes | length 1..2048; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})$` | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length. |
| `VersionNumber` | long | uri | yes |  | The version number. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteLayerVersion`, lines 7311-7318 of the model file, verbatim): To delete a version of a Lambda layer

```json
          {
            "documentation": "The following example deletes version 2 of a layer named my-layer.",
            "input": {
              "LayerName": "my-layer",
              "VersionNumber": 2
            },
            "title": "To delete a version of a Lambda layer"
          }
```

### `DeleteProvisionedConcurrencyConfig`

- Deletes the provisioned concurrency configuration for a function.
- HTTP: `DELETE /2019-09-30/functions/{FunctionName}/provisioned-concurrency` (success 204)
- CLI: `aws lambda delete-provisioned-concurrency-config`
- boto3: `delete_provisioned_concurrency_config` (client `lambda`)
- IAM actions: `lambda:DeleteProvisionedConcurrencyConfig`
- Idempotent

Request (`DeleteProvisionedConcurrencyConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | yes | length 1..128; pattern `^(\|[a-zA-Z0-9$_-]+)$` | The version number or alias name. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteProvisionedConcurrencyConfig`, lines 7403-7410 of the model file, verbatim): To delete a provisioned concurrency configuration

```json
          {
            "documentation": "The following example deletes the provisioned concurrency configuration for the GREEN alias of a function named my-function.",
            "input": {
              "FunctionName": "my-function",
              "Qualifier": "GREEN"
            },
            "title": "To delete a provisioned concurrency configuration"
          }
```

### `DeleteResourcePolicy`

- Deletes a [resource-based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) from a Lambda resource.
- HTTP: `DELETE /2026-07-09/resource-policy/{ResourceArn}` (success 204)
- CLI: `aws lambda delete-resource-policy`
- boto3: `delete_resource_policy` (client `lambda`)
- IAM actions: `lambda:DeleteResourcePolicy`, `lambda:RemovePermission`
- Idempotent

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..512; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:(function:[a-zA-Z0-9-_]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_])+)?\|runtime/[a-zA-Z0-9-_./]+)$` | The Amazon Resource Name (ARN) of the Lambda resource you want to delete the policy from. You can use a qualified or an unqualified ARN. The value must be a complete ARN, and the operation does not accept wildcard characters. |
| `RevisionId` | string | query `RevisionId` | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The revision ID that the existing policy must match for the deletion to proceed. If the revision ID doesn't match, the operation fails with a `PreconditionFailedException` error. To retrieve the current revision ID, use the GetResourcePolicy operation. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetAccountSettings`

- Retrieves details about your account's [limits](https://docs.aws.amazon.com/lambda/latest/dg/limits.html) and usage in an Amazon Web Services Region.
- HTTP: `GET /2016-08-19/account-settings` (success 200)
- CLI: `aws lambda get-account-settings`
- boto3: `get_account_settings` (client `lambda`)
- IAM actions: `lambda:GetAccountSettings`
- Read-only

Request (`GetAccountSettingsRequest`):

(no members)

Response (`GetAccountSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountLimit` | [AccountLimit](shapes-1.md#accountlimit) | body |  | Limits that are related to concurrency and code storage. |
| `AccountUsage` | [AccountUsage](shapes-1.md#accountusage) | body |  | The number of functions and amount of storage in use. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetAccountSettings`, lines 11955-11971 of the model file, verbatim): To get account settings

```json
          {
            "documentation": "This operation takes no parameters and returns details about storage and concurrency quotas in the current Region.",
            "output": {
              "AccountLimit": {
                "CodeSizeUnzipped": 262144000,
                "CodeSizeZipped": 52428800,
                "ConcurrentExecutions": 1000,
                "TotalCodeSize": 80530636800,
                "UnreservedConcurrentExecutions": 1000
              },
              "AccountUsage": {
                "FunctionCount": 4,
                "TotalCodeSize": 9426
              }
            },
            "title": "To get account settings"
          }
```

### `GetAlias`

- Returns details about a Lambda Event Function [alias](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html).
- HTTP: `GET /2015-03-31/functions/{FunctionName}/aliases/{Name}` (success 200)
- CLI: `aws lambda get-alias`
- boto3: `get_alias` (client `lambda`)
- IAM actions: `lambda:GetAlias`
- Read-only

Request (`GetAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Name` | string | uri | yes | length 1..128; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_]+)$` | The name of the alias. |

Response (`AliasConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AliasArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the alias. |
| `Name` | string | body | length 1..128; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_]+)$` | The name of the alias. |
| `FunctionVersion` | string | body | length 1..1024; pattern `^(\$LATEST\|[0-9]+)$` | The function version that the alias invokes. |
| `Description` | string | body | length 0..256 | A description of the alias. |
| `RoutingConfig` | [AliasRoutingConfiguration](shapes-1.md#aliasroutingconfiguration) | body |  | The [routing configuration](https://docs.aws.amazon.com/lambda/latest/dg/lambda-traffic-shifting-using-aliases.html) of the alias. |
| `RevisionId` | string | body |  | A unique identifier that changes when you update the alias. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetAlias`, lines 12057-12071 of the model file, verbatim): To get a Lambda function alias

```json
          {
            "documentation": "The following example returns details about an alias named BLUE for a function named my-function",
            "input": {
              "FunctionName": "my-function",
              "Name": "BLUE"
            },
            "output": {
              "AliasArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function:BLUE",
              "Description": "Production environment BLUE.",
              "FunctionVersion": "3",
              "Name": "BLUE",
              "RevisionId": "594f41fb-xmpl-4c20-95c7-6ca5f2a92c93"
            },
            "title": "To get a Lambda function alias"
          }
```

### `GetCapacityProvider`

- Retrieves information about a specific capacity provider, including its configuration, state, and associated resources.
- HTTP: `GET /2025-11-30/capacity-providers/{CapacityProviderName}` (success 200)
- CLI: `aws lambda get-capacity-provider`
- boto3: `get_capacity_provider` (client `lambda`)
- IAM actions: `lambda:GetCapacityProvider`
- Read-only

Request (`GetCapacityProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CapacityProviderName` | string | uri | yes | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:capacity-provider:[a-zA-Z0-9-_]+)\|[a-zA-Z0-9-_]+$` | The name of the capacity provider to retrieve. |

Response (`GetCapacityProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CapacityProvider` | [CapacityProvider](shapes-1.md#capacityprovider) | body |  | Information about the capacity provider, including its configuration and current state. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetCodeSigningConfig`

- Returns information about the specified code signing configuration.
- HTTP: `GET /2020-04-22/code-signing-configs/{CodeSigningConfigArn}` (success 200)
- CLI: `aws lambda get-code-signing-config`
- boto3: `get_code_signing_config` (client `lambda`)
- IAM actions: `lambda:GetCodeSigningConfig`
- Read-only

Request (`GetCodeSigningConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CodeSigningConfigArn` | string | uri | yes | length 0..200; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:code-signing-config:csc-[a-z0-9]{17}$` | The The Amazon Resource Name (ARN) of the code signing configuration. |

Response (`GetCodeSigningConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CodeSigningConfig` | [CodeSigningConfig](shapes-1.md#codesigningconfig) | body |  | The code signing configuration |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception)

### `GetDurableExecution`

- Retrieves detailed information about a specific [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html), including its current status, input payload, result or error information, and execution metadata such as start time and usage statistics.
- HTTP: `GET /2025-12-01/durable-executions/{DurableExecutionArn}` (success 200)
- CLI: `aws lambda get-durable-execution`
- boto3: `get_durable_execution` (client `lambda`)
- IAM actions: `lambda:GetDurableExecution`
- Read-only

Request (`GetDurableExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DurableExecutionArn` | string | uri | yes | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the durable execution. |
| `IncludeExecutionData` | boolean | query `IncludeExecutionData` | no | model default `true` | Specifies whether to include execution data such as input payload, result, and error information in the response. Set to `false` for a more compact response that includes only execution metadata. The default value is set to `true`. |

Response (`GetDurableExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DurableExecutionArn` | string | body | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the durable execution. |
| `DurableExecutionName` | string | body | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The name of the durable execution. This is either the name you provided when invoking the function, or a system-generated unique identifier if no name was provided. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the Lambda function that was invoked to start this durable execution. |
| `InputPayload` | string | body | length 0..6291456; sensitive | The JSON input payload that you provided when you started the durable execution. Asynchronous invocations support up to 1 MB, and synchronous invocations support up to 6 MB. |
| `Result` | string | body | length 0..6291456; sensitive | The JSON result returned by the durable execution if it completed successfully. This field is only present when the execution status is `SUCCEEDED`. Asynchronous invocations support up to 1 MB, and synchronous invocations support up to 6 MB. |
| `Error` | [ErrorObject](shapes-1.md#errorobject) | body |  | Error information if the durable execution failed. This field is only present when the execution status is `FAILED`, `TIMED_OUT`, or `STOPPED`. The combined size of all error fields is limited to 1 MB. |
| `StartTimestamp` | timestamp | body |  | The date and time when the durable execution started, in Unix timestamp format. |
| `Status` | [ExecutionStatus](shapes-1.md#executionstatus) | body |  | The durable execution has one of the following statuses:<br>- `RUNNING` – The execution is running or waiting for pending operations to complete.<br>- `PAUSING` – The execution is waiting for an in-progress invocation to reach its next checkpoint before it pauses.<br>- `PAUSED` – The execution is paused, and Lambda doesn't invoke your function.<br>- `SUCCEEDED` – The execution completed successfully.<br>- `FAILED` – The execution completed with an error.<br>- `TIMED_OUT` – The execution exceeded its execution timeout.<br>- `STOPPED` – A `StopDurableExecution` request stopped the execution.<br>- `DELETING` – A `DeleteDurableExecution` request is deleting the execution and its data. |
| `EndTimestamp` | timestamp | body |  | The date and time when the durable execution ended, in Unix timestamp format. This field is only present if the execution has completed (status is `SUCCEEDED`, `FAILED`, `TIMED_OUT`, or `STOPPED`). |
| `Version` | string | body | length 1..1024; pattern `^(\$LATEST(\.PUBLISHED)?\|[0-9]+)$` | The version of the Lambda function that was invoked for this durable execution. This ensures that all replays during the execution use the same function version. |
| `TraceHeader` | [TraceHeader](shapes-2.md#traceheader) | body |  | The trace headers associated with the durable execution. |
| `ExecutionDataIncluded` | boolean | body |  | Indicates whether execution data is included in this response. Returns `false` when `IncludeExecutionData` is set to `false` in the request. |
| `DurableConfig` | [DurableConfig](shapes-1.md#durableconfig) | body |  | Configuration settings for the durable execution, including execution timeout, retention period for execution history, and an optional ARN of the Key Management Service (KMS) customer managed key that is used to encrypt your durable execution's payload data, including input, output, and error payloads. |
| `PauseDetails` | [PauseDetails](shapes-2.md#pausedetails) | body |  | The details of the pause, including when you requested it and whether it pauses the execution timeout. This field is only present when the execution status is `PAUSING` or `PAUSED`. |
| `ExpectedExecutionTimeoutTimestamp` | timestamp | body |  | The date and time when the durable execution will time out, in Unix timestamp format. This value includes any extension from time the execution spent paused. While the execution is paused with its execution timeout paused, this value is 366 days after the start time. This field isn't present for completed executions. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetDurableExecutionHistory`

- Retrieves the execution history for a [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html), showing all the steps, callbacks, and events that occurred during the execution. This provides a detailed audit trail of the execution's progress over time.<br>The history is available while the execution is running and for a retention period after it completes (1-90 days, default 30 days). You can control whether to include execution data such as step results and callback payloads.
- HTTP: `GET /2025-12-01/durable-executions/{DurableExecutionArn}/history` (success 200)
- CLI: `aws lambda get-durable-execution-history`
- boto3: `get_durable_execution_history` (client `lambda`)
- IAM actions: `lambda:GetDurableExecutionHistory`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `Events`
- Read-only

Request (`GetDurableExecutionHistoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DurableExecutionArn` | string | uri | yes | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the durable execution. |
| `IncludeExecutionData` | boolean | query `IncludeExecutionData` | no |  | Specifies whether to include execution data such as step results and callback payloads in the history events. Set to `true` to include data, or `false` to exclude it for a more compact response. The default is `true`. |
| `MaxItems` | integer | query `MaxItems` | no | range 0..1000; model default `0` | The maximum number of history events to return per call. You can use `Marker` to retrieve additional pages of results. The default is 100 and the maximum allowed is 1000. A value of 0 uses the default. |
| `Marker` | string | query `Marker` | no |  | If `NextMarker` was returned from a previous request, use this value to retrieve the next page of results. Each pagination token expires after 24 hours. |
| `ReverseOrder` | boolean | query `ReverseOrder` | no |  | When set to `true`, returns the history events in reverse chronological order (newest first). By default, events are returned in chronological order (oldest first). |

Response (`GetDurableExecutionHistoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Events` | list<[Event](shapes-1.md#event)> | body |  | An array of execution history events, ordered chronologically unless `ReverseOrder` is set to `true`. Each event represents a significant occurrence during the execution, such as step completion or callback resolution. |
| `NextMarker` | string | body |  | If present, indicates that more history events are available. Use this value as the `Marker` parameter in a subsequent request to retrieve the next page of results. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetDurableExecutionState`

- Retrieves the current execution state required for the replay process during [durable function](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) execution. This API is used by the Lambda durable functions SDK to get state information needed for replay. You typically don't need to call this API directly as the SDK handles state management automatically.<br>The response contains operations ordered by start sequence number in ascending order. Completed operations with children don't include child operation details since they don't need to be replayed.
- HTTP: `GET /2025-12-01/durable-executions/{DurableExecutionArn}/state` (success 200)
- CLI: `aws lambda get-durable-execution-state`
- boto3: `get_durable_execution_state` (client `lambda`)
- IAM actions: `lambda:GetDurableExecutionState`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `Operations`
- Read-only

Request (`GetDurableExecutionStateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DurableExecutionArn` | string | uri | yes | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the durable execution. |
| `CheckpointToken` | string | query `CheckpointToken` | yes | length 1..2048; pattern `^[A-Za-z0-9+/]+={0,2}$` | A checkpoint token that identifies the current state of the execution. This token is provided by the Lambda runtime and ensures that state retrieval is consistent with the current execution context. |
| `Marker` | string | query `Marker` | no |  | If `NextMarker` was returned from a previous request, use this value to retrieve the next page of operations. Each pagination token expires after 24 hours. |
| `MaxItems` | integer | query `MaxItems` | no | range 0..1000; model default `0` | The maximum number of operations to return per call. You can use `Marker` to retrieve additional pages of results. The default is 100 and the maximum allowed is 1000. A value of 0 uses the default. |

Response (`GetDurableExecutionStateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Operations` | list<[Operation](shapes-2.md#operation)> | body |  | An array of operations that represent the current state of the durable execution. Operations are ordered by their start sequence number in ascending order and include information needed for replay processing. |
| `NextMarker` | string | body |  | If present, indicates that more operations are available. Use this value as the `Marker` parameter in a subsequent request to retrieve the next page of results. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetEventSourceMapping`

- Returns details about an event source mapping. You can get the identifier of a mapping from the output of ListEventSourceMappings.
- HTTP: `GET /2015-03-31/event-source-mappings/{UUID}` (success 200)
- CLI: `aws lambda get-event-source-mapping`
- boto3: `get_event_source_mapping` (client `lambda`)
- IAM actions: `lambda:GetEventSourceMapping`
- Read-only

Request (`GetEventSourceMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UUID` | string | uri | yes | length 36..36 | The identifier of the event source mapping. |

Response (`EventSourceMappingConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UUID` | string | body | length 36..36 | The identifier of the event source mapping. |
| `StartingPosition` | [EventSourcePosition](shapes-1.md#eventsourceposition) | body |  | The position in a stream from which to start reading. Required for Amazon Kinesis and Amazon DynamoDB Stream event sources. `AT_TIMESTAMP` is supported only for Amazon Kinesis streams, Amazon DocumentDB, Amazon MSK, and self-managed Apache Kafka. |
| `StartingPositionTimestamp` | timestamp | body |  | With `StartingPosition` set to `AT_TIMESTAMP`, the time from which to start reading. `StartingPositionTimestamp` cannot be in the future. |
| `BatchSize` | integer | body | range 1..10000 | The maximum number of records in each batch that Lambda pulls from your stream or queue and sends to your function. Lambda passes all of the records in the batch to the function in a single call, up to the payload limit for synchronous invocation (6 MB).<br>Default value: Varies by service. For Amazon SQS, the default is 10. For all other services, the default is 100.<br>Related setting: When you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1. |
| `MaximumBatchingWindowInSeconds` | integer | body | range 0..300 | The maximum amount of time, in seconds, that Lambda spends gathering records before invoking the function. You can configure `MaximumBatchingWindowInSeconds` to any value from 0 seconds to 300 seconds in increments of seconds.<br>For streams and Amazon SQS event sources, the default batching window is 0 seconds. For Amazon MSK, Self-managed Apache Kafka, Amazon MQ, and DocumentDB event sources, the default batching window is 500 ms. Note that because you can only change `MaximumBatchingWindowInSeconds` in increments of seconds, you cannot revert back to the 500 ms default batching window after you have changed it. To restore the default batching window, you must create a new event source mapping.<br>Related setting: For streams and Amazon SQS event sources, when you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1.<br>For Amazon SQS FIFO queues, you can set a batching window greater than 0 seconds only if the event source mapping uses provisioned mode. |
| `ParallelizationFactor` | integer | body | range 1..10 | (Kinesis and DynamoDB Streams only) The number of batches to process concurrently from each shard. The default value is 1. |
| `EventSourceArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) of the event source. |
| `FilterCriteria` | [FilterCriteria](shapes-1.md#filtercriteria) | body |  | An object that defines the filter criteria that determine whether Lambda should process an event. For more information, see [Lambda event filtering](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html).<br>If filter criteria is encrypted, this field shows up as `null` in the response of ListEventSourceMapping API calls. You can view this field in plaintext in the response of GetEventSourceMapping and DeleteEventSourceMapping calls if you have `kms:Decrypt` permissions for the correct KMS key. |
| `FilterCriteriaError` | [FilterCriteriaError](shapes-1.md#filtercriteriaerror) | body |  | An object that contains details about an error related to filter criteria encryption. |
| `KMSKeyArn` | string | body | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that Lambda uses to encrypt your function's [filter criteria](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filtering-basics). |
| `MetricsConfig` | [EventSourceMappingMetricsConfig](shapes-1.md#eventsourcemappingmetricsconfig) | body |  | The metrics configuration for your event source. For more information, see [Event source mapping metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html#event-source-mapping-metrics). |
| `LoggingConfig` | [EventSourceMappingLoggingConfig](shapes-1.md#eventsourcemappingloggingconfig) | body |  | (Amazon MSK, and self-managed Apache Kafka only) The logging configuration for your event source. For more information, see [Event source mapping logging](https://docs.aws.amazon.com/lambda/latest/dg/esm-logging.html). |
| `ScalingConfig` | [ScalingConfig](shapes-2.md#scalingconfig) | body |  | (Amazon SQS only) The scaling configuration for the event source. For more information, see [Configuring maximum concurrency for Amazon SQS event sources](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#events-sqs-max-concurrency). |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The ARN of the Lambda function. |
| `LastModified` | timestamp | body |  | The date that the event source mapping was last updated or that its state changed. |
| `LastProcessingResult` | string | body |  | The result of the event source mapping's last processing attempt. |
| `State` | string | body |  | The state of the event source mapping. It can be one of the following: `Creating`, `Enabling`, `Enabled`, `Disabling`, `Disabled`, `Updating`, or `Deleting`. |
| `StateTransitionReason` | string | body |  | Indicates whether a user or Lambda made the last change to the event source mapping. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | body |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) A configuration object that specifies the destination of an event after Lambda processes it. |
| `Topics` | list<string> | body | length 1..1 | The name of the Kafka topic. |
| `Queues` | list<string> | body | length 1..1 | (Amazon MQ) The name of the Amazon MQ broker destination queue to consume. |
| `SourceAccessConfigurations` | list<[SourceAccessConfiguration](shapes-2.md#sourceaccessconfiguration)> | body | length 0..23 | An array of the authentication protocol, VPC components, or virtual host to secure and define your event source. |
| `SelfManagedEventSource` | [SelfManagedEventSource](shapes-2.md#selfmanagedeventsource) | body |  | The self-managed Apache Kafka cluster for your event source. |
| `MaximumRecordAgeInSeconds` | integer | body | range -1..604800 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records older than the specified age. The default value is -1, which sets the maximum age to infinite. When the value is set to infinite, Lambda never discards old records.<br>Note:<br>The minimum valid value for maximum record age is 60s. Although values less than 60 and greater than -1 fall within the parameter's absolute range, they are not allowed |
| `BisectBatchOnFunctionError` | boolean | body |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) If the function returns an error, split the batch in two and retry. The default value is false. |
| `MaximumRetryAttempts` | integer | body | range -1..10000 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records after the specified number of retries. The default value is -1, which sets the maximum number of retries to infinite. When MaximumRetryAttempts is infinite, Lambda retries failed records until the record expires in the event source. |
| `TumblingWindowInSeconds` | integer | body | range 0..900 | (Kinesis and DynamoDB Streams only) The duration in seconds of a processing window for DynamoDB and Kinesis Streams event sources. A value of 0 seconds indicates no tumbling window. |
| `FunctionResponseTypes` | list<[FunctionResponseType](shapes-1.md#functionresponsetype)> | body | length 0..1 | (Kinesis, DynamoDB Streams, Amazon MSK, self-managed Apache Kafka, and Amazon SQS) A list of current response type enums applied to the event source mapping. |
| `AmazonManagedKafkaEventSourceConfig` | [AmazonManagedKafkaEventSourceConfig](shapes-1.md#amazonmanagedkafkaeventsourceconfig) | body |  | Specific configuration settings for an Amazon Managed Streaming for Apache Kafka (Amazon MSK) event source. |
| `SelfManagedKafkaEventSourceConfig` | [SelfManagedKafkaEventSourceConfig](shapes-2.md#selfmanagedkafkaeventsourceconfig) | body |  | Specific configuration settings for a self-managed Apache Kafka event source. |
| `DocumentDBEventSourceConfig` | [DocumentDBEventSourceConfig](shapes-1.md#documentdbeventsourceconfig) | body |  | Specific configuration settings for a DocumentDB event source. |
| `EventSourceMappingArn` | string | body | length 85..120; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The Amazon Resource Name (ARN) of the event source mapping. |
| `ProvisionedPollerConfig` | [ProvisionedPollerConfig](shapes-2.md#provisionedpollerconfig) | body |  | (Amazon SQS, Amazon MSK, and self-managed Apache Kafka only) The provisioned mode configuration for the event source. For more information, see [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-provisioned-mode). |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetEventSourceMapping`, lines 13022-13042 of the model file, verbatim): To get a Lambda function's event source mapping

```json
          {
            "documentation": "The following example returns details about an event source mapping. To get a mapping's UUID, use ListEventSourceMappings.",
            "input": {
              "UUID": "14e0db71-xmpl-4eb5-b481-8945cf9d10c2"
            },
            "output": {
              "BatchSize": 500,
              "BisectBatchOnFunctionError": false,
              "DestinationConfig": {},
              "EventSourceArn": "arn:aws:sqs:us-east-2:123456789012:mySQSqueue",
              "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:myFunction",
              "LastModified": "2016-11-21T19:49:20.006Z",
              "LastProcessingResult": "No records processed",
              "MaximumRecordAgeInSeconds": 604800,
              "MaximumRetryAttempts": 10000,
              "State": "Creating",
              "StateTransitionReason": "User action",
              "UUID": "14e0db71-xmpl-4eb5-b481-8945cf9d10c2"
            },
            "title": "To get a Lambda function's event source mapping"
          }
```

### `GetFunction`

- Returns information about a Lambda Event Function or function version, with a link to download the deployment package that's valid for 10 minutes. If you specify a function version, only details that are specific to that version are returned.
- HTTP: `GET /2015-03-31/functions/{FunctionName}` (success 200)
- CLI: `aws lambda get-function`
- boto3: `get_function` (client `lambda`)
- IAM actions: `lambda:GetFunction`, `lambda:ListTags`
- Read-only

Request (`GetFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function, version, or alias.<br>Name formats<br>- Function name – `my-function` (name-only), `my-function:v1` (with alias).<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | Specify a version or alias to get details about a published version of the function. |

Response (`GetFunctionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Configuration` | [FunctionConfiguration](shapes-1.md#functionconfiguration) | body |  | The configuration of the function or version. |
| `Code` | [FunctionCodeLocation](shapes-1.md#functioncodelocation) | body |  | The deployment package of the function or version. |
| `Tags` | map<string, string> | body |  | The function's [tags](https://docs.aws.amazon.com/lambda/latest/dg/tagging.html). Lambda returns tag data only if you have explicit allow permissions for [lambda:ListTags](https://docs.aws.amazon.com/lambda/latest/api/API_ListTags.html). |
| `TagsError` | [TagsError](shapes-2.md#tagserror) | body |  | An object that contains details about an error related to retrieving tags. |
| `Concurrency` | [Concurrency](shapes-1.md#concurrency) | body |  | The function's [reserved concurrency](https://docs.aws.amazon.com/lambda/latest/dg/concurrent-executions.html). |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetFunction`, lines 13111-13158 of the model file, verbatim): To get a Lambda function

```json
          {
            "documentation": "The following example returns code and configuration details for version 1 of a function named my-function.",
            "input": {
              "FunctionName": "my-function",
              "Qualifier": "1"
            },
            "output": {
              "Code": {
                "Location": "https://awslambda-us-west-2-tasks.s3.us-west-2.amazonaws.com/snapshots/123456789012/my-function-e7d9d1ed-xmpl-4f79-904a-4b87f2681f30?versionId=sH3TQwBOaUy...",
                "RepositoryType": "S3"
              },
              "Configuration": {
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
              "Tags": {
                "DEPARTMENT": "Assets"
              }
            },
            "title": "To get a Lambda function"
          }
```

### `GetFunctionCodeSigningConfig`

- Returns the code signing configuration for the specified function.
- HTTP: `GET /2020-06-30/functions/{FunctionName}/code-signing-config` (success 200)
- CLI: `aws lambda get-function-code-signing-config`
- boto3: `get_function_code_signing_config` (client `lambda`)
- IAM actions: `lambda:GetFunctionCodeSigningConfig`
- Read-only

Request (`GetFunctionCodeSigningConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |

Response (`GetFunctionCodeSigningConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CodeSigningConfigArn` | string | body | length 0..200; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:code-signing-config:csc-[a-z0-9]{17}$` | The The Amazon Resource Name (ARN) of the code signing configuration. |
| `FunctionName` | string | body | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |

Errors: [`CodeSigningConfigNotFoundException`](shapes-1.md#codesigningconfignotfoundexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetFunctionConcurrency`

- Returns details about the reserved concurrency configuration for a function. To set a concurrency limit for a function, use PutFunctionConcurrency.
- HTTP: `GET /2019-09-30/functions/{FunctionName}/concurrency` (success 200)
- CLI: `aws lambda get-function-concurrency`
- boto3: `get_function_concurrency` (client `lambda`)
- IAM actions: `lambda:GetFunctionConcurrency`
- Read-only

Request (`GetFunctionConcurrencyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |

Response (`GetFunctionConcurrencyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReservedConcurrentExecutions` | integer | body | range 0.. | The number of simultaneous executions that are reserved for the function. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetFunctionConcurrency`, lines 13399-13408 of the model file, verbatim): To get the reserved concurrency setting for a function

```json
          {
            "documentation": "The following example returns the reserved concurrency setting for a function named my-function.",
            "input": {
              "FunctionName": "my-function"
            },
            "output": {
              "ReservedConcurrentExecutions": 250
            },
            "title": "To get the reserved concurrency setting for a function"
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `CreateFunction`: the model description of `Runtime` says "The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `CreateFunction`: the model description of `Runtime` says "The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/lambda/2015-03-31/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `EventSourceMappingConfiguration.FilterCriteria` says "response of ListEventSourceMapping API calls"; the operation is `ListEventSourceMappings`; the model has no operation `ListEventSourceMapping`. The AWS Lambda API Reference (ListEventSourceMappings) (https://docs.aws.amazon.com/lambda/latest/dg/API_ListEventSourceMappings.html, retrieved 2026-12-02) states "Lists event source mappings.". The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

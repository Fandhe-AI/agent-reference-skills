---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda-readme.html
---

# AWS Lambda Construct Library (part 2 of 3)

## Signature / Usage

### Event Sources

##### Defining event filter criteria

Wrap each event pattern with `FilterCriteria.filter()`. It serializes the pattern
into the `Pattern` string required by the event source mapping. Use `FilterRule`
helpers to construct comparisons for the fields in that pattern:

- Fields within one pattern are combined with AND.
- `FilterRule.or()` matches any of the supplied string values for one field.
- Separate entries in `filters` are combined with OR.

For example, the following DynamoDB stream filter accepts an `INSERT` or `MODIFY`
event only when the new item's `status` string begins with `approved`:

```ts
import * as eventsources from 'aws-cdk-lib/aws-lambda-event-sources';
import * as dynamodb from 'aws-cdk-lib/aws-dynamodb';

declare const fn: lambda.Function;
declare const table: dynamodb.Table;

fn.addEventSource(new eventsources.DynamoEventSource(table, {
  startingPosition: lambda.StartingPosition.LATEST,
  filters: [lambda.FilterCriteria.filter({
    eventName: lambda.FilterRule.or('INSERT', 'MODIFY'),
    dynamodb: {
      NewImage: {
        status: { S: lambda.FilterRule.beginsWith('approved') },
      },
    },
  })],
}));
```

This produces the following `FilterCriteria` property:

```json
{
  "Filters": [{
    "Pattern": "{\"eventName\":[\"INSERT\",\"MODIFY\"],\"dynamodb\":{\"NewImage\":{\"status\":{\"S\":[{\"prefix\":\"approved\"}]}}}}"
  }]
}
```

Use field names and data types that match the event source's record format.
For DynamoDB, the example requires a stream view that includes the new image,
such as `StreamViewType.NEW_IMAGE`. Other sources use different data fields,
for example `body` for SQS and `data` for Kinesis. See
[Lambda event filtering](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html)
for comparison operators and event source behavior.

By default, Lambda will encrypt Filter Criteria using AWS managed keys. But if you want to use a self managed KMS key to encrypt the filters, You can specify the self managed key using the `filterEncryption` property.

```ts
import * as eventsources from 'aws-cdk-lib/aws-lambda-event-sources';
import * as dynamodb from 'aws-cdk-lib/aws-dynamodb';
import { Key } from 'aws-cdk-lib/aws-kms';

declare const fn: lambda.Function;
const table = new dynamodb.Table(this, 'Table', {
  partitionKey: {
    name: 'id',
    type: dynamodb.AttributeType.STRING,
  },
  stream: dynamodb.StreamViewType.NEW_IMAGE,
});
// Your self managed KMS key
const myKey = Key.fromKeyArn(
  this,
  'SourceBucketEncryptionKey',
  'arn:aws:kms:us-east-1:123456789012:key/<key-id>',
);

fn.addEventSource(new eventsources.DynamoEventSource(table, {
  startingPosition: lambda.StartingPosition.LATEST,
  filters: [lambda.FilterCriteria.filter({ eventName: lambda.FilterRule.isEqual('INSERT') })],
  filterEncryption: myKey,
}));
```

> Lambda requires allow `kms:Decrypt` on Lambda principal `lambda.amazonaws.com` to use the key for Filter Criteria Encryption. If you create the KMS key in the stack, CDK will automatically add this permission to the Key when you creates eventSourceMapping. However, if you import the key using function like `Key.fromKeyArn` then you need to add the following permission to the KMS key before using it to encrypt Filter Criteria

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Service": "lambda.amazonaws.com"
            },
            "Action": "kms:Decrypt",
            "Resource": "*"
        }
    ]
}
```

#### Observability

Customers can now opt-in to get enhanced metrics for their event source mapping that capture each stage of processing using the `MetricsConfig` property.

The following code shows how to opt in for the enhanced metrics.

```ts
import * as eventsources from 'aws-cdk-lib/aws-lambda-event-sources';
import * as dynamodb from 'aws-cdk-lib/aws-dynamodb';

declare const fn: lambda.Function;
const table = new dynamodb.Table(this, 'Table', {
  partitionKey: {
    name: 'id',
    type: dynamodb.AttributeType.STRING,
  },
  stream: dynamodb.StreamViewType.NEW_IMAGE,
});

fn.addEventSource(new eventsources.DynamoEventSource(table, {
  startingPosition: lambda.StartingPosition.LATEST,
  metricsConfig: {
    metrics: [lambda.MetricType.EVENT_COUNT],
  }
}));
```

See the documentation for the __@aws-cdk/aws-lambda-event-sources__ module for more details.

### Imported Lambdas

When referencing an imported lambda in the CDK, use `fromFunctionArn()` for most use cases:

```ts
const fn = lambda.Function.fromFunctionArn(
  this,
  'Function',
  'arn:aws:lambda:us-east-1:123456789012:function:MyFn',
);
```

The `fromFunctionAttributes()` API is available for more specific use cases:

```ts
const fn = lambda.Function.fromFunctionAttributes(this, 'Function', {
  functionArn: 'arn:aws:lambda:us-east-1:123456789012:function:MyFn',
  // The following are optional properties for specific use cases and should be used with caution:

  // Use Case: imported function is in the same account as the stack. This tells the CDK that it
  // can modify the function's permissions.
  sameEnvironment: true,

  // Use Case: imported function is in a different account and user commits to ensuring that the
  // imported function has the correct permissions outside the CDK.
  skipPermissions: true,
});
```

`Function.fromFunctionArn()` and `Function.fromFunctionAttributes()` will attempt to parse the Function's Region and Account ID from the ARN. `addPermissions` will only work on the `Function` object if the Region and Account ID are deterministically the same as the scope of the Stack the referenced `Function` object is created in.
If the containing Stack is environment-agnostic or the Function ARN is a Token, this comparison will fail, and calls to `Function.addPermission` will do nothing.
If you know Function permissions can safely be added, you can use `Function.fromFunctionName()` instead, or pass `sameEnvironment: true` to `Function.fromFunctionAttributes()`.

```ts
const fn = lambda.Function.fromFunctionName(this, 'Function', 'MyFn');
```

### Lambda with DLQ

A dead-letter queue can be automatically created for a Lambda function by
setting the `deadLetterQueueEnabled: true` configuration. In such case CDK creates
a `sqs.Queue` as `deadLetterQueue`.

```ts
const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromInline('exports.handler = function(event, ctx, cb) { return cb(null, "hi"); }'),
  deadLetterQueueEnabled: true,
});
```

It is also possible to provide a dead-letter queue instead of getting a new queue created:

```ts
import * as sqs from 'aws-cdk-lib/aws-sqs';

const dlq = new sqs.Queue(this, 'DLQ');
const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromInline('exports.handler = function(event, ctx, cb) { return cb(null, "hi"); }'),
  deadLetterQueue: dlq,
});
```

You can also use a `sns.Topic` instead of an `sqs.Queue` as dead-letter queue:

```ts
import * as sns from 'aws-cdk-lib/aws-sns';

const dlt = new sns.Topic(this, 'DLQ');
const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromInline('// your code here'),
  deadLetterTopic: dlt,
});
```

See [the AWS documentation](https://docs.aws.amazon.com/lambda/latest/dg/dlq.html)
to learn more about AWS Lambdas and DLQs.

### Lambda with X-Ray Tracing

```ts
const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromInline('exports.handler = function(event, ctx, cb) { return cb(null, "hi"); }'),
  tracing: lambda.Tracing.ACTIVE,
});
```

See [the AWS documentation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-x-ray.html)
to learn more about AWS Lambda's X-Ray support.

### Lambda with AWS Distro for OpenTelemetry layer

You can add [AWS Distro for OpenTelemetry (ADOT) Lambda layers](https://aws-otel.github.io/docs/getting-started/lambda)
to automatically instrument your Lambda functions with OpenTelemetry.

#### Optimized ADOT Lambda layers (recommended)

The recommended approach uses the optimized ADOT Lambda layers (the `AWSOpenTelemetryDistro*` layer family).
These layers provide a plug-and-play experience with support for
[CloudWatch Application Signals](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Application-Signals.html)
and do not bundle an embedded collector, resulting in lower overhead.

To use the optimized layers, add the layer ARN for your region and runtime from the
[ADOT Lambda Layer ARNs](https://aws-otel.github.io/docs/getting-started/lambda#adot-lambda-layer-arns) table,
set the `AWS_LAMBDA_EXEC_WRAPPER` environment variable to `/opt/otel-instrument`, and attach the
`CloudWatchLambdaApplicationSignalsExecutionRolePolicy` managed IAM policy:

```ts
const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromInline('exports.handler = function(event, ctx, cb) { return cb(null, "hi"); }'),
  environment: {
    AWS_LAMBDA_EXEC_WRAPPER: '/opt/otel-instrument',
  },
});

fn.addLayers(lambda.LayerVersion.fromLayerVersionArn(this, 'AdotLayer',
  // Replace with the actual ARN for your region and runtime from:
  // https://aws-otel.github.io/docs/getting-started/lambda#adot-lambda-layer-arns
  'arn:aws:lambda:us-east-1:615299751070:layer:AWSOpenTelemetryDistroJs:7',
));

fn.role?.addManagedPolicy(
  iam.ManagedPolicy.fromAwsManagedPolicyName('CloudWatchLambdaApplicationSignalsExecutionRolePolicy'),
);
```

#### Legacy ADOT Lambda layers (using `adotInstrumentation`)

> **Note:** The `adotInstrumentation` property and its associated helpers (`AdotLayerVersion`,
> `AdotLambdaExecWrapper`, and the `AdotLambdaLayer*Version` classes) use the legacy ADOT Lambda
> layers that bundle an embedded collector. The ADOT project considers these layers
> [not recommended](https://aws-otel.github.io/docs/getting-started/lambda#not-recommended-using-the-legacy-adot-lambda-layers-with-embedded-collector)
> for the standard CloudWatch/X-Ray path. They may still be useful if you need to export
> telemetry to a non-CloudWatch endpoint via a custom collector configuration.

```ts
import {
  AdotLambdaExecWrapper,
  AdotLayerVersion,
  AdotLambdaLayerJavaScriptSdkVersion,
} from 'aws-cdk-lib/aws-lambda';

const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromInline('exports.handler = function(event, ctx, cb) { return cb(null, "hi"); }'),
  adotInstrumentation: {
    layerVersion: AdotLayerVersion.fromJavaScriptSdkLayerVersion(AdotLambdaLayerJavaScriptSdkVersion.LATEST),
    execWrapper: AdotLambdaExecWrapper.REGULAR_HANDLER,
  },
});
```

The legacy helper functions for the `layerVersion` prop are:

- `AdotLayerVersion.fromJavaScriptSdkLayerVersion`
- `AdotLayerVersion.fromPythonSdkLayerVersion`
- `AdotLayerVersion.fromJavaSdkLayerVersion`
- `AdotLayerVersion.fromJavaAutoInstrumentationSdkLayerVersion`
- `AdotLayerVersion.fromGenericSdkLayerVersion`

Each helper function expects a version value from a corresponding enum-like class as below:

- `AdotLambdaLayerJavaScriptSdkVersion`
- `AdotLambdaLayerPythonSdkVersion`
- `AdotLambdaLayerJavaSdkVersion`
- `AdotLambdaLayerJavaAutoInstrumentationSdkVersion`
- `AdotLambdaLayerGenericSdkVersion`

For more examples, see our [the integration test](https://github.com/aws/aws-cdk/blob/v2.279.0/packages/@aws-cdk-testing/framework-integ/test/aws-lambda/test/integ.lambda-adot.ts).

If you want to retrieve the ARN of a legacy ADOT Lambda layer without enabling ADOT in a Lambda function:

```ts
declare const fn: lambda.Function;
const layerArn = lambda.AdotLambdaLayerJavaSdkVersion.V1_19_0.layerArn(fn.stack, fn.architecture);
```

When using the `AdotLambdaLayerPythonSdkVersion` the `AdotLambdaExecWrapper` needs to be `AdotLambdaExecWrapper.INSTRUMENT_HANDLER` as per [AWS Distro for OpenTelemetry Lambda Support For Python](https://aws-otel.github.io/docs/getting-started/lambda/lambda-python)

### Lambda with Profiling

The following code configures the lambda function with CodeGuru profiling. By default, this creates a new CodeGuru
profiling group -

```ts
const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.PYTHON_3_9,
  handler: 'index.handler',
  code: lambda.Code.fromAsset('lambda-handler'),
  profiling: true,
});
```

The `profilingGroup` property can be used to configure an existing CodeGuru profiler group.

CodeGuru profiling is supported for all Java runtimes and Python3.6+ runtimes.

See [the AWS documentation](https://docs.aws.amazon.com/codeguru/latest/profiler-ug/setting-up-lambda.html)
to learn more about AWS Lambda's Profiling support.

### Lambda with Reserved Concurrent Executions

```ts
const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromInline('exports.handler = function(event, ctx, cb) { return cb(null, "hi"); }'),
  reservedConcurrentExecutions: 100,
});
```

https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html

### Lambda with SnapStart

SnapStart is currently supported on Python 3.12, Python 3.13, .NET 8, and Java 11 and later [Java managed runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html), as well as container image (OCI) deployments. SnapStart does not support provisioned concurrency, Amazon Elastic File System (Amazon EFS), or ephemeral storage greater than 512 MB. After you enable Lambda SnapStart for a particular Lambda function, publishing a new version of the function will trigger an optimization process.

See [the AWS documentation](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html) to learn more about AWS Lambda SnapStart

```ts
const fn = new lambda.Function(this, 'MyFunction', {
  code: lambda.Code.fromAsset(path.join(__dirname, 'handler.zip')),
  runtime: lambda.Runtime.JAVA_11,
  handler: 'example.Handler::handleRequest',
  snapStart: lambda.SnapStartConf.ON_PUBLISHED_VERSIONS,
  });

const version = fn.currentVersion;
```

SnapStart can also be used with container image functions:

```ts
const fn = new lambda.DockerImageFunction(this, 'MyFunction', {
  code: lambda.DockerImageCode.fromImageAsset(path.join(__dirname, 'docker-handler')),
  snapStart: lambda.SnapStartConf.ON_PUBLISHED_VERSIONS,
});

const version = fn.currentVersion;
```

### Lambda with Durable Configuration

Lambda functions can be configured with durability to enable long-running, stateful executions.

```ts
const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
  durableConfig: { executionTimeout: Duration.hours(1), retentionPeriod: Duration.days(30) }, // 1 hour timeout, 30 days retention
});
```
*Note:* If adding the `durableConfig` property to an existing lambda function, a resource replacement will be triggered.
For the resource replacement to succeed, you cannot keep the same explicitly set `functionName`. Use a new name or
omit it, or else it will result in CloudFormation deployment errors. Modifying the parameters within `durableConfig` will not trigger a resource replacement.

*Further Note:* Deletion for durable functions will wait for all running executions to complete. CloudFormation will wait up to 1 hour,
after which the stack update or deletion will timeout. If you have functions that are stuck deleting, please check if there
are any running executions for the function.

Lambda encrypts durable execution data at rest by default. To use a
customer managed key instead, pass it through `durableConfig.kmsKey`:

```ts
import * as kms from 'aws-cdk-lib/aws-kms';

const kmsKey = new kms.Key(this, 'MyKey');
const fn = new lambda.Function(this, 'MyFunction', {
  functionName: 'my-durable-function',
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
  durableConfig: { executionTimeout: Duration.hours(1), retentionPeriod: Duration.days(30), kmsKey },
});
```

The key must be a symmetric encryption key in the function's Region, not an alias. CDK grants the
permissions from
[Encrypting Lambda durable execution data](https://docs.aws.amazon.com/lambda/latest/dg/durable-encryption.html)
in two places:

- The execution role gets `kms:Decrypt` in its IAM policy, conditioned on `kms:ViaService` and the
  function's encryption context. KMS applies this IAM policy only when the key policy has the default
  root statement. A `kms.Key` has it unless you pass your own `policy` without it. CDK cannot add a
  policy to a role imported with `mutable: false`, so grant that role `kms:Decrypt` yourself.
- The key policy gets a statement for the Lambda service principal, with `kms:Decrypt` and
  `kms:GenerateDataKey`, conditioned on `aws:SourceAccount`, `aws:SourceArn` and the encryption context.

If the key is imported, or is a `kms.CfnKey` whose `keyPolicy` is not a JSON object, CDK cannot edit the
key policy and emits the `durableConfigKmsKeyPolicyNotEditable` warning. Add the Lambda service principal
statement to the key policy yourself.

If the key is in another account, CDK emits the `durableConfigKmsKeyCrossAccount` warning. The key policy
must then also allow the execution role, the identity that deploys the function, and durable execution
operators. Add those statements yourself.

CDK adds no statements for the function author or for durable execution operators. With the default root
statement, the identity that deploys the function needs `kms:DescribeKey`, `kms:Decrypt` and
`kms:GenerateDataKey` in its IAM policies, and operators need `kms:Decrypt` in theirs.

Set `functionName` to a literal string to scope the statements to the function. Without it, they match
every function in the account and Region, and CDK emits a warning. Adding `durableConfig` to an existing
function replaces it, so you can set a new literal `functionName` in the same deployment. Don't keep an
existing custom name, as the note above describes. If the function already has `durableConfig`, setting
`functionName` replaces it.

CDK adds these statements only for the key currently set in `durableConfig.kmsKey`. Removing or switching
it removes them from the old key's policy and the role's policy on the next deployment, and running
executions keep the key they started with. Before you do, grant the old key yourself, and keep the grant
until running executions on it finish. Operators who read retained executions need their own `kms:Decrypt`.

### AutoScaling

You can use Application AutoScaling to automatically configure the provisioned concurrency for your functions. AutoScaling can be set to track utilization or be based on a schedule. To configure AutoScaling on a function alias:

```ts
import * as appscaling from 'aws-cdk-lib/aws-applicationautoscaling';

declare const fn: lambda.Function;
const alias = fn.addAlias('prod');

// Create AutoScaling target
const as = alias.addAutoScaling({ maxCapacity: 50 });

// Configure Target Tracking
as.scaleOnUtilization({
  utilizationTarget: 0.5,
});

// Configure Scheduled Scaling
as.scaleOnSchedule('ScaleUpInTheMorning', {
  schedule: appscaling.Schedule.cron({ hour: '8', minute: '0'}),
  minCapacity: 20,
});
```

Adapted (not in the official docs): the imports of the CDK source tree (`../../aws-applicationautoscaling`, `../../core`, `../../cx-api`, `../lib`) were replaced with the public `aws-cdk-lib` imports.

```ts lit=aws-lambda/test/integ.autoscaling.lit.ts
import * as appscaling from 'aws-cdk-lib/aws-applicationautoscaling';
import * as cdk from 'aws-cdk-lib';
import { LAMBDA_RECOGNIZE_LAYER_VERSION } from 'aws-cdk-lib/cx-api';
import * as lambda from 'aws-cdk-lib/aws-lambda';

/**
 * Stack verification steps:
 * aws application-autoscaling describe-scalable-targets --service-namespace lambda --resource-ids function:<function name>:prod
 * has a minCapacity of 3 and maxCapacity of 50
 */
class TestStack extends cdk.Stack {
  constructor(scope: cdk.App, id: string) {
    super(scope, id);

    const fn = new lambda.Function(this, 'MyLambda', {
      code: new lambda.InlineCode('exports.handler = async () => { console.log(\'hello world\'); };'),
      handler: 'index.handler',
      runtime: lambda.Runtime.NODEJS_LATEST,
    });

    const version = fn.currentVersion;

    const alias = new lambda.Alias(this, 'Alias', {
      aliasName: 'prod',
      version,
    });

    const scalingTarget = alias.addAutoScaling({ minCapacity: 3, maxCapacity: 50 });

    scalingTarget.scaleOnUtilization({
      utilizationTarget: 0.5,
    });

    scalingTarget.scaleOnSchedule('ScaleUpInTheMorning', {
      schedule: appscaling.Schedule.cron({ hour: '8', minute: '0' }),
      minCapacity: 20,
    });

    scalingTarget.scaleOnSchedule('ScaleDownAtNight', {
      schedule: appscaling.Schedule.cron({ hour: '20', minute: '0' }),
      maxCapacity: 20,
    });

    new cdk.CfnOutput(this, 'FunctionName', {
      value: fn.functionName,
    });
  }
}

const app = new cdk.App();

const stack = new TestStack(app, 'aws-lambda-autoscaling');

// Changes the function description when the feature flag is present
// to validate the changed function hash.
cdk.Aspects.of(stack).add(new lambda.FunctionVersionUpgrade(LAMBDA_RECOGNIZE_LAYER_VERSION));

app.synth();

```

See [the AWS documentation](https://docs.aws.amazon.com/lambda/latest/dg/invocation-scaling.html) on autoscaling lambda functions.

### Log Group

By default, Lambda functions automatically create a log group with the name `/aws/lambda/<function-name>` upon first execution with
log data set to never expire.
This is convenient, but prevents you from changing any of the properties of this auto-created log group using the AWS CDK.
For example you cannot set log retention or assign a data protection policy.

To fully customize the logging behavior of your Lambda function, create a `logs.LogGroup` ahead of time and use the `logGroup` property to instruct the Lambda function to send logs to it.
This way you can use the full features set supported by Amazon CloudWatch Logs.

```ts
import { LogGroup } from 'aws-cdk-lib/aws-logs';

const myLogGroup = new LogGroup(this, 'MyLogGroupWithLogGroupName', {
  logGroupName: 'customLogGroup',
});

new lambda.Function(this, 'Lambda', {
  code: new lambda.InlineCode('foo'),
  handler: 'index.handler',
  runtime: lambda.Runtime.NODEJS_LATEST,
  logGroup: myLogGroup,
});
```

Providing a user-controlled log group was rolled out to commercial regions on 2023-11-16.
If you are deploying to another type of region, please check regional availability first.

### Lambda with Recursive Loop protection

Recursive loop protection is to stop unintended loops. The customers are opted in by default for Lambda to detect and terminate unintended loops between Lambda and other AWS Services.
The property can be assigned two values here, "Allow" and "Terminate".

The default value is set to "Terminate", which lets the Lambda to detect and terminate the recursive loops.

When the value is set to "Allow", the customers opt out of recursive loop detection and Lambda does not terminate recursive loops if any.

See [the AWS documentation](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html) to learn more about AWS Lambda Recusrive Loop Detection

```ts
const fn = new lambda.Function(this, 'MyFunction', {
  code: lambda.Code.fromAsset(path.join(__dirname, 'handler.zip')),
  runtime: lambda.Runtime.JAVA_11,
  handler: 'example.Handler::handleRequest',
  recursiveLoop: lambda.RecursiveLoop.TERMINATE,
  });
```

### Lambda with Tenant Isolation

Lambda functions can be configured with tenant isolation to ensure that different tenants never share the same execution environment. This is useful for SaaS applications where you need to guarantee compute isolation between untrusted tenants while using a single Lambda function.

```ts
const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
  tenancyConfig: lambda.TenancyConfig.PER_TENANT,
});
```

**Important considerations:**

- **Immutable configuration**: Tenant isolation can only be configured during function creation and cannot be modified on existing functions.
- **Incompatible features**: The following features are not compatible with tenant isolation and will result in CloudFormation deployment errors:
  - **Provisioned Concurrency**
  - **Function URLs**
  - **SnapStart**
  - **Event Source Mappings** (except API Gateway):
    - ❌ SQS
    - ❌ DynamoDB
    - ❌ Kinesis
    - ❌ MSK
    - ❌ Self-managed Kafka
    - ✅ API Gateway (supported)

CDK validates these restrictions at synthesis time and provides clear error messages when incompatible features are configured.

#### Legacy Log Retention

As an alternative to providing a custom, user controlled log group, the legacy `logRetention` property can be used to set a different expiration period.
This feature uses a Custom Resource to change the log retention of the automatically created log group.

By default, CDK uses the AWS SDK retry options when creating a log group. The `logRetentionRetryOptions` property
allows you to customize the maximum number of retries and base backoff duration.

*Note* that a [CloudFormation custom
resource](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cfn-customresource.html) is added
to the stack that pre-creates the log group as part of the stack deployment, if it already doesn't exist, and sets the
correct log retention period (never expire, by default). This Custom Resource will also create a log group to log events of the custom resource. The log retention period for this addtional log group is hard-coded to 1 day.

*Further note* that, if the log group already exists and the `logRetention` is not set, the custom resource will reset
the log retention to never expire even if it was configured with a different value.

### FileSystem Access

You can configure a function to mount an Amazon Elastic File System (Amazon EFS) to a
directory in your runtime environment with the `filesystem` property. To access Amazon EFS
from lambda function, the Amazon EFS access point will be required.

The following sample allows the lambda function to mount the Amazon EFS access point to `/mnt/msg` in the runtime environment and access the filesystem with the POSIX identity defined in `posixUser`.

```ts
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as efs from 'aws-cdk-lib/aws-efs';

// create a new VPC
const vpc = new ec2.Vpc(this, 'VPC');

// create a new Amazon EFS filesystem
const fileSystem = new efs.FileSystem(this, 'Efs', { vpc });

// create a new access point from the filesystem
const accessPoint = fileSystem.addAccessPoint('AccessPoint', {
  // set /export/lambda as the root of the access point
  path: '/export/lambda',
  // as /export/lambda does not exist in a new efs filesystem, the efs will create the directory with the following createAcl
  createAcl: {
    ownerUid: '1001',
    ownerGid: '1001',
    permissions: '750',
  },
  // enforce the POSIX identity so lambda function will access with this identity
  posixUser: {
    uid: '1001',
    gid: '1001',
  },
});

const fn = new lambda.Function(this, 'MyLambda', {
  // mount the access point to /mnt/msg in the lambda runtime environment
  filesystem: lambda.FileSystem.fromEfsAccessPoint(accessPoint, '/mnt/msg'),
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
  vpc,
});
```

### S3 Files Filesystem

[Amazon S3 Files](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files.html) provides a fully managed NFS file system backed by an S3 bucket.
Lambda functions can mount an S3 Files file system to read and write files using standard filesystem operations,
which is useful for workloads that need POSIX-compatible file access to S3 data — such as ML inference, media processing, or legacy applications that expect a local mount path.

> **Note:** S3 Files currently only has L1 (CloudFormation) constructs. The setup below
> requires more manual wiring than the equivalent EFS integration. L2 constructs will
> simplify this in a future release.

S3 Files uses the same NFS infrastructure as Amazon EFS. To mount the file system in Lambda, you need:

- **File system** (`CfnFileSystem`) — the NFS file system backed by your S3 bucket. The backing bucket must have [versioning enabled](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html), as S3 Files relies on object versions to maintain consistency between the file system and S3. The file system requires an IAM role with two sets of permissions:
  - **S3 permissions** — read/write access to the bucket and its objects so S3 Files can synchronize data.
  - **EventBridge permissions** — S3 Files creates and manages EventBridge rules (prefixed `DO-NOT-DELETE-S3-Files`) to detect S3 object changes and trigger data synchronization. The role needs permission to manage these rules, plus read-only access to list rules for monitoring.
- **Mount targets** (`CfnMountTarget`) — ENIs placed in your VPC subnets that allow NFS clients (like Lambda) to connect. Each mount target needs a security group that permits inbound NFS traffic (TCP port 2049).
- **Access point** (`CfnAccessPoint`) — defines the POSIX user identity and root directory path that Lambda uses when accessing the file system. This scopes and isolates the function's view of the file system.

You can optionally configure `directS3Read` to stream eligible reads directly from the S3 bucket for higher throughput instead of routing them through the file system mount using `DirectS3Read.enabled(bucket)`, `DirectS3Read.enabledWithoutGrant()`, `DirectS3Read.auto()`, or `DirectS3Read.disabled()`.

To use direct reads, the function's execution role needs the `s3:GetObject` and `s3:GetObjectVersion` permissions on the backing bucket for a direct read to succeed (if a direct read fails, Lambda falls back to reading through the file system). `DirectS3Read.enabled(bucket)` grants these permissions to the execution role automatically. Use `DirectS3Read.enabledWithoutGrant()` when the role already has read access through another policy; you are then responsible for the grant (and `kms:Decrypt` if the bucket is encrypted with a customer-managed key). `DirectS3Read.auto()` adds no permissions, so the role must already hold them for a service-initiated direct read to succeed.

Use `DirectS3Read.disabled()` to opt-out from this feature.

> Visit [S3FilesConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-function-s3filesconfig.html) for more details.

Adapted (not in the official docs): the mount targets are kept in `mountTargets`, and the function depends on them with `addDependency`. `FileSystem.fromS3FilesAccessPoint` already opens TCP 2049 to the mount target security group, so no extra `allowFrom` is added.

```ts
import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as s3 from 'aws-cdk-lib/aws-s3';
import * as s3files from 'aws-cdk-lib/aws-s3files';

const vpc = new ec2.Vpc(this, 'Vpc');

// Versioning is required — S3 Files relies on object versions for consistency.
const bucket = new s3.Bucket(this, 'Bucket', { versioned: true });

// S3 Files assumes this role to sync data between S3 and the file system.
const role = new iam.Role(this, 'S3FilesRole', {
  assumedBy: new iam.ServicePrincipal('elasticfilesystem.amazonaws.com'),
});

// S3 permissions: read/write access to the bucket and objects
role.addToPolicy(new iam.PolicyStatement({
  actions: ['s3:ListBucket*'],
  resources: [bucket.bucketArn],
}));
role.addToPolicy(new iam.PolicyStatement({
  actions: ['s3:AbortMultipartUpload', 's3:DeleteObject', 's3:GetObject*', 's3:List*', 's3:PutObject*'],
  resources: [bucket.arnForObjects('*')],
}));

// EventBridge permissions: S3 Files creates rules prefixed "DO-NOT-DELETE-S3-Files"
// to detect S3 object changes and trigger data synchronization.
role.addToPolicy(new iam.PolicyStatement({
  actions: [
    'events:DeleteRule', 'events:DisableRule', 'events:EnableRule',
    'events:PutRule', 'events:PutTargets', 'events:RemoveTargets',
  ],
  resources: [`arn:${cdk.Aws.PARTITION}:events:*:*:rule/DO-NOT-DELETE-S3-Files*`],
  conditions: { StringEquals: { 'events:ManagedBy': 'elasticfilesystem.amazonaws.com' } },
}));
role.addToPolicy(new iam.PolicyStatement({
  actions: ['events:DescribeRule', 'events:ListRuleNamesByTarget', 'events:ListRules', 'events:ListTargetsByRule'],
  resources: [`arn:${cdk.Aws.PARTITION}:events:*:*:rule/*`],
}));

const fileSystem = new s3files.CfnFileSystem(this, 'S3FilesFs', {
  bucket: bucket.bucketArn,
  roleArn: role.roleArn,
});

const sg = new ec2.SecurityGroup(this, 'MountTargetSG', { vpc });

// Create a mount target in each private subnet so Lambda can reach the file system via NFS.
const mountTargets = vpc.privateSubnets.map((subnet, i) =>
  new s3files.CfnMountTarget(this, `MountTarget${i}`, {
    fileSystemId: fileSystem.attrFileSystemId,
    subnetId: subnet.subnetId,
    securityGroups: [sg.securityGroupId],
  }),
);

// The access point defines the POSIX identity and root path Lambda uses on the file system.
const accessPoint = new s3files.CfnAccessPoint(this, 'AccessPoint', {
  fileSystemId: fileSystem.attrFileSystemId,
  rootDirectory: {
    path: '/export/lambda',
    creationPermissions: { ownerGid: '1001', ownerUid: '1001', permissions: '750' },
  },
  posixUser: { gid: '1001', uid: '1001' },
});

const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
  vpc,
  filesystem: lambda.FileSystem.fromS3FilesAccessPoint(accessPoint, '/mnt/s3files', {
    // Enables direct reads and grants s3:GetObject/s3:GetObjectVersion on the bucket to the execution role.
    directS3Read: lambda.DirectS3Read.enabled(bucket),
  }),
});

// Wait for the mount targets to be created before the function is created.
mountTargets.forEach((mountTarget) => fn.node.addDependency(mountTarget));
```

### IPv6 support

You can configure IPv6 connectivity for lambda function by setting `Ipv6AllowedForDualStack` to true.
It allows Lambda functions to specify whether the IPv6 traffic should be allowed when using dual-stack VPCs.
To access IPv6 network using Lambda, Dual-stack VPC is required. Using dual-stack VPC a function communicates with subnet over either of IPv4 or IPv6.

```ts
import * as ec2 from 'aws-cdk-lib/aws-ec2';

const natProvider = ec2.NatProvider.gateway();

// create dual-stack VPC
const vpc = new ec2.Vpc(this, 'DualStackVpc', {
  ipProtocol: ec2.IpProtocol.DUAL_STACK,
  subnetConfiguration: [
    {
      name: 'Ipv6Public1',
      subnetType: ec2.SubnetType.PUBLIC,
    },
    {
      name: 'Ipv6Public2',
      subnetType: ec2.SubnetType.PUBLIC,
    },
    {
      name: 'Ipv6Private1',
      subnetType: ec2.SubnetType.PRIVATE_WITH_EGRESS,
    },
  ],
  natGatewayProvider: natProvider,
});

const natGatewayId = natProvider.configuredGateways[0].gatewayId;
(vpc.privateSubnets[0] as ec2.PrivateSubnet).addIpv6Nat64Route(natGatewayId);

const fn = new lambda.Function(this, 'Lambda_with_IPv6_VPC', {
  code: new lambda.InlineCode('def main(event, context): pass'),
  handler: 'index.main',
  runtime: lambda.Runtime.PYTHON_3_9,
  vpc,
  ipv6AllowedForDualStack: true,
});
```

### Outbound traffic
By default, when creating a Lambda function, it would add a security group outbound rule to allow sending all network traffic (except IPv6). This is controlled by `allowAllOutbound` in function properties, which has a default value of `true`.

To allow outbound IPv6 traffic by default, explicitly set `allowAllIpv6Outbound` to `true` in function properties as shown below (the default value for `allowAllIpv6Outbound` is `false`):
```ts
import * as ec2 from 'aws-cdk-lib/aws-ec2';

const vpc = new ec2.Vpc(this, 'Vpc');

const fn = new lambda.Function(this, 'LambdaWithIpv6Outbound', {
  code: new lambda.InlineCode('def main(event, context): pass'),
  handler: 'index.main',
  runtime: lambda.Runtime.PYTHON_3_9,
  vpc: vpc,
  allowAllIpv6Outbound: true,
});
```

Do not specify `allowAllOutbound` or `allowAllIpv6Outbound` property if the `securityGroups` or `securityGroup` property is set. Instead, configure these properties directly on the security group.

### Ephemeral Storage

You can configure ephemeral storage on a function to control the amount of storage it gets for reading
or writing data, allowing you to use AWS Lambda for ETL jobs, ML inference, or other data-intensive workloads.
The ephemeral storage will be accessible in the functions' `/tmp` directory.

```ts
import { Size } from 'aws-cdk-lib';

const fn = new lambda.Function(this, 'MyFunction', {
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
  ephemeralStorageSize: Size.mebibytes(1024),
});
```

Read more about using this feature in [this AWS blog post](https://aws.amazon.com/blogs/aws/aws-lambda-now-supports-up-to-10-gb-ephemeral-storage/).

### Singleton Function

The `SingletonFunction` construct is a way to guarantee that a lambda function will be guaranteed to be part of the stack,
once and only once, irrespective of how many times the construct is declared to be part of the stack. This is guaranteed
as long as the `uuid` property and the optional `lambdaPurpose` property stay the same whenever they're declared into the
stack.

A typical use case of this function is when a higher level construct needs to declare a Lambda function as part of it but
needs to guarantee that the function is declared once. However, a user of this higher level construct can declare it any
number of times and with different properties. Using `SingletonFunction` here with a fixed `uuid` will guarantee this.

For example, the `AwsCustomResource` construct requires only one single lambda function for all api calls that are made.

### Bundling Asset Code

When using `lambda.Code.fromAsset(path)` it is possible to bundle the code by running a
command in a Docker container. The asset path will be mounted at `/asset-input`. The
Docker container is responsible for putting content at `/asset-output`. The content at
`/asset-output` will be zipped and used as Lambda code.

Example with Python:

```ts
new lambda.Function(this, 'Function', {
  code: lambda.Code.fromAsset(path.join(__dirname, 'my-python-handler'), {
    bundling: {
      image: lambda.Runtime.PYTHON_3_9.bundlingImage,
      command: [
        'bash', '-c',
        'pip install -r requirements.txt -t /asset-output && cp -au * /asset-output'
      ],
    },
  }),
  runtime: lambda.Runtime.PYTHON_3_9,
  handler: 'index.handler',
});
```

Runtimes expose a `bundlingImage` property that points to an
[AWS SAM build image](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-image-repositories.html).
Unless a runtime is created with a custom bundling image, it references the image without a tag (`:latest`), so the
image version used depends on what is
published and what is cached locally, and can change independently of the AWS CDK version. If your build depends on
specific tool versions, select an explicit image tag:

```ts
new lambda.Function(this, 'JavaFunction', {
  code: lambda.Code.fromAsset(path.join(__dirname, 'my-java-handler'), {
    bundling: {
      image: DockerImage.fromRegistry('public.ecr.aws/sam/build-java21:1.153'), // example: the last image with Gradle 8.x
      command: ['bash', '-c', 'gradle build && cp build/distributions/*.zip /asset-output/'], // adjust to your build
    },
  }),
  runtime: lambda.Runtime.JAVA_21,
  handler: 'com.example.Handler::handleRequest',
});
```

SAM build image tags follow AWS SAM CLI releases. Choose a tag that contains the tools your build requires, and update
the pinned image regularly to receive tool and security updates. Tags can be re-pushed, so if you need a fully
reproducible build, pin the image by digest instead (`public.ecr.aws/sam/build-java21@sha256:<digest>`). The bundling
image is part of the asset hash, so changing the pinned tag or digest updates the function code on the next deployment,
even if your source code is unchanged.

Use `cdk.DockerImage.fromRegistry(image)` to use an existing image or
`cdk.DockerImage.fromBuildV2(path)` to build a specific image. The image is only
built when the asset is bundled:

```ts
new lambda.Function(this, 'Function', {
  code: lambda.Code.fromAsset('/path/to/handler', {
    bundling: {
      image: DockerImage.fromBuildV2('/path/to/dir/with/DockerFile', {
        buildArgs: {
          ARG1: 'value1',
        },
      }),
      command: ['my', 'cool', 'command'],
    },
  }),
  runtime: lambda.Runtime.PYTHON_3_9,
  handler: 'index.handler',
});
```

### Language-specific APIs

Language-specific higher level constructs are provided in separate modules:

- `aws-cdk-lib/aws-lambda-nodejs`: [Github](https://github.com/aws/aws-cdk/tree/main/packages/aws-cdk-lib/aws-lambda-nodejs) & [CDK Docs](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda_nodejs-readme.html)
- `@aws-cdk/aws-lambda-python-alpha`: [Github](https://github.com/aws/aws-cdk/tree/main/packages/%40aws-cdk/aws-lambda-python-alpha) & [CDK Docs](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-lambda-python-alpha-readme.html)

### Code Signing

Code signing for AWS Lambda helps to ensure that only trusted code runs in your Lambda functions.
When enabled, AWS Lambda checks every code deployment and verifies that the code package is signed by a trusted source.
For more information, see [Configuring code signing for AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/configuration-codesigning.html).
The following code configures a function with code signing.

Please note the code will not be automatically signed before deployment. To ensure your code is properly signed, you'll need to conduct the code signing process either through the AWS CLI (Command Line Interface) [start-signing-job](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/signer/start-signing-job.html) or by accessing the AWS Signer console.

```ts
import * as signer from 'aws-cdk-lib/aws-signer';

const signingProfile = new signer.SigningProfile(this, 'SigningProfile', {
  platform: signer.Platform.AWS_LAMBDA_SHA384_ECDSA,
});

const codeSigningConfig = new lambda.CodeSigningConfig(this, 'CodeSigningConfig', {
  signingProfiles: [signingProfile],
});

new lambda.Function(this, 'Function', {
  codeSigningConfig,
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
});
```

### Runtime updates

Lambda runtime management controls help reduce the risk of impact to your workloads in the rare event of a runtime version incompatibility.
For more information, see [Runtime management controls](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html#runtime-management-controls)

```ts
new lambda.Function(this, 'Lambda', {
  runtimeManagementMode: lambda.RuntimeManagementMode.AUTO,
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
});
```

If you want to set the "Manual" setting, using the ARN of the runtime version as the argument.

```ts
new lambda.Function(this, 'Lambda', {
  runtimeManagementMode: lambda.RuntimeManagementMode.manual('runtimeVersion-arn'),
  runtime: lambda.Runtime.NODEJS_LATEST,
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
});
```

### Customer-managed runtimes

A customer-managed runtime is a Lambda runtime
that you publish and version yourself from a container image, instead of using a Lambda-managed runtime such as `nodejs22.x`.
The runtime is identified by its ARN, and a runtime *alias* (for example `stable`) selects which published version the
function runs on. Moving the alias to a new version rolls every function on that alias that uses the default `AUTO` runtime
management mode forward on its next cold start, with no function redeploy.

To run a function on a customer-managed runtime, use the `custom` runtime and apply the
[`FunctionRuntimeConfig` mixin](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda-readme.html#functionruntimeconfig), which names the runtime and alias:

```ts
new lambda.Function(this, 'MyFunction', {
  runtime: new lambda.Runtime('custom', lambda.RuntimeFamily.OTHER),
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
}).with(new lambda.mixins.FunctionRuntimeConfig({
  runtimeArn: 'arn:aws:lambda:us-east-1:123456789012:runtime/my-python-runtime',
  runtimeAlias: 'stable',
}));
```

**Considerations:**

- `runtimeArn` and `runtimeAlias` are both required.
- The function's runtime must be `custom`; the mixin reports any other runtime as an error at synthesis time. A runtime
  that is only known at deployment, such as a `CfnParameter` value, isn't checked. A function that uses the `custom`
  runtime without the mixin is rejected by the service at deployment.
- The mixin cannot be used with a container image function (`Runtime.FROM_IMAGE`); the image supplies its own runtime.
- Inline code (`Code.fromInline`) and SnapStart are not supported with the `custom` runtime. Use an asset, bucket, or
  Docker-built asset for the code.
- Layers are checked against `compatibleRuntimes` at synthesis time, as for any other runtime. A layer that lists
  compatible runtimes must include a `custom` runtime built the same way as the function's, for example
  `new lambda.Runtime('custom', lambda.RuntimeFamily.OTHER)`; runtimes are matched on name, family, and inline-code
  support. Layers without `compatibleRuntimes`, and layers imported with `LayerVersion.fromLayerVersionArn`, are accepted.
- Which runtime versions and architectures a runtime supports, and whether the calling account may use it, are validated
  by the service at deployment time.

### Exclude Patterns for Assets

When using `lambda.Code.fromAsset(path)` an `exclude` property allows you to ignore particular files for assets by providing patterns for file paths to exclude. Note that this has no effect on `Assets` bundled using the `bundling` property.

The `ignoreMode` property can be used with the `exclude` property to specify the file paths to ignore based on the [.gitignore specification](https://git-scm.com/docs/gitignore) or the [.dockerignore specification](https://docs.docker.com/engine/reference/builder/#dockerignore-file). The default behavior is to ignore file paths based on simple glob patterns.

```ts
new lambda.Function(this, 'Function', {
  code: lambda.Code.fromAsset(path.join(__dirname, 'my-python-handler'), {
    exclude: ['*.ignore'],
    ignoreMode: IgnoreMode.DOCKER, // Default is IgnoreMode.GLOB
  }),
  runtime: lambda.Runtime.PYTHON_3_9,
  handler: 'index.handler',
});
```

You can also write to include only certain files by using a negation.

```ts
new lambda.Function(this, 'Function', {
  code: lambda.Code.fromAsset(path.join(__dirname, 'my-python-handler'), {
    exclude: ['*', '!index.py'],
  }),
  runtime: lambda.Runtime.PYTHON_3_9,
  handler: 'index.handler',
});
```

### WebFunction

`WebFunction` is a serverless compute resource that lets you build and deploy low-latency web applications on AWS infrastructure. Each WebFunction gets its own HTTPS endpoint, in one Region by default or across several.

#### Basic Usage

```ts
import * as s3 from 'aws-cdk-lib/aws-s3';

const codeBucket = s3.Bucket.fromBucketName(this, 'CodeBucket', 'my-code-bucket');

const webFunction = new lambda.WebFunction(this, 'MyWebFunction', {
  code: lambda.WebFunctionCode.fromBucket(codeBucket, 'app.zip', 'version-id'),
  runtime: lambda.WebFunctionRuntime.NODEJS_24_X,
  defaultEndpointAuth: lambda.WebFunctionAuthType.IAM_AUTH,
});
```

#### Code Bucket Requirements

WebFunction reads its code from S3 at runtime, as the Lambda service principal
(`lambda.amazonaws.com`). That puts three requirements on the code bucket:

1. **Versioning enabled** — each revision pins one version of the code object.
2. **A bucket policy** granting `lambda.amazonaws.com` `s3:GetObject` and
   `s3:GetObjectVersion` on the code object.
3. **If the bucket is encrypted with a KMS key, a key policy** granting
   `lambda.amazonaws.com` `kms:Decrypt`.

`WebFunctionCode.fromBucket()` meets these on a best-effort basis:

- **Bucket policy**: the statement is added automatically, scoped to the code
  object, the deploying account, and the revisions of this WebFunction.
- **Key policy**: for a customer managed key, `kms:Decrypt` is granted
  automatically. An AWS-managed key (`BucketEncryption.KMS_MANAGED` or
  `BucketEncryption.DSSE_MANAGED`) cannot work, since its policy cannot be
  modified; a bucket defined in the same app with one fails at synthesis.
- **Versioning**: `fromBucket()` does not change the bucket's versioning
  setting, so it is asserted instead: a bucket defined in the same app without
  `versioned: true` fails at synthesis.
- **Imported buckets** (like `Bucket.fromBucketName` above): none of this can be
  applied or checked from this app. Make sure yourself that versioning is
  enabled, that the key policy grants `kms:Decrypt` if a customer managed key is
  used, and that the bucket carries a policy statement like:

```json
{
  "Effect": "Allow",
  "Principal": { "Service": "lambda.amazonaws.com" },
  "Action": ["s3:GetObject", "s3:GetObjectVersion"],
  "Resource": "arn:aws:s3:::my-code-bucket/app.zip",
  "Condition": {
    "StringEquals": { "aws:SourceAccount": "123456789012" },
    "ArnLike": {
      "aws:SourceArn": "arn:aws:lambda:us-east-1:123456789012:web-function/my-function/revision/*"
    }
  }
}
```

#### Staging Local Code

`fromBucket()` expects the code to already sit in a bucket that meets the
requirements above. To deploy code from your local filesystem, use one of the asset
factories instead. They stage the code the usual way and then copy it into a
destination bucket that satisfies those requirements — the CDK bootstrap bucket
cannot be used directly, since it has no versioning and its policy does not grant
the Lambda service principal read access.

Staging does not work in an environment bootstrapped with a customer managed KMS key.
The copy function reads the staged asset from the bootstrap bucket and is not granted
`kms:Decrypt` on that key, so the deployment fails with `AccessDenied` on `CopyObject`.
In that case, upload the code to a bucket yourself and use `fromBucket()`.

##### Into a bucket CDK creates

```ts
new lambda.WebFunction(this, 'MyWebFunction', {
  code: lambda.WebFunctionCode.fromAssetToManagedBucket(path.join(__dirname, 'my-app')),
  runtime: lambda.WebFunctionRuntime.NODEJS_24_X,
  defaultEndpointAuth: lambda.WebFunctionAuthType.IAM_AUTH,
});
```

One bucket is created per stack and shared by every WebFunction in it that uses this
factory, configured with everything WebFunction requires: versioning, AES256 (SSE-S3)
encryption, and a policy granting `lambda.amazonaws.com` read access. It is removed and
emptied together with the stack that owns it, unless a revision whose code it holds is
retained (see *Retaining revisions* below).

The read grant covers every object in the bucket and matches any WebFunction revision in
the account, rather than one statement per function, so that the policy does not grow with
the number of functions. It does not isolate the functions sharing the bucket from each
other. That isolation comes from the service: when a revision is created, it reads the code
object with the caller's own credentials and rejects the request if the caller cannot, so
creating a revision requires read access to its code.

##### Into a bucket you own

```ts
import * as s3 from 'aws-cdk-lib/aws-s3';

const codeBucket = new s3.Bucket(this, 'CodeBucket', { versioned: true });

new lambda.WebFunction(this, 'MyWebFunction', {
  code: lambda.WebFunctionCode.fromAssetToProvidedBucket(codeBucket, path.join(__dirname, 'my-app'), {
    keyPrefix: 'apps/',
  }),
  runtime: lambda.WebFunctionRuntime.NODEJS_24_X,
  defaultEndpointAuth: lambda.WebFunctionAuthType.IAM_AUTH,
});
```

The code is written to `<keyPrefix>web-function/<unique id>/<hash>.zip` —
`apps/web-function/…` above. CDK only ever writes and deletes objects under that
`web-function/` segment, never elsewhere in your bucket.

The bucket must meet the same requirements as for `fromBucket()` (see *Code Bucket
Requirements* above). Since the bucket is yours, CDK makes only the changes it has to and
leaves the rest to you:

- **Bucket policy** — handled by CDK. Each WebFunction adds its own statement granting
  `lambda.amazonaws.com` read access to its own objects, on behalf of its own revisions
  only.
- **Key policy** — handled by CDK for a customer managed key: `kms:Decrypt` is granted in a
  single statement shared by all functions. An AWS-managed key
  (`BucketEncryption.KMS_MANAGED` or `BucketEncryption.DSSE_MANAGED`) cannot work, since its
  policy cannot be modified; for a bucket defined in the same app this fails at synthesis.
  SSE-S3 needs nothing.
- **Versioning** — yours to enable. It is validated at synthesis for a bucket defined in the
  same app.

For an imported bucket or key, CDK can neither change nor inspect any of this. The policy
grants become no-ops and a warning is emitted, a bucket without versioning is rejected at
deployment, and an AWS-managed key surfaces as a read failure at runtime.

The bucket can be in another Region than the stack.

Because the bucket-policy statements accumulate, the 20 KB policy limit fits roughly 40–45
WebFunctions per bucket, fewer if the policy already carries statements of your own. To
serve more, you can:

- spread them across several buckets;
- use `fromAssetToManagedBucket()`, whose bucket policy does not grow with the number of
  functions; or
- import the bucket (for example with `s3.Bucket.fromBucketName`) and grant
  `lambda.amazonaws.com` read access yourself with a single statement covering all your
  functions. Note that a single statement no longer confines each function to its own code
  object.

##### Configuring the copy step

Both asset factories move the staged code into the destination bucket with a
CloudFormation custom resource: a small Lambda function that CloudFormation invokes
during deployment to copy the object. It returns the S3 version ID of the object it
wrote, and the WebFunction revision refers to exactly that version.

Each revision has a code object of its own. A revision is replaced whenever any of its
properties changes, so a new object is written whenever the code or any other revision
setting changes, at a key derived from both, and the copy that wrote the previous one is
replaced. The previous revision keeps serving from its own object while the deployment is in
progress, and if the deployment rolls back, the new object is removed and traffic returns to
it. Once the deployment succeeds, the previous object is deleted with the previous revision.
The same happens when the destination or `copyOptions` change, and when a WebFunction is
removed from the stack its object is deleted as well.

##### Retaining revisions

A revision can be retained with `resourceRevision.applyRemovalPolicy(RemovalPolicy.RETAIN)`, a
`RemovalPolicies` aspect or an override of its `DeletionPolicy`. Its code object is retained
with it: the copy that wrote it takes the revision's `UpdateReplacePolicy`, and as its
`DeletionPolicy` the stronger of the revision's two policies, so `RetainExceptOnCreate` stays
`RetainExceptOnCreate`. With `fromAssetToManagedBucket()`, the bucket, its policy and its
auto-delete resource are retained as strongly as the most strongly retained revision using
them, and a warning says so: the bucket and the code of every retained revision are then
yours to clean up. To manage them yourself, use `fromAssetToProvidedBucket()` with a bucket
you own. With a provided bucket defined in your app, its bucket policy, which holds the
service's read grant, is retained the same way; the bucket keeps its own removal policy. For
an imported bucket, keep the read grant in place yourself.

Change retention in a deployment that does not also change `copyOptions` or the destination
bucket. Such a change replaces the copy function, and the old copy is removed under its
previous policy.

One copy function is created for each destination bucket and set of `copyOptions`, and shared
by every WebFunction in the stack that uses them. Pass
`copyOptions` if your organization requires it to run inside a VPC, or to give it an
execution role, security groups or log group of your own:

```ts
import * as ec2 from 'aws-cdk-lib/aws-ec2';

declare const vpc: ec2.IVpc;

lambda.WebFunctionCode.fromAssetToManagedBucket(path.join(__dirname, 'my-app'), {
  copyOptions: {
    vpc,
    vpcSubnets: { subnetType: ec2.SubnetType.PRIVATE_WITH_EGRESS },
  },
});
```

WebFunctions that pass different `copyOptions` get separate copy functions, since one
Lambda function cannot carry two configurations.

Without `logGroup`, CDK creates a log group for the copy function in the stack, with the
default retention. Pass a log group of your own to control its retention or encryption.

#### Authentication

`defaultEndpointAuth`, the auth type of the endpoint a WebFunction creates, is required with
no default — you must choose explicitly:

- `WebFunctionAuthType.IAM_AUTH` — Lambda authorizes requests using SigV4/IAM.
- `WebFunctionAuthType.APPLICATION_MANAGED` — The endpoint is public; your handler code must validate every request.

With `IAM_AUTH`, sign requests with SigV4 and include the `X-Amz-Content-SHA256` header, the
SHA-256 hash of the request body, also for a request without a body. Without the header the
endpoint returns `403 Forbidden`, even when the signature is valid. A `MULTI_REGION` endpoint
has one global domain, so its requests are signed with SigV4a for the Region set `*`.

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.279.0, tarball SHA-256 cf72720f30a837c4b0ab5ca59ca36ca7157dc6ecf9d8ad9c2d6c1538346559ca; https://github.com/aws/aws-cdk tag v2.279.0; retrieved 2026-12-24)
- Adapted (not in the official docs): in the S3 Files example, the mount targets are kept in a `mountTargets` variable, and `fn.node.addDependency(mountTarget)` makes the function wait for each `CfnMountTarget`; the source example creates no dependency. No separate `allowFrom` is added because `FileSystem.fromS3FilesAccessPoint` already allows TCP 2049 to the mount target security group (a second rule would duplicate it).
- Adapted (not in the official docs): in the "AutoScaling" integration test block, the CDK source tree imports `../../aws-applicationautoscaling`, `../../core`, `../../cx-api` and `../lib` were replaced with `aws-cdk-lib/aws-applicationautoscaling`, `aws-cdk-lib`, `aws-cdk-lib/cx-api` and `aws-cdk-lib/aws-lambda`.
- Part 2 of 3 of https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda-readme.html
- Mechanical change: heading levels are shifted under the template sections; `*` list markers are written as `-` (MD004); consecutive blank lines outside code blocks are collapsed to one (MD012); part 2 holds the source lines 1269-2566 (from "Defining event filter criteria" through the "Authentication" section of WebFunction); the "Event Sources" heading of the source is repeated at the top of this part so that the subsection keeps its parent; the mixed `__x__` and `**x**` strong markers of the source are kept and MD050 is disabled for the file by a comment; the in-page link to the `FunctionRuntimeConfig` mixin is written with the absolute URL of the source page (MD051), because that section is in part 3; the wording is unchanged.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnAlias ↔ AWS::Lambda::Alias, CfnCapacityProvider ↔ AWS::Lambda::CapacityProvider, CfnCodeSigningConfig ↔ AWS::Lambda::CodeSigningConfig, CfnEventInvokeConfig ↔ AWS::Lambda::EventInvokeConfig, CfnEventSourceMapping ↔ AWS::Lambda::EventSourceMapping, CfnFunction ↔ AWS::Lambda::Function, CfnLayerVersion ↔ AWS::Lambda::LayerVersion, CfnLayerVersionPermission ↔ AWS::Lambda::LayerVersionPermission, CfnMicrovmImage ↔ AWS::Lambda::MicrovmImage, CfnNetworkConnector ↔ AWS::Lambda::NetworkConnector, CfnPermission ↔ AWS::Lambda::Permission, CfnResourcePolicy ↔ AWS::Lambda::ResourcePolicy, CfnRuntime ↔ AWS::Lambda::Runtime, CfnRuntimeAlias ↔ AWS::Lambda::RuntimeAlias, CfnRuntimeVersion ↔ AWS::Lambda::RuntimeVersion, CfnUrl ↔ AWS::Lambda::Url, CfnVersion ↔ AWS::Lambda::Version, CfnWebFunction ↔ AWS::Lambda::WebFunction, CfnWebFunctionEndpoint ↔ AWS::Lambda::WebFunctionEndpoint, CfnWebFunctionRevision ↔ AWS::Lambda::WebFunctionRevision
- Corrected from the official docs: the source says "test/integ.lambda-adot.ts"; it is the target of the link text "the integration test" and a relative link, which is not a page of this documentation, so it is written as https://github.com/aws/aws-cdk/blob/v2.279.0/packages/@aws-cdk-testing/framework-integ/test/aws-lambda/test/integ.lambda-adot.ts (tag v2.279.0, retrieved 2026-12-24).
- Caution: the KMS key policy example uses `"Resource": "*"`, which in a key policy refers to the key itself, and `bucket.arnForObjects('*')` covers every object in the bucket; narrow both to what the function needs in real use.
- Caution: the account IDs and ARNs in the examples (for example `123456789012`, `111122223333`) are placeholders. The bundling example runs `pip install -r requirements.txt` during `cdk synth`; review and pin the dependencies in that file.
- Distance: Lambda functions are the aws-lambda skill; running code on Cloudflare Workers, Vercel or Google Cloud Run functions is the cloudflare-workers, vercel and gcp-run skills. CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.

## Related

- [construct-library](./README.md)
- [AWS Lambda Construct Library (part 1 of 3)](./aws-lambda-1.md)
- [AWS Lambda Construct Library (part 3 of 3)](./aws-lambda-3.md)
- [Amazon Lambda Destinations Library](./aws-lambda-destinations.md)
- [AWS Lambda Event Sources](./aws-lambda-event-sources.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)

<!-- markdownlint-disable-file MD050 -->

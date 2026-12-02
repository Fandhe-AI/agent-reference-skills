---
source: https://docs.aws.amazon.com/cdk/v2/guide/resources.html
---

# Resources and the AWS CDK

## Signature / Usage

 *Resources* are what you configure to use AWS services in your applications. Resources are a feature of AWS CloudFormation. By configuring resources and their properties in a AWS CloudFormation template, you can deploy to AWS CloudFormation to provision your resources. With the AWS Cloud Development Kit (AWS CDK), you can configure resources through constructs. You then deploy your CDK app, which involves synthesizing a AWS CloudFormation template and deploying to AWS CloudFormation to provision your resources.

### Configuring resources using constructs

As described in [AWS CDK Constructs](https://docs.aws.amazon.com/cdk/v2/guide/constructs.html), the AWS CDK provides a rich class library of constructs, called *constructs*, that represent all AWS resources.

To create an instance of a resource using its corresponding construct, pass in the scope as the first argument, the logical ID of the construct, and a set of configuration properties (props). For example, here’s how to create an Amazon SQS queue with AWS KMS encryption using the [`sqs.Queue`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_sqs.Queue.html) construct from the AWS Construct Library.

**Example**  

```javascript
import * as sqs from 'aws-cdk-lib/aws-sqs';

new sqs.Queue(this, 'MyQueue', {
    encryption: sqs.QueueEncryption.KMS_MANAGED
});
```

```javascript
const sqs = require('aws-cdk-lib/aws-sqs');

new sqs.Queue(this, 'MyQueue', {
    encryption: sqs.QueueEncryption.KMS_MANAGED
});
```

```python
import aws_cdk.aws_sqs as sqs

sqs.Queue(self, "MyQueue", encryption=sqs.QueueEncryption.KMS_MANAGED)
```

Some configuration props are optional, and in many cases have default values. In some cases, all props are optional, and the last argument can be omitted entirely.

#### Resource attributes

Most resources in the AWS Construct Library expose attributes, which are resolved at deployment time by AWS CloudFormation. Attributes are exposed in the form of properties on the resource classes with the type name as a prefix. The following example shows how to get the URL of an Amazon SQS queue using the `queueUrl` (Python: `queue_url`) property.

**Example**  

```javascript
import * as sqs from 'aws-cdk-lib/aws-sqs';

const queue = new sqs.Queue(this, 'MyQueue');
const url = queue.queueUrl; // => A string representing a deploy-time value
```

```javascript
const sqs = require('aws-cdk-lib/aws-sqs');

const queue = new sqs.Queue(this, 'MyQueue');
const url = queue.queueUrl; // => A string representing a deploy-time value
```

```python
import aws_cdk.aws_sqs as sqs

queue = sqs.Queue(self, "MyQueue")
url = queue.queue_url # => A string representing a deploy-time value
```

See [Tokens and the AWS CDK](https://docs.aws.amazon.com/cdk/v2/guide/tokens.html) for information about how the AWS CDK encodes deploy-time attributes as strings.

### Referencing resources

When configuring resources, you will often have to reference properties of another resource. The following are examples:
- An Amazon Elastic Container Service (Amazon ECS) resource requires a reference to the cluster on which it runs.
- An Amazon CloudFront distribution requires a reference to the Amazon Simple Storage Service (Amazon S3) bucket containing the source code.

You can reference resources in any of the following ways:
- By passing a resource defined in your CDK app, either in the same stack or in a different one
- By passing a proxy object referencing a resource defined in your AWS account, created from a unique identifier of the resource (such as an ARN)

If the property of a construct represents a construct for another resource, its type is that of the interface type of the construct. For example, the Amazon ECS construct takes a property `cluster` of type `ecs.ICluster`. Another example, is the CloudFront distribution construct that takes a property `sourceBucket` (Python: `source_bucket`) of type `s3.IBucket`.

You can directly pass any resource object of the proper type defined in the same AWS CDK app. The following example defines an Amazon ECS cluster and then uses it to define an Amazon ECS service.

**Example**  

```javascript
const cluster = new ecs.Cluster(this, 'Cluster', { /*...*/ });

const taskDefinition = new ecs.Ec2TaskDefinition(this, 'TaskDef');
taskDefinition.addContainer('Web', {
  image: ecs.ContainerImage.fromRegistry('amazon/amazon-ecs-sample'),
  memoryLimitMiB: 256,
});

const service = new ecs.Ec2Service(this, 'Service', { cluster: cluster, taskDefinition: taskDefinition });
```

```javascript
const cluster = new ecs.Cluster(this, 'Cluster', { /*...*/ });

const taskDefinition = new ecs.Ec2TaskDefinition(this, 'TaskDef');
taskDefinition.addContainer('Web', {
  image: ecs.ContainerImage.fromRegistry('amazon/amazon-ecs-sample'),
  memoryLimitMiB: 256,
});

const service = new ecs.Ec2Service(this, 'Service', { cluster: cluster, taskDefinition: taskDefinition });
```

```python
cluster = ecs.Cluster(self, "Cluster")

task_definition = ecs.Ec2TaskDefinition(self, "TaskDef")
task_definition.add_container("Web",
    image=ecs.ContainerImage.from_registry("amazon/amazon-ecs-sample"),
    memory_limit_mib=256)

service = ecs.Ec2Service(self, "Service", cluster=cluster, task_definition=task_definition)
```

#### Referencing resources in a different stack

You can refer to resources in a different stack, as long as they are defined in the same app. The stacks can be in the same or different AWS environments (accounts and regions). The following pattern is generally used:
- Store a reference to the construct as an attribute of the stack that produces the resource. (To get a reference to the current construct’s stack, use `Stack.of(this)`.)
- Pass this reference to the constructor of the stack that consumes the resource as a parameter or a property. The consuming stack then passes it as a property to any construct that needs it.

The following example defines a stack `stack1`. This stack defines an Amazon S3 bucket and stores a reference to the bucket construct as an attribute of the stack. Then the app defines a second stack, `stack2`, which accepts a bucket at instantiation. `stack2` might, for example, define an AWS Glue Table that uses the bucket for data storage.

**Example**  

```javascript
const prod = { account: '123456789012', region: 'us-east-1' };

const stack1 = new StackThatProvidesABucket(app, 'Stack1', { env: prod });

// stack2 will take a property { bucket: IBucket }
const stack2 = new StackThatExpectsABucket(app, 'Stack2', {
  bucket: stack1.bucket,
  env: prod
});
```

```javascript
const prod = { account: '123456789012', region: 'us-east-1' };

const stack1 = new StackThatProvidesABucket(app, 'Stack1', { env: prod });

// stack2 will take a property { bucket: IBucket }
const stack2 = new StackThatExpectsABucket(app, 'Stack2', {
  bucket: stack1.bucket,
  env: prod
});
```

```python
prod = core.Environment(account="123456789012", region="us-east-1")

stack1 = StackThatProvidesABucket(app, "Stack1", env=prod)

# stack2 will take a property "bucket"
stack2 = StackThatExpectsABucket(app, "Stack2", bucket=stack1.bucket, env=prod)
```

If the AWS CDK determines that the resource is in the same environment, but in a different stack, it automatically synthesizes AWS CloudFormation [exports](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-exports.html) in the producing stack and an [`Fn::ImportValue`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/intrinsic-function-reference-importvalue.html) in the consuming stack to transfer that information from one stack to the other. This is a **strong** reference—the default behavior. You can control the strength of cross-stack references to avoid dependency deadlocks.

##### Reference strength

Every cross-stack reference has a **strength** that determines the CloudFormation mechanism used and the coupling between stacks:

 **Strong** (default)  
The producing stack creates a CloudFormation export and the consuming stack uses `Fn::ImportValue`. This means the producing stack cannot be updated to remove the export while any consumer still imports it. CloudFormation enforces this constraint.

 **Weak**   
The consuming stack uses [`Fn::GetStackOutput`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/intrinsic-function-reference-getstackoutput.html) to read outputs directly from the producing stack. No export coupling is created; either stack can be updated or deleted independently.

 **Both**   
A transitional state for migrating from strong to weak. The producing stack retains its export (so existing strong consumers aren’t broken), while the consuming stack switches to `Fn::GetStackOutput`.

##### The dependency deadlock (deadly embrace)

Strong references can create a deadlock that prevents stack updates. This happens because CloudFormation cannot remove an export while another stack still imports it—and the consuming stack cannot be updated to stop importing until the export already exists. You might see an error like:

```
Export Stack1:ExportsOutputFnGetAtt-****** cannot be deleted as it is in use by Stack2
```

This commonly occurs when you try to remove a shared resource or restructure your stacks. Weak references avoid this problem entirely, because they do not create exports.

##### Controlling reference strength

You can control reference strength at three scopes: app-wide, per-resource, or per-usage.

###### App-wide default

Set the following context key in `cdk.json` to change the default for all cross-stack references in the app:

```json
{
  "context": {
    "@aws-cdk/core:defaultCrossStackReferences": "weak"
  }
}
```

###### Per-resource

Override the strength for all references pointing at a specific resource using `CrossStackReferences.of(resource).produce(strength)`:

**Example**  

```javascript
declare const bucket: s3.Bucket;
CrossStackReferences.of(bucket).produce(ReferenceStrength.WEAK);
```

```javascript
const { CrossStackReferences, ReferenceStrength } = require('aws-cdk-lib');

CrossStackReferences.of(bucket).produce(ReferenceStrength.WEAK);
```

```python
from aws_cdk import CrossStackReferences, ReferenceStrength

CrossStackReferences.of(bucket).produce(ReferenceStrength.WEAK)
```

All references to `bucket` from other stacks will now use `Fn::GetStackOutput` regardless of the app-wide default.

###### Per-usage

Override the strength of a single reference at the point of consumption using `Stack.consumeReference()`:

**Example**  

```javascript
declare const topic: sns.Topic;

const consumer = new Stack(app, 'Consumer', {
  env: { account: '123456789012', region: 'us-east-1' },
});
new sns.Subscription(consumer, 'Subscription', {
  topic: sns.Topic.fromTopicArn(consumer, 'Topic',
    Stack.consumeReference(topic.topicArn, ReferenceStrength.WEAK)),
  endpoint: 'https://example.com/webhook',
  protocol: sns.SubscriptionProtocol.HTTPS,
});
```

```javascript
const { Stack, ReferenceStrength } = require('aws-cdk-lib');
const sns = require('aws-cdk-lib/aws-sns');
const subscriptions = require('aws-cdk-lib/aws-sns-subscriptions');

const consumer = new Stack(app, 'Consumer', {
  env: { account: '123456789012', region: 'us-east-1' },
});
new sns.Subscription(consumer, 'Subscription', {
  topic: sns.Topic.fromTopicArn(consumer, 'Topic',
    Stack.consumeReference(topic.topicArn, ReferenceStrength.WEAK)),
  endpoint: 'https://example.com/webhook',
  protocol: sns.SubscriptionProtocol.HTTPS,
});
```

```python
from aws_cdk import Stack, ReferenceStrength
import aws_cdk.aws_sns as sns

consumer = Stack(app, "Consumer",
    env=core.Environment(account="123456789012", region="us-east-1")
)
sns.Subscription(consumer, "Subscription",
    topic=sns.Topic.from_topic_arn(consumer, "Topic",
        Stack.consume_reference(topic.topic_arn, ReferenceStrength.WEAK)),
    endpoint="https://example.com/webhook",
    protocol=sns.SubscriptionProtocol.HTTPS
)
```

Use `Stack.consumeListReference()` for string list references.

###### Scoped override

You can also set the reference strength for a subtree of constructs using `CrossStackReferences.of(scope).consume(strength)`. All cross-stack references consumed within that scope will use the specified strength.

##### Migrating from strong to weak references

If you already have deployed stacks with strong references, you cannot switch directly to weak—CloudFormation would fail because the export is still in use. Instead, use a two-phase migration through the `BOTH` transitional state.

Which API to use depends on your goal:
- **Removing a single reference** (but keeping both stacks and the resource in place)—use `Stack.consumeReference()` to weaken only that specific usage.
- **Removing or restructuring the producing resource**—use `CrossStackReferences.of(producer).produce()` to weaken all references pointing at that resource at once.

Both approaches follow the same two-phase pattern described below. The examples show the per-resource approach. For per-usage, wrap the reference with `Stack.consumeReference(ref, ReferenceStrength.BOTH)` in Phase 1 and `Stack.consumeReference(ref, ReferenceStrength.WEAK)` in Phase 2.

###### Phase 1: Deploy with `BOTH`

Switch the reference strength to `BOTH`. This makes the consuming stack start using `Fn::GetStackOutput`, but keeps the export in the producing stack so the transition is safe:

**Example**  

```javascript
declare const bucket: s3.Bucket;
CrossStackReferences.of(bucket).produce(ReferenceStrength.BOTH);
```

```javascript
const { CrossStackReferences, ReferenceStrength } = require('aws-cdk-lib');

CrossStackReferences.of(bucket).produce(ReferenceStrength.BOTH);
```

```python
from aws_cdk import CrossStackReferences, ReferenceStrength

CrossStackReferences.of(bucket).produce(ReferenceStrength.BOTH)
```

Deploy both stacks.

###### Phase 2: Deploy with `WEAK`

Now that no consumer uses `Fn::ImportValue`, the export can be safely removed. Switch to `WEAK`:

**Example**  

```javascript
declare const bucket: s3.Bucket;
CrossStackReferences.of(bucket).produce(ReferenceStrength.WEAK);
```

```javascript
const { CrossStackReferences, ReferenceStrength } = require('aws-cdk-lib');

CrossStackReferences.of(bucket).produce(ReferenceStrength.WEAK);
```

```python
from aws_cdk import CrossStackReferences, ReferenceStrength

CrossStackReferences.of(bucket).produce(ReferenceStrength.WEAK)
```

Deploy both stacks. The export is removed and the reference is now fully weak.

After this migration, you can freely remove, move, or restructure the resource without hitting the deadly embrace.

##### Manual workaround (legacy)

If you are not yet using reference strength controls, you can work around the deadlock manually. Remove the use of the shared resource from the consuming stack. Then manually add the same export to the producing stack using exactly the same logical ID as the automatically generated export. Deploy both stacks to remove the `Fn::ImportValue`. Then remove the manual export (and the shared resource if it’s no longer needed) and deploy both stacks again. The stack’s [`exportValue()`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.Stack.html#exportwbrvalueexportedvalue-options) method is a convenient way to create the manual export for this purpose.

#### Referencing resources in your AWS account

Suppose you want to use a resource already available in your AWS account in your AWS CDK app. This might be a resource that was defined through the console, an AWS SDK, directly with AWS CloudFormation, or in a different AWS CDK application. You can turn the resource’s ARN (or another identifying attribute, or group of attributes) into a proxy object. The proxy object serves as a reference to the resource by calling a static factory method on the resource’s class.

When you create such a proxy, the external resource **does not** become a part of your AWS CDK app. Therefore, changes you make to the proxy in your AWS CDK app do not affect the deployed resource. The proxy can, however, be passed to any AWS CDK method that requires a resource of that type.

The following example shows how to reference a bucket based on an existing bucket with the ARN `arn:aws:s3:::amzn-s3-demo-bucket1`, and an Amazon Virtual Private Cloud based on an existing VPC having a specific ID.

**Example**  

```javascript
// Construct a proxy for a bucket by its name (must be same account)
s3.Bucket.fromBucketName(this, 'MyBucket', 'amzn-s3-demo-bucket1');

// Construct a proxy for a bucket by its full ARN (can be another account)
s3.Bucket.fromBucketArn(this, 'MyBucket', 'arn:aws:s3:::amzn-s3-demo-bucket1');

// Construct a proxy for an existing VPC from its attribute(s)
ec2.Vpc.fromVpcAttributes(this, 'MyVpc', {
  vpcId: 'vpc-1234567890abcde',
  availabilityZones: ['us-east-1a', 'us-east-1b'],
});
```

```javascript
// Construct a proxy for a bucket by its name (must be same account)
s3.Bucket.fromBucketName(this, 'MyBucket', 'amzn-s3-demo-bucket1');

// Construct a proxy for a bucket by its full ARN (can be another account)
s3.Bucket.fromBucketArn(this, 'MyBucket', 'arn:aws:s3:::amzn-s3-demo-bucket1');

// Construct a proxy for an existing VPC from its attribute(s)
ec2.Vpc.fromVpcAttributes(this, 'MyVpc', {
  vpcId: 'vpc-1234567890abcde',
  availabilityZones: ['us-east-1a', 'us-east-1b']
});
```

```python
# Construct a proxy for a bucket by its name (must be same account)
s3.Bucket.from_bucket_name(self, "MyBucket", "amzn-s3-demo-bucket1")

# Construct a proxy for a bucket by its full ARN (can be another account)
s3.Bucket.from_bucket_arn(self, "MyBucket", "arn:aws:s3:::amzn-s3-demo-bucket1")

# Construct a proxy for an existing VPC from its attribute(s)
ec2.Vpc.from_vpc_attributes(self, "MyVpc", vpc_id="vpc-1234567890abcdef",
    availability_zones=["us-east-1a", "us-east-1b"])
```

Let’s take a closer look at the [`Vpc.fromLookup()`](https://docs.aws.amazon.com/cdk/api/v1/docs/@aws-cdk_aws-ec2.Vpc.html#static-fromwbrlookupscope-id-options) method. Because the `ec2.Vpc` construct is complex, there are many ways you might want to select the VPC to be used with your CDK app. To address this, the VPC construct has a `fromLookup` static method (Python: `from_lookup`) that lets you look up the desired Amazon VPC by querying your AWS account at synthesis time.

To use `Vpc.fromLookup()`, the system that synthesizes the stack must have access to the account that owns the Amazon VPC. This is because the CDK Toolkit queries the account to find the right Amazon VPC at synthesis time.

Furthermore, `Vpc.fromLookup()` works only in stacks that are defined with an explicit **account** and **region** (see [Environments for the AWS CDK](https://docs.aws.amazon.com/cdk/v2/guide/environments.html)). If the AWS CDK tries to look up an Amazon VPC from an [environment-agnostic stack](https://docs.aws.amazon.com/cdk/v2/guide/stacks.html#stack-api), the CDK Toolkit doesn’t know which environment to query to find the VPC.

You must provide `Vpc.fromLookup()` attributes sufficient to uniquely identify a VPC in your AWS account. For example, there can only ever be one default VPC, so it’s sufficient to specify the VPC as the default.

**Example**  

```javascript
ec2.Vpc.fromLookup(this, 'DefaultVpc', {
  isDefault: true
});
```

```javascript
ec2.Vpc.fromLookup(this, 'DefaultVpc', {
  isDefault: true
});
```

```python
ec2.Vpc.from_lookup(self, "DefaultVpc", is_default=True)
```

You can also use the `tags` property to query for VPCs by tag. You can add tags to the Amazon VPC at the time of its creation by using AWS CloudFormation or the AWS CDK. You can edit tags at any time after creation by using the AWS Management Console, the AWS CLI, or an AWS SDK. The AWS CDK adds a **Name** tag (the name of the VPC) to the VPCs it creates. The `aws-cdk:subnet-name` and `aws-cdk:subnet-type` tags are applied to subnets, not to the VPC, so do not use them to look up a VPC.

**Example**  

```javascript
ec2.Vpc.fromLookup(this, 'TaggedVpc',
    {tags: {'Environment': 'production'}});
```

```javascript
ec2.Vpc.fromLookup(this, 'TaggedVpc',
    {tags: {'Environment': 'production'}});
```

```python
ec2.Vpc.from_lookup(self, "TaggedVpc",
    tags={"Environment": "production"})
```

Results of `Vpc.fromLookup()` are cached in the project’s `cdk.context.json` file. (See [Context values and the AWS CDK](https://docs.aws.amazon.com/cdk/v2/guide/context.html).) Commit this file to version control so that your app will continue to refer to the same Amazon VPC. This works even if you later change the attributes of your VPCs in a way that would result in a different VPC being selected. This is particularly important if you’re deploying the stack in an environment that doesn’t have access to the AWS account that defines the VPC, such as [CDK Pipelines](https://docs.aws.amazon.com/cdk/v2/guide/cdk-pipeline.html).

Although you can use an external resource anywhere you’d use a similar resource defined in your AWS CDK app, you cannot modify it. For example, calling `addToResourcePolicy` (Python: `add_to_resource_policy`) on an external `s3.Bucket` does nothing.

### Resource physical names

The logical names of resources in AWS CloudFormation are different from the names of resources that are shown in the AWS Management Console after they’re deployed by AWS CloudFormation. The AWS CDK calls these final names *physical names*.

For example, AWS CloudFormation might create the Amazon S3 bucket with the logical ID `Stack2MyBucket4DD88B4F` and the physical name `stack2MyBucket4dd88b4f-iuv1rbv9z3to`.

You can specify a physical name when creating constructs that represent resources by using the property `<resourceType>Name`. The following example creates an Amazon S3 bucket with the physical name `amzn-s3-demo-bucket`.

**Example**  

```javascript
const bucket = new s3.Bucket(this, 'MyBucket', {
  bucketName: 'amzn-s3-demo-bucket',
});
```

```javascript
const bucket = new s3.Bucket(this, 'MyBucket', {
  bucketName: 'amzn-s3-demo-bucket'
});
```

```python
bucket = s3.Bucket(self, "MyBucket", bucket_name="amzn-s3-demo-bucket")
```

Assigning physical names to resources has some disadvantages in AWS CloudFormation. Most importantly, any changes to deployed resources that require a resource replacement, such as changes to a resource’s properties that are immutable after creation, will fail if a resource has a physical name assigned. If you end up in that state, consider changing the physical name (or removing the explicit name so that AWS CloudFormation generates one), migrating or backing up the data, and using a retention policy or re-importing the resource, rather than deleting the stack, which can delete the data held by its resources. See the [AWS CloudFormation documentation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-name.html) for details.

In some cases, such as when creating an AWS CDK app with cross-environment references, physical names are required for the AWS CDK to function correctly. In those cases, if you don’t want to bother with coming up with a physical name yourself, you can let the AWS CDK name it for you. To do so, use the special value `PhysicalName.GENERATE_IF_NEEDED`, as follows.

**Example**  

```javascript
const bucket = new s3.Bucket(this, 'MyBucket', {
  bucketName: core.PhysicalName.GENERATE_IF_NEEDED,
});
```

```javascript
const bucket = new s3.Bucket(this, 'MyBucket', {
  bucketName: core.PhysicalName.GENERATE_IF_NEEDED
});
```

```python
bucket = s3.Bucket(self, "MyBucket",
                         bucket_name=core.PhysicalName.GENERATE_IF_NEEDED)
```

### Passing unique resource identifiers

Whenever possible, you should pass resources by reference, as described in the previous section. However, there are cases where you have no other choice but to refer to a resource by one of its attributes. Example use cases include the following:
- When you are using low-level AWS CloudFormation resources.
- When you need to expose resources to the runtime components of an AWS CDK application, such as when referring to Lambda functions through environment variables.

These identifiers are available as attributes on the resources, such as the following.

**Example**  

```
bucket.bucketName
lambdaFunc.functionArn
securityGroup.securityGroupId
```

```
bucket.bucketName
lambdaFunc.functionArn
securityGroup.securityGroupId
```

```
bucket.bucket_name
lambda_func.function_arn
security_group.security_group_id
```

The following example shows how to pass a generated bucket name to an AWS Lambda function.

**Example**  

```javascript
const bucket = new s3.Bucket(this, 'Bucket');

new lambda.Function(this, 'MyLambda', {
  // ...
  environment: {
    BUCKET_NAME: bucket.bucketName,
  },
});
```

```javascript
const bucket = new s3.Bucket(this, 'Bucket');

new lambda.Function(this, 'MyLambda', {
  // ...
  environment: {
    BUCKET_NAME: bucket.bucketName
  }
});
```

```python
bucket = s3.Bucket(self, "Bucket")

lambda_.Function(self, "MyLambda",
    # ...
    environment=dict(BUCKET_NAME=bucket.bucket_name))
```

### Granting permissions between resources

Higher-level constructs make least-privilege permissions achievable by offering simple, intent-based APIs to express permission requirements. For example, many constructs offer grant methods that you can use to grant an entity (such as an IAM role or user) permission to work with the resource, without having to manually create IAM permission statements.

Grant methods are available through Grants classes (such as `BucketGrants` for Amazon S3 buckets). These classes work with both L1 and L2 constructs. L2 constructs expose a `grants` property for convenience, but you can also create a Grants class directly from an L1 construct. You can combine Grants classes with [Mixins](https://docs.aws.amazon.com/cdk/v2/guide/mixins.html) to get L2-like convenience on L1 constructs.

The following example creates the permissions to allow a Lambda function’s execution role to read and write objects to a particular Amazon S3 bucket. If the Amazon S3 bucket is encrypted with an AWS KMS key, this method also grants permissions to the Lambda function’s execution role to decrypt with the key.

**Example**  

```javascript
if (bucket.grants.readWrite(func).success) {
  // ...
}
```

```javascript
if ( bucket.grants.readWrite(func).success) {
  // ...
}
```

```python
if bucket.grants.read_write(func).success:
    # ...
```

The grant methods return an `iam.Grant` object. Use the `success` attribute of the `Grant` object to determine whether the grant was effectively applied (for example, it may not have been applied on [external resources](https://docs.aws.amazon.com/cdk/v2/guide/resources.html#resources-referencing)). You can also use the `assertSuccess` (Python: `assert_success`) method of the `Grant` object to enforce that the grant was successfully applied.

If a specific grant method isn’t available for the particular use case, you can use a generic grant method to define a new grant with a specified list of actions.

The following example shows how to grant a Lambda function access to the Amazon DynamoDB `CreateBackup` action.

**Example**  

```javascript
table.grants.actions(func, 'dynamodb:CreateBackup');
```

```javascript
table.grants.actions(func, 'dynamodb:CreateBackup');
```

```python
table.grants.actions(func, "dynamodb:CreateBackup")
```

Many resources, such as Lambda functions, require a role to be assumed when executing code. A configuration property enables you to specify an `iam.IRole`. If no role is specified, the function automatically creates a role specifically for this use. You can then use grant methods on the resources to add statements to the role.

The grant methods are built using lower-level APIs for handling with IAM policies. Policies are modeled as [PolicyDocument](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_iam.PolicyDocument.html) objects. Add statements directly to roles (or a construct’s attached role) using the `addToRolePolicy` method (Python: `add_to_role_policy`), or to a resource’s policy (such as a `Bucket` policy) using the `addToResourcePolicy` (Python: `add_to_resource_policy`) method.

### Resource metrics and alarms

Many resources emit CloudWatch metrics that can be used to set up monitoring dashboards and alarms. Higher-level constructs have metric methods that let you access the metrics without looking up the correct name to use.

The following example shows how to define an alarm when the `ApproximateNumberOfMessagesNotVisible` of an Amazon SQS queue exceeds 100.

**Example**  

```javascript
import * as cw from 'aws-cdk-lib/aws-cloudwatch';
import * as sqs from 'aws-cdk-lib/aws-sqs';
import { Duration } from 'aws-cdk-lib';

const queue = new sqs.Queue(this, 'MyQueue');

const metric = queue.metricApproximateNumberOfMessagesNotVisible({
  label: 'Messages Visible (Approx)',
  period: Duration.minutes(5),
  // ...
});
metric.createAlarm(this, 'TooManyMessagesAlarm', {
  comparisonOperator: cw.ComparisonOperator.GREATER_THAN_THRESHOLD,
  threshold: 100,
  // ...
});
```

```javascript
const cw = require('aws-cdk-lib/aws-cloudwatch');
const sqs = require('aws-cdk-lib/aws-sqs');
const { Duration } = require('aws-cdk-lib');

const queue = new sqs.Queue(this, 'MyQueue');

const metric = queue.metricApproximateNumberOfMessagesNotVisible({
  label: 'Messages Visible (Approx)',
  period: Duration.minutes(5)
  // ...
});
metric.createAlarm(this, 'TooManyMessagesAlarm', {
  comparisonOperator: cw.ComparisonOperator.GREATER_THAN_THRESHOLD,
  threshold: 100
  // ...
});
```

```python
import aws_cdk.aws_cloudwatch as cw
import aws_cdk.aws_sqs as sqs
from aws_cdk import Duration

queue = sqs.Queue(self, "MyQueue")
metric = queue.metric_approximate_number_of_messages_not_visible(
    label="Messages Visible (Approx)",
    period=Duration.minutes(5),
    # ...
)
metric.create_alarm(self, "TooManyMessagesAlarm",
    comparison_operator=cw.ComparisonOperator.GREATER_THAN_THRESHOLD,
    threshold=100,
    # ...
)
```

If there is no method for a particular metric, you can use the general metric method to specify the metric name manually.

Metrics can also be added to CloudWatch dashboards. See [CloudWatch](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_cloudwatch-readme.html).

### Network traffic

In many cases, you must enable permissions on a network for an application to work, such as when the compute infrastructure needs to access the persistence layer. Resources that establish or listen for connections expose methods that enable traffic flows, including setting security group rules or network ACLs.

 [IConnectable](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2.IConnectable.html) resources have a `connections` property that is the gateway to network traffic rules configuration.

You enable data to flow on a given network path by using `allow` methods. The following example enables HTTPS connections to the web and incoming connections from the Amazon EC2 Auto Scaling group `fleet2`.

**Example**  

```javascript
import * as asg from 'aws-cdk-lib/aws-autoscaling';
import * as ec2 from 'aws-cdk-lib/aws-ec2';

// fleet1 and fleet2 are existing asg.AutoScalingGroup instances
declare const fleet1: asg.AutoScalingGroup;
declare const fleet2: asg.AutoScalingGroup;

// Allow surfing the (secure) web
fleet1.connections.allowTo(ec2.Peer.anyIpv4(), ec2.Port.tcp(443));

fleet1.connections.allowFrom(fleet2, ec2.Port.allTraffic());
```

```javascript
const ec2 = require('aws-cdk-lib/aws-ec2');

// fleet1 and fleet2 are existing AutoScalingGroup instances

// Allow surfing the (secure) web
fleet1.connections.allowTo(ec2.Peer.anyIpv4(), ec2.Port.tcp(443));

fleet1.connections.allowFrom(fleet2, ec2.Port.allTraffic());
```

```python
import aws_cdk.aws_ec2 as ec2

# fleet1 and fleet2 are existing autoscaling.AutoScalingGroup instances

# Allow surfing the (secure) web
fleet1.connections.allow_to(ec2.Peer.any_ipv4(), ec2.Port.tcp(443))

fleet1.connections.allow_from(fleet2, ec2.Port.all_traffic())
```

Certain resources have default ports associated with them. Examples include the listener of a load balancer on the public port, and the ports on which the database engine accepts connections for instances of an Amazon RDS database. In such cases, you can enforce tight network control without having to manually specify the port. To do so, use the `allowDefaultPortFrom` and `allowToDefaultPort` methods (Python: `allow_default_port_from`, `allow_to_default_port`).

The following example shows how to enable connections from any IPV4 address, and a connection from an Auto Scaling group to access a database.

**Example**  

```javascript
listener.connections.allowDefaultPortFromAnyIpv4('Allow public access');

fleet.connections.allowToDefaultPort(rdsDatabase, 'Fleet can access database');
```

```javascript
listener.connections.allowDefaultPortFromAnyIpv4('Allow public access');

fleet.connections.allowToDefaultPort(rdsDatabase, 'Fleet can access database');
```

```python
listener.connections.allow_default_port_from_any_ipv4("Allow public access")

fleet.connections.allow_to_default_port(rds_database, "Fleet can access database")
```

### Event handling

Some resources can act as event sources. Use the `addEventNotification` method (Python: `add_event_notification`) to register an event target to a particular event type emitted by the resource. In addition to this, `addXxxNotification` methods offer a simple way to register a handler for common event types.

The following example shows how to trigger a Lambda function when an object is added to an Amazon S3 bucket.

**Example**  

```javascript
import * as s3nots from 'aws-cdk-lib/aws-s3-notifications';

const handler = new lambda.Function(this, 'Handler', { /*…*/ });
const bucket = new s3.Bucket(this, 'Bucket');
bucket.addObjectCreatedNotification(new s3nots.LambdaDestination(handler));
```

```javascript
const s3nots = require('aws-cdk-lib/aws-s3-notifications');

const handler = new lambda.Function(this, 'Handler', { /*…*/ });
const bucket = new s3.Bucket(this, 'Bucket');
bucket.addObjectCreatedNotification(new s3nots.LambdaDestination(handler));
```

```python
import aws_cdk.aws_s3_notifications as s3_nots

handler = lambda_.Function(self, "Handler", ...)
bucket = s3.Bucket(self, "Bucket")
bucket.add_object_created_notification(s3_nots.LambdaDestination(handler))
```

## Options / Props

### Removal policies

Resources that maintain persistent data, such as databases, Amazon S3 buckets, and Amazon ECR registries, have a *removal policy*. The removal policy indicates whether to delete persistent objects when the AWS CDK stack that contains them is destroyed. The values specifying the removal policy are available through the `RemovalPolicy` enumeration in the AWS CDK `core` module.

> [!NOTE]
> Resources besides those that store data persistently might also have a `removalPolicy` that is used for a different purpose. For example, a Lambda function version uses a `removalPolicy` attribute to determine whether a given version is retained when a new version is deployed. These have different meanings and defaults compared to the removal policy on an Amazon S3 bucket or DynamoDB table.

| Value | Meaning | 
| --- | --- | 
|  `RemovalPolicy.RETAIN`  | Keep the contents of the resource when destroying the stack (default). The resource is orphaned from the stack and must be deleted manually. If you attempt to re-deploy the stack while the resource still exists, you will receive an error message due to a name conflict. | 
|  `RemovalPolicy.DESTROY`  | The resource will be destroyed along with the stack. | 

 AWS CloudFormation does not remove Amazon S3 buckets that contain files even if their removal policy is set to `DESTROY`. Attempting to do so is an AWS CloudFormation error. To have the AWS CDK delete all files from the bucket before destroying it, set the bucket’s `autoDeleteObjects` property to `true`.

Following is an example of creating an Amazon S3 bucket with `RemovalPolicy` of `DESTROY` and `autoDeleteOjbects` set to `true`.

**Example**  

```javascript
import * as cdk from 'aws-cdk-lib';
import { Construct } from 'constructs';
import * as s3 from 'aws-cdk-lib/aws-s3';

export class CdkTestStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    const bucket = new s3.Bucket(this, 'Bucket', {
      removalPolicy: cdk.RemovalPolicy.DESTROY,
      autoDeleteObjects: true
    });
  }
}
```

```javascript
const cdk = require('aws-cdk-lib');
const s3 = require('aws-cdk-lib/aws-s3');

class CdkTestStack extends cdk.Stack {
  constructor(scope, id, props) {
    super(scope, id, props);

    const bucket = new s3.Bucket(this, 'Bucket', {
      removalPolicy: cdk.RemovalPolicy.DESTROY,
      autoDeleteObjects: true
    });
  }
}

module.exports = { CdkTestStack }
```

```python
import aws_cdk as cdk
import aws_cdk.aws_s3 as s3
from constructs import Construct

class CdkTestStack(cdk.Stack):
    def __init__(self, scope: Construct, id: str, **kwargs):
        super().__init__(scope, id, **kwargs)

        bucket = s3.Bucket(self, "Bucket",
            removal_policy=cdk.RemovalPolicy.DESTROY,
            auto_delete_objects=True)
```

You can also apply a removal policy directly to the underlying AWS CloudFormation resource via the `applyRemovalPolicy()` method. This method is available on some stateful resources that do not have a `removalPolicy` property in their L2 resource’s props. Examples include the following:
- AWS CloudFormation stacks
- Amazon Cognito user pools
- Amazon DocumentDB database instances
- Amazon EC2 volumes
- Amazon OpenSearch Service domains
- Amazon FSx file systems
- Amazon SQS queues

**Example**  

```javascript
const resource = bucket.node.findChild('Resource') as cdk.CfnResource;
resource.applyRemovalPolicy(cdk.RemovalPolicy.DESTROY);
```

```javascript
const resource = bucket.node.findChild('Resource');
resource.applyRemovalPolicy(cdk.RemovalPolicy.DESTROY);
```

```python
resource = bucket.node.find_child('Resource')
resource.apply_removal_policy(cdk.RemovalPolicy.DESTROY);
```

> [!NOTE]
> The AWS CDK’s `RemovalPolicy` translates to AWS CloudFormation’s `DeletionPolicy`. However, the default in AWS CDK is to retain the data, which is the opposite of the AWS CloudFormation default.

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/resources.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/resources.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Corrected from the official docs: (1) the source's imports use the v1 packages (`@aws-cdk/aws-*`, `@aws-cdk/core`, `aws_cdk.core`); they were rewritten to the v2 forms (`aws-cdk-lib/aws-*`, `aws-cdk-lib`, `aws_cdk`, `constructs`), per migrating-v2.md. (2) Python `lambda.Function` uses the reserved word `lambda`; it is written `lambda_.Function` (module alias `aws_cdk.aws_lambda as lambda_`), and the omitted required settings are marked `# ...`. (3) "Network traffic": `Port.AllTraffic()` does not exist (it is `Port.allTraffic()`); `new` was removed from the static factory `Peer.anyIpv4()` and from the `AutoScalingGroup` calls (the fleets are now declared as existing instances); `new ec2.Port({ fromPort: 443, toPort: 443 })` lacks the required `protocol`, so `ec2.Port.tcp(443)` is used; Python's undefined `PortProps` is replaced by `ec2.Port.tcp(443)`. (4) Python `cdk.stack` is `cdk.Stack`, and `Construct` is imported from `constructs`. (5) The "Resource physical names" paragraph said that deleting the stack is the only solution; it now lists alternatives, since deletion can remove data.
- Dropped languages: csharp, go, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened some language tabs into consecutive unlabeled blocks. Only the blocks for JavaScript / TypeScript, Python and shell were kept; the Java, C# and Go blocks, their one-line labels and their one-line prose were omitted.
- The "Removal policies" section is placed under `## Options / Props` because it holds the page's only table; its order within the page is unchanged (it is the last section).
- The Java getter-method sentence of "Passing unique resource identifiers" and the untagged C# and Go attribute blocks were omitted.
- Caution: `RemovalPolicy.DESTROY` deletes the resource, and the data it holds, when the stack is deleted (see the Removal policies table in `resources.md`: `RETAIN` is the default and keeps the resource). Use `RETAIN` or a snapshot policy for data you cannot recreate.
- Caution: the "Network traffic" examples (`Peer.anyIpv4()` on port 443 and `allowDefaultPortFromAnyIpv4('Allow public access')`) open traffic to any IPv4 address. They illustrate the API; restrict the peer or port to what the workload needs.
- Distance: CloudFormation templates themselves are covered by aws-cloudformation; Google Cloud IaC is gcp-iac.
- Corrected from the official docs (round 2): `SecurityGroup` has no `groupArn`; the example uses `securityGroup.securityGroupId` (Python: `security_group.security_group_id`). `Vpc.fromVpcAttributes` requires `availabilityZones`, which was added. The `aws-cdk:subnet-name` / `aws-cdk:subnet-type` tags belong to subnets, not VPCs, so the `fromLookup` tag example now searches a tag (`Environment`) that you apply to the VPC yourself. The `Ec2Service` examples now pass the required `taskDefinition` (an `Ec2TaskDefinition`).
- Corrected from the official docs (round 3): the `Ec2TaskDefinition` in the `Ec2Service` examples had no container, which fails synthesis; an `addContainer` (Python: `add_container`) call with an image and `memoryLimitMiB` was added.

## Related

- [core-concepts](./README.md)
- [Supported programming languages for the AWS CDK](./languages.md)
- [The AWS CDK libraries](./libraries.md)
- [AWS CDK projects](./projects.md)
- [AWS CDK apps](./apps.md)
- [Introduction to AWS CDK stacks](./stacks.md)
- [Introduction to AWS CDK stages](./stages.md)
- [AWS CDK Constructs](./constructs.md)
- [Mixins](./mixins.md)
- [Facades](./facades.md)
- [Environments for the AWS CDK](./environments.md)
- [AWS CDK bootstrapping](./bootstrapping.md)
- [Identifiers and the AWS CDK](./identifiers.md)

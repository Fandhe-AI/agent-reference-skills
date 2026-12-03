---
source: https://docs.aws.amazon.com/cdk/v2/guide/cfn-layer.html
---

# Customize constructs from the AWS Construct Library

## Signature / Usage

Customize constructs from the AWS Construct Library through Mixins, Facades, escape hatches, raw overrides, and custom resources.

### Use Mixins to add features to L1 constructs

Mixins let you add high-level features to L1 constructs without needing a full L2 construct. This is useful when an L2 construct is not available for a service, or when you want to use L1 constructs with specific features that are normally only available through L2 constructs.

For example, you can add auto-delete behavior to an L1 `CfnBucket`, which normally requires the L2 `Bucket` construct:

**Example**

```javascript
import * as cdk from 'aws-cdk-lib';
import * as s3 from 'aws-cdk-lib/aws-s3';

const bucket = new s3.CfnBucket(this, 'MyBucket');
bucket.cfnOptions.deletionPolicy = cdk.CfnDeletionPolicy.DELETE;

// Add auto-delete objects behavior using a Mixin
bucket.with(new s3.mixins.BucketAutoDeleteObjects());
```

```javascript
const cdk = require('aws-cdk-lib');
const s3 = require('aws-cdk-lib/aws-s3');

const bucket = new s3.CfnBucket(this, 'MyBucket');
bucket.cfnOptions.deletionPolicy = cdk.CfnDeletionPolicy.DELETE;

// Add auto-delete objects behavior using a Mixin
bucket.with(new s3.mixins.BucketAutoDeleteObjects());
```

```python
import aws_cdk as cdk
import aws_cdk.aws_s3 as s3

bucket = s3.CfnBucket(self, "MyBucket")
bucket.cfn_options.deletion_policy = cdk.CfnDeletionPolicy.DELETE

# Add auto-delete objects behavior using a Mixin
bucket.with_(s3.mixins.BucketAutoDeleteObjects())
```

Mixins are available through the `mixins` namespace of each service module. You can combine Mixins with [Facades](https://docs.aws.amazon.com/cdk/v2/guide/cfn-layer.html#develop-customize-facades) to also get permissions and other integrations on L1 constructs. For more information about Mixins, see [Mixins](https://docs.aws.amazon.com/cdk/v2/guide/mixins.html).

### Use Facades for integrations on L1 constructs

Facades are resource-specific classes that provide integrations — such as permissions, metrics, and reflections — for both L1 and L2 constructs. The most common Facades are Grants classes, which provide intent-based permission methods.

You can use Facades directly on L1 constructs without wrapping them in an L2:

**Example**

```javascript
import * as s3 from 'aws-cdk-lib/aws-s3';
import * as iam from 'aws-cdk-lib/aws-iam';

const bucket = new s3.CfnBucket(this, 'MyBucket');
const role = new iam.Role(this, 'MyRole', {
  assumedBy: new iam.ServicePrincipal('lambda.amazonaws.com'),
});

// Use the Grants Facade directly on the L1 construct
s3.BucketGrants.fromBucket(bucket).read(role);
```

```javascript
const s3 = require('aws-cdk-lib/aws-s3');
const iam = require('aws-cdk-lib/aws-iam');

const bucket = new s3.CfnBucket(this, 'MyBucket');
const role = new iam.Role(this, 'MyRole', {
  assumedBy: new iam.ServicePrincipal('lambda.amazonaws.com'),
});

// Use the Grants Facade directly on the L1 construct
s3.BucketGrants.fromBucket(bucket).read(role);
```

```python
import aws_cdk.aws_s3 as s3
import aws_cdk.aws_iam as iam

bucket = s3.CfnBucket(self, "MyBucket")
role = iam.Role(self, "MyRole",
    assumed_by=iam.ServicePrincipal("lambda.amazonaws.com"),
)

# Use the Grants Facade directly on the L1 construct
s3.BucketGrants.from_bucket(bucket).read(role)
```

For more information about Facades, see [Facades](https://docs.aws.amazon.com/cdk/v2/guide/facades.html).

When Mixins and Facades don’t cover your use case, you can use escape hatches and raw overrides to customize constructs at a lower level.

### Use escape hatches

The AWS Construct Library provides [constructs](https://docs.aws.amazon.com/cdk/v2/guide/constructs.html) of varying levels of abstraction.

At the highest level, your AWS CDK application and the stacks in it are themselves abstractions of your entire cloud infrastructure, or significant chunks of it. They can be parameterized to deploy them in different environments or for different needs.

Abstractions are powerful tools for designing and implementing cloud applications. The AWS CDK gives you the power not only to build with its abstractions, but also to create new abstractions. Using the existing open-source L2 and L3 constructs as guidance, you can build your own L2 and L3 constructs to reflect your own organization’s best practices and opinions.

No abstraction is perfect, and even good abstractions cannot cover every possible use case. During development, you may find a construct that almost fits your needs, requiring a small or large customization.

For this reason, the AWS CDK provides ways to *break out* of the construct model. This includes moving to a lower-level abstraction or to a different model entirely. Escape hatches let you *escape* the AWS CDK paradigm and customize it in ways that suit your needs. Then, you can wrap your changes in a new construct to abstract away the underlying complexity and provide a clean API for other developers.

The following are examples of situations where you can use escape hatches:
- An AWS service feature is available through AWS CloudFormation, but there are no L2 constructs for it.
- An AWS service feature is available through AWS CloudFormation, and there are L2 constructs for the service, but these don’t yet expose the feature. Because L2 constructs are curated by the CDK team, they may not be immediately available for new features.
- The feature is not yet available through AWS CloudFormation at all.

  To determine whether a feature is available through AWS CloudFormation, see [AWS Resource and Property Types Reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html).

#### Develop escape hatches for L1 constructs

If L2 constructs are not available for the service, you can use the automatically generated L1 constructs. These resources can be recognized by their name starting with `Cfn`, such as `CfnBucket` or `CfnRole`. You instantiate them exactly as you would use the equivalent AWS CloudFormation resource.

For example, to instantiate a low-level Amazon S3 bucket L1 with analytics enabled, you would write something like the following.

**Example**

```javascript
new s3.CfnBucket(this, 'amzn-s3-demo-bucket', {
  analyticsConfigurations: [
    {
      id: 'Config',
      // ...
    }
  ]
});
```

```javascript
new s3.CfnBucket(this, 'amzn-s3-demo-bucket', {
  analyticsConfigurations: [
    {
      id: 'Config'
      // ...
    }
  ]
});
```

Adapted (not in the official docs): the keyword argument is written `analytics_configurations=[` (the source has `analytics_configurations: [`, which is not valid Python).

```python
s3.CfnBucket(self, "amzn-s3-demo-bucket",
    analytics_configurations=[
        dict(id="Config",
             # ...
             )
    ]
)
```

There might be rare cases where you want to define a resource that doesn’t have a corresponding `CfnXxx` class. This could be a new resource type that hasn’t yet been published in the AWS CloudFormation resource specification. In cases like this, you can instantiate the `cdk.CfnResource` directly and specify the resource type and properties. This is shown in the following example.

**Example**

```javascript
new cdk.CfnResource(this, 'amzn-s3-demo-bucket', {
  type: 'AWS::S3::Bucket',
  properties: {
    // Note the PascalCase here! These are CloudFormation identifiers.
    AnalyticsConfigurations: [
      {
        Id: 'Config',
        // ...
      }
    ]
  }
});
```

```javascript
new cdk.CfnResource(this, 'amzn-s3-demo-bucket', {
  type: 'AWS::S3::Bucket',
  properties: {
    // Note the PascalCase here! These are CloudFormation identifiers.
    AnalyticsConfigurations: [
      {
        Id: 'Config'
        // ...
      }
    ]
  }
});
```

Adapted (not in the official docs): the `properties` value is a dictionary literal `{...}` instead of `dict(...)` with `"Key": value` entries, which is not valid Python.

```python
cdk.CfnResource(self, 'amzn-s3-demo-bucket',
  type="AWS::S3::Bucket",
  properties={
    # Note the PascalCase here! These are CloudFormation identifiers.
    "AnalyticsConfigurations": [
      {
        "Id": "Config",
        # ...
      }
    ]
  }
)
```

#### Develop escape hatches for L2 constructs

If an L2 construct is missing a feature or you’re trying to work around an issue, you can modify the L1 construct that’s encapsulated by the L2 construct.

All L2 constructs contain within them the corresponding L1 construct. For example, the high-level `Bucket` construct wraps the low-level `CfnBucket` construct. Because the `CfnBucket` corresponds directly to the AWS CloudFormation resource, it exposes all features that are available through AWS CloudFormation.

The basic approach to get access to the L1 construct is to use `construct.node.defaultChild` (Python: `default_child`), cast it to the right type (if necessary), and modify its properties. Again, let’s take the example of a `Bucket`.

**Example**

Adapted (not in the official docs): the L1 property is `analyticsConfigurations` (the source has the singular `analyticsConfiguration`).

```javascript
// Get the CloudFormation resource
const cfnBucket = bucket.node.defaultChild as s3.CfnBucket;

// Change its properties
cfnBucket.analyticsConfigurations = [
  {
    id: 'Config',
    // ...
  }
];
```

Adapted (not in the official docs): the L1 property is `analyticsConfigurations` (the source has the singular `analyticsConfiguration`).

```javascript
// Get the CloudFormation resource
const cfnBucket = bucket.node.defaultChild;

// Change its properties
cfnBucket.analyticsConfigurations = [
  {
    id: 'Config'
    // ...
  }
];
```

Adapted (not in the official docs): the L1 property is `analytics_configurations` (the source has the singular `analytics_configuration`).

```python
# Get the CloudFormation resource
cfn_bucket = bucket.node.default_child

# Change its properties
cfn_bucket.analytics_configurations = [
    {
        "id": "Config",
        # ...
    }
]
```

You can also use this object to change AWS CloudFormation options such as `Metadata` and `UpdatePolicy`.

**Example**

```javascript
cfnBucket.cfnOptions.metadata = {
  MetadataKey: 'MetadataValue'
};
```

```python
cfn_bucket.cfn_options.metadata = {
    "MetadataKey": "MetadataValue"
}
```

### Use un-escape hatches

The AWS CDK also provides the capability to go *up* an abstraction level, which we might refer to as an "un-escape" hatch. If you have an L1 construct, such as `CfnBucket`, you can create a new L2 construct (`Bucket` in this case) to wrap the L1 construct.

This is convenient when you create an L1 resource but want to use it with a construct that requires an L2 resource.

> [!TIP]
> If you only need permissions or other integrations on an L1 construct, you don’t need to wrap it in an L2. Use [Facades](https://docs.aws.amazon.com/cdk/v2/guide/facades.html) like Grants classes directly on the L1 instead — for example, `BucketGrants.fromBucket(cfnBucket).read(role)`.

You move to the higher abstraction level using a static method on the L2 class called `.fromCfnXxxxx()`--for example, `Bucket.fromCfnBucket()` for Amazon S3 buckets. The L1 resource is the only parameter.

**Example**

```javascript
b1 = new s3.CfnBucket(this, "buck09", { ... });
b2 = s3.Bucket.fromCfnBucket(b1);
```

```javascript
b1 = new s3.CfnBucket(this, "buck09", { ...} );
b2 = s3.Bucket.fromCfnBucket(b1);
```

Adapted (not in the official docs): `from_cfn_bucket` is called on `s3.Bucket` (the source calls `s3.from_cfn_bucket` with a leading space).

```python
b1 = s3.CfnBucket(self, "buck09", ...)
b2 = s3.Bucket.from_cfn_bucket(b1)
```

L2 constructs created from L1 constructs are proxy objects that refer to the L1 resource, similar to those created from resource names, ARNs, or lookups. Modifications to these constructs do not affect the final synthesized AWS CloudFormation template (since you have the L1 resource, however, you can modify that instead). For more information on proxy objects, see [Referencing resources in your AWS account](https://docs.aws.amazon.com/cdk/v2/guide/resources.html#resources-external).

To avoid confusion, do not create multiple L2 constructs that refer to the same L1 construct. For example, if you extract the `CfnBucket` from a `Bucket` using the technique in the [previous section](https://docs.aws.amazon.com/cdk/v2/guide/cfn-layer.html#develop-customize-escape-l2), you shouldn’t create a second `Bucket` instance by calling `Bucket.fromCfnBucket()` with that `CfnBucket`. It actually works as you’d expect (only one ` AWS::S3::Bucket` is synthesized) but it makes your code more difficult to maintain.

### Use raw overrides

If there are properties that are missing from the L1 construct, you can bypass all typing using raw overrides. This also makes it possible to delete synthesized properties.

Use one of the `addOverride` methods (Python: `add_override`) methods, as shown in the following example.

**Example**

```javascript
// Get the CloudFormation resource
const cfnBucket = bucket.node.defaultChild as s3.CfnBucket;

// Use dot notation to address inside the resource template fragment
cfnBucket.addOverride('Properties.VersioningConfiguration.Status', 'NewStatus');
cfnBucket.addDeletionOverride('Properties.VersioningConfiguration.Status');

// use index (0 here) to address an element of a list
cfnBucket.addOverride('Properties.Tags.0.Value', 'NewValue');
cfnBucket.addDeletionOverride('Properties.Tags.0');

// addPropertyOverride is a convenience function for paths starting with "Properties."
cfnBucket.addPropertyOverride('VersioningConfiguration.Status', 'NewStatus');
cfnBucket.addPropertyDeletionOverride('VersioningConfiguration.Status');
cfnBucket.addPropertyOverride('Tags.0.Value', 'NewValue');
cfnBucket.addPropertyDeletionOverride('Tags.0');
```

```javascript
// Get the CloudFormation resource
const cfnBucket = bucket.node.defaultChild ;

// Use dot notation to address inside the resource template fragment
cfnBucket.addOverride('Properties.VersioningConfiguration.Status', 'NewStatus');
cfnBucket.addDeletionOverride('Properties.VersioningConfiguration.Status');

// use index (0 here) to address an element of a list
cfnBucket.addOverride('Properties.Tags.0.Value', 'NewValue');
cfnBucket.addDeletionOverride('Properties.Tags.0');

// addPropertyOverride is a convenience function for paths starting with "Properties."
cfnBucket.addPropertyOverride('VersioningConfiguration.Status', 'NewStatus');
cfnBucket.addPropertyDeletionOverride('VersioningConfiguration.Status');
cfnBucket.addPropertyOverride('Tags.0.Value', 'NewValue');
cfnBucket.addPropertyDeletionOverride('Tags.0');
```

```python
# Get the CloudFormation resource
cfn_bucket = bucket.node.default_child

# Use dot notation to address inside the resource template fragment
cfn_bucket.add_override("Properties.VersioningConfiguration.Status", "NewStatus")
cfn_bucket.add_deletion_override("Properties.VersioningConfiguration.Status")

# use index (0 here) to address an element of a list
cfn_bucket.add_override("Properties.Tags.0.Value", "NewValue")
cfn_bucket.add_deletion_override("Properties.Tags.0")

# addPropertyOverride is a convenience function for paths starting with "Properties."
cfn_bucket.add_property_override("VersioningConfiguration.Status", "NewStatus")
cfn_bucket.add_property_deletion_override("VersioningConfiguration.Status")
cfn_bucket.add_property_override("Tags.0.Value", "NewValue")
cfn_bucket.add_property_deletion_override("Tags.0")
```

### Use custom resources

If the feature isn’t available through AWS CloudFormation, but only through a direct API call, you must write an AWS CloudFormation Custom Resource to make the API call you need. You can use the AWS CDK to write custom resources and wrap them into a regular construct interface. From the perspective of a consumer of your construct, the experience will feel native.

Building a custom resource involves writing a Lambda function that responds to a resource’s `CREATE`, `UPDATE`, and `DELETE` lifecycle events. If your custom resource needs to make only a single API call, consider using the [AwsCustomResource](https://github.com/awslabs/aws-cdk/tree/master/packages/%40aws-cdk/custom-resources). This makes it possible to perform arbitrary SDK calls during an AWS CloudFormation deployment. Otherwise, you should write your own Lambda function to perform the work you need to get done.

The subject is too broad to cover completely here, but the following links should get you started:
- [Custom Resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-custom-resources.html)
- [Custom-Resource Example](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/custom-resource/)
- For a more fully fledged example, see the [DnsValidatedCertificate](https://github.com/awslabs/aws-cdk/blob/master/packages/@aws-cdk/aws-certificatemanager/lib/dns-validated-certificate.ts) class in the CDK standard library. This is implemented as a custom resource.

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/cfn-layer.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/cfn-layer.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Dropped languages: csharp, go, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened the language tabs into consecutive unlabeled blocks. Only the blocks for JavaScript / TypeScript, Python and shell were kept; the blocks of the dropped languages and their one-line labels or prose were omitted.
- Mechanical change (MD051): in-page fragment links were made absolute URLs of this page; the wording is unchanged.
- Distance: CloudFormation templates themselves are covered by aws-cloudformation; Google Cloud IaC is gcp-iac.
- Distance: AWS Lambda here is the AWS service; for Cloudflare Workers, Vercel Functions and Google Cloud Run functions see the `cloudflare-workers`, `vercel` and `gcp-run` skills.
- Corrected from the official docs: the L1 property is `analyticsConfigurations` (Python `analytics_configurations`), not the singular form, in the escape hatch examples. The Python keyword-argument syntax, the `properties` dictionary literal and `s3.Bucket.from_cfn_bucket(b1)` were fixed as well.

## Related

- [developing-cdk-applications](./README.md)
- [Configure environments to use with the AWS CDK](./configure-env.md)
- [Define permissions for L2 constructs with the AWS CDK](./define-iam-l2.md)
- [AWS CDK validation at synthesis time](./policy-validation-synthesis.md)
- [Configure constructs with CDK Blueprints](./blueprints.md)
- [Testing AWS CDK applications](./testing.md)
- [Get a value from an environment variable](./get-env-var.md)
- [Use CloudFormation parameters to get a CloudFormation value](./get-cfn-param.md)
- [Import an existing AWS CloudFormation template](./use-cfn-template.md)
- [Get a value from the Systems Manager Parameter Store](./get-ssm-value.md)
- [Get a value from AWS Secrets Manager](./get-secrets-manager-value.md)
- [Set a CloudWatch alarm](./how-to-set-cw-alarm.md)
- [Save and retrieve context variable values](./get-context-var.md)
- [Use resources from the AWS CloudFormation Public Registry](./use-cfn-public-registry.md)
- [Best practices for developing and deploying cloud infrastructure with the AWS CDK](./best-practices.md)
- [AWS CDK Constructs](../core-concepts/constructs.md)
- [Facades](../core-concepts/facades.md)
- [Mixins](../core-concepts/mixins.md)
- [Resources and the AWS CDK](../core-concepts/resources.md)

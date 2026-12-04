---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib-readme.html
---

# AWS Cloud Development Kit Library (part 2 of 2)

## Signature / Usage

### AWS CloudFormation features

#### Mappings

CloudFormation [mappings][cfn-mappings] are created and queried using the
`CfnMappings` class:

```ts
const regionTable = new CfnMapping(this, 'RegionTable', {
  mapping: {
    'us-east-1': {
      regionName: 'US East (N. Virginia)',
      // ...
    },
    'us-east-2': {
      regionName: 'US East (Ohio)',
      // ...
    },
    // ...
  }
});

regionTable.findInMap(Aws.REGION, 'regionName')
```

This will yield the following template:

```yaml
Mappings:
  RegionTable:
    us-east-1:
      regionName: US East (N. Virginia)
    us-east-2:
      regionName: US East (Ohio)
```

Mappings can also be synthesized "lazily"; lazy mappings will only render a "Mappings"
section in the synthesized CloudFormation template if some `findInMap` call is unable to
immediately return a concrete value due to one or both of the keys being unresolved tokens
(some value only available at deploy-time).

For example, the following code will not produce anything in the "Mappings" section. The
call to `findInMap` will be able to resolve the value during synthesis and simply return
`'US East (Ohio)'`.

```ts
const regionTable = new CfnMapping(this, 'RegionTable', {
  mapping: {
    'us-east-1': {
      regionName: 'US East (N. Virginia)',
    },
    'us-east-2': {
      regionName: 'US East (Ohio)',
    },
  },
  lazy: true,
});

regionTable.findInMap('us-east-2', 'regionName');
```

On the other hand, the following code will produce the "Mappings" section shown above,
since the top-level key is an unresolved token. The call to `findInMap` will return a token that resolves to
`{ "Fn::FindInMap": [ "RegionTable", { "Ref": "AWS::Region" }, "regionName" ] }`.

```ts
declare const regionTable: CfnMapping;

regionTable.findInMap(Aws.REGION, 'regionName');
```

An optional default value can also be passed to `findInMap`. If either key is not found in the map and the mapping is lazy, `findInMap` will return the default value and not render the mapping.
If the mapping is not lazy or either key is an unresolved token, the call to `findInMap` will return a token that resolves to
`{ "Fn::FindInMap": [ "MapName", "TopLevelKey", "SecondLevelKey", { "DefaultValue": "DefaultValue" } ] }`, and the mapping will be rendered.
Note that the `AWS::LanguageExtentions` transform is added to enable the default value functionality.

For example, the following code will again not produce anything in the "Mappings" section. The
call to `findInMap` will be able to resolve the value during synthesis and simply return
`'Region not found'`.

```ts
const regionTable = new CfnMapping(this, 'RegionTable', {
  mapping: {
    'us-east-1': {
      regionName: 'US East (N. Virginia)',
    },
    'us-east-2': {
      regionName: 'US East (Ohio)',
    },
  },
  lazy: true,
});

regionTable.findInMap('us-west-1', 'regionName', 'Region not found');
```

[cfn-mappings]: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/mappings-section-structure.html

#### Dynamic References

CloudFormation supports [dynamically resolving][cfn-dynamic-references] values
for SSM parameters (including secure strings) and Secrets Manager. Encoding such
references is done using the `CfnDynamicReference` class:

```ts
new CfnDynamicReference(
  CfnDynamicReferenceService.SECRETS_MANAGER,
  'secret-id:secret-string:json-key:version-stage:version-id',
);
```

[cfn-dynamic-references]: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/dynamic-references.html

### RemovalPolicies

The `RemovalPolicies` class provides a convenient way to manage removal policies for AWS CDK resources within a construct scope. It allows you to apply removal policies to multiple resources at once, with options to include or exclude specific resource types.

```typescript
declare const scope: Construct;
declare const parent: Construct;
declare const bucket: s3.CfnBucket;

// Apply DESTROY policy to all resources in a scope
RemovalPolicies.of(scope).destroy();

// Apply RETAIN policy to all resources in a scope
RemovalPolicies.of(scope).retain();

// Apply SNAPSHOT policy to all resources in a scope
RemovalPolicies.of(scope).snapshot();

// Apply RETAIN_ON_UPDATE_OR_DELETE policy to all resources in a scope
RemovalPolicies.of(scope).retainOnUpdateOrDelete();

// Apply RETAIN policy only to specific resource types
RemovalPolicies.of(parent).retain({
  applyToResourceTypes: [
    'AWS::DynamoDB::Table',
    bucket.cfnResourceType, // 'AWS::S3::Bucket'
    rds.CfnDBInstance.CFN_RESOURCE_TYPE_NAME, // 'AWS::RDS::DBInstance'
  ],
});

// Apply SNAPSHOT policy excluding specific resource types
RemovalPolicies.of(scope).snapshot({
  excludeResourceTypes: ['AWS::Test::Resource'],
});
```

#### RemovalPolicies vs MissingRemovalPolicies

CDK provides two different classes for managing removal policies:

- RemovalPolicies: Always applies the specified removal policy, overriding any existing policies.
- MissingRemovalPolicies: Applies the removal policy only to resources that don't already have a policy set.

```typescript
// Override any existing policies
RemovalPolicies.of(scope).retain();

// Only apply to resources without existing policies
MissingRemovalPolicies.of(scope).retain();
```

#### Aspect Priority

Both RemovalPolicies and MissingRemovalPolicies are implemented as [Aspects](#aspects). You can control the order in which they're applied using the priority parameter:

```typescript
declare const stack: Stack;

// Apply in a specific order based on priority
RemovalPolicies.of(stack).retain({ priority: 100 });
RemovalPolicies.of(stack).destroy({ priority: 200 }); // This will override the RETAIN policy
```

For RemovalPolicies, the policies are applied in order of aspect execution, with the last applied policy overriding previous ones. The priority only affects the order in which aspects are applied during synthesis.

##### Note

When using MissingRemovalPolicies with priority, a warning will be issued as this can lead to unexpected behavior. This is because MissingRemovalPolicies only applies to resources without existing policies, making priority less relevant.

#### Template Options & Transform

CloudFormation templates support a number of options, including which Macros or
[Transforms][cfn-transform] to use when deploying the stack. Those can be
configured using the `stack.templateOptions` property:

```ts
const stack = new Stack(app, 'StackName');

stack.templateOptions.description = 'This will appear in the AWS console';
stack.templateOptions.transforms = ['AWS::Serverless-2016-10-31'];
stack.templateOptions.metadata = {
  metadataKey: 'MetadataValue',
};
```

[cfn-transform]: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/transform-section-structure.html

#### Emitting Raw Resources

The `CfnResource` class allows emitting arbitrary entries in the
[Resources][cfn-resources] section of the CloudFormation template.

```ts
new CfnResource(this, 'ResourceId', {
  type: 'AWS::S3::Bucket',
  properties: {
    BucketName: 'amzn-s3-demo-bucket'
  },
});
```

As for any other resource, the logical ID in the CloudFormation template will be
generated by the AWS CDK, but the type and properties will be copied verbatim in
the synthesized template.

[cfn-resources]: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resources-section-structure.html

#### Including raw CloudFormation template fragments

When migrating a CloudFormation stack to the AWS CDK, it can be useful to
include fragments of an existing template verbatim in the synthesized template.
This can be achieved using the `CfnInclude` class.

```ts
new CfnInclude(this, 'ID', {
  template: {
    Resources: {
      Bucket: {
        Type: 'AWS::S3::Bucket',
        Properties: {
          BucketName: 'amzn-s3-demo-bucket'
        }
      }
    }
  },
});
```

#### Termination Protection

You can prevent a stack from being accidentally deleted by enabling termination
protection on the stack. If a user attempts to delete a stack with termination
protection enabled, the deletion fails and the stack--including its status--remains
unchanged. Enabling or disabling termination protection on a stack sets it for any
nested stacks belonging to that stack as well. You can enable termination protection
on a stack by setting the `terminationProtection` prop to `true`.

```ts
const stack = new Stack(app, 'StackName', {
  terminationProtection: true,
});
```

You can also set termination protection with the setter after you've instantiated the stack.

```ts
const stack = new Stack(app, 'StackName', {});
stack.terminationProtection = true;
```

By default, termination protection is disabled.

#### Description

You can add a description of the stack in the same way as `StackProps`.

```ts
const stack = new Stack(app, 'StackName', {
  description: 'This is a description.',
});
```

#### Receiving CloudFormation Stack Events

You can add one or more SNS Topic ARNs to any Stack:

```ts
const stack = new Stack(app, 'StackName', {
  notificationArns: ['arn:aws:sns:us-east-1:123456789012:Topic'],
});
```

Stack events will be sent to any SNS Topics in this list. These ARNs are added to those specified using
the `--notification-arns` command line option.

Note that in order to do delete notification ARNs entirely, you must pass an empty array ([]) instead of omitting it.
If you omit the property, no action on existing ARNs will take place.

> [!NOTE]
> Adding the `notificationArns` property (or using the `--notification-arns` CLI options) will **override**
> any existing ARNs configured on the stack. If you have an external system managing notification ARNs,
> either migrate to use this mechanism, or avoid specfying notification ARNs with the CDK.

#### CfnJson

`CfnJson` allows you to postpone the resolution of a JSON blob from
deployment-time. This is useful in cases where the CloudFormation JSON template
cannot express a certain value.

A common example is to use `CfnJson` in order to render a JSON map which needs
to use intrinsic functions in keys. Since JSON map keys must be strings, it is
impossible to use intrinsics in keys and `CfnJson` can help.

The following example defines an IAM role which can only be assumed by
principals that are tagged with a specific tag.

```ts
const tagParam = new CfnParameter(this, 'TagName');

const stringEquals = new CfnJson(this, 'ConditionJson', {
  value: {
    [`aws:PrincipalTag/${tagParam.valueAsString}`]: true,
  },
});

const principal = new iam.AccountRootPrincipal().withConditions({
  StringEquals: stringEquals,
});

new iam.Role(this, 'MyRole', { assumedBy: principal });
```

**Explanation**: since in this example we pass the tag name through a parameter, it
can only be resolved during deployment. The resolved value can be represented in
the template through a `{ "Ref": "TagName" }`. However, since we want to use
this value inside a [`aws:PrincipalTag/TAG-NAME`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-principaltag)
IAM operator, we need it in the *key* of a `StringEquals` condition. JSON keys
*must be* strings, so to circumvent this limitation, we use `CfnJson`
to "delay" the rendition of this template section to deploy-time. This means
that the value of `StringEquals` in the template will be `{ "Fn::GetAtt": [ "ConditionJson", "Value" ] }`, and will only "expand" to the operator we synthesized during deployment.

#### Stack Resource Limit

When deploying to AWS CloudFormation, it needs to keep in check the amount of resources being added inside a Stack. Currently it's possible to check the limits in the [AWS CloudFormation quotas](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-limits.html) page.

It's possible to synthesize the project with more Resources than the allowed (or even reduce the number of Resources).

Set the context key `@aws-cdk/core:stackResourceLimit` with the proper value, being 0 for disable the limit of resources.

#### Template Indentation

The AWS CloudFormation templates generated by CDK include indentation by default.
Indentation makes the templates more readable, but also increases their size,
and CloudFormation templates cannot exceed 1MB.

It's possible to reduce the size of your templates by suppressing indentation.

To do this for all templates, set the context key `@aws-cdk/core:suppressTemplateIndentation` to `true`.

To do this for a specific stack, add a `suppressTemplateIndentation: true` property to the
stack's `StackProps` parameter. You can also set this property to `false` to override
the context key setting.

Similarly, to do this for a specific nested stack, add a `suppressTemplateIndentation: true` property to its `NestedStackProps` parameter. You can also set this property to `false` to override the context key setting.

### Metadata Context

CDK offers structured APIs to populate the [CloudFormation Metadata Context attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-metadata.html#aws-attribute-metadata-context-schema).

#### Resource-level context

Use `CfnResourceMetadataContext` to add context to a CloudFormation resource:

```typescript
declare const queue: sqs.Queue;

CfnResourceMetadataContext.of(queue).set({
  why: 'buffers order events for asynchronous processing',
  must: ['VisibilityTimeout must be at least six times the consumer timeout'],
});
```

By default, the API targets a `CfnResource` scope or its immediate `CfnResource`
`defaultChild`. Set `selector` to target other resources, including resources
owned by L2 and L3 constructs.

#### Template-level context

Use `CfnTemplateMetadataContext` to add context to a CloudFormation template:

```typescript
declare const stack: Stack;

CfnTemplateMetadataContext.of(stack).set({
  arch: 'SQS buffer -> Lambda -> DynamoDB',
  owner: 'order-processing-team',
});
```

### App Context

[Context values](https://docs.aws.amazon.com/cdk/v2/guide/context.html) are key-value pairs that can be associated with an app, stack, or construct.
One common use case for context is to use it for enabling/disabling [feature flags](https://docs.aws.amazon.com/cdk/v2/guide/featureflags.html). There are several places
where context can be specified. They are listed below in the order they are evaluated (items at the
top take precedence over those below).

- The `node.setContext()` method
- The `postCliContext` prop when you create an `App`
- The CLI via the `--context` CLI argument
- The `cdk.json` file via the `context` key:
- The `cdk.context.json` file:
- The `~/.cdk.json` file via the `context` key:
- The `context` prop when you create an `App`

#### Examples of setting context

```ts
new App({
  context: {
    '@aws-cdk/core:newStyleStackSynthesis': true,
  },
});
```

```ts
const app = new App();
app.node.setContext('@aws-cdk/core:newStyleStackSynthesis', true);
```

```ts
new App({
  postCliContext: {
    '@aws-cdk/core:newStyleStackSynthesis': true,
  },
});
```

```console
cdk synth --context @aws-cdk/core:newStyleStackSynthesis=true
```

##### `cdk.json`

```json
{
  "context": {
    "@aws-cdk/core:newStyleStackSynthesis": true
  }
}
```

##### `cdk.context.json`

```json
{
  "@aws-cdk/core:newStyleStackSynthesis": true
}
```

##### `~/.cdk.json`

```json
{
  "context": {
    "@aws-cdk/core:newStyleStackSynthesis": true
  }
}
```

### IAM Permissions Boundary

It is possible to apply an [IAM permissions boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html)
to all roles within a specific construct scope. The most common use case would
be to apply a permissions boundary at the `Stage` level.

```ts
const prodStage = new Stage(app, 'ProdStage', {
  permissionsBoundary: PermissionsBoundary.fromName('cdk-${Qualifier}-PermissionsBoundary'),
});
```

Any IAM Roles or Users created within this Stage will have the default
permissions boundary attached.

For more details see the [Permissions Boundary](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_iam-readme.html#permissions-boundaries) section in the IAM guide.

### Template and Policy Validation

To improve iteration speed on your infrastructure and get feedback on your
changes as early as possible, the CloudFormation templates produced by CDK are
validated immediately after synthesis. They will be automatically validated
against a comprehensive set of rules, checking for potential deployment failures
and AWS best practices.

You can extend the set of validations with additional plugins if you want,
like [cdk-nag](https://github.com/cdklabs/cdk-nag) which is focused on
standards compliance, or you can write your own organization-specific validations.

If there are any violations, the synthesis will fail and a report will be
printed to the console and to a file.

#### CloudFormationValidatePlugin

By default, a default rule set is added in the form of the
`CloudFormationValidatePlugin`, which is powered by
[@aws/cloudformation-validate](https://github.com/aws-cloudformation/cloudformation-validate).

This rule set checks for misconfigurations that will fail deployments (which
will be reported as errors), and for violations of AWS best practices (reported
as warnings). To suppress a reported warning or error, add the following to
your application:

```ts fixture=validation-plugin
const app = new App();

// You can use any scope here, closer to the violation is safer
Validations.of(app).acknowledge({
  id: 'CloudFormation-Validate::W9999',
  reason: 'This is not recommended but we have a good reason to do it like this',
});
```

The plugin supports loading custom Rego or CloudFormation guard rule sets, which you
can configure if you add instantiate the plugin explicitly to your app:

```ts fixture=validation-plugin
const app = new App();

// Rules text, read from disk perhaps
declare const myRules: string;

Validations.of(app).addPlugins(new CloudFormationValidatePlugin({
  guardRules: [{
    name: 'My rules',
    content: myRules,
  }],
}));
```

In addition to the validation engine's built-in rule set, the CDK ships its
own default rules that catch cross-field and cross-resource misconfigurations
which pass template validation but fail (or silently misbehave) at deployment
time. These run automatically on every synth. Their findings are reported as
warnings unless the `@aws-cdk/core:validateAgainstDefaultRules` context key is
set to `true`, in which case they become errors and fail synthesis. Suppress an
individual rule by its ID using the same `acknowledge` mechanism shown above
(for example `CloudFormation-Validate::CDK-GameLift-001`).

An explicitly registered `CloudFormationValidatePlugin` still runs the CDK
default rules in addition to your custom rules; pass
`includeDefaultRules: false` to opt out of the default rules entirely.

If you want to disable the automatic plugin registration without registering
your own, you can do one of the following things:

- Run `cdk synth --no-validation`.
- Set `CDK_VALIDATION=false` in your environment.
- Do `new App({ builtinCloudFormationValidation: false })`

#### Additional plugins

You can also add custom plugins like [cdk-nag](https://github.com/cdklabs/cdk-nag) and
[CfnGuardValidator](https://github.com/cdklabs/cdk-validator-cfnguard),
or author custom plugins for validation tools such as [OPA](https://www.openpolicyagent.org/).

To use one or more validation plugins in your application, use the
`Validations.of()` API:

```ts fixture=validation-plugin
// globally for the entire app (an app is a stage)
const app = new App();
Validations.of(app).addPlugins(new ThirdPartyPluginX());
Validations.of(app).addPlugins(new ThirdPartyPluginY());

// only apply to a particular stage
const prodStage = new Stage(app, 'ProdStage');
Validations.of(prodStage).addPlugins(new ThirdPartyPluginX());
```

Immediately after synthesis, all plugins registered this way will be invoked to
validate all the templates generated in the scope you defined. In particular, if
you register the templates in the `App` object, all templates will be subject to
validation.

> [!WARNING]
> Other than modifying the cloud assembly, plugins can do anything that your CDK
> application can. They can read data from the filesystem, access the network
> etc. It's your responsibility as the consumer of a plugin to verify that it is
> secure to use.

#### Validation Reporting

By default, the report is output in two ways:

- A JSON file called `policy-validation-report.json` is written to the cloud assembly directory.
- A human-readable format is printed to the standard error output.

To disable either format, explicitly set the corresponding context key to `false`:

```ts fixture=validation-plugin
// Disable pretty-printed console output (JSON file still written)
const app = new App({
  context: { '@aws-cdk/core:validationReportPrettyPrint': false },
});
```

#### For plugin authors

The communication protocol between the CDK core module and your policy tool is
defined by the `IPolicyValidationPlugin` interface. To create a new plugin you must
write a class that implements this interface. There are two things you need to
implement: the plugin name (by overriding the `name` property), and the
`validate()` method.

The framework will call `validate()`, passing an `IPolicyValidationContext` object.
The location of the templates to be validated is given by `templatePaths`. The
plugin should return an instance of `PolicyValidationPluginReport`. This object
represents the report that the user will receive at the end of the synthesis.

```ts fixture=validation-plugin
class MyPlugin implements IPolicyValidationPlugin {
  public readonly name = 'MyPlugin';

  public validate(context: IPolicyValidationContext): PolicyValidationPluginReport {
    // First read the templates using context.templatePaths...

    // ...then perform the validation, and then compose and return the report.
    // Using hard-coded values here for better clarity:
    return {
      success: false,
      violations: [{
        ruleName: 'CKV_AWS_117',
        description: 'Ensure that AWS Lambda function is configured inside a VPC',
        fix: 'https://docs.bridgecrew.io/docs/ensure-that-aws-lambda-function-is-configured-inside-a-vpc-1',
        violatingResources: [{
          resourceLogicalId: 'MyFunction3BAA72D1',
          templatePath: '/home/johndoe/myapp/cdk.out/MyService.template.json',
          locations: ['Properties/VpcConfig'],
        }],
      }],
    };
  }
}
```

In addition to the name, plugins may optionally report their version (`version`
property) and a list of IDs of the rules they are going to evaluate (`ruleIds`
property).

Note that plugins are not allowed to modify anything in the cloud assembly. Any
attempt to do so will result in synthesis failure.

If your plugin depends on an external tool, keep in mind that some developers may
not have that tool installed in their workstations yet. To minimize friction, we
highly recommend that you provide some installation script along with your
plugin package, to automate the whole process. Better yet, run that script as
part of the installation of your package. With `npm`, for example, you can run
add it to the `postinstall`
[script](https://docs.npmjs.com/cli/v9/using-npm/scripts) in the `package.json`
file.

### Annotations

Construct authors can add annotations to constructs to report at three different
levels: `ERROR`, `WARN`, `INFO`.

Typically warnings are added for things that are important for the user to be
aware of, but will not cause deployment errors in all cases. Some common
scenarios are (non-exhaustive list):

- Warn when the user needs to take a manual action, e.g. IAM policy should be
  added to an referenced resource.
- Warn if the user configuration might not follow best practices (but is still
  valid)
- Warn if the user is using a deprecated API

*Annotations* feed into the *Validations* mechanism, so any construct-level
*annotation you add will be reported via the validations report.

#### Acknowledging Warnings

If you would like to run with `--strict` mode enabled (warnings will throw
errors) it is possible to `acknowledge` warnings to make the warning go away.

For example, if > 10 IAM managed policies are added to an IAM Group, a warning
will be created:

```text
IAM:Group:MaxPoliciesExceeded: You added 11 to IAM Group my-group. The maximum number of managed policies attached to an IAM group is 10.
```

If you have requested a [quota increase](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html#reference_iam-quotas-entities)
you may have the ability to add > 10 managed policies which means that this
warning does not apply to you. You can acknowledge this by `acknowledging` the
warning by the `id`.

```ts
Annotations.of(this).acknowledgeWarning('IAM:Group:MaxPoliciesExceeded', 'Account has quota increased to 20');

// Because Annotations ultimately become Validations, you can also acknowledge the Validation
Validations.of(this).acknowledge({
  id: 'Construct-Annotations::IAM:Group:MaxPoliciesExceeded',
  reason: 'Account has quota increased to 20',
});
```

##### Acknowledging a subset of a warning (context filters)

A single warning `id` is sometimes emitted for a range of situations. A construct
can attach structured **context** to each occurrence (the keys and values are the
construct's choice — values may be strings, numbers, booleans, or arrays), and you
can then acknowledge only the occurrences whose context matches — leaving the rest
to still warn.

```ts
// The construct attaches context describing this specific occurrence:
Validations.of(this).addWarning(
  'my-lib:unsupportedActionType',
  'This action type is not supported and will be ignored',
  { context: { service: 'aiops', resource: 'investigation-group' } },
);

// Acknowledge only the occurrences that match. `where` is an objectLike partial
// match against the context: any key you do not mention is left unconstrained,
// so the filter below also suppresses an occurrence whose context is
// `{ service: 'aiops', resource: 'other' }`:
Validations.of(this).acknowledge({
  id: 'my-lib:unsupportedActionType',
  reason: 'aiops actions are attached intentionally',
  where: { service: 'aiops' },
});
```

Omitting `where` acknowledges every occurrence of the `id`, which is the default
behavior. A warning emitted without any context can only be acknowledged by an
unfiltered acknowledgement, so a specific filter never silences it accidentally.

#### Acknowledging Infos

Informational messages can also be emitted and acknowledged. Use `addInfoV2()`
to add an info message that can later be suppressed with `acknowledgeInfo()`.
Unlike warnings, info messages are not affected by the `--strict` mode and will never cause synthesis to fail.

```ts
Annotations.of(this).addInfoV2('my-lib:Construct.someInfo', 'Some message explaining the info');
Annotations.of(this).acknowledgeInfo('my-lib:Construct.someInfo', 'This info can be ignored');

// Because Annotations ultimately become Validations, you can also acknowledge the Validation
Validations.of(this).acknowledge({
  id: 'Construct-Annotations::my-lib:Construct.someInfo',
  reason: 'Some message explaining the info',
});
```

### Mixins

CDK Mixins provide a new, advanced way to add functionality through composable abstractions.
Unlike traditional L2 constructs that bundle all features together, Mixins allow you to pick and choose exactly the capabilities you need for constructs.

Mixins are an *addition*, not a replacement for construct properties.
They are applied during or after construct construction using the `.with()` method:

```ts fixture=README-mixins
// Apply mixins fluently with .with()
new s3.CfnBucket(scope, "MyL1Bucket")
  .with(new BucketBlockPublicAccess())
  .with(new BucketAutoDeleteObjects());

// Apply multiple mixins to the same construct
new s3.CfnBucket(scope, "MyL1Bucket")
  .with(new BucketBlockPublicAccess(), new BucketAutoDeleteObjects());

// Mixins work with all types of constructs:
// L1, L2 and even custom constructs
new s3.Bucket(stack, 'MyL2Bucket').with(new BucketBlockPublicAccess());
new CustomBucket(stack, 'MyCustomBucket').with(new BucketBlockPublicAccess());
```

There is an alternative form available that allows additional, advanced configuration of Mixin application: `Mixins.of()`.

Adapted (not in the official docs): `requireAll()` is called before `apply()`, because the helpers only check future `apply()` calls.

```ts fixture=README-mixins
import { ConstructSelector } from "aws-cdk-lib/core";

// Basic: Apply mixins to any construct, calls can be chained
const myBucket = new s3.CfnBucket(scope, "MyBucket");
Mixins.of(myBucket)
  .apply(new BucketBlockPublicAccess())
  .apply(new BucketAutoDeleteObjects());

// Basic: Or multiple Mixins passed to apply
Mixins.of(myBucket)
  .apply(new BucketBlockPublicAccess(), new BucketAutoDeleteObjects());

// Advanced: Apply to constructs matching a selector, e.g. match by ID
Mixins.of(
  scope,
  ConstructSelector.byId("prod/**")
).apply(new CustomProdSecurityConfig());

// Advanced: Require a mixin to be applied to every node in the construct tree
Mixins.of(stack)
  .requireAll()
  .apply(new CustomProdSecurityConfig());
```

#### How Mixins are applied

Each construct has a `with()` method and Mixins will be applied to all nodes of the construct.
Sometimes more control is needed.
Especially when authoring construct libraries, it may be desirable to have full control over the Mixin application process.
Think of the L3 pattern again: How can you encode the rules to which Mixins may or may not be applied in your L3?
This is where `Mixins.of()` and the `MixinApplicator` class come in.
They provide more complex ways to select targets, apply Mixins and set expectations.

##### Mixin application on construct trees

When working with construct trees like Stacks (as opposed to single resources),
`Mixins.of()` offers a more comprehensive API to configure how Mixins are applied.
By default, Mixins are applied to all supported constructs in the tree:

```ts fixture=README-mixins
// Apply to all constructs in a scope
Mixins.of(scope).apply(new BucketBlockPublicAccess());
```

Optionally, you may select specific constructs:

```ts fixture=README-mixins
import { ConstructSelector } from "aws-cdk-lib/core";

// Apply to a given L1 resource or L2 resource construct
Mixins.of(
  bucket,
  ConstructSelector.cfnResource() // provided CfnResource or a CfnResource default child
).apply(new BucketBlockPublicAccess());

// Apply to all resources of a specific type
Mixins.of(
  scope,
  ConstructSelector.resourcesOfType(s3.CfnBucket.CFN_RESOURCE_TYPE_NAME)
).apply(new BucketBlockPublicAccess());

// Alternative: select by CloudFormation resource type name
Mixins.of(
  scope,
  ConstructSelector.resourcesOfType("AWS::S3::Bucket")
).apply(new BucketBlockPublicAccess());

// Apply to constructs matching a pattern
Mixins.of(
  scope,
  ConstructSelector.byId("prod/**")
).apply(new CustomProdSecurityConfig());

// The default is to apply to all constructs in the scope
Mixins.of(
  scope,
  ConstructSelector.all() // pass through to IConstruct.findAll()
).apply(new CustomProdSecurityConfig());
```

##### Mixins that must be used

Sometimes you need assertions that a Mixin has been applied to certain set of constructs.
`Mixins.of(...)` keeps track of Mixin applications and this report can be used to create assertions.

It comes with two convenience helpers:
Use `requireAll()` to assert the Mixin will be applied to all selected constructs.
If a construct is in the selection that is not supported by the Mixin, this will throw an error.
The `requireAny()` helper will assert the Mixin was applied to at least one construct from the selection.
If the Mixin wasn't applied to any construct at all, this will throw an error.

Both helpers will only check future calls of `apply()`.
Set them before calling `apply()` to take effect.

```ts fixture=README-mixins
Mixins.of(scope, selector)
  // Assert Mixin was applied to all constructs in the selection
  .requireAll()
  // Or assert Mixin was applied to at least one construct in the selection
  // .requireAny()
  .apply(new BucketBlockPublicAccess());

// Get an application report for manual assertions
const report = Mixins.of(scope).apply(new BucketBlockPublicAccess()).report;
```

#### Creating Custom Mixins

Mixins are simple classes that implement the `IMixin` interface (usually by extending the abstract `Mixin` class):

```ts fixture=README-mixins
class EnableVersioning extends Mixin implements IMixin {
  supports(construct: any): construct is s3.CfnBucket {
    return s3.CfnBucket.isCfnBucket(construct);
  }

  applyTo(bucket: IConstruct): void {
    (bucket as s3.CfnBucket).versioningConfiguration = {
      status: "Enabled"
    };
  }
}

// Usage
new s3.CfnBucket(scope, "MyBucket")
  .with(new EnableVersioning());
```

We recommend to implement Mixins at the L1 level and to have them target a specific resource construct.
This way, the same Mixin can be applied to constructs from all levels.

When applied, the `.supports()` method is used to decided if a Mixin can be applied to a given construct.
Depending on the application method (see below), the Mixin is then applied, skipped or an error is thrown.

```ts fixture=README-mixins
bucketAccessLogsMixin.supports(bucket); // returns `true`
bucketAccessLogsMixin.supports(queue); // returns `false`
```

##### Validation with Mixins

Mixins have two distinct phases: Initialization and application.
During initialization only the Mixin's input properties are available, but during application we also have access the target construct.

Mixins should validate their properties and targets as early as possible.
During initialization validate all input properties.
Then during application validate any target dependent pre-conditions or interactions with Mixin properties.

Like with constructs, Mixins should *throw an error* in case of unrecoverable failures and use *annotations* for recoverable ones.
It is best practices to collect errors and throw as a group whenever possible.
Mixins can attach *[lazy validators](https://github.com/aws/aws-cdk/blob/main/docs/DESIGN_GUIDELINES.md#attaching-lazy-validators)* to the target construct.
Use this to ensure a certain property is met at end of an app's execution.

```ts fixture=README-mixins
class MyEncryptionAtRest extends Mixin {
  constructor(props: MyEncryptionAtRestProps = {}) {
    super();
    // Validate Mixin props at construction time
    if (props.bucketKey && props.algorithm === 'aws:kms:dsse') {
      throw new Error("Cannot use S3 Bucket Key and DSSE together");
    }
  }

  supports(construct: any): construct is s3.CfnBucket {
    return s3.CfnBucket.isCfnBucket(construct);
  }

  applyTo(target: s3.CfnBucket): s3.CfnBucket {
    // Validate pre-conditions on the target, throw if error is unrecoverable
    if (!target.bucketEncryption) {
      throw new Error("Bucket encryption not configured");
    }

    // Validate properties are met after app execution
    target.node.addValidation({
      validate: () => isKmsEncrypted(target)
        ? ['This bucket must use aws:kms encryption.']
        : []
    });

    target.bucketEncryption = {
      serverSideEncryptionConfiguration: [{
        bucketKeyEnabled: true,
        serverSideEncryptionByDefault: {
          sseAlgorithm: "aws:kms"
        }
      }]
    };
    return target;
  }
}
```

##### Mixins and Aspects

Mixins and Aspects are similar concepts and both are implementations of the [visitor pattern](https://en.wikipedia.org/wiki/Visitor_pattern).
They crucially differ in their time of application:

- Mixins are always applied *immediately*, they are a tool of *imperative* programming.
- Aspects are applied *after* all other code during the synthesis phase, this makes them *declarative*.

Both Mixins and Aspects have valid use cases and complement each other.
We recommend to use Mixins to *make changes*, and to use Aspects to *validate behaviors*.
Aspects may also be used when changes need to apply to *future additions*, for examples in custom libraries.

### Aspects

[Aspects](https://docs.aws.amazon.com/cdk/v2/guide/aspects.html) is a feature in CDK that allows you to apply operations or transformations across all
constructs in a construct tree. Common use cases include tagging resources, enforcing encryption on S3 Buckets, or applying specific security or
compliance rules to all resources in a stack.

Conceptually, there are two types of Aspects:

- **Read-only aspects** scan the construct tree but do not make changes to the tree. Common use cases of read-only aspects include performing validations
(for example, enforcing that all S3 Buckets have versioning enabled) and logging (for example, collecting information about all deployed resources for
audits or compliance).
- **Mutating aspects** either (1.) add new nodes or (2.) mutate existing nodes of the tree in-place. One commonly used mutating Aspect is adding Tags to
resources. An example of an Aspect that adds a node is one that automatically adds a security group to every EC2 instance in the construct tree if
no default is specified.

Here is a simple example of creating and applying an Aspect on a Stack to enable versioning on all S3 Buckets:

```ts
class EnableBucketVersioning implements IAspect {
  visit(node: IConstruct) {
    if (node instanceof s3.CfnBucket) {
      node.versioningConfiguration = {
        status: 'Enabled'
      };
    }
  }
}

const app = new App();
const stack = new MyStack(app, 'MyStack');

// Apply the aspect to enable versioning on all S3 Buckets
Aspects.of(stack).add(new EnableBucketVersioning());
```

#### Aspect Stabilization

The modern behavior is that Aspects automatically run on newly added nodes to the construct tree. This is controlled by the
flag `@aws-cdk/core:aspectStabilization`, which is default for new projects (since version 2.172.0).

The old behavior of Aspects (without stabilization) was that Aspect invocation runs once on the entire construct
tree. This meant that nested Aspects (Aspects that create new Aspects) are not invoked and nodes created by Aspects at a higher level of the construct tree are not visited.

To enable the stabilization behavior for older versions, use this feature by putting the following into your `cdk.context.json`:

```json
{
  "@aws-cdk/core:aspectStabilization": true
}
```

#### Aspect Priorities

Users can specify the order in which Aspects are applied on a construct by using the optional priority parameter when applying an Aspect. Priority
values must be non-negative integers, where a higher number means the Aspect will be applied later, and a lower number means it will be applied sooner.

By default, newly created nodes always inherit aspects. Priorities are mainly for ordering between mutating aspects on the construct tree.

CDK provides standard priority values for mutating and readonly aspects to help ensure consistency across different construct libraries.
Note that Aspects that have same priority value are not guaranteed to be executed
in a consistent order.

```ts
/**
 * Default Priority values for Aspects.
 */
class AspectPriority {
  /**
   * Suggested priority for Aspects that mutate the construct tree.
   */
  static readonly MUTATING: number = 200;

  /**
   * Suggested priority for Aspects that only read the construct tree.
   */
  static readonly READONLY: number = 1000;

  /**
   * Default priority for Aspects that are applied without a priority.
   */
  static readonly DEFAULT: number = 500;
}
```

If no priority is provided, the default value will be 500. This ensures that aspects without a specified priority run after mutating aspects but before
any readonly aspects.

Correctly applying Aspects with priority values ensures that mutating aspects (such as adding tags or resources) run before validation aspects. This allows users to avoid misconfigurations and ensure that the final
construct tree is fully validated before being synthesized.

#### Applying Aspects with Priority

```ts
class MutatingAspect implements IAspect {
  visit(node: IConstruct) {
    // Modifies a resource in some way
  }
}

class ValidationAspect implements IAspect {
  visit(node: IConstruct) {
    // Perform some readonly validation on the cosntruct tree
  }
}

const stack = new Stack();

Aspects.of(stack).add(new MutatingAspect(), { priority: AspectPriority.MUTATING } );  // Run first (mutating aspects)
Aspects.of(stack).add(new ValidationAspect(), { priority: AspectPriority.READONLY } );  // Run later (readonly aspects)
```

#### Inspecting applied aspects and changing priorities

We also give customers the ability to view all of their applied aspects and override the priority on these aspects.
The `AspectApplication` class represents an Aspect that is applied to a node of the construct tree with a priority.

Users can access AspectApplications on a node by calling `applied` from the Aspects class as follows:

```ts
declare const root: Construct;
const app = new App();
const stack = new MyStack(app, 'MyStack');

Aspects.of(stack).add(new MyAspect());

let aspectApplications: AspectApplication[] = Aspects.of(root).applied;

for (const aspectApplication of aspectApplications) {
  // The aspect we are applying
  console.log(aspectApplication.aspect);
  // The construct we are applying the aspect to
  console.log(aspectApplication.construct);
  // The priority it was applied with
  console.log(aspectApplication.priority);

  // Change the priority
  aspectApplication.priority = 700;
}
```

#### Converting between Aspects and Mixins

Since Mixins and Aspects are both implementations of the visitor pattern, they can be converted from each other using the `Shims` class:

```ts fixture=README-mixins
// Applies an Aspect immediately as a Mixin
const versioningMixin = Shims.asMixin(new EnableBucketVersioning());
Mixins.of(scope).apply(versioningMixin);

// Delays application of a Mixin to the synthesis phase
const publicAccessAspect = Shims.asAspect(new BucketBlockPublicAccess());
Aspects.of(scope).add(publicAccessAspect);
```

When shimming a Mixin to an Aspect, the Mixin will automatically only be applied to supported constructs (via `supports()`).
Going from an Aspect to a Mixin, the Aspect will be applied to every node.

### Blueprint Property Injection

The goal of Blueprint Property Injection is to provide builders an automatic way to set default property values.

Construct authors can declare that a Construct can have it properties injected by adding `@propertyInjectable`
class decorator and specifying `PROPERTY_INJECTION_ID` readonly property.
All L2 Constructs will support Property Injection so organizations can write injectors to set their Construct Props.

Organizations can set default property values to a Construct by writing Injectors for builders to consume.

Here is a simple example of an Injector for APiKey that sets enabled to false.

```ts fixture=README-Injectable
class ApiKeyPropsInjector implements IPropertyInjector {
  readonly constructUniqueId: string;

  constructor() {
    this.constructUniqueId = api.ApiKey.PROPERTY_INJECTION_ID;
  }

  inject(originalProps: api.ApiKeyProps, context: InjectionContext): api.ApiKeyProps {
    return {
      enabled: false,
      apiKeyName: originalProps.apiKeyName,
      customerId: originalProps.customerId,
      defaultCorsPreflightOptions: originalProps.defaultCorsPreflightOptions,
      defaultIntegration: originalProps.defaultIntegration,
      defaultMethodOptions: originalProps.defaultMethodOptions,
      description: originalProps.description,
      generateDistinctId: originalProps.generateDistinctId,
      resources: originalProps.resources,
      stages: originalProps.stages,
      value: originalProps.value,
    };
  }
}
```

Some notes:

- ApiKey must have a `PROPERTY_INJECTION_ID` property, in addition to having `@propertyInjectable` class decorator.
- We set ApiKeyProps.enabled to false, if it is not provided; otherwise it would use the value that was passed in.
- It is also possible to force ApiKeyProps.enabled to false, and not provide a way for the builders to overwrite it.

Here is an example of how builders can use the injector the org created.

```ts fixture=README-blueprints
const stack = new Stack(app, 'my-stack', {
  propertyInjectors: [new ApiKeyPropsInjector()],
});
new api.ApiKey(stack, 'my-api-key', {});
```

This is equivalent to:

```ts fixture=README-blueprints
const stack = new Stack(app, 'my-stack', {});
new api.ApiKey(stack, 'my-api-key', {
  enabled: false,
});
```

Some notes:

- We attach the injectors to Stack in this example, but we can also attach them to App or Stage.
- All the ApiKey created in the scope of stack will get `enabled: false`.
- Builders can overwrite the default value with `new ApiKey(stack, 'my-api-key', {enabled: true});`

If you specify two or more injectors for the same Constructs, the last one is in effect.  In the example below, `ApiKeyPropsInjector` will never be applied.

```ts fixture=README-blueprints
const stack = new Stack(app, 'my-stack', {
  propertyInjectors: [
    new ApiKeyPropsInjector(),
    new AnotherApiKeyPropsInjector(),
  ],
});
```

For more information, please see the [RFC](https://github.com/aws/aws-cdk-rfcs/blob/main/text/0693-property-injection.md).

## Notes

- Caution: the `ApiKeyPropsInjector` example in the source also copies `defaultCorsPreflightOptions`, `defaultIntegration` and `defaultMethodOptions`; these are `RestApi` properties that do not exist on `api.ApiKeyProps` and fail type checking, so remove those three lines when using it.
- Caution: the dynamic reference example prints `secret-id:secret-string:json-key:version-stage:version-id` as in the source; CloudFormation requires the fixed identifier `SecretString` as the second field, and `version-stage` and `version-id` are mutually exclusive (specify only one of them). The source text is kept unchanged.

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Part 2 of 2 of https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib-readme.html
- Mechanical change: heading levels are shifted under the template sections; the `<!--BEGIN CORE DOCUMENTATION-->` / `<!--END CORE DOCUMENTATION-->` comment lines are omitted; the wording is unchanged. Part 2 starts at the source line 1266 (the "Mappings" section, in the middle of "AWS CloudFormation features"); the heading "AWS CloudFormation features" is repeated at the top.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnChangeSet ↔ AWS::CloudFormation::ChangeSet, CfnCustomResource ↔ AWS::CloudFormation::CustomResource, CfnGeneratedTemplate ↔ AWS::CloudFormation::GeneratedTemplate, CfnGuardHook ↔ AWS::CloudFormation::GuardHook, CfnHookDefaultVersion ↔ AWS::CloudFormation::HookDefaultVersion, CfnHookTypeConfig ↔ AWS::CloudFormation::HookTypeConfig, CfnHookVersion ↔ AWS::CloudFormation::HookVersion, CfnLambdaHook ↔ AWS::CloudFormation::LambdaHook, CfnMacro ↔ AWS::CloudFormation::Macro, CfnModuleDefaultVersion ↔ AWS::CloudFormation::ModuleDefaultVersion, CfnModuleVersion ↔ AWS::CloudFormation::ModuleVersion, CfnPublicTypeVersion ↔ AWS::CloudFormation::PublicTypeVersion, CfnPublisher ↔ AWS::CloudFormation::Publisher, CfnResourceDefaultVersion ↔ AWS::CloudFormation::ResourceDefaultVersion, CfnResourceVersion ↔ AWS::CloudFormation::ResourceVersion, CfnStack ↔ AWS::CloudFormation::Stack, CfnStackSet ↔ AWS::CloudFormation::StackSet, CfnTypeActivation ↔ AWS::CloudFormation::TypeActivation, CfnWaitCondition ↔ AWS::CloudFormation::WaitCondition, CfnWaitConditionHandle ↔ AWS::CloudFormation::WaitConditionHandle
- `RemovalPolicies.of(scope).destroy()` applies the DESTROY policy to every resource in the scope, so a later removal or replacement deletes those resources and their data; review the scope and use `retain()` or `snapshot()` for stateful resources.
- `BucketAutoDeleteObjects` (a Mixin applied to a bucket) deletes the objects in the bucket when the bucket is removed; apply it only to buckets whose contents are disposable.
- Caution: the "Mappings" prose says the `CfnMappings` class, while the example and the L1 map use `CfnMapping`; use `CfnMapping`.
- Validation plugins can do anything the CDK application can do (read the file system, access the network); the Warning in the source is kept as a `[!WARNING]` alert, and the consumer of a plugin has to verify that it is secure.
- Distance: Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill; CDK for Terraform is out of scope; CloudFormation template syntax itself is the aws-cloudformation skill.
- Caution: in the Mixin example, `validate: () => isKmsEncrypted(target) ? ['This bucket must use aws:kms encryption.'] : []` returns the error when the bucket is already KMS-encrypted, which is inverted; the validation should return the error when the bucket is not KMS-encrypted (`!isKmsEncrypted(target)`).
- Adapted from the official docs: in the "Advanced: Require a mixin" example the source calls `.requireAll()` after `.apply(...)`; the "Mixins that must be used" section states that `requireAll()` / `requireAny()` only check future `apply()` calls, so the example is reordered to `.requireAll().apply(...)`.
- Caution: the source text says the `AWS::LanguageExtentions` transform is added for the `findInMap` default value; this is a typo in the source, and the correct transform identifier is `AWS::LanguageExtensions` (use that spelling in a template `Transform`).
- The property injector example returns `enabled: false` unconditionally and never reads `originalProps.enabled`, so it forces the value and a caller cannot override it. To only set a default, use `enabled: originalProps.enabled ?? false`.

## Related

- [construct-library](./README.md)
- [AWS Cloud Development Kit Library (part 1 of 2)](./aws-cdk-lib-1.md)
- [Stacks](../core-concepts/stacks.md)
- [Stages](../core-concepts/stages.md)
- [Aspects](../core-concepts/aspects.md)
- [Mixins](../core-concepts/mixins.md)
- [Tokens](../core-concepts/tokens.md)
- [Customize synthesis](../deploying-cdk-applications/customize-synth.md)
- [Policy validation at synthesis](../developing-cdk-applications/policy-validation-synthesis.md)

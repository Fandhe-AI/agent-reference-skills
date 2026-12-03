---
source: https://docs.aws.amazon.com/cdk/v2/guide/get-cfn-param.html
---

# Use CloudFormation parameters to get a CloudFormation value

## Signature / Usage

Use AWS CloudFormation parameters within AWS Cloud Development Kit (AWS CDK) applications to input custom values into your synthesized CloudFormation templates at deployment.

For an introduction, see [Parameters and the AWS CDK](https://docs.aws.amazon.com/cdk/v2/guide/parameters.html).

### Define parameters in your CDK app

Use the [`CfnParameter`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.CfnParameter.html) class to define a parameter. You’ll want to specify at least a type and a description for most parameters, though both are technically optional. The description appears when the user is prompted to enter the parameter’s value in the AWS CloudFormation console. For more information on the available types, see [Types](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/parameters-section-structure.html#parameters-section-structure-properties-type).

> [!NOTE]
> You can define parameters in any scope. However, we recommend defining parameters at the stack level so that their logical ID doesn’t change when you refactor your code.

**Example**

```javascript
const uploadBucketName = new CfnParameter(this, "uploadBucketName", {
  type: "String",
  description: "The name of the Amazon S3 bucket where uploaded files will be stored."});
```

```python
upload_bucket_name = CfnParameter(self, "uploadBucketName", type="String",
    description="The name of the Amazon S3 bucket where uploaded files will be stored.")
```

### Use parameters

A `CfnParameter` instance exposes its value to your CDK app via a [token](https://docs.aws.amazon.com/cdk/v2/guide/tokens.html). Like all tokens, the parameter’s token is resolved at synthesis time. But it resolves to a reference to the parameter defined in the AWS CloudFormation template (which will be resolved at deploy time), rather than to a concrete value.

You can retrieve the token as an instance of the `Token` class, or in string, string list, or numeric encoding. Your choice depends on the kind of value required by the class or method that you want to use the parameter with.

**Example**

| Property | kind of value |
| --- | --- |
|  `value`  |  `Token` class instance |
|  `valueAsList`  | The token represented as a string list |
|  `valueAsNumber`  | The token represented as a number |
|  `valueAsString`  | The token represented as a string |

| Property | kind of value |
| --- | --- |
|  `value`  |  `Token` class instance |
|  `value_as_list`  | The token represented as a string list |
|  `value_as_number`  | The token represented as a number |
|  `value_as_string`  | The token represented as a string |

For example, to use a parameter in a `Bucket` definition:

**Example**

```javascript
const bucket = new Bucket(this, "amzn-s3-demo-bucket",
  { bucketName: uploadBucketName.valueAsString});
```

```python
bucket = Bucket(self, "amzn-s3-demo-bucket",
    bucket_name=upload_bucket_name.value_as_string)
```

### Deploy CDK apps containing parameters

When you deploy a generated AWS CloudFormation template through the AWS CloudFormation console, you will be prompted to provide the values for each parameter.

You can also provide parameter values using the CDK CLI `cdk deploy` command, or by specifying parameter values in your CDK project’s stack file.

#### Provide parameter values with cdk deploy

When you deploy using the CDK CLI `cdk deploy` command, you can provide parameter values at deployment with the `--parameters` option.

The following is an example of the `cdk deploy` command structure:

```
$ cdk deploy <stack-logical-id> --parameters <stack-name>:<parameter-name>=<parameter-value>
```

If your CDK app contains a single stack, you don’t have to provide the stack logical ID argument or the `stack-name` value in the `--parameters` option. The CDK CLI will automatically find and provide these values. The following is an example that specifies an `uploadbucket` value for the `uploadBucketName` parameter of the single stack in our CDK app:

```
$ cdk deploy --parameters <uploadBucketName>=<uploadbucket>
```

#### Provide parameter values with cdk deploy for multi-stack applications

The following is an example CDK application in TypeScript that contains two CDK stacks. Each stack contains an Amazon S3 bucket instance and a parameter to set the Amazon S3 bucket name:

```javascript
import * as cdk from 'aws-cdk-lib';
import { Construct } from 'constructs';
import * as s3 from 'aws-cdk-lib/aws-s3';

// Define the CDK app
const app = new cdk.App();

// First stack
export class MyFirstStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    // Set a default parameter name
    const bucketNameParam = new cdk.CfnParameter(this, 'bucketNameParam', {
      type: 'String',
      default: 'amzn-s3-demo-bucket1'
    });

    // Define an S3 bucket
    new s3.Bucket(this, 'MyFirstBucket', {
      bucketName: bucketNameParam.valueAsString
    });
  }
}

// Second stack
export class MySecondStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    // Set a default parameter name
    const bucketNameParam = new cdk.CfnParameter(this, 'bucketNameParam', {
      type: 'String',
      default: 'amzn-s3-demo-bucket2'
    });

    // Define an S3 bucket
    new s3.Bucket(this, 'MySecondBucket', {
      bucketName: bucketNameParam.valueAsString
    });
  }
}

// Instantiate the stacks
new MyFirstStack(app, 'MyFirstStack', {
  stackName: 'MyFirstDeployedStack',
});

new MySecondStack(app, 'MySecondStack', {
  stackName: 'MySecondDeployedStack',
});
```

For CDK apps that contain multiple stacks, you can do the following:
- **Deploy one stack with parameters** – To deploy a single stack from a multi-stack application, provide the stack logical ID as an argument.

  The following is an example that deploys `MySecondStack` with `mynewbucketname` as the parameter value for `bucketNameParam`:

  ```
  $ cdk deploy <MySecondStack> --parameters <bucketNameParam>='<mynewbucketname>'
  ```
- **Deploy all stacks and specify parameter values for each stack** – Provide the `'*'` wildcard or the `--all` option to deploy all stacks. Provide the `--parameters` option multiple times in a single command to specify parameter values for each stack. The following is an example:

  ```
  $ cdk deploy <'*'> --parameters <MyFirstDeployedStack>:<bucketNameParam>='<mynewfirststackbucketname>' --parameters <MySecondDeployedStack>:<bucketNameParam>='<mynewsecondstackbucketname>'
  ```
- **Deploy all stacks and specify parameter values for a single stack** – Provide the `'*'` wildcard or the `--all` option to deploy all stacks. Then, specify the stack to define the parameter for in the `--parameters` option. The following are examples that deploys all stacks in a CDK app and specifies a parameter value for the `MySecondDeployedStack` AWS CloudFormation stack. All other stacks will deploy and use the default parameter value:

  ```
  $ cdk deploy <'*'> --parameters <MySecondDeployedStack>:<bucketNameParam>='<mynewbucketname>'
  $ cdk deploy <--all> --parameters <MySecondDeployedStack>:<bucketNameParam>='<mynewbucketname>'
  ```

#### Provide parameter values with `cdk deploy` for applications with stack hierarchies

The CDK CLI behavior when working with applications containing a hierarchy of stacks (for example, the stages of a CDK Pipelines app) is similar to multi-stack applications. The main difference is, if you want to deploy all stacks in the hierarchy, use the `'**'` wildcard. The `'*'` wildcard deploys all top-level stacks but will not deploy the stacks below them in the hierarchy. The `'**'` wildcard deploys all stacks, including the stacks in the hierarchy. Parameters do not propagate to nested stacks (`NestedStack` constructs); pass their values from the parent stack with the `parameters` property of `NestedStack`.

The following is an example that deploys all stacks in the hierarchy while specifying the parameter value for one stack:

```
$ cdk deploy '**' --parameters <MultiStackCdkApp/SecondStack>:<bucketNameParam>='<mysecondstackbucketname>'
```

For more information on `cdk deploy` command options, see [cdk deploy](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-deploy.html).

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/get-cfn-param.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/get-cfn-param.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Dropped languages: csharp, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened the language tabs into consecutive unlabeled blocks. Only the blocks for JavaScript / TypeScript, Python and shell were kept; the blocks of the dropped languages and their one-line labels or prose were omitted.
- The Markdown twin flattened the language tabs of the property table into consecutive tables. Only the tables for JavaScript / TypeScript and Python were kept (the second, identical JavaScript table was omitted).
- Caution: `cdk deploy '*'` and `cdk deploy '**'` deploy every stack (the second also stacks nested in a hierarchy, not `NestedStack` constructs) with the parameter values given; check the target stacks before running them.
- Distance: CloudFormation templates themselves are covered by aws-cloudformation; Google Cloud IaC is gcp-iac.
- Corrected from the official docs: the source says "applications containing nested stacks is similar to multi-stack applications. The main difference is, if you want to deploy all nested stacks, use the `'**'` wildcard. The `'*'` wildcard deploys all stacks but will not deploy nested stacks. The `'**'` wildcard deploys all stacks, including nested stacks."; the `cdk deploy` reference (https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-deploy.html, retrieved 2026-12-03) says that `--all` and `*` "will only match stacks on the top level" of a hierarchy of stacks, that `**` matches all stacks in the hierarchy, and that "Parameters do not propagate to nested stacks. To pass parameters to nested stacks, use the `NestedStack` construct."; aws-cdk-lib v2.278.0 `NestedStack` (https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/core/lib/nested-stack.ts) takes them in its `parameters` property. This shows that `'**'` and `--parameters` apply to stacks in a hierarchy, not to `NestedStack` constructs (the heading "for applications with nested stacks" is changed accordingly).
- Corrected from the official docs: the source says "deploys nested stacks while specifying the parameter value for one nested stack"; the same `cdk deploy` reference shows that the example deploys all stacks in the hierarchy and sets the parameter of one of those stacks.

## Related

- [developing-cdk-applications](./README.md)
- [Configure environments to use with the AWS CDK](./configure-env.md)
- [Customize constructs from the AWS Construct Library](./cfn-layer.md)
- [Define permissions for L2 constructs with the AWS CDK](./define-iam-l2.md)
- [AWS CDK validation at synthesis time](./policy-validation-synthesis.md)
- [Configure constructs with CDK Blueprints](./blueprints.md)
- [Testing AWS CDK applications](./testing.md)
- [Get a value from an environment variable](./get-env-var.md)
- [Import an existing AWS CloudFormation template](./use-cfn-template.md)
- [Get a value from the Systems Manager Parameter Store](./get-ssm-value.md)
- [Get a value from AWS Secrets Manager](./get-secrets-manager-value.md)
- [Set a CloudWatch alarm](./how-to-set-cw-alarm.md)
- [Save and retrieve context variable values](./get-context-var.md)
- [Use resources from the AWS CloudFormation Public Registry](./use-cfn-public-registry.md)
- [Best practices for developing and deploying cloud infrastructure with the AWS CDK](./best-practices.md)
- [Parameters and the AWS CDK](../core-concepts/parameters.md)
- [Tokens and the AWS CDK](../core-concepts/tokens.md)

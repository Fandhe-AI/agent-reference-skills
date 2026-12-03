---
source: https://docs.aws.amazon.com/cdk/v2/guide/define-iam-l2.html
---

# Define permissions for L2 constructs with the AWS CDK

## Signature / Usage

Define AWS Identity and Access Management (IAM) roles and policies for L2 constructs when using the AWS Cloud Development Kit (AWS CDK).

### Use grant methods to define permissions

When you define your infrastructure using L2 constructs from the AWS Construct Library, you can use the provided *grant methods* to specify the permissions your resources will require. The AWS CDK will automatically create the IAM roles needed for all AWS resources that require them.

> [!TIP]
> Grant methods also work with L1 constructs through Grants classes. For more information, see [Facades](https://docs.aws.amazon.com/cdk/v2/guide/facades.html).

The following is an example that defines permissions between an AWS Lambda function and Amazon Simple Storage Service (Amazon S3) bucket. Here, the `grants.read` method of the Bucket L2 construct is used to define these permissions:

**Example**

```javascript
import * as cdk from 'aws-cdk-lib';
import { Construct } from 'constructs';
import * as s3 from 'aws-cdk-lib/aws-s3';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import * as kms from 'aws-cdk-lib/aws-kms';

export class CdkDemoStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    const key = new kms.Key(this, 'BucketKey');
    const bucket = new s3.Bucket(this, 'Bucket', {
      encryptionKey: key,
    });
    const handler = new lambda.Function(this, 'Handler', {
      runtime: lambda.Runtime.NODEJS_20_X,
      handler: 'index.handler',
      code: lambda.Code.fromAsset('lambda'),
    });

    // Define permissions between function and S3 bucket using the read method from BucketGrants
    bucket.grants.read(handler);

  }
}
```

```javascript
const { Stack, Duration } = require('aws-cdk-lib');
const s3 = require('aws-cdk-lib/aws-s3');
const lambda = require('aws-cdk-lib/aws-lambda');
const kms = require('aws-cdk-lib/aws-kms');

class CdkDemoStack extends Stack {

  constructor(scope, id, props) {
    super(scope, id, props);

    const key = new kms.Key(this, 'BucketKey');
    const bucket = new s3.Bucket(this, 'Bucket', {
      encryptionKey: key,
    });
    const handler = new lambda.Function(this, 'Handler', {
      runtime: lambda.Runtime.NODEJS_20_X,
      handler: 'index.handler',
      code: lambda.Code.fromAsset('lambda'),
    });

    // Define permissions between function and S3 bucket using read method from BucketGrants
    bucket.grants.read(handler);

  }
}

// ...
```

```python
from aws_cdk import (
    Stack,
    aws_s3 as s3,
    aws_lambda as _lambda,
    aws_kms as kms,
)
from constructs import Construct

class CdkDemoStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        key = kms.Key(self, 'BucketKey')
        bucket = s3.Bucket(self, 'Bucket')
        handler = _lambda.Function(
            self,
            'Handler',
            runtime = _lambda.Runtime.NODEJS_20_X,
            handler = 'index.handler',
            code = _lambda.Code.from_asset('lambda'),
        )

        # Define permissions between function and S3 bucket using the read method from BucketGrants
        bucket.grants.read(handler)
```

When you use grant methods of L2 constructs to define permissions between resources, the AWS CDK will create roles with least privilege policies based on the method you specify. As a security best practice, we recommend that you use the method that applies only the permissions that you require. For example, if you only need to grant permissions for a Lambda function to read from an Amazon S3 bucket, use the `grants.read` method instead of `grants.readWrite`.

For each method that you use, the CDK creates a unique IAM role for the specified resources. If necessary, you can also directly modify the policy that will be attached to the role. The following is an example:

**Example**

```javascript
import { aws_iam as iam } from 'aws-cdk-lib';

handler.addToRolePolicy(new iam.PolicyStatement({
  actions: ['s3:GetObject', 's3:List*'],
  resources: [
    bucket.bucketArn,
    bucket.arnForObjects('*'),
  ]
}));
```

```javascript
const iam = require('aws-cdk-lib/aws-iam');

handler.addToRolePolicy(new iam.PolicyStatement({
  actions: ['s3:GetObject', 's3:List*'],
  resources: [
    bucket.bucketArn,
    bucket.arnForObjects('*'),
  ]
}));
```

```python
from aws_cdk import aws_iam as iam

handler.add_to_role_policy(iam.PolicyStatement(
    actions=['s3:GetObject', 's3:List*'],
    resources=[
        bucket.bucket_arn,
        bucket.arn_for_objects('*'),
    ]
))
```

However, we recommend that you use the methods in the `grants` property when available.

### Manually create and use IAM roles

If you prefer not to use the CDK `grant` methods to create and manage permissions, you must manually create and configure them. You can create IAM roles using the AWS Management Console, AWS CLI, or AWS SDKs. Then, you can pass them into your CDK application manually or use the *role customization* feature.

#### Reference and manage all roles manually

Constructs that require a role have an optional `role` property that you can use to pass in a role object.

 **To reference a role manually**

1. Use `Role.fromRoleName()` to reference your pre-existing role. The following is an example:

   ```javascript
   const existingRole = Role.fromRoleName(stack, 'Role', 'my-pre-existing-role', {
     mutable: false // Prevent CDK from attempting to add policies to this role
   })
   ```

1. Pass the pre-existing role when defining your resource. The following is an example:

   Adapted (not in the official docs): `lambda.Runtime.NODEJS_20_XZ` (not a runtime constant) is changed to `lambda.Runtime.NODEJS_20_X`.

   ```javascript
   const handler = new lambda.Function(stack, 'Handler', { runtime: lambda.Runtime.NODEJS_20_X, handler:
            'index.handler', code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')), // Pass in pre-existing role
            role: existingRole, });
   ```

#### Use the role customization feature

The AWS CDK *role customization* feature generates a report of roles and policies in your CDK app. You can use this feature to generate a report. Then you can substitute pre-created roles for them.

 **To use the role customization feature**

1. Add `Role.customizeRoles()` somewhere towards the top of your CDK application. The following is an example:

   ```javascript
   const stack = new Stack(app, 'LambdaStack');

   // Add this to use the role customization feature
   iam.Role.customizeRoles(stack);

   // Define your resources using L2 constructs
   const key = new kms.Key(stack, 'BucketKey');
   const bucket = new s3.Bucket(stack, 'Bucket', {
     encryptionKey: key,
   });
   const handler = new lambda.Function(stack, 'Handler', {
     runtime: lambda.Runtime.NODEJS_16_X,
     handler: 'index.handler',
     code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
   });

   // The grants.read() is still important. Even though it actually doesn't mutate
   // any policies, it indicates the need for them.
   bucket.grants.read(handler);
   ```

1. When you synthesize your application, the CDK will throw an error, indicating that you need to provide the pre-created role name to `Role.customizeRoles()`. The following is an example of the generated report:

   ```
   <missing role> (LambdaStack/Handler/ServiceRole)

   AssumeRole Policy:
   [
     {
       "Action": "sts:AssumeRole",
       "Effect": "Allow",
       "Principal": {
         "Service": "lambda.amazonaws.com"
       }
     }
   ]

   Managed Policy ARNs:
   [
     "arn:(PARTITION):iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
   ]

   Managed Policies Statements:
   NONE

   Identity Policy Statements:
   [
     {
       "Action": [
         "s3:GetObject*",
         "s3:GetBucket*",
         "s3:List*"
       ],
       "Effect": "Allow",
       "Resource": [
         "(LambdaStack/Bucket/Resource.Arn)",
         "(LambdaStack/Bucket/Resource.Arn)/*"
       ]
     }
   ]
   ```

1. Once the role is created, you can pass it into your application for the resource that it applies to. For example, if the name of the role created for `LambdaStack/Handler/ServiceRole` is `lambda-service-role`, you would update your CDK app as follows:

   ```javascript
   const stack = new Stack(app, 'LambdaStack');

   // Add this to pass in the role
   iam.Role.customizeRoles(stack, {
     usePrecreatedRoles: {
       'LambdaStack/Handler/ServiceRole': 'lambda-service-role',
     },
   });
   ```

   The CDK will now use the pre-created role name anywhere that the role is referenced in the CDK application. It will also continue to generate the report so that any future policy changes can be referenced.

   You will notice that the reference to the Amazon S3 bucket ARN in the report is rendered as (`LambdaStack/Bucket/Resource.Arn`) instead of the actual ARN of the bucket. This is because the bucket ARN is a deploy time value that is not known at synthesis (the bucket hasn’t been created yet). This is another example of why we recommend allowing CDK to manage IAM roles and permissions by using the provided `grant` methods. In order to create the role with the initial policy, the admin will have to create the policy with broader permissions (for example, `arn:aws:s3:::*`).

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/define-iam-l2.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/define-iam-l2.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Dropped languages: csharp, go, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened the language tabs into consecutive unlabeled blocks. Only the blocks for JavaScript / TypeScript, Python and shell were kept; the blocks of the dropped languages and their one-line labels or prose were omitted.
- Distance: CloudFormation templates themselves are covered by aws-cloudformation; Google Cloud IaC is gcp-iac.
- Distance: AWS Lambda here is the AWS service; for Cloudflare Workers, Vercel Functions and Google Cloud Run functions see the `cloudflare-workers`, `vercel` and `gcp-run` skills.
- Distance: IAM itself (policies, roles, the IAM service) is covered by the aws-iam skill; this page covers how the AWS Construct Library expresses grants and roles.
- Corrected from the official docs: `lambda.Runtime.NODEJS_20_XZ` in the pre-existing role example does not exist; it was changed to `lambda.Runtime.NODEJS_20_X`.
- Caution: "The AWS CDK will automatically create the IAM roles needed" means the roles of constructs defined without a `role`; grant methods add policies to the role of the principal being granted and do not create a new IAM role per grant. The `role` property of `lambda.Function` documents "@default - A unique role will be generated for this lambda function." (https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/aws-lambda/lib/function.ts, tag v2.278.0, retrieved 2026-12-03).

## Related

- [developing-cdk-applications](./README.md)
- [Configure environments to use with the AWS CDK](./configure-env.md)
- [Customize constructs from the AWS Construct Library](./cfn-layer.md)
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
- [Permissions and the AWS CDK](../core-concepts/permissions.md)
- [AWS CDK Constructs](../core-concepts/constructs.md)

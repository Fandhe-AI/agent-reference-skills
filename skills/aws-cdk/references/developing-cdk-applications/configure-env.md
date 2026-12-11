---
source: https://docs.aws.amazon.com/cdk/v2/guide/configure-env.html
---

# Configure environments to use with the AWS CDK

## Signature / Usage

You can configure AWS environments in multiple ways to use with the AWS Cloud Development Kit (AWS CDK). The best method of managing AWS environments will vary, based on your specific needs.

Each CDK stack in your application must eventually be associated with an environment to determine where the stack gets deployed to.

For an introduction to AWS environments, see [Environments for the AWS CDK](https://docs.aws.amazon.com/cdk/v2/guide/environments.html).

### Where you can specify environments from

You can specify environments in credentials and configuration files, or by using the [`env`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.Stack.html#env) property of the `Stack` construct from the AWS Construct Library.

#### Credentials and configuration files

You can use the AWS Command Line Interface (AWS CLI) to create `credentials` and `config` files that store, organize, and manage your AWS environment information.

Values stored in these files are organized by *profiles*. How you name your profiles and the key-value pairs in these files will vary based on your method of configuring programmatic access. To learn more about the different methods, see [Configure security credentials for the AWS CDK CLI](https://docs.aws.amazon.com/cdk/v2/guide/configure-access.html).

In general, the AWS CDK resolves AWS account information from your `credentials` file and AWS Region information from your `config` file.

Once you have your `credentials` and `config` files configured, you can specify the environment to use with the AWS CDK CLI and through environment variables.

#### env property of the Stack construct

You can specify the environment for each stack by using the [`env`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.Stack.html#env) property of the `Stack` construct. This property defines an account and Region to use. You can pass hard-coded values to this property or pass environment variables that are offered by the CDK.

To pass environment variables, use the `CDK_DEFAULT_ACCOUNT` and `CDK_DEFAULT_REGION` environment variables. These environment variables can pass values from your `credentials` and `config` files. You can also use logic within your CDK code to determine the values of these environment variables.

### Environment precedence with the AWS CDK

If you use multiple methods of specifying environments, the AWS CDK adheres to the following precedence:

1. Hard-coded values specified with the `env` property of the `Stack` construct.

1. `CDK_DEFAULT_ACCOUNT` and `CDK_DEFAULT_REGION` environment variables specified with the `env` property of the `Stack` construct.

1. Environment information associated with the profile from your `credentials` and `config` files and passed to the CDK CLI using the `--profile` option.

1. The `default` profile from your `credentials` and `config` files.

### When to specify environments

When you develop with the CDK, you start by defining CDK stacks, which contain constructs that represent AWS resources. Next, you synthesize each CDK stack into an AWS CloudFormation template. You then deploy the CloudFormation template to your environment. How you specify environments determines when your environment information gets applied and can affect CDK behavior and outcomes.

#### Specify environments at template synthesis

When you specify environment information using the `env` property of the `Stack` construct, your environment information is applied at template synthesis. Running `cdk synth` or `cdk deploy` produces an environment-specific CloudFormation template.

If you use environment variables within the `env` property, you must use the `--profile` option with CDK CLI commands to pass in the profile containing your environment information from your credentials and configuration files. This information will then be applied at template synthesis to produce an environment-specific template.

Environment information within the CloudFormation template takes precedence over other methods. For example, if you provide a different environment with `cdk deploy --profile <profile>`, the profile will be ignored.

When you provide environment information in this way, you can use environment-dependent code and logic within your CDK app. This also means that the synthesized template could be different, based on the machine, user, or session that it’s synthesized under. This approach is often acceptable or desirable during development, but is not recommended for production use.

#### Specify environments at stack deployment

If you don’t specify an environment using the `env` property of the `Stack` construct, the CDK CLI will produce an environment-agnostic CloudFormation template at synthesis. You can then specify the environment to deploy to by using `cdk deploy --profile <profile>`.

If you don’t specify a profile when deploying an environment-agnostic template, the CDK CLI will attempt to use environment values from the `default` profile of your `credentials` and `config` files at deployment.

If environment information is not available at deployment, AWS CloudFormation will attempt to resolve environment information at deployment through environment-related attributes such as `stack.account`, `stack.region`, and `stack.availabilityZones`.

For environment-agnostic stacks, constructs within the stack cannot use environment information and you cannot use logic that requires environment information. For example, you cannot write code like `if (stack.region ==== 'us-east-1')` or use construct methods that require environment information such as [`Vpc.fromLookup`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2.Vpc.html#static-fromwbrlookupscope-id-options). To use these features, you must specify an environment with the `env` property.

For environment-agnostic stacks, any construct that uses Availability Zones will see two Availability Zones, allowing the stack to be deployed to any Region.

### How to specify environments with the AWS CDK

#### Specify hard-coded environments for each stack

Use the `env` property of the `Stack` construct to specify AWS environment values for your stack. The following is an example:

**Example**

Adapted (not in the official docs): the account IDs are 12-digit placeholders (the source uses IDs that are not 12 digits).

```javascript
const envEU  = { account: '238383838383', region: 'eu-west-1' };
const envUSA = { account: '837873873873', region: 'us-west-2' };

new MyFirstStack(app, 'first-stack-us', { env: envUSA });
new MyFirstStack(app, 'first-stack-eu', { env: envEU });
```

Adapted (not in the official docs): the account IDs are 12-digit placeholders (the source uses IDs that are not 12 digits).

```python
env_EU = cdk.Environment(account="837873873873", region="eu-west-1")
env_USA = cdk.Environment(account="238383838383", region="us-west-2")

MyFirstStack(app, "first-stack-us", env=env_USA)
MyFirstStack(app, "first-stack-eu", env=env_EU)
```

We recommend this approach for production environments. By explicitly specifying the environment in this way, you can ensure that the stack is always deployed to the specific environment.

#### Specify environments using environment variables

The AWS CDK provides two environment variables that you can use within your CDK code: `CDK_DEFAULT_ACCOUNT` and `CDK_DEFAULT_REGION`. When you use these environment variables within the `env` property of your stack instance, you can pass environment information from your credentials and configuration files using the CDK CLI `--profile` option.

The following is an example of how to specify these environment variables:

**Example**
Access environment variables via Node’s `process` object.
You need the `DefinitelyTyped` module to use `process` in TypeScript. `cdk init` installs this module for you. However, you should install this module manually if you are working with a project created before it was added, or if you didn’t set up your project using `cdk init`.

```
npm install @types/node
```

```javascript
new MyDevStack(app, 'dev', {
  env: {
    account: process.env.CDK_DEFAULT_ACCOUNT,
    region: process.env.CDK_DEFAULT_REGION
}});
```
Access environment variables via Node’s `process` object.

```javascript
new MyDevStack(app, 'dev', {
  env: {
    account: process.env.CDK_DEFAULT_ACCOUNT,
    region: process.env.CDK_DEFAULT_REGION
}});
```
Use the `os` module’s `environ` dictionary to access environment variables.

```python
import os
MyDevStack(app, "dev", env=cdk.Environment(
    account=os.environ["CDK_DEFAULT_ACCOUNT"],
    region=os.environ["CDK_DEFAULT_REGION"]))
```
By specifying environments using environment variables, you can have the same CDK stack synthesize to AWS CloudFormation templates for different environments. This means that you can deploy the same CDK stack to different AWS environments without having to modify your CDK code. You only have to specify the profile to use when running `cdk synth`.

This approach is great for development environments when deploying the same stack to different environments. However, we do not recommend this approach for production environments since the same CDK code can synthesize different templates, depending on the machine, user, or session that it’s synthesized under.

#### Specify environments from your credentials and configuration files with the CDK CLI

When deploying an environment-agnostic template, use the `--profile` option with any CDK CLI command to specify the profile to use. The following is an example that deploys a CDK stack named `myStack` using the `prod` profile that is defined in the `credentials` and `config` files:

```bash
$ cdk deploy <myStack> --profile <prod>
```

For more information on the `--profile` option, along with other CDK CLI commands and options, see [AWS CDK CLI command reference](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html).

### Considerations when configuring environments with the AWS CDK

Services that you define by using constructs within your stacks must support the Region that you are deploying to. For a list of supported AWS services per region, see [AWS Services by Region](https://aws.amazon.com/about-aws/global-infrastructure/regional-product-services/).

You must have valid AWS Identity and Access Management (IAM) credentials to perform stack deployments with the AWS CDK into your specified environments.

### Examples

#### Synthesize an environment–agnostic CloudFormation template from a CDK stack

In this example, we create an environment-agnostic CloudFormation template from our CDK stack. We can then deploy this template to any environment.

The following is our example CDK stack. This stack defines an Amazon S3 bucket and a CloudFormation stack output for the bucket’s Region. For this example, `env` is not defined:

**Example**

```javascript
export class CdkAppStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    // Create the S3 bucket
    const bucket = new s3.Bucket(this, 'amzn-s3-demo-bucket', {
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });

    // Create an output for the bucket's Region
    new cdk.CfnOutput(this, 'BucketRegion', {
      value: bucket.env.region,
    });
  }
}
```

```javascript
class CdkAppStack extends cdk.Stack {
  constructor(scope, id, props) {
    super(scope, id, props);

    // Create the S3 bucket
    const bucket = new s3.Bucket(this, 'amzn-s3-demo-bucket', {
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });

    // Create an output for the bucket's Region
    new cdk.CfnOutput(this, 'BucketRegion', {
      value: bucket.env.region,
    });
  }
}
```

Adapted (not in the official docs): `Construct` is imported from `constructs` and `scope` is typed `Construct` (the Python `aws_cdk` package has no `Construct`).

```python
from constructs import Construct

class CdkAppStack(cdk.Stack):

    def __init__(self, scope: Construct, id: str, **kwargs) -> None:
        super().__init__(scope, id, **kwargs)

        # Create the S3 bucket
        bucket = s3.Bucket(self, 'amzn-s3-demo-bucket',
            removal_policy=cdk.RemovalPolicy.DESTROY
        )

        # Create an output for the bucket's Region
        cdk.CfnOutput(self, 'BucketRegion',
            value=bucket.env.region
        )
```

When we run `cdk synth`, the CDK CLI produces a CloudFormation template with the pseudo parameter ` AWS::Region` as the output value for the bucket’s Region. This parameter will be resolved at deployment:

```yaml
Outputs:
  BucketRegion:
    Value:
      Ref: AWS::Region
```

To deploy this stack to an environment that is specified in the `dev` profile of our credentials and configuration files, we run the following:

```bash
$ cdk deploy CdkAppStack --profile dev
```

If we don’t specify a profile, the CDK CLI will attempt to use environment information from the `default` profile in our credentials and configuration files.

#### Use logic to determine environment information at template synthesis

In this example, we configure the `env` property of our `stack` instance to use a valid expression. We specify two additional environment variables, `CDK_DEPLOY_ACCOUNT` and `CDK_DEPLOY_REGION`. These environment variables can override defaults at synthesis time if they exist:

**Example**

```javascript
new MyDevStack(app, 'dev', {
  env: {
    account: process.env.CDK_DEPLOY_ACCOUNT || process.env.CDK_DEFAULT_ACCOUNT,
    region: process.env.CDK_DEPLOY_REGION || process.env.CDK_DEFAULT_REGION
}});
```

```python
MyDevStack(app, "dev", env=cdk.Environment(
    account=os.environ.get("CDK_DEPLOY_ACCOUNT", os.environ["CDK_DEFAULT_ACCOUNT"]),
    region=os.environ.get("CDK_DEPLOY_REGION", os.environ["CDK_DEFAULT_REGION"])
    )
)
```

With our stack’s environment declared this way, we can then write a short script or batch file and set variables from command line arguments, then call `cdk deploy`. The following is an example. Any arguments beyond the first two are passed through to `cdk deploy` to specify command line options or arguments:

**Example**

```bash
#!/usr/bin/env bash
if [[ $# -ge 2 ]]; then
    export CDK_DEPLOY_ACCOUNT=$1
    export CDK_DEPLOY_REGION=$2
    shift; shift
    npx cdk deploy "$@"
    exit $?
else
    echo 1>&2 "Provide account and region as first two args."
    echo 1>&2 "Additional args are passed through to cdk deploy."
    exit 1
fi
```
Save the script as `cdk-deploy-to.sh`, then execute `chmod +x cdk-deploy-to.sh` to make it executable.

Adapted (not in the official docs): the batch and PowerShell paths are double-quoted and passed with `-File`.

```bat
@findstr /B /V @ "%~dpnx0" > "%~dpn0.ps1" && powershell -ExecutionPolicy Bypass -File "%~dpn0.ps1" %*
@exit /B %ERRORLEVEL%
if ($args.length -ge 2) {
    $env:CDK_DEPLOY_ACCOUNT, $args = $args
    $env:CDK_DEPLOY_REGION,  $args = $args
    npx cdk deploy $args
    exit $lastExitCode
} else {
    [console]::error.writeline("Provide account and region as first two args.")
    [console]::error.writeline("Additional args are passed through to cdk deploy.")
    exit 1
}
```
The Windows version of the script uses PowerShell to provide the same functionality as the macOS/Linux version. It also contains instructions to allow it to be run as a batch file so it can be easily invoked from a command line. It should be saved as `cdk-deploy-to.bat`. The file `cdk-deploy-to.ps1` will be created when the batch file is invoked.

We can then write additional scripts that use the `cdk-deploy-to` script to deploy to specific environments. The following is an example:

**Example**

Adapted (not in the official docs): the account IDs are 12-digit placeholders (the source uses IDs that are not 12 digits).

```bash
#!/usr/bin/env bash
# cdk-deploy-to-test.sh
./cdk-deploy-to.sh 123456789012 us-east-1 "$@"
```

Adapted (not in the official docs): `cdk-deploy-to` is run with `call` so that control returns to this batch file, and the account IDs are 12-digit placeholders (the source uses IDs that are not 12 digits).

```bat
@echo off
rem cdk-deploy-to-test.bat
call cdk-deploy-to 135792469012 us-east-1 %*
```

The following is an example that uses the `cdk-deploy-to` script to deploy to multiple environments. If the first deployment fails, the process stops:

**Example**

Adapted (not in the official docs): the account IDs are 12-digit placeholders (the source uses IDs that are not 12 digits).

```bash
#!/usr/bin/env bash
# cdk-deploy-to-prod.sh
./cdk-deploy-to.sh 135792468012 us-west-1 "$@" || exit
./cdk-deploy-to.sh 246813579012 eu-west-1 "$@"
```

Adapted (not in the official docs): `cdk-deploy-to` is run with `call` so that control returns to this batch file, and the account IDs are 12-digit placeholders (the source uses IDs that are not 12 digits).

```bat
@echo off
rem cdk-deploy-to-prod.bat
call cdk-deploy-to 135792469012 us-west-1 %* || exit /B
call cdk-deploy-to 245813579012 eu-west-1 %*
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/configure-env.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/configure-env.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Dropped languages: csharp, go, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened the language tabs into consecutive unlabeled blocks. Only the blocks for JavaScript / TypeScript, Python and shell were kept; the blocks of the dropped languages and their one-line labels or prose were omitted.
- One reference-only sentence ("To learn more about these files, see Configuration and credential file settings in the AWS Command Line Interface User Guide.") was omitted because its emphasis markers cannot be made valid without changing the wording.
- Caution: `removalPolicy: cdk.RemovalPolicy.DESTROY` in the examples deletes the bucket when the stack is deleted; do not use it for buckets that hold data you need to keep.
- Corrected from the official docs: the source says "`AWS_DEFAULT_ACCOUNT` and `AWS_DEFAULT_REGION`"; aws-cdk-lib v2.278.0 `cx-api` (https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/cx-api/lib/cxapi.ts, retrieved 2026-12-03) defines `DEFAULT_ACCOUNT_ENV = 'CDK_DEFAULT_ACCOUNT'` and `DEFAULT_REGION_ENV = 'CDK_DEFAULT_REGION'`, which shows that the variables in the description and the precedence list are `CDK_DEFAULT_ACCOUNT` and `CDK_DEFAULT_REGION` (as in the "Specify environments using environment variables" section of this page).
- Distance: CloudFormation templates themselves are covered by aws-cloudformation; Google Cloud IaC is gcp-iac.
- Adapted from the official docs: the Windows wrapper double-quotes its paths and passes the script with `-File`; the `.bat` examples call `cdk-deploy-to` with `call` so that control returns to the calling batch file.
- Corrected from the official docs: the Python `aws_cdk` package has no `Construct`; the example uses `scope: Construct` with `from constructs import Construct`.
- Corrected from the official docs: the source uses the account IDs `2383838383`, `8373873873`, `123457689`, `135792469`, `135792468`, `246813579` and `245813579`; the AWS Account Management reference (https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-identifiers.html, retrieved 2026-12-03) defines the AWS account ID as "A 12-digit number, such as 012345678901", so the examples use 12-digit placeholders (replace them with your own account IDs).
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [developing-cdk-applications](./README.md)
- [Customize constructs from the AWS Construct Library](./cfn-layer.md)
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
- [Environments for the AWS CDK](../core-concepts/environments.md)
- [AWS CDK bootstrapping](../core-concepts/bootstrapping.md)
- [Context values and the AWS CDK](../core-concepts/context.md)

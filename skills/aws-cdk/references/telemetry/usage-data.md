---
source: https://docs.aws.amazon.com/cdk/v2/guide/usage-data.html
---

# Configure AWS CDK Library usage data reporting

## Signature / Usage

### What is CDK library usage data reporting?

AWS Cloud Development Kit (AWS CDK) applications are configured to collect and report on usage data to gain insight into how the AWS CDK is being used. The CDK team uses this data to do the following:

- **Communicate with customers** – Identify stacks using a construct with known security or reliability issues and send out communication on customer-impacting topics.
- **Inform CDK development** – Gain insight on CDK usage to better inform CDK development.
- **Investigate CDK issues** – When bugs are reported, usage data provides valuable insight to the CDK team when troubleshooting.

### What usage data is collected?

There are two categories of application usage data collected by the CDK:

- General usage data
- Additional usage data

#### General usage data collection

The CDK collects the following types of general usage data from your CDK applications:

- Versions of CDK libraries used.
- Names of constructs used from the following `NPM` modules:
  - AWS CDK core modules
  - AWS Construct Library modules
  - AWS Solutions Constructs module
  - AWS Render Farm Deployment Kit module

> [!NOTE]
> Before version 1.93.0, the AWS CDK reported the names and versions of the modules loaded during synthesis, instead of the constructs used in the stack.

#### Additional usage data collection

Starting with CDK version 2.178.0, usage data collection expanded to include the following additional usage data:

- **CDK–defined property keys** – When you use a built-in property of an L2 construct, the property key will be collected. This includes built-in property keys nested in dictionary objects.
- **Boolean and enum property values from CDK–defined property keys** – For CDK–defined property keys, property values of only Boolean and enum types will be collected. All other types, such as string values or construct references will be redacted.
- **Method name, keys, and property values of Boolean and enum types** – When you use an L2 construct method, we will collect the method name, property keys, and property values of Boolean and enum types.

For property keys and values that you uniquely create, the entire object will be redacted. For example, if you use [`InlineApiDefinition`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_apigateway.InlineApiDefinition.html) to define an OpenAPI specification and pass it into a [`RestApi`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_apigateway.RestApi.html) construct, the entire `InlineApiDefinition` object will be redacted.

For more information on additional usage data collection, including its benefits and potential concerns, see the [CDK Collecting Additional Metadata (under feature flag) \#33198](https://github.com/aws/aws-cdk/discussions/33198) discussion in the *aws-cdk repository*.

### How the CDK collects application usage data

At synthesis, the CDK collects usage data from your application and stores it within the ` AWS::CDK::Metadata` resource. The following is an example of this on a synthesized AWS CloudFormation template:

```yaml
CDKMetadata:
  Type: "AWS::CDK::Metadata"
  Properties:
    Analytics: "v2:deflate64:H4sIAND9SGAAAzXKSw5AMBAA0L1b2PdzBYnEAdio3RglglY60zQi7u6TWL/XKmNUlxeQSOKwaPTBqrNhwEWU3hGHiCzK0dWWfAxoL/Fd8mvk+QkS/0X6BdjnCdgmOOQKWz+AqqLDt2Y3YMnLYWwAAAA="
```

The `Analytics` property is a gzipped, base64-encoded, prefix-encoded list of the constructs in the stack.

### How to opt out or opt in to usage data reporting

Your options to opt out or opt in to general usage data reporting and additional usage data reporting depends on the CDK version you used to originally create your app.

By default, CDK applications are configured to automatically opt in to usage data reporting as follows:

- **All CDK apps** – Opted in to general usage data reporting.
- **CDK apps created with a version older than v2.178.0** – Not automatically opted in to additional usage data reporting.
- **CDK apps created with v2.178.0 or newer** – Opted in to additional usage data reporting.

> [!WARNING]
> If you choose to opt out, the CDK will not be able to identify if you’ve been impacted by security issues and will not send you notifications for them.

#### Opt out of all usage data reporting

To opt out of all usage data reporting, you can use the AWS Cloud Development Kit (AWS CDK) Command Line Interface (CLI) or configure your project’s `cdk.json` file.

**To opt out of all usage data reporting using the CDK CLI**

- Use the `--no-version-reporting` option with any CDK CLI command to opt out for a single command. The following is an example of opting out during template synthesis:

  ```
  $ cdk synth --no-version-reporting
  ```

  Since the CDK synthesizes templates automatically when you run `cdk deploy`, you should also use `--no-version-reporting` with the `cdk deploy` command.

**To opt out of all usage data reporting by configuring the cdk.json file**

1. Set `versionReporting` to `false` in `./cdk.json` or `~/.cdk.json`. This opts you out by default. The following is an example:

   ```json
   {
     "app": "...",
     "versionReporting": false
   }
   ```

1. After configuring, you can override this behavior and opt in by specifying `--version-reporting` on an individual command.

#### Opt out of only the additional usage data reporting

If your CDK app was created with a CDK version older than 2.178.0, you are automatically opted out of additional usage data reporting, even if you are opted in to general usage data reporting. You don’t have to do anything to opt out of additional usage data reporting.

If your CDK app was created with CDK version 2.178.0 or newer, you must opt out of all usage data reporting. You can’t opt out of only the additional usage data reporting.

#### Opt in to usage data reporting

If your CDK app was created with CDK version 2.178.0 or newer, you can opt in to all usage data reporting by setting `versionReporting` to `true`. This is the default behavior of CDK apps.

If your CDK app was created with a CDK version older than 2.178.0, you can opt in to general usage data reporting by setting `versionReporting` to `true`. To opt in to additional usage data reporting, you must enable a feature flag.

> [!NOTE]
> These steps are for CDK apps originally created with a version older than 2.178.0

1. Verify that you are now using CDK version 2.178.0 or newer.

1. In your CDK configuration file, specify `@aws-cdk/core:enableAdditionalMetadataCollection` as `true`. The following is an example:

   ```json
   {
     "context": {
       "@aws-cdk/core:enableAdditionalMetadataCollection": "true"
     }
   }
   ```

1. You can also set the `ENABLE_ADDITIONAL_METADATA_COLLECTION` value as context in your app code with the `postCliContext` property of the [App](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.App.html) class. The following is an example:

   Adapted (not in the official docs): the published `FeatureFlags.of(this).add(...)` call and its `FeatureFlags` import were replaced with `postCliContext` on `new cdk.App(...)`, because `FeatureFlags` has no `add()` method.

   ```javascript
   import * as cdk from 'aws-cdk-lib';
   import * as cx_api from 'aws-cdk-lib/cx-api';
   import { Construct } from 'constructs';

   export class MyStack extends cdk.Stack {
     constructor(scope: Construct, id: string, props?: cdk.StackProps) {
       super(scope, id, props);

       // Your stack resources go here
       new cdk.aws_s3.Bucket(this, 'MyBucket');
     }
   }

   // Set the feature flag ENABLE_ADDITIONAL_METADATA_COLLECTION to true
   const app = new cdk.App({
     postCliContext: { [cx_api.ENABLE_ADDITIONAL_METADATA_COLLECTION]: true },
   });
   new MyStack(app, 'MyStack');
   ```

### Examples

#### General and additional usage data collected from a CDK application

The following is an example of a CDK app:

```javascript
import * as cdk from 'aws-cdk-lib';
import { Construct } from 'constructs';
import * as s3 from 'aws-cdk-lib/aws-s3';

class MyStack extends cdk.Stack {
  constructor(scope, id, props) {
    super(scope, id, props);

    // Create an S3 bucket (L2 construct)
    const myBucket = new s3.Bucket(this, 'MyBucket', {
      bucketName: 'my-cdk-example-bucket', // String type
      versioned: true,                    // Boolean type
      removalPolicy: cdk.RemovalPolicy.DESTROY, // ENUM type
      lifecycleRules: [{                  // Array of object type
        expirationDate: new Date('2019-10-01'),
        objectSizeLessThan: 600,
        objectSizeGreaterThan: 500,
      }],
    });

    // Use a method of the L2 construct to define additional properties
    myBucket.addLifecycleRule({
      id: 'ExpireOldObjects',
      enabled: true, // Boolean
      expiration: cdk.Duration.days(90), // Expire objects after 90 days
    });
  }
}

// Define the CDK app and stack
const app = new cdk.App();
new MyStack(app, 'MyStack');
app.synth();
```

At synthesis, usage data is collected, compressed, and stored in the ` AWS::CDK::Metadata` resource.

The following is an example of general usage data collected with a CDK version older than 2.178.0:

```json
{
    "fqn": "aws-cdk-lib.aws-s3.Bucket",
    "version": "v2.170.0"
}
```

The following is an example of usage data collected, including the additional usage data introduced in CDK version 2.178.0:

```json
{
    "fqn": "aws-cdk-lib.aws_s3.Bucket",
    "version": "2.170.0",
    "metadata": [
        {
            "type": "aws:cdk:analytics:construct",
            "data": {
                "bucketName": "*",
                "versioned": true,
                "removalPolicy": "cdk.RemovalPolicy.DESTROY",
                "lifecycleRules": [
                    {
                        "expirationDate": "*",
                        "objectSizeLessThan": "*",
                        "objectSizeGreaterThan": "*"
                    }
                ]
            }
        },
        {
            "type": "aws:cdk:analytics:method",
            "data": {
                "name": "addLifecycleRule",
                "prop": {
                    "id": "*",
                    "enabled": true,
                    "expiration": "*",
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/usage-data.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/usage-data.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Mechanical change: headings were lowered one level so the page title stays the only H1, the `+` list markers were written as `-`, the spaces just inside code spans and emphasis markers around links were removed, and the **Note** / **Warning** callouts were written as GitHub alerts; the wording is unchanged.
- Corrected from the official docs: the source says "You can also use the `ENABLE_ADDITIONAL_METADATA_COLLECTION` value with the ` [FeatureFlags](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.FeatureFlags.html) ` class."; aws-cdk-lib v2.278.0 (https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/core/lib/feature-flags.ts, retrieved 2026-12-04) shows that `FeatureFlags` has only `of()` and `isEnabled()`, which reads the flag from the construct node context, so the published `FeatureFlags.of(this).add(cx_api.ENABLE_ADDITIONAL_METADATA_COLLECTION, true);` cannot set it; the sentence was rewritten to set that context with `App` `postCliContext`.
- Adapted (not in the official docs): the third step's example replaces the `FeatureFlags.of(this).add(...)` call and the `import { FeatureFlags } from 'aws-cdk-lib';` line with `new cdk.App({ postCliContext: { [cx_api.ENABLE_ADDITIONAL_METADATA_COLLECTION]: true } })`, the form the aws-cdk test at tag v2.278.0 uses to enable the flag (https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/core/test/metadata-resource.test.ts, retrieved 2026-12-04). Checked locally with aws-cdk-lib 2.278.0: the published code fails `tsc` with "Property 'add' does not exist on type 'FeatureFlags'", the adapted code compiles, and the bucket gets `aws:cdk:analytics:construct` metadata only when the flag is set. The fence keeps the published `javascript` tag although the code uses TypeScript type annotations.
- Caution: per the `AppProps.postCliContext` documentation in aws-cdk-lib v2.278.0 (https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/core/lib/app.ts), context set there takes precedence over `--context` on the CLI and the `context` key in `cdk.json`, so a `cdk.json` value for this flag no longer applies once the app sets it in code.
- Caution: the example stack uses `removalPolicy: cdk.RemovalPolicy.DESTROY`, so removing the stack deletes the bucket; it is an illustration of the collected data, not a recommended production setting.
- Caution: the second JSON example is described as including the additional usage data introduced in 2.178.0, yet it shows `"version": "2.170.0"`, and the two examples differ in spelling (`aws-s3` / `aws_s3`, `v2.170.0` / `2.170.0`); all are kept as published.
- The `\#33198` in the discussion link title is kept as published.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [telemetry](./README.md)
- [Configure CDK CLI telemetry](./cli-telemetry.md)
- [AWS CDK versioning and stability](../overview/versioning.md)
- [AWS CDK CLI](../overview/cli.md)
- [Feature flags](../core-concepts/featureflags.md)

---
source: https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-gs.html
---

# Getting started with the CDK Toolkit Library

## Signature / Usage

Get started with using the AWS CDK Toolkit Library to programmatically perform CDK actions, such as synthesis and deployment, in your code.

### Prerequisites

1. Supported version of Node.js installed.

1. AWS credentials configured.

1. Basic familiarity with the AWS CDK.

For more information, see [AWS CDK prerequisites](https://docs.aws.amazon.com/cdk/v2/guide/prerequisites.html).

### Step 1: Installing the CDK Toolkit Library

Install the CDK Toolkit Library package in your project’s development environment by running the following:

```
npm install --save @aws-cdk/toolkit-lib
```

### Step 2: Initializing the CDK Toolkit Library

Create a CDK Toolkit instance to perform programmatic actions on your CDK app.

```typescript
import { Toolkit } from '@aws-cdk/toolkit-lib';

const toolkit = new Toolkit({
    // Optional configuration options go here
});
```

You can customize the CDK Toolkit instance during creation. For instructions, see [Configure your CDK Toolkit instance](https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-configure.html).

### Step 3: Creating a cloud assembly source for your CDK app

A cloud assembly source provides instructions for generating CloudFormation templates from your CDK app. You can create one in multiple ways. The following are a few examples:

1. **An inline assembly builder function**:

   ```typescript
   import * as cdk from 'aws-cdk-lib';
   
   const cloudAssemblySource = await toolkit.fromAssemblyBuilder(async () => {
     const app = new cdk.App();
     new MyStack(app, 'MyStack');
     return app.synth();
   });
   ```

1. **An existing CDK app file**:

   ```typescript
   const cloudAssemblySource = await toolkit.fromCdkApp("ts-node app.ts");
   ```

For more information, see [Configure cloud assembly sources](https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-configure-ca.html).

### Step 4: Defining programmatic actions for your CDK app

Now that you’ve created a CDK Toolkit instance and cloud assembly source, you can start to define programmatic actions. The following is a basic example that creates a deployment of the `MyStack` stack:

```typescript
import { StackSelectionStrategy } from '@aws-cdk/toolkit-lib';

await toolkit.deploy(cloudAssemblySource, {
  stacks: {
    strategy: StackSelectionStrategy.PATTERN_MUST_MATCH, // Deploy only stacks that exactly match the provided patterns
    patterns: ["MyStack"],
  },
});
```

### Step 5: Customizing the CDK Toolkit further

You can configure and customize the CDK Toolkit further for your needs:
- **Messages and interactions** - Configure how the CDK Toolkit communicates with users and applications. See [Configure messages & interactions](https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-configure-messages.html).
- **Error handling** - Implement structured error handling for CDK operations. See [Configure error handling](https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-configure.html#toolkit-library-configure-errors).

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-gs.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-gs.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Distance: CloudFormation templates themselves are covered by aws-cloudformation; Google Cloud IaC is gcp-iac; CDK for Terraform is out of scope.

## Related

- [cdk-toolkit-library](./README.md)
- [CDK Toolkit Library overview](../overview/toolkit-library.md)
- [Configuring CDK Toolkit programmatic actions](./toolkit-library-actions.md)

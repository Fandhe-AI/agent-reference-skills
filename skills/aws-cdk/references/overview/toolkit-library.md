---
source: https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library.html
---

# Perform programmatic actions using the CDK Toolkit Library

## Signature / Usage

### Understanding the CDK Toolkit Library

The CDK Toolkit Library enables you to perform CDK actions programmatically through code instead of using CLI commands. You can use this library to create custom tools, build specialized CLI applications, and integrate CDK capabilities into your development workflows.

 **Manage your infrastructure lifecycle with programmatic control**   
The CDK Toolkit Library provides programmatic interfaces for the following CDK actions:  
- **Synthesis** - Generate AWS CloudFormation templates and deployment artifacts.
- **Deployment** - Provision or update infrastructure using CloudFormation templates.
- **Refactor** - Preserve deployed resources when refactoring CDK code, such as renaming constructs or moving them between stacks.
- **List** - View information about stacks and their dependencies.
- **Watch** - Monitor CDK apps for local changes.
- **Rollback** - Return stacks to their last stable state.
- **Destroy** - Remove CDK stacks and associated resources.

 **Enhance and customize your infrastructure management**   
- **Control through code** - Integrate infrastructure management directly into your applications and build responsive deployment pipelines.
- **Manage cloud assemblies** - Create, inspect, and transform your infrastructure definitions before deployment.
- **Customize deployments** - Configure parameters, rollback behavior, and monitoring to match your requirements.
- **Preserve resources during refactoring** - Automatically detect and preserve resources when you refactor CDK code.
- **Handle errors precisely** - Implement structured error handling with detailed diagnostic information.
- **Tailor communications** - Configure custom progress indicators and logging through `IoHost` implementations.
- **Connect with AWS** - Configure profiles, Regions, and authentication flows programmatically.

### Choosing when to use the CDK Toolkit Library

The CDK Toolkit Library is particularly valuable when you need to:
- Automate infrastructure deployments as part of CI/CD pipelines.
- Build custom deployment tools tailored to your organization’s needs.
- Integrate CDK actions into existing applications or platforms.
- Create specialized deployment workflows with custom validation or approval steps.
- Implement advanced infrastructure management patterns across multiple environments.
- Automate refactoring operations to preserve resources when you refactor CDK code.

### Using the CDK Toolkit Library

The following example shows how to create and deploy a simple S3 bucket using the CDK Toolkit Library:

```typescript
// Import required packages
import { Toolkit } from '@aws-cdk/toolkit-lib';
import { App, Stack } from 'aws-cdk-lib';
import * as s3 from 'aws-cdk-lib/aws-s3';

// Create and configure the CDK Toolkit
const toolkit = new Toolkit();

// Create a cloud assembly source with an inline app
const cloudAssemblySource = await toolkit.fromAssemblyBuilder(async () => {
   const app = new App();
   const stack = new Stack(app, 'SimpleStorageStack');

   // Create an S3 bucket in the stack
   new s3.Bucket(stack, 'MyFirstBucket', {
      versioned: true
   });

   return app.synth();
});

// Deploy the stack
await toolkit.deploy(cloudAssemblySource);
```

 **What you can do next**   
- **Automate deployments** - Trigger deployments programmatically and add pre/post deployment steps.
- **Integrate with systems** - Connect with CI/CD workflows, custom tools, and monitoring solutions.
- **Control deployment details** - Configure fine-grained options for stack selection and multi-environment deployments.
- **Enhance reliability** - Implement production-ready error handling and deployment progress tracking.
- **Automate refactoring** - Detect and preserve resources when you refactor CDK code.

### Next steps

To begin using the CDK Toolkit Library, see [Get started with the CDK Toolkit Library](https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-gs.html).

### Learn more

To learn more about the CDK Toolkit Library, see the following:
- [ReadMe](https://www.npmjs.com/package/@aws-cdk/toolkit-lib) in the *@aws-cdk/toolkit-lib* `npm` package.
- [AWS CDK Toolkit Library API Reference](https://docs.aws.amazon.com/cdk/api/toolkit-lib/).

### Tools that work with the AWS CDK

You can use other tools with the AWS CDK to improve your development workflows.

#### AWS Toolkit for Visual Studio Code

The [AWS Toolkit for Visual Studio Code](https://aws.amazon.com/visualstudiocode/) is an open source plugin for Visual Studio Code that makes it easier to create, debug, and deploy applications on AWS. The toolkit provides an integrated experience for developing AWS CDK applications. It includes the AWS CDK Explorer feature to list your AWS CDK projects and browse the various components of the CDK application. [Install the AWS Toolkit](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/setup-toolkit.html) and learn more about [using the AWS CDK Explorer](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/cdk-explorer.html).

#### AWS SAM integration

Use the AWS CDK and the AWS Serverless Application Model (AWS SAM) together to locally build and test serverless applications defined in the CDK. For complete information, see [AWS Cloud Development Kit (AWS CDK)](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-cdk.html) in the *AWS Serverless Application Model Developer Guide*. To install the AWS SAM CLI, see [Install the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-install.html).

#### AWS Emulator integration

Use the AWS CDK with the AWS Emulator to deploy and test CDK applications locally, without an AWS account. For complete information, see [Locally deploy and test AWS CDK applications with the AWS Emulator](https://docs.aws.amazon.com/cdk/v2/guide/testing-locally-aws-emulator.html). To install and start the emulator, see [Getting started](https://docs.aws.amazon.com/emulator/latest/userguide/getting-started.html) in the *AWS Emulator User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Source: https://docs.aws.amazon.com/cdk/v2/guide/tools.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/tools.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10): merged as "Tools that work with the AWS CDK" (decision 2026-12-02).
- The example calls `toolkit.deploy` and creates a real S3 bucket in the account of the active credentials.
- Mechanical change (MD037): spaces just inside emphasis markers (`* text*`, `**text **`) were removed; the wording is unchanged.

## Related

- [overview](./README.md)
- [AWS CDK CLI](./cli.md)
- [Security for the AWS Cloud Development Kit (AWS CDK)](./security.md)

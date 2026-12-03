---
source: https://docs.aws.amazon.com/lambda/latest/dg/typescript-package.html
---

# Deploy transpiled TypeScript code in Lambda with .zip file archives

## Signature / Usage

Before you can deploy TypeScript code to AWS Lambda, you need to transpile it into JavaScript. This page explains three ways to build and deploy TypeScript code to Lambda with .zip file archives:
- [Using AWS Serverless Application Model (AWS SAM)](https://docs.aws.amazon.com/lambda/latest/dg/typescript-package.html#aws-sam-ts)
- [Using the AWS Cloud Development Kit (AWS CDK)](https://docs.aws.amazon.com/lambda/latest/dg/typescript-package.html#aws-cdk-ts)
- [Using the AWS Command Line Interface (AWS CLI) and esbuild](https://docs.aws.amazon.com/lambda/latest/dg/typescript-package.html#aws-cli-ts)

AWS SAM and AWS CDK simplify building and deploying TypeScript functions. The [AWS SAM template specification](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification.html) provides a simple and clean syntax to describe the Lambda functions, APIs, permissions, configurations, and events that make up your serverless application. With the [AWS CDK](https://docs.aws.amazon.com/cdk/v2/guide/home.html), you can build reliable, scalable, cost-effective applications in the cloud with the considerable expressive power of a programming language. The AWS CDK is intended for moderately to highly experienced AWS users. Both the AWS CDK and the AWS SAM use esbuild to transpile TypeScript code into JavaScript.

### Using AWS SAM to deploy TypeScript code to Lambda

Follow the steps below to download, build, and deploy a sample Hello World TypeScript application using the AWS SAM. This application implements a basic API backend. It consists of an Amazon API Gateway endpoint and a Lambda Event Function. When you send a GET request to the API Gateway endpoint, the Lambda function is invoked. The function returns a `hello world` message.

> [!NOTE]
> AWS SAM uses esbuild to create Node.js Lambda functions from TypeScript code. esbuild support is currently in public preview. During public preview, esbuild support might be subject to backwards incompatible changes.

**Prerequisites**

To complete the steps in this section, you must have the following:
- [AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
- [AWS SAM CLI version 1.75 or later](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-install.html)
- Node.js

**Deploy a sample AWS SAM application**

1. Initialize the application using the Hello World TypeScript template.

   ```bash
   sam init --app-template hello-world-typescript --name sam-app --package-type Zip --runtime nodejs24.x
   ```

1. (Optional) The sample application includes configurations for commonly used tools, such as [ESLlint](https://eslint.org/) for code linting and [Jest](https://jestjs.io/) for unit testing. To run lint and test commands:

   Adapted (not in the official docs): the commands run in a subshell so the working directory stays at the directory that contains `sam-app` for the next step.

   ```bash
   (
     cd sam-app/hello-world
     npm install
     npm run lint
     npm run test
   )
   ```

1. Build the app.

   ```bash
   cd sam-app
   sam build
   ```

1. Deploy the app.

   ```bash
   sam deploy --guided
   ```

1. Follow the on-screen prompts. To accept the default options provided in the interactive experience, respond with `Enter`.

1. The output shows the endpoint for the REST API. Open the endpoint in a browser to test the function. You should see this response:

   ```json
   {"message":"hello world"}
   ```

1. This is a public API endpoint that is accessible over the internet. We recommend that you delete the endpoint after testing.

   ```bash
   sam delete
   ```

### Using the AWS CDK to deploy TypeScript code to Lambda

Follow the steps below to build and deploy a sample TypeScript application using the AWS CDK. This application implements a basic API backend. It consists of an API Gateway endpoint and a Lambda function. When you send a GET request to the API Gateway endpoint, the Lambda function is invoked. The function returns a `hello world` message.

**Prerequisites**

To complete the steps in this section, you must have the following:
- [AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
- [AWS CDK version 2](https://docs.aws.amazon.com/cdk/v2/guide/getting_started.html#getting_started_prerequisites)
- Node.js
- Either [Docker](https://www.docker.com/get-started/) or [esbuild](https://esbuild.github.io/)

**Deploy a sample AWS CDK application**

1. Create a project directory for your new application.

   ```bash
   mkdir hello-world
   cd hello-world
   ```

1. Initialize the app.

   ```bash
   cdk init app --language typescript
   ```

1. Add the [@types/aws-lambda](https://www.npmjs.com/package/@types/aws-lambda) package as a development dependency. This package contains the type definitions for Lambda.

   ```bash
   npm install -D @types/aws-lambda
   ```

1. Open the **lib** directory. You should see a file called **hello-world-stack.ts**. Create two new files in this directory: **hello-world.function.ts** and **hello-world.ts**.

1. Open **hello-world.function.ts** and add the following code to the file. This is the code for the Lambda function.

   > [!NOTE]
   > The `import` statement imports the type definitions from [@types/aws-lambda](https://www.npmjs.com/package/@types/aws-lambda). It does not import the `aws-lambda` NPM package, which is an unrelated third-party tool. For more information, see [aws-lambda](https://github.com/DefinitelyTyped/DefinitelyTyped/tree/master/types/aws-lambda) in the DefinitelyTyped GitHub repository.

   Adapted (not in the official docs): the handler logs the Lambda request ID (`context.awsRequestId`), method and path instead of the whole API Gateway event, which can include credentials.

   ```typescript
   import { Context, APIGatewayProxyResult, APIGatewayEvent } from 'aws-lambda';
   
   export const handler = async (event: APIGatewayEvent, context: Context): Promise<APIGatewayProxyResult> => {
       console.log(`Request ID: ${context.awsRequestId}, method: ${event.httpMethod}, path: ${event.path}`);
       console.log(`Context: ${JSON.stringify(context, null, 2)}`);
       return {
           statusCode: 200,
           body: JSON.stringify({
               message: 'hello world',
           }),
       };
   };
   ```

1. Open **hello-world.ts** and add the following code to the file. This contains the [NodejsFunction construct](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda_nodejs-readme.html), which creates the Lambda function, and the [LambdaRestApi construct](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_apigateway.LambdaRestApi.html), which creates the REST API.

   ```typescript
   import { Construct } from 'constructs';
   import { NodejsFunction } from 'aws-cdk-lib/aws-lambda-nodejs';
   import { LambdaRestApi } from 'aws-cdk-lib/aws-apigateway';
     
   export class HelloWorld extends Construct {
     constructor(scope: Construct, id: string) {
       super(scope, id);
       const helloFunction = new NodejsFunction(this, 'function');
       new LambdaRestApi(this, 'apigw', {
         handler: helloFunction,
       });
     }
   }
   ```

   The `NodejsFunction` construct assumes the following by default:
   - Your function handler is called `handler`.
   - The .ts file that contains the function code (**hello-world.function.ts**) is in the same directory as the .ts file that contains the construct (**hello-world.ts**). The construct uses the construct's ID ("hello-world") and the name of the Lambda handler file ("function") to find the function code. For example, if your function code is in a file called **hello-world.my-function.ts**, the **hello-world.ts** file must reference the function code like this:

     ```typescript
     const helloFunction = new NodejsFunction(this, 'my-function');
     ```

   You can change this behavior and configure other esbuild parameters. For more information, see [Configuring esbuild](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda_nodejs-readme.html#configuring-esbuild) in the AWS CDK API reference.

1. Open **hello-world-stack.ts**. This is the code that defines your [AWS CDK stack](https://docs.aws.amazon.com/cdk/v2/guide/stacks.html). Replace the code with the following:

   ```typescript
   import { Stack, StackProps } from 'aws-cdk-lib';
   import { Construct } from 'constructs';
   import { HelloWorld } from './hello-world';
     
   export class HelloWorldStack extends Stack {
     constructor(scope: Construct, id: string, props?: StackProps) {
       super(scope, id, props);
       new HelloWorld(this, 'hello-world');
     }
   }
   ```

1. from the `hello-world` directory containing your `cdk.json` file, deploy your application.

   ```bash
   cdk deploy
   ```

1. The AWS CDK builds and packages the Lambda function using esbuild, and then deploys the function to the Lambda runtime. The output shows the endpoint for the REST API. Open the endpoint in a browser to test the function. You should see this response:

   ```json
   {"message":"hello world"}
   ```

   This is a public API endpoint that is accessible over the internet. We recommend that you delete the endpoint after testing.

### Using the AWS CLI and esbuild to deploy TypeScript code to Lambda

The following example demonstrates how to transpile and deploy TypeScript code to Lambda using esbuild and the AWS CLI. esbuild produces one JavaScript file with all dependencies. This is the only file that you need to add to the .zip archive.

**Prerequisites**

To complete the steps in this section, you must have the following:
- [AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
- Node.js
- An [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html) for the Lambda function
- For Windows users, a zip file utility such as [7zip](https://www.7-zip.org/download.html).

**Deploy a sample function**

1. On your local machine, create a project directory for your new function. 

1. Create a new Node.js project with npm or a package manager of your choice.

   ```bash
   npm init
   ```

1. Add the [@types/aws-lambda](https://www.npmjs.com/package/@types/aws-lambda) and [esbuild](https://esbuild.github.io/) packages as development dependencies. The `@types/aws-lambda` package contains the type definitions for Lambda.

   ```bash
   npm install -D @types/aws-lambda esbuild
   ```

1. Create a new file called **index.ts**. Add the following code to the new file. This is the code for the Lambda function. The function returns a `hello world` message. The function doesn't create any API Gateway resources.

   > [!NOTE]
   > The `import` statement imports the type definitions from [@types/aws-lambda](https://www.npmjs.com/package/@types/aws-lambda). It does not import the `aws-lambda` NPM package, which is an unrelated third-party tool. For more information, see [aws-lambda](https://github.com/DefinitelyTyped/DefinitelyTyped/tree/master/types/aws-lambda) in the DefinitelyTyped GitHub repository.

   Adapted (not in the official docs): the handler logs the Lambda request ID (`context.awsRequestId`), method and path instead of the whole API Gateway event, which can include credentials.

   ```typescript
   import { Context, APIGatewayProxyResult, APIGatewayEvent } from 'aws-lambda';
   
   export const handler = async (event: APIGatewayEvent, context: Context): Promise<APIGatewayProxyResult> => {
     console.log(`Request ID: ${context.awsRequestId}, method: ${event.httpMethod}, path: ${event.path}`);
     console.log(`Context: ${JSON.stringify(context, null, 2)}`);
     return {
         statusCode: 200,
         body: JSON.stringify({
             message: 'hello world',
         }),
      };
   };
   ```

1. Add a build script to the **package.json** file. This configures esbuild to automatically create the .zip deployment package. For more information, see [Build scripts](https://esbuild.github.io/getting-started/#build-scripts) in the esbuild documentation.

   *Linux and MacOS*

   ```json
   "scripts": {
     "prebuild": "rm -rf dist",
     "build": "esbuild index.ts --bundle --minify --sourcemap --platform=node --target=es2020 --outfile=dist/index.js",
     "postbuild": "cd dist && zip -r index.zip index.js*"
   },
   ```

   *Windows*

   In this example, the `"postbuild"` command uses the [7zip](https://www.7-zip.org/download.html) utility to create your .zip file. Use your own preferred Windows zip utility and modify the command as necessary.

   ```json
   "scripts": {
     "prebuild": "del /q dist",
     "build": "esbuild index.ts --bundle --minify --sourcemap --platform=node --target=es2020 --outfile=dist/index.js",
     "postbuild": "cd dist && 7z a -tzip index.zip index.js*"
   },
   ```

1. Build the package.

   ```bash
   npm run build
   ```

1. Create a Lambda function using the .zip deployment package. Replace the highlighted text with the Amazon Resource Name (ARN) of your [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).

   ```bash
   aws lambda create-function --function-name hello-world --runtime "nodejs24.x" --role {{arn:aws:iam::123456789012:role/lambda-ex}} --zip-file "fileb://dist/index.zip" --handler index.handler
   ```

1. [Run a test event](https://docs.aws.amazon.com/lambda/latest/dg/testing-functions.html) to confirm that the function returns the following response. If you want to invoke this function using API Gateway, [create and configure a REST API](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-create-api.html).

   ```json
   {
     "statusCode": 200,
     "body": "{\"message\":\"hello world\"}"
   }
   ```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/typescript-package.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/typescript-package.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Distinct from: the `aws-cdk` skill (CDK constructs) and the `aws-cloudformation` skill (CloudFormation / AWS SAM templates); this page shows only the Lambda-specific usage. Google Cloud IaC is covered by `gcp-iac`.
- Destructive: `sam delete` deletes the CloudFormation stack and its resources, including the public API endpoint; run it only for the example stack you deployed.
- Adapted from the official docs: the optional `npm install` / `npm run lint` / `npm run test` commands run in a subshell, so the following `cd sam-app` still runs from the directory that contains `sam-app`.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Adapted from the official docs: the API Gateway examples log only `context.awsRequestId`, `event.httpMethod` and `event.path` instead of `JSON.stringify(event)` (these do not throw for a test event such as `{}`, which has no `requestContext`), because the full event carries request headers (such as `Authorization` and `Cookie`) and the body, which would be written to CloudWatch Logs.

## Related

- [programming-languages](./README.md)
- [lambda-typescript](./lambda-typescript.md)
- [typescript-handler](./typescript-handler.md)
- [typescript-image](./typescript-image.md)
- [typescript-context](./typescript-context.md)
- [typescript-logging](./typescript-logging.md)
- [typescript-tracing](./typescript-tracing.md)
- [lambda-nodejs](./lambda-nodejs.md)
- [lambda-python](./lambda-python.md)

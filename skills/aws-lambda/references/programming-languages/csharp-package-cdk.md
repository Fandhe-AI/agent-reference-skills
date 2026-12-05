---
source: https://docs.aws.amazon.com/lambda/latest/dg/csharp-package-cdk.html
---

# Deploy C\# Lambda Event Functions using AWS CDK

## Signature / Usage

The AWS Cloud Development Kit (AWS CDK) is an open-source software development framework for defining cloud infrastructure as code with modern programming languages and frameworks like .NET. AWS CDK projects are executed to generate CloudFormation templates which are then used to deploy your code.

To build and deploy an example Hello world .NET application using the AWS CDK, follow the instructions in the following sections. The sample application implements a basic API backend consisting of an API Gateway endpoint and a Lambda function. API Gateway invokes the Lambda function when you send an HTTP GET request to the endpoint. The function returns a Hello world message, along with the IP address of the Lambda instance that processes your request.

### Prerequisites

**.NET 8 SDK**  
Install the [.NET 8](https://dotnet.microsoft.com/en-us/download/dotnet/8.0) SDK and Runtime.

**AWS CDK version 2**  
To learn how to install the latest version of the AWS CDK see [Getting started with the AWS CDK](https://docs.aws.amazon.com/cdk/v2/guide/getting_started.html) in the *AWS Cloud Development Kit (AWS CDK) v2 Developer Guide*.

### Deploy a sample AWS CDK application

1. Create a project directory for the sample application and navigate into it.

   ```
   mkdir hello-world
   cd hello-world
   ```

1. Initialize a new AWS CDK application by running the following command.

   ```
   cdk init app --language csharp
   ```

   The command creates the following files and directories in your project directory

   ```
   ├── README.md
   ├── cdk.json
   └── src
       ├── HelloWorld
       │   ├── GlobalSuppressions.cs
       │   ├── HelloWorld.csproj
       │   ├── HelloWorldStack.cs
       │   └── Program.cs
       └── HelloWorld.sln
   ```

1. Open the `src` directory and create a new Lambda function using the .NET CLI. This is the function you deploy using the AWS CDK. In this example, you create a Hello world function named `HelloWorldLambda`using the `lambda.EmptyFunction` template.

   ```
   cd src
   dotnet new lambda.EmptyFunction -n HelloWorldLambda
   ```

   After this step, your directory structure inside your project directory should look like the following.

   ```
   ├── README.md
   ├── cdk.json
   └── src
       ├── HelloWorld
       │   ├── GlobalSuppressions.cs
       │   ├── HelloWorld.csproj
       │   ├── HelloWorldStack.cs
       │   └── Program.cs
       ├── HelloWorld.sln
       └── HelloWorldLambda
           ├── src
           │   └── HelloWorldLambda
           │       ├── Function.cs
           │       ├── HelloWorldLambda.csproj
           │       ├── Readme.md
           │       └── aws-lambda-tools-defaults.json
           └── test
               └── HelloWorldLambda.Tests
                   ├── FunctionTest.cs
                   └── HelloWorldLambda.Tests.csproj
   ```

1. Open the `HelloWorldStack.cs` file from the `src/HelloWorld` directory. Replace the contents of the file with the following code.

   This is the code to compile and bundle the application code, as well as the definition of the Lambda function itself. the `BundlingOptions` object allows a zip file to be created, along with a set of commands that are used to generate the contents of the zip file. In this instance, the `dotnet lambda package` command is used to compile and generate the zip file.

1. To deploy your application, run the following command.

   Adapted (not in the official docs): `cd ..` is added so that `cdk deploy` runs from the project directory that contains `cdk.json` (the previous step left you in `src`).

   ```
   cd ..
   cdk deploy
   ```

1. Invoke your deployed Lambda function using the .NET Lambda CLI.

   ```
   dotnet lambda invoke-function HelloWorldFunction -p "hello world"
   ```

1. After you've finished testing, you can delete the resources you created, unless you want to retain them. Run the following command to delete your resources.

   ```
   cdk destroy
   ```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/csharp-package-cdk.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/csharp-package-cdk.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: csharp (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Caution: the prerequisites do not list the Lambda .NET tooling that the steps use (`dotnet new lambda.EmptyFunction`, `dotnet lambda package`, `dotnet lambda invoke-function`). https://docs.aws.amazon.com/lambda/latest/dg/csharp-package-cli.html (retrieved 2026-12-02) lists them as prerequisites: `dotnet new install Amazon.Lambda.Templates` and `dotnet tool install -g Amazon.Lambda.Tools`.
- Destructive: `cdk destroy` deletes the CloudFormation stack and its resources, including the public API endpoint; run it only for the example stack you deployed.
- Distinct from: the AWS CDK itself (constructs, the `cdk` CLI) is covered by the `aws-cdk` skill; this page covers only the Lambda sample application built with it.
- Adapted (not in the official docs): `cd ..` is added before `cdk deploy`, because the source runs `cd src` earlier and never returns to the project directory; https://docs.aws.amazon.com/cdk/v2/guide/cli.html (retrieved 2026-12-02) states that "The CDK CLI looks for `cdk.json` in the current working directory when attempting to run your app."
- Adapted from the official docs: the `HelloWorldStack.cs` code block is not reproduced here; copy it from https://docs.aws.amazon.com/lambda/latest/dg/csharp-package-cdk.html before `cdk deploy`.

## Related

- [programming-languages](./README.md)
- [csharp-package-cli](./csharp-package-cli.md)
- [csharp-package-sam](./csharp-package-sam.md)
- [csharp-image](./csharp-image.md)
- [dotnet-native-aot](./dotnet-native-aot.md)
- [csharp-context](./csharp-context.md)

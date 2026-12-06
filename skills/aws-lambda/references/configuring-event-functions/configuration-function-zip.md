---
source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-zip.html
---

# Deploying Lambda Event Functions as .zip file archives

## Signature / Usage

When you create a Lambda Event Function, you package your function code into a deployment package. Lambda supports two types of deployment packages: container images and .zip file archives. The workflow to create a function depends on the deployment package type. To configure a function defined as a container image, see [Create a Lambda Event Function using a container image](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html).

You can use the Lambda console and the Lambda API to create a function defined with a .zip file archive. You can also upload an updated .zip file to change the function code.

By default, when you upload a .zip file, Lambda stores a copy of your source code in Lambda-managed storage. With [self-managed S3 code storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html), Lambda reads your source code from your S3 bucket during function creation and update operations, and does not store a separate copy of your source code. Lambda still creates an internal optimized representation of your code for invocation. Your source code in S3 is not accessed on every cold start.

> [!NOTE]
> You cannot change the [deployment package type](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunction.html#lambda-CreateFunction-request-PackageType) (.zip or container image) for an existing function. For example, you cannot convert a container image function to use a .zip file archive. You must create a new function.

### Creating the function

When you create a function defined with a .zip file archive, you choose a code template, the language version, and the execution role for the function. You add your function code after Lambda creates the function.

**To create the function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose **Create Event Function**.

1. Choose **Author from scratch** or **Use a blueprint** to create your function.

1. Under **Basic information**, do the following:

   1. For **Function name**, enter the function name. Function names are limited to 64 characters in length.

   1. For **Runtime**, choose the language version to use for your function.

   1. (Optional) For **Architecture**, choose the instruction set architecture to use for your function. The default architecture is x86\_64. When you build the deployment package for your function, make sure that it is compatible with this [instruction set architecture](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html).

1. (Optional) Under **Permissions**, expand **Change default execution role**. You can create a new **Execution role** or use an existing role.

1. (Optional) Expand **Advanced settings**. You can choose a **Code signing configuration** for the function. You can also configure an (Amazon VPC) for the function to access.

1. Choose **Create Event Function**.

Lambda creates the new function. You can now use the console to add the function code and configure other function parameters and features. For code deployment instructions, see the handler page for the runtime your function uses.

#### Node.js

[Deploy Node.js Lambda Event Functions with .zip file archives](https://docs.aws.amazon.com/lambda/latest/dg/nodejs-package.html)

#### Python

 [Working with .zip file archives for Python Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/python-package.html)

### Using the console code editor

The console creates a Lambda function with a single source file. For scripting languages, you can edit this file and add more files using the built-in code editor. To save your changes, choose **Save**. Then, to run your code, choose **Test**.

When you save your function code, the Lambda console creates a .zip file archive deployment package. When you develop your function code outside of the console (using an IDE) you need to [create a deployment package](https://docs.aws.amazon.com/lambda/latest/dg/nodejs-package.html) to upload your code to the Lambda function.

### Updating function code

For scripting languages (Node.js, Python, and Ruby), you can edit your function code in the embedded code editor. If the code is larger than 3MB, or if you need to add libraries, or for languages that the editor doesn't support (Java, Go, C\#), you must upload your function code as a .zip archive. If the .zip file archive is smaller than 50 MB, you can upload the .zip file archive from your local machine. If the file is larger than 50 MB, upload the file to the function from an Amazon S3 bucket.

**To upload function code as a .zip archive**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the function to update and choose the **Code** tab.

1. Under **Code source**, choose **Upload from**.

1. Choose **.zip file**, and then choose **Upload**.

   1. In the file chooser, select the new image version, choose **Open**, and then choose **Save**.

1. (Alternative to step 4) Choose **Amazon S3 location**.

   1. In the text box, enter the S3 link URL of the .zip file archive.

   1. Under **Code storage mode**, choose one of the following:
      - **Copy mode (default)**
      - **Reference mode**

   1. Choose **Save**.

When updating function code from an Amazon S3 bucket using the AWS CLI, you can specify the code storage mode. Set `S3ObjectStorageMode` to `REFERENCE` to use [self-managed S3 code storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html), or `COPY` (default) to use Lambda-managed storage. You can change the storage mode on each update.

```
aws lambda update-function-code \
  --function-name my-function \
  --s3-bucket {{my-bucket}} \
  --s3-key {{my-function.zip}} \
  --s3-object-version {{abc123}} \
  --s3-object-storage-mode REFERENCE
```

### Changing the runtime

If you update the function configuration to use a new runtime, you might need to update the function code to be compatible with the new runtime. If you update the function configuration to use a different runtime, you **must** provide new function code that is compatible with the runtime and architecture. For instructions on how to create a deployment package for the function code, see the handler page for the runtime that the function uses.

The Node.js 20, Python 3.12, Java 21, .NET 8, Ruby 3.3, and later base images are based on the Amazon Linux 2023 minimal container image. Earlier base images use Amazon Linux 2. AL2023 provides several advantages over Amazon Linux 2, including a smaller deployment footprint and updated versions of libraries such as `glibc`. For more information, see [Introducing the Amazon Linux 2023 runtime for AWS Lambda](https://aws.amazon.com/blogs/compute/introducing-the-amazon-linux-2023-runtime-for-aws-lambda/) on the AWS Compute Blog.

**To change the runtime**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the function to update and choose the **Code** tab.

1. Scroll down to the **Runtime settings** section, which is under the code editor.

1. Choose **Edit**.

   1. For **Runtime**, select the runtime identifier.

   1. For **Handler**, specify file name and handler for your function.

   1. For **Architecture**, choose the instruction set architecture to use for your function.

1. Choose **Save**.

### Changing the architecture

Before you can change the instruction set architecture, you need to ensure that your function's code is compatible with the target architecture.

If you use Node.js, Python, or Ruby and you edit your function code in the embedded editor, the existing code might run without modification.

However, if you provide your function code using a .zip file archive deployment package, you must prepare a new .zip file archive that is compiled and built correctly for the target runtime and instruction-set architecture. For instructions, see the handler page for your function runtime.

**To change the instruction set architecture**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the function to update and choose the **Code** tab.

1. Under **Runtime settings**, choose **Edit**.

1. For **Architecture**, choose the instruction set architecture to use for your function.

1. Choose **Save**.

### Using the Lambda API

To create and configure a function that uses a .zip file archive, use the following API operations:
- [CreateFunction](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunction.html)
- [UpdateFunctionCode](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionCode.html)
- [UpdateFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionConfiguration.html)

### Downloading your function code

You can download the current unpublished (`$LATEST`) version of your function code .zip from the Lambda console. To do this, first ensure that you have the following IAM permissions:
- `iam:GetPolicy`
- `iam:GetPolicyVersion`
- `iam:GetRole`
- `iam:GetRolePolicy`
- `iam:ListAttachedRolePolicies`
- `iam:ListRolePolicies`
- `iam:ListRoles`

**To download the function code .zip**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the function you want to download the function code .zip for.

1. In the **Function overview**, choose the **Download** button, then choose **Download function code .zip**.

   1. Alternatively, choose **Download AWS SAM file** to generate and download a SAM template based on your function's configuration. You can also choose **Download both** to download both the .zip and the SAM template.

### CloudFormation

You can use CloudFormation to create a Lambda function that uses a .zip file archive. In your CloudFormation template, the `AWS::Lambda::Function` resource specifies the Lambda function. For descriptions of the properties in the `AWS::Lambda::Function` resource, see [AWS::Lambda::Function](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-function.html) in the *AWS CloudFormation User Guide*.

In the `AWS::Lambda::Function` resource, set the following properties to create a function defined as a .zip file archive:
- AWS::Lambda::Function
  - PackageType – Set to `Zip`.
  - Code – Enter the Amazon S3 bucket name and .zip file name in the `S3Bucket` and `S3Key`fields. For Node.js or Python, you can provide inline source code of your Lambda function.
  - Runtime – Set the runtime value.
  - Architectures – Set the architecture value to `[arm64]` (a list with one element) to use AWS Graviton processors. By default, the architecture value is `[x86_64]`.
  - Code.S3ObjectStorageMode – (Optional) Set the `S3ObjectStorageMode` field inside the `Code` property (not as a direct property of the resource, see the example in [configuration-self-managed-storage](./configuration-self-managed-storage.md)) to `REFERENCE` to use [self-managed S3 code storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html). Set to `COPY` (default) to use Lambda-managed storage.

## Notes

- Corrected from the official docs: the CloudFormation property is `Architectures` (a list, for example `[arm64]`), not `Architecture`; and `S3ObjectStorageMode` is a field of the `Code` property (`Code.S3ObjectStorageMode`), not a property at the same level as `Runtime`. See https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-function.html (retrieved 2026-12-06).
- Source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-zip.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-zip.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: C#, Go, Java, PowerShell, Ruby (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

## Related

- [configuring-event-functions](./README.md)
- [lambda-functions](./lambda-functions.md)
- [encrypt-zip-package](./encrypt-zip-package.md)
- [images-create](./images-create.md)
- [foundation-arch](./foundation-arch.md)
- [configuration-self-managed-storage](./configuration-self-managed-storage.md)

---
source: https://docs.aws.amazon.com/lambda/latest/dg/rust-package.html
---

# Deploy Rust Lambda Event Functions with .zip file archives

## Signature / Usage

This page describes how to compile your Rust Event Function, and then deploy the compiled binary to AWS Lambda using [Cargo Lambda](https://www.cargo-lambda.info/guide/what-is-cargo-lambda.html). It also shows how to deploy the compiled binary with the AWS Command Line Interface and the AWS Serverless Application Model CLI.

### Prerequisites
- [Rust](https://www.rust-lang.org/tools/install)
- [AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)

### Building Rust functions on macOS, Windows, or Linux

The following steps demonstrate how to create the project for your first Lambda function with Rust and compile it with [Cargo Lambda](https://www.cargo-lambda.info/), a third-party open-source extension to the Cargo command-line tool that simplifies building and deploying Rust Lambda functions.

1. Install [Cargo Lambda](https://www.cargo-lambda.info/guide/what-is-cargo-lambda.html), a third-party open-source extension to the Cargo command-line tool that simplifies building and deploying Rust Lambda functions:

   ```
   cargo install cargo-lambda
   ```

   For other installation options, see [Installation](https://www.cargo-lambda.info/guide/installation.html) in the Cargo Lambda documentation.

1. Create the package structure. This command creates some basic function code in `src/main.rs`. You can use this code for testing or replace it with your own.

   ```
   cargo lambda new {{my-function}}
   ```

1. Inside the package's root directory, run the [build](https://www.cargo-lambda.info/commands/build.html) subcommand to compile the code in your function.

   ```
   cargo lambda build --release
   ```

   (Optional) If you want to use AWS Graviton on Lambda, add the `--arm64` flag to compile your code for ARM CPUs.

   ```
   cargo lambda build --release --arm64
   ```

1. Before deploying your Rust function, configure AWS credentials on your machine.

   ```
   aws configure
   ```

### Deploying the Rust function binary with Cargo Lambda

Use the [deploy](https://www.cargo-lambda.info/commands/deploy.html) subcommand to deploy the compiled binary to Lambda. This command creates an [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html) and then creates the Lambda function. To specify an existing execution role, use the [--iam-role flag](https://www.cargo-lambda.info/commands/deploy.html#iam-roles).

```
cargo lambda deploy {{my-function}}
```

#### Deploying your Rust function binary with the AWS CLI

You can also deploy your binary with the AWS CLI.

1. Use the [build](https://www.cargo-lambda.info/commands/build.html) subcommand to build the .zip deployment package.

   ```
   cargo lambda build --release --output-format zip
   ```

1. To deploy the .zip package to Lambda, run the [create-function](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/create-function.html) command.
   - For `--runtime`, specify `provided.al2023`. This is an [OS-only runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-provided). OS-only runtimes are used to deploy compiled binaries and custom runtimes to Lambda.
   - For `--role`, specify the ARN of the [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).

   ```
   aws lambda create-function \
        --function-name {{my-function}} \
        --runtime {{provided.al2023}} \
        --role {{arn:aws:iam::111122223333:role/lambda-role}} \
        --handler rust.handler \
        --zip-file fileb://target/lambda/my-function/bootstrap.zip
   ```

   Adapted (not in the official docs): the binary must match the function architecture, and a function created without `--architectures` is x86_64. If the binary is ARM64 (built with `--arm64`, or by a build without an architecture flag on an ARM64 Linux host; see Notes), add `--architectures arm64` to `create-function`; otherwise the ARM64 binary cannot start on x86_64.

   ```
   aws lambda create-function \
        --function-name {{my-function}} \
        --runtime {{provided.al2023}} \
        --role {{arn:aws:iam::111122223333:role/lambda-role}} \
        --handler rust.handler \
        --architectures arm64 \
        --zip-file fileb://target/lambda/my-function/bootstrap.zip
   ```

#### Deploying your Rust function binary with the AWS SAM CLI

You can also deploy your binary with the AWS SAM CLI.

1. Create an AWS SAM template with the resource and property definition. For `Runtime`, specify `provided.al2023`. This is an [OS-only runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-provided). OS-only runtimes are used to deploy compiled binaries and custom runtimes to Lambda.

   For more information about deploying Lambda functions using AWS SAM, see [AWS::Serverless::Function](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html) in the *AWS Serverless Application Model Developer Guide*.  
**Example SAM resource and property definition for a Rust binary**  

   ```
   AWSTemplateFormatVersion: '2010-09-09'
   Transform: AWS::Serverless-2016-10-31
   Description: SAM template for Rust binaries
   Resources:
     RustFunction:
       Type: AWS::Serverless::Function 
       Properties:
         CodeUri: target/lambda/my-function/
         Handler: rust.handler
         Runtime: provided.al2023
   Outputs:
     RustFunction:
       Description: "Lambda Function ARN"
       Value: !GetAtt RustFunction.Arn
   ```

   Adapted (not in the official docs): the template above sets no architecture, so the function is x86_64. If the binary is ARM64 (built with `cargo lambda build --release --arm64`, or by a build without an architecture flag on an ARM64 Linux host; see Notes), add `Architectures: [arm64]` under `Properties`; the build and the template architecture must match.

   ```
   Properties:
     CodeUri: target/lambda/my-function/
     Handler: rust.handler
     Runtime: provided.al2023
     Architectures: [arm64]
   ```

1. Use the [build](https://www.cargo-lambda.info/commands/build.html) subcommand to compile the function.

   ```
   cargo lambda build --release
   ```

1. Use the [sam deploy](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-deploy.html) command to deploy the function to Lambda.

   ```
   sam deploy --guided
   ```

For more information about building Rust functions with the AWS SAM CLI, see [Building Rust Lambda functions with Cargo Lambda](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-rust.html) in the *AWS Serverless Application Model Developer Guide*.

### Invoking your Rust function with Cargo Lambda

Use the [invoke](https://www.cargo-lambda.info/commands/invoke.html) subcommand to test your function with a payload.

```
cargo lambda invoke --remote --data-ascii '{"command": "Hello world"}' {{my-function}}
```

#### Invoking your Rust function with the AWS CLI

You can also use the AWS CLI to invoke the function.

```
aws lambda invoke --function-name {{my-function}} --cli-binary-format raw-in-base64-out --payload '{"command": "Hello world"}' /tmp/out.txt
```

The **cli-binary-format** option is required if you're using AWS CLI version 2. To make this the default setting, run `aws configure set cli-binary-format raw-in-base64-out`. For more information, see [AWS CLI supported global command line options](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.html#cli-configure-options-list) in the *AWS Command Line Interface User Guide for Version 2*.

### Working with layers for Rust Lambda Event Functions

We don't recommend using [layers](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html) to manage dependencies for Lambda Event Functions written in Rust. This is because Rust functions compile into a single executable, which you provide to Lambda when you deploy your function. This executable contains your compiled function code, along with all of its dependencies. Using layers not only complicates this process, but also leads to increased cold start times because your functions need to manually load extra assemblies into memory during the init phase.

To use external dependencies with your Rust handlers, include them directly in your deployment package. By doing so, you simplify the deployment process and also take advantage of built-in Rust compiler optimizations. For an example of how to import and use a dependency like the AWS SDK for Rust in your function, see [Define Lambda Event Function handlers in Rust](https://docs.aws.amazon.com/lambda/latest/dg/rust-handler.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/rust-package.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/rust-package.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/rust-layers.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/rust-layers.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Working with layers for Rust Lambda Event Functions" (decision 2026-12-02).
- Adapted from the official docs: the binary architecture and the function architecture must match (https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html, retrieved 2026-12-02: "Your Lambda function code must be compatible with the instruction set architecture of the function"); a function created without an architecture setting is x86_64 (https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-zip.html, retrieved 2026-12-02: "By default, the architecture value is `x86_64`"). An ARM64 binary requires `--architectures arm64` (CLI) or `Architectures: [arm64]` (SAM).
- Caution: in cargo-lambda v1.9.2 (tag `v1.9.2`, commit 67129fc48dbfa3d75fb7de19fef9efb536082992, retrieved 2026-12-06), `cargo lambda build` without `--arm64`, `--x86-64`, or `--target` builds for the Rust host target when it is `x86_64-unknown-linux-gnu` or `aarch64-unknown-linux-gnu`, and for x86_64 on every other host (including macOS, Windows, and musl hosts): `TargetArch::from_host` in https://github.com/cargo-lambda/cargo-lambda/blob/67129fc48dbfa3d75fb7de19fef9efb536082992/crates/cargo-lambda-build/src/target_arch.rs and its call in https://github.com/cargo-lambda/cargo-lambda/blob/67129fc48dbfa3d75fb7de19fef9efb536082992/crates/cargo-lambda-build/src/lib.rs. On an ARM64 Linux host, the unflagged builds on this page therefore produce an ARM64 binary; deploy it as arm64, or build for x86_64 with the `--x86-64` flag (defined in https://github.com/cargo-lambda/cargo-lambda/blob/67129fc48dbfa3d75fb7de19fef9efb536082992/crates/cargo-lambda-metadata/src/cargo/build.rs). The official build commands are kept as written.
- Source inconsistency: the cargo-lambda build documentation at the same commit (https://github.com/cargo-lambda/cargo-lambda/blob/67129fc48dbfa3d75fb7de19fef9efb536082992/docs/commands/build.md, retrieved 2026-12-06) says "By default, cargo-lambda compiles the code for Linux X86-64 architectures", which holds only on hosts other than ARM64 Linux according to the source above. `cargo lambda deploy` "automatically detects the architecture that the binary was compiled for" (https://github.com/cargo-lambda/cargo-lambda/blob/67129fc48dbfa3d75fb7de19fef9efb536082992/docs/commands/deploy.md, retrieved 2026-12-06), so the Cargo Lambda deploy path is not affected.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

## Related

- [programming-languages](./README.md)
- [lambda-rust](./lambda-rust.md)
- [rust-handler](./rust-handler.md)
- [rust-context](./rust-context.md)
- [rust-http-events](./rust-http-events.md)
- [rust-logging](./rust-logging.md)

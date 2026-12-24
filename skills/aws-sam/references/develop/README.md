# develop

| Name | Description | Path |
| --- | --- | --- |
| Customize builds with AWS SAM | You can customize your build to include specific Lambda Event Functions or Lambda layers. | [building-lambda-functions.md](./building-lambda-functions.md) |
| Building Node.js Lambda Event Functions with esbuild in AWS SAM | To build and package Node.js AWS Lambda Event Functions, you can use the AWS SAM CLI with the esbuild JavaScript bundler. | [serverless-sam-cli-using-build-typescript.md](./serverless-sam-cli-using-build-typescript.md) |
| Building .NET Lambda Event Functions with Native AOT compilation in AWS SAM | Build and package your .NET 8 AWS Lambda Event Functions with the AWS Serverless Application Model (AWS SAM), utilizing Native Ahead-of-Time (AOT) compilation to improve AWS Lambda cold-start times. | [build-dotnet7.md](./build-dotnet7.md) |
| Building Rust Lambda Event Functions with Cargo Lambda in AWS SAM | Use the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) with your Rust AWS Lambda Event Functions. | [building-rust.md](./building-rust.md) |
| Building Python Lambda Event Functions with uv in AWS SAM | Use the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) with uv, a fast Python package installer and resolver, to build your Python AWS Lambda Event Functions. | [building-python-uv.md](./building-python-uv.md) |
| Building Lambda Event Functions with custom runtimes in AWS SAM | You can use the `sam build` command to build custom runtimes required for your Lambda Event Function. | [building-custom-runtimes.md](./building-custom-runtimes.md) |
| Building Lambda Event Functions with customer-managed runtimes in AWS SAM | A Lambda Event Function that uses a customer-managed runtime sets `Runtime` to `custom` and specifies the ARN of the runtime and the name of the runtime alias in its RuntimeConfig property. | [building-customer-managed-runtimes.md](./building-customer-managed-runtimes.md) |
| Building Lambda layers in AWS SAM | You can use AWS SAM to build custom Lambda layers. | [building-layers.md](./building-layers.md) |

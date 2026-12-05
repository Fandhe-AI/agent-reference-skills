---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-rust.html
---

# Building Lambda Event Functions with Rust

## Signature / Usage

Because Rust compiles to native code, you don't need a dedicated runtime to run Rust code as a Lambda Event Function. Instead, use the [Rust runtime client](https://github.com/aws/aws-lambda-rust-runtime) to build your project locally, and then deploy it to Lambda using an [OS-only runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-provided). When you use an OS-only runtime, Lambda automatically keeps the operating system up to date with the latest patches. For information about working with HTTP events, see [Processing HTTP events with Rust](https://docs.aws.amazon.com/lambda/latest/dg/rust-http-events.html). For information about using layers with Rust, see [Working with layers for Rust Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/rust-layers.html).

**Tools and libraries for Rust**
- [AWS SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/getting-started.html): The AWS SDK for Rust provides Rust APIs to interact with Amazon Web Services infrastructure services.
- [Rust runtime client for Lambda](https://github.com/aws/aws-lambda-rust-runtime): The Rust runtime client makes it easy to run Lambda functions written in Rust.
- [Cargo Lambda](https://www.cargo-lambda.info/guide/what-is-cargo-lambda.html): This is a third-party open-source extension to the Cargo command-line tool that simplifies building and deploying Rust Lambda functions.
- [Lambda HTTP](https://github.com/aws/aws-lambda-rust-runtime/tree/main/lambda-http): This library provides a wrapper to work with HTTP events.
- [Lambda Extension](https://github.com/aws/aws-lambda-rust-runtime/tree/main/lambda-extension): This library provides support to write Lambda Extensions with Rust. 
- [AWS Lambda Events](https://crates.io/crates/aws_lambda_events): This library provides type definitions for common event source integrations.

**Sample Lambda applications for Rust**
- [Basic Lambda function](https://github.com/aws/aws-lambda-rust-runtime/blob/main/examples/basic-lambda): A Rust function that shows how to process basic events.
- [Lambda function with error handling](https://github.com/aws/aws-lambda-rust-runtime/blob/main/examples/basic-error-handling): A Rust function that shows how to handle custom Rust errors in Lambda.
- [Lambda function with shared resources](https://github.com/aws/aws-lambda-rust-runtime/blob/main/examples/basic-shared-resource): A Rust project that initializes shared resources before creating the Lambda function.
- [Lambda HTTP events](https://github.com/aws/aws-lambda-rust-runtime/blob/main/examples/http-basic-lambda): A Rust function that handles HTTP events.
- [Lambda HTTP events with CORS headers](https://github.com/aws/aws-lambda-rust-runtime/blob/main//examples/http-cors): A Rust function that uses Tower to inject CORS headers.
- [Lambda REST API](https://github.com/aws/aws-lambda-rust-runtime/tree/main/examples/http-axum-diesel): A REST API that uses Axum and Diesel to connect to a PostgreSQL database.
- [Serverless Rust demo](https://github.com/aws-samples/serverless-rust-demo/): A Rust project that shows the use of Lambda's Rust libraries, logging, environment variables, and the AWS SDK.
- [Basic Lambda Extension](https://github.com/aws/aws-lambda-rust-runtime/blob/main/examples/extension-basic): A Rust extension that shows how to process basic extension events.
- [Lambda Logs Amazon Data Firehose Extension](https://github.com/aws/aws-lambda-rust-runtime/blob/main/examples/extension-logs-kinesis-firehose): A Rust extension that shows how to send Lambda logs to Firehose.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/rust-handler.html

```
cargo install cargo-lambda
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-rust.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-rust.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/rust-handler.html (retrieved 2026-12-02): the source page has no code, so the Cargo Lambda installation command of the Rust handler page is shown here, because Cargo Lambda is the tool that this page recommends for building and deploying Rust functions.
- Omitted: the list of sample Lambda applications for Rust (links only).

## Related

- [programming-languages](./README.md)
- [rust-handler](./rust-handler.md)
- [rust-context](./rust-context.md)
- [rust-http-events](./rust-http-events.md)
- [rust-package](./rust-package.md)
- [rust-logging](./rust-logging.md)

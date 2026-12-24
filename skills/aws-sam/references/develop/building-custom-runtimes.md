---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-custom-runtimes.html
---

# Building Lambda Event Functions with custom runtimes in AWS SAM

## Signature / Usage

You can use the `sam build` command to build custom runtimes required for your Lambda Event Function. You declare your Lambda function to use a custom runtime by specifying `Runtime: provided` for the function.

To build a custom runtime, declare the `Metadata` resource attribute with a `BuildMethod: makefile` entry. You provide a custom makefile, where you declare a build target of the form `build-<function-logical-id>` that contains the build commands for your runtime. Your makefile is responsible for compiling the custom runtime if necessary, and copying the build artifacts into the proper location required for subsequent steps in your workflow. The location of the makefile is specified by the `CodeUri` property of the function resource, and must be named `Makefile`.

### Examples

#### Example 1: Custom runtime for a function written in Rust

> [!NOTE]
> We recommend building Lambda functions with Cargo Lambda. To learn more, see [Building Rust Lambda Event Functions with Cargo Lambda in AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-rust.html).

The following AWS SAM template declares a function that uses a custom runtime for a Lambda function written in Rust, and instructs `sam build` to execute the commands for the `build-HelloRustFunction` build target.

```
Resources:
  HelloRustFunction:
    Type: AWS::Serverless::Function
    Properties:
      FunctionName: HelloRust
      Handler: bootstrap.is.real.handler
      Runtime: provided
      MemorySize: 512
      CodeUri: .
    Metadata:
      BuildMethod: makefile
```

The following makefile contains the build target and commands that will be executed. Note that the `CodeUri` property is set to `.`, so the makefile must be located in the project root directory (that is, the same directory as the application's AWS SAM template file). The filename must be `Makefile`.

```
build-HelloRustFunction:
	cargo build --release --target x86_64-unknown-linux-musl
	cp ./target/x86_64-unknown-linux-musl/release/bootstrap $(ARTIFACTS_DIR)
```

For more information about setting up your development environment in order to execute the `cargo build` command in the previous `makefile`, see the [Rust Runtime for AWS Lambda](https://aws.amazon.com/blogs/opensource/rust-runtime-for-aws-lambda/) blog post.

#### Example 2: Makefile builder for Python3.12 (alternative to using the bundled builder)

You might want to use a library or module that is not included in a bundled builder. This example shows a AWS SAM template for a Python3.12 runtime with a makefile builder.

```
Resources:
  HelloWorldFunction:
    Type: AWS::Serverless::Function
    Properties:
      CodeUri: hello_world/
      Handler: app.lambda_handler
      Runtime: python3.12
    Metadata:
      BuildMethod: makefile
```

The following makefile contains the build target and commands that will be executed. Note that the `CodeUri` property is set to `hello_world`, so the makefile must be located in the root of the `hello_world` subdirectory, and the filename must be `Makefile`.

Adapted (not in the official docs): the last line of the recipe, which deletes the `bin` directory of the artifacts directory, is omitted.

```
build-HelloWorldFunction:
	cp *.py $(ARTIFACTS_DIR)
	cp requirements.txt $(ARTIFACTS_DIR)
	python -m pip install -r requirements.txt -t $(ARTIFACTS_DIR)
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-custom-runtimes.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-custom-runtimes.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.
- The source writes the logical ID placeholder in `build-...` in double curly braces; it is written as `<...>`.
- Omitted: the last line of the recipe in Example 2, a recursive forced delete of the `bin` directory under `$(ARTIFACTS_DIR)`, because the variable is neither quoted nor checked, so that an empty value would make the target `/bin`. Without the line, the `bin` directory that `pip` can create stays in the artifacts.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| OS-only Runtime |  provided  | Amazon Linux |  Jan 8, 2024  |  Feb 8, 2024  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; `provided` is used in the text and the first example on this page.

## Related

- [README](./README.md)
- [Building Lambda Event Functions with customer-managed runtimes in AWS SAM](./building-customer-managed-runtimes.md)
- [Building Lambda layers in AWS SAM](./building-layers.md)

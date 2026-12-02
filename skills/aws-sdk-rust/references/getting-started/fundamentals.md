---
source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/fundamentals.html
---

# Fundamentals for the AWS SDK for Rust

## Signature / Usage

Learn fundamentals for programming with the AWS SDK for Rust, such as: Rust programming language fundamentals, information about SDK for Rust crates, project configuration, and SDK for Rust's use of the Tokio runtime.

### Prerequisites

In order to use the AWS SDK for Rust, you must have Rust and Cargo installed.
- Install the Rust toolchain: [https://www.rust-lang.org/tools/install](https://www.rust-lang.org/tools/install)
- Install the `cargo-component` [tool](https://github.com/bytecodealliance/cargo-component) by running command: `cargo install cargo-component`

#### Recommended tools:

The following optional tools can be installed in your IDE to assist with code completion and troubleshooting.
- The rust-analyzer extension, see [Rust in Visual Studio Code](https://code.visualstudio.com/docs/languages/rust).
- Amazon Q Developer, see [Installing the Amazon Q Developer extension or plugin in your IDE](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-in-IDE-setup.html).

### Rust fundamentals

The following are some basics of the Rust programming language that would be helpful to know. All references for more information come from [The Rust Programming Language](https://doc.rust-lang.org/book/title-page.html#the-rust-programming-language).
- `Cargo.toml` is the standard Rust project configuration file, it contains the dependencies and some metadata about the project. Rust source files have a `.rs` file extension. See [Hello, Cargo\!](https://doc.rust-lang.org/book/ch01-03-hello-cargo.html).
  - The `Cargo.toml` can be customized with profiles, see [Customizing Builds with Release Profiles](https://doc.rust-lang.org/book/ch14-01-release-profiles.html). These profiles are completely unrelated and independent from AWS's use of profiles within the shared AWS `config` file.
  - A common way to add library dependencies to your project and this file is to use `cargo add`. See [`cargo-add`](https://doc.rust-lang.org/cargo/commands/cargo-add.html).
- Rust has a basic function structure like the following. The `let` keyword declares a variable and might be paired with assignment (=). If you don't specify a type after `let`, then the compiler will infer one. See [Variables and Mutability](https://doc.rust-lang.org/book/ch03-01-variables-and-mutability.html).

  ```rust
  fn main() {
      let w = "world";
      println!("Hello {}!", w);
  }
  ```
- To declare a variable `x` with an explicit type `T`, Rust uses syntax `x: T`. See [Data Types](https://doc.rust-lang.org/book/ch03-02-data-types.html).
- `struct X {}` defines the new type `X`. Methods are implemented on the custom struct type `X`. Methods for type `X` are declared with implementation blocks prefixed with keyword `impl`. Inside the implementation block, `self` refers to the instance of the struct that the method was called on. See [Keyword `impl`](https://doc.rust-lang.org/std/keyword.impl.html) and [Method Syntax](https://doc.rust-lang.org/book/ch05-03-method-syntax.html).
- If an exclamation point ("\!") follows what appears to be a function definition or function call, then the code is defining or calling a macro. See [Macros](https://doc.rust-lang.org/book/ch19-06-macros.html?highlight=macro#macros).
- In Rust, unrecoverable errors are represented by the `panic!` macro. When a program encounters a `panic!` it will stop running, print a failure message, unwind, clean up the stack, and quit. See [Unrecoverable Errors with `panic!`](https://doc.rust-lang.org/book/ch09-01-unrecoverable-errors-with-panic.html).
- Rust doesn't support inheritance of functionality from base classes like other programming languages do; `traits` are how Rust provides the overloading of methods. Traits might be thought of as being conceptually similar to an interface. However, traits and true interfaces have differences and are often used differently in the design process. See [Traits: Defining Shared Behavior](https://doc.rust-lang.org/book/ch10-02-traits.html).
  - Polymorphism refers to code that supports functionality for multiple data types without having to individually write each one. Rust supports polymorphism through enums, traits, and generics. See [Inheritance as a Type System and as Code Sharing](https://doc.rust-lang.org/book/ch17-01-what-is-oo.html?#inheritance-as-a-type-system-and-as-code-sharing).
- Rust is very explicit about memory. Smart pointers "are data structures that act like a pointer but also have additional metadata and capabilities". See [Smart Pointers](https://doc.rust-lang.org/book/ch15-00-smart-pointers.html).
  - The type `Cow` is a clone-on-write smart pointer that helps transfer memory ownership to the caller when necessary. See [`Enum std::borrow::Cow`](https://doc.rust-lang.org/std/borrow/enum.Cow.html).
  - The type `Arc` is a Atomically Reference Counted smart pointer that counts allocated instances. See [`Struct std::sync::Arc`](https://doc.rust-lang.org/std/sync/struct.Arc.html).
- The SDK for Rust frequently uses the builder pattern for constructing complex types.

### AWS SDK for Rust crate fundamentals
- The primary core crate for the SDK for Rust functionality is `aws-config`. This is included in the majority of projects because it provides functionality to read configuration from the environment.

  ```sh
  $ cargo add aws-config
  ```
  - Don't confuse this with the AWS service that is called AWS Config. Since that is a service, it follows the standard convention of AWS service crates and is called `aws-sdk-config`.
- The SDK for Rust library is separated into different library crates by each AWS service. These crates are available at [https://docs.rs/](https://docs.rs/).
- AWS service crates follow the naming convention of `aws-sdk-{{[servicename]}}`, such as `aws-sdk-s3` and `aws-sdk-dynamodb`.

### Project configuration for working with AWS services
- You will need to add a crate to your project for each AWS service that you want your application to use.
- The recommended way to add a crate is using the command line in your project's directory by running `cargo add {{[crateName]}}`, such as `cargo add aws-sdk-s3`.
  - This will add a line to your project's `Cargo.toml` under `[dependencies]`.
  - By default, this will add the latest version of the crate to your project.
- In your source file, use the `use` statement to bring items from their crates into scope. See [Using External Packages](https://doc.rust-lang.org/book/ch07-04-bringing-paths-into-scope-with-the-use-keyword.html#using-external-packages) on the Rust Programming Language website.
  - Crate names are often hyphenated, but the hyphens get converted to underscores when actually using the crate. For example, the `aws-config` crate is used in code `use` statement as: `use aws_config`.
- Configuration is a complex topic. Configuration can occur directly in code, or be specified externally in environment variables or config files. For more information, see [Configuring AWS SDK for Rust service clients externally](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/config-external.html).
  - When the SDK loads your configuration, invalid values are logged instead of halting execution because most settings have reasonable defaults. To learn how to turn on logging, see [Configuring and using logging in the AWS SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/logging.html).
  - Most environment variables and config file settings are loaded once when your program starts. Any updates to the values will not be seen until you restart your program.

### Tokio runtime
- Tokio is an asynchronous runtime for the SDK for Rust programming language, it executes the `async` tasks. See [tokio.rs](http://tokio.rs/) and [docs.rs/tokio](http://docs.rs/tokio).
- The SDK for Rust requires an async runtime. We recommend you add the following crate to your projects:

  ```sh
  $ cargo add tokio --features=full
  ```
- The `tokio::main` attribute macro creates an async main entry point to your program. To use this macro, add it to the line before your `main` method, as shown in the following:

  ```rust
  #[tokio::main]
  async fn main() -> Result<(), Error> {
  ```

### What is the AWS SDK for Rust?

Rust is a systems programming language without a garbage collector focused on three goals: safety, speed, and concurrency.

The AWS SDK for Rust provides Rust APIs to interact with AWS infrastructure services. Using the SDK, you can build applications on top of Amazon S3, Amazon EC2, DynamoDB, and more.

#### Getting started with the SDK

If you are a first-time user of the SDK, we recommend that you begin by reading [Getting started with the SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/getting-started.html).

For configuration and setup, including how to create and configure service clients for making requests to AWS services, see [Configuring service clients in the AWS SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/configure.html).

For information about using the SDK, see [Using the AWS SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/using.html).

For a complete list of Rust code examples, see [Code examples](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/rust_code_examples.html).

#### Maintenance and support for SDK major versions

For information about maintenance and support for SDK major versions and their underlying dependencies, see the following in the [AWS SDKs and Tools Reference Guide](https://docs.aws.amazon.com/sdkref/latest/guide/overview.html):
- [AWS SDKs and Tools Maintenance Policy](https://docs.aws.amazon.com/sdkref/latest/guide/maint-policy.html)
- [AWS SDKs and Tools Version Support Matrix](https://docs.aws.amazon.com/sdkref/latest/guide/version-support-matrix.html)

#### Additional resources

In addition to this guide, the following are valuable online resources for SDK developers:
- [AWS SDKs and Tools Reference Guide](https://docs.aws.amazon.com/sdkref/latest/guide/): Contains settings, features, and other foundational concepts common among AWS SDKs.
- [Rust Programming Language web site](https://rust-lang.org/)
- [AWS SDK for RustAPI Reference](https://awslabs.github.io/aws-sdk-rust/)
- [AWS Developer Tools Blog for AWS SDK for Rust](https://aws.amazon.com/blogs/developer/category/rust/)
- [AWS SDK for Rust source code](https://github.com/awslabs/aws-sdk-rust) on GitHub
- [The AWS Code Sample Catalog for AWS SDK for Rust](https://docs.aws.amazon.com/code-library/latest/ug/rust_1_code_examples.html)

### Crates used by the AWS SDK for Rust

This topic contains advanced information about the crates used by the AWS SDK for Rust. This includes the Smithy components it uses, crates you might need to use under certain build circumstances, and other information.

#### Smithy crates

The AWS SDK for Rust is based on [Smithy](https://smithy.io/), like most of the AWS SDKs. Smithy is a language used to describe the data types and functions offered by the SDK. These models are then used to help build the SDK itself.

When looking at versions of the SDK for Rust crates and those of its Smithy dependencies, it might be helpful to know that these crates all use [standard semantic version numbering](https://semver.org/).

For additional detailed information about Smithy crates for Rust, see [Smithy Rust Design](https://smithy-lang.github.io/smithy-rs/design/).

##### Crates used with the SDK for Rust

There are a number of Smithy crates published by AWS. Some of these are relevant to SDK for Rust users, while others are implementation details:

`aws-smithy-async`  
Include this crate if you're not using Tokio for asynchronous functionality.

`aws-smithy-runtime`  
Includes building blocks required by all AWS SDKs.

`aws-smithy-runtime-api`  
Underlying interfaces used by the SDK.

`aws-smithy-types`  
Types re-exported from other AWS SDKs. Use this if you use multiple SDKs.

`aws-smithy-types-convert`  
Utility functions for moving in and out of `aws-smithy-types`.

##### Other crates

The following crates exist, but you should not need to know anything about them:

Server-related crates that SDK for Rust users don't need:  
- `aws-smithy-http-server`
- `aws-smithy-http-server-python`

Crates that contain under-the-hood code that SDK users don't need to use:  
- `aws-smithy-checksum-callbacks`
- `aws-smithy-eventstream`
- `aws-smithy-http`
- `aws-smithy-protocol-test`
- `aws-smithy-query`
- `aws-smithy-json`
- `aws-smithy-xml`

Crates that are unsupported and will go away in the future:  
- `aws-smithy-client`
- `aws-smithy-http-auth`
- `aws-smithy-http-tower`

### Working with AWS services in the AWS SDK for Rust

This chapter covers guidance and higher-level libraries for specific AWS services. The topics here build on the general patterns in the other chapters.

### Security for this AWS Product or Service

Cloud security at Amazon Web Services (AWS) is the highest priority. As an AWS customer, you benefit from a data center and network architecture that is built to meet the requirements of the most security-sensitive organizations. Security is a shared responsibility between AWS and you. The [Shared Responsibility Model](https://aws.amazon.com/compliance/shared-responsibility-model/) describes this as Security of the Cloud and Security in the Cloud.

**Security of the Cloud** – AWS is responsible for protecting the infrastructure that runs all of the services offered in the AWS Cloud and providing you with services that you can use securely. Our security responsibility is the highest priority at AWS, and the effectiveness of our security is regularly tested and verified by third-party auditors as part of the [AWS Compliance Programs](https://aws.amazon.com/compliance/programs/).

**Security in the Cloud** – Your responsibility is determined by the AWS service you are using, and other factors including the sensitivity of your data, your organization’s requirements, and applicable laws and regulations.

This AWS product or service follows the [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) through the specific Amazon Web Services (AWS) services it supports. For AWS service security information, see the [AWS service security documentation page](https://docs.aws.amazon.com/security/?id=docs_gateway#aws-security) and [AWS services that are in scope of AWS compliance efforts by compliance program](https://aws.amazon.com/compliance/services-in-scope/).

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/fundamentals.html (Markdown twin https://docs.aws.amazon.com/sdk-for-rust/latest/dg/fundamentals.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/welcome.html (Markdown twin https://docs.aws.amazon.com/sdk-for-rust/latest/dg/welcome.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10): merged as "What is the AWS SDK for Rust?" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/appendix-crates.html (Markdown twin https://docs.aws.amazon.com/sdk-for-rust/latest/dg/appendix-crates.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10): merged as "Crates used by the AWS SDK for Rust" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/work-with-services.html (Markdown twin https://docs.aws.amazon.com/sdk-for-rust/latest/dg/work-with-services.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10): merged as "Working with AWS services in the AWS SDK for Rust" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/security.html (Markdown twin https://docs.aws.amazon.com/sdk-for-rust/latest/dg/security.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10): merged as "Security for this AWS Product or Service" (decision 2026-12-02).

## Related

- [getting-started](./README.md)
- [Authenticating with AWS using AWS SDK for Rust](./credentials.md)
- [Creating a simple application using the AWS SDK for Rust](./hello.md)

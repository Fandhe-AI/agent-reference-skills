---
source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/config-code.html
---

# Configuring AWS SDK for Rust service clients in code

## Signature / Usage

When configuration is handled directly in code, the configuration scope is limited to the application that uses that code. Within that application, there are options for the global configuration of all service clients, the configuration to all clients of a certain AWS service type, or the configuration to a specific service client instance.

To make a request to an AWS service, you first instantiate a client for that service. You can configure common settings for service clients such as timeouts, the HTTP client, and retry configuration.

Each service client requires an AWS Region and a credential provider. The SDK uses these values to send requests to the correct Region for your resources and to sign requests with the correct credentials. You can specify these values programmatically in code or have them automatically loaded from the environment.

> [!NOTE]
> Service clients can be expensive to construct and are generally meant to be shared. To facilitate this, all `Client` structs implement `Clone`.

### Configure a client from the environment

To create a client with environment-sourced configuration, use static methods from the `aws-config` crate:

```rust
let config = aws_config::defaults(BehaviorVersion::latest())
    .load()
    .await;

let s3 = aws_sdk_s3::Client::new(&config);
```

Creating a client this way is useful when running on Amazon Elastic Compute Cloud, AWS Lambda, or any other context where the configuration of a service client is available directly from the environment. This decouples your code from the environment that it's running in and makes it easier to deploy your application to multiple AWS Regions without changing the code.

You can explicitly override specific properties. Explicit configuration takes precedence over configuration resolved from the execution environment. The following example loads configuration from the environment, but explicitly overrides the AWS Region:

```rust
let config = aws_config::defaults(BehaviorVersion::latest())
    .region("us-east-1")
    .load()
    .await;

let s3 = aws_sdk_s3::Client::new(&config);
```

> [!NOTE]
> Not all configuration values are sourced by the client at creation time. Credential-related settings, such as temporary access keys and IAM Identity Center configuration, are accessed by the credential provider layer when the client is used to make a request.

The code `BehaviorVersion::latest()` shown in the prior examples indicates the version of the SDK to use for defaults. `BehaviorVersion::latest()` is appropriate for most cases. For details, see [Using behavior versions in the AWS SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/behavior-versions.html).

### Use the builder pattern for service-specific settings

There are some options that can only be configured on a specific service client type. However, most often, you'll still want to load the majority of configuration from the environment, and then specifically add the additional options. The builder pattern is a common pattern within the AWS SDK for Rust crates. You first load the general configuration using `aws_config::defaults`, then use the `from` method to load that configuration into the builder for the service you are working with. You can then set any unique configuration values for that service and call `build`. Lastly, the client is created from this modfied configuration.

```rust
// Call a static method on aws-config that sources default config values.
let config = aws_config::defaults(BehaviorVersion::latest())
    .load()
    .await;

// Use the Builder for S3 to create service-specific config from the default config.
let s3_config = aws_sdk_s3::config::Builder::from(&config)
    .accelerate(true) // Set an S3-only configuration option
    .build();

// Create the client.
let s3 = aws_sdk_s3::Client::from_conf(s3_config);
```

One way to discover additional methods that are available for a specific type of service client is to use the API documentation, such as for [`aws_sdk_s3::config::Builder`](https://docs.rs/aws-sdk-s3/latest/aws_sdk_s3/config/struct.Builder.html).

### Advanced explicit client configuration

To configure a service client with specific values instead of loading a configuration from the environment, you can specify them on the client `Config` builder as shown in the following:

Adapted (not in the official docs): the builder sets `behavior_version`, which the client requires, and passes `region` as a `Region` value (`Region::new("us-east-1")`) because the builder accepts `Into<Option<Region>>`, not a string.

```rust
let conf = aws_sdk_s3::Config::builder()
    .behavior_version(aws_sdk_s3::config::BehaviorVersion::latest())
    .region(aws_sdk_s3::config::Region::new("us-east-1"))
    .endpoint_resolver(my_endpoint_resolver)
    .build();

let s3 = aws_sdk_s3::Client::from_conf(conf);
```

When you create a service configuration with `aws_sdk_s3::Config::builder()`, *no default configuration is loaded*. Defaults are only loaded when creating a config based on `aws_config::defaults`.

There are some options that can only be configured on a specific service client type. The previous example shows an example of this by using the `endpoint_resolver` function on a Amazon S3 client.

### Configuring service clients in the AWS SDK for Rust

To programmatically access AWS services, the AWS SDK for Rust uses a client struct for each AWS service. For example, if your application needs to access Amazon EC2, your application creates an Amazon EC2 client struct to interface with that service. You then use the service client to make requests to that AWS service.

To make a request to an AWS service, you must first create a service client. For each AWS service your code uses, it has its own crate and its own dedicated type for interacting with it. The client exposes one method for each API operation exposed by the service.

There are many alternative ways to configure SDK behavior, but ultimately everything has to do with the behavior of service clients. Any configuration has no effect until a service client that is created from them is used.

You must establish how your code authenticates with AWS when you develop with AWS services. You must also set the AWS Region you want to use.

The [AWS SDKs and Tools Reference Guide](https://docs.aws.amazon.com/sdkref/latest/guide/) also contains settings, features, and other foundational concepts common among many of the AWS SDKs.

### Configuring AWS SDK for Rust service clients externally

Many configuration settings can be handled outside of your code. When configuration is handled externally, the configuration is applied across all of your applications. Most configuration settings can be set as either environment variables or in a separate shared AWS `config` file. The shared `config` file can maintain separate sets of settings, called profiles, to provide different configurations for different environments or tests.

Environment variables and shared `config` file settings are standardized and shared across AWS SDKs and tools to support consistent functionality across different programming languages and applications.

See the *AWS SDKs and Tools Reference Guide* to learn about configuring your application through these methods, plus details on each cross-sdk setting. To see all the all settings that the SDK can resolve from the environment variables or configuration files, see the [Settings reference](https://docs.aws.amazon.com/sdkref/latest/guide/settings-reference.html) in the *AWS SDKs and Tools Reference Guide*.

To make a request to an AWS service, you first instantiate a client for that service. You can configure common settings for service clients such as timeouts, the HTTP client, and retry configuration.

Each service client requires an AWS Region and a credential provider. The SDK uses these values to send requests to the correct Region for your resources and to sign requests with the correct credentials. You can specify these values programmatically in code or have them automatically loaded from the environment.

The SDK has a series of places (or sources) that it checks in order to find a value for configuration settings.

1. Any explicit setting set in the code or on a service client itself takes precedence over anything else.

1. Environment variables
   - For details on setting environment variables, see [environment variables](https://docs.aws.amazon.com/sdkref/latest/guide/environment-variables.html) in the *AWS SDKs and Tools Reference Guide*.
   - Note that you can configure environment variables for a shell at different levels of scope: system-wide, user-wide, and for a specific terminal session.

1. Shared `config` and `credentials` files
   - For details on setting up these files, see the [Shared `config` and `credentials` files](https://docs.aws.amazon.com/sdkref/latest/guide/file-format.html) in the *AWS SDKs and Tools Reference Guide*.

1. Any default value provided by the SDK source code itself is used last.
   - Some properties, such as Region, don't have a default. You must specify them either explicitly in code, in an environment setting, or in the shared `config` file. If the SDK can't resolve required configuration, API requests can fail at runtime.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/config-code.html (Markdown twin https://docs.aws.amazon.com/sdk-for-rust/latest/dg/config-code.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10)
- Adapted (not in the official docs): the `Config::builder()` example sets `.behavior_version(aws_sdk_s3::config::BehaviorVersion::latest())`; without a behavior version, building the client panics.
- Adapted (not in the official docs): the example passes `.region(aws_sdk_s3::config::Region::new("us-east-1"))`; the service `Config` builder takes `Into<Option<Region>>`, so a string literal does not compile.
- Source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/configure.html (Markdown twin https://docs.aws.amazon.com/sdk-for-rust/latest/dg/configure.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10): merged as "Configuring service clients in the AWS SDK for Rust" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/config-external.html (Markdown twin https://docs.aws.amazon.com/sdk-for-rust/latest/dg/config-external.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10): merged as "Configuring AWS SDK for Rust service clients externally" (decision 2026-12-02).

## Related

- [client-configuration-in-code](./README.md)

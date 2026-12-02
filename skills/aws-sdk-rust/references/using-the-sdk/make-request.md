---
source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/make-request.html
---

# Making AWS service requests using the AWS SDK for Rust

## Signature / Usage

To programmatically access AWS services, the AWS SDK for Rust uses a client struct for each AWS service. For example, if your application needs to access Amazon EC2, your application creates an Amazon EC2 client struct to interface with that service. You then use the service client to make requests to that AWS service.

To make a request to an AWS service, you must first create and [configure](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/configure.html) a service client. For each AWS service your code uses, it has its own crate and its own dedicated type for interacting with it. The client exposes one method for each API operation exposed by the service.

To interact with AWS services in AWS SDK for Rust, create a service-specific client, use its API methods with fluent builder-style chaining, and call `send()` to execute the request.

The `Client` exposes one method for each API operation exposed by the service. The return value of each of these methods is a "fluent builder", where different inputs for that API are added by builder-style function call chaining. After calling the service's methods, call `send()` to get a [`Future`](https://doc.rust-lang.org/nightly/core/future/trait.Future.html) that will result in either a successful output or a `SdkError`. For more information on `SdkError`, see [Handling errors in the AWS SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/error-handling.html).

The following example demonstrates a basic operation using Amazon S3 to create a bucket in the `us-west-2` AWS Region:

Adapted (not in the official docs): `.region("us-west-2")` is set explicitly so the client Region matches the `LocationConstraint`, regardless of `AWS_REGION` or the profile.

```rust
let config = aws_config::defaults(BehaviorVersion::latest())
    .region("us-west-2")
    .load()
    .await;

let s3 = aws_sdk_s3::Client::new(&config);

let result = s3.create_bucket()
    // Set some of the inputs for the operation.
    .bucket("my-bucket")
    .create_bucket_configuration(
        CreateBucketConfiguration::builder()
            .location_constraint(aws_sdk_s3::types::BucketLocationConstraint::UsWest2)
            .build()
        )
    // send() returns a Future that does nothing until awaited.
    .send()
    .await;
```

Each service crate has additional modules used for API inputs, such as the following:
- The `types` module has structs or enums to provide more complex structured information.
- The `primitives` module has simpler types for representing data such as date times or binary blobs.

See the [API reference documentation](https://awslabs.github.io/aws-sdk-rust/) for the service crate for more detailed crate organization and information. For example, the `aws-sdk-s3` crate for the Amazon Simple Storage Service has several [Modules](https://docs.rs/aws-sdk-s3/latest/aws_sdk_s3/#modules). Two of which are:
- [`aws_sdk_s3::types`](https://docs.rs/aws-sdk-s3/latest/aws_sdk_s3/types/index.html)
- [`aws_sdk_s3::primitives`](https://docs.rs/aws-sdk-s3/latest/aws_sdk_s3/primitives/index.html)

### Best practices for using AWS SDK for Rust

The following are best practices for using the AWS SDK for Rust.

#### Reuse SDK clients when possible

Depending on how an SDK client is constructed, creating a new client may result in each client maintaining its own HTTP connection pools, identity caches, and so on. We recommend sharing a client or at least sharing `SdkConfig` to avoid the overhead of expensive resource creation. All SDK clients implement `Clone` as a single atomic reference count update.

#### Configure API timeouts

The SDK provides default values for some timeout options, such as connection timeout and socket timeouts, but not for API call timeouts or individual API call attempts. It is a good practice to set timeouts for both the individual attempt and the entire request. This will ensure your application fails fast in an optimal way when there are transient issues that could cause request attempts to take longer to complete or fatal network issues.

For more information on configuring operation timeouts, see [Configuring timeouts in the AWS SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/timeouts.html).

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/make-request.html (Markdown twin https://docs.aws.amazon.com/sdk-for-rust/latest/dg/make-request.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/sdk-for-rust/latest/dg/best-practices.html (Markdown twin https://docs.aws.amazon.com/sdk-for-rust/latest/dg/best-practices.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10): merged as "Best practices for using AWS SDK for Rust" (decision 2026-12-02).
- Adapted from the official docs: the `create_bucket` example sets `.region("us-west-2")` on the config so the client Region matches the `LocationConstraint`.
- Source inconsistency: the source says "The SDK provides default values for some timeout options, such as connection timeout and socket timeouts, but not for API call timeouts or individual API call attempts."; https://docs.aws.amazon.com/sdk-for-rust/latest/dg/timeouts.html (retrieved 2026-12-02) lists "Read timeout | None" and says "The SDK for Rust provides a default timeout for establishing a connection for a request."

## Related

- [using-the-sdk](./README.md)
- [Concurrency in the AWS SDK for Rust](./concurrency.md)
- [Creating presigned URLs using the AWS SDK for Rust](./presigned-urls.md)
- [Handling errors in the AWS SDK for Rust](./error-handling.md)
- [Using paginated results in the AWS SDK for Rust](./paginating.md)
- [Automatically generate mocks using `mockall` in the AWS SDK for Rust](./testing-automock.md)
- [Simulate HTTP traffic using static replay in the AWS SDK for Rust](./testing-replay.md)
- [Unit testing with `aws-smithy-mocks` in the AWS SDK for Rust](./testing-smithy-mocks.md)
- [Using waiters in the AWS SDK for Rust](./waiters.md)

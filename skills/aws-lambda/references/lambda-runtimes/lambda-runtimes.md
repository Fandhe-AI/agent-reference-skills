---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html
---

# Lambda Event Function runtimes

## Signature / Usage

AWS Lambda Event Functions (previously known as Lambda functions) support multiple languages through the use of *runtimes*. A runtime provides an environment for a specific language. It passes invocation events, context information, and responses between Lambda and the function. You can use runtimes that Lambda provides, or build your own as a [customer-managed runtime](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-customer-managed.html). For information about open-source runtimes, see [Open-source repositories](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-open-source.html). For runtimes that Lambda Web Functions use, see [Lambda Web Function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-runtimes.html). 

Lambda is agnostic to your choice of runtime. For simple functions, interpreted languages like Python and Node.js offer the fastest performance. For functions with more complex computation, compiled languages like Java are often slower to initialize but run quickly in the Lambda handler. Choice of runtime is also influenced by developer preference and language familiarity.

Each major programming language release has a separate runtime, with a unique *runtime identifier*, such as `nodejs24.x` or `python3.14`. To configure a function to use a new major language version, you need to change the runtime identifier. AWS Lambda can't guarantee backward compatibility between major versions. So, you must make this change yourself.

For a [function defined as a container image](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html), you choose a runtime and the Linux distribution when you create the container image. To change the runtime, you create a new container image.

When you use a .zip file archive for the deployment package, you choose a runtime when you create the function. To change the runtime, you can [update your function's configuration](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-zip.html). The runtime is paired with one of the Amazon Linux distributions. The underlying execution environment provides additional libraries and [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html) that you can access from your function code.

Lambda invokes your function in an [execution environment](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html). The execution environment provides a secure and isolated runtime environment that manages the resources required to run your function. Lambda re-uses the execution environment from a previous invocation if one is available, or it can create a new execution environment. 

To use languages that compile to a native binary, such as [Go](https://docs.aws.amazon.com/lambda/latest/dg/lambda-golang.html) or [Rust](https://docs.aws.amazon.com/lambda/latest/dg/lambda-rust.html), use an [OS-only runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-provided). To use other languages or language versions, or to customize a runtime, we recommend that you create a [customer-managed runtime](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-customer-managed.html). You can also include a runtime in your function's deployment package or in a [layer](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html), with an OS-only runtime. This approach is called [bring your own language (BYOL)](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-custom.html). In both cases, the runtime uses the Lambda [runtime API](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-api.html) to get invocation events and send responses.

### Supported runtimes

The following table lists the supported Lambda runtimes for Event Functions and projected deprecation dates. After a runtime is deprecated, you're still able to create and update functions for a limited period. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html#runtime-deprecation-levels). The table provides the currently forecasted dates for runtime deprecation, based on our [Runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html). These dates are provided for planning purposes and are subject to change.

> [!IMPORTANT]
> Amazon Linux 2 reached its scheduled end of life on June 30, 2026. Lambda runtimes and container base images for Java 8 (AL2), Java 11 (AL2), Java 17 (AL2), Python 3.10, Python 3.11, and provided.al2 will continue to receive patches for [critical and selected important](https://alas.aws.amazon.com/faqs.html) Amazon Linux 2 security issues, in addition to language runtime patches, until the deprecation dates shown in the following table and in the [deprecated runtimes](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html#runtimes-deprecated) table.
> We recommend customers upgrade to an Amazon Linux 2023-based runtime as soon as possible. For customers upgrading to Java 21 or Java 25, you can use [AWS Transform custom](https://docs.aws.amazon.com/transform/latest/userguide/custom.html) to assist with these upgrades. For customers unable to upgrade their Java version, we provide Amazon Linux 2023-based runtimes for Java 8, Java 11, and Java 17 that follow the AL2023 deprecation schedule.

| Name | Identifier | Operating system | Deprecation date | Block function create | Block function update | 
| --- | --- | --- | --- | --- | --- | 
| Node.js 26 | `nodejs26.x` | Amazon Linux 2023 |  Apr 30, 2029  |  Jun 1, 2029  |  Jul 1, 2029  | 
| Node.js 24 | `nodejs24.x` | Amazon Linux 2023 |  Apr 30, 2028  |  Jun 1, 2028  |  Jul 1, 2028  | 
| Node.js 22 | `nodejs22.x` | Amazon Linux 2023 |  May 30, 2027  |  Jul 29, 2027  |  Aug 31, 2027  | 
| Python 3.15 | `python3.15` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 
| Python 3.14 | `python3.14` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 
| Python 3.13 | `python3.13` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 
| Python 3.12 | `python3.12` | Amazon Linux 2023 |  Oct 31, 2028  |  Nov 30, 2028  |  Jan 10, 2029  | 
| Python 3.11 | `python3.11` | Amazon Linux 2 |  Jun 30, 2027  |  Jul 29, 2027  |  Aug 31, 2027  | 
| Java 25 | `java25` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 
| Java 21 | `java21` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 
| Java 17 | `java17.al2023` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 
| Java 11 | `java11.al2023` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 
| Java 8 | `java8.al2023` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 
| Java 17 | `java17` | Amazon Linux 2 |  Jun 30, 2027  |  Jul 29, 2027  |  Aug 31, 2027  | 
| Java 11 | `java11` | Amazon Linux 2 |  Jun 30, 2027  |  Jul 29, 2027  |  Aug 31, 2027  | 
| Java 8 | `java8.al2` | Amazon Linux 2 |  Jun 30, 2027  |  Jul 29, 2027  |  Aug 31, 2027  | 
| .NET 10 | `dotnet10` | Amazon Linux 2023 |  Nov 14, 2028  |  Dec 14, 2028  |  Jan 15, 2029  | 
| Ruby 4.0 | `ruby4.0` | Amazon Linux 2023 |  Mar 31, 2029  |  Apr 30, 2029  |  May 31, 2029  | 
| Ruby 3.4 | `ruby3.4` | Amazon Linux 2023 |  Mar 31, 2028  |  Apr 30, 2028  |  May 31, 2028  | 
| Ruby 3.3 | `ruby3.3` | Amazon Linux 2023 |  Mar 31, 2027  |  Jul 29, 2027  |  Aug 31, 2027  | 
| OS-only Runtime | `provided.al2023` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 

> [!NOTE]
> For new AWS Regions, Lambda doesn't support runtimes that are set to be deprecated within the next 6 months.

Lambda keeps managed runtimes and their corresponding container base images up to date with patches and support for minor version releases. For more information, see [Understanding how Lambda manages runtime updates](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html).

To interact with other AWS services and resources from your function, you can use one of the AWS SDKs. The Node.js, Python, and Ruby runtimes include a version of the AWS SDK. However, we recommend that you always include the SDK modules your code uses, along with any dependencies, in your function's deployment package or in a [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html). This approach gives you full control of your dependencies. It also maximizes [backward compatibility](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html#runtime-update-compatibility) during automatic runtime updates.

We recommend that you use the runtime-included SDK version only when you can't include additional packages in your deployment. For example, when you create your function using the Lambda console code editor or using inline function code in an CloudFormation template.

Lambda periodically updates the versions of the AWS SDKs included in the Node.js, Python, and Ruby runtimes. To determine the version of the AWS SDK included in the runtime you're using, see the following sections:
- [Runtime-included SDK versions (Node.js)](https://docs.aws.amazon.com/lambda/latest/dg/lambda-nodejs.html#nodejs-sdk-included)
- [Runtime-included SDK versions (Python)](https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html#python-sdk-included)
- [Runtime-included SDK versions (Ruby)](https://docs.aws.amazon.com/lambda/latest/dg/lambda-ruby.html#ruby-sdk-included)

Lambda continues to support the Go programming language after deprecation of the Go 1.x runtime. Use an [OS-only runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-provided), such as `provided.al2023`. For more information, see [Building Lambda Event Functions with Go](https://docs.aws.amazon.com/lambda/latest/dg/lambda-golang.html) and [Migrating AWS Lambda functions from the Go1.x runtime to the custom runtime on Amazon Linux 2](https://aws.amazon.com/blogs/compute/migrating-aws-lambda-functions-from-the-go1-x-runtime-to-the-custom-runtime-on-amazon-linux-2/) on the *AWS Compute Blog*.

All supported Lambda runtimes support both x86\_64 and arm64 architectures. For customer-managed runtimes, the runtime publisher chooses the supported architectures.

### New runtime releases

Lambda provides managed runtimes for new language versions only when the release reaches the long-term support (LTS) phase of the language's release cycle. For example, for the [Node.js release cycle](https://nodejs.org/en/about/previous-releases), when the release reaches the Active LTS phase.

Before the release reaches the long-term support phase, it remains in development and can still be subject to breaking changes. Lambda applies runtime updates automatically by default, so breaking changes to a runtime version could stop your functions from working as expected.

Lambda doesn't provide managed runtimes for language versions which aren't scheduled for LTS release.

To use a language version before Lambda provides a managed runtime for it, or a version that Lambda doesn't plan to support, you can create a [customer-managed runtime](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-customer-managed.html).

The following list shows the target launch month for upcoming Lambda runtimes. These dates are indicative only and subject to change.
- **Ruby 4.1** - March 2027
- **Java 29** - October 2027
- **Node.js 27** - November 2027
- **Python 3.16** - November 2027
- **.NET 12** - December 2027

For information about how Lambda deprecates runtimes and a list of deprecated runtimes, see [Runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html).

### OS-only runtimes

Lambda provides [managed runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported) for Java, Python, Node.js, .NET, and Ruby. An OS-only runtime (the `provided` runtime family) includes the operating system but no language runtime. Lambda patches the operating system in OS-only runtimes, in the same way as for other managed runtimes.

#### Using an OS-only runtime for compiled languages

Languages such as Go, Rust, Swift, and C\+\+ compile ahead of time (AOT) to a native executable binary, which doesn't require a separate language runtime. These languages need only an operating system environment in which the binary can run. You can also use OS-only runtimes to deploy binaries compiled with .NET Native AOT and Java GraalVM Native Image.

You must include a runtime interface client in your binary. The runtime interface client calls the [Lambda runtime API](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-api.html) to retrieve function invocations, and then calls your function handler. Lambda provides runtime interface clients for [Rust](https://docs.aws.amazon.com/lambda/latest/dg/lambda-rust.html), [Go](https://docs.aws.amazon.com/lambda/latest/dg/golang-package.html#golang-package-mac-linux), [.NET Native AOT](https://docs.aws.amazon.com/lambda/latest/dg/dotnet-native-aot.html), [Swift](https://github.com/awslabs/swift-aws-lambda-runtime) (experimental), and [C\+\+](https://github.com/awslabs/aws-lambda-cpp) (experimental).

You must compile your binary for a Linux environment and for the same instruction set architecture that you plan to use for the function (x86\_64 or arm64).

#### Customizing or adding a language runtime

To use a language or language version that Lambda doesn't provide a managed runtime for, or to add shared components to a runtime, we recommend that you create a [customer-managed runtime](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-customer-managed.html). Customer-managed runtimes have the following benefits:
- **Central runtime management** – You manage the runtime as a separate resource, independently of the functions that use it. You control the runtime contents, patching, and lifecycle, including deprecation.
- **Updates at scale** – You roll out a runtime update by updating a runtime alias. Functions that use the alias pick up the update at their next cold start, without you redeploying each function.

You can build a customer-managed runtime from a Lambda base image or an OS-only base image, or with a third-party runtime. For more information, see [Comparing customer-managed runtimes to other deployment models](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-customer-managed.html#runtimes-customer-managed-compare) and [Building runtime images](https://docs.aws.amazon.com/lambda/latest/dg/cmr-building-images.html).

You can also include the language runtime in your function's deployment package or in a [layer](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html), and use it with an OS-only runtime. This approach is called bring your own language (BYOL). With BYOL, you update the runtime separately in each function, so it can be a good choice when you have only a small number of functions. Third-party runtimes such as [Bref](https://bref.sh/) for PHP use this approach. For more information, see [Supporting a new programming language for AWS Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-custom.html).

#### Supported OS-only runtimes

Lambda supports the following OS-only runtimes:

| Name | Identifier | Operating system | Deprecation date | Block function create | Block function update | 
| --- | --- | --- | --- | --- | --- | 
| OS-only Runtime | `provided.al2023` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 

The Amazon Linux 2023 (`provided.al2023`) runtime provides several advantages over Amazon Linux 2, including a smaller deployment footprint and updated versions of libraries such as `glibc`.

The `provided.al2023` runtime uses `dnf` as the package manager instead of `yum`, which is the default package manager in Amazon Linux 2. For more information about the differences between `provided.al2023` and `provided.al2`, see [Introducing the Amazon Linux 2023 runtime for AWS Lambda](https://aws.amazon.com/blogs/compute/introducing-the-amazon-linux-2023-runtime-for-aws-lambda/) on the AWS Compute Blog.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html

```
aws lambda list-functions --function-version ALL --region {{us-east-1}} --output text --query "Functions[?Runtime=='{{RUNTIME_IDENTIFIER}}'].FunctionArn" 
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command of the runtime deprecation page that lists the functions using a given runtime identifier is shown here, because it applies the runtime identifiers (such as `nodejs24.x`) that this page lists.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Node.js 27 in the upcoming runtimes list is as published on the source page (checked in both the Markdown twin and the HTML page on 2026-12-24). It does not conflict with the long-term support (LTS) rule stated in the same section: starting with Node.js 27, every Node.js release line is promoted to LTS, and the LTS start of 27.x is 2027-10-20 (Node.js Release working group, https://github.com/nodejs/Release, retrieved 2026-12-24).

## Related

- [lambda-runtimes](./README.md)
- [runtimes-update](./runtimes-update.md)
- [runtime-management-configure-settings](./runtime-management-configure-settings.md)
- [runtime-support-policy](./runtime-support-policy.md)
- [runtimes-modify](./runtimes-modify.md)
- [runtimes-open-source](./runtimes-open-source.md)

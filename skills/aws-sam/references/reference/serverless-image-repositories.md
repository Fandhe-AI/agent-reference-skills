---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-image-repositories.html
---

# Image repositories for AWS SAM

## Signature / Usage

AWS SAM simplifies continuous integration and continuous delivery (CI/CD) tasks for serverless applications with the help of build container images. The images that AWS SAM provides include the AWS SAM command line interface (CLI) and build tools for a number of supported AWS Lambda runtimes. This make it easier to build and package serverless applications using the AWS SAM CLI. You can use these images with CI/CD systems to automate the building and deployment of AWS SAM applications. For examples, see [Deploy with CI/CD systems and pipelines](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-options.html#serverless-deploying-ci-cd).

AWS SAM build container image URIs are tagged with the version of the AWS SAM CLI included in that image. If you specify the untagged URI, then the latest version is used. For example, `public.ecr.aws/sam/build-nodejs24.x` uses the latest image. However, `public.ecr.aws/sam/build-nodejs24.x:1.174.1` uses the image containing AWS SAM CLI version 1.174.1.

Starting with version 1.33.0 of the AWS SAM CLI, both `x86_64` and `arm64` container images are available for supported runtimes. For more information, see [Lambda runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html) in the *AWS Lambda Developer Guide*.

> [!NOTE]
> Prior to version 1.22.0 of the AWS SAM CLI, DockerHub was the default repository that the AWS SAM CLI pulled the container image from. Starting with version 1.22.0, the default repository changed to Amazon Elastic Container Registry Public (Amazon ECR Public). To pull a container image from a repository other than the current default, you can use the **[sam build](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-build.html)** command with the **--build-image** option. The examples at the end of this topic show how to build applications using DockerHub repository images.

> [!NOTE]
> AWS SAM no longer publishes the `public.ecr.aws/sam/emulation-<runtime>` images. To run functions locally or in containers, use the [Lambda base images](https://gallery.ecr.aws/lambda) on the Amazon ECR Public Gallery website instead. For more information, see [Using an AWS base image for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html) in the *AWS Lambda Developer Guide*.

### Image repository URIs

The following table lists the URIs of [Amazon ECR Public](https://docs.aws.amazon.com/AmazonECR/latest/public/what-is-ecr.html) build container images for supported Lambda runtimes that you can use to build and package serverless applications with AWS SAM. For runtimes that Lambda has deprecated, see [Build images for deprecated runtimes](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-image-repositories.html#serverless-image-repository-deprecated).

> [!NOTE]
> Amazon ECR Public replaced DockerHub starting with the AWS SAM CLI version 1.22.0. If you are using an earlier version of the AWS SAM CLI, we recommend that you upgrade.

| Runtime | Amazon ECR Public |
| --- | --- |
| Custom runtime (AL2023) | [public.ecr.aws/sam/build-provided.al2023](https://gallery.ecr.aws/sam/build-provided.al2023) |
| Java 25 | [public.ecr.aws/sam/build-java25](https://gallery.ecr.aws/sam/build-java25) |
| Java 21 | [public.ecr.aws/sam/build-java21](https://gallery.ecr.aws/sam/build-java21) |
| Java 17 | [public.ecr.aws/sam/build-java17](https://gallery.ecr.aws/sam/build-java17) |
| Java 17 (AL2023) | [public.ecr.aws/sam/build-java17.al2023](https://gallery.ecr.aws/sam/build-java17.al2023) |
| Java 11 | [public.ecr.aws/sam/build-java11](https://gallery.ecr.aws/sam/build-java11) |
| Java 11 (AL2023) | [public.ecr.aws/sam/build-java11.al2023](https://gallery.ecr.aws/sam/build-java11.al2023) |
| Java 8 (AL2) | [public.ecr.aws/sam/build-java8.al2](https://gallery.ecr.aws/sam/build-java8.al2) |
| Java 8 (AL2023) | [public.ecr.aws/sam/build-java8.al2023](https://gallery.ecr.aws/sam/build-java8.al2023) |
| .NET 10 | [public.ecr.aws/sam/build-dotnet10](https://gallery.ecr.aws/sam/build-dotnet10) |
| Node.js 26 | [public.ecr.aws/sam/build-nodejs26.x](https://gallery.ecr.aws/sam/build-nodejs26.x) |
| Node.js 24 | [public.ecr.aws/sam/build-nodejs24.x](https://gallery.ecr.aws/sam/build-nodejs24.x) |
| Node.js 22 | [public.ecr.aws/sam/build-nodejs22.x](https://gallery.ecr.aws/sam/build-nodejs22.x) |
| Python 3.15 | [public.ecr.aws/sam/build-python3.15](https://gallery.ecr.aws/sam/build-python3.15) |
| Python 3.14 | [public.ecr.aws/sam/build-python3.14](https://gallery.ecr.aws/sam/build-python3.14) |
| Python 3.13 | [public.ecr.aws/sam/build-python3.13](https://gallery.ecr.aws/sam/build-python3.13) |
| Python 3.12 | [public.ecr.aws/sam/build-python3.12](https://gallery.ecr.aws/sam/build-python3.12) |
| Python 3.11 | [public.ecr.aws/sam/build-python3.11](https://gallery.ecr.aws/sam/build-python3.11) |
| Ruby 4.0 | [public.ecr.aws/sam/build-ruby4.0](https://gallery.ecr.aws/sam/build-ruby4.0) |
| Ruby 3.4 | [public.ecr.aws/sam/build-ruby3.4](https://gallery.ecr.aws/sam/build-ruby3.4) |
| Ruby 3.3 | [public.ecr.aws/sam/build-ruby3.3](https://gallery.ecr.aws/sam/build-ruby3.3) |

### Build images for deprecated runtimes

AWS SAM stops publishing build container images for a runtime once Lambda deprecates that runtime. The images for deprecated runtimes stay available in Amazon ECR Public, but they no longer receive updates, including security fixes. Move your functions to a supported runtime and use its build container image. For deprecation dates, see [Deprecated runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-deprecated) in the *AWS Lambda Developer Guide*.

| Runtime | Amazon ECR Public |
| --- | --- |
| Custom runtime (AL2) | [public.ecr.aws/sam/build-provided.al2](https://gallery.ecr.aws/sam/build-provided.al2) |
| Custom runtime | [public.ecr.aws/sam/build-provided](https://gallery.ecr.aws/sam/build-provided) |
| Go 1.x | [public.ecr.aws/sam/build-go1.x](https://gallery.ecr.aws/sam/build-go1.x) |
| Java 8 | [public.ecr.aws/sam/build-java8](https://gallery.ecr.aws/sam/build-java8) |
| .NET 9 | [public.ecr.aws/sam/build-dotnet9](https://gallery.ecr.aws/sam/build-dotnet9) |
| .NET 8 | [public.ecr.aws/sam/build-dotnet8](https://gallery.ecr.aws/sam/build-dotnet8) |
| .NET 7 | [public.ecr.aws/sam/build-dotnet7](https://gallery.ecr.aws/sam/build-dotnet7) |
| .NET 6 | [public.ecr.aws/sam/build-dotnet6](https://gallery.ecr.aws/sam/build-dotnet6) |
| .NET Core 3.1 | [public.ecr.aws/sam/build-dotnetcore3.1](https://gallery.ecr.aws/sam/build-dotnetcore3.1) |
| Node.js 20 | [public.ecr.aws/sam/build-nodejs20.x](https://gallery.ecr.aws/sam/build-nodejs20.x) |
| Node.js 18 | [public.ecr.aws/sam/build-nodejs18.x](https://gallery.ecr.aws/sam/build-nodejs18.x) |
| Node.js 16 | [public.ecr.aws/sam/build-nodejs16.x](https://gallery.ecr.aws/sam/build-nodejs16.x) |
| Node.js 14 | [public.ecr.aws/sam/build-nodejs14.x](https://gallery.ecr.aws/sam/build-nodejs14.x) |
| Node.js 12 | [public.ecr.aws/sam/build-nodejs12.x](https://gallery.ecr.aws/sam/build-nodejs12.x) |
| Python 3.10 | [public.ecr.aws/sam/build-python3.10](https://gallery.ecr.aws/sam/build-python3.10) |
| Python 3.9 | [public.ecr.aws/sam/build-python3.9](https://gallery.ecr.aws/sam/build-python3.9) |
| Python 3.8 | [public.ecr.aws/sam/build-python3.8](https://gallery.ecr.aws/sam/build-python3.8) |
| Python 3.7 | [public.ecr.aws/sam/build-python3.7](https://gallery.ecr.aws/sam/build-python3.7) |
| Ruby 3.2 | [public.ecr.aws/sam/build-ruby3.2](https://gallery.ecr.aws/sam/build-ruby3.2) |
| Ruby 2.7 | [public.ecr.aws/sam/build-ruby2.7](https://gallery.ecr.aws/sam/build-ruby2.7) |

### Examples

The following two example commands build applications using container images from the image repository:

**Build a Node.js 24 application using a container image pulled from Amazon ECR**:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam build --use-container --build-image public.ecr.aws/sam/build-nodejs24.x
```

**Build a function resource using the Python 3.14 container image pulled from Amazon ECR**:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam build --use-container --build-image Function1=public.ecr.aws/sam/build-python3.14
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-image-repositories.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-image-repositories.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Adapted from the official docs: the source Markdown twin writes the image name in the second note as `emulation-{{runtime}}`; it is written as `emulation-<runtime>` to keep it readable as a placeholder.
- The source says that the examples at the end of the page use DockerHub repository images; both examples on the source page use Amazon ECR Public images.

## Related

- [README](./README.md)
- [Important reference notes for AWS SAM](./important-notes.md)

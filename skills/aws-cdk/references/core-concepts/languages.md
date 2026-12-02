---
source: https://docs.aws.amazon.com/cdk/v2/guide/languages.html
---

# Supported programming languages for the AWS CDK

## Signature / Usage

The AWS Cloud Development Kit (AWS CDK) has first-class support for the following general-purpose programming languages:
- TypeScript
- JavaScript
- Python
- Java
- C\#
- Go 

Other JVM and .NET CLR languages may also be used in theory, but we do not offer official support at this time.

The AWS CDK is developed in one language, TypeScript. To support the other languages, the AWS CDK utilizes a tool called [JSII](https://github.com/aws/jsii) to generate language bindings.

We attempt to offer each language’s usual conventions to make development with the AWS CDK as natural and intuitive as possible. For example, we distribute AWS Construct Library modules using your preferred language’s standard repository, and you install them using the language’s standard package manager. Methods and properties are also named using your language’s recommended naming patterns.

The following are a few code examples:

**Example**  

```javascript
const bucket = new s3.Bucket(this, 'amzn-s3-demo-bucket', {
  bucketName: 'amzn-s3-demo-bucket',
  versioned: true,
  websiteRedirect: {hostName: 'aws.amazon.com'}});
```

```javascript
const bucket = new s3.Bucket(this, 'amzn-s3-demo-bucket', {
  bucketName: 'amzn-s3-demo-bucket',
  versioned: true,
  websiteRedirect: {hostName: 'aws.amazon.com'}});
```

```python
bucket = s3.Bucket(self, "amzn-s3-demo-bucket", bucket_name="amzn-s3-demo-bucket", versioned=True,
            website_redirect=s3.RedirectTarget(host_name="aws.amazon.com"))
```

> [!NOTE]
> These code snippets are intended for illustration only. They are incomplete and won’t run as they are.

The AWS Construct Library is distributed using each language’s standard package management tools, including NPM, PyPi, Maven, and NuGet. We also provide a version of the [AWS CDK API Reference](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-construct-library.html) for each language.

To help you use the AWS CDK in your preferred language, this guide includes the following topics for supported languages:
- [Working with the AWS CDK in TypeScript](https://docs.aws.amazon.com/cdk/v2/guide/work-with-cdk-typescript.html) 
- [Working with the AWS CDK in JavaScript](https://docs.aws.amazon.com/cdk/v2/guide/work-with-cdk-javascript.html) 
- [Working with the AWS CDK in Python](https://docs.aws.amazon.com/cdk/v2/guide/work-with-cdk-python.html) 
- [Working with the AWS CDK in Java](https://docs.aws.amazon.com/cdk/v2/guide/work-with-cdk-java.html) 
- [Working with the AWS CDK in C\#](https://docs.aws.amazon.com/cdk/v2/guide/work-with-cdk-csharp.html) 
- [Working with the AWS CDK in Go](https://docs.aws.amazon.com/cdk/v2/guide/work-with-cdk-go.html) 

TypeScript was the first language supported by the AWS CDK, and much of the AWS CDK example code is written in TypeScript. This guide includes a topic specifically to show how to adapt TypeScript AWS CDK code for use with the other supported languages. For more information, see [Comparing AWS CDK in TypeScript with other languages](https://docs.aws.amazon.com/cdk/v2/guide/work-with.html#work-with-cdk-compare).

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/languages.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/languages.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Dropped languages: csharp, go, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened some language tabs into consecutive unlabeled blocks. Only the blocks for JavaScript / TypeScript, Python and shell were kept; the Java, C# and Go blocks, their one-line labels and their one-line prose were omitted.
- The Java, C# and Go entries of the language list and of the links are kept as written because they describe the product's supported languages; only the Java, C# and Go code blocks were omitted.
- Corrected from the official docs: the Python `s3.Bucket` example omitted the required `scope` and `id` arguments; `self` was added.

## Related

- [core-concepts](./README.md)
- [The AWS CDK libraries](./libraries.md)
- [AWS CDK projects](./projects.md)
- [AWS CDK apps](./apps.md)
- [Introduction to AWS CDK stacks](./stacks.md)
- [Introduction to AWS CDK stages](./stages.md)
- [AWS CDK Constructs](./constructs.md)
- [Mixins](./mixins.md)
- [Facades](./facades.md)
- [Environments for the AWS CDK](./environments.md)
- [AWS CDK bootstrapping](./bootstrapping.md)
- [Resources and the AWS CDK](./resources.md)
- [Identifiers and the AWS CDK](./identifiers.md)

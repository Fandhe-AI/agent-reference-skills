---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-lambda-functions.html
---

# Customize builds with AWS SAM

## Signature / Usage

You can customize your build to include specific Lambda Event Functions or Lambda layers. A function is a resource that you can invoke to run your code in Lambda. A Lambda layer allows you to extract code from a Lambda function that can then be re-used across several Lambda functions. You may choose to customize your build with specific Lambda functions when you want to focus on developing and deploying individual serverless functions without the complexity of managing shared dependencies or resources. Additionally, you may choose to build a Lambda layer to help you reduce the size of your deployment packages, separate core function logic from dependencies, and allow you to share dependencies across multiple functions.

The topics in this section explore some of the different ways you can build Lambda functions with AWS SAM. This includes building Lambda functions with customer runtimes and building Lambda layers. Custom runtimes let you install and use a language not listed in Lambda runtimes in the AWS Lambda Developer Guide. This allows you to create a specialized execution environment for running serverless functions and applications. Building only Lambda layers (instead of building your entire application) can benefit you in a few ways. It can help you reduce the size of your deployment packages, separate core function logic from dependencies, and allow you to share dependencies across multiple functions.

For more information on functions, see [Lambda concepts](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-concepts.html) in the *AWS Lambda Developer Guide*.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-layers.html (retrieved 2026-12-24):

Adapted (not in the official docs): the logical ID placeholders are written as `<...>` instead of being wrapped in double curly braces.

```
# Build the 'layer-logical-id' resource independently
$ sam build <layer-logical-id>

# Build the 'function-logical-id' resource and layers that this function depends on
$ sam build <function-logical-id>
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-lambda-functions.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-lambda-functions.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; the wording is unchanged.
- The source page has no code. The snippet above is copied from the page about building Lambda layers, which this page lists; the logical ID placeholders are written as `<...>`.

## Related

- [README](./README.md)
- [Building Node.js Lambda Event Functions with esbuild in AWS SAM](./serverless-sam-cli-using-build-typescript.md)
- [Building .NET Lambda Event Functions with Native AOT compilation in AWS SAM](./build-dotnet7.md)

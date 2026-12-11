---
source: https://docs.aws.amazon.com/cdk/v2/guide/testing-locally-build-with-sam-cli.html
---

# Building AWS CDK applications with AWS SAM

## Signature / Usage

The AWS SAM CLI provides support for building Lambda functions and layers defined in your AWS CDK application with [`sam build`](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-build.html).

For Lambda functions that use zip artifacts, run `cdk synth` before you run `sam local` commands. `sam build` isn’t required.

If your AWS CDK application uses functions with the image type, run `cdk synth` and then run `sam build` before you run `sam local` commands. When you run `sam build`, AWS SAM doesn’t build Lambda functions or layers that use runtime-specific constructs, for example, [`NodejsFunction`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda_nodejs.NodejsFunction.html). `sam build` doesn’t support [bundled assets](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.BundlingOptions.html).

### Example

Running the following command from the AWS CDK project root directory builds the application.

```bash
$ sam build -t <./cdk.out/CdkSamExampleStack.template.json>
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/testing-locally-build-with-sam-cli.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/testing-locally-build-with-sam-cli.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Mechanical change: the spaces just inside the code spans around the `sam build` and `NodejsFunction` links were removed; the wording is unchanged.
- The `<...>` in the command is a placeholder as published. Building container images for image-type functions needs Docker; see `docker` for container tooling.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [tools-that-work-with-the-cdk](./README.md)
- [Getting started with locally testing](./testing-locally-getting-started.md)
- [Local testing AWS CDK applications with AWS SAM](./testing-locally-with-sam-cli.md)

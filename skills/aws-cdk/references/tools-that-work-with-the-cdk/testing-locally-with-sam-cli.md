---
source: https://docs.aws.amazon.com/cdk/v2/guide/testing-locally-with-sam-cli.html
---

# Local testing AWS CDK applications with AWS SAM

## Signature / Usage

You can use the AWS SAM CLI to locally test your AWS CDK applications by running the following commands from the project root directory of your AWS CDK application:

- [`sam local invoke`](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-invoke.html)
- [`sam local start-api`](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-start-api.html)
- [`sam local start-lambda`](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-start-lambda.html)

Before you run any of the `sam local` commands with a AWS CDK application, you must run `cdk synth`.

When running `sam local invoke` you need the function construct identifier that you want to invoke, and the path to your synthesized AWS CloudFormation template. If your application uses nested stacks, to resolve naming conflicts, you also need the stack name where the function is defined.

**Usage**

```
# Invoke the function FUNCTION_IDENTIFIER declared in the stack STACK_NAME
$  sam local invoke <OPTIONS> <STACK_NAME/FUNCTION_IDENTIFIER>

# Start all APIs declared in the AWS CDK application
$  sam local start-api -t <./cdk.out/CdkSamExampleStack.template.json> <OPTIONS>

# Start a local endpoint that emulates AWS Lambda
$  sam local start-lambda -t <./cdk.out/CdkSamExampleStack.template.json> <OPTIONS>
```

### Example

Consider stacks and functions that are declared with the following sample:

```javascript
app = new HelloCdkStack(app, "HelloCdkStack",
   ...
)
class HelloCdkStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    ...
    new lambda.Function(this, 'MyFunction', {
        ...
    });

    new HelloCdkNestedStack(this, 'HelloNestedStack' ,{
        ...
    });
  }
}

class HelloCdkNestedStack extends cdk.NestedStack {
  constructor(scope: Construct, id: string, props?: cdk.NestedStackProps) {
    ...
    new lambda.Function(this, 'MyFunction', {
        ...
    });
    new lambda.Function(this, 'MyNestedFunction', {
        ...
    });
  }
}
```

The following commands locally invokes the Lambda functions defined in example presented above:

```
# Invoke MyFunction from the HelloCdkStack
$ sam local invoke -t <./cdk.out/HelloCdkStack.template.json> <MyFunction>
```

```
# Invoke MyNestedFunction from the HelloCdkNestedStack
$ sam local invoke -t <./cdk.out/HelloCdkStack.template.json> <MyNestedFunction>
```

```
# Invoke MyFunction from the HelloCdkNestedStack
$ sam local invoke -t <./cdk.out/HelloCdkStack.template.json> <HelloNestedStack/MyFunction>
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/testing-locally-with-sam-cli.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/testing-locally-with-sam-cli.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Mechanical change: the `+` list markers were written as `-`; the wording is unchanged.
- The `<...>` in the usage lines are placeholders as published. The `javascript` fence mixes JavaScript and TypeScript syntax (for example `props?: cdk.StackProps`) and elides bodies with `...`; it is kept as published.
- `sam local` runs the function in a local container, which needs a running Docker; container tooling is covered by `docker`, and AWS Lambda is an AWS service (not Cloudflare Workers, Vercel or Cloud Run functions).
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged. The spaces just inside those code spans around the three `sam local` links were also removed.

## Related

- [tools-that-work-with-the-cdk](./README.md)
- [Getting started with locally testing](./testing-locally-getting-started.md)
- [Building AWS CDK applications with AWS SAM](./testing-locally-build-with-sam-cli.md)

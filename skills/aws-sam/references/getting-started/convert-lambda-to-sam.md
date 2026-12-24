---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/convert-lambda-to-sam.html
---

# Converting Lambda Event Functions to AWS SAM Applications

## Signature / Usage

If you have a function in the Lambda console that you want to manage in VS Code as infrastructure as code (IaC), you can transfer it to VS Code and then convert it to an AWS SAM template. With your function converted to an AWS SAM template, you can control the versioning of your infrastructure, automate deployments, remotely debug functions, and maintain consistent environments across your development lifecycle. With local and remote debugging capabilities, you can also troubleshoot issues more effectively by stepping through your code, inspecting variables, and setting breakpoints both locally and in the AWS cloud.

For instructions on moving your functions from the console and setting up local development, see [Developing Lambda functions locally with VS Code](https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac-local-development.html) in the *AWS Lambda Developer Guide*. Follow these instructions to move a Lambda Event Function from the console to VS Code and then convert it to an AWS SAM template. After doing this, you can:
- **Remotely debug your function in the AWS cloud.** For details, see [Remotely debug Lambda functions with VS Code](https://docs.aws.amazon.com/lambda/latest/dg/debugging.html) in the *AWS Lambda Developer Guide*.
- **Manage associated resources and permissions as infrastructure as code.** For details, see [Using Lambda with infrastructure as code (IaC)](https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac.html) in the *AWS Lambda Developer Guide*
- **Deploy and update your application using the AWS SAM CLI.** For details, see [AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli.html).
- **Visually design your serverless architecture using Infrastructure Composer.** For details, refer to [the Infrastructure Composer Developer Guide](https://docs.aws.amazon.com/application-composer/latest/dg/what-is-composer.html).

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started-hello-world.html (retrieved 2026-12-24), the command that deploys an application with the AWS SAM CLI:

```
$ sam deploy --guided
```

### Learn more

To continue learning about AWS SAM, see the following resources:
- **[The Complete AWS SAM Workshop](https://s12d.com/sam-ws-en-intro)** – A workshop designed to teach you many of the major features that AWS SAM provides.
- **[Sessions with SAM](https://www.youtube.com/playlist?list=PLJo-rJlep0ED198FJnTzhIB5Aut_1vDAd)** – Video series created by our AWS Serverless Developer Advocate team on using AWS SAM.
- **[Serverless Land](https://serverlessland.com/)** – Site that brings together the latest information, blogs, videos, code, and learning resources for AWS serverless.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/convert-lambda-to-sam.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/convert-lambda-to-sam.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; spaces just inside link texts are removed; non-breaking spaces are written as spaces; apart from the changes noted below, the wording is unchanged.
- The source page has no code block; the snippet above is taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started-hello-world.html.

## Related

- [README](./README.md)
- [Tutorial: Deploy a Hello World application with AWS SAM](./serverless-getting-started-hello-world.md)
- [AWS SAM CLI](../sam-cli-usage/using-sam-cli.md)

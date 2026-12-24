---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/chapter-using-sam.html
---

# How to use AWS Serverless Application Model (AWS SAM)

## Signature / Usage

The primary tools you use to develop your application are the **AWS SAM CLI** and the **AWS SAM template and AWS SAM project** (which is your application project directory). You use these tools to:

1. [Develop your application](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/chapter-create-application.html) (this includes initializing your application, defining your resources, and building your application).

1. [Test your application](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-test-and-debug.html).

1. [Debug your application](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/debug-application.html).

1. [Deploy your application and resources](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-deploying.html).

1. [Monitor your application](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-monitoring.html).

AWS SAM creates your AWS SAM project after you run the **sam init** command and complete its subsequent workflow. You define your serverless application by adding code to your AWS SAM project. While your AWS SAM project consists of a set of files and folders, the most important file in it is your AWS SAM template (named `template.yaml`). In this template, you write your code to express resources, event source mappings, and other properties that define your serverless application.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started-hello-world.html (retrieved 2026-12-24), the command that initializes a project:

```
$ sam init
```

The AWS SAM CLI contains a repository of commands you use on your AWS SAM project. More specifically, the AWS SAM CLI is what you use to build, transform, deploy, debug, package, initialize, and sync your AWS SAM project. In other words, it’s what you use to turn your AWS SAM project into your serverless application.

For more details on these tools, see the following chapters:

[AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli.html) - Learn about the AWS SAM CLI and how to use it to build and run your serverless applications.

[AWS SAM project and AWS SAM template](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification.html) - Learn about the AWS SAM project structure and how to use the AWS SAM template to define your serverless application.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/chapter-using-sam.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/chapter-using-sam.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; links are written as absolute URLs of the official pages; a space just inside emphasized text is removed; non-breaking spaces are written as spaces; apart from the changes noted below, the wording is unchanged.
- The source page has no code block; the snippet above is taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started-hello-world.html.

## Related

- [README](./README.md)
- [AWS SAM CLI](../sam-cli-usage/using-sam-cli.md)
- [How AWS SAM works](./what-is-sam-overview.md)

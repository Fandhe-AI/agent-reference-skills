---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local.html
---

# Introduction to testing with the sam local command

## Signature / Usage

Use the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam local` command to test your serverless applications locally.

For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli).

### Prerequisites

To use `sam local`, install the AWS SAM CLI by completing the following:
- [AWS SAM prerequisites](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/prerequisites.html).
- [Install the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html).

Before using `sam local`, we recommend a basic understanding of the following:
- [Configuring the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-configure.html).
- [Create your application in AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-init.html).
- [Introduction to building with AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-build.html).
- [Introduction to deploying with AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html).

### Using the sam local command

Use the `sam local` command with any of its subcommands to perform different types of local testing for your application.

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam local <subcommand>
```

To learn more about each subcommand, see the following:
- **[Intro to sam local generate-event](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-generate-event.html)** – Generate AWS service events for local testing.
- **[Intro to sam local invoke](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-invoke.html)** – Initiate a one-time invocation of an AWS Lambda Event Function locally.
- **[Intro to sam local start-api](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-start-api.html)** – Run your Lambda functions using a local HTTP server.
- **[Intro to sam local start-lambda](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-start-lambda.html)** – Run your Lambda functions using a local HTTP server for use with the AWS CLI or SDKs.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 1 placeholder value in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [README](./README.md)
- [Introduction to testing with sam local generate-event](./using-sam-cli-local-generate-event.md)
- [Introduction to testing with sam local invoke](./using-sam-cli-local-invoke.md)
- [How AWS SAM works](../overview/what-is-sam-overview.md)
- [AWS SAM prerequisites](../getting-started/prerequisites.md)
- [Install the AWS SAM CLI](../getting-started/install-sam-cli.md)
- [Configuring the AWS SAM CLI](../sam-cli-usage/using-sam-cli-configure.md)

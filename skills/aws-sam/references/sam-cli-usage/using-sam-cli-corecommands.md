---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-corecommands.html
---

# AWS SAM CLI core commands

## Signature / Usage

AWS SAM CLI has some basic commands you use to create, build, test, deploy, and sync your serverless application. The table below lists these commands and provides links with more information for each.

For a complete list of AWS SAM CLI commands, see [AWS SAM CLI command reference](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-command-reference.html).

| Command | What it does | Related topics |
| --- | --- | --- |
| **sam build** | Prepares an application for subsequent steps in the developer workflow, such as local testing or deploying to the AWS Cloud. | - [Introduction to building with AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-build.html)<br>- [sam build](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-build.html) |
| **sam deploy** | Deploys an application to the AWS Cloud using CloudFormation. | - [Introduction to deploying with AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html)<br>- [sam deploy](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-deploy.html) |
| **sam init** | Provides options to initialize and create a new serverless application. | - [Create your application in AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-init.html)<br>- [sam init](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-init.html) |
| **sam local** | Provides subcommands to test your serverless applications locally. | - [Introduction to testing with the sam local command](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local.html)<br>- [sam local generate-event](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-generate-event.html)<br>- [sam local invoke](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-invoke.html)<br>- [sam local start-api](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-start-api.html)<br>- [sam local start-lambda](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-start-lambda.html) |
| **sam remote invoke** | Provides a way to interact with supported AWS resources in the AWS Cloud. | - [Introduction to testing in the cloud with sam remote invoke](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-remote-invoke.html)<br>- [sam remote invoke](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-invoke.html) |
| **sam remote test-event** | Provides a way to access and manage shareable test events for your AWS Lambda Event Functions. | - [Introduction to cloud testing with sam remote test-event](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-remote-test-event.html)<br>- [sam remote test-event](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-test-event.html) |
| **sam sync** | Provides options to quickly sync local application changes to the AWS Cloud. | - [Introduction to using sam sync to sync to AWS Cloud](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-sync.html)<br>- [sam sync](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-sync.html) |

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started-hello-world.html (retrieved 2026-12-24), the `sam build` core command:

```
$ sam build
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-corecommands.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-corecommands.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; links are written as absolute URLs of the official pages; the lists in the table cells are written with `-` and `<br>`; non-breaking spaces are written as spaces; apart from the changes noted below, the wording is unchanged.
- The source page has no code block; the snippet above is taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started-hello-world.html.

## Related

- [README](./README.md)
- [AWS SAM CLI](./using-sam-cli.md)
- [sam build](../sam-cli-command-reference/sam-cli-command-reference-sam-build.md)

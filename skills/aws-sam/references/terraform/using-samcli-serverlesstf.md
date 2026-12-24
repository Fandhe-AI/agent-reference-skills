---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-serverlesstf.html
---

# Using the AWS SAM CLI with Serverless.tf for local debugging and testing

## Signature / Usage

The AWS Serverless Application Model Command Line Interface (AWS SAM CLI) can be used with Serverless.tf modules for local debugging and testing of your AWS Lambda Event Functions and layers. The following AWS SAM CLI commands are supported:
- `sam build`
- `sam local invoke`
- `sam local start-api`
- `sam local start-lambda`

> [!NOTE]
> Serverless.tf version 4.6.0 and newer supports AWS SAM CLI integration.

To begin using the AWS SAM CLI with your Serverless.tf modules, update to the latest version of Serverless.tf and the AWS SAM CLI.

Starting from **serverless.tf version 6.0.0**, you must set the `create_sam_metadata` parameter as `true`. This generates the metadata resources that the AWS SAM CLI `sam build` command requires.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/gs-terraform-support.html (retrieved 2026-12-24):

```
$ sam build --hook-name terraform
```

To learn more about Serverless.tf, see the [terraform-aws-lambda-module](https://registry.terraform.io/modules/terraform-aws-modules/lambda/aws/latest).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-serverlesstf.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-serverlesstf.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; non-breaking spaces are written as spaces; the wording is unchanged.
- The source page has no code. The snippet above is copied from the "Getting started" page of the same section.

## Related

- [README](./README.md)
- [sam metadata resource](./terraform-sam-metadata.md)
- [Using the AWS SAM CLI with Terraform for local debugging and testing](./using-samcli-terraform.md)

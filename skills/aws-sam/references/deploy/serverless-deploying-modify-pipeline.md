---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-deploying-modify-pipeline.html
---

# Automate the deployment of your AWS SAM application

## Signature / Usage

In AWS SAM, how you automate the deployment of your AWS SAM application varies depending on the CI/CD system you are using. For this reason, the examples in this section show you how to configure various CI/CD systems to automate building serverless applications in an AWS SAM build container image. These build container images make it easier to build and package serverless applications using the AWS SAM CLI.

The procedures for your existing CI/CD pipeline to deploy serverless applications using AWS SAM are slightly different depending on which CI/CD system you are using.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-using-codepipeline.html (retrieved 2026-12-24), the `buildspec.yml` snippet:

```
version: 0.2
phases:
  build:
    commands:
      - sam build
      - sam deploy --no-confirm-changeset --no-fail-on-empty-changeset
```

The following topics provide examples for configuring your CI/CD system to build serverless applications within an AWS SAM build container image:

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-deploying-modify-pipeline.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-deploying-modify-pipeline.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; non-breaking spaces are written as spaces; the wording is unchanged.
- The source page has no code. The snippet above is copied from the page about AWS CodePipeline, which this page lists.

## Related

- [README](./README.md)
- [Using AWS CodePipeline to deploy with AWS SAM](./deploying-using-codepipeline.md)
- [Using Bitbucket Pipelines to deploying with AWS SAM](./deploying-using-bitbucket.md)

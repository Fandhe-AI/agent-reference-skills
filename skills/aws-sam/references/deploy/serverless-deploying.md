---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-deploying.html
---

# Deploy your application and resources with AWS SAM

## Signature / Usage

Deploying your application provisions and configures your AWS resources in the AWS Cloud, making your application run in the cloud. AWS SAM uses [CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/) as its underlying deployment mechanism. AWS SAM uses the build artifacts you create when running the **sam build** command as the standard inputs for deploying your serverless application.

With AWS SAM, you can deploy your serverless application manually, or you can automate deployments. To automate deployments, you use AWS SAM pipelines with a continuous integration and continuous deployment (CI/CD) system of your choice. Your deployment pipeline is an automated sequence of steps that are performed to release a new version of your serverless application.

The topics in this section provide guidance on both automated and manual deployments. To deploy your application manually, you use AWS SAM CLI commands. To automate deployments, refer to the topics in this section. They specifically provide in-depth content on automating deployments using pipelines and a CI/CD system. This includes generating a starter pipeline, setting up automation, troubleshooting deployments, using OpenID Connect (OIDC) user authentication, and uploading local files at deployment.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-options.html (retrieved 2026-12-24):

```
# Deploy an application using prompts:
sam deploy --guided
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-deploying.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-deploying.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; non-breaking spaces are written as spaces; the wording is unchanged.
- The source page has no code. The snippet above is copied from the page about options for deploying, which this page lists.

## Related

- [README](./README.md)
- [Introduction to deploying with AWS SAM](./using-sam-cli-deploy.md)
- [Options for deploying your application with AWS SAM](./deploying-options.md)

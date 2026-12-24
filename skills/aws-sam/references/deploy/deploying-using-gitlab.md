---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-using-gitlab.html
---

# Using GitLab CI/CD to deploy with AWS SAM

## Signature / Usage

To configure your [GitLab](https://about.gitlab.com) pipeline to automate the build and deployment of your AWS SAM application, your `.gitlab-ci.yml` file must contain lines that do the following:

1. Reference a build container image with the necessary runtime from the available images. The following example uses the `public.ecr.aws/sam/build-nodejs20.x` build container image.

1. Configure the pipeline stages to run the necessary AWS SAM command line interface (CLI) commands. The following example runs two AWS SAM CLI commands: **sam build** and **sam deploy** (with necessary options).

This example assumes that you have declared all functions and layers in your AWS SAM template file with `runtime: nodejs20.x`.

```
image: public.ecr.aws/sam/build-nodejs20.x
deploy:
  script:
    - sam build
    - sam deploy --no-confirm-changeset --no-fail-on-empty-changeset
```

For a list of available Amazon Elastic Container Registry (Amazon ECR) build container images for different runtimes, see [Image repositories for AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-image-repositories.html).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-using-gitlab.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-using-gitlab.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces.
- Corrected from the official docs: the source says "your `gitlab-ci.yml` file"; https://docs.aws.amazon.com/codebuild/latest/userguide/sample-gitlab-runners.html (retrieved 2026-12-24) shows `.gitlab-ci.yml`: "create a `.gitlab-ci.yml` file in your repository".
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Node.js 20 |  nodejs20.x  | Amazon Linux 2023 |  Apr 30, 2026  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; `nodejs20.x` is used in the examples on this page.

## Related

- [README](./README.md)
- [Using GitHub Actions to deploy with AWS SAM](./deploying-using-github.md)
- [Using Jenkins to deploy with AWS SAM](./deploying-using-jenkins.md)

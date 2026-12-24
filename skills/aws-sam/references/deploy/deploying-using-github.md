---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-using-github.html
---

# Using GitHub Actions to deploy with AWS SAM

## Signature / Usage

To configure your [GitHub](https://github.com/) pipeline to automate the build and deployment of your AWS SAM application, you must first install the AWS SAM command line interface (CLI) on your host. You can use [GitHub Actions](https://github.com/features/actions) in your GitHub workflow to help with this setup.

The following example GitHub workflow sets up an Ubuntu host using a series of GitHub Actions, then runs AWS SAM CLI commands to build and deploy an AWS SAM application:

Adapted (not in the official docs): the actions are pinned to commit SHAs.

```
on:
  push:
    branches:
      - main
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@a37ce9120846195fa4ece8f58b268e6043cb2f26 # v3
      - uses: actions/setup-python@3542bca2639a428e1796aaa6a2ffef0c0f575566 # v3
      - uses: aws-actions/setup-sam@f84ec7d548307efafe33230528756de3c5841a17 # v2
      - uses: aws-actions/configure-aws-credentials@67fbcbb121271f7775d2e7715933280b06314838 # v1
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: us-east-2
      - run: sam build --use-container
      - run: sam deploy --no-confirm-changeset --no-fail-on-empty-changeset
```

For a list of available Amazon Elastic Container Registry (Amazon ECR) build container images for different runtimes, see [Image repositories for AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-image-repositories.html).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-using-github.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-using-github.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source refers to the actions by the tags `v3`, `v3`, `v2`, and `v1`; each tag is replaced with the commit SHA that it pointed to on 2026-12-24.
- https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-with-oidc.html (retrieved 2026-12-24) describes OpenID Connect (OIDC) authentication for GitHub Actions pipelines, an alternative to the access keys in this example.
- The example has no `permissions` key. https://docs.github.com/en/actions/tutorials/authenticate-with-github_token (retrieved 2026-12-24) states "Use the `permissions` key in your workflow file to modify permissions for the `GITHUB_TOKEN` for an entire workflow or for individual jobs." and "As a good security practice, you should grant the `GITHUB_TOKEN` the least required access."

## Related

- [README](./README.md)
- [How to use OIDC authentication with AWS SAM pipelines](./deploying-with-oidc.md)
- [Using GitLab CI/CD to deploy with AWS SAM](./deploying-using-gitlab.md)

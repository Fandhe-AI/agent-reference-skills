---
source: https://docs.aws.amazon.com/lambda/latest/dg/deploying-github-actions.html
---

# Using GitHub Actions to deploy Event Functions

## Signature / Usage

You can use [GitHub Actions](https://github.com/features/actions) to automatically deploy Lambda Event Functions when you push code or configuration changes to your repository. The [Deploy Lambda Function](https://github.com/aws-actions/aws-lambda-deploy) action provides a declarative, simple YAML interface that eliminates the complexity of manual deployment steps.

### Example workflow

To configure automated Lambda function deployment, create a workflow file in your repository's `.github/workflows/` directory:

**Example GitHub Actions workflow for Lambda deployment**

Adapted (not in the official docs): the three `uses:` references are pinned to the commit SHAs of the tags v4 / v4 / v1 (resolved 2026-12-07).

```yaml
name: Deploy AWS Lambda

on:
  push:
    branches: 
      - main

jobs:
  deploy:
    runs-on: ubuntu-latest
    permissions:
      id-token: write # Required for OIDC authentication
      contents: read  # Required to check out the repository
    steps:
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
      
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@7474bc4690e29a8392af63c5b98e7449536d5c3a # v4
        with:
          role-to-assume: arn:aws:iam::123456789012:role/GitHubActionRole
          aws-region: us-east-1
      
      - name: Deploy Lambda Function
        uses: aws-actions/aws-lambda-deploy@adf3041f6b285d61334ae702e0b6e8e1080f9eb0 # v1
        with:
          function-name: my-lambda-function
          code-artifacts-dir: ./dist
```

This workflow runs when you push changes to the `main` branch. It checks out your repository, configures AWS credentials using OpenID Connect (OIDC), and deploys your function using the code in the `./dist` directory.

For additional examples including updating function configuration, deploying through S3 buckets, and dry run validation, see the [Deploy Lambda Function README](https://github.com/aws-actions/aws-lambda-deploy).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/deploying-github-actions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/deploying-github-actions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: the three `uses:` references are pinned to commit SHAs instead of the mutable tags `v4` / `v4` / `v1`, so a moved tag cannot change what runs in a deployment workflow that has `id-token: write`.
- GitHub OIDC and GitHub Actions themselves are covered by the `github-docs` skill; this page only covers the Lambda deployment action.

## Related

- [development-tools](./README.md)
- [tools-to-develop-deploy-manage](./tools-to-develop-deploy-manage.md)
- [foundation-iac-local-development](./foundation-iac-local-development.md)
- [foundation-iac-getting-started](./foundation-iac-getting-started.md)
- [lambda-cdk-tutorial](./lambda-cdk-tutorial.md)
- [powertools-for-lambda](./powertools-for-lambda.md)
- [workflow-event-management](./workflow-event-management.md)
- [testing-guide](./testing-guide.md)

---
source: https://docs.aws.amazon.com/cli/latest/reference/ecr-public/get-login-password.html
---

# get-login-password

## Signature / Usage

### Description

**To log in to an Amazon ECR public registry**

Retrieves and displays an authentication token using the GetAuthorizationToken API that you can use to authenticate to an Amazon ECR public registry. You can pass the authorization token to the login command of the container client of your preference, such as the Docker CLI. After you have authenticated to an Amazon ECR public registry with this command, you can use the client to push and pull images from that registry as long as your IAM principal has access to do so until the token expires. The authorization token is valid for 12 hours. This command requires the ‘ecr-public:GetAuthorizationToken’ and ‘sts:GetServiceBearerToken’ permissions.

### Synopsis

```
  get-login-password
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Options

*None*

### Examples

**Example 1: To authenticate docker to an Amazon ECR public registry**

The following `get-login-password` example retrieves and displays an authentication token using the GetAuthorizationToken API that you can use to authenticate to an Amazon ECR public registry.

```bash
aws ecr-public get-login-password \
    --region us-east-1 \
| docker login \
    --username AWS \
    --password-stdin public.ecr.aws
```

This command produces no output. The authentication token is piped to Docker.

For more information, see [Registry authentication in Amazon ECR public](https://docs.aws.amazon.com/AmazonECR/latest/public/public-registry-auth.html) in the *Amazon ECR Public User Guide*.

**Example 2: To authenticate docker to your own custom AmazonECR public registry**

The following `get-login-password` example retrieves and displays an authentication token using the GetAuthorizationToken API that you can use to authenticate to your own custom Amazon ECR public registry.

```bash
aws ecr-public get-login-password \
    --region us-east-1 \
| docker login \
    --username AWS \
    --password-stdin public.ecr.aws/<your-public-registry-custom-alias>
```

This command produces no output. The authentication token is piped to Docker.

For more information, see [Registry authentication in Amazon ECR public](https://docs.aws.amazon.com/AmazonECR/latest/public/public-registry-auth.html) in the *Amazon ECR Public User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ecr-public/get-login-password.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecr-public/get-login-password.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Docker CLI and container image operations after login are covered by `docker`.

## Related

- [cli-service-customizations](./README.md)
- [ecr-get-login-password](./ecr-get-login-password.md)

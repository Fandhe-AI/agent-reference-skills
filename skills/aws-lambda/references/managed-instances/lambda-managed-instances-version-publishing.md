---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-version-publishing.html
---

# $LATEST.PUBLISHED version in Lambda Managed Instances

## Signature / Usage

Lambda Managed Instances functions support the same numbered versioning workflow as Lambda (default). If you prefer not to maintain numbered versions, Lambda Managed Instances introduces a new version type: `$LATEST.PUBLISHED`. With this version type, you can create or republish a published version with updated code or configuration. You do not need to manage numbered versions.

**Key difference from $LATEST:** When you invoke a Lambda Managed Instances function using an unqualified ARN, Lambda implicitly invokes the `$LATEST.PUBLISHED` version rather than the unpublished $LATEST version.

The following AWS CLI command creates or republishes the `$LATEST.PUBLISHED` version.

```bash
aws lambda publish-version --function-name my-function --publish-to LATEST_PUBLISHED
```

You should see the following output:

```json
{
  "FunctionName": "my-function",
  "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function:$LATEST.PUBLISHED",
  "Version": "$LATEST.PUBLISHED",
  "Role": "arn:aws:iam::123456789012:role/lambda-role",
  "Handler": "function.handler",
  "Runtime": "nodejs24.x",
  ...
}
```

> [!NOTE]
> If you use AWS CloudFormation or the Lambda console to create a Lambda Managed Instances function, Lambda automatically creates the `$LATEST.PUBLISHED` version.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-version-publishing.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-version-publishing.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [README](./README.md)
- [Lambda Managed Instances](./lambda-managed-instances.md)
- [Lazy-load container images with Seekable OCI (SOCI)](./lambda-managed-instances-seekable-oci.md)
- [Trusted Advisor recommendations for Event Functions](./lambda-managed-instances-trusted-advisor.md)

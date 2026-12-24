---
source: https://docs.aws.amazon.com/amplify/latest/userguide/integrations-first-party.html
---

# First-party integrations

## Signature / Usage

For a first-party integration, Amplify checks that the resource exists in your account when you create the integration. When you connect the integration to an environment, Amplify sets the service’s environment variables. In the `scoped` mode, each deployment’s session policy limits your app to the actions that it needs on that resource. Amplify doesn’t add these actions to the environment’s role, so a role of your own must allow them. First-party integrations work in both role permissions modes, `scoped` and `full`.

The following table lists the first-party integrations.

| Service | Type | Description |
| --- | --- | --- |
|  [Amazon S3](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-s3.html)  |  `s3`  | Object storage for files and assets. For more information, see [Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html). |
|  [Amazon Aurora DSQL](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-aurora-dsql.html)  |  `dsql`  | PostgreSQL-compatible serverless database. For more information, see [Amazon Aurora DSQL](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/what-is-aurora-dsql.html). |
|  [Amazon Bedrock](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-bedrock.html)  |  `bedrock`  | AI foundation models for generative AI. For more information, see [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html). |

Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-s3.html

```bash
aws amplifygen3 integration connect s3 --name my-storage --id amzn-s3-demo-bucket --env preview
```

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/integrations-first-party.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/integrations-first-party.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-s3.html (retrieved 2026-12-24): the source page has no code, so the `integration connect s3` command for the first-party type `s3` is borrowed.
- Mechanical change: the body is placed under the template sections; links, including in-page links, are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Amazon S3](./integrations-amazon-s3.md)

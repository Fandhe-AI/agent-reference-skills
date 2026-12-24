---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/index.html
---

# integration

## Signature / Usage

### Description

Manage integrations. An integration gives your app the details it needs to use a resource, such as an S3 bucket, an Aurora DSQL cluster, or Amazon Bedrock models, by passing them to the app as environment variables when it is deployed. For s3, dsql, and bedrock integrations, the app’s IAM role is also allowed to use the resource. Integrations belong to your AWS account and Region, so one integration can be connected to environments in several apps.

Start with `aws amplifygen3 integration connect`: pass a type, such as s3, to register a resource that already exists and connect it to an environment. Run `aws amplifygen3 integration connect TYPE help` to see the flags for a type. Run `aws amplifygen3 integration get --name NAME` to see the environment variables an integration passes to your app.

Also available as `aws amplifygen3 integ`.

### Synopsis

```
integration
```

### Options

*None*

### Available Commands

- [connect](./integration-connect.md)
- [delete](./integration-delete.md)
- [disconnect](./integration-disconnect.md)
- [edit](./integration-edit.md)
- [get](./integration-get.md)
- [list](./integration-list.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [integration-connect](./integration-connect.md)
- [integration-delete](./integration-delete.md)
- [integration-disconnect](./integration-disconnect.md)
- [integration-edit](./integration-edit.md)
- [integration-get](./integration-get.md)
- [integration-list](./integration-list.md)

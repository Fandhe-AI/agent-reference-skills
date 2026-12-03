---
source: https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/generate/provisioning-artifact.html
---

# provisioning-artifact

## Signature / Usage

### Description

Create a new provisioning artifact for the specified product using a CloudFormation template specified as a local file path

### Synopsis

```
  provisioning-artifact
--file-path <value>
--bucket-name <value>
--provisioning-artifact-name <value>
--provisioning-artifact-description <value>
--provisioning-artifact-type <value>
--product-id <value>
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

`--file-path` (string) [required]
A local file path that references the CloudFormation template

`--bucket-name` (string) [required]
Name of the S3 bucket name where the CloudFormation template will be uploaded to

`--provisioning-artifact-name` (string) [required]
The name assigned to the provisioning artifact

`--provisioning-artifact-description` (string) [required]
The text description of the provisioning artifact

`--provisioning-artifact-type` (string) [required]
The type of the provisioning artifact

`--product-id` (string) [required]
The product identifier

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/generate/provisioning-artifact.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/generate/provisioning-artifact.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [servicecatalog-generate](./servicecatalog-generate.md)

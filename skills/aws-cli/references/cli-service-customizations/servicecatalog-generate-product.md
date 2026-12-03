---
source: https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/generate/product.html
---

# product

## Signature / Usage

### Description

Create a new product using a CloudFormation template specified as a local file path

### Synopsis

```
  product
--product-name <value>
--product-owner <value>
--product-type <value>
[--product-description <value>]
[--product-distributor <value>]
[--tags Key=key1,Value=value1 Key=key2,Value=value2]
--file-path <value>
--bucket-name <value>
[--support-description <value>]
[--support-email <value>]
--provisioning-artifact-name <value>
--provisioning-artifact-description <value>
--provisioning-artifact-type <value>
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

`--product-name` (string) [required]
The name of the product

`--product-owner` (string) [required]
The owner of the product

`--product-type` (string) [required]
The type of the product to create

`--product-description` (string)
The text description of the product

`--product-distributor` (string)
The distributor of the product

`--tags` (list)
Tags to associate with the new product.(string)

Syntax:

```
"string" "string" ...
```

`--file-path` (string) [required]
A local file path that references the CloudFormation template

`--bucket-name` (string) [required]
Name of the S3 bucket name where the CloudFormation template will be uploaded to

`--support-description` (string)
Support information about the product

`--support-email` (string)
Contact email for product support

`--provisioning-artifact-name` (string) [required]
The name assigned to the provisioning artifact

`--provisioning-artifact-description` (string) [required]
The text description of the provisioning artifact

`--provisioning-artifact-type` (string) [required]
The type of the provisioning artifact

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/generate/product.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/generate/product.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [servicecatalog-generate](./servicecatalog-generate.md)

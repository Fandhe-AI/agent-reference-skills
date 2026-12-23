---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html
---

# Managing extensions with the CloudFormation registry

## Signature / Usage

The CloudFormation registry serves as a centralized hub for managing extensions that can be integrated into the CloudFormation templates in your AWS account. Extensions include resource types, modules, and Hooks from AWS and third-party publishers, and your own custom extensions. The registry makes it easier to discover and provision extensions in your CloudFormation templates in the same manner you use AWS-provided resources.

This section describes how to use the CloudFormation registry to activate third-party extensions in your account, including:
- Activating public extensions
- Registering and activating private extensions

### Related documentation

If you are a developer interested in creating your own extensions, see the following documentation:
- [Developing modules using the CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/modules.html) in the *CloudFormation Command Line Interface User Guide*
- [Creating resource types using the CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-types.html) in the *CloudFormation Command Line Interface User Guide*
- [Developing custom Hooks using the CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-develop.html) in the *CloudFormation Hooks User Guide*

Additionally, all provisionable AWS resource types available in the CloudFormation registry can be used with the AWS Cloud Control API, with their attributes and properties defined in a standard JSON schema. For more information, see the [Cloud Control API User Guide](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/what-is-cloudcontrolapi.html). When using Cloud Control API to perform CRUDL (Create, Read, Update, Delete, List) operations on AWS resources, you can only do so on AWS resources within your own AWS account. 

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-activate-extension.html

Adapted (not in the official docs): `--auto-update {{true}}` is written as the value-less boolean flag `--auto-update` (use `--no-auto-update` to disable).

```sh
aws cloudformation activate-type \
  --public-type-arn {{public_extension_ARN}} \
  --execution-role-arn {{arn:aws:iam::123456789012:role/my-execution-role}} \
  --auto-update --region {{us-west-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.md; retrieved 2026-12-23; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation and thumbnails).
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-activate-extension.html (retrieved 2026-12-02): the source page has no code, so the activate-type command from the related registry page is borrowed because the page introduces activating public extensions.
- Corrected from the official docs: `--auto-update` is a boolean flag in the AWS CLI and takes no value; the official example's `--auto-update true` was changed to `--auto-update`, and `--no-auto-update` disables it.

## Related

- [overview](./README.md)
- [Share a private resource type with your organization](../managing-extensions-with-the/registry-org-shared.md)
- [Security considerations for resource types shared with your organization](../managing-extensions-with-the/registry-org-shared-security.md)

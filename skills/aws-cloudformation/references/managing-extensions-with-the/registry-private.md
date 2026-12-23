---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-private.html
---

# Use third-party private extensions that have been shared with you

## Signature / Usage

To use third-party private extensions that have been shared with you, you must first *register* them with CloudFormation, in the accounts and Regions where you want to use them. Registering the extension uploads a copy of it to the CloudFormation registry in your account, and activates it. Once you're registered a private extension, it will appear in the CloudFormation registry for that AWS account and Region, and you can use it in your stack templates.

If you use AWS Organizations, you can register a private resource type once in your management account. You can then share it with other accounts in your organization. For more information, see [Share a private resource type with your organization](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared.html).

### IAM permissions for registering a third-party private extension

As part of registering a private extension, you might specify an Amazon S3 bucket that contains the extension project package. This package contains any source files necessary for the extension you want to register. The user registering the extension must be able to access the project package in that Amazon S3 bucket. To do so, the user must have [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html) permissions for the extension package.

This is true whether you're either using the [register-type](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/register-type.html) command of the AWS CLI, or the [submit](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-submit.html) command of the CloudFormation CLI.

For more information, see [Actions, Resources, and Condition Keys for Amazon S3](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazons3.html) in the *Service Authorization Reference*.

### Commonly used AWS CLI commands for working with private extensions

The commonly used commands for working with private extensions include:
- [register-type](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/register-type.html) to register a private extension in your account.
- [describe-type-registration](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-type-registration.html) to return the current status of a registration request.
- [list-types](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/list-types.html) to list the extensions in your account.
- [describe-type](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-type.html) to return detailed information about a specific extension or specific extension version, including current configuration data.
- [set-type-configuration](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/set-type-configuration.html) to specify the configuration data for an extension in your account and to disable and enable Hooks.
- [set-type-default-version](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/set-type-default-version.html) to specify which version of an extension is the default version.
- [deregister-type](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/deregister-type.html) to remove a private extension or extension version from your account.
- [put-type-policy](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/put-type-policy.html) to share a private resource type with your organization.
- [get-type-policy](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/get-type-policy.html) to view the type policy for a type that you share.
- [delete-type-policy](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/delete-type-policy.html) to stop sharing a type with your organization.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-register-private-extension.html

```
aws cloudformation register-type --type {{RESOURCE}} \
  --type-name {{My::Resource::Example}} \
  --schema-handler-package {{[s3 object path]}} --region {{us-west-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-private.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-private.md; retrieved 2026-12-23; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation and thumbnails).
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-register-private-extension.html (retrieved 2026-12-02): the source page has no code, so the register-type command from the related private extension page is borrowed because the page introduces registering private extensions.

## Related

- [managing-extensions-with-the](./README.md)
- [CloudFormation registry concepts](./registry-concepts.md)
- [View the available and activated extensions in the CloudFormation registry](./registry-view.md)
- [Use third-party public extensions from the CloudFormation registry](./registry-public.md)
- [Activate a third-party public extension in your account](./registry-public-activate-extension.md)
- [Update a public third-party extension in your account](./registry-public-update-extension-console.md)
- [Deactivate third-party public extensions in your account](./registry-public-deactivate-extension.md)
- [Register a third-party private extension in your account](./registry-register-private-extension.md)
- [Remove third-party private extensions from your account](./registry-private-deregister-extension.md)
- [Edit configuration data for extensions in your account](./registry-set-configuration.md)
- [Record resource types in AWS Config](./registry-config-record.md)
- [Share a private resource type with your organization](./registry-org-shared.md)
- [Security considerations for resource types shared with your organization](./registry-org-shared-security.md)
- [registry](../overview/registry.md)

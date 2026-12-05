---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-update-extension-console.html
---

# Update a public third-party extension in your account

## Signature / Usage

After you activate a third-party public extension, you can update most extension details from your account.

**To update a public extension in your account (console)**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose your AWS Region.

1. From the navigation pane, under **Registry**, choose **Activated extensions**.

1. Find the extension you want to update and select it. For more information, see [View the available and activated extensions in the CloudFormation registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-view.html).

1. From the **Actions** menu, choose **Edit**, and then the appropriate editing option:
   - To update the configuration schema, see [Edit configuration data for extensions in your account](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-set-configuration.html).
   - To activate or deactivate automatic updates:

     1. Choose **Edit automatic updates**.

     1. Choose **On** or **Off**, and then choose **Save**. For more information, see [Automatically use new versions of extensions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-auto).
   - To update the execution role:

     1. Choose **Edit execution role**.

     1. Specify the ARN of the IAM role you want CloudFormation to use when invoking this extension, and then choose **Save**. For more information, see [Configure an execution role with IAM permissions and a trust policy for public extension access](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-execution-role).
   - To update the logging configuration:

     1. Choose **Edit logging config**.

     1. Edit the logging configuration JSON, and then choose **Save**.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-activate-extension.html

```
aws cloudformation activate-type --type {{RESOURCE}} \
  --type-name {{Example::Test::1234567890abcdef0}} \
  --type-name-alias {{Example::Test::Alias}} \
  --version-bump {{MAJOR}} --region {{us-west-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-update-extension-console.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-update-extension-console.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-activate-extension.html (retrieved 2026-12-02): the source page has no code, so the activate-type command with `--version-bump` from the related public extension page is borrowed because it performs the same update from the AWS CLI.

## Related

- [managing-extensions-with-the](./README.md)
- [CloudFormation registry concepts](./registry-concepts.md)
- [View the available and activated extensions in the CloudFormation registry](./registry-view.md)
- [Use third-party public extensions from the CloudFormation registry](./registry-public.md)
- [Activate a third-party public extension in your account](./registry-public-activate-extension.md)
- [Deactivate third-party public extensions in your account](./registry-public-deactivate-extension.md)
- [Use third-party private extensions that have been shared with you](./registry-private.md)
- [Register a third-party private extension in your account](./registry-register-private-extension.md)
- [Remove third-party private extensions from your account](./registry-private-deregister-extension.md)
- [Edit configuration data for extensions in your account](./registry-set-configuration.md)
- [Record resource types in AWS Config](./registry-config-record.md)
- [registry](../overview/registry.md)

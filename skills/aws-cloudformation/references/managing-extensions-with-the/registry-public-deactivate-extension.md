---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-deactivate-extension.html
---

# Deactivate third-party public extensions in your account

## Signature / Usage

When you no longer need an activated third-party public extension, use the following procedures to deactivate it in your account.

### Deactivate a public extension in your account (console)

**To deactivate a public extension in your account**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose your AWS Region.

1. From the navigation pane, under **Registry**, choose **Activated extensions**.

1. Find the extension you want to deactivate and select it. For more information, see [View the available and activated extensions in the CloudFormation registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-view.html).

1. From the **Actions** menu, choose **Deactivate**.

1. Choose **Deactivate**.

### Deactivate a public extension in your account (AWS CLI)

Use the following [deactivate-type](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/deactivate-type.html) command.

```
aws cloudformation deactivate-type --type MODULE \
  --type-name Example::Test::Type::MODULE \
  --region us-west-2
```

### Disable a Hook in your account (AWS CLI)

Disabling a Hook prevents the Hook from running in your AWS account without removing it.

Use the [set-type-configuration](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/set-type-configuration.html) command and specify `HookInvocationStatus` as `DISABLED` to disable a Hook.

The following example specifies the AWS Region and the Amazon Resource Name (ARN) of the Hook that's being disabled.

Adapted (not in the official docs): the double-brace emphasis markers in this command are removed, the `--configuration` JSON is passed as one single-quoted argument.

```
aws cloudformation set-type-configuration \
  --configuration '{"CloudFormationConfiguration":{"HookConfiguration":{"HookInvocationStatus": "DISABLED", "FailureMode": "FAIL", "Properties":{}}}}' \
  --type-arn "arn:aws:cloudformation:us-west-2:123456789012:type/hook/MyTestHook" --region us-west-2
```

For more information, see [Disable and enable CloudFormation Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-disable-enable.html) in the *CloudFormation Hooks User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-deactivate-extension.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-deactivate-extension.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation and thumbnails).
- Caution: `deactivate-type` removes the activated extension from your account in the Region; confirm `--type-name` before you run it.
- Adapted: the `--configuration` value in the `set-type-configuration` example is passed as one single-quoted JSON argument and the double-brace emphasis markers are removed; the source writes it with double-brace markers and nested double quotes, which is not valid shell.

## Related

- [managing-extensions-with-the](./README.md)
- [CloudFormation registry concepts](./registry-concepts.md)
- [View the available and activated extensions in the CloudFormation registry](./registry-view.md)
- [Use third-party public extensions from the CloudFormation registry](./registry-public.md)
- [Activate a third-party public extension in your account](./registry-public-activate-extension.md)
- [Update a public third-party extension in your account](./registry-public-update-extension-console.md)
- [Use third-party private extensions that have been shared with you](./registry-private.md)
- [Register a third-party private extension in your account](./registry-register-private-extension.md)
- [Remove third-party private extensions from your account](./registry-private-deregister-extension.md)
- [Edit configuration data for extensions in your account](./registry-set-configuration.md)
- [Record resource types in AWS Config](./registry-config-record.md)
- [registry](../overview/registry.md)

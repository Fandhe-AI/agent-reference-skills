---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-activate-extension.html
---

# Activate a third-party public extension in your account

## Signature / Usage

The following topic shows you how to activate a third-party public extension in your account, which makes it usable in the account and Region it was activated in.

> [!NOTE]
> Before you continue, confirm that you have created the [IAM role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-execution-role) that you'll use with this extension.

### Activate a public extension (console)

Follow the steps in this section to use the console to:
- Activate a third-party public extension
- Specify additional extension configuration data for your account

**To activate a public extension for use in your account**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose your AWS Region.

1. From the navigation pane, under **Registry**, choose **Public extensions**.

1. Use the **Filter** to choose the extension type, and choose **Third party**. (Extensions published by AWS are activated by default.)

1. Choose the extension, then choose **Activate**.

   If multiple versions of an extension are available, you can use the **Version** menu to choose the version of the extension you want to activate. The default is the most current version.

1. For **Extension name**, you can either keep **Use default** selected, or choose **Override default**, and then enter the extension type alias you want to use with this extension. The alias must follow the recommended format for the extension type. For more information, see [Use aliases to refer to extensions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-alias).

1. If the extension you are activating is a Hook or resource type, for **Execution role ARN**, specify the IAM role for CloudFormation to assume when invoking the extension. For more information, see [Configure an execution role with IAM permissions and a trust policy for public extension access](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-execution-role).

1. For **Logging config**, specify logging configuration information for an extension, if desired. For example:

   ```json
   {
       "logRoleArn": "arn:aws:iam::{{account}}:role/{{rolename}}",
       "logGroupName": "{{log-group-name}}"
   }
   ```

   Logging configuration information isn't required but it's recommended for debugging purposes. To use logging configuration with Hooks, add the same trust policy as the execution role specified, so that the log role can write logs to your log group.

   `logRoleArn` and `logGroupName` key names are case-sensitive.

1. For **Versioning**, **Automatic updates**, choose how to receive updates.
   - **On** – Automatically updates to the latest minor version. Major versions are updated manually.
   - **Off** – Never automatically update to the latest version. All versions are updated manually.

   For more information, see [Automatically use new versions of extensions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-auto).

If the extension requires additional configuration, you have the option to specify the configuration data now, or after the extension has been activated.

> [!IMPORTANT]
> If the extension you are activating is a Hook, this step is required. You must specify `ENABLED` for the `HookInvocationStatus` property. This operation enables the Hook’s properties that are defined in the Hook’s schema `properties` section. For more information, see [Hook configuration schema syntax reference](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hook-configuration-schema.html) in the *CloudFormation Hooks User Guide*.

**To specify the configuration data**

1. For **Configuration**, choose **Configure now**, and then choose **Activate extension**.

   CloudFormation displays the **Configure extension** page. To view the current configuration schema for the extension, make sure **View configuration schema** is activated.

1. In the **Configuration JSON** text box, enter a JSON string that represents the configuration data you want to specify for this extension. The JSON you specify must validate against the extension's configuration schema.

1. Choose **Configure extension**.

If you prefer to configure the extension after activation, you can skip this step and provide the configuration data at a later time.

1. For **Configuration**, choose **Configure later**, and then choose **Activate extension**.

1. After the extension is activated, you can configure it by navigating to the extension from the activated extensions page and providing the configuration data.

### Activate a public extension (AWS CLI)

Follow the steps in this section to use the AWS CLI to:
- Activate a third-party public extension
- Specify additional extension configuration data for your account

#### Activate public Hooks

By activating Hooks in your account, you are authorizing a Hook to use defined permissions from your AWS account. CloudFormation removes non-required permissions before passing your permissions to the Hook. CloudFormation recommends customers or Hook users to review the Hook permissions and be aware of what permissions the Hooks are allowed to before activating Hooks in your account.

**To activate a public Hook for use in your account (AWS CLI)**

1. Get the ARN for your Hook and save it. You can get the ARN of a Hook using the AWS Management Console or AWS CLI. For more information see [View the available and activated extensions in the CloudFormation registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-view.html).

   ```
   export HOOK_TYPE_ARN="arn:aws:cloudformation:us-west-2:123456789012:type/hook/Organization-Service-Hook/"
   ```

1. Use the [set-type-configuration](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/set-type-configuration.html) command to specify the configuration data. The JSON you pass for `--configuration` must validate against the Hook's configuration schema. To activate the Hook for all stack operations, you must set the `HookInvocationStatus` property to `ENABLED` in the `HookConfiguration` section.

   Adapted (not in the official docs): the double-brace emphasis markers are removed, the `--configuration` JSON is passed as one single-quoted argument, and `${HOOK_TYPE_ARN}` is quoted.

   ```
   aws cloudformation set-type-configuration \
     --configuration '{"CloudFormationConfiguration":{"HookConfiguration":{"HookInvocationStatus": "ENABLED", "FailureMode": "FAIL", "Properties":{}}}}' \
     --type-arn "${HOOK_TYPE_ARN}" --region us-west-2
   ```

   For more information on the `HookConfiguration` configuration options, see [Hook configuration schema syntax reference](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hook-configuration-schema.html#) in the *CloudFormation Hooks User Guide*.

#### Activate public modules and resource types

**To activate a public extension for use in your account (AWS CLI)**
- Use the [activate-type](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/activate-type.html) command to activate the extension, and specify whether to auto update the extension whenever a new minor version of the extension is published.

  The example below specifies the public Amazon Resource Name (ARN) of a public extension to activate for this account. In addition, it specifies that CloudFormation updates the extension whenever a new minor version is published.

  Adapted (not in the official docs): `--auto-update {{true}}` is written as the value-less boolean flag `--auto-update` (use `--no-auto-update` to disable).

  ```
  aws cloudformation activate-type \
    --public-type-arn {{public_extension_ARN}} \
    --execution-role-arn {{arn:aws:iam::123456789012:role/my-execution-role}} \
    --auto-update --region us-west-2
  ```

  This command returns an ARN of the activated extension.

  ```json
  {
      "Arn": "arn:aws:cloudformation:us-west-2:123456789012:type/resource/My-Resource-Example"
  }
  ```

#### Update the version of a public extension (AWS CLI)

Use [activate-type](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/activate-type.html) to activate the extension again.

Use the `--version-bump` option to specify whether to update the extension to the newest `MAJOR` version or newest `MINOR` version.

```
aws cloudformation activate-type --type RESOURCE \
  --type-name Example::Test::1234567890abcdef0 \
  --type-name-alias {{Example::Test::Alias}} \
  --version-bump {{MAJOR}} --region us-west-2
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-activate-extension.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-activate-extension.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation and thumbnails).
- Corrected from the official docs: `--auto-update` is a boolean flag in the AWS CLI and takes no value; the official example's `--auto-update true` was changed to `--auto-update`, and `--no-auto-update` disables it.
- Adapted: the `--configuration` value in the `set-type-configuration` example is passed as one single-quoted JSON argument and the double-brace emphasis markers are removed; the source writes it with double-brace markers and nested double quotes, which is not valid shell.

## Related

- [managing-extensions-with-the](./README.md)
- [CloudFormation registry concepts](./registry-concepts.md)
- [View the available and activated extensions in the CloudFormation registry](./registry-view.md)
- [Use third-party public extensions from the CloudFormation registry](./registry-public.md)
- [Update a public third-party extension in your account](./registry-public-update-extension-console.md)
- [Deactivate third-party public extensions in your account](./registry-public-deactivate-extension.md)
- [Use third-party private extensions that have been shared with you](./registry-private.md)
- [Register a third-party private extension in your account](./registry-register-private-extension.md)
- [Remove third-party private extensions from your account](./registry-private-deregister-extension.md)
- [Edit configuration data for extensions in your account](./registry-set-configuration.md)
- [Record resource types in AWS Config](./registry-config-record.md)
- [registry](../overview/registry.md)

---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-view.html
---

# View the available and activated extensions in the CloudFormation registry

## Signature / Usage

To view the available and activated extensions in the CloudFormation registry, you can use the AWS Management Console or the AWS CLI.

**To view the available and activated extensions (console)**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose your AWS Region.

1. From the navigation pane, under **Registry**, choose what extension category you want to view:
   - **Public extensions** displays the public extensions available in your account.

     1. For **Filter**, **Extension type**, choose your extension type: **Resource types**, **Modules**, or **Hooks**.

     1. For **Filter**, **Publisher**, choose a publisher: **AWS** or **Third party**.
   - **Activated extensions** displays the public and private extensions activated in your account.

     1. Choose your extension type: **Resource types**, **Modules**, or **Hooks**.

     1. Use the **Filter** drop-down menu to further choose the extensions to view:
        - **AWS** – lists extensions published by AWS. Extensions published by AWS are activated by default.
        - **Third-party** – lists any public extensions from publishers other than AWS that you have activated in this account.
        - **Registered** – lists any private extensions you have activated in this account.
   - **Publisher** displays any public extensions that you have published using this account.

1. Search or choose the extension name to view extension details.

**To view the available and activated extensions (AWS CLI)**
Use the [list-types](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/list-types.html) command.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-activate-extension.html

Adapted (not in the official docs): `--auto-update {{true}}` is written as the value-less boolean flag `--auto-update` (use `--no-auto-update` to disable).

```
aws cloudformation activate-type \
  --public-type-arn {{public_extension_ARN}} \
  --execution-role-arn {{arn:aws:iam::123456789012:role/my-execution-role}} \
  --auto-update --region {{us-west-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-view.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-view.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-activate-extension.html (retrieved 2026-12-02): the source page has no code, so the activate-type command from the related public extension page is borrowed because the page lists the extensions that this command activates.
- Corrected from the official docs: `--auto-update` is a boolean flag in the AWS CLI and takes no value; the official example's `--auto-update true` was changed to `--auto-update`, and `--no-auto-update` disables it.

## Related

- [managing-extensions-with-the](./README.md)
- [CloudFormation registry concepts](./registry-concepts.md)
- [Use third-party public extensions from the CloudFormation registry](./registry-public.md)
- [Activate a third-party public extension in your account](./registry-public-activate-extension.md)
- [Update a public third-party extension in your account](./registry-public-update-extension-console.md)
- [Deactivate third-party public extensions in your account](./registry-public-deactivate-extension.md)
- [Use third-party private extensions that have been shared with you](./registry-private.md)
- [Register a third-party private extension in your account](./registry-register-private-extension.md)
- [Remove third-party private extensions from your account](./registry-private-deregister-extension.md)
- [Edit configuration data for extensions in your account](./registry-set-configuration.md)
- [Record resource types in AWS Config](./registry-config-record.md)
- [registry](../overview/registry.md)

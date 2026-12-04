---
source: https://docs.aws.amazon.com/cli/latest/reference/configure/sso.html
---


# sso

## Signature / Usage

### Description

The `aws configure sso` command interactively prompts for the configuration values required to create a profile that sources temporary AWS credentials from AWS IAM Identity Center.

To keep an existing value, hit enter when prompted for the value. When you are prompted for information, the current value will be displayed in [brackets]. If the config item has no value, it is displayed as [None] or omitted entirely.

When providing the `--profile` parameter the named profile will be created or updated. When a profile is not explicitly set the profile name will be prompted for.

Note: The configuration is saved in the shared configuration file. By default, `~/.aws/config`. For more information, see the “Configuring the AWS CLI to use AWS IAM Identity Center” section in the AWS CLI User Guide:

[https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html)

### Synopsis

```bash
aws configure sso [--profile profile-name]
```

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--no-browser` | boolean | no | Disables automatically opening the verification URL in the default browser. |
| `--use-device-code` | boolean | no | Uses the Device Code authorization grant and login flow instead of the Authorization Code flow. |
| `--redirect-port` | integer | no | The localhost port to use for the Authorization Code callback server. When omitted, a random available port is selected. This option is ignored when the login flow does not use a callback server. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configure/sso.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configure/sso.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [configure-add-model](./configure-add-model.md)
- [configure-agent-toolkit](./configure-agent-toolkit.md)
- [configure-export-credentials](./configure-export-credentials.md)
- [configure-get](./configure-get.md)
- [configure-import](./configure-import.md)
- [configure-list](./configure-list.md)
- [configure-list-profiles](./configure-list-profiles.md)
- [configure-mfa-login](./configure-mfa-login.md)
- [configure-set](./configure-set.md)
- [configure-sso-session](./configure-sso-session.md)

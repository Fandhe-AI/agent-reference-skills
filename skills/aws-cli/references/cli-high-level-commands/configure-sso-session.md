---
source: https://docs.aws.amazon.com/cli/latest/reference/configure/sso-session.html
---


# sso-session

## Signature / Usage

### Description

The `aws configure sso-session` command interactively prompts for the configuration values required to create a SSO session. The SSO session can then be associated to a profile to retrieve SSO access tokens and AWS credentials.

To keep an existing value, hit enter when prompted for the value. When you are prompted for information, the current value will be displayed in [brackets]. If the config item has no value, it is displayed as [None] or omitted entirely.

Note: The configuration is saved in the shared configuration file. By default, `~/.aws/config`. For more information, see the “Configuring the AWS CLI to use AWS IAM Identity Center” section in the AWS CLI User Guide:

[https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html)

### Synopsis

```bash
aws configure sso-session
```

### Options

*None*

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configure/sso-session.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configure/sso-session.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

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
- [configure-sso](./configure-sso.md)

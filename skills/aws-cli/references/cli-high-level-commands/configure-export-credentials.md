---
source: https://docs.aws.amazon.com/cli/latest/reference/configure/export-credentials.html
---


# export-credentials

## Signature / Usage

### Description

Export credentials in various formats.  This command will retrieve AWS credentials using the AWS CLI’s credential resolution process and display the credentials in the specified `--format`. By default, the output format is `process`, which is a JSON format that’s expected by the credential process feature supported by the AWS SDKs and Tools.  This command ignores the global `--query` and `--output` options.

### Synopsis

```bash
aws configure export-credentials --profile profile-name
```

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--format` | string | no | See below. |

### `--format`

The output format to display credentials. Defaults to process.

> - `process` - Display credentials as JSON output, in the schema expected by the `credential_process` config value.This enables any library or tool that supports `credential_process` to use the AWS CLI’s credential resolution process: `credential_process = aws configure export-credentials --profile myprofile`
> - `env` - Display credentials as exported shell variables: `export AWS_ACCESS_KEY_ID=EXAMPLE`
> - `env-no-export` - Display credentials as non-exported shell variables: `AWS_ACCESS_KEY_ID=EXAMPLE`
> - `powershell` - Display credentials as PowerShell environment variables: `$Env:AWS_ACCESS_KEY_ID="EXAMPLE"`
> - `windows-cmd` - Display credentials as Windows cmd environment variables: `set AWS_ACCESS_KEY_ID=EXAMPLE`
> - `fish` - Display credentials as Fish shell environment variables: `set -gx AWS_ACCESS_KEY_ID "EXAMPLE"`

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configure/export-credentials.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configure/export-credentials.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- The `env`, `env-no-export`, `powershell`, `windows-cmd` and `fish` formats print the credentials to standard output; do not leave that output in logs or shared places.

## Related

- [cli-high-level-commands](./README.md)
- [configure-add-model](./configure-add-model.md)
- [configure-agent-toolkit](./configure-agent-toolkit.md)
- [configure-get](./configure-get.md)
- [configure-import](./configure-import.md)
- [configure-list](./configure-list.md)
- [configure-list-profiles](./configure-list-profiles.md)
- [configure-mfa-login](./configure-mfa-login.md)
- [configure-set](./configure-set.md)
- [configure-sso](./configure-sso.md)
- [configure-sso-session](./configure-sso-session.md)

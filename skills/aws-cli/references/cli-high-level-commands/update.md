---
source: https://docs.aws.amazon.com/cli/latest/reference/update/index.html
---

# update

## Signature / Usage

### Description

Update the AWS CLI to the latest version.

Note that `update` is only supported if the current CLI instance was installed using an official installer, install script, or the `update` command. Other distribution mechanisms such as source or container images are not supported.

### Synopsis

```bash
aws update
```

## Options / Props

| Option | Type | Description |
| --- | --- | --- |
| `--skip-signature-verification` | boolean | Skip signature verification of the downloaded install script. NOT RECOMMENDED: this disables a security control that confirms the install script is authentic before it is run. Only use it if you understand and accept the risk (for example, when gpg is unavailable on Linux and cannot be installed). Setting the AWS_CLI_INSTALL_SKIP_SIGNATURE_VERIFICATION environment variable to “true” does the same. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/update/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/update/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- Caution: `--skip-signature-verification` (and the `AWS_CLI_INSTALL_SKIP_SIGNATURE_VERIFICATION` environment variable) disables the signature check of the downloaded install script. The source marks it "NOT RECOMMENDED"; do not use it by default.
- The Install guide page lists `aws update` starting with version 2.36.0 (see the Related page).

## Related

- [cli-high-level-commands](./README.md)
- [Installing or updating to the latest version of the AWS CLI](../get-started/getting-started-install.md)

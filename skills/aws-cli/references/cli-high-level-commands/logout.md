---
source: https://docs.aws.amazon.com/cli/latest/reference/logout/index.html
---

# logout

## Signature / Usage

### Description

Clears cached login credentials for the specified profile.

### Synopsis

```
  logout
[--all]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Options

`--all` (boolean)
Removes cached credentials for all profiles that use “aws login”. Does not remove credentials from profiles configured to use other styles of credentials.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/logout/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/logout/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [login](./login.md)

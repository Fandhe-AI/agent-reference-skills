---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/delete.html
---

# delete

## Signature / Usage

### Description

Delete a network connector, after asking for confirmation. Deletion takes a while: the connector enters DELETING. Deleting a connector that does not exist does nothing. A connector that is still attached to environments cannot be deleted; the command lists those environments, and you detach it from each with `aws amplifygen3 network disconnect`.

The command asks y/N before deleting. Pass `--yes` to skip the prompt; it is required in a headless session such as CI (CI=true), where there is no prompt to answer.

### Synopsis

```
  delete
--name <value>
[--yes]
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

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--name` | string, required | — | Name of the connector to delete. If omitted, the command prompts for it; in CI you must pass it. Shorthand: -n. |
| `--yes` | boolean | — | Skip the confirmation prompt and delete the network connector immediately. Required in a headless CI (CI=true) session, where there is no prompt to answer. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/delete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/delete.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [network](./network.md)
- [network-connect](./network-connect.md)
- [network-create](./network-create.md)
- [network-disconnect](./network-disconnect.md)
- [network-edit](./network-edit.md)
- [network-get](./network-get.md)
- [network-list](./network-list.md)

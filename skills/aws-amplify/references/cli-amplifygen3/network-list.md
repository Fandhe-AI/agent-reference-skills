---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/list.html
---

# list

## Signature / Usage

### Description

List the network connectors in your AWS account and Region, with each connector’s name and status. Pass `--show-attachments` to also show how many environments use each connector. For one connector’s full details, run `aws amplifygen3 network get`.

### Synopsis

```
  list
[--show-attachments]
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
| `--show-attachments` | boolean | — | Add a column with the number of environments each connector is attached to. Off by default because it makes one extra request per connector, which is slower when you have many connectors. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [network](./network.md)
- [network-connect](./network-connect.md)
- [network-create](./network-create.md)
- [network-delete](./network-delete.md)
- [network-disconnect](./network-disconnect.md)
- [network-edit](./network-edit.md)
- [network-get](./network-get.md)

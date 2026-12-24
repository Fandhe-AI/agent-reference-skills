---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/get.html
---

# get

## Signature / Usage

### Description

Show one network connector: its name, status (with the reason, when there is one), subnets, security groups, and operator role, followed by the environments it is attached to. Each environment is listed with its app and the stage the connector serves: build, runtime, or both.

The connector name and VPC are immutable – delete the connector and recreate it to change either; use `aws amplifygen3 network edit` to change subnets or security groups.

### Synopsis

```
  get
--name <value>
[--include-tags]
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
| `--name` | string, required | — | Name of the connector to show. If omitted, the command prompts for it; in CI you must pass it. Shorthand: -n. |
| `--include-tags` | boolean | — | Also show the tags on the network connector. The tags are read with one more call, to ListTagsForResource, which needs the amplifygen3:ListTagsForResource permission. If that call fails, the command fails. With `--output` json, the tags are in Tags. Without this flag, the tags are not read. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/get.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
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
- [network-list](./network-list.md)

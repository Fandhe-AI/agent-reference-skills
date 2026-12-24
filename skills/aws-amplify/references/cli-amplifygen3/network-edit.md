---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/edit.html
---

# edit

## Signature / Usage

### Description

Change the subnets, security groups or operator role of a network connector. `--subnet` and `--security-group` each replace the whole current list for that field; a flag you leave out keeps its current value. With none of them, the command lets you pick what to change interactively; in CI (CI=true) it fails instead.

The update takes a while: the connector enters UPDATING. Pass `--watch` to wait until it is ACTIVE or UPDATE_FAILED; if the update fails, the connector keeps its previous settings. The connector name and VPC are immutable – delete the connector and recreate it to change either. The change applies on the next deploy of each affected environment; deployments already running are unaffected.

### Synopsis

```
  edit
--name <value>
[--subnet <value>]
[--security-group <value>]
[--operator-role-arn <value>]
[--watch]
[--timeout <value>]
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
| `--name` | string, required | — | Name of the connector to edit. If omitted, the command prompts for it; in CI you must pass it. Shorthand: -n. |
| `--subnet` | string | — | ID of a subnet in the connector’s VPC, for example subnet-0abc1234. Repeat the flag for more subnets (up to 16). The subnets you pass replace all of the connector’s current subnets. |
| `--security-group` | string | — | ID of a security group in the connector’s VPC, for example sg-0abc1234. Repeat the flag for more groups (up to 5). The groups you pass replace all of the connector’s current security groups. |
| `--operator-role-arn` | string | — | ARN of an IAM role in your account that Amplify assumes to manage the connector’s network interfaces, for example arn:aws:iam::123456789012:role/MyOperatorRole. Replaces the connector’s current role. The role’s trust policy must let network-connectors.amplifygen3.amazonaws.com call sts:AssumeRole. |
| `--watch` | boolean | — | Wait until the connector is ACTIVE or UPDATE_FAILED, instead of returning while it is still UPDATING. In CI or when run by an agent, the wait stops after 60 seconds unless you pass `--timeout`; the command then reports that the update is still in progress. |
| `--timeout` | string | — | How long `--watch` waits before it stops, for example 30s, 5m, or 1h. Defaults to 10m in a terminal and 60s in CI or when run by an agent. Has no effect without `--watch`. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/edit.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/edit.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [network](./network.md)
- [network-connect](./network-connect.md)
- [network-create](./network-create.md)
- [network-delete](./network-delete.md)
- [network-disconnect](./network-disconnect.md)
- [network-get](./network-get.md)
- [network-list](./network-list.md)

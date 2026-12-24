---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/create.html
---

# create

## Signature / Usage

### Description

Create a network connector for one of your VPCs. You give the subnets and security groups to use, all in the same VPC, and an IAM role that Amplify assumes to set up network interfaces in those subnets. Any of these you leave out are prompted for; in CI (CI=true) the command fails instead.

Creation takes a while: the connector starts in CREATING. Pass `--watch` to wait until it is ACTIVE or CREATE_FAILED. The connector name and VPC are immutable – delete the connector and recreate it to change either. Attach the connector to an environment with `aws amplifygen3 network connect`; it applies on the next deploy of that environment, and deployments already running are unaffected.

### Synopsis

```
  create
--name <value>
--subnet <value>
--security-group <value>
--operator-role-arn <value>
[--watch]
[--timeout <value>]
[--tags <value>]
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
| `--name` | string, required | — | Name of the new connector, unique in your account and Region. 1 to 64 letters, digits, hyphens, and underscores, starting and ending with a letter or digit. Cannot be changed later. Shorthand: -n. |
| `--subnet` | string, required | — | ID of a subnet in the VPC to send traffic through, for example subnet-0abc1234. Repeat the flag for more subnets (up to 16), all in the same VPC. |
| `--security-group` | string, required | — | ID of a security group in the same VPC as the subnets, for example sg-0abc1234. Repeat the flag for more groups (up to 5). |
| `--operator-role-arn` | string, required | — | ARN of an IAM role in your account that Amplify assumes to create network interfaces in the subnets, for example arn:aws:iam::123456789012:role/MyOperatorRole. The role’s trust policy must let network-connectors.amplifygen3.amazonaws.com call sts:AssumeRole. |
| `--watch` | boolean | — | Wait until the connector is ACTIVE or CREATE_FAILED, instead of returning while it is still CREATING. In CI or when run by an agent, the wait stops after 60 seconds unless you pass `--timeout`; the command then reports that the connector is still being created. |
| `--timeout` | string | — | How long `--watch` waits before it stops, for example 30s, 5m, or 1h. Defaults to 10m in a terminal and 60s in CI or when run by an agent. Has no effect without `--watch`. |
| `--tags` | map | — | Tags to add to the network connector, for example `--tags team=web,stage=qa`. You can give up to 50 tags. A key is 1 to 128 characters and a value is 0 to 256, using letters (a-z, A-Z), digits, spaces, and \_ . : / = + - @. A key cannot start with aws:.<br>key -> (string)<br>value -> (string)<br>Shorthand Syntax:<br>`KeyName1=string,KeyName2=string`<br>JSON Syntax:<br>`{"string": "string" ...}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/create.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/create.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [network](./network.md)
- [network-connect](./network-connect.md)
- [network-delete](./network-delete.md)
- [network-disconnect](./network-disconnect.md)
- [network-edit](./network-edit.md)
- [network-get](./network-get.md)
- [network-list](./network-list.md)

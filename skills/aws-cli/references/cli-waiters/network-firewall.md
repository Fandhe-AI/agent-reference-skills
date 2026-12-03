---
source: https://docs.aws.amazon.com/cli/latest/reference/network-firewall/wait/index.html
---

# aws network-firewall wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### firewall-policy-active

Wait until JMESPath query FirewallPolicyResponse.FirewallPolicyStatus returns ACTIVE when polling with `describe-firewall-policy`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/network-firewall-2020-11-12/DescribeFirewallPolicy)

#### Synopsis

```
  firewall-policy-active
[--firewall-policy-name <value>]
[--firewall-policy-arn <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Output

None

## Options / Props

### firewall-policy-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--firewall-policy-name` | string | no | The descriptive name of the firewall policy. You can’t change the name of a firewall policy after you create it.<br>You must specify the ARN or the name, and you can specify both.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `^[a-zA-Z0-9-]+$` |
| `--firewall-policy-arn` | string | no | The Amazon Resource Name (ARN) of the firewall policy.<br>You must specify the ARN or the name, and you can specify both.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `^arn:aws.*` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/network-firewall/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/network-firewall/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/network-firewall/wait/firewall-policy-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/network-firewall/wait/firewall-policy-active.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/network-firewall/2020-11-12/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

---
source: https://docs.aws.amazon.com/cli/latest/reference/ds/wait/index.html
---

# aws ds wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### hybrid-ad-updated

Wait until JMESPath query UpdateActivities.SelfManagedInstances[].Status returns Updated for all elements when polling with `describe-hybrid-ad-update`. It will poll every 120 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ds-2015-04-16/DescribeHybridADUpdate)

#### Synopsis

```
  hybrid-ad-updated
--directory-id <value>
[--update-type <value>]
[--next-token <value>]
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

### hybrid-ad-updated

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--directory-id` | string | yes | The identifier of the hybrid directory for which to retrieve update information.<br>Constraints:<br>- pattern: `^d-[0-9a-f]{10}$` |
| `--update-type` | string | no | The type of update activities to retrieve. Valid values include `SelfManagedInstances` and `HybridAdministratorAccount` .<br>Possible values:<br>- `SelfManagedInstances`<br>- `HybridAdministratorAccount` |
| `--next-token` | string | no | The pagination token from a previous request to  DescribeHybridADUpdate . Pass null if this is the first request. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ds/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ds/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ds/wait/hybrid-ad-updated.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ds/wait/hybrid-ad-updated.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/ds/2015-04-16/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

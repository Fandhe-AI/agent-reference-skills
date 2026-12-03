---
source: https://docs.aws.amazon.com/cli/latest/reference/configservice/get-status.html
---

# get-status

## Signature / Usage

### Description

Reports the status of all of configuration recorders and delivery channels.

### Synopsis

```
  get-status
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

*None*

### Examples

**To get the status for AWS Config**

The following `get-status` example returns the status of the delivery channel and configuration recorder.

```bash
aws configservice get-status
```

Output:

```
Configuration Recorders:

name: default
recorder: ON
last status: SUCCESS

Delivery Channels:

name: default
last stream delivery status: SUCCESS
last history delivery status: SUCCESS
last snapshot delivery status: SUCCESS
```

For more information, see [Setting Up AWS Config with the AWS CLI](https://docs.aws.amazon.com/config/latest/developerguide/gs-cli.html) in the *AWS Config Developer Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configservice/get-status.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configservice/get-status.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [configservice-subscribe](./configservice-subscribe.md)

---
source: https://docs.aws.amazon.com/cli/latest/reference/glacier/wait/index.html
---

# aws glacier wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### vault-exists

Wait until 200 response is received when polling with `describe-vault`. It will poll every 3 seconds until a successful state has been reached. This will exit with a return code of 255 after 15 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/glacier-2012-06-01/DescribeVault)

#### Synopsis

```
  vault-exists
--account-id <value>
--vault-name <value>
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

#### Examples

**To pause until a vault exists\***

The following `wait vault-exists` example pauses running and continues only after it confirms that the specified vault exists.

```bash
aws glacier wait vault-exists \
    --account-id 123456789012 \
    --vault-name example_vault
```

This command produces no output.

For more information, see [Creating a Vault in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/creating-vaults.html) in the *Amazon Glacier Developer Guide*.

#### Output

None

### vault-not-exists

Wait until ResourceNotFoundException is thrown when polling with `describe-vault`. It will poll every 3 seconds until a successful state has been reached. This will exit with a return code of 255 after 15 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/glacier-2012-06-01/DescribeVault)

#### Synopsis

```
  vault-not-exists
--account-id <value>
--vault-name <value>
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

#### Examples

**To pause until a vault no longer exists**

The following `wait vault-not-exists` example pauses running and continues only after it confirms that the specified vault doesn’t exist.

```bash
aws glacier wait vault-not-exists \
    --account-id 123456789012 \
    --vault-name example_vault
```

This command produces no output.

For more information, see [Deleting a Vault in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/deleting-vaults.html) in the *Amazon Glacier Developer Guide*.

#### Output

None

## Options / Props

### vault-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--account-id` | string | yes | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single ‘`-` ‘ (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens (‘-’) in the ID. |
| `--vault-name` | string | yes | The name of the vault. |

### vault-not-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--account-id` | string | yes | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single ‘`-` ‘ (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens (‘-’) in the ID. |
| `--vault-name` | string | yes | The name of the vault. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/glacier/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/glacier/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/glacier/wait/vault-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/glacier/wait/vault-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/glacier/wait/vault-not-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/glacier/wait/vault-not-exists.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/glacier/2012-06-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

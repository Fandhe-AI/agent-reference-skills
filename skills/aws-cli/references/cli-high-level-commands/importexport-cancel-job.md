---
source: https://docs.aws.amazon.com/cli/latest/reference/importexport/cancel-job.html
---


# cancel-job

## Signature / Usage

### Description

This operation cancels a specified job. Only the job owner can cancel it. The operation fails if the job has already started or is complete.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/importexport-2010-06-01/CancelJob)

### Synopsis

```
  cancel-job
--job-id <value>
[--api-version <value>]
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

### Examples

**To cancel a job**

The following `cancel-job` example cancels the specified job.

```bash
aws importexport cancel-job \
    --job-id EX1ID
```

Output:

```json
{
    "Success": true
}
```

Only jobs that were created by the AWS account you’re currently using can be canceled. Jobs that have already completed cannot be canceled.

### Output

Success -> (boolean)

> Specifies whether (true) or not (false) AWS Import/Export updated your job.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--job-id` | string | yes | A unique identifier which refers to a particular job. |
| `--api-version` | string | no | See below. |
| `--cli-input-json` \| `--cli-input-yaml` | string | no | See below. |
| `--generate-cli-skeleton` | string | no | Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value `input`, prints a sample input JSON that can be used as an argument for `--cli-input-json`. Similarly, if provided `yaml-input` it will print a sample input YAML that can be used with `--cli-input-yaml`. If provided with the value `output`, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated. |

### `--api-version`

Specifies the version of the client tool.

### `--cli-input-json` / `--cli-input-yaml`

Reads arguments from the JSON string provided. The JSON string follows the format provided by `--generate-cli-skeleton`. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with `--cli-input-yaml`.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/importexport/cancel-job.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/importexport/cancel-job.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- This command cancels an import/export job, as described in the source; check the job ID before running it.

## Related

- [cli-high-level-commands](./README.md)
- [importexport-create-job](./importexport-create-job.md)
- [importexport-get-shipping-label](./importexport-get-shipping-label.md)
- [importexport-get-status](./importexport-get-status.md)
- [importexport-list-jobs](./importexport-list-jobs.md)
- [importexport-update-job](./importexport-update-job.md)

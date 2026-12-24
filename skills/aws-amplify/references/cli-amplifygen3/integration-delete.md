---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/delete.html
---

# delete

## Signature / Usage

### Description

Delete an integration, after asking for confirmation. The AWS resource it points to, such as an S3 bucket, is not deleted.

An integration that is still connected to an environment cannot be deleted. Run `aws amplifygen3 integration get --name NAME` to see where it is connected, and remove each connection with `aws amplifygen3 integration disconnect`. Deleting an integration that does not exist does nothing and exits 0.

The command asks y/N before deleting. Pass `--yes` (-y) to skip the prompt; it is required in a headless session such as CI (CI=true), where there is no prompt to answer.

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

### Examples

**To delete an integration**

The following `integration delete` example deletes an integration after
asking for confirmation. The AWS resource it points to, such as an S3 bucket,
is not deleted.

```bash
aws amplifygen3 integration delete \
    --name uploads-bucket \
    --yes
```

Output:

```
Deleted integration 'uploads-bucket'
```

An integration that is still connected to an environment cannot be deleted. Run
`aws amplifygen3 integration get --name uploads-bucket` to see where it is
connected, and remove each connection with
`aws amplifygen3 integration disconnect`.

Deleting an integration that does not exist exits 0, so a cleanup script can
run twice.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--name` | string, required | — | Name of the integration to delete. Shorthand: -n. |
| `--yes` | boolean | — | Skip the confirmation prompt and delete the integration immediately. Required in a headless CI (CI=true) session, where there is no prompt to answer. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/delete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/delete.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [integration-disconnect](./integration-disconnect.md)
- [integration-edit](./integration-edit.md)
- [integration-get](./integration-get.md)
- [integration-list](./integration-list.md)

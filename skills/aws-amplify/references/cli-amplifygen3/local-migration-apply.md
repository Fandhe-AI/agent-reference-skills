---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/apply.html
---

# apply

## Signature / Usage

### Description

Apply pending SQL migrations from the migrations/ directory to the local development stack started by `aws amplifygen3 local run`. This command is local-only; to change a cloud database, use `aws amplifygen3 deploy`. With `--sql`, a new migration file is generated (`--migration-name` required) and then applied along with any other pending migrations. After applying, it runs the security checks of `aws amplifygen3 local db lint` and prints their findings (warning and above) as warnings.

### Synopsis

```
  apply
[--sql <value>]
[--migration-name <value>]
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
| `--sql` | string | — | Inline SQL to apply. A timestamped migration file is generated from it (requires `--migration-name`) before the apply runs. |
| `--migration-name` | string | — | Description used to name the generated migration file when `--sql` is provided. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/apply.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/apply.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [local-migration](./local-migration.md)
- [local-migration-create](./local-migration-create.md)
- [local-migration-list](./local-migration-list.md)

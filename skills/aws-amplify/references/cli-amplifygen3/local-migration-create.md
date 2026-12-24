---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/create.html
---

# create

## Signature / Usage

### Description

Scaffold a timestamped SQL migration file under migrations/. The filename is migrations/\<YYYYMMDDHHMMSS>_\<slug>.sql, where the slug is derived from the description. The timestamp is the current UTC time, or one second past the latest migration file’s when that is not earlier, so the new file sorts after every existing one. The file holds only comments: the description, and an example table with its grant, row level security and owner policies, commented out. Write your SQL in it before you apply it. Local-only (writes a file; no cloud call). Apply it with `aws amplifygen3 local migration apply`.

### Synopsis

```
  create
--description <value>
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
| `--description` | string, required | — | Short description of the migration; used to build the migration filename slug. Quote multi-word values, for example: `--description` "add orders table". |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/create.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/create.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [local-migration](./local-migration.md)
- [local-migration-apply](./local-migration-apply.md)
- [local-migration-list](./local-migration-list.md)

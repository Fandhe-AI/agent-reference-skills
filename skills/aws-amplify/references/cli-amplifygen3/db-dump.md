---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/dump.html
---

# dump

## Signature / Usage

### Description

Run pg_dump against the backend database. Writes the dump to `--output-file` or prints it to stdout. With `--schema` the named schemas are dumped verbatim; without it, the schemas the backend manages itself (auth, the one recording applied migrations, and storage and realtime, which it reserves) are excluded so the dump captures your own data. So that your own login can restore it, the dump leaves out the backend’s event triggers, its roles’ default privileges and the comments on its extensions, and creates the extensions schema only when it is missing. Targets the branch of `--env` (preview by default), `--deployment-id` or `--branch-arn`. Connects through the branch’s Postgres relay with an AWS Sign-In token as the password. Runs pg_dump in a container from the local backend image, as `aws amplifygen3 local db dump` does, so it needs Docker running and no PostgreSQL client on this machine.

### Synopsis

```
  dump
[--app <value>]
[--env <value>]
[--branch-arn <value>]
[--deployment-id <value>]
[--pg-dump <value>]
[--output-file <value>]
[--data-only]
[--schema <value>]
[--table <value>]
[--exclude <value>]
[--use-copy]
[--keep-comments]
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
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Environment whose backend database to use. Defaults to preview. Shorthand: -e. |
| `--branch-arn` | string | — | Target this branch ARN directly (`arn:aws:amplifygen3:<region>:<account>:app/<app>/environment/<env>/branch/<name>`), skipping `--app`/`--env` resolution. `aws amplifygen3 branch get` shows a branch ARN. |
| `--deployment-id` | string | — | Target the branch this deployment ran against, rather than the environment’s branch. Useful once an environment holds more than one branch, which `backend restore` creates. It must be a deployment of the `--env` environment; an ID of another environment fails with a not-found error. Shorthand: -d. |
| `--pg-dump` | string | — | Run this pg_dump 17+ on this machine instead of the one in the local backend image (also AWS_AMPLIFY_PG_DUMP_BIN). |
| `--output-file` | string | — | Path to write the dump to. When omitted, the dump is printed to stdout. |
| `--data-only` | boolean | — | Dump only the data, not the schema (pg_dump `--data-only`). |
| `--schema` | string | — | Restrict the dump to this schema. Repeatable, and accepts a comma-separated list. When omitted, the backend’s internal schemas are excluded. Not with `--table`: qualify the table instead (`--table` shop.orders). |
| `--table` | string | — | Dump only this table (pg_dump `--table`), for example public.slots. Repeatable, and accepts a comma-separated list. Each one must match a table, or the dump fails. The backend’s internal schemas stay excluded. With `--data-only`, the dump holds just those rows, ready to load into another environment with psql. |
| `--exclude` | string | — | Exclude a table from the dump (pg_dump `--exclude-table`). Repeatable, and accepts a comma-separated list. |
| `--use-copy` | boolean | — | Dump data as COPY statements. This is already the default, so the flag is accepted for compatibility and has no effect. |
| `--keep-comments` | boolean | — | Keep object comments (COMMENT ON) in the dump. This is already the default, so the flag is accepted for compatibility and has no effect. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/dump.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/dump.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [db-connect](./db-connect.md)
- [db-inspect](./db-inspect.md)
- [db-lint](./db-lint.md)
- [db-query](./db-query.md)
- [db-report](./db-report.md)
- [db-token](./db-token.md)

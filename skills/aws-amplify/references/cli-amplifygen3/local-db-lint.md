---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/lint.html
---

# lint

## Signature / Usage

### Description

Type-check the local development stack’s Postgres schema. Uses the plpgsql_check extension when installed to lint every plpgsql function; otherwise falls back to catalog smell checks (tables with no primary key, foreign keys with no covering index). Always runs row level security checks: RLS disabled on a table, policies on a table with RLS off, RLS on with no policy, tables and views anon and authenticated have no grant on, views that bypass RLS, functions with a mutable search_path, always-true write policies, and slow policy patterns. Runs psql in the running stack’s container (Docker required). Use `--level` to set the minimum severity reported and `--fail-on` to exit non-zero when a finding at that severity is present (useful in CI).

### Synopsis

```
  lint
[--schema <value>]
[--level <value>]
[--fail-on <value>]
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
| `--schema` | string | — | Schema to check. Repeatable, and accepts a comma-separated list. Defaults to "public". |
| `--level` | string | — | Minimum severity to report (error, warning, performance, notice, info). Defaults to "warning".<br>• `error`<br>• `warning`<br>• `performance`<br>• `notice`<br>• `info` |
| `--fail-on` | string | — | Exit non-zero when a reported finding is at or above this severity. Omitted by default (always exit 0 on a clean run).<br>• `error`<br>• `warning`<br>• `performance`<br>• `notice`<br>• `info` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/lint.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/lint.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [local-db](./local-db.md)
- [local-db-connect](./local-db-connect.md)
- [local-db-dump](./local-db-dump.md)
- [local-db-inspect](./local-db-inspect.md)
- [local-db-query](./local-db-query.md)
- [local-db-report](./local-db-report.md)
- [local-db-token](./local-db-token.md)

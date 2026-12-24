---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/inspect.html
---

# inspect

## Signature / Usage

### Description

Run one read-only Postgres diagnostic against the local development stack and render its rows. Choose the diagnostic with the positional name (db-stats, bloat, blocking, calls, index-stats, locks, long-running-queries, outliers, replication-slots, role-stats, table-stats, vacuum-stats, traffic-profile). Runs psql in the running stack’s container (Docker required). Some diagnostics (calls, outliers) require the pg_stat_statements extension. Use `aws amplifygen3 local db report` to run every diagnostic at once.

### Synopsis

```
  inspect
name <value>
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
| `name` | string, required | — | The diagnostic to run.<br>• `db-stats`<br>• `bloat`<br>• `blocking`<br>• `calls`<br>• `index-stats`<br>• `locks`<br>• `long-running-queries`<br>• `outliers`<br>• `replication-slots`<br>• `role-stats`<br>• `table-stats`<br>• `vacuum-stats`<br>• `traffic-profile` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/inspect.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/inspect.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.

## Related

- [local-db](./local-db.md)
- [local-db-connect](./local-db-connect.md)
- [local-db-dump](./local-db-dump.md)
- [local-db-lint](./local-db-lint.md)
- [local-db-query](./local-db-query.md)
- [local-db-report](./local-db-report.md)
- [local-db-token](./local-db-token.md)

---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/index.html
---

# db

## Signature / Usage

### Description

Connect to and inspect the local development stack’s Postgres database.

- `aws amplifygen3 local db token` prints the connection string (with password) for your own psql/GUI client.
- `aws amplifygen3 local db connect` opens an interactive psql shell.
- `aws amplifygen3 local db query` runs a SQL statement and renders the rows.
- `aws amplifygen3 local db lint` type-checks the schema’s plpgsql functions (falling back to catalog smell checks).
- `aws amplifygen3 local db dump` runs pg_dump.
- `aws amplifygen3 local db inspect` runs one read-only diagnostic, such as pg_stat_\*, locks or bloat.
- `aws amplifygen3 local db report` runs every diagnostic and writes one CSV per command.

All but `aws amplifygen3 local db token` require the stack running and Docker installed (the psql/pg_dump client runs in the stack’s container). These commands are local-only.

### Synopsis

```
db
```

### Options

*None*

### Available Commands

- [connect](./local-db-connect.md)
- [dump](./local-db-dump.md)
- [inspect](./local-db-inspect.md)
- [lint](./local-db-lint.md)
- [query](./local-db-query.md)
- [report](./local-db-report.md)
- [token](./local-db-token.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [local](./local.md)
- [local-backend](./local-backend.md)
- [local-destroy](./local-destroy.md)
- [local-gen-types](./local-gen-types.md)
- [local-init](./local-init.md)
- [local-logs](./local-logs.md)
- [local-migration](./local-migration.md)
- [local-reset](./local-reset.md)
- [local-run](./local-run.md)
- [local-status](./local-status.md)
- [local-stop](./local-stop.md)
- [local-db-connect](./local-db-connect.md)
- [local-db-dump](./local-db-dump.md)
- [local-db-inspect](./local-db-inspect.md)
- [local-db-lint](./local-db-lint.md)
- [local-db-query](./local-db-query.md)
- [local-db-report](./local-db-report.md)
- [local-db-token](./local-db-token.md)

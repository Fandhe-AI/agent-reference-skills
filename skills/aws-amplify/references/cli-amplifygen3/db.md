---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/index.html
---

# db

## Signature / Usage

### Description

Connect to and inspect a cloud environment’s backend database through the branch’s Postgres relay, signed in with an AWS Sign-In token.

- `aws amplifygen3 db token` prints the connection details.
- `aws amplifygen3 db connect` opens an interactive psql shell.
- `aws amplifygen3 db query` runs a SQL statement and renders the rows.
- `aws amplifygen3 db lint` type-checks the schema.
- `aws amplifygen3 db dump` runs pg_dump.
- `aws amplifygen3 db inspect` runs one read-only diagnostic.
- `aws amplifygen3 db report` runs every diagnostic to CSV files.

All but `aws amplifygen3 db token` run psql (or pg_dump) in a container from the local backend image, as the `aws amplifygen3 local db` commands do, so they need Docker running and no PostgreSQL client on this machine. To run one installed here instead, pass `--psql` (psql 16+) or `--pg-dump` (pg_dump 17+). For the local stack, use `aws amplifygen3 local db`.

### Synopsis

```
db
```

### Options

*None*

### Available Commands

- [connect](./db-connect.md)
- [dump](./db-dump.md)
- [inspect](./db-inspect.md)
- [lint](./db-lint.md)
- [query](./db-query.md)
- [report](./db-report.md)
- [token](./db-token.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [amplifygen3](./amplifygen3.md)
- [db-connect](./db-connect.md)
- [db-dump](./db-dump.md)
- [db-inspect](./db-inspect.md)
- [db-lint](./db-lint.md)
- [db-query](./db-query.md)
- [db-report](./db-report.md)
- [db-token](./db-token.md)

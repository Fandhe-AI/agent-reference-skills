---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/token.html
---

# token

## Signature / Usage

### Description

Print the connection string for the local development stack’s Postgres database so you can connect with your own psql or GUI client. It logs in as amplify_admin, the login a deployed app uses, which the running stack hands out, so the stack must be running. Unlike a cloud backend, the local stack uses a static password (generated in .secrets/db_password), so there is no short-lived token to mint and nothing expires. On a terminal it prints a ready-to-run psql command; with `--output` or `--query`, or when the output is piped, the connection record (`--output` text `--query` data.uri prints the connection URL alone). It runs no client, so it does not need Docker.

### Synopsis

```
  token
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

### Options

*None*

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/token.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/token.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [local-db](./local-db.md)
- [local-db-connect](./local-db-connect.md)
- [local-db-dump](./local-db-dump.md)
- [local-db-inspect](./local-db-inspect.md)
- [local-db-lint](./local-db-lint.md)
- [local-db-query](./local-db-query.md)
- [local-db-report](./local-db-report.md)

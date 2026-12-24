---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/connect.html
---

# connect

## Signature / Usage

### Description

Open an interactive psql shell against the local development stack’s Postgres database. Runs psql in the stack’s Docker container (Docker required; no host psql needed) and inherits your terminal, so you get a real psql prompt. Requires the stack running. Interactive only – to run SQL from a script use `aws amplifygen3 local db query`, and for scriptable connection info `aws amplifygen3 local db token`. It logs in as amplify_admin, the login a deployed backend’s database uses, so what a deployed backend refuses is refused here too: creating a schema with a reserved name, creating an extension not on the allowed list, switching role, and reading the auth schema beyond the id, name, email, emailVerified and createdAt columns of auth."user". It can create schemas of its own and extensions on the allowed list.

### Synopsis

```
  connect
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

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/connect.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/connect.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [local-db](./local-db.md)
- [local-db-dump](./local-db-dump.md)
- [local-db-inspect](./local-db-inspect.md)
- [local-db-lint](./local-db-lint.md)
- [local-db-query](./local-db-query.md)
- [local-db-report](./local-db-report.md)
- [local-db-token](./local-db-token.md)

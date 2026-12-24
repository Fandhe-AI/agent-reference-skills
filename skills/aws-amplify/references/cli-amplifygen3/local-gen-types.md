---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/gen-types.html
---

# gen-types

## Signature / Usage

### Description

Emit the TypeScript "Database" type for the backend client SDK by introspecting the local development stack’s Postgres schema. Reads the running stack’s DB connection from amplify.local.json and runs the pg_catalog introspection with psql in the running stack’s container (Docker required), then emits the Tables/Views/Functions/Enums/CompositeTypes shape the SDK’s PostgREST query engine consumes. Writes them to types.ts in the current directory, or to `--output-file`, replacing a file already there. For a cloud environment’s backend, use `aws amplifygen3 backend gen-types`.

### Synopsis

```
  gen-types
[--schema <value>]
[--default-schema <value>]
[--postgrest-version <value>]
[--output-file <value>]
[--language <value>]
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
| `--schema` | string | — | Comma-separated list of Postgres schemas to generate types for. Defaults to "public". |
| `--default-schema` | string | — | The schema that the tail helper generics, such as Tables<> and Enums<>, default to. Defaults to "public" when present, else the first requested schema. |
| `--postgrest-version` | string | — | When set, stamps the PostgrestVersion marker into the generated Database type. |
| `--output-file` | string | — | Path to write the generated TypeScript to. Defaults to types.ts in the current directory. A file already there is replaced. |
| `--language` | string | — | Output language. Only "typescript" is supported (the default). |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/gen-types.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/gen-types.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [local](./local.md)
- [local-backend](./local-backend.md)
- [local-db](./local-db.md)
- [local-destroy](./local-destroy.md)
- [local-init](./local-init.md)
- [local-logs](./local-logs.md)
- [local-migration](./local-migration.md)
- [local-reset](./local-reset.md)
- [local-run](./local-run.md)
- [local-status](./local-status.md)
- [local-stop](./local-stop.md)

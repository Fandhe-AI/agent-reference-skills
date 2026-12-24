---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/list.html
---

# list

## Signature / Usage

### Description

Show applied vs. pending migrations for the local development stack: compares the `migrations/*.sql` files against the migrations the running local stack has applied (via its /mgmt/migrations endpoint). A row is flagged when its file is missing locally, changed since it was applied, or, pending, sorts before the newest applied migration. Requires the local stack running. For a cloud environment, use `aws amplifygen3 migration list`.

### Synopsis

```
  list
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

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.

## Related

- [local-migration](./local-migration.md)
- [local-migration-apply](./local-migration-apply.md)
- [local-migration-create](./local-migration-create.md)

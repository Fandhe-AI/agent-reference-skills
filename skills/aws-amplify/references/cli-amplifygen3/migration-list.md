---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/migration/list.html
---

# list

## Signature / Usage

### Description

Show applied vs. pending migrations for the backend of a cloud environment: compares the `migrations/*.sql` files against the migrations the environment’s deployments report applied (the newest deployment with a completed migration run). Each applied migration shows the end time and id of the deployment that applied it. Pending migrations are applied by `aws amplifygen3 deploy`. A row is flagged when a deploy would refuse it: an applied migration missing locally, or a pending one out of order (sorting before the newest applied migration). For the local stack, use `aws amplifygen3 local migration list`.

### Synopsis

```
  list
[--app <value>]
[--env <value>]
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
| `--env` | string | — | Environment whose backend to list migrations for. Defaults to preview. Shorthand: -e. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/migration/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/migration/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.

## Related

- [migration](./migration.md)

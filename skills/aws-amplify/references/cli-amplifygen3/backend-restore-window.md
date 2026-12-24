---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/restore-window.html
---

# restore-window

## Signature / Usage

### Description

Show the time range the production branch can be restored to: the earliest and latest points a `backend restore` may target.

The latest bound advances continuously as backups accrue, so the window is read fresh on every call. A backend too new to have continuous backups, or a production branch with no completed deployment, has no window yet; that is reported as such rather than as an error.

How far back the window reaches depends on the retention set on the production environment’s database configuration (`env edit --backup-retention-days`). A change there is applied by the next deployment, so the window does not move until the environment deploys again.

### Synopsis

```
  restore-window
[--app <value>]
[--config <value>]
[--branch-arn <value>]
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
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--branch-arn` | string | — | ARN of the production branch to restore from, as reported by `aws amplifygen3 branch get --env production --name production`. Skips the lookup `--app` would do. Any branch other than production is refused by the service. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/restore-window.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/restore-window.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [backend](./backend.md)
- [backend-gen-types](./backend-gen-types.md)
- [backend-info](./backend-info.md)
- [backend-publishable-key](./backend-publishable-key.md)
- [backend-restore](./backend-restore.md)
- [backend-resume](./backend-resume.md)
- [backend-seed](./backend-seed.md)
- [backend-user](./backend-user.md)

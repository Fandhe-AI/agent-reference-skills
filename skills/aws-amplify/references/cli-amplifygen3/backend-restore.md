---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/restore.html
---

# restore

## Signature / Usage

### Description

Restore the production branch to a point in time, into a new branch. Production itself is left untouched, and no deployment is repointed: the restored branch is there for you to connect to and reconcile data by hand.

Only the production branch can be restored; preview and custom environments have no restore. Check the targetable range first with `backend restore-window`.

The new branch is named production-\<epoch seconds> and counts against your branch limit. It shows up in `branch list`, and `branch delete` removes it. Connect to it with `aws amplifygen3 db`; publishable keys are not supported on a restored branch.

Restoring the same point twice returns the same branch rather than making a second. The restore runs in the background, so a successful call means it started.

### Synopsis

```
  restore
[--app <value>]
[--config <value>]
[--branch-arn <value>]
--restore-to-time <value>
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
| `--restore-to-time` | string, required | — | Point in time to restore to, in ISO 8601 (for example 2026-11-03T14:30:00Z). Must fall inside the range `backend restore-window` reports. A value with no timezone is read as UTC. If omitted, the command shows the restore window and prompts for it; in CI (CI=true) you must pass it. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/restore.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/restore.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [backend](./backend.md)
- [backend-gen-types](./backend-gen-types.md)
- [backend-info](./backend-info.md)
- [backend-publishable-key](./backend-publishable-key.md)
- [backend-restore-window](./backend-restore-window.md)
- [backend-resume](./backend-resume.md)
- [backend-seed](./backend-seed.md)
- [backend-user](./backend-user.md)

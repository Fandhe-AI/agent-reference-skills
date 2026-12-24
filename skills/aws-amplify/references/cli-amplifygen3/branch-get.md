---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/get.html
---

# get

## Signature / Usage

### Description

Show one branch of an environment’s backend: its ARN, the git branch it was created for, its creation time, its backend URL, its status (`CREATING` while a `backend restore` copies the data in, `READY` once it serves; `FAILED_TO_CREATE`, `PAUSING`, `PAUSED`, `RESUMING` or `DELETING` otherwise), the database capacity and backup retention applied to its database, and its database usage (BCU-hours this month, storage, connections, last use, and when the service sampled them). A setting the service has not reported shows `(not reported)`.

Find the branch name with `branch list`. Amplify names branches: the production environment uses `production`, and in any other environment a source upload uses `source-upload` and a git push uses the sanitized git branch name of the push. The ARN shown is the one `deploy --branch-arn` takes.

### Synopsis

```
  get
[--env <value>]
[--app <value>]
[--config <value>]
--name <value>
[--include-tags]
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
| `--env` | string | — | Environment whose branches are targeted. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--name` | string, required | — | Name of the branch to show, as reported by `branch list`. If omitted, the command lists the branches to pick from; in CI (CI=true) you must pass it. Shorthand: -n. |
| `--include-tags` | boolean | — | Also show the tags on the branch. The tags are read with one more call, to ListTagsForResource, which needs the amplifygen3:ListTagsForResource permission. If that call fails, the command fails. With `--output` json, the tags are in Tags. Without this flag, the tags are not read. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/get.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [branch](./branch.md)
- [branch-delete](./branch-delete.md)
- [branch-list](./branch-list.md)

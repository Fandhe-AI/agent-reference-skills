---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/delete.html
---

# delete

## Signature / Usage

### Description

Delete a branch of an environment’s backend, after asking for confirmation. The branch’s data is deleted with it, and the deletion cannot be undone. A branch can be deleted even while deployments still reference it.

The production branch cannot be deleted.

Deletion is asynchronous: a successful call means Amplify accepted the request, not that the branch is already gone.

A deployment that would run against a deleted branch creates it again, with a new, empty database: for example, the next `deploy` to an environment other than production recreates `source-upload`.

The command asks y/N before deleting. Pass `--yes` to skip the prompt; it is required in a headless session such as CI (CI=true), where there is no prompt to answer.

### Synopsis

```
  delete
[--env <value>]
[--app <value>]
[--config <value>]
--name <value>
[--yes]
[--allow-deployed-branch]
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
| `--name` | string, required | — | Name of the branch to delete, as reported by `branch list`. If omitted, the command lists the branches to pick from; in CI (CI=true) you must pass it. Shorthand: -n. |
| `--yes` | boolean | — | Skip the confirmation prompt and delete the branch immediately. Required in a headless CI (CI=true) session, where there is no prompt to answer. |
| `--allow-deployed-branch` | boolean | — | Delete the branch even if it is the one the environment’s active deployment runs against; then the active deployment loses its backend data, and the app’s requests against it fail. `--yes` does not imply it. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/delete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/delete.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The description says a branch can be deleted even when a deployment references it, while `--allow-deployed-branch` says that deleting the branch of an active deployment needs that flag. Check the option before you delete a branch.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [branch](./branch.md)
- [branch-get](./branch-get.md)
- [branch-list](./branch-list.md)

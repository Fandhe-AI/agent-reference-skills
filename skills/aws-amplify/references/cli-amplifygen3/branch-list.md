---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/list.html
---

# list

## Signature / Usage

### Description

List the branches of an environment’s backend. Shows each branch name, the git branch it was created for (if any), and its creation time.

Pass `--all` to list every branch in the account instead, with the app and environment each one belongs to. That walks every app and environment, so it makes one call per environment rather than the single call this makes by default.

Amplify names and creates branches; there is no command to create one. Use `branch get --name <branch>` for a single branch’s detail, including its backend URL.

### Synopsis

```
  list
[--all]
[--env <value>]
[--app <value>]
[--config <value>]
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
| `--all` | boolean | — | List every branch in the account, from every environment of every app, with an APP and ENVIRONMENT column. Cannot be combined with `--app` or `--env`, which name a single environment. |
| `--env` | string | — | Environment whose branches are targeted. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [branch](./branch.md)
- [branch-delete](./branch-delete.md)
- [branch-get](./branch-get.md)

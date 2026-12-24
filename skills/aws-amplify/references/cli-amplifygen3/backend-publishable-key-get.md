---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/get.html
---

# get

## Signature / Usage

### Description

Print one key of a backend branch: its value, status and auth scheme. This also reads the key a deployment injected as AMPLIFY_BACKEND_PUBLISHABLE_KEY; find its id with `publishable-key list`.

### Synopsis

```
  get
[--app <value>]
[--env <value>]
[--branch-arn <value>]
--id <value>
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
| `--env` | string | — | Environment whose backend branch holds the key. Defaults to preview. Shorthand: -e. |
| `--branch-arn` | string | — | Target this branch ARN directly (`arn:aws:amplifygen3:<region>:<account>:app/<app>/environment/<env>/branch/<name>`), skipping `--app`/`--env` resolution. `aws amplifygen3 branch get` shows a branch ARN. |
| `--id` | string, required | — | Id of the key to print (from `publishable-key list`). If omitted, the command lists the keys to pick from; in CI (CI=true) you must pass it. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/get.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [backend-publishable-key](./backend-publishable-key.md)
- [backend-publishable-key-list](./backend-publishable-key-list.md)
- [backend-publishable-key-revoke](./backend-publishable-key-revoke.md)

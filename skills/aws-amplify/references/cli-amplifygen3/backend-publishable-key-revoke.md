---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/revoke.html
---

# revoke

## Signature / Usage

### Description

Revoke a key of a backend branch, after asking for confirmation. The key stops working and is listed as INACTIVE; it cannot be re-activated.

The key the environment’s active deployment injects as AMPLIFY_BACKEND_PUBLISHABLE_KEY is refused unless `--allow-deployed-key` is given, even with `--yes`: if it is revoked, the deployed app’s requests are refused until the next successful deployment, which injects a new key. When that cannot be checked (a read fails, or the `--branch-arn` value names no environment) revoke warns and goes ahead.

Pass `--yes` to skip the prompt; it is required in a headless session such as CI (CI=true), where there is no prompt to answer.

### Synopsis

```
  revoke
[--app <value>]
[--env <value>]
[--branch-arn <value>]
--id <value>
[--yes]
[--allow-deployed-key]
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
| `--id` | string, required | — | Id of the key to revoke (from `publishable-key list`). If omitted, the command lists the keys to pick from; in CI (CI=true) you must pass it. |
| `--yes` | boolean | — | Skip the confirmation prompt and revoke the key immediately. Required in a headless CI (CI=true) session, where there is no prompt to answer. |
| `--allow-deployed-key` | boolean | — | Revoke the key even if it is the one the environment’s active deployment injects; then the deployed app’s requests are refused until the next successful deployment, which injects a new key. `--yes` does not imply it. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/revoke.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/revoke.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [backend-publishable-key](./backend-publishable-key.md)
- [backend-publishable-key-get](./backend-publishable-key-get.md)
- [backend-publishable-key-list](./backend-publishable-key-list.md)

---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/list.html
---

# list

## Signature / Usage

### Description

List the keys of an environment’s backend branch: id, status and last update time. Every key the service creates is a publishable key, so in practice these are the publishable keys; a key of an older kind on a development branch would be listed here too, and cannot be told apart. Key values are never listed; use `publishable-key get --id <api-key-id>` to read one.

The key the environment’s active deployment injects as AMPLIFY_BACKEND_PUBLISHABLE_KEY is marked [deployed] ("Deployed": true in `--output` json; null when it could not be checked): revoking it breaks the deployed app. To find it, the command reads the environment’s alias and its active deployment, which names the key by id. Only a deployment that reports no id makes the command read key values (GetApiKey, at most 10); it never prints a value, and a read it is not allowed only warns.

### Synopsis

```
  list
[--app <value>]
[--env <value>]
[--branch-arn <value>]
[--status <value>]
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
| `--status` | string | — | List only ACTIVE or INACTIVE (revoked) keys.<br>• `ACTIVE`<br>• `INACTIVE` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [backend-publishable-key](./backend-publishable-key.md)
- [backend-publishable-key-get](./backend-publishable-key-get.md)
- [backend-publishable-key-revoke](./backend-publishable-key-revoke.md)

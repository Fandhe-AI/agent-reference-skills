---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/edit.html
---

# edit

## Signature / Usage

### Description

Change a sign-in user of an environment’s backend branch, by `--id` or `--email`: its name, its email (`--new-email`), whether the email is verified, or its password. A new email is unverified unless `--email-verified` is also passed. `--password` reads the new password from a hidden prompt, or from standard input when piped, and is set first; the user stays signed in where it already is.

With none of `--name`, `--new-email`, `--email-verified` or `--password`, the command shows the user’s current settings and asks which to change, and with neither `--id` nor `--email` it lists the users to pick from; in CI (CI=true) it fails instead.

### Synopsis

```
  edit
[--app <value>]
[--env <value>]
[--branch-arn <value>]
[--id <value>]
[--email <value>]
[--name <value>]
[--new-email <value>]
[--email-verified]
[--password]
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
| `--env` | string | — | Environment whose backend branch holds the users. Defaults to preview. Shorthand: -e. |
| `--branch-arn` | string | — | Target this branch ARN directly (`arn:aws:amplifygen3:<region>:<account>:app/<app>/environment/<env>/branch/<name>`), skipping `--app`/`--env` resolution. `aws amplifygen3 branch get` shows a branch ARN. |
| `--id` | string | — | Id of the user to change, from `aws amplifygen3 backend user list`. |
| `--email` | string | — | Email of the user to change, matched case-insensitively. Pass `--id` or `--email`, not both. With neither, the command lists the users to pick from; in CI (CI=true) you must pass one. |
| `--name` | string | — | New display name. |
| `--new-email` | string | — | New email. No other user may have it. It is unverified unless `--email-verified` is also passed. |
| `--email-verified` | boolean | — | Mark the email verified. |
| `--password` | boolean | — | Set a new password, read from a hidden prompt or from standard input. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/edit.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/edit.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [backend-user](./backend-user.md)
- [backend-user-create](./backend-user-create.md)
- [backend-user-delete](./backend-user-delete.md)
- [backend-user-get](./backend-user-get.md)
- [backend-user-list](./backend-user-list.md)

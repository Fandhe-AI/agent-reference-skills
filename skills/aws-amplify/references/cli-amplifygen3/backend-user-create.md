---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/create.html
---

# create

## Signature / Usage

### Description

Create a sign-in user of an environment’s backend branch with an email and a password, as signing up does, without sending a verification email. The password is read from a hidden prompt, or from standard input when piped; it must meet the backend’s password policy. `--email-verified` marks the email verified, so the user can sign in where verification is required.

### Synopsis

```
  create
[--app <value>]
[--env <value>]
[--branch-arn <value>]
--email <value>
[--name <value>]
[--email-verified]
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
| `--email` | string, required | — | Email of the new user. It must not be taken. If omitted, the command prompts for it; in CI (CI=true) you must pass it. |
| `--name` | string | — | Display name of the new user (default: the part of the email before the @). |
| `--email-verified` | boolean | — | Mark the email verified. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/create.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/create.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [backend-user](./backend-user.md)
- [backend-user-delete](./backend-user-delete.md)
- [backend-user-edit](./backend-user-edit.md)
- [backend-user-get](./backend-user-get.md)
- [backend-user-list](./backend-user-list.md)

---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/create.html
---

# create

## Signature / Usage

### Description

Create a sign-in user of the local stack with an email and a password, as signing up does, without sending a verification email. The password is read from a hidden prompt, or from standard input when piped; it must meet the backend’s password policy. `--email-verified` marks the email verified, so the user can sign in where verification is required.

### Synopsis

```
  create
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
| `--email` | string, required | — | Email of the new user. It must not be taken. If omitted, the command prompts for it; in CI (CI=true) you must pass it. |
| `--name` | string | — | Display name of the new user (default: the part of the email before the @). |
| `--email-verified` | boolean | — | Mark the email verified. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/create.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/create.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [local-backend-user](./local-backend-user.md)
- [local-backend-user-delete](./local-backend-user-delete.md)
- [local-backend-user-edit](./local-backend-user-edit.md)
- [local-backend-user-get](./local-backend-user-get.md)
- [local-backend-user-list](./local-backend-user-list.md)

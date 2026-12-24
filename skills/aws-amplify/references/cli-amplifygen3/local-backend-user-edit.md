---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/edit.html
---

# edit

## Signature / Usage

### Description

Change a sign-in user of the local stack, by `--id` or `--email`: its name, its email (`--new-email`), whether the email is verified, or its password. A new email is unverified unless `--email-verified` is also passed. `--password` reads the new password from a hidden prompt, or from standard input when piped, and is set first; the user stays signed in where it already is.

With none of `--name`, `--new-email`, `--email-verified` or `--password`, the command shows the user’s current settings and asks which to change, and with neither `--id` nor `--email` it lists the users to pick from; in CI (CI=true) it fails instead.

### Synopsis

```
  edit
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
| `--id` | string | — | Id of the user to change, from `aws amplifygen3 local backend user list`. |
| `--email` | string | — | Email of the user to change, matched case-insensitively. Pass `--id` or `--email`, not both. With neither, the command lists the users to pick from; in CI (CI=true) you must pass one. |
| `--name` | string | — | New display name. |
| `--new-email` | string | — | New email. No other user may have it. It is unverified unless `--email-verified` is also passed. |
| `--email-verified` | boolean | — | Mark the email verified. |
| `--password` | boolean | — | Set a new password, read from a hidden prompt or from standard input. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/edit.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/edit.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [local-backend-user](./local-backend-user.md)
- [local-backend-user-create](./local-backend-user-create.md)
- [local-backend-user-delete](./local-backend-user-delete.md)
- [local-backend-user-get](./local-backend-user-get.md)
- [local-backend-user-list](./local-backend-user-list.md)

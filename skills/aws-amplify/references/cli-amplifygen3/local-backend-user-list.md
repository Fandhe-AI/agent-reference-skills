---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/list.html
---

# list

## Signature / Usage

### Description

List the sign-in users of the local stack: id, email, whether the email is verified, last update time and name, sorted by email. `--email` or `--name` lists only the users whose email or name contains the text, case-insensitively.

### Synopsis

```
  list
[--email <value>]
[--name <value>]
[--max-results <value>]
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
| `--email` | string | — | List only users whose email contains this text. |
| `--name` | string | — | List only users whose name contains this text. |
| `--max-results` | integer | — | Number of users to fetch per request, from 1 to 100. All matching users are listed either way. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [local-backend-user](./local-backend-user.md)
- [local-backend-user-create](./local-backend-user-create.md)
- [local-backend-user-delete](./local-backend-user-delete.md)
- [local-backend-user-edit](./local-backend-user-edit.md)
- [local-backend-user-get](./local-backend-user-get.md)

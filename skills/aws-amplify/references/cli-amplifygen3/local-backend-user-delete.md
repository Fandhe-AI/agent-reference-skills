---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/delete.html
---

# delete

## Signature / Usage

### Description

Delete a sign-in user of the local stack, by `--id` or `--email`, after asking for confirmation. The user’s sessions and sign-in accounts are deleted with it, and the deletion cannot be undone. Rows in your own tables that refer to the user are not touched.

The command asks y/N before deleting. Pass `--yes` to skip the prompt; it is required in a headless session such as CI (CI=true), where there is no prompt to answer. With neither `--id` nor `--email`, the command lists the users to pick from; in CI you must pass one.

### Synopsis

```
  delete
[--id <value>]
[--email <value>]
[--yes]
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
| `--id` | string | — | Id of the user to delete, from `aws amplifygen3 local backend user list`. |
| `--email` | string | — | Email of the user to delete, matched case-insensitively. Pass `--id` or `--email`, not both. With neither, the command lists the users to pick from; in CI (CI=true) you must pass one. |
| `--yes` | boolean | — | Skip the confirmation prompt and delete the user immediately. Required in a headless CI (CI=true) session, where there is no prompt to answer. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/delete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/delete.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [local-backend-user](./local-backend-user.md)
- [local-backend-user-create](./local-backend-user-create.md)
- [local-backend-user-edit](./local-backend-user-edit.md)
- [local-backend-user-get](./local-backend-user-get.md)
- [local-backend-user-list](./local-backend-user-list.md)

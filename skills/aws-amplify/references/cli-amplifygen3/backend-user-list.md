---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/list.html
---

# list

## Signature / Usage

### Description

List the sign-in users of an environment’s backend branch: id, email, whether the email is verified, last update time and name, sorted by email. `--email` or `--name` lists only the users whose email or name contains the text, case-insensitively.

### Synopsis

```
  list
[--app <value>]
[--env <value>]
[--branch-arn <value>]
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
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Environment whose backend branch holds the users. Defaults to preview. Shorthand: -e. |
| `--branch-arn` | string | — | Target this branch ARN directly (`arn:aws:amplifygen3:<region>:<account>:app/<app>/environment/<env>/branch/<name>`), skipping `--app`/`--env` resolution. `aws amplifygen3 branch get` shows a branch ARN. |
| `--email` | string | — | List only users whose email contains this text. |
| `--name` | string | — | List only users whose name contains this text. |
| `--max-results` | integer | — | Number of users to fetch per request, from 1 to 100. All matching users are listed either way. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [backend-user](./backend-user.md)
- [backend-user-create](./backend-user-create.md)
- [backend-user-delete](./backend-user-delete.md)
- [backend-user-edit](./backend-user-edit.md)
- [backend-user-get](./backend-user-get.md)

---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/delete.html
---

# delete

## Signature / Usage

### Description

Delete an environment from an Amplify app, after asking for confirmation. This deletes the environment and its backend database, if it has one, including all of its tables, rows and auth users. No final snapshot is taken, and the data cannot be recovered. The database is deleted in the background, which can take a few minutes after the command returns. The output lists the backend branch being deleted.

The IAM role Amplify created for the environment is deleted too; a role you supplied yourself is left in place. The environment’s log groups, under /aws/amplifygen3/\<app>/\<env>/ in CloudWatch Logs, are kept. The preview and production environments cannot be deleted.

The command asks y/N before deleting. Pass `--yes` to skip the prompt; it is required in a headless session such as CI (CI=true), where there is no prompt to answer.

### Synopsis

```
  delete
[--env <value>]
[--app <value>]
[--config <value>]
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

### Examples

**To delete an environment**

The following `env delete` example deletes an environment and the IAM role
Amplify created for it. A role you supplied yourself is left in place. The
built-in `preview` and `production` environments cannot be deleted.

The command asks y/N first. `--yes` skips the prompt and is required in a
headless session such as CI (`CI=true`).

```bash
aws amplifygen3 env delete \
    --app my-app \
    --env staging \
    --yes
```

Output:

```
Deleted environment 'staging' from app 'my-app' and removed its Amplify-managed IAM role
```

When the environment used a role you supplied rather than an Amplify-managed
one, the command says so instead:

```
Deleted environment 'staging' from app 'my-app'
  Note: No Amplify-managed IAM role was found for this environment; if you provided a custom role, remove it manually.
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--env` | string | — | Environment to delete. Defaults to preview, which cannot be deleted, so always pass this flag. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--yes` | boolean | — | Skip the confirmation prompt and delete the environment immediately. Required in a headless CI (CI=true) session, where there is no prompt to answer. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/delete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/delete.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [env](./env.md)
- [env-create](./env-create.md)
- [env-edit](./env-edit.md)
- [env-get](./env-get.md)
- [env-list](./env-list.md)

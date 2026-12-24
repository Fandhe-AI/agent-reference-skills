---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/delete.html
---

# delete

## Signature / Usage

### Description

Delete an Amplify app after asking for confirmation. The app name is resolved the same way as `aws amplifygen3 app create`: `--app`, then amplify.jsonc, then package.json, then the current directory name. The first non-empty source wins.

The command asks y/N before deleting. Pass `--yes` to skip the prompt; it is required in a headless session such as CI (CI=true), where there is no prompt to answer.

Amplify deletes the app’s environments and deployments server-side along with the app, and every environment’s backend database, including all of its tables, rows and auth users. No final snapshot is taken, and the data cannot be recovered. The databases are deleted in the background, which can take a few minutes after the command returns. Before that, the command removes the IAM roles created for each environment. Role cleanup is best-effort: a failure is reported as a warning and does not stop the app from being deleted. Running the command again for an app that no longer exists exits 0 with a "nothing was deleted" message.

Integrations are not deleted; remove them with `aws amplifygen3 integration delete`. The app’s log groups, under /aws/amplifygen3/\<app>/ in CloudWatch Logs, are kept. Local files such as amplify.jsonc and package.json are preserved.

### Synopsis

```
  delete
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

**Example 1: To delete an app**

The following `app delete` example deletes an app and every environment and
deployment belonging to it. The command asks for confirmation first.

```bash
aws amplifygen3 app delete \
    --app my-app
```

Output:

```
App 'my-app' deleted.
```

**Example 2: To delete an app without confirmation**

The following `app delete` example skips the y/N prompt. `--yes` is
required in a headless session such as CI (`CI=true`), where there is no
prompt to answer.

```bash
aws amplifygen3 app delete \
    --app my-app \
    --yes
```

Output:

```
App 'my-app' deleted.
```

If you omit `--app`, the app name is resolved from `amplify.jsonc`, then
`package.json`, then the current directory name.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. |
| `--yes` | boolean | — | Skip the confirmation prompt and delete the app immediately. Required in a headless CI (CI=true) session, where there is no prompt to answer. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/delete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/delete.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [app](./app.md)
- [app-create](./app-create.md)
- [app-edit](./app-edit.md)
- [app-get](./app-get.md)
- [app-list](./app-list.md)

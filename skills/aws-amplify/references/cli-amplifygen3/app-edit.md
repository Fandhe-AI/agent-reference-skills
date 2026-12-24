---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/edit.html
---

# edit

## Signature / Usage

### Description

Display or update app-level settings for an Amplify app. The app name is resolved the same way as `aws amplifygen3 app create`: `--app`, then amplify.jsonc, then package.json, then the current directory name. The first non-empty source wins.

With no settable flags, starts an interactive prompt to pick and change settings. In CI (CI=true), where that prompt can’t run, the command fails instead of silently doing nothing; pass a setting flag, or run `aws amplifygen3 app get` to view current settings. With one or more settable flags, applies them all in a single update and prints a confirmation. This command never modifies amplify.jsonc.

Build-setting flags (`--install-command`, `--build-command`, `--output-dir`, `--root-dir`) apply to the whole app, not a single environment, and a value in amplify.jsonc overrides them at deploy time.

Git flags (`--git`, `--git-branch`, `--git-owner`) connect the app to a git repository, change an existing connection, or remove it. Connecting or changing it also sets the branches the production and preview environments deploy from: production deploys the production branch, and preview deploys every other branch. Removing it reverts the app to local-asset deploys, pushes no longer deploy, and the environments stop tracking branches.

`--backend` adds a backend to the app or (with `--allow-destroy`) removes it. It changes only the cloud app: run `aws amplifygen3 local init --type fullstack` to add the backend block to amplify.jsonc and create the placeholder files.

### Synopsis

```
  edit
[--app <value>]
[--config <value>]
[--install-command <value>]
[--build-command <value>]
[--output-dir <value>]
[--root-dir <value>]
[--git <value>]
[--git-branch <value>]
[--git-owner <value>]
[--backend <value>]
[--allow-destroy]
[--firewall-web-acl <value>]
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

**Example 1: To change an app’s build settings**

The following `app edit` example changes the install and build commands. Each
flag you pass is reported back. The new settings apply to the next
deployment.

```bash
aws amplifygen3 app edit \
    --app my-app \
    --install-command "npm ci" \
    --build-command "npm run build"
```

Output:

```
App updated:
  - install-command: npm ci
  - build-command: npm run build
```

**Example 2: To clear a setting**

The following `app edit` example clears the root directory by passing an
empty string, so builds run from the repository root again.

```bash
aws amplifygen3 app edit \
    --app my-app \
    --root-dir ""
```

Output:

```
App updated:
  - root-dir: (cleared -- falls back to framework default)
```

**Example 3: To add a backend**

The following `app edit` example adds a backend to the app. The command
changes only the cloud app; run `aws amplifygen3 local init --type
fullstack` to add the backend block to `amplify.jsonc`.

```bash
aws amplifygen3 app edit \
    --app my-app \
    --backend add
```

Output:

```
App updated:
  - backend: added
    The backend is being created. Run 'aws amplifygen3 app get' to check its status.
```

**Example 4: To remove a backend**

The following `app edit` example removes the app’s backend. This deletes the
database and sign-in users of every environment and cannot be undone, so the
command requires `--allow-destroy`. Remove the backend block from
`amplify.jsonc` too, or the next deploy adds a new backend.

```bash
aws amplifygen3 app edit \
    --app my-app \
    --backend remove \
    --allow-destroy
```

Output:

```
Backend removal requested for app 'my-app'. Run 'aws amplifygen3 app get' to check its status.
This deletes the database and sign-in users of: preview, production.
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. |
| `--install-command` | string | — | App-level install command (e.g., npm ci), used for every environment unless overridden by amplify.jsonc at deploy time. |
| `--build-command` | string | — | App-level build command (e.g., npm run build), used for every environment unless overridden by amplify.jsonc at deploy time. |
| `--output-dir` | string | — | App-level build output directory (e.g., .amplify), used for every environment unless overridden by amplify.jsonc at deploy time. |
| `--root-dir` | string | — | App root directory inside a monorepo (e.g., apps/web). Pass "" to clear it back to the framework default. |
| `--git` | string | — | Connect the app to a git repository, switch an already-connected app to a different one, or pass "" to disconnect it. Pass "." to infer the URL from the local git remotes, or pass an explicit URL. SSH URLs are normalized to HTTPS automatically. Connecting or switching also sets the production environment to deploy the production branch and the preview environment to deploy every other branch, replacing the branches they tracked before. Without `--git-branch`, the production branch is the stored one for the same repository, and the repository’s default branch for a different one (main if it can’t be read). To track other branches afterwards, use `amplifygen3 env edit --git-branch`. Disconnecting stops pushes from deploying, and every environment stops tracking branches. |
| `--git-branch` | string | — | The app’s production branch (e.g., main). Requires the app to already be connected, or connected via `--git` in the same command. Also sets the production environment to deploy this branch and the preview environment to deploy every other branch. A single branch name, not a pattern. To track other branches, use `amplifygen3 env edit --git-branch`. |
| `--git-owner` | string | — | GitLab account that owns the repository passed to `--git`. The account must be connected to Amplify and able to access the repository; if it is not, the command says how to connect one that is. Requires `--git`, so to switch to another account, pass the repository again with it. Without this flag, Amplify asks which account to use, which it can’t do when several GitLab accounts are connected and CI=true. Ignored for GitHub repositories. |
| `--backend` | string | — | ‘add’ or ‘remove’. ‘add’ gives the app a backend: a database and sign-in for every environment, created in a few minutes. ‘remove’ deletes the backend, with the database and sign-in users of every environment, production included, and cannot be undone. It needs `--allow-destroy` and cannot be combined with other settings. Local files, amplify.jsonc included, are not changed: run `aws amplifygen3 local init --type fullstack` to add the backend block, and remove the block after removing the backend, or the next deploy adds one again.<br>• `add`<br>• `remove` |
| `--allow-destroy` | boolean | — | Confirm that `--backend` remove may delete the app’s backend, with the database and sign-in users of every environment. Required for `--backend` remove, and rejected without it. There is no prompt, so this flag is the confirmation. |
| `--firewall-web-acl` | string | — | ARN of the AWS WAF web ACL to use as the app’s firewall. Must be a global (CloudFront-scope) web ACL. Pass "" to remove it. Applied separately from the other settings here, so it can succeed or fail on its own. Calls AWS WAF, which calls Amplify with your credentials. To attach a web ACL, the caller needs `wafv2:AssociateWebACL`, `wafv2:GetPermissionPolicy`, and `wafv2:PutPermissionPolicy` on the web ACL, and `amplifygen3:AssociateWebACL` on the app. To remove it, the caller needs `wafv2:DisassociateWebACL`, `wafv2:GetPermissionPolicy`, and `wafv2:PutPermissionPolicy` on the web ACL, and `amplifygen3:DisassociateWebACL` on the app. These are in addition to the Amplify permissions the other settings use. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/edit.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/edit.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.
- The option descriptions write `amplifygen3 env edit --git-branch` without the leading `aws`; the command is `aws amplifygen3 env edit`.

## Related

- [app](./app.md)
- [app-create](./app-create.md)
- [app-delete](./app-delete.md)
- [app-get](./app-get.md)
- [app-list](./app-list.md)

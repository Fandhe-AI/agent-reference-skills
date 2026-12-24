---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/create.html
---

# create

## Signature / Usage

### Description

Add an environment, such as staging or qa, to an Amplify app. Every app already has preview and production environments, created by `aws amplifygen3 app create`. The command also creates an IAM role for the new environment. Deploy to it with `aws amplifygen3 deploy -e NAME`. With `--git-branch`, a push to a matching branch also deploys to it.

### Synopsis

```
  create
--name <value>
[--app <value>]
[--config <value>]
[--role-permissions-mode <value>]
[--auth-config <value>]
[--backup-retention-days <value>]
[--max-backend-capacity-units <value>]
[--git-branch <value>]
[--tags <value>]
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

**Example 1: To add an environment to an app**

The following `env create` example adds a `staging` environment. Every app
already has `preview` and `production` environments, created by
`aws amplifygen3 app create`. The command also creates an IAM role for the
new environment.

```bash
aws amplifygen3 env create \
    --app my-app \
    --name staging
```

Output:

```
Created environment 'staging' in app 'my-app'

Next:
  Deploy to it:
    aws amplifygen3 deploy -e staging
```

**Example 2: To add an environment that deploys from branches**

The following `env create` example adds a `staging` environment that tracks
`main` and every `release/` branch, so a push to one of them deploys to it.
The app must be connected to a git repository. Repeat `--git-branch` for each
branch or pattern.

```bash
aws amplifygen3 env create \
    --app my-app \
    --name staging \
    --git-branch main \
    --git-branch 'release/*'
```

Output:

```
Created environment 'staging' in app 'my-app'
  Tracks branches: main, release/*. A push to a matching branch deploys here.

Next:
  Deploy to it:
    aws amplifygen3 deploy -e staging
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--name` | string, required | — | Name of the new environment. Up to 63 letters, digits, and hyphens, not starting or ending with a hyphen. Cannot be preview or production. Shorthand: -n. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--role-permissions-mode` | string | — | How much of its IAM role your app can use: ‘scoped’ (the default) or ‘full’. ‘scoped’ limits the role to what the app’s integrations need. ‘full’ gives the app every permission attached to the role; use it for custom integrations, or when the scoped policy would be longer than the 2,048-character limit AWS sets for it. |
| `--auth-config` | string | — | Path to the new environment’s auth config file, a JSONC file holding the same object as `backend.auth` in `amplify.jsonc`. It is checked against the auth config schema before anything is created. A secret is referenced as `${env:NAME}`, which must name a backend secret variable, and a new environment has none yet, so set a config that names secrets with `env edit` after `var set`. |
| `--backup-retention-days` | string | — | The backend database’s backup retention days, 1 to 35. Omitted, the plan’s default. |
| `--max-backend-capacity-units` | string | — | The backend database’s capacity ceiling, in backend capacity units (BCUs), 1 to 256. Omitted, the plan’s default. |
| `--git-branch` | string | — | Branch the new environment deploys from, or a pattern that matches several branches, such as `release/*`. Start a pattern with ! to exclude branches. Repeat the flag for more (up to 50). A push to a matching branch deploys to the environment. To also build pull-request previews, run `aws amplifygen3 env edit --deploy-on-pull-request enable` afterwards. The app must be connected to a git repository. Without this flag, the environment tracks no branches. |
| `--tags` | map | — | Tags to add to the environment, for example `--tags team=web,stage=qa`. You can give up to 50 tags. A key is 1 to 128 characters and a value is 0 to 256, using letters (a-z, A-Z), digits, spaces, and \_ . : / = + - @. A key cannot start with aws:. The command also adds the tags to the IAM role it creates for the environment, which needs the iam:TagRole permission.<br>key -> (string)<br>value -> (string)<br>Shorthand Syntax:<br>`KeyName1=string,KeyName2=string`<br>JSON Syntax:<br>`{"string": "string" ...}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/create.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/create.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [env](./env.md)
- [env-delete](./env-delete.md)
- [env-edit](./env-edit.md)
- [env-get](./env-get.md)
- [env-list](./env-list.md)

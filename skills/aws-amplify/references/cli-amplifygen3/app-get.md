---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/get.html
---

# get

## Signature / Usage

### Description

Show an app: its name and ARN, its Git repository and production branch if one is connected, its build settings, its firewall, when it was created and last updated, and each environment with its URL.

For an app with a backend, it also shows the backend status and, for each environment, the settings the backend of its active deployment’s branch runs: the database capacity and backup retention applied to its database, and whether an auth config is set (`env get` prints it). A setting the service has not reported shows `-`.

### Synopsis

```
  get
[--app <value>]
[--config <value>]
[--include-tags]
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

**To show the details of an app**

The following `app get` example shows an app’s metadata, build settings,
firewall state, and environments. The account ID and host names in the output
are fictitious and do not identify live resources.

```bash
aws amplifygen3 app get \
    --app my-app
```

Output:

```
App overview
  App name:         my-app
  ARN:              arn:aws:amplifygen3:us-west-2:123456789012:app/my-app
  Install command:  npm ci
  Build command:    npm run build
  Output dir:       dist
  CreatedAt:        2025-03-20 07:02 PDT
  UpdatedAt:        2025-04-01 02:15 PDT

Security
  Firewall:  Secured by default

Environments
  NAME        TYPE        URL
  production  PRODUCTION  https://production.my-app.example.com
  preview     PREVIEW     https://preview.my-app.example.com
```

For machine-readable output, add `--output json`. The JSON form nests the
service response under `App`, the firewall state under `Security`, and the
environment list under `Environments`.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--include-tags` | boolean | — | Also show the tags on the app. The tags are read with one more call, to ListTagsForResource, which needs the amplifygen3:ListTagsForResource permission. If that call fails, the command fails. With `--output` json, the tags are in App.Tags. Without this flag, the tags are not read. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/get.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [app](./app.md)
- [app-create](./app-create.md)
- [app-delete](./app-delete.md)
- [app-edit](./app-edit.md)
- [app-list](./app-list.md)

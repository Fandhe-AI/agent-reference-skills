---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/get.html
---

# get

## Signature / Usage

### Description

Show one environment: its URL, its active deployment and that deployment’s status, its rollout strategy, its permission mode, the git branches it tracks and which git events deploy it, its firewall log rates, and its backend config.

The backend config is shown twice when both are known. "Applied" is what the backend of the active deployment’s branch runs: the database capacity and backup retention applied to its database, and the auth config the active deployment sent. "Stored" is what `env edit` or `env create` set on the environment. A setting the service has not reported shows `(not reported)`.

### Synopsis

```
  get
[--env <value>]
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

**To show an environment**

The following `env get` example shows an environment’s URL, the deployment it
is serving and that deployment’s status, and its settings. The host name in the
output is fictitious and does not identify a live resource.

```bash
aws amplifygen3 env get \
    --app my-app \
    --env production
```

Output:

```
Environment: production
App:         my-app
URL:         https://production.my-app.example.com

Active deployment:
  ID:        d-abc123xyz
  Status:    SUCCEEDED

Settings:
  Rollout:         instant
```

An environment that has never been deployed reports `-` for the active
deployment. Permission mode and firewall log rates are shown when the service
reports them.

To change these settings, use `aws amplifygen3 env edit`.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--env` | string | — | Environment to show. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--include-tags` | boolean | — | Also show the tags on the environment. The tags are read with one more call, to ListTagsForResource, which needs the amplifygen3:ListTagsForResource permission. If that call fails, the command fails. With `--output` json, the tags are in Tags. Without this flag, the tags are not read. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/get.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [env](./env.md)
- [env-create](./env-create.md)
- [env-delete](./env-delete.md)
- [env-edit](./env-edit.md)
- [env-list](./env-list.md)
